# mappo_coma_heur — COMA, đối thủ heuristic bot v1 (valid)

Config: `CRITIC_MODE=coma`, `OPPONENT_MODE=heuristic`, shaping mặc định. S_B = **0.432** (hard 0.432 / easy 0.409).

## Kết quả
- Hard vs base: 0% win, **draw 84%**, loss 16%, kill 0%, death 4.3%, 494 bước.
- Easy/transfer vs base: draw 82% / 50%, kill 0%.
- **Vs random: draw 76%** (hard), kill 0%.

## Đánh giá: cùng một kiểu "đứng yên", S_B bị thổi bởi draw
- Kill 0% ở cả 6 dòng → policy không giao chiến.
- S_B 0.432 gồm ~0.336 từ draw (0.8 × 0.5 × 0.84) + chênh lệch death thấp; **không phản ánh năng lực**.
- Ba thuật toán policy-based với cùng đối thủ heuristic v1: MAPPO 0.304, IPPO 0.059, COMA 0.432 — tất cả kill 0, xác nhận **đối thủ mạnh không kèm thưởng công kích = policy né tránh**.

## Kết luận
- Không dùng S_B để so sánh các run này; phải đọc kill%/win% (đều ~0).
- Chờ 4 run `heuristic2` (bot v2 chủ động) và các run còn lại của v1 (`vdn/qmix/qplex/qtran/maddpg_heur`) để hoàn thiện bảng.
