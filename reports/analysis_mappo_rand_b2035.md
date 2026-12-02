# mappo_rand_b2035 — MAPPO random, easy 20 / hard 35 (valid)

Config: MAPPO mặc định (không combat preset), đối thủ random, `EASY_MINUTES=20`, `HARD_MINUTES=35`. S_B = **0.432** (hard 0.432 / easy 0.333).

## Kết quả
- Hard vs base: thắng 42%, thua 58%, kill 88.5%, death 92.4%, 140 bước → 0.432.
- Easy (transfer) vs base: thắng 30%, thua 68%, kill 78.7%, death 93.6% → 0.333.
- Vs random: 100% win, kill 100%, episode 36–51 bước.

## So sánh với budget mặc định (`mappo_rand` 25/30 = 0.472)
- Dồn thêm 5 phút cho hard (35) và cắt easy xuống 20 **không cải thiện hard** (0.432 < 0.472) và **làm transfer xấu đi** (0.333).
- Cùng kết luận với `rand_combat_b3025`: với MAPPO, 30 phút hard là đủ; cắt easy chỉ làm hại dòng transfer.
- Death vs base rất cao (92–94%) — policy mặc định đánh đổi quân mạnh, thiếu cơ chế giữ quân mà combat preset cung cấp.

## Kết luận
- Không thêm biến thể budget cho MAPPO.
- Chốt: MAPPO tốt nhất là `mappo_rand_combat` (0.940); MAPPO mặc định tốt nhất là `mappo_rand` 0.472 (25/30).
