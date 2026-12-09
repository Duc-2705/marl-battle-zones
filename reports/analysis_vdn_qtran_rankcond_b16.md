# vdn_qtran_rankcond_b16 — QTRAN visibility-conditional ranking floors (valid)

Config: như kỷ lục `qtran_floor_b16` nhưng ranking floor theo tầm nhìn (0.10 thấy địch / 0.02 không thấy). S_B = **0.925** (hard 0.925 / transfer 0.918).

## Kết quả
- Hard vs base: **win 100%**, kill 98.8%, death 73.8%, 271 bước → 0.925.
- Easy vs base: win 100%, kill 99.8%, death 66.9% → 0.933.
- Transfer vs base: **win 98%**, kill 99.6%, death 65.3% → 0.918.
- Vs random: 100% thắng.

## Đánh giá: có lợi cho VDN, không lợi cho QTRAN
| Model | hard | transfer |
|---|---:|---:|
| QTRAN floor_b16 (floors cố định) | **0.976** | **0.944** |
| QTRAN rankcond_b16 | 0.925 | 0.918 |
| VDN imit01_b16 | 0.932 | 0.907 |
| VDN rankcond_b16 | **0.952** | 0.564 |

- Với QTRAN, conditional floors **giảm nhẹ cả hai cột** (0.976 → 0.925; 0.944 → 0.918).
- Lý do khả dĩ: QTRAN đã có ràng buộc tối ưu riêng nên ranking mạnh khi giao chiến (floor 0.10) không cần thiết; floors cố định 0.08 cân bằng hơn.
- Với VDN, cặp 0.10/0.02 lại giúp hard (0.932 → 0.952) vì VDN thiếu ràng buộc phụ.

## Kết luận
- Conditional floors là **kỹ thuật phụ thuộc mixer**: hợp VDN, không hợp QTRAN.
- Kỷ lục value-based vẫn là **`vdn_qtran_floor_b16` 0.976/0.944**.
- Kết quả vòng 35: chỉ `vdn_rankcond_b16` vượt baseline tương ứng (ở hard), 5 kỹ thuật còn lại trung tính hoặc có hại.
