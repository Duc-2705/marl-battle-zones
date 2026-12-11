# Báo cáo quá trình nghiên cứu — nhánh policy-based (MAPPO → `mappo_geo_sym`)

> Phạm vi: chỉ nhánh **policy-based / MAPPO** dẫn tới model nộp bài `mappo_geo_sym`.
> Các thí nghiệm không thuộc nhánh này (value-based VDN/QTRAN/QMIX, MADDPG, các bản port từ
> model nhóm khác) chỉ được nhắc tới khi chúng là **đối chứng bắt buộc** để giải thích một quyết định.

---

## 1. Bối cảnh và ràng buộc

### 1.1 Bài toán

Battle-Zones: hai đội 81 agent (red/blue) trên lưới 45×45, mỗi agent chỉ thấy view 13×13×7
và chọn 1 trong 21 hành động (13 di chuyển, 8 tấn công 8 ô lân cận). Trận kết thúc khi một
đội bị xoá sổ hoặc hết 500 bước; bên còn nhiều quân hơn thắng. Agent đứng trên ô đỏ không hồi HP,
ô xanh hồi 0.2 HP/bước. Observation là **góc nhìn cục bộ**, không có thông tin toàn cục — đây là
lý do mọi thuật toán của nhóm đều dùng CTDE (centralised training, decentralised execution).

### 1.2 Ràng buộc của đề (áp dụng xuyên suốt mọi bản trong báo cáo này)

| Ràng buộc | Cách nhóm thực thi |
|---|---|
| Tổng thời gian train ≤ 60 phút GPU/notebook | easy 25 phút + hard 30 phút = 55 phút, có wall-clock cắt cứng |
| Không dùng baseline của thầy để train | `BASE_MIX_PROB=0`, `INIT_FROM_BASE=False`, `BASE_KL_COEF=0`; code raise lỗi nếu khác 0 |
| Không dùng weight huấn luyện sẵn từ ngoài notebook | actor/critic khởi tạo ngẫu nhiên; không load checkpoint ngoài |
| Cùng seed phải tái lập | `seed_everything(seed)`, eval seed `20261216` |
| Policy export đúng interface | TorchScript `.pt` map `(N,13,13,7) → (N,21)` |

### 1.3 Thước đo

S_B của Subtask B (dùng staff base policy làm baseline trong báo cáo A) và **K/D** dùng để đánh giá
chất lượng chiến đấu. Ngoài ra nhóm dùng thêm **đấu trực tiếp** (head-to-head) vì S_B không dự
đoán được sức mạnh đối kháng (minh chứng ở §4.6).

### 1.4 Giao thức thực nghiệm

- **Subtask A**: 3 setting × 2 đối thủ (random, staff base) = 6 dòng; 20 episode (easy), 50 (hard), 50 (transfer easy→hard).
- **Đấu tay đôi**: 25 seed, mỗi seed chơi 2 lượt (đổi phe) = 50 trận/cặp; greedy argmax; hard; 500 cycles.
- Mọi con số S_B dưới đây lấy từ cùng một eval seed, cùng một code eval, nên so sánh được trực tiếp.

---

## 2. Thiết kế bất biến của nhánh MAPPO

Các thành phần sau **không đổi** qua toàn bộ 20+ phiên bản, nên chỉ mô tả một lần:

- **Actor dùng chung** `MAPPOActor`: CNN 2 lớp 3×3 (7→32→32) → flatten 32·9·9 → FC 256 → 21 logits.
  Khởi tạo logits trực giao gain 0.01 để policy lúc đầu gần đều (ổn định PPO).
- **Critic** `CentralCritic`: V(o_i, s) — nhánh local 13·13·7→128 và nhánh global
  9×9×7 (state 45×45×7 downsample) → nối → 128 → 1. Critic chỉ dùng khi train.
- **PPO**: rollout 128 bước, γ=0.99, GAE λ=0.95, lr 3e-4, 4 epoch, minibatch 2048, clip 0.2,
  entropy 0.01, vf_coef 0.5, grad-clip 0.5. GAE **không** lan qua `reset()`.
