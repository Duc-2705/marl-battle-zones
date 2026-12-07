# mappo_ippo_heur13 — IPPO vs heuristic v13 (valid)

Config: `CRITIC_MODE=local` (IPPO), `OPPONENT_MODE=heuristic13`, shaping mặc định. S_B = **0.571** (hard 0.571 / easy 0.479).

## Kết quả
- Hard vs base: win 30%, **draw 58%**, thua 12%, kill 4.4%, death 5.8%, 500 bước → 0.571.
- Easy vs base: win 25%, draw 45%, thua 30%, kill 3.1%, death 3.9% → 0.479.
- Transfer vs base: win 10%, draw 54%, thua 36%, kill 1.1%, death 3.3% → 0.394.
- Vs random: 100% thắng cả 3 setting, kill 11–15%, 500 bước.

## Đánh giá
- IPPO (critic cục bộ) cao hơn COMA (0.379) và gần MAPPO không preset (0.564), chủ yếu nhờ **draw 54–58%**.
- Chuyển giao kém: transfer chỉ 10% thắng — policy hard không mang sang được setting khác.
- Trước random thắng nhưng kill thấp (11–15%/500 bước) → lối chơi phòng thủ, không dứt điểm.

## Kết luận
- Trong nhóm không combat preset với v13: MAPPO 0.564 · IPPO 0.571 · COMA 0.379 — IPPO nhỉnh nhất nhưng vẫn cùng dải.
- Cần combat preset để vượt 0.6 (MAPPO + preset đạt 0.701).
