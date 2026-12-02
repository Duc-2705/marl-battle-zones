# vdn_rand_qtran_ehp02 — QTRAN + enemy-HP shaping 0.2 (valid)

Config: `VALUE_ALGO=qtran`, `ENEMY_HP_SHAPING=0.2`, `BASE_MIX_PROB=0`. S_B = **0.034** (hard 0.027 / easy 0.034).

## Tốt ở đâu
- Hard vs random: thắng 100%, kill 36.6%.
- Easy vs random: thắng 100%; transfer random 94%.

## Chưa tốt ở đâu
- Hard vs base: **thua 98%**, kill 10.1%, death 91.1%, 131 bước.
- Easy vs base: thua 35%, draw 65%, kill 0%, death 5.5% (draw-heavy).
- Easy→hard vs base: thua 96%, kill 2.1%, death 84.2%.
- S_B 0.034, thấp hơn QTRAN random (0.284) và self-play (0.095).

## Nguyên nhân khả dĩ
- Enemy-HP shaping không giúp QTRAN: factorisation loss vẫn không hội tụ; policy chọn né tránh/draw hoặc chết.
- Kill trước base 2–10%, death 84–91%: vừa thụ động vừa bị quét sạch.
- Xác nhận QTRAN thất bại với mọi shaping đã thử.

## Đề xuất
- Loại QTRAN hoàn toàn; không queue thêm.
