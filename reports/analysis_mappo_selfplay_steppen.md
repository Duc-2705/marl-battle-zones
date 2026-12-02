# mappo_selfplay_steppen — MAPPO self-play + step -0.005 (valid)

Config: `OPPONENT_MODE=selfplay`, `STEP_REWARD=-0.005`, `BASE_MIX_PROB=0`. S_B = **0.783** (hard 0.150 / easy 0.783).

## Tốt ở đâu
- Easy→hard vs base: **thắng 82%**, kill 80.2%, death 61.7% → S_B 0.783.
- Easy vs base trên easy: thắng 100%, kill 78.8%.
- Easy vs random 100%, kill 98.2%.

## Chưa tốt ở đâu
- Hard vs base: draw 24%, thua 76%, **kill 0.6%**, death 46.7% → S_B hard 0.150.
- Hard vs random: thắng 100% nhưng kill chỉ 10.9%, 500 bước.
- Episode dài 400–500 bước ở hầu hết cặp.

## Nguyên nhân khả dĩ
- Step penalty phá draw equilibrium, easy policy tấn công thật và transfer tốt (82% thắng base).
- Hard policy vẫn yếu: train trực tiếp trên hard + self-play snapshot khó hội tụ; kill 0.6% cho thấy gần như không giao chiến.
- So sánh: IPPO step -0.005 = 0.586; IPPO step -0.01 = 0.909 → **step -0.01 mạnh hơn**, và MAPPO step -0.005 (0.783) nằm giữa.

## Đề xuất
1. `mappo_selfplay_step01_hi` — MAPPO self-play + step -0.01 + **hard init from easy**: tận dụng easy policy 0.783 để cứu hard policy (giống chiến lược đã queue cho IPPO).
2. `mappo_selfplay_step01` (đã pending) — MAPPO step -0.01 không hard-init, để so sánh.
