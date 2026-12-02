# vdn_maddpg_combat_b3025_seed1 — cùng cấu hình 0.933 nhưng seed 1 (valid)

Config: MADDPG combat của thành viên, easy 30 / hard 25, `TRAIN_SEED=1` (bản gốc seed 0). S_B = **0.601** (hard 0.194 / easy 0.601).

## Kết quả
- Hard vs base: **chỉ thắng 14%**, thua 86%, kill 79.7%, death 97.3%, 159 bước → S_B hard 0.194.
- Easy (transfer) vs base: thắng 60%, kill 90.2%, death 85.2%, 367 bước → S_B easy 0.601.
- Vs random vẫn tuyệt đối (100% win, kill ~100%).

## Ý nghĩa: 0.933 là may mắn của seed 0, không phải sức mạnh ổn định
Ba lần chạy cùng họ cấu hình:

| run | seed | budget | hard vs base | easy→hard vs base | S_B |
|---|---|---|---|---|---|
| b3025 | 0 | 30/25 | **100% win** | 88% win | **0.933** |
| b3025_seed1 | 1 | 30/25 | 14% win | 60% win | 0.601 |
| combat_seed0 (gốc) | 0 | 25/25 | 60% win | 18% win | 0.607 |

- Phương sai giữa seed 0 và seed 1 ở dòng hard là **86 điểm phần trăm win** — với training theo wall-clock, mỗi seed rơi vào một “thung lũng” hội tụ khác nhau.
- Dòng easy ổn định hơn (0.22 → 0.83 → 0.60) nhưng vẫn dao động lớn.
- Vì vậy **không thể tuyên bố 0.933 là năng lực thật**; ước lượng trung thực là ~0.6–0.7 với độ lệch chuẩn lớn, cần ≥3 seed mới đủ tin.

## Hệ quả cho submission
- Nếu nộp notebook này làm ứng viên chính, cần chọn seed có kết quả tốt **và** kiểm chứng bằng nhiều seed; hoặc dùng ensemble/checkpoint-selection dựa trên eval (không dùng base để train).
- Các run `selfplay`/`league` sắp chạy có thể giảm phương sai (đối thủ đa dạng hơn random) — đó là giả thuyết đáng kiểm tra nhất hiện tại.
