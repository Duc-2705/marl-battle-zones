# vdn_qtran_dueling_b16 — QTRAN dueling CNN Q + floors + batch 16 (valid)

Config: như kỷ lục `qtran_floor_b16` nhưng Q-network là **dueling** (V + A − mean A). S_B = **0.877** (hard 0.747 / transfer 0.877).

## Kết quả
- Hard vs base: win 80%, thua 20%, kill 97.9%, **death 90.6%**, 112 bước → 0.747.
- Easy vs base: **win 100%**, kill 99.9%, death 78.8% → 0.861.
- Transfer vs base: win 94%, kill 96.9%, death 71.4% → **0.877**.
- Vs random: 100% thắng.

## Đánh giá: dueling không cải thiện, còn làm policy hung hăng hơn
| QTRAN floor + b16 | hard | transfer | death hard |
|---|---:|---:|---:|
| **chuẩn** | **0.976** | **0.944** | 13.5% |
| **dueling** | 0.747 | 0.877 | **90.6%** |

- Death hard 13.5% → **90.6%**: dueling khiến policy lao vào giao tranh dù vẫn thắng random 100%.
- Transfer giảm nhẹ (0.944 → 0.877), hard giảm mạnh.
- Cùng mô-típ với FeatureQ: thay đổi kiến trúc Q phá cân bằng đã đạt được bằng teacher + floors, ít nhất trong 55 phút train.

## Kết luận
- **Dueling là kỹ thuật của teammate không chuyển hoá sang ta** (họ dùng cả bộ: dueling + n-step + league trên nền reward khác).
- Giữ `AgentQ` CNN chuẩn. Còn `eps02`, `dueling_b16` (VDN), `rankcond ×2`.
