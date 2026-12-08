# vdn_qplex_geo — QPLEX + geometry imitation/ranking (minimal) (valid)

Config: `VALUE_ALGO=qplex`, v13 curriculum, `GEO_IMIT_WEIGHT=0.2`, `GEO_RANK_WEIGHT=0.8`, không replay/shaping. S_B = **0.398** (hard 0.316 / transfer 0.398).

## Kết quả
- Hard vs base: thua 42%, **draw 58%**, **kill 0.0%**, death 16.4%, 490 bước → 0.316.
- Easy vs base: thua 75%, draw 25%, kill 0.2% → 0.245.
- Transfer vs base: draw **68%**, thua 28%, kill 0.7%, death 6.4% → **0.398**.
- Vs random: thắng 88–100%, kill 3–7%.

## Đánh giá
| QPLEX | S_B | kiểu chơi |
|---|---:|---|
| heuristic v13 thuần | 0.144 | hoà, 0 kill |
| **geo minimal** | **0.398** | draw 58–68%, 0 kill |
| geo_full | 0.265 | hoà, 0 kill |
| qplex_combat (preset + random) | 0.443 | hoà, 0 kill |

- Minimal giúp QPLEX từ 0.144 → 0.398, nhưng vẫn **0 kill trước base** — policy chọn đứng yên/giữ quân thay vì dứt điểm.
- Thấp hơn cả bản combat preset (0.443), tức teacher không giúp QPLEX vượt trần cũ.
- Kém xa VDN (0.939) và QTRAN (0.930) cùng teacher.

## Kết luận
- Xếp hạng value-based với teacher tối giản: **VDN 0.939 > QTRAN 0.930 ≫ QMIX 0.517 (transfer) > QPLEX 0.398**.
- Chỉ VDN và QTRAN là ứng viên value-based thực sự; QPLEX/QMIX nên loại.
