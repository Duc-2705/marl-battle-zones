# mappo_ippo_geo — IPPO + geometry teacher imitation (valid)

Config: `CRITIC_MODE=local` (IPPO), `OPPONENT_MODE=heuristic13_curriculum`, `GEO_IMIT_WEIGHT=0.2`, shaping mặc định. S_B = **0.964** (hard 0.961 / transfer 0.964 / easy 0.951).

## Kết quả
- Hard vs base: **win 100%**, kill 97.3%, **death 36.7%**, 294 bước → 0.961.
- Easy vs base: win 100%, kill 97.0%, death 40.2%, 367 bước → 0.951.
- Transfer vs base: win 100%, kill 98.4%, death 34.8%, 270 bước → **0.964**.
- Vs random: 100% thắng, kill ~100%, 42–63 bước.

## Đánh giá
| Run | S_B hard | win | kill | death | transfer |
|---|---:|---:|---:|---:|---:|
| mappo_geo | **0.981** | 100% | 98.3% | 17.8% | 0.964 |
| **mappo_ippo_geo** | 0.961 | 100% | 97.3% | 36.7% | **0.964** |
| maddpg_combat_selfplay | 0.967 | 100% | 100% | 32.8% | 0.477 |
| mappo_heur13c_combat | 0.956 | 100% | 100% | 43.7% | 0.721 |

- IPPO (critic cục bộ) với cùng teacher gần đạt MAPPO: 0.961 vs 0.981 ở hard, và **transfer bằng nhau (0.964)**.
- So với IPPO không teacher (`ippo_heur13c` 0.914, death 36.8%) — imitation nâng kill từ 99% nhưng death giảm nhẹ; điểm cộng nằm ở tính ổn định: cả 3 setting đều >0.95.
- Death 34.8–40.2%: mất quân nhiều hơn MAPPO teacher (17.8%) nhưng vẫn giữ được thắng 100%.

## Kết luận
- Teacher guidance hiệu quả với **cả MAPPO lẫn IPPO**; IPPO là lựa chọn nhẹ hơn (không cần global critic) mà gần như tương đương.
- Hai cấu hình nộp bài tốt nhất hiện tại: `mappo_geo` (0.981, transfer 0.964) và `mappo_ippo_geo` (0.961/0.964).
