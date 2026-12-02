# vdn_rand_nopen — VDN + no attack penalty (valid)

Config: `VALUE_ALGO=vdn`, `ATTACK_PENALTY=0`, `BASE_MIX_PROB=0`. S_B = **0.010** (hard 0.007 / easy 0.010).

## Tốt ở đâu
- Hard vs random: thắng 100%, kill 78.5%.
- Easy vs random: thắng 95%.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 7.1%, death **100%**, chỉ 50 bước.
- Easy vs base: thua 100%, kill 15.3%, death 100%.
- Easy→hard vs base: thua 100%, kill 9.7%, death 100%.
- S_B 0.010, gần như không cải thiện so với VDN random (0.029).

## Nguyên nhân khả dĩ
- Bỏ attack penalty không giúp VDN: Q-learning vẫn không học được combat trước base; policy lao vào chết trong ~50 bước.
- VDN thiếu base-init (bị cấm) và tín hiệu reward thưa; aggression tăng nhưng không có kỹ năng.
- Khác MAPPO: nopen giúp MAPPO (0.472→0.695) nhưng không giúp VDN.

## Đề xuất
- Không queue thêm VDN + shaping. Value-based không cạnh tranh được trong protocol baseline-free; tập trung vào MAPPO/IPPO self-play + step penalty.
