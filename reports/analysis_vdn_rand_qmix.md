# vdn_rand_qmix — QMIX, random opponent (valid)

Config: `VALUE_ALGO=qmix`, `BASE_MIX_PROB=0`. S_B = **0.252** (hard 0.016 / easy 0.252).

## Tốt ở đâu
- Hard vs random: thắng 100%, kill 99.5%, death 2.6%.
- Transfer random: thắng 90%, death 0.2%.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 8.5%, death 92.4%, 270 bước.
- Easy policy vs base: thua 100%, kill 0.1%, draw 40% — policy gần như không giao chiến.
- Easy vs random: chỉ thắng 45%, draw 55%, kill 1.2%, 500 bước.
- S_B 0.252 — thấp hơn MAPPO rất nhiều (0.47–0.88), nhỉnh hơn VDN (0.029).

## Nguyên nhân khả dĩ
- QMIX không base-init: mixer + hypernetwork cần nhiều dữ liệu; random opponent không tạo áp lực đủ để Q-value học combat.
- Easy policy đặc biệt thụ động (kill 1.2% vs random) — dấu hiệu Q_tot phẳng ở setting easy.
- Hard policy học được cách diệt random nhưng không chuyển sang base.

## Đề xuất
1. `vdn_rand_qmix_ehp02` — QMIX + `ENEMY_HP_SHAPING=0.2`: enemy-HP shaping đã đưa MAPPO lên 0.88; kiểm tra QMIX có hưởng lợi.
2. `vdn_rand_qmix_nopen` — QMIX + `ATTACK_PENALTY=0`: bỏ attack penalty để tăng aggression (MAPPO tăng 0.47→0.70).
