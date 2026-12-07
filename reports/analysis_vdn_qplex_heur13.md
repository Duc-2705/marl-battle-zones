# vdn_qplex_heur13 — QPLEX vs heuristic v13 (valid)

Config: `VALUE_ALGO=qplex`, `OPPONENT_MODE=heuristic13`, shaping mặc định. S_B = **0.144** (hard 0.088 / transfer 0.144).

## Kết quả
- Hard vs base: win 0%, draw 12%, **thua 88%**, kill 0.2%, death 60.7%, 304 bước → 0.088.
- Easy vs base: thua 100%, kill 0.0%, death 34.1% → 0.066.
- Transfer vs base: win 2%, draw 20%, thua 78%, kill 0.2%, death 52.5% → 0.144.
- Vs random: thắng 98–100%, kill 15–24%, death ~2%.

## Đánh giá
- Gần như **không hạ được quân nào** trước base (kill 0–0.2%) — lại là kiểu policy "đứng yên" của nhánh value-based.
- Thua random 2% ở hard, còn lại thắng nhờ sống sót 500 bước, không dứt điểm.
- Xếp hạng QPLEX theo đối thủ: v1 heuristic 0.290 → **v13 0.144** → combat+random 0.443.

## Kết luận
- Đổi sang đối thủ mạnh hơn (v13) làm QPLEX **giảm** điểm — xác nhận lần nữa: value-based không hưởng lợi từ đối thủ mạnh khi thiếu tín hiệu học tốt.
- Đây chính là khoảng trống mà vòng `*_geo_*` (teacher guidance) đang nhắm vào.
