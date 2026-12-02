# vdn_rand — VDN, random opponent (valid)

Config: `VALUE_ALGO=vdn`, `BASE_MIX_PROB=0`. S_B = **0.029** (hard 0.029 / easy 0.010).

## Tốt ở đâu
- Easy vs random: thắng 100%, kill 76.9% (nhưng 500 bước).
- Transfer random: thắng 100%, kill 63.4%.
- Hard vs random: thắng 98%, kill 54.7%, death 34.9% (500 bước).

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 29.3%, death **100%**, chỉ 38.5 bước.
- Easy→hard vs base: thua 100%, kill 8.7%, death 98.7% → S_B 0.010.
- Ngay cả vs random cũng chậm: episode 500 bước, kill chỉ 55–77%.
- S_B 0.029 — thấp nhất trong batch valid; kém xa MAPPO (0.47–0.88).

## Nguyên nhân khả dĩ
- VDN không có base-init và không có đối thủ mạnh trong training → Q-value không học được chiến thuật trước base; policy chết ngay trong ~38 bước.
- ε-greedy + random opponent tạo tín hiệu thưa; TD learning cần nhiều dữ liệu hơn 55 phút để hội tụ.
- Episode 500 bước vs random cho thấy Q cũng chưa học được cách dứt điểm.

## Đề xuất
1. `vdn_rand_nopen` — `VALUE_ALGO=vdn` + `ATTACK_PENALTY=0`: bỏ attack penalty từng giúp MAPPO tăng mạnh (0.472→0.695); kiểm tra value-based có hưởng lợi.
2. `vdn_rand_ehp02` — `VALUE_ALGO=vdn` + `ENEMY_HP_SHAPING=0.2`: enemy-HP shaping đưa MAPPO lên 0.88; có thể giúp Q-learning có tín hiệu combat dày hơn.
