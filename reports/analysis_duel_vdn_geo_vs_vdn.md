# Duel — VDN của ta (geo shaping & geo minimal) vs VDN h8_s (nhóm khác)

Kernel: `phongnguyen0301/duel-vdn-geo-vs-vdn` · hard · 25 seed pairs mỗi cặp đấu · 500 cycles · cả hai greedy.
- Ta A: `vdn_geo_shaping_hard.pt` (S_B 0.966 — VDN mạnh nhất theo điểm)
- Ta B: `vdn_geo_hard.pt` (S_B 0.939 — VDN cân bằng nhất)
- Đối thủ: `vdn_h8_s_hard.pt`

## Kết quả: cả hai đều **thua 0 – 50**

| Model của ta | Tỉ số | Kill | Death | Bước |
|---|---|---:|---:|---:|
| `vdn_geo_shaping` (0.966) | **0 – 50** | 27.0% | 45.6% | 500 |
| `vdn_geo` (0.939) | **0 – 50** | 25.9% | 38.7% | 500 |

Thua đều cả hai màu (đỏ 0/25, xanh 0/25) — không phải yếu tố sân.

## Điểm đáng chú ý

- Đây là hai bản **thua ít quân nhất** trước VDN h8_s (death 39–46%, so với MAPPO 75%, QTRAN 96%, MADDPG 99%).
- Nhưng mọi trận đều **chạm 500 bước** và ta thua trên **số quân sống**: ta hạ ~26% quân địch, địch hạ ~40% quân ta → địch còn nhiều quân hơn khi hết giờ.
- Nói cách khác VDN của ta chơi **phòng thủ, không dứt điểm** — đúng lối "hoà nuôi điểm" từng thấy trên staff, nhưng trước một đối thủ chủ động thì bị dẫn điểm.

## So sánh toàn bộ các trận đã đấu với VDN h8_s

| Model của ta | Tỉ số | Kill | Death |
|---|---|---:|---:|
| **MAPPO mappo_geo** (0.981) | **10 – 30** | 72.1% | 75.1% |
| QTRAN vdn_qtran_geo (0.930) | 0 – 50 | 63.4% | 96.5% |
| VDN geo_shaping (0.966) | 0 – 50 | 27.0% | **45.6%** |
| VDN geo (0.939) | 0 – 50 | 25.9% | **38.7%** |
| MADDPG combat+selfplay (0.967) | 0 – 50 | 32.9% | 98.9% |

## Kết luận

- **VDN của ta không beat được VDN h8_s**, dù là bản mạnh nhất (0.966 trên staff).
- S_B cao của VDN đến từ việc **không mất nhiều quân** trước staff (kém chủ động), không phải từ khả năng thắng trận — trước đối thủ mạnh, chiến thuật này thua đều.
- MAPPO `mappo_geo` vẫn là model duy nhất thắng được trận (25%) trước đối thủ này.