- **Action mask mềm** (tuỳ chọn): chỉ 8 action tấn công vào ô có địch mới giữ logits, còn lại −1e9.
- **Đối thủ** lấy mẫu lại mỗi episode; lịch sự mặc định: 20% random + 80% heuristic của nhóm.

Điểm khác nhau giữa các bản gần như chỉ nằm ở **phần thưởng**, **đối thủ**, và **tín hiệu phụ**
(teacher/shaping). Đây là lý do các bản có thể so sánh trực tiếp.

---

## 3. Nhật ký phát triển — từng bản, vì sao đổi, kết quả

### 3.1 Bản 0 — MAPPO mặc định, đối thủ random (29/11)

`mappo_rand` — thưởng gốc của env: `STEP_REWARD=0`, `DEAD_PENALTY=-1`, `ATK_REWARD=0.2`,
`ATTACK_PENALTY=-0.02`, `APPROACH_COEF=0.05`.

| | hard | transfer |
|---|---:|---:|
| S_B | 0.353 | 0.472 |

Quan sát: thắng random 100% nhưng **chết 93% khi gặp base** — policy học "áp đảo đối thủ yếu",
không học giữ quân. Episode vs random chỉ 38–41 bước, tức là kết thúc khi một bên bị xoá sổ,
không có pha giằng co.

**Quyết định**: vấn đề không phải kiến trúc mà là **tín hiệu thưởng** và **đối thủ quá yếu**.
Hai hướng được mở song song: (a) chỉnh shaping, (b) tạo đối thủ mạnh hơn bằng self-play.

### 3.2 Vòng reward shaping (29–30/11) — tất cả đều là ngõ cụt

| bản | thay đổi so với bản trước | hard | transfer | kết luận |
|---|---|---:|---:|---|
| `mappo_rand_nopen` | bỏ `ATTACK_PENALTY` | 0.695 | 0.291 | bỏ phạt đánh → dám đánh, kill 96%, nhưng death 85% |
| `mappo_rand_dead05` | phạt chết nhẹ −0.5 | 0.042 | 0.195 | học né tránh, bỏ đánh |
| `mappo_rand_focus05` | `FOCUS_SHAPING=0.05` | 0.705 | 0.050 | hard khá, transfer sụp |
| `mappo_rand_focus02` | focus 0.02 | 0.032 | 0.019 | quá yếu để học |
| `mappo_rand_ehp02` | `ENEMY_HP_SHAPING=0.2` | **0.880** | **0.000** | hard tốt nhất batch, easy chết hoàn toàn |
| `mappo_rand_ehp01` | ehp 0.1 | 0.051 | 0.017 | giảm nửa shaping → mất hẳn tác dụng |
| `mappo_rand_adv005` | `ADV_SHAPING=0.005` | 0.365 | 0.014 | không ổn định |
| `mappo_rand_hi` | reward scale cao | 0.192 | 0.191 | phá cân bằng value |
| `mappo_rand_b3025` | đổi ngân sách easy 30/hard 25 | 0.214 | 0.053 | — |
| `mappo_rand_ehp02_nopen` | ehp 0.2 + nopen | 0.347 | 0.254 | hai knob triệt tiêu nhau |
| `mappo_rand_nopen_dead15` | nopen + dead −1.5 | 0.122 | 0.045 | — |
| `mappo_rand_nopen_adv005` | nopen + adv | 0.029 | 0.068 | — |

**Bài học rút ra (được dùng cho mọi quyết định sau):**
1. Mỗi knob shaping riêng lẻ đều có thể đẩy **một** dòng lên rất cao nhưng làm dòng còn lại sụp —
   `ehp02` là ví dụ rõ nhất (hard 0.880, transfer 0.0001). Shaping không phải là "cộng thêm điểm".
2. Chồng từ 2 knob trở lên gần như luôn tệ hơn từng knob (`nopen`+`dead`, `nopen`+`adv`, `ehp`+`nopen`).
3. Vấn đề gốc vẫn là **đối thủ**: random không trừng phạt hành vi chết, nên policy không bao giờ
   học được cách giữ quân.

