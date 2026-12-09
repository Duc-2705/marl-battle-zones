# Internal duel — MAPPO mappo_geo vs QTRAN vdn_qtran_geo_floor_b16

Kernel: `phongnguyen0301/duel-mappo-vs-qtran` · hard · 25 seed pairs mỗi chế độ · 500 cycles.
- MAPPO `mappo_geo` (S_B 0.981) — chế độ argmax và sample
- QTRAN `vdn_qtran_geo_floor_b16` (S_B 0.976) — argmax

## Kết quả

| Chế độ MAPPO | Thắng | Hoà | Thua | Kill | Death | Bước TB |
|---|---:|---:|---:|---:|---:|---:|
| **argmax** | **16/50 (32%)** | 1 | 33 (66%) | 85.7% | 93.9% | 300 |
| sample | 2/50 (4%) | 1 | 47 | 71.7% | 91.4% | 464 |

- Theo bên (argmax): MAPPO thắng 8/25 khi đỏ, 8/25 khi xanh → cân bằng, không có lợi thế sân.
- Cả hai bên đều mất gần hết quân (death 91–94%): đây là trận "đánh đổi quân" hai chiều, không phải một bên áp đảo.

## Đánh giá

1. **QTRAN thắng đa số (66%)**, nhưng MAPPO thắng được 32% ở chế độ greedy — hai model gần cân sức, QTRAN nhỉnh hơn.
2. Bản **sample của MAPPO yếu hơn hẳn** (4%): lấy mẫu thêm nhiễu làm nó thua nhanh hơn — nhất quán với các duel trước (sample 0–40 trước VDN h8_s).
3. Kết quả này xác nhận **QTRAN 0.976 không phải "ăn may" trên staff**: nó đấu ngang ngửa với MAPPO 0.981 và nhỉnh hơn khi MAPPO lấy mẫu.

## Xếp hạng nội bộ (từ các duel)

| Cặp đấu | Kết quả |
|---|---|
| QTRAN floor_b16 (0.976) vs MAPPO mappo_geo (0.981) | QTRAN nhỉnh: 33–16 |
| MAPPO vs VDN h8_s (nhóm khác) | MAPPO thắng 25% |
| QTRAN floor_b16 vs VDN h8_s | QTRAN thắng 4% |

## Kết luận

- Hai model mạnh nhất của ta **gần cân bằng**, QTRAN nhỉnh hơn ở trận đối đầu trực tiếp.
- Nếu chỉ chọn một để nộp: MAPPO `mappo_geo` (0.981/0.964, transfer tốt hơn) hoặc QTRAN `qtran_floor_b16` (0.976/0.944) — cả hai đều là lựa chọn hợp lý; QTRAN có ưu thế khi đối thủ chủ động, MAPPO có ưu thế transfer.
