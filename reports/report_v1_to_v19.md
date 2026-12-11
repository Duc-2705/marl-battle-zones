# Hành trình Nghiên cứu & Cải tiến Value-Based MARL cho Battle-Zones (`v1 → v19`)

Báo cáo tổng hợp toàn bộ lộ trình 19 phiên bản phát triển nhánh **Value-Based MARL** cho môi trường MAgent2 **Battle-Zones** (`45×45` grid, `81v81`, quan sát cục bộ `(13, 13, 7)`, `21` hành động).

## Tổng quan & Quy chế thực nghiệm

- **Thuật toán thuần nhất:** Mỗi phiên bản chỉ sử dụng **1 thuật toán Value-Based duy nhất** — **VDN [5]** ở giai đoạn `v1–v17` và tổng quát hóa lên **QMIX [6] CTDE** ở giai đoạn `v18–v19`.
- **Ngân sách huấn luyện:** Tổng thời gian train Easy + Hard luôn giữ trong mức `≤ 55.0 phút` trên Kaggle GPU (dưới trần `60 phút` quy định; không tính thời gian đánh giá).
  - `v1–v14`: `25.0 phút Easy + 30.0 phút Hard`
  - `v15–v18`: `18.0 phút Easy + 37.0 phút Hard`
  - `v19`: `18.5 phút Easy + 36.5 phút Hard` (`3296.77s = 54.95 phút`)
- **Thực thi phi tập trung & Đánh giá chuẩn:** Mọi mô hình xuất TorchScript `(N, 13, 13, 7) → (N, 21)` chỉ sử dụng quan sát cục bộ khi suy luận (trạng thái toàn cục `env.state(team=...)` nếu dùng chỉ phục vụ tầng trộn lúc huấn luyện). Staff `base_policy` **chỉ dùng cho khâu đánh giá Subtask A** tại `EVAL_SEED = 2026_12_16` (`20` trận `Easy → Easy`, `50` trận `Hard → Hard`, `50` trận `Easy → Hard`).

---

## Phần 1: Bảng tổng hợp tiến hóa `v1 → v19` (Subtask A vs Staff `base_policy`)

> Tất cả các phiên bản từ `v1` đến `v19` đều đạt **100% (120/120 trận)** trước `Random` (`v14–v19` giữ **`0.0%` death** trước Random). Công thức chấm điểm cho từng kịch bản:
> $$S = 0.8(W + 0.5D) + 0.001(100 + \text{kill\%} - \text{death\%})$$

