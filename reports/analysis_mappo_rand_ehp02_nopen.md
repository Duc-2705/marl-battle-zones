# mappo_rand_ehp02_nopen — enemy-HP 0.2 + no attack penalty (valid)

Config: `BASE_MIX_PROB=0`, `ENEMY_HP_SHAPING=0.2`, `ATTACK_PENALTY=0`. S_B = **0.347** (hard 0.347 / easy 0.254).

## Tốt ở đâu
- Hard vs base: thắng 30%, kill 85.4%, death 94.4%, 144 bước.
- Easy policy được cứu một phần: easy→hard vs base thắng 20%, kill 82.4% (so với **0%** của `ehp02` không nopen).
- Random rows: 100% thắng, kill 100%.

## Chưa tốt ở đâu
- Hard vs base death vẫn **94.4%**; S_B hard 0.347, giảm mạnh so với `ehp02` (0.880).
- Easy vs base: chỉ thắng 5%, death 98.4%.
- Easy→hard vs base: thua 78%, death 96.8% → S_B easy 0.254.

## Nguyên nhân khả dĩ
- Thêm `ATTACK_PENALTY=0` vào ehp02 làm mất cân bằng: ehp02 vốn đã tăng aggression, bỏ attack penalty đẩy thêm → policy lao vào chết (death 94–98%).
- Đổi lại easy policy bớt “chết” hơn (từ 0 lên 0.254) nhưng hard mất gần 0.53 S_B.
- Tổng S_B 0.347 < ehp02 (0.880): **ehp02 đơn lẻ vẫn tốt hơn**.

## Đề xuất
- Không queue thêm tổ hợp ehp + nopen. Kết luận: enemy-HP shaping chỉ nên dùng đơn lẻ (`ehp02`), dù easy policy vẫn là điểm yếu cần giải quyết riêng.
