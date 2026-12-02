# vdn_qplex_league_default — QPLEX vs league of snapshots (valid)

Config: `VALUE_ALGO=qplex`, `OPPONENT_MODE=league`, `RANDOM_MIX=0.2`, `BASE_MIX_PROB=0`. S_B = **0.076** (hard 0.054 / easy 0.076).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 71.0% / 24.8%.
- Transfer random: 100% thắng.

## Chưa tốt ở đâu
- Hard vs base: thua 98%, kill 34.7%, death **97.2%**, 96 bước.
- Easy vs base: thua 75%, draw 25%, kill 0.5%, death 44.8%.
- Easy→hard vs base: thua 88%, kill 0.6%, death 72.7%.
- S_B 0.076 — thấp hơn QPLEX self-play (0.005) một chút nhưng vẫn vô dụng.

## Nguyên nhân khả dĩ
- QPLEX + league không hội tụ: mixer advantage gần phẳng, policy không học được combat trước base.
- Kill trước base 0.5–34.7%, death 45–97% → vừa thụ động vừa chết.
- Xác nhận lần cuối: QPLEX không khả thi trong protocol baseline-free, ở cả 3 chế độ random/selfplay/league.

## Đề xuất
- Loại QPLEX hoàn toàn. Không queue thêm.
