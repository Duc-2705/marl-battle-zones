# mappo_ippo_selfplay_step01 — IPPO self-play + step reward -0.01 (valid)

Config: `CRITIC_MODE=local`, `OPPONENT_MODE=selfplay`, `STEP_REWARD=-0.01`, `BASE_MIX_PROB=0`. S_B = **0.909** (hard 0.073 / easy 0.909).

## Tốt ở đâu
- **Easy policy cực mạnh:** easy→hard vs base thắng **98%**, kill 77.9%, death 52.5% → S_B **0.909**.
- Easy vs base trên easy: thắng 100%, kill 69.4%.
- Hard/easy vs random và transfer random: 100% thắng, kill 78–91%.
- **S_B 0.909 là cao nhất trong toàn bộ batch valid** (vượt ehp02 0.880).

## Chưa tốt ở đâu
- Hard policy vẫn **thua base 100%**, kill 52.5%, death 79.3% → S_B hard 0.073.
- Episode 500 bước ở hầu hết cặp (kể cả khi thắng) — vẫn còn dấu hiệu kéo dài trận.

## Nguyên nhân khả dĩ
- Step penalty -0.01 đủ mạnh để phá hoàn toàn draw equilibrium: policy tấn công thật, kill tăng vọt.
- Easy policy học được chiến thuật tổng quát tốt, transfer sang hard thắng 98% base.
- Hard policy (train trực tiếp trên hard) lại kém — có thể do self-play snapshot + hard layout khó, hoặc dao động huấn luyện; trong khi easy policy transfer lại ổn định.

## Đề xuất
1. `mappo_ippo_selfplay_step01_hi` — IPPO self-play + step -0.01 + **hard init from easy**: tận dụng easy policy 0.909 để cứu hard policy (hợp lệ, không dùng pretrained ngoài).
2. `mappo_selfplay_step01` — MAPPO self-play + step -0.01: kiểm tra central critic có hưởng lợi tương tự.
