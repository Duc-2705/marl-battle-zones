# vdn_rand_ehp02 — VDN + enemy-HP shaping 0.2 (valid)

Config: `VALUE_ALGO=vdn`, `ENEMY_HP_SHAPING=0.2`, `BASE_MIX_PROB=0`. S_B = **0.293** (hard 0.002 / easy 0.293).

## Tốt ở đâu
- Easy→hard vs base: **draw 48%, death 16.3%** — policy sống sót tốt.
- Easy vs random: thắng 100%; transfer random 100%.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill **0.35%**, death 98.0%, 180 bước.
- Easy vs base: thua 60%, draw 40%, kill 2.0%.
- Hard vs random: chỉ thắng 56%, kill 32.4% (tệ hơn VDN random).
- S_B 0.293 chủ yếu nhờ **draw** ở easy, không phải thắng; kill gần 0.

## Nguyên nhân khả dĩ
- Enemy-HP shaping không giúp VDN: Q-learning vẫn không học được combat; policy chọn né tránh (draw, death thấp).
- Khác MAPPO: ehp02 đưa MAPPO lên 0.880 ở hard, nhưng VDN chỉ 0.002.
- Value-based thiếu base-init và tín hiệu học ổn định; shaping dày không đủ.

## Đề xuất
- Không queue thêm VDN + shaping. Kết luận: value-based không cạnh tranh trong protocol baseline-free; tập trung MAPPO/IPPO self-play + step penalty.
