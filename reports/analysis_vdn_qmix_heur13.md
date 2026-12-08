# vdn_qmix_heur13 — QMIX vs heuristic v13 thuần (valid)

Config: `VALUE_ALGO=qmix`, `OPPONENT_MODE=heuristic13`, shaping mặc định. S_B = **0.036** (hard 0.020 / transfer 0.036).

## Kết quả
- Hard vs base: **thua 100%**, kill 20.3%, **death 100%**, 93 bước → 0.020.
- Easy vs base: thua 100%, kill 37.1%, death 100%, 51 bước → 0.037.
- Transfer vs base: thua 100%, kill 35.4%, death 99.7%, 139 bước → 0.036.
- Vs random: 100% thắng, kill 49–68%.

## Đánh giá
- QMIX + v13 thuần **thua sạch trước base**, chết toàn bộ trong 51–139 bước: lao vào giao tranh rồi tan rã.
- Trước random vẫn thắng nhưng kill chỉ ~50–68%/500 bước — không dứt điểm.
- So với QMIX + curriculum (`vdn_qmix_heur13c` 0.246) và QMIX + teacher (`vdn_qmix_geo` 0.517 nhờ transfer): v13 thuần là cấu hình tệ nhất.

## Kết luận
- QMIX là mixer yếu nhất của nhóm với mọi đối thủ (0.036–0.517); không có cấu hình nào đáng cân nhắc để nộp.
