# vdn_rand_qtran — QTRAN, random opponent (valid)

Config: `VALUE_ALGO=qtran`, `BASE_MIX_PROB=0`. S_B = **0.284** (hard 0.284 / easy 0.009).

## Tốt ở đâu
- Hard vs base: thắng 16%, draw 24%, kill 3.1%, death 43.4% — nhỉnh hơn VDN (0.029) và QMIX (0.016) ở nhánh hard.
- Easy vs random: thắng 100%, kill 97.0%.
- Transfer random: thắng 100%, kill 92.7%.

## Chưa tốt ở đâu
- Hard vs base vẫn thua 60%, kill 3.1% — gần như không gây sát thương.
- Easy policy vs base: thua 100%, kill 1.0%, death 91.5%, 224 bước.
- Hard vs random: kill 83.9% nhưng 500 bước — dứt điểm chậm.
- S_B 0.284, thấp hơn nhiều so với MAPPO (0.47–0.88).

## Nguyên nhân khả dĩ
- QTRAN không base-init: factorisation loss không hội tụ trong 55 phút; Q_tot yếu, policy chủ yếu học né tránh.
- Hard nhỉnh hơn VDN/QMIX nhờ loss phụ, nhưng easy vẫn sụp (kill 1% vs base).
- Không có đối thủ mạnh trong training nên tín hiệu combat thưa.

## Đề xuất
1. `vdn_rand_qtran_ehp02` — QTRAN + `ENEMY_HP_SHAPING=0.2`: bổ sung tín hiệu sát thương dày, kiểm tra loss QTRAN có hưởng lợi như MAPPO.
