# mappo_rand_ehp02_step01 — enemy-HP 0.2 + step -0.01 (valid)

Config: `BASE_MIX_PROB=0`, `ENEMY_HP_SHAPING=0.2`, `STEP_REWARD=-0.01`. S_B = **0.275** (hard 0.050 / easy 0.275).

## Tốt ở đâu
- Hard/easy vs random: 100% thắng, kill 100%.
- Easy vs base trên easy: thắng 50%, kill 90.5%.
- Easy→hard vs base: thắng 24%, kill 76.7% (so với 0% của ehp02 thuần).

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 49.6%, death **99.9%**, chỉ 80 bước.
- Easy→hard death 93.6%.
- S_B hard 0.050 — sụp so với `ehp02` thuần (0.880).

## Nguyên nhân khả dĩ
- Ehp02 vốn đã tăng aggression mạnh; step penalty -0.01 cộng thêm áp lực thời gian → policy lao vào chết ngay (death ~94–100%).
- Easy được cải thiện nhẹ (từ 0 lên 0.275) nhưng hard mất gần 0.83 S_B.
- Tiếp tục xác nhận: **các shaping/penalty mạnh không nên stack**; ehp02 và step penalty chỉ hiệu quả khi dùng riêng với cơ chế phù hợp (step hợp với self-play).

## Đề xuất
- Không queue thêm tổ hợp ehp + step. `ehp02` thuần vẫn là hard tốt nhất (0.880); step penalty thuần + self-play là tổng thể tốt nhất (0.909).