| Ver | Tên phiên bản | Thuật toán / Ngân sách | Easy → Easy (20) | Hard → Hard (50) | Easy → Hard (50) | Điểm H→H | Trạng thái / Cột mốc chính |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **v1** | `Geometry_Guidance` | VDN, MLP (`25+30p`) | 14/20 (`0.6636`) | 39/50 (`0.7323`) | 38/50 (`0.7218`) | `0.7323` | Đưa đặc trưng hình học hành động + Geometry Teacher dẫn đường |
| **v2** | `Safe_Retreat` | VDN, MLP (`25+30p`) | 6/20 (`0.3341`) | 21/50 (`0.4346`) | 26/50 (`0.5163`) | `0.4346` | **Thất bại:** Ưu tiên rút lui sớm làm vỡ đội hình |
| **v3** | `Outcome_Training` | VDN, MLP (`25+30p`) | 18/20 (`0.8385`) | 44/50 (`0.8274`) | 46/50 (`0.8559`) | `0.8274` | Reward đổi quân/kết quả + decay guidance + self-play |
| **v4** | `Engagement_Replay` | VDN, MLP (`25+30p`) | **20/20** (`0.9154`) | **50/50** (`0.9428`) | 49/50 (`0.9042`) | `0.9428` | **Đột phá 1:** Replay ưu tiên cửa sổ 4 bước có thương vong |
| **v5** | `Adaptive_Self_Play` | VDN, MLP (`25+30p`) | *Hủy* | *Hủy* | *Hủy* | — | Phiên chạy Kaggle bị hủy giữa chừng, không xuất kết quả |
| **v5.5** | `Movement_Feasibility` | VDN + aux (`25+30p`) | 19/20 (`0.8851`) | 48/50 (`0.8935`) | 36/50 (`0.6949`) | `0.8935` | **Hụt so với v4:** Nhánh phụ dự đoán va chạm gây nhiễu gradient |
| **v6** | `Opponent_Curriculum` | VDN, MLP (`25+30p`) | 16/20 (`0.7533`) | 28/50 (`0.5589`) | 33/50 (`0.6444`) | `0.5589` | **Hụt mạnh:** Đổi đối thủ đột ngột theo lịch cứng làm sập Q-value |
| **v7** | `Local_Trade` | VDN + aux (`25+30p`) | 14/20 (`0.6709`) | 41/50 (`0.7701`) | 35/50 (`0.6659`) | `0.7701` | **Hụt so với v4:** Aux đổi quân cục bộ 3 ô gây nhiễu TD |
| **v8** | `Exploration_Decay` | VDN, MLP (`25+30p`) | **20/20** (`0.9231`) | **50/50** (`0.9610`, 38.7%d) | 41/50 (`0.7785`) | **`0.9610`** | Giảm exploration `10%→2%`: H→H death thấp nhất nhưng `E→H` yếu |
| **v9** | `Q_Guided_Exploration` | VDN, MLP (`25+30p`) | 19/20 (`0.8809`) | 30/50 (`0.5906`) | 45/50 (`0.8435`) | `0.5906` | **Hụt mạnh:** Khám phá trong top-3 Q làm kẹt cực trị địa phương |
| **v10** | `Spatial_Q` | VDN + patch CNN (`25+30p`) | **20/20** (`0.9206`) | 37/50 (`0.7065`) | 29/50 (`0.5771`) | `0.7065` | **Hụt mạnh:** Trích patch cho từng hành động làm phình mạng |
| **v11** | `Tactical_Dueling` | VDN Dueling, `F=26`, `N=3` | **20/20** (`0.9349`, L=44.0) | **50/50** (`0.9300`) | 49/50 (`0.9111`) | `0.9300` | **Đột phá 2:** Dueling Q + 3-step TD + Aux $r_{\text{ind}}$ + League |
| **v12** | `Flank_Flow` | VDN Dueling, `F=28`, `N=3` | **20/20** (`0.9328`) | **50/50** (`0.9371`, L=67.6) | **50/50** (`0.9338`) | `0.9371` | **Lần đầu 120/120 vs Staff**; thêm `cautious` & `D_asym=1.25` |
| **v13** | `Cannae_Dueling` | VDN Dueling, `F=30`, `N=3` | 19/20 (`0.8789`) | **50/50** (`0.9578`, 41.3%d) | 47/50 (`0.8749`) | `0.9578` | Mở cánh + vùng hồi máu; `D_asym=1.45` quá thụ động làm rớt Easy |
| **v14** | `Vanguard_Dueling` | VDN Dueling, `F=32`, `N=3` | **20/20** (`0.9434`, L=41.0) | **50/50** (`0.9412`, L=44.1) | **50/50** (`0.9433`, L=50.2) | `0.9412` | **120/120, 100% kill, ~45 bước**; thêm hướng tâm địch & thoát tường |
| **v15** | `Ranked_Vanguard` | VDN Dueling, `F=33`, `18+37p` | **20/20** (`0.9510`, 48.8%d) | **50/50** (`0.9371`, 62.4%d) | **50/50** (`0.9514`, 48.2%d) | `0.9371` | Chống overkill phi tập trung (`priority_attack_support`) + `18+37p` |
| **v16** | `SymPlay_Vanguard` | VDN Dueling, `F=33`, SymPlay | **20/20** (`0.9464`) | **50/50** (`0.9522`, 47.1%d) | **50/50** (`0.9496`) | `0.9522` | **Đột phá 3:** Train/val luân phiên 50/50 RED/BLUE (`SymPlay`) |
| **v17** | `Apex_Vanguard` | VDN Dueling, `F=33`, SymPlay | **20/20** (**`0.9544`**, 45.6%d) | **50/50** (**`0.9528`**, 47.1%d) | **50/50** (**`0.9509`**, 49.0%d) | `0.9528` | **Đỉnh Subtask A nhánh VDN** (TB `0.9527`); `blind_retreat` an toàn tường |
| **v18** | `QMIX_Spatial_Vanguard` | **QMIX CTDE** + 4Q-CNN, `F=33` | **20/20** (`0.9470`, L=84.7) | **50/50** (`0.9500`, 100%k, L=39.6) | **50/50** (`0.9508`, L=77.3) | `0.9500` | **Đột phá 4:** Thuần QMIX (thỏa IGM) + Spatial CNN 4 góc; đè `v17` `32–2–14` |
| **v19** | `QMIX_Apex_Spatial_Vanguard` | **QMIX CTDE** + 4Q-CNN, `18.5+36.5p` | **20/20** (`0.9467`, **100%k, L=38.9**) | **50/50** (`0.9506`, **100%k, L=38.3**) | **50/50** (`0.9506`, **100%k, L=39.9**) | **`0.9506`** | **Bản chốt vô địch:** 100% kill & `<40` bước cả 6/6; thắng `v18`, `v17`, `v15` |

