# vdn_qplex_selfplay_default — QPLEX vs self-play snapshot (valid)

Config: `VALUE_ALGO=qplex`, `OPPONENT_MODE=selfplay`, `BASE_MIX_PROB=0`. S_B = **0.005** (hard 0.001 / easy 0.005).

## Tốt ở đâu
- Gần như không có: easy vs random chỉ thắng 50%, draw 30%, kill 1.9%.
- Transfer random thắng 84% nhưng kill 9.3%.

## Chưa tốt ở đâu
- Hard vs base: thua 100%, kill **1.3%**, death 100%, 67 bước.
- Easy vs base: thua 100%, kill 5.1%, death 100%.
- Hard vs random: **thua 92%, kill 0%** — thậm chí không đánh được random.
- S_B 0.005 — thấp nhất toàn bộ batch valid.

## Nguyên nhân khả dĩ
- QPLEX + self-play phân kỳ hoàn toàn: mixer advantage gần phẳng, policy không học được hành vi tấn công ngay cả với random.
- QPLEX vốn đã kém ở random-only (0.047–0.449); self-play làm tệ hơn.
- Xác nhận QPLEX không khả thi trong protocol baseline-free.

## Đề xuất
- Loại QPLEX hoàn toàn. Không queue thêm.
