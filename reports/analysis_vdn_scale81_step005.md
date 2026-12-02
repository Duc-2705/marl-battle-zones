# vdn_scale81_step005 — VDN ×81 + step −0.005 (valid)

Config: `VALUE_ALGO=vdn`, `REWARD_SCALE=81`, `STEP_REWARD=-0.005`, `BASE_MIX_PROB=0`. S_B = **0.118** (hard 0.015 / easy 0.118).

## Tốt ở đâu
- Hard vs random vẫn tuyệt đối: thắng 100%, kill 35.7%, death 8.9%.
- Transfer vs random có tiến bộ so với VDN gốc: win 26%, draw 36% (thay vì thua phần lớn).

## Chưa tốt ở đâu
- Hard vs base: thua 100%, death 99.1%, kill 13.6%, chỉ 252 bước → S_B 0.015.
- **Easy policy sụp:** easy vs random **thua 85%**, kill 0.49%; easy vs base thua 80%, death 62.3% → S_B easy 0.118.
- S_B tổng 0.118 thấp hơn cả `vdn_scale81` (0.210) và `vdn_rand` (0.029 chỉ ở nhánh hard nhưng easy tốt hơn).

## Nguyên nhân khả dĩ
- Step −0.005 × scale 81 = −0.405/bước → phá hội tụ của cả hai setting, đúng như đã thấy ở `qmix_scale81_step005` (kill 0 hoàn toàn).
- Hard policy trở nên hung hãn nhưng chết gần hết (death 99%); easy policy mất khả năng thắng random — hai setting phân kỳ theo hai kiểu khác nhau.
- Củng cố kết luận: **không dùng step penalty khi `REWARD_SCALE` lớn**; VDN không thể vượt QMIX ×81 (0.433).

## Đề xuất
- Không thêm biến thể step + scale cho value-based.
- Chờ `vdn_fast`, `vdn_scale81_fast`, `vdn_double_scale81`, `vdn_qmix_double_scale81`, `vdn_scale81_eps` và 2 run MADDPG mới.
