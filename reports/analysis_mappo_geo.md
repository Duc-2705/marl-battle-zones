# mappo_geo — MAPPO + geometry teacher imitation (valid)

Config: `OPPONENT_MODE=heuristic13_curriculum`, `GEO_IMIT_WEIGHT=0.2` (chỉ imitation, không ranking, không combat preset, không replay/shaping). S_B = **0.981** (hard 0.981 / easy 0.961 / transfer 0.964).

## Kết quả
- Hard vs base: **win 100%**, kill 98.3%, **death 17.8%**, 261 bước → 0.981.
- Easy vs base: win 100%, kill 97.1%, death 35.8%, 346 bước → 0.961.
- Transfer vs base: win 100%, kill 96.9%, death 32.6%, 368 bước → 0.964.
- Vs random: 100% thắng, kill ~100%, 49–106 bước.

## Đánh giá: kết quả tốt nhất toàn bộ dự án
| Run | S_B hard | win | kill | death | transfer |
|---|---:|---:|---:|---:|---:|
| **mappo_geo** | **0.981** | 100% | 98.3% | **17.8%** | **0.964** |
| maddpg_combat_selfplay | 0.967 | 100% | 100% | 32.8% | 0.477 |
| mappo_heur13c_combat | 0.956 | 100% | 100% | 43.7% | 0.721 |
| mappo_rand_combat | 0.940 | 100% | 100% | 60.2% | 0.658 |
| vdn_geo | 0.939 | 100% | 93.0% | 54.1% | 0.353 |

- Chỉ thêm **imitation CE 0.2** (không ranking, không preset, không shaping) đã đưa MAPPO vượt mọi run trước đó.
- Điểm mạnh quyết định: **death 17.8%** — vừa thắng 100% vừa giữ quân tốt nhất trong tất cả run.
- **Transfer 0.964** — gần như không mất phong độ khi đổi setting (các bản cũ 0.48–0.72).
- Không cần combat preset: teacher đã cung cấp hành vi tấn công/tiếp cận hợp lý.

## Kết luận
- `mappo_geo` là **ứng viên số 1 của nhóm** cho cả Subtask A và B: 0.981 hard, transfer 0.964, baseline-free.
- Cấu hình tối giản dễ tái lập: MAPPO + v13 curriculum + `GEO_IMIT_WEIGHT=0.2`.
- Chờ `*_geo_full` và `ippo_geo` để kiểm tra thêm; hiện chưa cấu hình nào vượt mốc này.
