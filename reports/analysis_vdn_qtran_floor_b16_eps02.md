# vdn_qtran_floor_b16_eps02 — QTRAN floors + b16 với epsilon floor 0.02 (valid)

Config: như kỷ lục `qtran_floor_b16` nhưng `EPS_END=0.02` (kỹ thuật v8: giảm khám phá trước đối thủ mạnh). S_B = **0.749** (hard 0.749 / transfer 0.734).

## Kết quả
- Hard vs base: win 80%, thua 20%, kill 95.4%, death 86.6%, 277 bước → 0.749.
- Easy vs base: win 100%, kill 99.8%, death 80.3% → 0.861.
- Transfer vs base: win 78%, kill 95.8%, death 86.3% → 0.734.
- Vs random: 100% thắng.

## Đánh giá: giảm exploration có hại
| QTRAN floor + b16 | EPS_END | hard | transfer | death hard |
|---|---:|---:|---:|---:|
| **chuẩn** | 0.05 | **0.976** | **0.944** | 13.5% |
| **eps02** | 0.02 | 0.749 | 0.734 | **86.6%** |

- Giảm epsilon 0.05 → 0.02 làm **hard 0.976 → 0.749**, death 13.5% → 86.6%.
- Lý do: với batch 16 + replay 512, mỗi update đã ít; exploration thấp khiến buffer kém đa dạng, policy rơi vào lối chơi hung hăng cục bộ và không quay lại được.
- Kỹ thuật v8 của teammate hiệu quả trong bối cảnh của họ (nhiều update hơn, reward khác), không chuyển sang ta.

## Kết luận
- Giữ `EPS_END=0.05`.
- Vòng 35 đến giờ: league 0.851, dueling 0.877, eps02 0.749 — **không kỹ thuật đơn lẻ nào vượt 0.976**. Còn `dueling_b16` (VDN) và 2 `rankcond`.
