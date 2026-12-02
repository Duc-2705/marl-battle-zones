# mappo_heur — MAPPO mặc định, đối thủ heuristic bot (valid)

Config: MAPPO, `OPPONENT_MODE=heuristic`, shaping mặc định (không combat preset), budget 25/30. S_B = **0.304** (hard 0.304 / easy 0.273).

## Kết quả
- Hard vs base: 0% win, **draw 56%**, kill 0%, death 20.0%, 480 bước.
- Easy (transfer) vs base: 0% win, draw 46%, kill 0%.
- **Vs random: draw 98%** (hard), kill 0%, death 0.02%; transfer vs random draw 100%.

## Đánh giá: đối thủ mạnh hơn khiến policy "đứng yên"
- Kill 0% ở cả 6 dòng, thậm chí **hoà gần hết với random** — policy học cách né tránh giao chiến hoàn toàn.
- So với train bằng random (`mappo_rand` 0.472): đối thủ heuristic mạnh hơn làm policy co lại, tệ hơn cả bản random.
- Khi có combat preset (`mappo_heur_combat` 0.790) thì hiện tượng này biến mất (kill 96%) → **vấn đề là thiếu tín hiệu thưởng công kích**, không phải đối thủ.

## So sánh 4 hướng MAPPO
| đối thủ train | combat preset | S_B | kill vs base |
|---|---|---|---|
| random | ✗ | 0.472 | ~0% (passive) |
| random | ✓ | **0.940** | 100% |
| heuristic | ✗ | 0.304 | 0% (hoà 56–98%) |
| heuristic | ✓ | 0.790 | 96% |

## Kết luận
- Heuristic bot **không tự nó** giúp MAPPO; chỉ có ích khi đi kèm combat preset (đổi lấy transfer tốt hơn, hard thấp hơn).
- Ứng viên tốt nhất vẫn là `mappo_rand_combat` (0.940).
- Các run heuristic còn lại (`ippo_heur`, `coma_heur`, `vdn/qmix/qplex/qtran/maddpg_heur`) có khả năng cao cũng rơi vào "đứng yên" — kết quả sẽ xác nhận đây là hiệu ứng hệ thống.
