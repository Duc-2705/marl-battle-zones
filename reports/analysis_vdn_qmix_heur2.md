# vdn_qmix_heur2 — QMIX vs tactical bot v2 (valid)

Config: `VALUE_ALGO=qmix`, `OPPONENT_MODE=heuristic2`, shaping mặc định. S_B = **0.007** (hard 0.007 / easy ≈0).

## Kết quả
- Hard vs base: **thua 100%**, kill 3.9%, death 96.5%, 347 bước.
- Easy (transfer) vs base: thua 100%, kill 4.7%, death 100%.
- Vs random: hard win 48%, draw 24%, **thua 28%**, kill 2.6% — thua cả random.

## Đánh giá
- QMIX vs bot v2 còn tệ hơn VDN cùng đối thủ (`vdn_heur2` 0.108): policy vừa không thắng base vừa không thắng random.
- Xác nhận lần cuối: value-based **không hưởng lợi từ đối thủ mạnh hơn** — mọi cấu hình (random, heuristic v1/v2, combat preset, scale81, fast, double-Q) đều ≤ 0.433.
- Khác biệt với policy-based: MAPPO với cùng bot v2 đạt 0.548 (không preset) và 0.873 (có preset).

## Kết luận
- Nhánh value-based chốt ở `qmix_scale81` 0.433; các run heuristic còn lại chỉ để hoàn thiện bảng.
- Mọi cải thiện tiềm năng cho điểm số phải đến từ actor-critic + combat preset.
