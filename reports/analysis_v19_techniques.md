# Soi notebook v19 (QMIX apex spatial vanguard) — kỹ thuật & tính hợp lệ

Nguồn: `experiments/qmix_geometry_apex_spatial_vanguard/A_value_based.ipynb` (nhánh `experiments/vdn-geometry`, commit `a29aac2`).

## 1. Kiểm tra hợp lệ với luật

| Yêu cầu | Trạng thái | Bằng chứng |
|---|---|---|
| Value-based (QMIX) | ✅ | `QMIXMixer` monotonic, `ALG_FAMILY='value-based'` |
| Baseline chỉ dùng eval | ✅ | `base_policy` chỉ xuất hiện trong cell evaluation (dòng 1245–1269); không có trong train/opponent/init |
| Ngân sách ≤ 60 phút | ✅ | `EASY 18.5 + HARD 36.5 = 55`, `assert ≤ 55`, `TRAINING_LIMIT_SECONDS=3600` |
| Không dùng checkpoint ngoài | ✅ | Không có `INPUT_CHECKPOINTS`/`torch.jit.load` nạp từ input; train from scratch |
| Đối thủ train hợp lệ | ✅ | random + bot scripted (cautious/kiter/aggressive/balanced) + snapshot của chính nó (PFSP) |
| Eval chuẩn 6 dòng | ✅ | 20/50/50, `EVAL_SEED=2026_12_16`, `random` + `base_policy`, ghi `results_A.json` (nếu thiếu base thì ghi `pending_base_policy`, không bịa số) |
| Chọn checkpoint | ✅ hợp lệ | Validation 12 trận mỗi 150s từ 45% run + gate head-to-head 2 seed giữa các ứng viên — model selection, không phải eval cuối |

**Kết luận: v19 hợp lệ.** Khác với notebook `hard_v13_balanced_18m` của truonghoange (train CPU, thiếu eval 6 dòng, có checkpoint khởi tạo không rõ nguồn).

## 2. Kỹ thuật v19 dùng

### Kiến trúc
- **Hybrid Q**: `ActionFeatures` (28 đặc trưng/action) → MLP 64 (LayerNorm) **+** CNN 13×13×7 (3 conv) → gộp thành **4 vector góc phần tư** (2×2) → context 32 chiều. (Ta từng thử FeatureQ thuần — thiếu CNN nên thất bại; đây là bản hybrid.)
- **Dueling**: V từ context 160-d (max/mean hợp lệ + spatial), A từ 224-d (h, h−max, mean, spatial), center theo action hợp lệ.
- **Auxiliary head**: dự đoán **return riêng của từng action** (`aux = r_ind + γ_ind·aux_next`), loss nặng 0.2 — tín hiệu dày, ổn định n-step.
- **QMIX mixer** có điều kiện global state 17-d + feature agent 7-d; khởi tạo zero → bắt đầu như VDN.

### Huấn luyện
- **N-step = 3** (cả team và individual gamma).
- **Replay 12,288 / batch 24 / 6 mẫu ưu tiên quanh cửa sổ thương vong** (engagement priority).
- **Reward**: 0.25·env + 2.0·survivor-trade + 0.6·outcome + 0.8·HP-swing, bất đối xứng death 1.22 / HP 1.15.
- **Teacher**: ranking 0.50 → floor **0.03 khi thấy địch / 0.08 khi không thấy**; imitation 0.15. (Ta thử 0.10/0.02 — ngược chiều!)
- **Đối thủ**: curriculum random → cautious → kiter/aggressive, rồi **PFSP**: trọng số snapshot ∝ (1 − winrate + 0.15)²; snapshot mỗi 10k bước, tối đa 8.
- **Symplay**: train cả hai bên (60% đỏ / 40% xanh); exploration 0.10 → 0.015.
- **LR 3e-4 → 5e-5**, weight decay 1e-4, Polyak 0.005.

## 3. Áp dụng cho ta

### Policy-based (MAPPO)
| Kỹ thuật | Khả thi | Ghi chú |
|---|---|---|
| Reward shaping (survivor 2.0, outcome 0.6, HP-swing 0.8, asymmetry) | ✅ cao | Chỉ cần sửa `shaped_team_reward`; ta mới thử survivor/outcome ở value-based |
| PFSP weighting cho opponent pool | ✅ cao | `OpponentSampler` đã có pool; đổi cách chọn theo winrate |
| Symplay (đổi bên train) | ✅ vừa | Cần refactor team/role trong vòng train |
| LR decay + weight decay | ✅ dễ | Thêm scheduler vào optimizer |
| H2H champion gate | ✅ vừa | Chọn checkpoint bằng duel nội bộ 2 seed |
| Spatial quadrant context trong critic | ✅ vừa | Thêm nhánh CNN gộp 4 góc vào input critic |

### Value-based (VDN/QTRAN)
| Kỹ thuật | Khả thi | Ghi chú |
|---|---|---|
| **Hybrid FeatureQ + CNN + dueling** | ✅ vừa | Đây là lý do FeatureQ thuần của ta thất bại; bản hybrid là hướng đúng |
| **Aux return head** (dự đoán return per-action) | ✅ vừa | Ổn định n-step, thêm tín hiệu dày |
| **N-step 3 + replay 12k + batch 24** | ✅ config | Ta thử n-step với replay 512/batch 8–16 → hỏng; cần thử đúng cấu hình lớn |
| Engagement priority (6/24) | ✅ vừa | Bản cũ của ta thay 2/8 → quá thô |
| **Floors đảo chiều: 0.03 combat / 0.08 blind** | ✅ config | Ta thử 0.10/0.02; thử đúng giá trị của họ |
| PFSP + curriculum đối thủ | ✅ vừa | |
| Symplay | ✅ vừa | |
| Reward asymmetry + HP-swing | ✅ dễ | |

### Ưu tiên vòng sau (rẻ → đắt)
1. **Config-only** (chạy ngay): QTRAN b16 + floors 0.03/0.08 + batch 24 + replay 12288 + n-step 3; VDN tương tự.
2. **Reward shaping đầy đủ** (survivor 2.0 / outcome 0.6 / HP-swing 0.8 / asymmetry) cho QTRAN và MAPPO.
3. **Aux return head** cho QTRAN (code ~30 dòng).
4. **PFSP + symplay** (code vừa) — nếu 1–3 chưa đủ.

## 4. Kết luận

- v19 hợp lệ về luật và là notebook kỹ thuật tốt nhất của teammate tới giờ.
- Điểm mấu chốt để ta học: **hybrid feature+CNN + aux return head + n-step với replay/batch lớn + PFSP/symplay** — đúng những thứ ta đã thử *lẻ* và thất bại vì thiếu phần còn lại.
- Với MAPPO, phần dễ ăn nhất là **reward shaping kiểu survival + PFSP + symplay**, không cần đổi kiến trúc.
