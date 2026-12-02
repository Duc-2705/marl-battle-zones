# mappo_ippo_heur — IPPO, đối thủ heuristic bot v1 (valid)

Config: `CRITIC_MODE=local`, `OPPONENT_MODE=heuristic`, shaping mặc định. S_B = **0.059** (hard 0.000 / easy 0.059).

## Kết quả
- Hard vs base: **thua 100%**, kill 0%, death 64.7%, 498 bước.
- Easy/transfer vs base: thua 94–100%, kill 0%.
- **Vs random: hoà 90–98%**, kill 0% — policy "đứng yên" hoàn toàn.

## Đánh giá
- Lặp lại đúng hiệu ứng của `mappo_heur` (0.304): khi đối thủ là bot mạnh mà **không có thưởng công kích**, policy học cách né tránh thay vì giao chiến.
- IPPO (critic cục bộ) còn tệ hơn MAPPO: hoà gần hết với random, thua sạch trước base.
- Kết luận hệ thống: **đối thủ mạnh hơn chỉ hữu ích khi kèm combat preset** (mask + atk 0.4), như đã thấy với MAPPO `heur_combat` 0.790.

## Đề xuất
- Các run heuristic v1 còn lại (`coma_heur`, `vdn/qmix/qplex/qtran/maddpg_heur`) dự kiến cùng kết cục; giữ để hoàn thiện bảng.
- Ưu tiên 4 run `heuristic2` (bot v2 chủ động tấn công ngay từ đầu) — kỳ vọng cao hơn hẳn vì đối thủ không còn "đứng chờ".
