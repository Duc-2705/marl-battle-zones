# mappo_nopen_bi — no attack penalty + base-init

Config: `ATTACK_PENALTY=0`, `INIT_FROM_BASE=True`, mix 0.7. S_B = **0.9700** (hard 0.9700 / easy 0.9660).

## Tốt ở đâu
- Hard vs base: thắng **100%**, kill **100%**, chỉ 41.7 bước.
- Easy policy transfer: thắng **100%**, kill **100%**, 40.9 bước → S_B 0.966.
- Hard/easy vs random: 100% thắng, kill 100%, gần như không chết.
- Nhanh nhất trong nhóm ~0.97 (41 bước so với 191 của kl01_bi).

## Chưa tốt ở đâu
- Hard vs base death **30.0%**; easy→hard death **34.0%** (mappo_mix70: 7.8%).
- S_B 0.970 < 0.992 vì death; win/kill đã hoàn hảo.

## Nguyên nhân khả dĩ
- Bỏ attack penalty → policy tấn công không do dự, dứt điểm trong ~40 bước; base-init giữ đội hình và kill 100%.
- Cái giá là death ~30%: policy đánh đổi quân để kết thúc nhanh. Đây là trần của mọi cấu hình base-init + aggressive (dead05_bi 27.9%, kl01_bi 28.0%, nopen_bi 30.0%).
- Để vượt 0.992 cần giảm death xuống gần 10% mà vẫn giữ kill 100% — tức tăng phạt chết trong khi giữ aggression.

## Đề xuất
1. `mappo_nopen_dead12_bi` — `ATTACK_PENALTY=0`, `DEAD_PENALTY=-1.2`, `INIT_FROM_BASE=True`: tăng phạt chết vừa phải, giữ aggression.
2. `mappo_nopen_dead15_bi` — `ATTACK_PENALTY=0`, `DEAD_PENALTY=-1.5`, `INIT_FROM_BASE=True`: kiểm tra liệu phạt mạnh hơn có kéo death về <15% mà không làm policy thụ động.
