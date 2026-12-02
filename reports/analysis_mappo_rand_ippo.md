# mappo_rand_ippo — IPPO (local critic), random opponent (valid)

Config: `CRITIC_MODE=local`, `BASE_MIX_PROB=0`. S_B = **0.349** (hard 0.189 / easy 0.349).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 100%, gần như không chết (36–42 bước).
- Transfer random: 100% thắng.
- Easy vs base trên easy: thắng 60%, kill 94.1% — có kỹ năng combat cơ bản.

## Chưa tốt ở đâu
- Hard vs base: chỉ thắng 14%, **death 97.9%**, kill 75.3%, 169 bước.
- Easy→hard vs base: thắng 32%, death 94.5% → S_B 0.349.
- S_B 0.349, thấp hơn MAPPO random (0.472) và kém xa MAPPO nopen (0.695).

## Nguyên nhân khả dĩ
- Local critic thiếu thông tin toàn cục → advantage nhiễu hơn khi phải đối đầu base; policy lao vào chết (death 98%).
- So với MAPPO cùng protocol, central critic giúp ổn định hơn rõ rệt (+0.123 S_B).
- IPPO vẫn học tốt vs random nhưng không đủ để chiến đấu với base.

## Đề xuất
1. `mappo_rand_ippo_nopen` — IPPO + `ATTACK_PENALTY=0`: bỏ attack penalty từng giúp MAPPO tăng mạnh (0.472→0.695); kiểm tra IPPO có hưởng lợi tương tự.
