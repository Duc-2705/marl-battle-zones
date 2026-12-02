# mappo_heur2 — MAPPO, đối thủ tactical bot v2 (valid)

Config: MAPPO mặc định (không combat preset), `OPPONENT_MODE=heuristic2` (bot v2: focus fire, retreat khi thương, heal green zone, tiến về phía địch). S_B = **0.548** (hard 0.548 / easy 0.093).

## Kết quả
- Hard vs base: thắng 22%, **draw 68%**, thua 10%, kill 3.2%, death 3.1%, đủ 500 bước → 0.548.
- Easy (transfer) vs base: thua 88%, kill 7.0% → 0.093.
- Vs random: 100% win nhưng kill chỉ 19–29% và episode 500 bước (thắng nhờ sống sót nhiều hơn, không phải quét sạch).

## So với các đối thủ khác (MAPPO, không combat preset)
| đối thủ train | S_B hard | kill (base) | draw (base) |
|---|---|---|---|
| random | 0.472 | ~0% | – |
| heuristic v1 | 0.304 | 0% | 56% |
| **heuristic v2** | **0.548** | 3.2% | 68% |
| random + combat preset | **0.940** | 100% | 0% |

- Bot v2 (chủ động tấn công) **tốt hơn v1 rõ rệt**: hard 0.304 → 0.548, có 22% win trước base thay vì 0%.
- Nhưng vẫn là policy thận trọng: kill 3.2%, death 3.1%, 68% draw — chưa giao chiến quyết liệt.
- Transfer sụp (0.093): actor easy học né tránh.

## Kết luận
- Đối thủ mạnh hơn giúp **có thêm win** ngay cả khi không có combat preset, nhưng trần vẫn thấp (~0.55) so với 0.940 của combat preset.
- Ứng viên đáng chờ tiếp theo: `mappo_heur2_combat` (v2 + combat preset) — kỳ vọng vượt 0.940 hoặc ít nhất cải thiện transfer.
