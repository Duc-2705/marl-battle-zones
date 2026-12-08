# vdn_qtran_geo — QTRAN + geometry imitation/ranking (minimal) (valid)

Config: `VALUE_ALGO=qtran`, v13 curriculum, `GEO_IMIT_WEIGHT=0.2`, `GEO_RANK_WEIGHT=0.8`, không replay, không shaping. S_B = **0.930** (hard 0.930 / easy 0.851).

## Kết quả
- Hard vs base: **win 98%**, thua 2%, kill 90.7%, death 44.9%, 392 bước → **0.930**.
- Easy vs base: win 90%, draw 5%, kill 72.7%, death 62.2% → 0.851.
- Transfer vs base: win 70%, draw 2%, kill 84.3%, death 79.3% → 0.673.
- Vs random: 100% thắng, kill 95–98%.

## Đánh giá: cấu hình tối giản cứu QTRAN
| QTRAN | S_B hard | W/D/L | kill | death |
|---|---:|---|---:|---:|
| heuristic v13 thuần | 0.156 | 6/2/92 | 55.4% | 92.8% |
| geo_full (replay + shaping) | 0.484 | 46/4/50 | 73.2% | 73.0% |
| **geo minimal** | **0.930** | **98/0/2** | 90.7% | 44.9% |

- Từ 0.156 → **0.930** chỉ nhờ imitation + ranking, **không cần** replay/shaping.
- Lần đầu QTRAN giữ quân tốt (death 44.9%) trong khi thắng 98%.
- Xếp hạng value-based với teacher tối giản: VDN 0.939 > **QTRAN 0.930** ≫ QPLEX/QMIX (đang chờ).

## Kết luận
- Xác nhận lần nữa: **chỉ cần teacher imitation/ranking**, các thành phần "full" làm hỏng.
- QTRAN là ứng viên value-based thứ hai (0.930), sau `vdn_geo` 0.939.
