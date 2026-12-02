# vdn_rand_qplex_focus05 — QPLEX + focus-fire shaping 0.5 (valid)

Config: `VALUE_ALGO=qplex`, `FOCUS_SHAPING=0.5`, `BASE_MIX_PROB=0`. S_B = **0.277** (hard 0.023 / easy 0.277).

## Tốt ở đâu
- Easy→hard vs base: draw 50%, death 23.3% — sống sót tốt.
- Easy vs random: thắng 70%.

## Chưa tốt ở đâu
- Hard vs base: **thua 98%**, kill **0.44%**, death 85.9%, 266 bước.
- Easy vs base: thua 85%, kill 0%, death 59.9%.
- Easy→hard vs base: draw 50%, thua 50%, kill **0%**.
- Random rows: hard chỉ thắng 44% vs random, kill 4.5%.
- S_B 0.277 chủ yếu nhờ draw; kill gần 0.

## Nguyên nhân khả dĩ
- QPLEX + focus cũng rơi vào draw equilibrium; focus shaping không tạo được hành vi dứt điểm vì Q-value phẳng.
- Kill trước base 0–0.4%: policy gần như không giao chiến.
- Xác nhận QPLEX không khả thi với mọi shaping đã thử.

## Đề xuất
- Loại QPLEX hoàn toàn; không queue thêm.
