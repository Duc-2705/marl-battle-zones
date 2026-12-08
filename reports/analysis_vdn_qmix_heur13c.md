# vdn_qmix_heur13c — QMIX vs v13 curriculum (valid)

Config: `VALUE_ALGO=qmix`, `OPPONENT_MODE=heuristic13_curriculum`, shaping mặc định. S_B = **0.327** (hard 0.246 / transfer 0.327).

## Kết quả
- Hard vs base: win 0%, **draw 40%**, thua 60%, kill 0.6%, death 14.7%, 486 bước → 0.246.
- Easy vs base: draw 50%, thua 50%, kill 0%, death 12.0% → 0.264.
- Transfer vs base: draw **58%**, thua 42%, kill 0.4%, death 5.9% → **0.327**.
- Vs random: hard 100% thắng, easy 75% (25% draw), transfer 88%.

## Đánh giá
- QMIX + curriculum là bản QMIX tốt nhất tới giờ (trước đó `qmix_rand_nopen` 0.439 vẫn cao hơn, nhưng đó là cấu hình random + no-penalty).
- Toàn bộ điểm đến từ **draw** (40–58%), kill gần như bằng 0 — đúng mô-típ "đứng yên, không mất quân" của value-based: death thấp (5.9–14.7%) nhưng không hạ được ai.
- Trước random lại tụt ở easy (75%) và transfer (88%) — policy bị kéo lệch bởi heuristic.

## Kết luận
- Curriculum giúp QMIX từ 0.036 (`qmix_heur13`) lên 0.327, tiến gần trần cũ 0.439 nhưng vẫn bằng draw.
- Nhánh value-based vẫn chờ vòng `*_geo_*` (teacher imitation/ranking) để có đòn bẩy thật.
