# vdn_rand_qmix_ehp02 — QMIX + enemy-HP shaping 0.2 (valid)

Config: `VALUE_ALGO=qmix`, `ENEMY_HP_SHAPING=0.2`, `BASE_MIX_PROB=0`. S_B = **0.237** (hard 0.237 / easy 0.027).

## Tốt ở đâu
- Hard vs base: draw 36%, death chỉ 6.8% — sống sót tốt.
- Hard vs random: draw 30%, death 3.1%.

## Chưa tốt ở đâu
- **Kill 0%** ở mọi cặp hard (base, random, transfer).
- Hard vs random **thua 70%**, win 0%.
- Easy vs random chỉ thắng 5%, thua 85%, kill 2.0%.
- Easy vs base thua 100%, death 100%.
- S_B 0.237 chủ yếu nhờ draw; không có combat thực sự.

## Nguyên nhân khả dĩ
- QMIX + ehp02 học hành vi **né tránh hoàn toàn**: kill 0%, draw cao, death thấp.
- Mixer QMIX không hội tụ; enemy-HP shaping không đủ tạo tín hiệu tấn công cho value-based.
- Khác MAPPO: ehp02 đưa MAPPO lên 0.880 hard; QMIX chỉ 0.237 và kill 0.

## Đề xuất
- Loại QMIX khỏi hướng shaping. Value-based không cạnh tranh trong protocol baseline-free.
