# mappo_rand_ippo_nopen — IPPO (local critic) + no attack penalty (valid)

Config: `CRITIC_MODE=local`, `ATTACK_PENALTY=0`, `BASE_MIX_PROB=0`. S_B = **0.202** (hard 0.127 / easy 0.202).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill ~100%, 45–68 bước.
- Transfer random: 100% thắng.

## Chưa tốt ở đâu
- Hard vs base: chỉ thắng 8%, kill 60.0%, death **97.3%**, 205 bước.
- Easy→hard vs base: thắng 14%, kill 77.7%, death 96.0% → S_B 0.202.
- S_B 0.202, **thấp hơn** IPPO mặc định (`mappo_rand_ippo` = 0.349).

## Nguyên nhân khả dĩ
- Bỏ attack penalty giúp MAPPO (0.472→0.695) nhưng **hại IPPO**: local critic thiếu thông tin toàn cục, cộng thêm aggression không kiểm soát → policy lao vào chết (death 96–97%).
- IPPO không có cơ chế phối hợp toàn đội; khi tăng aggression, các agent chết rời rạc thay vì áp đảo.
- Tương tác thuật toán–shaping rõ rệt: cùng một thay đổi reward có thể tốt cho central critic nhưng xấu cho local critic.

## Đề xuất
- Không queue thêm IPPO + shaping aggression. IPPO không phải hướng chính trong protocol baseline-free; nếu cần, chỉ giữ IPPO mặc định để so sánh.
