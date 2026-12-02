# vdn_qtran_league_default — QTRAN vs league of snapshots (valid)

Config: `VALUE_ALGO=qtran`, `OPPONENT_MODE=league`, `RANDOM_MIX=0.2`, `BASE_MIX_PROB=0`. S_B = **0.025** (hard 0.025 / easy 0.012).

## Tốt ở đâu
- Hard vs random: thắng 100%, kill 98.0%.
- Easy vs random: thắng 100%, kill 61.2%.
- Transfer random: 100% thắng.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 24.6%, death **99.9%**, 116 bước.
- Easy vs base: thua 100%, kill 0.6%, death 100%.
- Easy→hard vs base: thua 98%, kill 0.5%, death 96.2%.
- S_B 0.025 — thấp hơn QTRAN random (0.284) và self-play (0.095).

## Nguyên nhân khả dĩ
- QTRAN + league không hội tụ: factorisation loss + đối thủ đa dạng → Q_tot lệch, policy lao vào chết.
- Kill trước base 0.5–24.6%, death ~100%: vừa thụ động vừa bị quét sạch.
- Xác nhận lần cuối: QTRAN thất bại ở cả 3 chế độ.

## Đề xuất
- Loại QTRAN hoàn toàn. Không queue thêm.