### 3.3 Vòng self-play / league (30/11 – 01/12) — thất bại ở ngân sách 55 phút

| bản | đối thủ | hard | transfer |
|---|---|---:|---:|
| `mappo_selfplay_default` | self-play | 0.088 | 0.490 |
| `mappo_selfplay_step01` | self-play, step −0.01 | 0.029 | 0.426 |
| `mappo_selfplay_step01_hi` | + khởi tạo mạnh | 0.628 | 0.092 |
| `mappo_selfplay_steppen` | self-play, step −0.005 | 0.150 | 0.783 |
| `mappo_league_default` | league | 0.049 | 0.047 |
| `ippo_selfplay_step01` | IPPO self-play | 0.073 | 0.909 |

Lý do thất bại: self-play trong 55 phút chỉ sinh được vài snapshot, "đối thủ" gần như trùng với
learner → rơi vào **draw equilibrium**: ví dụ `mappo_selfplay_default` hoà 70% ở easy, kill chỉ
0.8–1.4%, nhiều trận chạm trần 500 bước. Không có tín hiệu nào phá được trạng thái "hai bên cùng
đứng yên", và policy hard thậm chí thua base 100%.
**Quyết định**: bỏ self-play khỏi nhánh MAPPO; chỉ quay lại ở §3.7 với vai trò khác (symplay).

### 3.4 Combat preset — bước nhảy đầu tiên (02/12)

Học từ notebook MADDPG của thành viên nhóm: thay vì tự nghĩ shaping, dùng một **preset chiến đấu**
đã được chứng minh:
`ACTION_MASK=True`, `ATK_REWARD=0.4`, `DEAD_PENALTY=-0.2`, `STEP_REWARD=-0.002`,
`APPROACH_COEF=0.4`, `ATTACK_PENALTY=0`.

| bản | đối thủ | hard | transfer |
|---|---|---:|---:|
| `mappo_rand_combat` | random | **0.940** | 0.658 |
| `mappo_rand_combat_b3025` | random, budget 30/25 | 0.822 | 0.643 |
| `mappo_rand_b2035` | random, budget 20/35 | 0.432 | 0.333 |

Từ 0.353 → **0.940** chỉ bằng đổi preset: hard thắng 100% trong **40 bước**, death 60.2%.
Hai quan sát quan trọng:
- `ATK_REWARD=0.4` + `APPROACH_COEF=0.4` biến "đánh và áp sát" thành hành vi mặc định —
  đúng thứ mà shaping thủ công ở §3.2 cố làm nhưng thất bại.
- Dòng transfer 0.658 vẫn là điểm nghẽn, và **ngân sách 25/30 là tối ưu** (đảo thành 30/25 hay 20/35 đều tệ hơn).

**Quyết định**: giữ preset này làm nền cho các bước sau, đồng thời chuyển sang bài toán đối thủ.

### 3.5 Bậc thang đối thủ: heuristic v1 → v2 → v13 → curriculum (02–07/12)

Nhóm tự viết các bot luật (`HeuristicPolicy`, `TacticalHeuristicPolicy`, `TacticalHeuristicV13Policy`
trong `common_env_eval.py`) và dùng chúng làm đối thủ **huấn luyện** (hợp lệ: đây là code của nhóm,
không phải baseline của thầy).

| bản | đối thủ | hard | transfer | ghi chú |
|---|---|---:|---:|---|
| `mappo_heur_combat` | v1 | 0.790 | 0.765 | transfer tốt hơn hẳn random-opponent |
| `mappo_heur2_combat` | v2 | 0.873 | 0.773 | đối thủ mạnh hơn → hard tăng |
| `mappo_heur13_combat` | v13 | 0.701 | 0.603 | **v13 quá mạnh ngay từ đầu** → policy bị đè |
| `mappo_heur13c` | v13 curriculum, không preset | 0.830 | 0.425 | — |
| `mappo_heur13c_combat` | v13 curriculum + preset | **0.956** | 0.721 | đỉnh của nhánh trước teacher |
| `ippo_heur13c` | v13 curriculum, IPPO | 0.914 | 0.404 | critic local yếu hơn rõ rệt |

