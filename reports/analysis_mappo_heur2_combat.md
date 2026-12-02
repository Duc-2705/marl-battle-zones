# mappo_heur2_combat — MAPPO combat preset vs tactical bot v2 (valid)

Config: combat preset (`ACTION_MASK`, `ATK_REWARD=0.4`, `DEAD_PENALTY=-0.2`, `STEP_REWARD=-0.002`, `APPROACH_COEF=0.4`, `ATTACK_PENALTY=0`), `OPPONENT_MODE=heuristic2`, budget 25/30. S_B = **0.873** (hard 0.873 / easy 0.773).

## Kết quả
- Hard vs base: **thắng 94%**, draw 4%, thua 2%, **kill 9.3%**, **death 3.9%**, đủ 500 bước → 0.873.
- Easy (transfer) vs base: thắng 74%, draw 20%, kill 9.0%, death 7.6% → 0.773.
- Vs random: 100% win, kill 27–50%, 500 bước.

## So sánh 3 biến thể combat (MAPPO)
| đối thủ train | S_B hard | S_B transfer | win (base) | kill | death | len |
|---|---|---|---|---|---|---|
| random | **0.940** | 0.658 | 100% | 100% | 60.2% | **40** |
| heuristic v1 | 0.790 | 0.765 | 84% | 96.3% | 77.9% | 290 |
| **heuristic v2** | 0.873 | **0.773** | 94% | **9.3%** | **3.9%** | 500 |

- **Hai phong cách thắng khác hẳn:**
  - vs random: **quét sạch** (kill 100%, 40 bước) nhưng đổi quân nhiều (death 60%).
  - vs bot v2: **thắng trên điểm** — sống sót gần như nguyên vẹn (death 3.9%), giữ vị trí tới hết 500 bước, thắng vì còn nhiều quân hơn; kill chỉ 9%.
- **Cân bằng 2 dòng tốt nhất**: trung bình 0.823 (vs 0.799 của random, 0.778 của v1).
- S_B 0.873 thấp hơn 0.940 nhưng **bền vững hơn về mặt chiến thuật**: không phụ thuộc vào việc tiêu diệt nhanh, ít rủi ro khi gặp baseline mạnh hơn ở Subtask B.

## Kết luận / đề xuất
- Hai ứng viên nộp bài cho policy-based:
  1. `mappo_rand_combat` — trần S_B cao nhất (0.940) nhưng đánh đổi quân mạnh;
  2. `mappo_heur2_combat` — 0.873, giữ quân tốt, transfer tốt hơn, có thể an toàn hơn trước baseline mới.
- Nên thử thêm biến thể lai `heuristic2_mix` (20% random) để giữ tốc độ kill của random và độ bền của bot.
