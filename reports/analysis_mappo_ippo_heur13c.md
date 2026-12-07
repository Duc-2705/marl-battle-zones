# mappo_ippo_heur13c — IPPO vs v13 curriculum (valid)

Config: `CRITIC_MODE=local` (IPPO), `OPPONENT_MODE=heuristic13_curriculum` (v13 15/35/65% + Random), shaping mặc định. S_B = **0.914** (hard 0.914 / easy 0.549).

## Kết quả
- Hard vs base: **win 94%**, thua 6%, kill 99.0%, **death 36.8%**, 137 bước → **0.914**.
- Easy vs base: win 50%, draw 10%, thua 40%, kill 94.9%, death 86.2%, 376 bước → 0.549.
- Transfer vs base: win 38%, thua 62%, kill 84.2%, death 84.8%, 223 bước → 0.403.
- Vs random: **100% thắng cả 3 setting, kill ~100%**, 69–127 bước.

## Đánh giá: bản tốt nhất trong nhóm curriculum
| Run | S_B hard | win | kill | **death** | len |
|---|---:|---:|---:|---:|---:|
| **ippo_heur13c** | **0.914** | **94%** | 99.0% | **36.8%** | 137 |
| mappo_heur13c | 0.830 | 88% | 98.5% | 80.6% | 151 |
| mappo_heur2_combat | 0.873 | 94% | 9.3% | 3.9% | 500 |
| mappo_rand_combat | **0.940** | 100% | 100% | 60.2% | 40 |

- Điểm khác biệt lớn nhất: **death chỉ 36.8%** — vừa dứt điểm nhanh (137 bước) vừa giữ được quân, tốt hơn cả `mappo_rand_combat` (death 60.2%) ở setting hard.
- Transfer vẫn là điểm yếu (0.403) do death 84.8% khi chuyển sang hard.
- IPPO (critic cục bộ) vượt MAPPO cùng curriculum 0.830 → 0.914 ở hard.

## Kết luận
- Ứng viên **thứ hai** cho toàn bộ bài (0.914), sau `mappo_rand_combat` 0.940, trên `mappo_heur2_combat` 0.873.
- Nếu cần policy "thắng nhanh, ít mất quân" trước baseline hiện tại, `ippo_heur13c` là lựa chọn cân bằng nhất.
- Chờ `mappo_heur13c_combat` (đang chạy) để xem thêm preset có đẩy lên >0.94 không.
