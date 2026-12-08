# Duel — QTRAN vdn_qtran_geo (ta) vs VDN h8_s (nhóm khác)

Kernel: `phongnguyen0301/duel-qtran-geo-vs-vdn` · hard · 25 seed pairs (mỗi seed hai bên) · 500 cycles · cả hai greedy.
Ta: `qtran_hard.pt` (vdn_qtran_geo, S_B 0.930). Đối thủ: `vdn_h8_s_hard.pt`.

## Kết quả: **thua 0 – 50**

| | Tổng | Ta đỏ | Ta xanh |
|---|---:|---:|---:|
| Thắng | **0/50** | 0/25 | 0/25 |
| Kill | 63.4% | 64.0% | 62.9% |
| Death | 96.5% | 96.3% | 96.6% |
| Số bước TB | 277 | 287 | 268 |

- Hạ được **63% quân địch** (cao hơn MADDPG 33%) nhưng bị quét sạch gần như toàn bộ.
- Không có lợi thế bên — thua đều hai màu.
- Trận kéo dài 277 bước (MADDPG 258, MAPPO 500) — QTRAN giao chiến quyết liệt hơn nhưng không giữ được quân.

## So sánh ba model của ta trước VDN h8_s

| Model | Tỉ số | Kill | Death | Bước |
|---|---|---:|---:|---:|
| **MAPPO mappo_geo** (0.981) | **10 – 30** | 72.1% | **75.1%** | 500 |
| **QTRAN vdn_qtran_geo** (0.930) | 0 – 50 | **63.4%** | 96.5% | 277 |
| MADDPG combat+selfplay (0.967) | 0 – 50 | 32.9% | 98.9% | 258 |

## Nhận xét

- QTRAN là bản value-based **đấu tốt nhất** với VDN h8_s (kill 63% so với 33% của MADDPG), nhưng vẫn thua sạch.
- Vẫn chưa model nào của ta beat được VDN h8_s; MAPPO tiến gần nhất (25% thắng).
- S_B trên staff (0.93–0.98) không dự báo được kết quả trước một đối thủ mạnh hơn staff.

## Ghi chú kỹ thuật

Kaggle đã đổi layout mount dataset sang `/kaggle/input/datasets/<owner>/<slug>`; kernel thất bại 3 lần vì path cũ. Đã sửa notebook sang dò động: `next(q.parent for q in Path("/kaggle/input").rglob("qtran_hard.pt"))`.