**Vì sao thêm curriculum**: đưa thẳng v13 làm đối thủ làm S_B *giảm* (0.873 → 0.701) vì policy
chưa có kỹ năng cơ bản đã phải đánh với bot mạnh. Curriculum chia ngân sách train theo thời gian:

| tiến độ train | xác suất gặp v13 | còn lại |
|---|---:|---|
| 0–20% | 15% | random |
| 20–60% | 35% | random |
| 60–100% | 65% | random |

Kết quả: hard 0.830 (không preset) và **0.956** (có preset) — curriculum là **điều kiện cần** để
dùng được đối thủ mạnh. Transfer 0.721 vẫn là điểm yếu duy nhất.

### 3.6 Geometry teacher — bước nhảy thứ hai và là kỷ lục S_B (08/12)

**Ý tưởng**: thay vì shaping thủ công từng knob, viết một **teacher luật** chấm điểm cả 21 hành động
từ 14 đặc trưng hình học của view 13×13 (khoảng cách tới đích, hướng, đồng minh xung quanh,
độ lộ diện, HP mục tiêu, ô xanh, khả năng hồi, …). Teacher **không có tham số học** và là code
nội bộ — hoàn toàn hợp lệ, không liên quan baseline của thầy.

Hàm điểm (rút gọn):

```
injury        = max(0, (0.62 − hp)/0.62)
contact_risk  = exposed·(1 + 1.5·injury) / (1 + ally)
move   = 0.68·progress + 0.6·dx·(1−visible) − 0.04·|dy| + 0.42·ally − 0.28·enemy
         − 1.4·contact_risk + injury·(0.9·recovery + 0.35·green) − 0.065·stay
strike = 1.5 + 0.9·(1 − target_hp) + 0.32·help − 2.0·injury·exposed
score  = strike nếu là action tấn công, ngược lại là move
```

Learner tối ưu thêm một **cross-entropy imitation** với `argmax` của score, trọng số
`GEO_IMIT_WEIGHT` **giảm tuyến tính 0.2 → 0 trong suốt 55 phút** (`GEO_DECAY_FRAC=1`):
teacher là prior ban đầu, không phải giám sát vĩnh viễn.

| bản | thay đổi | hard | transfer |
|---|---|---:|---:|
| **`mappo_geo`** | teacher 0.2, **không** preset | **0.981** | **0.964** |
| `mappo_geo_combat` | teacher 0.2 + combat preset | 0.973 | 0.955 |
| `mappo_geo_imit03` | teacher 0.3 | 0.965 | 0.962 |
| `ippo_geo` | IPPO + teacher | 0.961 | 0.964 |
| `ippo_geo_combat` | IPPO + teacher + preset | 0.966 | 0.963 |

Ba kết luận trực tiếp:
1. **Teacher thay thế được toàn bộ combat preset**: `mappo_geo` bỏ preset nhưng vẫn cao hơn
   `mappo_heur13c_combat` (0.981 vs 0.956) và giảm death hard từ 43.7% xuống **17.8%**.
2. **Teacher + preset là dư thừa và hơi có hại** (`geo_combat` 0.973 < 0.981): hai tín hiệu
   cùng đẩy về "áp sát và đánh", cộng lại làm policy cứng nhắc hơn.
3. Trọng số imitation 0.2 tốt hơn 0.3 (`imit03` 0.965) — teacher nên là gợi ý, không phải chân lý.

`mappo_geo` là **kỷ lục S_B của toàn dự án** và là ứng viên nộp bài tại thời điểm 08/12.

### 3.7 Vòng hậu kỷ lục (10/12) — ba hướng, một hướng thắng

Sau khi đã có kỷ lục, nhóm thử ba nhóm ý tưởng độc lập trên cùng cấu hình `mappo_geo`:

