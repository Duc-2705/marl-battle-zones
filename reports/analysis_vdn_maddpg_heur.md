# vdn_maddpg_heur — discrete MADDPG vs heuristic bot v1 (valid)

Config: `VALUE_ALGO=maddpg` (discrete actor + joint-action critic), `OPPONENT_MODE=heuristic`, shaping mặc định. S_B = **0.459** (hard 0.459 / easy 0.421) — cao nhất nhánh value-based, nhưng **0 kill**.

## Kết quả
- Hard vs base: win 0%, **draw 90%**, thua 10%, **kill 0.0%**, death 1.2%, 500 bước → 0.459.
- Easy (transfer) vs base: draw 82%, thua 18%, kill 0%, death 6.9% → 0.421.
- Easy_to_easy vs base: draw 70%, thua 30%, kill 0%, death 6.4% → 0.380.
- Vs random: hard draw 48% / thua 52%, kill 0%, death 2.0%; easy_to_hard draw 76%.

## Đánh giá: S_B cao nhờ hoà, không phải nhờ đánh
| run | S_B | W/D/L vs base | kill | death |
|---|---|---|---|---|
| **vdn_maddpg_heur** | **0.459** | 0/90/10 | **0.0%** | 1.2% |
| qmix_scale81 (trần cũ) | 0.433 | — | — | — |
| vdn_combat | 0.434 | 0/≈100/0 | 0% | ~0% |
| vdn_qplex_heur | 0.290 | 4/44/52 | 1.1% | 18.6% |

- Policy học được chiến thuật **"không giao chiến"**: 500 bước, gần như không mất quân (death 1.2%) nhưng cũng **không hạ được lính nào** (kill 0.0% trên cả 6 row).
- Công thức S_B thưởng mạnh cho hoà (0.8·0.5·D) và phạt nhẹ K/D trong ±100 → draw 90% + death thấp cho 0.459 dù không có bất kỳ trận thắng nào.
- Chỉ cần 10% trận thua là đủ kéo xuống; nếu baseline mới chủ động truy quét, policy này sẽ vỡ (như maddpg bản random từng thua).

## Kết luận
- Về **con số S_B**, đây là ứng viên value-based tốt nhất (0.459 > 0.433).
- Về **chất lượng chiến đấu**, vẫn kém xa MAPPO: `mappo_rand_combat` 0.940 (100% win, kill 100%) và `mappo_heur2_combat` 0.873 (94% win).
- Nếu báo cáo cần "policy biết thắng", dùng MAPPO; nếu chỉ tối ưu S_B kỳ vọng trước baseline hiện tại, maddpg_heur là phương án rủi ro cao (phụ thuộc baseline không chủ động).
