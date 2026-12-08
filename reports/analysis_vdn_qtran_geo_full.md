# vdn_qtran_geo_full — QTRAN + guidance + replay + shaping (valid)

Config: `VALUE_ALGO=qtran`, v13 curriculum, imitation 0.2 + ranking 0.8 + engagement replay + survivor 2.0 / outcome 0.6. S_B = **0.484** (hard 0.484 / transfer 0.189).

## Kết quả
- Hard vs base: **win 46%**, draw 4%, thua 50%, kill 73.2%, death 73.0%, 489 bước → 0.484.
- Easy vs base: win 35%, kill 86.7%, death 92.0% → 0.440.
- Transfer vs base: win 8%, kill 63.0%, death 96.2% → 0.189.
- Vs random: 100% thắng, kill 95–99%.

## Đánh giá
| Run | S_B hard | W/D/L | kill | death |
|---|---:|---|---:|---:|
| **vdn_geo** (VDN, imitation+ranking) | **0.939** | 100/0/0 | 93.0% | 54.1% |
| **vdn_qtran_geo_full** | **0.484** | 46/4/50 | 73.2% | 73.0% |
| vdn_qmix_geo_full | 0.036 | 0/0/100 | 36.1% | 100% |
| vdn_qplex_geo_full | 0.265 | 0/42/58 | 0.0% | 3.0% |
| qmix_scale81 (trần cũ) | 0.433 | 8/68/24 | 1.7% | 4.8% |

- QTRAN là bản "full" tốt nhất nhưng vẫn chỉ **ngang trần cũ** (0.484 vs 0.459–0.484), vì lối chơi đánh đổi quân: kill 73% nhưng death 73%.
- Transfer yếu (0.189) — chết 96% khi chuyển setting.

## Kết luận
- Thứ tự value-based: **VDN + imitation/ranking (0.939)** ≫ QTRAN full (0.484) > QPLEX full (0.265) > QMIX full (0.036).
- Kết luận chung của vòng `geo_full`: chỉ **bản tối giản** mới hiệu quả; bật replay + shaping làm mất cân bằng TD/imitation. Nếu muốn cứu QTRAN/QMIX/QPLEX, nên chạy lại chúng với đúng cấu hình của `vdn_geo` (chỉ imitation + ranking).