| bản | ý tưởng | hard | transfer |
|---|---|---:|---:|
| `mappo_survival` | shaping kiểu v19: `SURVIVOR_TRADE_WEIGHT=2`, `OUTCOME_BONUS=0.6`, `HP_SWING_WEIGHT=0.8`, `LR_END=5e-5` | 0.938 | 0.936 |
| `mappo_v19tech` | actor fusion 33-dim + 4-quadrant CNN + hard legal mask + warm-start | 0.953 | 0.944 |
| `mappo_v19tech_sym` | + symplay | 0.954 | 0.948 |
| **`mappo_geo_sym`** | **chỉ thêm `SYMPLAY=0.5`** | **0.965** | **0.963** |
| `mappo_geo_sym_floor` | symplay + floor imitation 0.02 | 0.968 | 0.953 |
| `ippo_geo_sym` | IPPO + symplay | 0.964 | 0.954 |

**Vì sao vẫn thử symplay dù nó hơi giảm S_B so với 0.981?** Vì đề bài yêu cầu policy chơi **phe xanh**
khi đánh baseline ở Subtask B, trong khi `mappo_geo` chỉ được train ở phe đỏ. Môi trường có đối xứng
gương nhưng policy vẫn có thể lệch pha theo phe; `SYMPLAY=0.5` huấn luyện cả hai phe nên loại bỏ
rủi ro này. Đây là **đánh đổi có chủ đích**: −0.016 hard (nhỏ hơn khoảng cách giữa các cấu hình
liền kề trong nhánh) để đổi lấy tính bất biến theo phe và sức đối kháng tốt hơn (chứng minh ở §4.6).

Các hướng còn lại bị loại:
- `survival` (0.938): shaping thủ công lại tái diễn lỗi §3.2 — teacher đã cung cấp tín hiệu tốt hơn.
- `v19tech` (0.953) và `v19tech_sym` (0.954): kiến trúc phức tạp hơn nhưng không vượt teacher-imitation
  thuần; thêm 4 thành phần mà S_B vẫn thấp hơn `geo_sym` 0.011 → không xứng chi phí phức tạp.
- `sym_floor` (0.968/0.953): floor 0.02 giúp hard +0.003 nhưng mất 0.010 transfer → không phải bước tiến.

### 3.8 Bảng tổng hợp toàn bộ nhánh

| # | bản | thay đổi chính | hard | transfer | quyết định |
|---|---|---|---:|---:|---|
| 1 | `mappo_rand` | baseline | 0.353 | 0.472 | nền |
| 2 | `mappo_rand_nopen` | bỏ attack penalty | 0.695 | 0.291 | giữ ý "dám đánh" |
| 3 | `mappo_rand_ehp02` | enemy-HP shaping | 0.880 | 0.000 | loại (transfer sụp) |
| 4 | `mappo_selfplay_*`, `mappo_league_*` | self-play/league | 0.03–0.15 | 0.43–0.78 | loại |
| 5 | `mappo_rand_combat` | combat preset | 0.940 | 0.658 | **giữ** |
| 6 | `mappo_heur2_combat` | đối thủ heuristic v2 | 0.873 | 0.773 | giữ ý đối thủ |
| 7 | `mappo_heur13_combat` | đối thủ v13 trực tiếp | 0.701 | 0.603 | loại |
| 8 | `mappo_heur13c_combat` | v13 + curriculum | 0.956 | 0.721 | **giữ** |
| 9 | `mappo_geo` | teacher imitation 0.2 | **0.981** | **0.964** | kỷ lục S_B |
| 10 | `mappo_geo_combat` | teacher + preset | 0.973 | 0.955 | loại (dư thừa) |
| 11 | `mappo_geo_imit03` | teacher 0.3 | 0.965 | 0.962 | loại |
| 12 | `mappo_survival` | shaping kiểu v19 | 0.938 | 0.936 | loại |
| 13 | `mappo_v19tech(_sym)` | kiến trúc v19 | 0.953–0.954 | 0.944–0.948 | loại |
| 14 | **`mappo_geo_sym`** | **teacher 0.2 + symplay 0.5** | 0.965 | 0.963 | **NỘP BÀI** |
| 15 | `mappo_geo_sym_floor` | + floor 0.02 | 0.968 | 0.953 | loại |

