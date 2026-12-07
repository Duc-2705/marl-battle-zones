# mappo_heur13 — MAPPO vs heuristic v13 (valid)

Config: `OPPONENT_MODE=heuristic13`, shaping mặc định, không combat preset. S_B = **0.564** (hard 0.262 / transfer 0.564).

## Kết quả
- Hard vs base: win 6%, draw 30%, thua 64%, kill 2.4%, death 8.6%, 500 bước → 0.262.
- Easy vs base: win 30%, draw 50%, thua 20%, kill 2.2%, death 1.5% → 0.541.
- Transfer vs base: win 40%, draw 34%, thua 26%, kill 12.3%, death 4.2% → 0.564.
- Vs random: 100% thắng cả 3 setting nhưng **500 bước**, kill 8–14%, death ~0.

## Đánh giá
- Đối thủ v13 mạnh hơn v2 nhiều (v13 thắng staff 100%) nhưng kết quả không tăng: `mappo_heur2` 0.548 → `mappo_heur13` 0.564, gần như tương đương.
- Policy học theo hướng **hoà - giữ quân** (draw 30–50%, kill 2–12%, death thấp) thay vì dứt điểm; trước random thắng nhưng không kết thúc trận.
- Hard vs base chỉ 6% thắng: bản không preset không đủ sức ép.

## Kết luận
- Đổi đối thủ v1 → v2 → v13 gần như không dịch chuyển chất lượng policy học được (0.55–0.57).
- Chênh lệch lớn đến từ **combat preset**, không phải đối thủ: xem `mappo_heur13_combat` (0.701).