---

## Phần 2: Diễn biến chi tiết theo 4 giai đoạn — Phát hiện gì & Sửa gì?

### Giai đoạn 1 (`v1 → v4`): Xây nền biểu diễn hình học & Replay giao tranh

- **`v1` (`VDN_Geometry_Guidance`):**
  - *Phát hiện:* Mạng CNN thô từ starter học rất chậm trên bàn cờ `81v81` vì mọi agent phải tự học lại luật va chạm, tầm đánh và hướng tiếp cận trên 21 hành động rời rạc.
  - *Giải pháp:* Biểu diễn từng hành động bằng vector đặc trưng hình học cục bộ (`ActionFeatures`) kết hợp dẫn đường từ Geometry Teacher và đối thủ scripted → đạt `78%` win Hard (`0.7323`), nhưng tỉ lệ mất quân còn cao (`~89–93%`).
- **`v2` (`VDN_Geometry_Safe_Retreat` — bài học thất bại quan trọng):**
  - *Thử nghiệm & Phát hiện:* Dùng nhánh điểm teacher riêng để ép agent rút lui khi thấp máu khiến tỉ lệ thắng Hard **tụt mạnh xuống còn `42%` (`0.4346`)**. Quan sát thực tế cho thấy rút lui sớm làm mỏng tuyến đầu, mất hỏa lực tập trung và để đối thủ truy sát từng quân → **loại bỏ hoàn toàn cơ chế ép rút lui sớm**.
- **`v3` (`VDN_Geometry_Outcome_Training`):**
  - *Giải pháp:* Thêm phần thưởng sống sót / đổi quân (`survivor_trade`) + thưởng kết cục cuối trận (`outcome_bonus`), hạ dần dẫn đường teacher (`guidance_decay`) để RL tự vượt teacher, và bổ sung self-play → nâng tỉ lệ thắng lên `88–92%` (`0.8274–0.8559`).
- **`v4` (`VDN_Geometry_Engagement_Replay`):**
  - *Phát hiện:* Trong mỗi ván 100–250 bước, phần lớn frame đầu là di chuyển tiếp cận không giao tranh; lấy mẫu replay đều khiến các bước đổi mạng quyết định bị loãng.
  - *Giải pháp:* Thiết kế **`EngagementReplay`** gắn cờ cửa sổ **4 bước ngay trước mỗi lần có thương vong (`casualty_window = 4`)** và ưu tiên lấy mẫu trong mỗi batch → bước nhảy vọt lên **`20/20` Easy, `50/50` Hard (`0.9428`), `49/50` Easy→Hard**.

---

### Giai đoạn 2 (`v5 → v10`): Thử nghiệm thăm dò, nhận diện các "cạm bẫy" & bài học Exploration