---

## 4. Phân tích sâu bản nộp bài — `mappo_geo_sym`

### 4.1 Cấu hình cuối cùng

| thành phần | giá trị |
|---|---|
| Actor | `MAPPOActor` CNN (7→32→32) → FC 256 → 21, dùng chung 81 agent |
| Critic | `CentralCritic` V(o_i, s): local 13×13×7 + global 9×9×7 |
| PPO | rollout 128, γ 0.99, GAE 0.95, lr 3e-4, 4 epoch, minibatch 2048, clip 0.2, entropy 0.01 |
| Thưởng | `STEP_REWARD=0`, `DEAD_PENALTY=-1`, `ATK_REWARD=0.2`, `ATTACK_PENALTY=-0.02`, `APPROACH_COEF=0.05` |
| Đối thủ | `heuristic13_curriculum` (15% / 35% / 65% v13, còn lại random) |
| Teacher | imitation CE, trọng số 0.2 giảm tuyến tính → 0 |
| Symplay | 50% episode hoán đổi red/blue của learner |
| Ngân sách | easy 25 phút + hard 30 phút = **55 phút** |

Lưu ý: bản cuối **không** dùng action mask cứng, **không** dùng combat preset, **không** dùng
reward shaping nào khác. Đây là cấu hình tối giản nhất trong toàn bộ nhánh — mọi thứ dư thừa
đã được loại bằng thực nghiệm.

### 4.2 Symplay hoạt động thế nào

Sau mỗi `reset()`, với xác suất 0.5 nhóm hoán đổi danh sách agent `R, B = B, R`. Vì môi trường
đối xứng gương và observation của blue đã được lật sẵn, **cùng một policy** có thể điều khiển
một trong hai phe mà không cần đổi kiến trúc. Kết quả:
- Learner thấy cả hai vai → không học lệch theo phe đỏ (nơi phần lớn run trước chỉ được train).
- Không tăng tham số, không tăng thời gian đáng kể, không cần đối thủ ngoài.

### 4.3 Kết quả 6 dòng Subtask A

| train → eval | đối thủ | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy → easy | random | 20 | 100% | 0 | 0 | 100.0 | 0.00 | 1620 | 56 |
| easy → easy | base policy | 20 | 100% | 0 | 0 | 99.51 | 33.70 | 2.95 | 189 |
| hard → hard | random | 50 | 100% | 0 | 0 | 99.88 | 0.00 | 4045 | 99 |
| hard → hard | base policy | 50 | 100% | 0 | 0 | 97.80 | 33.14 | 2.95 | 315 |
| easy → hard | random | 50 | 100% | 0 | 0 | 100.0 | 0.00 | 4050 | 58 |
| easy → hard | base policy | 50 | 100% | 0 | 0 | 99.14 | 36.12 | 2.74 | 212 |

- **S_B(hard) = 0.9647**, **S_B(easy→hard) = 0.9630** — hai dòng gần như bằng nhau, tức là
  không có hiện tượng "đánh đổi setting" như các bản shaping trước.
- Thắng 100% cả 6 dòng, kể cả dòng khó nhất (transfer vs base).
- Điểm yếu duy nhất: death 33–36% khi gặp base — mức trung bình của nhánh, cao hơn `mappo_geo` (17.8%).

### 4.4 So với kỷ lục S_B `mappo_geo`

| | `mappo_geo` | `mappo_geo_sym` |
|---|---:|---:|
| S_B hard | **0.981** | 0.965 |
| S_B transfer | **0.964** | 0.963 |
| kill hard vs base | 98.3% | 97.8% |
| death hard vs base | **17.8%** | 33.1% |
| len hard vs base | 261 | 315 |
| train cả 2 phe | không | **có** |

