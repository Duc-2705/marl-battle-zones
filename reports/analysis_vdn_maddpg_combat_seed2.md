# vdn_maddpg_combat_seed2 — combat MADDPG 25/25, seed 2 (valid)

Config: notebook MADDPG combat của thành viên, easy 25 / hard 25, `TRAIN_SEED=2`. S_B = **0.942** (hard 0.942 / easy 0.466).

## Kết quả
- Hard vs base: **thắng 100%**, kill 97.1%, death 54.7%, 404 bước → 0.942.
- Easy (transfer) vs base: thắng 46%, kill 78.9%, death 81.3% → 0.466.
- Vs random: 100% win, kill ~100%, 37–93 bước.

## Bức tranh seed của cấu hình 25/25 (random opponent)
| seed | S_B hard | S_B transfer |
|---|---|---|
| 0 | 0.607 | 0.222 |
| 1 | 0.930 | 0.264 |
| 2 | **0.942** | **0.466** |

- **2/3 seed đạt ≥0.93**, 1 seed kém (0.607) → tỉ lệ “trúng” ~2/3, trung bình hard ≈ 0.83.
- So với self-play (0.967 và 0.859 qua 2 seed): random-opponent có đỉnh cao hơn nhưng đuôi thấp hơn; self-play ổn định hơn.
- Dòng transfer vẫn là điểm yếu (0.22–0.47), không phụ thuộc seed.

## Kết luận
- 0.93–0.97 là năng lực **có thật nhưng xác suất**: cứ 3 seed thì ~2 đạt, 1 sụp.
- Chiến lược nộp bài hợp lý: chạy nhiều seed, chọn seed tốt dựa trên val không dùng base (ví dụ đánh giá trên random + self-play snapshots), hoặc dùng self-play để giảm phương sai.
