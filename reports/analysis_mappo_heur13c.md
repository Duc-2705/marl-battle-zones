# mappo_heur13c — MAPPO vs v13 curriculum (valid)

Config: `OPPONENT_MODE=heuristic13_curriculum` (v13 chiếm 15% → 35% → 65% theo 3 giai đoạn 0–20%, 20–60%, 60–100% ngân sách mỗi setting; phần còn lại Random), shaping mặc định, không combat preset. S_B = **0.830** (hard 0.830 / easy 0.373).

## Kết quả
- Hard vs base: **win 88%**, draw 2%, thua 10%, kill 98.5%, death 80.6%, 151 bước → **0.830**.
- Easy vs base: win 35%, thua 65%, kill 80.6%, death 87.8% → 0.373.
- Transfer vs base: win 40%, draw 2%, thua 58%, kill 80.9%, death 84.1%, 348 bước → 0.425.
- Vs random: **100% thắng cả 3 setting, kill ~100%**, chỉ 54–96 bước.

## Đánh giá: curriculum đổi hẳn phong cách học
| Đối thủ train | S_B hard | win vs base | kill | death | len |
|---|---:|---:|---:|---:|---:|
| v13 thuần (`mappo_heur13`) | 0.262 | 6% | 2.4% | 8.6% | 500 |
| **v13 curriculum** | **0.830** | **88%** | **98.5%** | **80.6%** | **151** |
| v2 thuần + preset (`mappo_heur2_combat`) | 0.873 | 94% | 9.3% | 3.9% | 500 |
| random + preset (`mappo_rand_combat`) | 0.940 | 100% | 100% | 60.2% | 40 |

- Trộn Random vào đã đưa policy trở lại lối **dứt điểm nhanh** (kill ~100%, trận 54–151 bước) thay vì hoà 500 bước.
- Không cần combat preset mà vẫn đạt 0.830 — ngang với `mappo_heur2_combat` (0.873) và chỉ kém `mappo_rand_combat` (0.940).
- Điểm yếu nằm ở **Easy (0.373)** và **transfer (0.425)**: death 84–88% nghĩa là vẫn đánh đổi quân toàn bộ.

## Kết luận
- Xác nhận phát hiện của teammate: **v13 curriculum > v13 thuần** (0.830 vs 0.262 khi gặp base).
- Đây là ứng viên sáng giá thứ ba cho MAPPO, sau `mappo_rand_combat` (0.940) và `mappo_heur2_combat` (0.873); chờ `mappo_heur13c_combat` để xem preset có đẩy qua 0.9 không.
