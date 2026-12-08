# vdn_qmix_geo — QMIX + geometry imitation/ranking (minimal) (valid)

Config: `VALUE_ALGO=qmix`, v13 curriculum, `GEO_IMIT_WEIGHT=0.2`, `GEO_RANK_WEIGHT=0.8`, không replay/shaping. S_B = **0.517** (hard 0.053 / transfer 0.517).

## Kết quả
- Hard vs base: **thua 100%**, kill 53.1%, **death 100%**, chỉ **47 bước** → 0.053.
- Easy vs base: win 55%, draw 5%, kill 15.0%, death 11.9% → 0.563.
- Transfer vs base: win 36%, draw 32%, kill 9.9%, death 9.2% → **0.517**.
- Vs random: 100% thắng, kill 41–95%.

## Đánh giá
| QMIX | S_B hard | ghi chú |
|---|---:|---|
| heuristic v13 thuần | 0.036 | thua base |
| geo_full (replay + shaping) | 0.036 | chết sạch |
| **geo minimal** | **0.053** | vẫn thua 100% ở hard |
| qmix_rand_nopen (trần cũ) | 0.439 | draw 46% |

- QMIX **vẫn sụp ở hard** ngay cả với bản tối giản: kill 53% nhưng chết sạch trong 47 bước — policy lao vào giao tranh không giữ đội hình.
- Điểm 0.517 chủ yếu đến từ **transfer** (draw 32%, death thấp), không phải hard.
- So với VDN 0.939 và QTRAN 0.930 cùng teacher: QMIX kém xa — mixer + ranking loss có thể xung đột mạnh hơn.

## Kết luận
- Value-based với teacher tối giản: **VDN 0.939 > QTRAN 0.930 ≫ QMIX 0.517** (QPLEX/MADDPG đang chờ).
- QMIX là mixer duy nhất không hưởng lợi từ teacher — nên loại khỏi danh sách ứng viên nộp.
