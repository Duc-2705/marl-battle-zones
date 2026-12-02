# vdn_vdn_rand_qplex_ehp02 — QPLEX + enemy-HP shaping 0.2 (valid)

Config: `VALUE_ALGO=qplex`, `ENEMY_HP_SHAPING=0.2`, `BASE_MIX_PROB=0`. S_B = **0.292** (hard 0.292 / easy 0.256).

## Tốt ở đâu
- Hard vs base: draw 48%, thua 50%, **death 16.5%** — sống sót tốt.
- Easy→hard vs base: draw 42%, death 12.4%.
- Random rows: thắng ~100%, death thấp.

## Chưa tốt ở đâu
- Kill gần như **0%** ở mọi cặp với base (0.22%).
- Hard vs base chỉ thắng 2%; easy vs base thắng 0%.
- S_B 0.292 chủ yếu nhờ draw + death thấp, không phải thắng.
- Hard vs random kill chỉ 19.8%, episode 500 bước.

## Nguyên nhân khả dĩ
- QPLEX + ehp02 cũng rơi vào **draw equilibrium**: policy học né tránh, không giao chiến; kill 0.2%.
- Enemy-HP shaping không tạo được tín hiệu combat cho QPLEX vì mixer advantage gần phẳng.
- Xác nhận QPLEX không khả thi trong protocol baseline-free, kể cả khi thêm shaping.

## Đề xuất
- Loại QPLEX hoàn toàn; không queue thêm.