Chênh lệch hard 0.016 là mức nhỏ so với khoảng cách giữa các cấu hình liền kề trong nhánh
(0.02–0.05), và ở dòng transfer gần như không có khác biệt (0.963 vs 0.964). Đổi lại,
`geo_sym` không phụ thuộc phe.

### 4.5 Đối kháng trực tiếp — bảng 12×12

`mappo_geo_sym` tham gia giải round-robin 12 model (11 bản mạnh nhất của nhóm + QMIX v19 của nhóm
khác, chỉ dùng để **đánh giá**), mỗi cặp 50 trận:

| `mappo_geo_sym` vs | W/D/L | K/D |
|---|---|---:|
| `mappo_geo` | **49/1/0** | 1.20 |
| `mappo_heur13c_combat` | 44/1/5 | 1.11 |
| `qtran_floor_b16` | 41/0/9 | 1.12 |
| `mappo_geo_combat` | 40/2/8 | 1.19 |
| `ippo_geo` | 37/0/13 | 1.12 |
| `mappo_geo_imit03` | 33/3/14 | 1.04 |
| `mappo_geo_sym_floor` | 31/4/15 | 1.04 |
| `ippo_geo_combat` | 26/3/21 | 1.03 |
| `qmix_v19` | 26/3/21 | 1.01 |
| `maddpg_selfplay` | 50/0/0 | 4.36 |
| `vdn_geo_shaping` | 50/0/0 | 1.61 |
| **tổng** | **—** | **mean S_B 0.746, hạng 1/12** |

`mappo_geo_sym` là **model duy nhất không thua bất kỳ đối thủ nào** trong giải; `mappo_geo` cùng
cấu hình nhưng không symplay xếp hạng 9/12 (thua `geo_sym` 0–49).

### 4.6 Vì sao chọn `mappo_geo_sym` chứ không phải `mappo_geo`

Ba lý do, theo thứ tự quan trọng:

1. **Sức đối kháng trực tiếp**: 12×12 cho thấy `geo_sym` vô địch, còn `geo` thua chính nó 1–49.
   Subtask B chấm bằng đấu với baseline chứ không phải bằng S_B của A, nên chỉ số đấu tay đôi
   có trọng lượng cao hơn.
2. **Bất biến theo phe**: Subtask B chạy policy của mình ở **phe xanh**; `geo` chỉ học phe đỏ.
   `geo_sym` train cả hai phe nên loại bỏ rủi ro lệch pha.
3. **Chênh lệch S_B nhỏ và chỉ ở dòng hard**: 0.965 vs 0.981 trên cùng eval seed; dòng transfer
   gần như bằng nhau (0.963 vs 0.964). Đây không phải mất mát thực chất.

### 4.7 Điểm mạnh

- Cấu hình tối giản, dễ tái lập: chỉ teacher 0.2 + curriculum + symplay; không preset, không shaping,
  không kiến trúc đặc biệt → ít rủi ro khi chạy lại trên notebook đã freeze.
- Kết thúc trận nhanh (56–99 bước vs random, 189–315 bước vs base) → ít bước chết vô ích.
- Không phụ thuộc phe, không phụ thuộc layout easy/hard.
- Train đúng 55/60 phút, có biên an toàn.

### 4.8 Hạn chế

- Death vs base 33–36%: vẫn còn "đánh đổi quân" — teacher ưu tiên dứt điểm hơn giữ quân.
- Biên thắng trước đối thủ mạnh mỏng: 26–21 trước `qmix_v19`, 33–14 trước `mappo_geo_imit03`;
  chưa có cơ chế nào đảm bảo thắng cách biệt trước một policy cùng họ được train tốt hơn.
- Symplay làm policy "trung tính" hơn, nên không tối ưu tuyệt đối cho vai đỏ mà eval A dùng.
- Không có curriculum cho teacher (trọng số giảm tuyến tính theo thời gian, không theo kỹ năng).

---

## 5. Negative results và bài học

