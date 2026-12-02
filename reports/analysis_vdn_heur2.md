# vdn_heur2 — VDN vs tactical bot v2 (valid)

Config: `VALUE_ALGO=vdn`, `OPPONENT_MODE=heuristic2`, shaping mặc định. S_B = **0.108** (hard 0.108 / easy 0.000).

## Kết quả
- Hard vs base: thắng 6%, **thua 94%**, kill 7.5%, death 47.4%, 500 bước.
- Easy (transfer) vs base: thua 100%, kill 30.9%, death 99.9%.
- Vs random: hard win 88% (kill 7.7%, death 3.0% — thắng nhờ sống sót), easy/transfer 100%.

## Đánh giá
- Đối thủ v2 giúp policy **sống sót tốt hơn** (death vs random 3% thay vì ~100%) nhưng **không đánh bại được base** (6% win).
- So với MAPPO cùng đối thủ (`mappo_heur2` 0.548): value-based kém hơn 5 lần → giới hạn nằm ở **cơ chế học off-policy**, không phải đối thủ.
- So với value-based + combat preset (`vdn_combat` 0.434 toàn draw; `qmix_combat` ≈0): không có cải thiện rõ rệt nào cho nhánh value.

## Kết luận
- Value-based vẫn đứng ở nhóm 0.1–0.43 dù đổi đối thủ random → heuristic v1 → heuristic v2.
- Ứng viên value-based tốt nhất vẫn là `qmix_scale81` (0.433), thuộc cấu hình cũ không dùng preset combat.
