# mappo_heur13c_combat — MAPPO combat preset vs v13 curriculum (valid)

Config: combat preset (`ACTION_MASK`, `ATK_REWARD=0.4`, `DEAD_PENALTY=-0.2`, `STEP_REWARD=-0.002`, `APPROACH_COEF=0.4`, `ATTACK_PENALTY=0`) + `OPPONENT_MODE=heuristic13_curriculum`. S_B = **0.956** (hard 0.956 / easy 0.950).

## Kết quả
- Hard vs base: **win 100%**, kill 100.0%, death 43.7%, **51 bước** → 0.956.
- Easy vs base: win 100%, kill 100.0%, death 49.9%, 51 bước → 0.950.
- Transfer vs base: win 74%, draw 2%, thua 24%, kill 84.6%, death 63.9%, 292 bước → 0.721.
- Vs random: 100% thắng, kill ~100%, 61–240 bước.

## Đánh giá: kết quả tốt nhất của MAPPO
| Run | S_B hard | win | kill | death | len |
|---|---:|---:|---:|---:|---:|
| **mappo_heur13c_combat** | **0.956** | 100% | 100% | 43.7% | 51 |
| maddpg_combat_selfplay | 0.967 | 100% | 100% | 32.8% | — |
| mappo_rand_combat | 0.940 | 100% | 100% | 60.2% | 40 |
| mappo_heur2_combat | 0.873 | 94% | 9.3% | 3.9% | 500 |
| mappo_heur13c (không preset) | 0.830 | 88% | 98.5% | 80.6% | 151 |
| mappo_heur13 (v13 thuần) | 0.262 | 6% | 2.4% | 8.6% | 500 |

- Combat preset + curriculum v13 là tổ hợp **tốt nhất cho MAPPO**: vừa thắng 100%, vừa giữ quân tốt hơn `mappo_rand_combat` (death 43.7% vs 60.2%).
- Trận kết thúc cực nhanh (51 bước) — dứt điểm gọn, không kéo dài.
- Transfer vẫn là điểm yếu duy nhất (0.721), dù cao hơn hẳn bản không preset (0.425).

## Kết luận
- Đây là **ứng viên số 1 của nhóm cho Subtask A** (policy-based): `mappo` + combat preset + v13 curriculum, 25/30 phút, không dùng baseline trong train.
- Về tổng thể chỉ kém `maddpg_combat_selfplay` 0.967 (nhưng bản MADDPG đó death 32.8% — nhỉnh hơn ở khoản giữ quân, còn MAPPO có transfer tốt hơn nhiều: 0.721 vs 0.477).
