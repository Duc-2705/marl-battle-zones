# vdn_qmix_heur — QMIX vs heuristic v1 (valid)

Config: `VALUE_ALGO=qmix`, `OPPONENT_MODE=heuristic`, shaping mặc định. S_B = **0.279** (hard 0.279 / easy 0.060).

## Kết quả
- Hard vs base: win 4%, draw 44%, thua 52%, kill 0.8%, death 30.2%, 425 bước → 0.279.
- Easy vs base: win 0%, draw 5%, thua 95%, kill 0.5%, death 60.1% → 0.060.
- Transfer vs base: win 2%, draw 16%, thua 82%, kill 0.2%, death 36.3% → 0.144.
- Vs random: 94–100% thắng, kill 8–9%, 500 bước.

## Đánh giá
- Kill gần như bằng 0 (0.2–0.8%) trước base; điểm đến từ draw 44% ở hard.
- Transfer kém (0.144): policy hard không dùng được cho easy→hard.
- So với QMIX + v2 (`vdn_qmix_heur2` 0.007): v1 dễ hơn nên kết quả khá hơn, nhưng vẫn thấp.

## Kết luận
- QMIX không thoát khỏi dải 0.0–0.3 khi train với heuristic; trần value-based vẫn 0.433–0.459.