- **`v5.5` (`Movement_Feasibility`) & `v7` (`Local_Trade`):**
  - *Phát hiện:* Thêm auxiliary loss dự đoán va chạm ô đích (`v5.5`: `0.8935`) hoặc dự đoán đổi quân cục bộ trong bán kính 3 ô (`v7`: `0.7701`) đều cho kết quả **thấp hơn `v4` (`0.9428`)**.
  - *Bài học:* Tín hiệu phụ trợ phải gắn trực tiếp với lợi ích hành động cá nhân ($r_{\text{ind}}$); các bài toán dự đoán phụ khác pha làm nhiễu biểu diễn Q chung.
- **`v6` (`Opponent_Curriculum`) & `v9` (`Q_Guided_Exploration`):**
  - *Phát hiện:* Thay đổi đối thủ đột ngột theo mốc cứng (`v6`: `0.5589`) tạo cú sốc phân phối làm sập Q-value; còn giới hạn hành động khám phá trong top-3 Q (`v9`: `0.5906`) khiến policy mất đa dạng và kẹt cực trị địa phương.
- **`v8` (`Exploration_Decay`):**
  - *Phát hiện & Giải pháp:* Giữ khám phá ngẫu nhiên `10%` liên tục khi gặp đối thủ mạnh làm quân tuyến đầu tự phá đội hình; giảm dần exploration `10% → 2%` giúp `Hard → Hard` đạt **`0.9610` (`38.7%` death)**.
  - *Hạn chế phát hiện:* `v8` bị khớp cục bộ vào lối đánh chậm/thụ động (`Easy → Hard` rơi xuống `41/50 = 0.7785`, độ dài TB `237` bước), và khi đấu đối kháng Hard với các thế hệ cơ động về sau (`v16`, `v17`, `v18`) đều thua trắng **`0–24`**.
- **`v10` (`Spatial_Q` thô):**
  - *Phát hiện:* Trích patch không gian riêng cho cả 21 hành động làm mạng nặng nề, giảm mạnh số bước cập nhật trong cùng quỹ thời gian 55 phút → `Hard → Hard` rơi xuống `37/50` (`0.7065`). Bài học này trở thành tiền đề để thiết kế **Shared 4-Quadrant CNN** gọn nhẹ ở `v18` (chỉ chạy CNN đúng 1 lần mỗi agent thay vì 21 lần).

---

### Giai đoạn 3 (`v11 → v17`): Tái thiết kế Dueling VDN, Chiến thuật đội hình & Đối xứng phe (`SymPlay`)

- **`v11` (`Tactical_Dueling`):**
  - *Giải pháp:* Đại tu toàn bộ sang **Dueling Q-Network** (`value_head` + `adv_head` + `aux_head` học trực tiếp $r_{\text{ind}}$), **`N_STEP = 3`** tăng độ sâu gán tín dụng, `FEATURE_DIM = 26`, và league pha trộn scripted bots + snapshots → rút ngắn mạnh thời gian kết liễu Staff xuống còn `44` bước (`E→E: 0.9349`, `H→H: 0.9300`).
- **`v12` (`Flank_Flow`):**
  - *Giải pháp:* Thêm đặc trưng mật độ làn (`lane_crowding`) và sải bước (`move_span`, `F=28`) chống tắc nghẽn đội hình, bổ sung bot `cautious`, đặt `DEATH_ASYMMETRY = 1.25` → **cột mốc lần đầu thắng tuyệt đối 120/120 vs Staff**.
- **`v13` (`Cannae_Dueling`) & `v14` (`Vanguard_Dueling`):**
  - *Phát hiện ở `v13`:* Bổ sung giãn cánh (`flank_expand`) + thưởng/phạt vùng hồi máu giúp `H→H` đạt `0.9578` (`41.3%` death), nhưng `DEATH_ASYMMETRY = 1.45` quá lớn làm `E→E` (`19/20`) và `E→H` (`47/50`) mất ổn định và kéo dài trận tới `249.3` bước.
  - *Sửa ở `v14`:* Hạ `DEATH_ASYMMETRY → 1.35`, thêm hướng tâm địch (`enemy_com_align`) và thoát tường (`wall_escape`, `F=32`), tách sàn ranking loss riêng cho lúc thấy địch (`combat`) và chưa thấy địch (`blind`) → lấy lại **120/120, 100% kill, kết liễu gọn ~41–50 bước**.
