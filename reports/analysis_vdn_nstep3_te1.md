# vdn_nstep3_te1 — 3-step returns with train-every 1 (valid)

Config: `NSTEP=3`, `VDN_TRAIN_EVERY=1` (khôi phục số update), imitation 0.2 + ranking 0.8, v13 curriculum. S_B = **0.349** (hard 0.071 / transfer 0.349).

## Kết quả
- Hard vs base: **thua 98%**, kill 52.2%, **death 97.7%**, 183 bước → 0.071.
- Easy vs base: win 35%, draw 45%, kill 4.1%, death 5.1% → 0.440.
- Transfer vs base: win 14%, draw 36%, kill 3.2%, death 10.0% → 0.349.
- Vs random: 100% thắng.

## Đánh giá: n-step bị bác bỏ dứt điểm
| VDN | S_B hard |
|---|---:|
| vdn_geo (1-step) | **0.939** |
| vdn_nstep3 (n=3, train_every 4) | 0.548 |
| **vdn_nstep3_te1 (n=3, train_every 1)** | **0.071** |

- Khôi phục số update **không** giúp; thậm chí còn tệ hơn (0.548 → 0.071), hard thua 98% với death 97.7%.
- Nguyên nhân sâu hơn: n-step off-policy target của ta không có importance correction; việc trộn transition nhiều bước làm target lệch mạnh khi policy đang thay đổi nhanh (đặc biệt với mixer φ).
- Kết luận: **n-step không dùng được** trong pipeline hiện tại, cần Retrace/importance ratio mới đáng thử lại.

## Kết luận vòng 32

- Sai: n-step, FeatureQ, replay, xếp chồng đòn bẩy ở cường độ cao.
- Đúng: **điều chỉnh cường độ imitation** — `vdn_geo_imit01` (imit 0.1) cho 0.939 hard / 0.767 transfer, tốt nhất cho VDN.
- Hướng vòng sau: quét imitation 0.05 / 0.15 cho VDN và áp dụng imit 0.1 cho QTRAN.
