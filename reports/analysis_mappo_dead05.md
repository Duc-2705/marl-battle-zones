# mappo_dead05 — death penalty -0.5

Config: `BASE_MIX_PROB=0.7`, `DEAD_PENALTY=-0.5`. S_B = **0.926** (hard 0.576 / easy 0.926).

## Tốt ở đâu
- Easy policy rất mạnh: easy→hard vs base thắng 98%, kill 99.3%, death 57% → S_B 0.926, cao hơn easy policy của mappo_mix70 (0.890).
- Hard vs random hoàn hảo: 100% thắng, kill 100%, không chết.
- Hard vs base vẫn thắng 58%, kill 93% — aggression cao.

## Chưa tốt ở đâu
- Hard vs base chết tới **89.1%**, episode 239 bước: thắng nhưng đổi quân quá nhiều.
- S_B hard chỉ 0.576, thấp hơn nhiều mappo_mix70 (0.992) và base-init (0.977).
- Tổng S_B 0.926 < 0.95 → chưa đủ cạnh tranh.

## Nguyên nhân khả dĩ
- Giảm phạt chết từ -1.0 xuống -0.5 làm policy ưu tiên giao chiến bằng mọi giá; trên hard (zone ngẫu nhiên, địa hình bất lợi) nó lao vào base và chết hàng loạt.
- Easy policy hưởng lợi vì easy có lợi thế địa hình, aggression chuyển thành win nhanh.
- Trade-off rõ: aggression tăng nhưng survivability giảm.

## Đề xuất
1. `mappo_dead075` — `DEAD_PENALTY=-0.75`, mix 0.7: điểm giữa -0.5 và -1.0, kỳ vọng giữ kill cao mà giảm death.
2. `mappo_dead05_bi` — `DEAD_PENALTY=-0.5` + `INIT_FROM_BASE=True`: base-init thường tăng death, kết hợp phạt nhẹ có thể cân bằng aggression/survivability.
