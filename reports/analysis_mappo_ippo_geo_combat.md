# mappo_ippo_geo_combat — IPPO + imitation + combat preset (valid)

Config: `CRITIC_MODE=local`, v13 curriculum, `GEO_IMIT_WEIGHT=0.2` + full combat preset (mask, atk 0.4, dead -0.2, step -0.002, appr 0.4, attack 0). S_B = **0.965** (hard 0.965 / easy 0.964 / transfer 0.963).

## Kết quả
- Hard vs base: **win 100%**, kill 97.5%, death 32.0%, 280 bước → 0.965.
- Easy vs base: win 100%, kill 99.5%, death 35.9%, 145 bước → 0.964.
- Transfer vs base: win 100%, kill 99.0%, death 36.0%, 196 bước → 0.963.
- Vs random: 100% thắng, kill 100%, 46–82 bước.

## Đánh giá
| Run | S_B hard | death | transfer |
|---|---:|---:|---:|
| **mappo_geo** (MAPPO, imitation) | **0.981** | **17.8%** | 0.964 |
| **mappo_ippo_geo_combat** | 0.965 | 32.0% | **0.963** |
| mappo_ippo_geo (IPPO, imitation) | 0.961 | 36.7% | 0.964 |
| mappo_heur13c_combat (combat, không teacher) | 0.956 | 43.7% | 0.721 |

- Combat preset + imitation giúp IPPO tăng nhẹ so với imitation thuần (0.961 → 0.965) và giảm death (36.7% → 32.0%).
- **Cả 3 setting đều ≥0.963** — bản ổn định nhất về mặt transfer (ngang `mappo_geo`).
- Vẫn kém `mappo_geo` ở hard vì death cao hơn (32.0% vs 17.8%).

## Kết luận
- Stack imitation + combat preset **không vượt** bản imitation thuần của MAPPO (0.981) — preset chủ yếu giúp các bản không có teacher.
- Ứng viên nộp: `mappo_geo` (0.981) và `mappo_ippo_geo_combat` (0.965, transfer 0.963).
