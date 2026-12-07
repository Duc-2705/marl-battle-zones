# vdn_qtran_heur13 — QTRAN vs heuristic v13 (valid)

Config: `VALUE_ALGO=qtran`, `OPPONENT_MODE=heuristic13`, shaping mặc định. S_B = **0.156** (hard 0.119 / transfer 0.156).

## Kết quả
- Hard vs base: win 6%, draw 2%, **thua 92%**, kill 55.4%, **death 92.8%**, 257 bước → 0.119.
- Easy vs base: win 35%, draw 10%, thua 55%, kill 36.5%, death 37.4% → 0.419 (không dùng để chấm).
- Transfer vs base: win 6%, draw 10%, thua 84%, kill 41.5%, death 73.6% → 0.156.
- Vs random: thắng 100%, kill 57–97%.

## Đánh giá
- Khác QPLEX: QTRAN **có giao chiến thật** (kill 55% hard, 97% trước random) nhưng vẫn bị quét sạch (death 93%).
- Lối chơi "đánh đổi quân" — giết được nửa đội hình địch nhưng mất gần hết quân mình.
- Xếp hạng QTRAN: v1 heuristic 0.105 → **v13 0.156** → (chưa có bản combat preset).

## Kết luận
- QTRAN nhỉnh hơn QPLEX (0.144) và VDN (0.071) trước v13, nhưng vẫn cách xa ngưỡng 0.4.
- Nhóm value-based thuần túy đã bão hoà ~0.15 trước đối thủ mạnh; kỳ vọng tiếp theo đặt vào vòng geometry teacher.
