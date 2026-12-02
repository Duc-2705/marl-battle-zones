# vdn_maddpg_combat_selfplay_seed1 — self-play, seed 1 (valid)

Config: MADDPG combat của thành viên, self-play (snapshot mới nhất của chính run), easy 30 / hard 25, `TRAIN_SEED=1`. S_B = **0.859** (hard 0.859 / easy 0.043).

## Kết quả
- Hard vs base: **thắng 92%**, kill 84.7%, death 61.3%, episode 482 bước → S_B 0.859.
- Easy (transfer) vs base: **thua 100%**, kill 42.6%, death 99.3% → S_B 0.043.
- Vs random: 100% win, kill ~98–100%, nhưng episode dài (458 bước hard).

## Ý nghĩa: self-play ổn định hơn random-opponent rõ rệt
| run | đối thủ | seed | S_B hard |
|---|---|---|---|
| combat_selfplay | selfplay | 0 | **0.967** |
| combat_selfplay_seed1 | selfplay | 1 | **0.859** |
| random 25/25 | random | 0 / 1 | 0.607 / 0.930 |
| random 30/25 | random | 0 / 1 | 0.933 / 0.194 |
| random 35/20 | random | 0 | 0.906 |

- Random-opponent: trung bình ~0.71 nhưng có run sụp còn 0.19.
- Self-play: 0.967 và 0.859 — **cả 2 seed đều ≥0.85**, khoảng biến thiên hẹp hơn nhiều. Đây là bằng chứng đầu tiên self-play giảm phương sai đúng như kỳ vọng.
- Cái giá: dòng easy-transfer sụp (0.477 → 0.043) và episode dài hơn (policy thận trọng hơn).

## Kết luận
- Self-play là hướng ổn định nhất cho **dòng hard**; nhưng dòng easy cần xử lý riêng (nhiều khả năng do actor easy bị kéo về chiến thuật phòng thủ của self-play).
- Ứng viên nộp bài: self-play seed0 (0.967) nếu chấp nhận hard-row; cần thêm seed để xác nhận ~0.85–0.97.
