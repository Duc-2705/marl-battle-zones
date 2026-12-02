# mappo_rand_b3025 — random opponent + easy 30 / hard 25 (valid)

Config: `EASY_MINUTES=30`, `HARD_MINUTES=25`, `BASE_MIX_PROB=0`. S_B = **0.214** (hard 0.214 / easy 0.053).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 100%, 36–41 bước.
- Transfer random: 100% thắng.

## Chưa tốt ở đâu
- Hard vs base: chỉ thắng 16%, kill 83.7%, death **97.8%**, 177 bước.
- Easy policy transfer sụp: easy→hard vs base thua 100%, kill 52.8%, death 99.9% → S_B easy 0.053.
- S_B 0.214, kém xa `mappo_rand` (25/30, S_B 0.472).

## Nguyên nhân khả dĩ
- Giảm hard từ 30 → 25 phút làm policy hard yếu trước base (death 97.8%).
- Tăng easy 25 → 30 không cải thiện transfer (easy policy vẫn chết 100% khi gặp base), vì random opponent không tạo áp lực đủ để học combat.
- Kết quả khớp với protocol cũ: 25/30 là phân bổ tốt nhất; bớt thời gian hard là hại.

## Đề xuất
- Không queue thêm biến thể budget. Giữ 25/30.
