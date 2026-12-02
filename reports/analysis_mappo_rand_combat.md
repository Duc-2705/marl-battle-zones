# mappo_rand_combat — MAPPO random + combat preset port từ notebook thành viên (valid)

Config: `ACTION_MASK=True`, `ATK_REWARD=0.4`, `DEAD_PENALTY=-0.2`, `STEP_REWARD=-0.002`, `APPROACH_COEF=0.4`, `ATTACK_PENALTY=0.0`, đối thủ random, budget mặc định 25/30. S_B = **0.940** (hard 0.940 / easy 0.658).

## Kết quả
- Hard vs base: **thắng 100%, kill 100%, death 60.2%, chỉ 40 bước** → S_B 0.940.
- Easy (transfer) vs base: thắng 68%, thua 30%, kill 91.9%, death 85.9% → 0.658.
- Vs random: 100% win, kill 100%, death 0.07%, episode 32–96 bước.

## Ý nghĩa
- **Đây là kết quả cao nhất trong code của mình** và gần đỉnh MADDPG-combat của thành viên (0.967 self-play / 0.933 random).
- Combat preset (mask + thưởng đánh dày + phạt chết nhẹ + approach mạnh) chuyển sang MAPPO gần như nguyên vẹn: hard 100% win chỉ sau 40 bước — tấn công quyết liệt và hiệu quả hơn hẳn cấu hình cũ (`mappo_rand` 0.472, `rand_nopen` 0.695).
- Dòng easy-transfer 0.658 tốt hơn nhiều so với self-play IPPO combat (0.401), nhưng vẫn là điểm yếu chung của mọi run combat.

## So sánh tổng hợp (hợp lệ)
| run | S_B hard | S_B transfer |
|---|---|---|
| MADDPG combat selfplay (notebook ngoài) | 0.967 | 0.477 |
| **MAPPO rand_combat (code mình)** | **0.940** | **0.658** |
| MADDPG combat 30/25 random | 0.933 | 0.828 |
| IPPO selfplay combat | 0.923 | 0.401 |
| IPPO selfplay step01 (baseline cũ) | 0.909 | – |

## Đề xuất (đã queue)
- `mappo_rand_combat_b3025` — cùng preset nhưng easy 30 / hard 25 (đổi ngân sách về phía easy như notebook thành viên): nhắm nâng dòng transfer 0.658.
- Kết quả `vdn_qmix_scale81_combat` (đang chạy) sẽ cho biết preset này có cứu được nhánh value-based không.
