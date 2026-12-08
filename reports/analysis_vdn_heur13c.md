# vdn_heur13c — VDN vs v13 curriculum (valid)

Config: `VALUE_ALGO=vdn`, `OPPONENT_MODE=heuristic13_curriculum` (v13 15/35/65% + Random), shaping mặc định. S_B = **0.250** (hard 0.250 / easy 0.031).

## Kết quả
- Hard vs base: win 4%, **draw 34%**, thua 62%, kill 2.4%, death 20.6%, 500 bước → 0.250.
- Easy vs base: thua 95%, kill 4.6%, death 71.2% → 0.031.
- Transfer vs base: thua 80%, kill 1.6%, death 36.6% → 0.107.
- Vs random: hard thắng 96%, nhưng easy chỉ 30% và transfer 42%.

## Đánh giá
- Curriculum giúp hơn v13 thuần (`vdn_heur13` 0.071) nhưng vẫn chỉ ở mức hoà — draw 34% ở hard, kill 2.4%.
- Trước random lại **yếu đi rõ rệt** ở easy (30% thắng) và transfer (42%) — policy bị kéo lệch về lối chơi ứng phó heuristic.
- Xếp hạng VDN: random+combat 0.434 > **v13 curriculum 0.250** > v1 heuristic 0.245 > v13 thuần 0.071 > v2 heuristic 0.108.

## Kết luận
- Với VDN, curriculum không tạo ra bước nhảy như với MAPPO (0.830/0.956) — value-based vẫn thiếu tín hiệu học.
- Kỳ vọng còn lại cho nhánh value nằm ở vòng `*_geo_*` (teacher imitation/ranking + engagement replay), đang chờ slot.