- **`v15` (`Ranked_Vanguard`):**
  - *Phát hiện:* Dù biết tập trung hỏa lực vào địch yếu máu, nhiều quân đứng cạnh nhau vẫn cùng bắn vào 1 mục tiêu sắp chết gây lãng phí sát thương (overkill); đồng thời pha Easy cần ít thời gian hội tụ hơn Hard.
  - *Giải pháp:* Bổ sung cơ chế **xếp hạng ưu tiên tấn công phi tập trung không cần giao tiếp** (`priority_attack_support`, `ranked_overkill`, `is_redundant`, `F=33`) và phân bổ lại ngân sách thành **`18p Easy + 37p Hard`** → `E→E: 0.9510`, `E→H: 0.9514`.
  - *Phát hiện mới:* Huấn luyện 100% ở phe RED tạo thiên lệch phe, trong khi `DEATH_ASYMMETRY = 1.38` làm `v15` có xu hướng lùi/kiting quá mức trên Hard (`H→H` death `62.4%`).
- **`v16` (`SymPlay_Vanguard`):**
  - *Giải pháp:* Áp dụng **huấn luyện và validation luân phiên 50/50 hai phe RED/BLUE (`SymPlay`)** với quan sát gương và `env.state(team=my_team)`, hạ `DEATH/HP_ASYMMETRY = 1.18 / 1.12`, thêm `backline_retreat_pen` → `H→H` giảm death từ `62.4% → 47.1%` (`0.9522`), và thắng toàn bộ các thế hệ cũ trong đấu nội bộ (`14–1–9` vs `v15`, `18–1–5` vs `v14`, `21–1–2` vs `v13`, `21–0–3` vs `v12`, `24–0–0` vs `v8`).
- **`v17` (`Apex_Vanguard` — Đỉnh cao nhánh VDN):**
  - *Phát hiện ở `v16`:* `blind_retreat_pen` xung đột với `wall_escape` khi xuất phát gần biên bản đồ khiến `H→H` kéo dài `154` bước.
  - *Giải pháp:* Thêm điều kiện khóa an toàn tường (`wall_escape <= 0.05`) cho `blind_retreat_pen`, nâng cấp teacher sang `vanguard_aggressive_scores`, hạ `DEATH/HP_ASYMMETRY = 1.15 / 1.10`, `VAL_INTERVAL = 180s` → lập **kỷ lục Subtask A nhánh VDN** (`E→E: 0.9544`, `H→H: 0.9528`, `E→H: 0.9509`, TB `0.9527`), thắng trực tiếp **`v17 vs v16` = `25–3–20` (`0.5427` / 48 trận)**.
  - *Giới hạn cuối của VDN:* (1) Tổng tuyến tính đều $\frac{1}{N}\sum Q_i$ không phân bổ được tín dụng động giữa tiền tuyến và tuyến sau; (2) 33 đặc trưng thủ công thiếu ngữ cảnh không gian 2D; (3) Khi gặp lối đánh kiter (`v15`), `v17` bị khắc chế (`7–1–16`).

---

### Giai đoạn 4 (`v18 → v19`): Đột phá sang thuần QMIX [6] CTDE + Spatial CNN & Hoàn thiện bản chốt

