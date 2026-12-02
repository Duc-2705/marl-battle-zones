# vdn_qtran_selfplay_default — QTRAN vs self-play snapshot (valid)

Config: `VALUE_ALGO=qtran`, `OPPONENT_MODE=selfplay`, `BASE_MIX_PROB=0`. S_B = **0.095** (hard 0.031 / easy 0.095).

## Tốt ở đâu
- Hard vs random: thắng 100%, kill 94.7%.
- Easy vs random: thắng 100%.
- Transfer random: 100% thắng.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 31.2%, death **100%**, chỉ 90 bước.
- Easy vs base: thua 90%, kill 7.2%, death 29.2%.
- Easy→hard vs base: thua 90%, kill 28.1%, death 73.5% → S_B 0.095.
- S_B 0.095, tệ hơn QTRAN random (0.284) và league (0.1? tương đương).

## Nguyên nhân khả dĩ
- QTRAN factorisation loss không hội tụ trong 55 phút khi không có base-init; self-play làm đối thủ thay đổi, càng khó học.
- Kill trước base 28–31%, death 100% → lao vào chết.
- Xác nhận QTRAN không khả thi ở cả random/selfplay/league.

## Đề xuất
- Loại QTRAN khỏi hướng chính. Không queue thêm.