| thử nghiệm | kết quả | bài học |
|---|---|---|
| Shaping từng knob (focus, ehp, adv, dead) | 1 dòng đạt 0.7–0.88, dòng kia sụp về 0 | shaping đơn lẻ tạo "policy một setting" |
| Chồng ≥2 knob shaping | 0.03–0.35 | các tín hiệu triệt tiêu nhau |
| Self-play / league ở 55 phút | 0.03–0.15 | thiếu đa dạng đối thủ → gradient ~0 |
| v13 trực tiếp, không curriculum | 0.701 | đối thủ mạnh quá sớm làm hỏng học |
| Combat preset + teacher | 0.973 < 0.981 | hai tín hiệu cùng hướng là dư thừa |
| Imitation 0.3 | 0.965 < 0.981 | teacher nên là prior, không phải chân lý |
| Survival shaping kiểu v19 | 0.938 | teacher đã tốt hơn shaping thủ công |
| Kiến trúc v19 (fusion + quad + legal mask) | 0.953 | phức tạp không thắng được tín hiệu tốt |
| Symplay + floor 0.02 | +0.003 hard / −0.010 transfer | floor không sửa được điểm yếu cốt lõi |

Bài học xuyên suốt: trong bài toán này, **chất lượng tín hiệu huấn luyện (đối thủ + teacher) quan
trọng hơn kiến trúc và shaping**. Mọi bước nhảy lớn (0.35 → 0.94 → 0.96 → 0.98) đều đến từ việc
đổi *nguồn tín hiệu*, không phải từ thêm tham số.

---

## 6. Hướng phát triển

1. **Curriculum cho teacher**: giảm trọng số imitation theo kỹ năng (win-rate) thay vì theo thời gian.
2. **Teacher mạnh hơn cho pha giữ quân**: death 17.8% của `mappo_geo` cho thấy teacher hiện tại
   vẫn có thể cải thiện thêm nếu thêm hạng tử "rút lui khi HP thấp" vào `strike`.
3. **Champion gate**: chỉ nhận snapshot mới nếu thắng snapshot cũ trên N episode — cách duy nhất
   để symplay không bị "trung tính hoá" policy.
4. **Đối thủ đa dạng hơn**: league gồm chính các bản `geo_imit03`, `ippo_geo_combat` để policy
   không bị overfit vào một họ đối thủ.

---

## Phụ lục A — cấu hình các mốc chính

| tham số | `mappo_rand` | `mappo_rand_combat` | `mappo_heur13c_combat` | `mappo_geo` | `mappo_geo_sym` |
|---|---|---|---|---|---|
| `OPPONENT_MODE` | random | random | heuristic13_curriculum | heuristic13_curriculum | heuristic13_curriculum |
| `ATK_REWARD` | 0.2 | 0.4 | 0.4 | 0.2 | 0.2 |
| `DEAD_PENALTY` | −1.0 | −0.2 | −0.2 | −1.0 | −1.0 |
| `STEP_REWARD` | 0.0 | −0.002 | −0.002 | 0.0 | 0.0 |
| `APPROACH_COEF` | 0.05 | 0.4 | 0.4 | 0.05 | 0.05 |
| `ATTACK_PENALTY` | −0.02 | 0.0 | 0.0 | −0.02 | −0.02 |
| `ACTION_MASK` | false | true | true | false | false |
| `GEO_IMIT_WEIGHT` | — | — | — | 0.2 | 0.2 |
| `SYMPLAY` | — | — | — | — | 0.5 |
| S_B hard | 0.353 | 0.940 | 0.956 | **0.981** | 0.965 |
| S_B transfer | 0.472 | 0.658 | 0.721 | 0.964 | 0.963 |

## Phụ lục B — nguồn số liệu

- Bảng xếp hạng và kết quả 6 dòng: `reports/experiments.md`.
- Phân tích từng bản: `reports/analysis_<tên_bản>.md`.
- Bảng đấu 12×12: `reports/tournament_round_robin.md`.
- Training curves: `experiments/mappo_geo_sym/output/mappo_training_curves.png`.
- Mã nguồn: `notebooks/src/mappo_models.py`, `mappo_train.py`, `geometry_teacher.py`,
  `common_env_eval.py`, `common_config.py`.
