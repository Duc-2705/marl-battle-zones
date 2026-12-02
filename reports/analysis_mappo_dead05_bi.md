# mappo_dead05_bi — death penalty -0.5 + base-init

Config: `DEAD_PENALTY=-0.5`, `INIT_FROM_BASE=True`, mix 0.7. S_B = **0.9721** (hard 0.9721 / easy 0.9683).

## Tốt ở đâu
- Hard vs base: thắng **100%**, kill **100%**, death 27.9%, chỉ 41 bước.
- Easy policy transfer: thắng **100%**, kill **100%**, death 31.7% → S_B 0.9683.
- Hard vs random: 100% thắng, kill 100%, không chết.
- Cân bằng tốt hơn hẳn `dead05` không init (0.926, hard 0.576): base-init sửa hard policy.

## Chưa tốt ở đâu
- Death 28–32% vẫn cao hơn mappo_mix70 (7.8%) → S_B 0.972 < 0.992.
- Episode 41–50 bước, rất nhanh nhưng đổi quân nhiều.

## Nguyên nhân khả dĩ
- Base-init cho policy khởi đầu mạnh; phạt chết nhẹ -0.5 giữ aggression → win/kill 100%.
- Death cao là cái giá của aggression + base-init; nếu tăng phạt chết vừa phải có thể giảm death mà vẫn giữ kill.

## Đề xuất
1. `mappo_dead12_bi` — `DEAD_PENALTY=-1.2` + `INIT_FROM_BASE=True`, mix 0.7: tăng phạt chết để kéo death 28% xuống, kiểm tra liệu S_B có vượt 0.99.
