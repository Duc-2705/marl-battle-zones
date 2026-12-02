# vdn_league_default — VDN vs league of snapshots (valid)

Config: `VALUE_ALGO=vdn`, `OPPONENT_MODE=league`, `RANDOM_MIX=0.2`, `BASE_MIX_PROB=0`. S_B = **0.247** (hard 0.247 / easy 0.082).

## Tốt ở đâu
- Easy vs random: thắng 100% (kill 26.9%).
- Transfer random: thắng 90%, kill 21.5%.
- S_B 0.247 cao hơn VDN random (0.029) nhờ draw nhiều.

## Chưa tốt ở đâu
- Hard vs base: **draw 44%, thua 56%, kill 0%**, death 29.5%, 490 bước.
- Hard vs random: **draw 52%, thua 48%, kill 0%**.
- Easy vs base: thua 100%, kill 20.5%, death 100%.
- Easy→hard vs base: thua 88%, kill 14.6%, death 80.6% → S_B 0.082.

## Nguyên nhân khả dĩ
- VDN league học **né tránh**: kill 0% ở hard, draw cao → S_B 0.247 chủ yếu từ draw, không phải thắng.
- League (snapshot cũ + random) không tạo được tín hiệu combat ổn định; Q-learning với ε-greedy hội tụ về hành vi an toàn/thụ động.
- Tương tự hiện tượng draw-equilibrium của IPPO self-play.

## Đề xuất
1. `vdn_league_steppen` — VDN league + `STEP_REWARD=-0.005`: phạt kéo dài trận để phá draw equilibrium, buộc policy giao chiến.
