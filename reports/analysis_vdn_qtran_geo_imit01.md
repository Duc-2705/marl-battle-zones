# vdn_qtran_geo_imit01 — QTRAN imitation 0.1 + v13-only (valid)

Config: `VALUE_ALGO=qtran`, v13-only opponent + floors, imitation 0.1. S_B = **0.870** (hard 0.870 / transfer 0.817).

## Kết quả
- Hard vs base: win 94%, thua 6%, kill 99.4%, death 81.6%, 107 bước → 0.870.
- Easy vs base: win 85%, kill 98.8%, death 90.2% → 0.759.
- Transfer vs base: win 86%, draw 4%, kill 98.7%, death 86.2% → 0.817.
- Vs random: 100% thắng.

## Đánh giá: QTRAN cần imitation cao hơn VDN
| QTRAN | imitation | đối thủ | hard | transfer | death hard |
|---|---|---:|---:|---:|---:|
| **qtran_geo_floor** | **0.2** | curriculum | **0.927** | **0.934** | 72.7% |
| qtran_geo_imit01 | 0.1 | v13 thuần | 0.870 | 0.817 | 81.6% |
| qtran_geo_combo | 0.2 | v13 thuần | 0.882 | 0.799 | 85.1% |

- Với QTRAN, hạ imitation xuống 0.1 **không** giúp: cả hard lẫn transfer đều thấp hơn bản imit 0.2 + curriculum.
- Nghĩa là điểm tối ưu imitation **phụ thuộc mixer và đối thủ**: VDN cần 0.1 (với v13 thuần), QTRAN cần 0.2 (với curriculum trộn random).
- Death vẫn cao (81.6%) — QTRAN khó giữ quân hơn VDN khi cùng cấu hình.

## Kết luận
- **QTRAN tốt nhất vẫn là `vdn_qtran_geo_floor` (0.927/0.934)** — giữ imit 0.2 + curriculum.
- Không có cấu hình QTRAN nào đạt cả hai cột >0.9 như kỳ vọng; nhưng 0.927/0.934 vẫn là ứng viên transfer mạnh nhất của value-based.
- Chờ `qtran_geo_imit005`, `imit01_b16`, `imit01_shaping` để đóng vòng 33.
