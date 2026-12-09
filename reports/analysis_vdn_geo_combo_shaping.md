# vdn_geo_combo_shaping — VDN combo + survivor/outcome (valid)

Config: floors + v13-only opponent + `SURVIVOR_TRADE_WEIGHT=2.0`, `OUTCOME_BONUS=0.6`. S_B = **0.747** (hard 0.747 / transfer 0.741).

## Kết quả
- Hard vs base: win 80%, thua 20%, kill 98.2%, **death 91.3%**, 142 bước → 0.747.
- Easy vs base: win 75%, kill 98.0%, death 91.0%, 105 bước → 0.714.
- Transfer vs base: win 76%, kill 97.2%, death 88.3% → 0.741.
- Vs random: 100% thắng, kill 96–99%.

## Đánh giá
| VDN | hard | transfer | death hard |
|---|---:|---:|---:|
| vdn_geo_shaping (chỉ shaping) | **0.966** | 0.033 | 22.5% |
| vdn_geo_combo (sàn + v13) | 0.814 | 0.716 | 89.1% |
| **vdn_geo_combo_shaping** | 0.747 | 0.741 | **91.3%** |

- Thêm shaping vào combo còn **làm tệ hơn** (0.814 → 0.747): death chạm 91.3%, trận 105–142 bước.
- Trước đây shaping **một mình** cho death 22.5% (bản tốt nhất về giữ quân); khi kết hợp với đối thủ v13 thuần + sàn, tác dụng đảo ngược hoàn toàn.

## Kết luận
- Ba đòn bẩy (sàn, v13 thuần, shaping) **không thể xếp chồng** — mỗi lần thêm vào đều đẩy policy xa hơn về phía all-in và giảm điểm.
- Chốt: dùng **đòn bẩy đơn lẻ**, chọn theo mục tiêu. `vdn_geo_shaping` giữ kỷ lục hard (0.966), `vdn_qtran_geo_floor` tốt nhất về tổng quát (0.927/0.934).
