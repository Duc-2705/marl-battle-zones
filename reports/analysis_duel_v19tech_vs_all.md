# Duel — v19tech MAPPO/IPPO vs v19 QMIX, mappo_geo, qtran_floor_b16

Kernel: `phongnguyen0301/duel-v19tech-vs-all` · hard · 25 seed pairs mỗi cặp · 500 cycles.

## Kết quả

| Cặp đấu | Thắng | Hoà | Thua | Kill | Death | Bước |
|---|---:|---:|---:|---:|---:|---:|
| **MAPPO v19tech vs v19** (argmax) | **13/50 (26%)** | 2 | 35 | 85.5% | 91.3% | 491 |
| MAPPO v19tech vs v19 (sample) | 0/50 | 0 | 50 | 80.9% | 98.9% | 152 |
| **MAPPO v19tech vs mappo_geo** | **48/50 (96%)** | 0 | 2 | 96.4% | 67.1% | 171 |
| **MAPPO v19tech vs qtran** | **50/50 (100%)** | 0 | 0 | 89.4% | 67.6% | 437 |
| IPPO v19tech vs v19 | 0/50 | 0 | 50 | 80.4% | 98.7% | 209 |
| **IPPO v19tech vs mappo_geo** | **32/50 (64%)** | 5 | 13 | 73.6% | 70.4% | 492 |
| **IPPO v19tech vs qtran** | **50/50 (100%)** | 0 | 0 | 79.5% | 57.4% | 482 |

## Phát hiện chính

1. **MAPPO v19tech đè bẹp mappo_geo 48–2 (96%)** dù S_B thấp hơn (0.953 vs 0.981). Đây là bằng chứng mạnh nhất tới giờ: **kỹ thuật v19 mua sức mạnh đối kháng, không mua điểm staff**.
2. **MAPPO v19tech vs v19: 26%** — nhỉnh hơn mappo_geo (24%) một chút; cả hai đều là model duy nhất có thắng trận trước v19.
3. **IPPO v19tech** thua v19 sạch (0%) nhưng thắng mappo_geo 64% và qtran 100% — IPPO yếu hơn MAPPO ở đối kháng đỉnh nhưng vẫn vượt value-based.
4. Bản **sample** vẫn 0% (như mọi duel trước) — greedy là chế độ đấu đúng.

## Bảng đối kháng tổng hợp (argmax)

| Model của ta | vs v19 | vs mappo_geo | vs qtran |
|---|---:|---:|---:|
| **MAPPO v19tech** | **26%** | **96%** | **100%** |
| mappo_geo (S_B 0.981) | 24% | — | — |
| IPPO v19tech | 0% | 64% | 100% |
| mappo_survival | 0% | 22% | 80% |
| qtran_floor_b16 | 0% | 0% | — |

## Kết luận

- **S_B trên staff và sức mạnh đối kháng tách rời nhau**: model điểm cao nhất (mappo_geo) thua model điểm thấp hơn (v19tech) 2–48 trong đối đầu trực tiếp.
- Nếu mục tiêu là **so tài/đối kháng**, cấu hình nộp nên là **MAPPO + v19tech** (features 33-dim + quadrant + hard mask + warm start); nếu mục tiêu là **S_B**, giữ `mappo_geo`.
- IPPO không nên dùng cho đối kháng đỉnh (thua v19 0%) dù S_B 0.947.
