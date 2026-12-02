# mappo_rand_ehp02 — enemy-HP shaping 0.2 (valid)

Config: `ENEMY_HP_SHAPING=0.2`, `BASE_MIX_PROB=0`. S_B = **0.8795** (hard 0.8795 / easy 0.0001).

## Tốt ở đâu
- Hard vs base: thắng **94%**, kill 98.7%, chỉ 64.7 bước — kết quả hard tốt nhất trong toàn bộ batch valid.
- Hard vs random: 100% thắng, kill 100%, 37 bước.
- S_B hard 0.8795, vượt xa `mappo_rand_focus05` (0.705) và `mappo_rand_nopen` (0.695).

## Chưa tốt ở đâu
- Easy policy **chết hoàn toàn**: easy vs random thua 100%, kill **0%**, 500 bước; easy vs base thua 100%, death 100%.
- Easy→hard vs base: thua 100%, kill 0% → S_B easy 0.0001.
- Death hard vẫn 71.2%.

## Nguyên nhân khả dĩ
- Enemy-HP shaping thưởng giảm tổng HP địch trong view → hard policy học cách áp sát và dứt điểm rất hiệu quả (kill 98.7%).
- Ở easy, potential này có thể tạo hành vi ngược: policy đi vòng/không giao chiến (kill 0% vs random) — có thể do scale shaping lấn át hoặc tương tác với layout easy.
- Đây là hiện tượng tách biệt setting rõ nhất từ trước tới nay: hard rất mạnh, easy vô dụng.

## Đề xuất
1. `mappo_rand_ehp01` — `ENEMY_HP_SHAPING=0.1`: giảm một nửa lực shaping, kỳ vọng cứu easy policy mà vẫn giữ hard >0.8.
2. `mappo_rand_ehp02_nopen` — `ENEMY_HP_SHAPING=0.2` + `ATTACK_PENALTY=0`: thêm aggression để easy policy chịu tấn công, kỳ vọng hard >0.88.
