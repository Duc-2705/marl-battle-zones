# mappo_b3025 — easy 30 / hard 25 phút

Config: `EASY_MINUTES=30`, `HARD_MINUTES=25`, mix 0.7. S_B = **0.971** (hard 0.971 / easy 0.889).

## Tốt ở đâu
- Hard vs base: thắng **100%**, kill **100%**, episode 49.5 bước — dứt điểm rất nhanh.
- Hard vs random: 100% thắng, kill 99.95%, không chết.
- Easy policy transfer: 0.889 — gần như y hệt mappo_mix70 (0.890), tức tăng easy từ 25→30 phút **không cải thiện transfer**.

## Chưa tốt ở đâu
- Hard vs base death **29.3%** (mappo_mix70: 7.8%) — thắng nhưng đổi quân nhiều.
- Easy→hard vs base death 60.8% (mappo_mix70: 60.0%) — không đổi.
- S_B 0.971 < 0.992 do death cao hơn.

## Nguyên nhân khả dĩ
- Bớt 5 phút hard (30→25) làm policy hard kém bền hơn: vẫn học được cách thắng nhưng không đủ thời gian tinh chỉnh survivability, nên death tăng mạnh.
- Tăng easy 25→30 không giúp transfer vì easy policy đã bão hoà ở 0.89; thời gian đó lẽ ra hữu ích hơn cho hard.
- Kết hợp với `mappo_mix70b2035` (easy 20/hard 35 = 0.290): cả hai cực đều hại → **25/30 là phân bổ tốt nhất**.

## Đề xuất
1. `mappo_dead12` — `DEAD_PENALTY=-1.2`, mix 0.7, giữ budget 25/30: thử giảm death ở các policy aggressive (nopen/b3025 đều death ~27–29%) mà không đổi phân bổ thời gian.
