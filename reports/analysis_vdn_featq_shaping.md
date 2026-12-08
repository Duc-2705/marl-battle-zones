# vdn_featq_shaping — FeatureQ + survivor/outcome rewards (valid)

Config: `FEATURE_Q=True` (dueling FeatureQ), imitation 0.2 + ranking 0.8, `SURVIVOR_TRADE_WEIGHT=2.0`, `OUTCOME_BONUS=0.6`. S_B = **0.061** (hard 0.029 / easy 0.033).

## Kết quả
- Hard vs base: **thua 100%**, kill 42.9%, **death 89.0%**, 353 bước → 0.029.
- Easy vs base: thua 100%, kill 49.2%, death 83.0% → 0.033.
- Transfer vs base: thua 100%, kill 46.1%, death 85.1% → 0.036.
- Vs random: 100% thắng, kill 43–49%.

## Đánh giá: shaping không cứu được FeatureQ
| FeatureQ | S_B hard | kill | death |
|---|---:|---:|---:|
| `vdn_featq` (không shaping) | 0.031 | 44.0% | 87.3% |
| **`vdn_featq_shaping`** | **0.029** | 42.9% | 89.0% |
| CNN `vdn_geo` | 0.939 | 93.0% | 54.1% |

- Thêm shaping **không đổi gì** (0.031 → 0.029): vấn đề không phải thiếu reward mà là **kiến trúc**.
- Policy vẫn giao chiến (kill ~43%) và thắng random, nhưng trước base thì sụp — Q từ 28 đặc trưng thủ công không đủ để biểu diễn chính sách cần thiết.

## Kết luận
- **Giả thuyết "FeatureQ là đột phá" bị bác bỏ** trong codebase của ta, kể cả khi thêm shaping.
- Lý do khả dĩ: thiếu thông tin toàn cục/đội hình, ~2k tham số, masking cứng — trong khi CNN AgentQ (~600k) học được các tương tác không gian mà 14 đặc trưng không chứa.
- Chuyển trọng tâm về CNN + các đòn bẩy tín hiệu (sàn guidance, n-step, đối thủ) — đang cho kết quả thật: VDN 0.939, QTRAN floor 0.934 với transfer 0.934.
