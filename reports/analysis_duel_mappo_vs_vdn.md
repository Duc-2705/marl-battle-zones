# Duel — MAPPO mappo_geo (ta) vs VDN h8_s (nhóm khác)

Kernel: `phongnguyen0301/duel-mappo-geo-vs-vdn` · hard · 20 seed pairs mỗi chế độ (mỗi seed chơi cả hai bên) · 500 cycles.
Ta: `mappo_hard.pt` (mappo_geo, S_B 0.981). Đối thủ: `vdn_h8_s_hard.pt` (greedy).

## Kết quả

| Chế độ | Thắng | Hoà | Thua | Kill | Death | Bước |
|---|---:|---:|---:|---:|---:|---:|
| **argmax** (ta greedy) | **10/40 (25%)** | 0 | 30 (75%) | 72.1% | 75.1% | 500 |
| sample (ta lấy mẫu) | 0/40 | 0 | 40 | 67.8% | 88.9% | 489 |

Theo bên (argmax): ta đỏ 5/20 thắng, ta xanh 5/20 thắng — cân bằng, không phải do màu quân.

## So với trận MADDPG trước đó

| Model của ta | vs VDN h8_s | kill | death |
|---|---|---:|---:|
| MADDPG combat + self-play (0.967) | **0 – 50** | 32.9% | 98.9% |
| **MAPPO mappo_geo (0.981)** | **10 – 30** (argmax) | **72.1%** | **75.1%** |
| MAPPO mappo_geo (sample) | 0 – 40 | 67.8% | 88.9% |

- MAPPO tiến bộ rất lớn: từ **thua sạch** lên **thắng 25%**, kill tăng gấp đôi (32.9% → 72.1%), death giảm (98.9% → 75.1%).
- Nhưng **vẫn chưa beat** VDN h8_s: 75% trận còn thua, và mọi trận đều chạm 500 bước (không bên nào bị quét sạch).
- Bất ngờ: bản **argmax mạnh hơn bản sample** khi gặp đối thủ này (25% vs 0%). Policy tất định của ta ổn định hơn; lấy mẫu thêm nhiễu làm tăng death (88.9%).

## Nhận xét

- S_B 0.981 đo trên staff **không** dự báo được kết quả trước một VDN mạnh hơn staff nhiều.
- Khoảng cách còn lại chủ yếu ở khả năng giữ quân khi giao tranh kéo dài (death 75%) và kết thúc trận (mean 500 bước).
- Hướng cải thiện: (1) train thêm với đối thủ mạnh nội bộ (self-play/league như MADDPG self-play), (2) tăng trọng số imitation, (3) thêm combat preset (vòng 29 đang chạy `mappo_geo_combat`).

## Kết luận

**Chưa beat được VDN h8_s**, nhưng MAPPO đã rút ngắn khoảng cách từ 0/50 lên 10/30 và là model của ta đấu tốt nhất với họ tới nay.
