# vdn_rand_qmix_nopen — QMIX + no attack penalty (valid)

Config: `VALUE_ALGO=qmix`, `ATTACK_PENALTY=0`, `BASE_MIX_PROB=0`. S_B = **0.439** (hard 0.439 / easy 0.012).

## Tốt ở đâu
- Hard vs base: **thắng 20%, draw 46%, death chỉ 9.1%** — có tiến bộ rõ so với QMIX random (0.252; thắng 0%).
- Hard vs random: thắng 100%, kill 26.1%.
- Transfer random: thắng 98%, kill 58.8%.

## Chưa tốt ở đâu
- Hard vs base kill chỉ **3.7%**, 498 bước — thắng nhờ draw/điểm, không dứt điểm.
- Easy policy sụp: easy vs base thua 100%, death 100%, kill 11.1%; easy S_B 0.012.
- Easy→hard vs base thua 100%, death 100%.
- S_B 0.439 chủ yếu nhờ draw + death thấp; combat thực chất còn yếu.

## Nguyên nhân khả dĩ
- Bỏ attack penalty giúp QMIX aggressive hơn (có 20% thắng base, death giảm mạnh), nhưng policy vẫn chưa học dứt điểm (kill 3.7%) và dễ sụp ở easy.
- Value-based thiếu base-init; QMIX mixer vẫn dao động.

## Đề xuất
1. `vdn_rand_qmix_nopen_step01` — QMIX + no attack penalty + `STEP_REWARD=-0.01`: phạt kéo dài trận để tăng kill/win (draw 46% hiện tại), tương tự cơ chế đã giúp IPPO self-play.
