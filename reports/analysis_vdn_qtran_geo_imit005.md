# vdn_qtran_geo_imit005 — QTRAN imitation 0.05 (valid)

Config: `VALUE_ALGO=qtran`, v13-only + floors, imitation 0.05. S_B = **0.826** (hard 0.515 / transfer 0.826).

## Kết quả
- Hard vs base: win 52%, thua 48%, kill 95.3%, **death 96.2%**, 103 bước → 0.515.
- Easy vs base: win 100%, kill 99.7%, death 81.2% → 0.859.
- Transfer vs base: win 88%, draw 2%, kill 98.5%, death 84.7% → **0.826**.
- Vs random: 100% thắng.

## Đánh giá: QTRAN cần imitation cao, càng thấp càng hỏng hard
| QTRAN imitation | đối thủ | hard | transfer |
|---|---|---:|---:|
| 0.05 | v13 thuần | 0.515 | 0.826 |
| 0.10 | v13 thuần | 0.870 | 0.817 |
| 0.15 | — | *(chưa chạy)* | — |
| **0.20** | **curriculum** | **0.927** | **0.934** |

- Xu hướng đơn điệu: imitation càng cao (trong dải đã thử) QTRAN càng tốt; 0.05 làm hard sụp (thắng 52%, death 96%).
- Ngược với VDN (đỉnh ở 0.10). Mixer tuyến tính đơn giản hơn (VDN) cần ít guidance hơn; QTRAN có thêm ràng buộc tối ưu nên cần nhiều guidance hơn.

## Kết luận
- `vdn_qtran_geo_floor` (imit 0.2 + curriculum + sàn) vẫn là QTRAN tốt nhất: **0.927/0.934**.
- Đóng hồ sơ quét imitation cho QTRAN; hướng còn lại nếu muốn cải thiện là thử imit 0.25–0.3 với curriculum (chưa chạy).