- **`v18` (`QMIX_Spatial_Vanguard`):**
  - *Ablation chống sập mô hình trước khi train chính thức:* Thử nghiệm ban đầu với biến thể `ResQMIX` có bias trạng thái không giới hạn $b_2(s)$ cho thấy $b_2(s)$ hấp thụ hết tín hiệu TD làm policy mất động lực học.
  - *Giải pháp QMIX thuần CTDE:* Thiết kế **`QMIXMixer` thỏa chính xác điều kiện đơn điệu IGM** ($\frac{\partial Q_{\text{tot}}}{\partial Q_i} > 0$ với quân sống và $= 0$ với quân chết) với trọng số trộn dương bị chặn $w_i(u_i, s) \in [0.80, 1.25]$ chuẩn hóa theo số quân sống, điều kiện hóa bởi vector trạng thái toàn cục 17 chiều `env.state(team=...)` (chỉ dùng lúc huấn luyện) + bias giới hạn $0.10 \tanh(V(s))$.
  - *Kiến trúc không gian 2D hiệu quả:* Gắn nhánh **Shared Spatial CNN 4 góc phần tư (`Conv2d 7→16→24→32` + 2×2 quadrant pooling)** vào `AgentQ`, vừa giữ được định hướng không gian 2D vừa nhẹ để xuất TorchScript động chuẩn xác.
  - *Curriculum chống kiting:* Bổ sung bot thứ 4 (`kiter`) + curriculum 4 giai đoạn mượt + `REPLAY_BATCH_SIZE = 24`.
  - *Kết quả đột phá:* Trong đấu đối kháng nội bộ 48 trận Hard, **`v18` thắng áp đảo nhà vô địch VDN `v17` với tỉ số `32–2–14` (`0.6548`)** trên cả 2 bộ seed độc lập! Telemetry cho thấy `v18` vượt trội ở focus-fire (`wk: 87.6% vs 84.5%`), áp sát tuyến sau (`back_cls: 82.1% vs 77.7%`), và độ mở cánh (`y_std: 8.11 vs 7.86`).
  - *3 nút cổ chai phát hiện từ phân tích `v18`:*
    1. **Validation không dừng (`non-stationary`):** `evaluate_internal` đưa `latest_snap` (đối thủ mạnh dần theo thời gian) vào cùng điểm chấm chọn `best_state` → tạo thiên lệch giữ lại checkpoint sớm yếu hơn.
    2. **Lịch decay pha Easy chưa co tỉ lệ:** Các mốc `35k/42k/16k` bước dùng chung cho cả Easy (18p) và Hard (37p) khiến pha Easy chưa kịp hội tụ hết (`E→E: 84.7` bước, `E→H: 77.3` bước).
    3. **Chết sớm 10 bước đầu (`d@fc+10`):** Đo trực tiếp với `base_policy` chỉ ra từ bước `fc+11` về cuối `v18` chết ít hơn `v17` `-3.9%`, nhưng 10 bước đầu giao tranh chết nhiều hơn `+7.4%` vì tuyến đầu mở rộng nên hơi mỏng.
- **`v19` (`QMIX_Apex_Spatial_Vanguard` — Phiên bản chốt nộp bài):**
  - *Ablation sàng lọc trên GPU trước khi chốt:* Thử nghiệm kiểm chứng cho thấy **AMP FP16 + lưu obs `uint8`** không làm nhanh hơn (`58.5` vs `62.8 step/s` do nút cổ chai nằm ở bước môi trường CPU) và phạt thêm `iso_dive_pen` làm giảm hiệu quả đối kháng → **loại bỏ cả hai** để giữ thiết kế FP32 chuẩn xác và sạch.
  - *4 nâng cấp đúng gốc được giữ lại:*
    1. **Validation 100% tĩnh (12 trận trên 4 bot) + Cổng thăng hạng King-of-the-Hill (4 trận H2H trực tiếp với `best_model`)**, kiểm tra mỗi `150s`.
    2. **Co lịch trình riêng cho pha Easy (`EASY_STEP_SCALE = 0.55`, ngân sách `18.5p Easy + 36.5p Hard`)**.
    3. **Điểm ngọt bất đối xứng cho QMIX:** `DEATH_ASYMMETRY = 1.22`, `HP_ASYMMETRY = 1.15` (cải thiện mật độ tiền tuyến và giảm tử vong sớm 10 bước đầu).
    4. **Tỉ lệ phe `60% RED / 40% BLUE` (`ep_idx % 5 in (1, 3)` → BLUE):** Bám sát phe chấm thi RED ở cả Subtask A và Subtask B mà vẫn giữ đủ 40% BLUE để bảo toàn tính đối xứng gương.
  - *Kết quả chốt hạ:*
    - **Subtask A (`3296.77s = 54.95 phút`):** **120/120 Random (`0.0%` death)** + **120/120 Staff `base_policy`**, **lần đầu đạt `100.00%` kill và quét sạch dưới 40 bước trên cả 6/6 kịch bản** (`E→E: 38.85` bước `0.9467`, **`H→H: 38.30` bước, `49.36%` death, `0.9506`**, `E→H: 39.86` bước, `49.38%` death, `0.9506`, trọng số **`0.9500`**).
    - **Đấu đối kháng nội bộ (Hard):** **Thắng trực tiếp `v18` (`27–0–21`, `0.5526` / 48 trận)** với lợi thế mật độ tiền tuyến (`front_net +0.55 vs +0.47`), **đè bẹp `v17` (`35–0–13`, `0.6904` / 48 trận — cầm RED thắng ngược `13–0–11`)**, **lật kèo hoàn toàn trước lối đánh kiter `v15` (`14–3–7`, `0.6178`, tăng `+0.184` so với `v18`)**, và áp đảo `v14` (`22–1–1`, `0.8649`).

