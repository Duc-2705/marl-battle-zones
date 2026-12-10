# Duel — symplay variants vs v19tech, v19, mappo_geo

Kernel: `phongnguyen0301/duel-sym-vs-all` · hard · 25 seed pairs mỗi cặp · 500 cycles · greedy.

## Kết quả

| Cặp đấu | Thắng | Hoà | Thua | Kill | Death | Bước |
|---|---:|---:|---:|---:|---:|---:|
| v19tech_sym vs v19tech | 15/50 (30%) | 1 | 34 | 85.0% | 93.3% | 270 |
| v19tech_sym vs v19 | 1/50 (2%) | 2 | 47 | 79.8% | 94.2% | 500 |
| v19tech_sym vs mappo_geo | **50/50 (100%)** | 0 | 0 | 85.6% | 66.5% | 397 |
| **geo_sym vs v19tech** | **32/50 (64%)** | 1 | 17 | 89.9% | 85.2% | 474 |
| **geo_sym vs v19** | **26/50 (52%)** | 3 | 21 | 84.9% | 84.1% | 500 |
| geo_sym vs mappo_geo | **49/50 (98%)** | 1 | 0 | 79.4% | 66.4% | 492 |

## Phát hiện lớn

1. **`geo_sym` là model đầu tiên của ta THẮNG v19 (52%)** — trước đó tốt nhất là 26% (v19tech) và 24% (mappo_geo). Đây là bước ngoặt đối kháng.
2. `geo_sym` cũng thắng **v19tech 64%** và **mappo_geo 98%** — vừa mạnh nhất nội bộ, vừa mạnh nhất trước đối thủ ngoài.
3. Symplay **không phải lúc nào cũng tốt**: trên nền v19tech, symplay làm sụp khả năng đấu v19 (26% → 2%) dù vẫn thắng mappo_geo 100%. Tác dụng phụ thuộc nền.
4. `geo_sym` giữ S_B gần kỷ lục (0.965/0.963 so với 0.981/0.964) trong khi đấu tốt hơn hẳn.

## Bảng đối kháng tổng hợp (argmax, % thắng)

| Model | vs v19 | vs v19tech | vs mappo_geo | S_B hard |
|---|---:|---:|---:|---:|
| **geo_sym** | **52%** | **64%** | **98%** | 0.965 |
| v19tech | 26% | — | 96% | 0.953 |
| v19tech_sym | 2% | 30% | 100% | 0.954 |
| mappo_geo | 24% | — | — | 0.981 |
| qtran_floor_b16 | 0% | — | 0% | 0.976 |

## Kết luận

- **`mappo_geo_sym` (mappo_geo + symplay 50%) là model tốt nhất tổng thể của ta hiện tại**: S_B 0.965/0.963 và thắng cả 3 đối thủ mạnh nhất.
- Nếu chỉ nộp một model và có đối kháng: chọn `geo_sym`. Nếu thuần S_B: `mappo_geo` (0.981/0.964).
- Bài học: symplay cần đi với **imitation mạnh (0.2)**; ghép với v19tech (imitation 0.15 + warm start) lại phản tác dụng.
