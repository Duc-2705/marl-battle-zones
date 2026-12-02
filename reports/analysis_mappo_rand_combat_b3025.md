# mappo_rand_combat_b3025 — MAPPO combat preset, easy 30 / hard 25 (valid)

Config: combat preset (`ACTION_MASK`, `ATK_REWARD=0.4`, `DEAD_PENALTY=-0.2`, `STEP_REWARD=-0.002`, `APPROACH_COEF=0.4`, `ATTACK_PENALTY=0`), đối thủ random, budget easy 30 / hard 25. S_B = **0.822** (hard 0.822 / easy 0.657).

## Kết quả
- Hard vs base: thắng 88%, thua 12%, kill 98.6%, death 81.0%, 119 bước.
- Easy (transfer) vs base: thắng 66%, kill 93.9%, death 86.9%, 176 bước → 0.657.
- Vs random: 100% win, kill ~100%.

## So với bản 25/30 (`mappo_rand_combat` = 0.940)
- **Đổi budget sang easy không cải thiện transfer** (0.657 vs 0.658) nhưng **làm hard giảm 0.118** (0.940 → 0.822) vì hard chỉ còn 25 phút.
- Với MAPPO combat, **hard cần đủ 30 phút**; 25 phút cho easy là đủ (dòng transfer không tăng thêm).

## So sánh với MADDPG combat
- Ở MADDPG, 30/25 tốt hơn 25/25 (0.933 vs 0.607) — hướng ngược lại. Khác biệt do actor-critic off-policy vs on-policy: MAPPO cần nhiều dữ liệu hard hơn, MADDPG cần easy hội tụ kỹ hơn.
- Kết luận: budget tối ưu **phụ thuộc thuật toán**, không chuyển nguyên giữa hai họ.

## Kết luận
- Giữ `mappo_rand_combat` (25/30) = 0.940 làm cấu hình MAPPO tốt nhất.
- Không thêm biến thể budget cho MAPPO combat.
