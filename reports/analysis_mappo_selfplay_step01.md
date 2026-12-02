# mappo_selfplay_step01 — MAPPO self-play + step reward -0.01 (valid)

Config: `OPPONENT_MODE=selfplay`, `STEP_REWARD=-0.01`, `BASE_MIX_PROB=0`. S_B = **0.426** (hard 0.029 / easy 0.426).

## Tốt ở đâu
- Easy vs base trên easy: **thắng 95%**, kill 80.4%, death 59.6%.
- Easy→hard vs base: thắng 40%, kill 73.7%.
- Random rows: 100% thắng, kill 94–98%.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 28.4%, death 99.6%, chỉ 95 bước.
- S_B 0.426 — kém hơn hẳn MAPPO step -0.005 (0.783) và IPPO step -0.01 (0.909).
- Episode 450–500 bước ở hầu hết cặp.

## Nguyên nhân khả dĩ
- Step penalty -0.01 quá mạnh với MAPPO central critic: hard policy lao vào chết (death 99.6%), easy policy vẫn tốt nhưng transfer chỉ 40%.
- So sánh: IPPO step -0.01 = 0.909; MAPPO step -0.005 = 0.783; MAPPO step -0.01 = 0.426.
- **Tương tác thuật toán × step penalty rất rõ**: cùng -0.01 tốt cho IPPO nhưng hại MAPPO.

## Đề xuất
- Không queue thêm MAPPO step -0.01. Giữ `mappo_selfplay_steppen` (-0.005, 0.783) và `mappo_ippo_selfplay_step01` (-0.01, 0.909) làm best.