---

## Phần 3: Tại sao đang ở đỉnh VDN (`v17`) lại nâng cấp sang QMIX (`v18–v19`)?

Đây là câu hỏi kiến trúc cốt lõi — chuyển từ VDN (`v17`) sang QMIX (`v18–v19`) **không phải là nhảy sang một hướng khác rời rạc**, mà là **bước tổng quát hóa tự nhiên và trực tiếp nhất trong cùng họ Value-Based CTDE**.

### 1. Mối liên hệ toán học chặt chẽ giữa VDN và QMIX

Cả VDN [5] và QMIX [6] đều hoạt động theo khung **CTDE** *(Centralized Training with Decentralized Execution)* và đều dựa trên điều kiện **IGM (Individual-Global-Max)**:

$$\arg\max_{\mathbf{u}} Q_{\text{tot}}(\boldsymbol{\tau}, \mathbf{u}) = \begin{pmatrix} \arg\max_{u_1} Q_1(\tau_1, u_1) \\ \vdots \\ \arg\max_{u_N} Q_N(\tau_N, u_N) \end{pmatrix}$$

Điểm khác nhau duy nhất nằm ở hàm trộn $Q_{\text{tot}}$ lúc huấn luyện:

- **VDN (`v1–v17`):** Trộn cộng tuyến tính đều, hoàn toàn mù trước trạng thái toàn cục $s$:
  $$Q_{\text{tot}}^{\text{VDN}} = \frac{1}{N} \sum_{i=1}^{N} Q_i(\tau_i, u_i)$$
- **QMIX (`v18–v19`):** Giữ nguyên toàn bộ mạng cục bộ `AgentQ`, chỉ nâng cấp tầng trộn dùng **trạng thái toàn cục $s$ (`env.state(team=...)`)** với trọng số dương $w_i > 0$:
  $$Q_{\text{tot}}^{\text{QMIX}} = \frac{1}{N} \sum_{i=1}^{N} w_i(u_i, s)\, Q_i(\tau_i, u_i) + V(s), \qquad w_i(u_i, s) > 0$$

👉 **Nói cách khác, VDN chính là trường hợp đặc biệt suy biến của QMIX** khi cố định $w_i \equiv 1$ và $V(s) \equiv 0$. Khi suy luận thực tế (test), tầng trộn được loại bỏ hoàn toàn và các agent vẫn chạy chung một mạng cục bộ `AgentQ` y hệt nhau.

### 2. Vì sao cần vượt qua trần VDN sau `v17`?

