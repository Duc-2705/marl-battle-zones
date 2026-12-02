# mappo_selfplay_default — MAPPO vs self-play snapshot (valid)

Config: `OPPONENT_MODE=selfplay`, `BASE_MIX_PROB=0`. S_B = **0.490** (hard 0.088 / easy 0.490).

## Tốt ở đâu
- Easy vs base: **draw 70%, thắng 14%, thua 16%**, death 3.3% — gần như không chết.
- Easy→hard vs base: draw 70%, thắng 14%, death 3.3% → S_B 0.490.
- Hard/easy vs random: thắng 100% (kill 8–78%).

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 36.7%, death 49.0%, 500 bước.
- Kill rất thấp: easy vs base 0.8%, transfer base 1.4%, transfer random 8.4%.
- Hard vs random kill 77.7% nhưng 500 bước — dứt điểm chậm.
- S_B 0.490 chủ yếu nhờ **draw** ở easy, không phải thắng.

## Nguyên nhân khả dĩ
- Self-play MAPPO cũng rơi vào **draw equilibrium**, nhưng khác IPPO: hard vẫn thua 100% thay vì draw.
- Policy học cách sống sót/ né tránh ở easy (death 3%), trong khi hard không đủ lực để chống base.
- Không có tín hiệu phạt kéo dài trận; `step_reward=0` và kill reward thưa.

## Đề xuất
- Đã có `mappo_selfplay_steppen` (step -0.005) trong pending — đúng hướng để phá draw equilibrium.
- Không queue thêm biến thể self-play thuần.
