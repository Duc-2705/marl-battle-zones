# Duel — mappo_survival vs v19, mappo_geo, qtran_floor_b16

Kernel: `phongnguyen0301/duel-survival-vs-all` · hard · 25 seed pairs mỗi cặp (cả hai bên) · 500 cycles · đối thủ greedy.

## Kết quả

| Cặp đấu | Thắng | Hoà | Thua | Kill | Death | Bước |
|---|---:|---:|---:|---:|---:|---:|
| survival vs **v19 QMIX** (argmax) | **0/50** | 0 | 50 | 79.0% | 99.6% | 63 |
| survival vs **v19** (sample) | 0/50 | 0 | 50 | 74.5% | 100% | 34 |
| survival vs **mappo_geo** | **11/50 (22%)** | 4 | 35 | 60.4% | 63.1% | 500 |
| survival vs **qtran_floor_b16** | **40/50 (80%)** | 0 | 10 | 72.8% | 65.3% | 500 |

## Đánh giá

1. **Survival shaping không tạo ra sức mạnh đối kháng**: vs v19 thua sạch, bị quét trong **34–63 bước** (death ~100%) — tệ hơn hẳn `mappo_geo` (24% trước v19).
2. **mappo_geo vẫn mạnh hơn survival** trong đối đầu trực tiếp: 35–11.
3. Nhưng **survival đè bẹp QTRAN 80%** — cho thấy khoảng cách policy-based vs value-based của ta trong duel vẫn rất lớn, bất kể shaping.
4. Lệch bên đáng chú ý ở cặp với QTRAN: đỏ 16–0–9, xanh 24–0–1.

## Tổng hợp: model nào mạnh nhất của ta trong đối kháng

| Model | vs v19 | vs mappo_geo | vs qtran |
|---|---:|---:|---:|
| **mappo_geo** | **24%** | — | — |
| mappo_survival | **0%** | 22% | **80%** |
| qtran_floor_b16 | 0% | 0%* | — |

\* Kết quả từ các duel trước: QTRAN chưa thắng model ngoài lẫn mappo.

## Kết luận

- **Shaping kiểu v19 (survivor/outcome/HP-swing) không chuyển hoá thành sức mạnh đối kháng** trong pipeline của ta; nó còn làm yếu trước đối thủ mạnh (bị quét nhanh).
- `mappo_geo` (imitation thuần, S_B 0.981) vẫn là model đấu tốt nhất của ta.
- Điều duy nhất survival làm được: đánh bại value-based của ta — nhưng đó không phải tiêu chí chọn model nộp.