1. **Kế thừa 100% tri thức `v1–v17`:** Toàn bộ hệ thống 33 đặc trưng hình học, Dueling heads, 3-step TD, `EngagementReplay`, `Ranked-Overkill`, và `SymPlay` từ `v1–v17` đều được giữ nguyên làm thân `AgentQ` cho `v18–v19`. Chỉ khi đã tối ưu VDN tới giới hạn ở `v17`, ta mới tách bạch và nhìn rõ nút cổ chai nằm ở bản thân hàm trộn tuyến tính.
2. **Giải bài toán phân bổ tín dụng động trên đội hình `81v81`:** Ở mỗi thời điểm giao tranh, chỉ có ~15–20 quân tiền tuyến đang trực tiếp đấu sát thương quyết định thắng thua, còn phần lớn quân còn lại đang cơ động phía sau. VDN bắt buộc gán trọng số cứng `1/81` như nhau cho mọi agent và không biết bức tranh toàn cục (tổng HP hai bên, độ dãn đội hình, vị trí so với vùng hồi máu). QMIX dùng `env.state` (chỉ trong pha train) để cấp trọng số dương $w_i \in [0.80, 1.25]$ (chuẩn hóa theo số quân sống, triệt tiêu quân đã chết), tập trung gradient TD đúng vào các agent đang giữ vai trò then chốt trong khi vẫn giữ nguyên bảo đảm IGM ($\frac{\partial Q_{\text{tot}}}{\partial Q_i} > 0$).
3. **Bằng chứng thực nghiệm áp đảo & đúng định hướng đề bài:**
   - Giữ cùng nền tảng và nâng cấp sang QMIX + 4-Quadrant CNN (`v18`, `v19`), kết quả đấu đối kháng trực tiếp 48 trận Hard trước VDN mạnh nhất (`v17`) chứng minh bước nhảy chất lượng rõ rệt:
     - **`v18` (QMIX) thắng `v17` (VDN): `32–2–14` (`0.6548`)**
     - **`v19` (QMIX) thắng `v17` (VDN): `35–0–13` (`0.6904`, cầm RED thắng `13–0–11`)**
   - Ngay trong notebook mẫu `A_value_based.ipynb` của môn học cũng gợi ý trực tiếp hướng mở rộng này: *"VDN is provided as a starting point. You may modify or replace it with another value-based method (QMIX, QTRAN, QPLEX, etc.). For QMIX you must also collect global states in the training replay."*

---

## Phần 4: 5 bài học kỹ thuật cốt lõi & Kết quả bản chốt `v19`

1. **Biểu diễn không gian hành động & Replay giao tranh quyết định tốc độ cất cánh:** `ActionFeatures` + `EngagementReplay` (`v1→v4`) tạo bước nhảy từ `78% → 100%` thắng Hard trước khi đụng tới mạng sâu.
2. **Tránh đánh đồng điểm trước 1 baseline cố định với năng lực chiến đấu tổng quát:** `v8` đạt điểm Subtask A Hard rất cao (`0.9610`) nhưng `Easy → Hard` rơi xuống `41/50` và thua `0–24` trước `v16–v18`. Cần kết hợp đấu vòng tròn nội bộ giữa các phiên bản và theo dõi chỉ số micro (`wk`, `back_cls`, `front_net`, `y_std`, `overkill`).
3. **Đối xứng phe (`SymPlay` 50/50 → 60/40 RED/BLUE) là bắt buộc trong môi trường bất đối xứng lượt đi:** Giải quyết triệt để điểm yếu lệch phe của toàn bộ chuỗi `v1–v15`.
4. **QMIX CTDE chỉ vượt VDN khi giữ IGM chặt và chặn bias trạng thái:** Loại bỏ bias $b_2(s)$ không giới hạn và chuẩn hóa trọng số trộn dương $w_i \in [0.80, 1.25]$ giúp `v18–v19` đánh bại `v17` `32–2–14` và `35–0–13`.
5. **Tiêu chí chọn checkpoint phải tĩnh (`stationary`) và co đúng theo quỹ thời gian:** Tách bộ validation tĩnh + cổng King-of-the-Hill H2H và co lịch Easy (`0.55×`) giúp **`v19` đạt `100.0%` kill và kết liễu dưới 40 bước ở cả 6/6 kịch bản Subtask A (`0.9500` weighted)**, đồng thời thắng trực tiếp mọi phiên bản trước (`v18`, `v17`, `v15`, `v14`).
