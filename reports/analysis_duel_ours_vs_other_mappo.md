# Duel — ta vs MAPPO của nhóm khác trong lớp (`model/mappo_hard.pt`)

Kernel: `phongnguyen0301/duel-ours-vs-other-mappo` · hard · 25 seed pairs mỗi cặp (cả hai bên) · 500 cycles · đối thủ greedy.

## Kết quả: **thắng đậm** với MAPPO của ta

| Model của ta | Thắng | Hoà | Thua | Kill | Death |
|---|---:|---:|---:|---:|---:|
| **MAPPO mappo_geo (argmax)** | **48/50 (96%)** | 1 | 1 | 69.5% | 58.0% |
| MAPPO mappo_geo (sample) | 34/50 (68%) | 3 | 13 | 77.7% | 72.0% |
| QTRAN qtran_floor_b16 (argmax) | 8/50 (16%) | 3 | 39 | 58.7% | 67.3% |

Theo bên (MAPPO argmax): đỏ 24 thắng – 1 hoà – 0 thua; xanh 24 – 0 – 1 → gần như tuyệt đối cả hai màu.

## Đánh giá

1. **MAPPO `mappo_geo` (greedy) thắng 96%** trước MAPPO của nhóm khác — đây là lần đầu ta áp đảo một model ngoài (v17: 44%, VDN h8_s: 25%).
2. Ngay cả bản **sample cũng thắng 68%** trước họ — khác hẳn khi đấu v17/VDN h8_s (sample 0%).
3. **QTRAN chỉ thắng 16%** — tiếp tục xác nhận: S_B cao không chuyển hoá thành thắng trận trước đối thủ khác loại.
4. Cùng thuật toán MAPPO nhưng chênh lệch lớn → khác biệt đến từ **cách train** (guidance teacher + curriculum + imitation) chứ không phải thuật toán.

## Bảng đối đầu tổng hợp của MAPPO mappo_geo

| Đối thủ | Tỉ số (argmax) |
|---|---|
| MAPPO nhóm khác | **48–1** (96%) |
| v17 apex_vanguard (teammate) | 22–23, 5 hoà (44%) |
| VDN h8_s (nhóm khác) | 10–30 (25%) |

## Kết luận

- `mappo_geo` với **argmax** là model mạnh nhất của ta khi đối đầu: 96% / 44% / 25% trước ba đối thủ ngoài.
- Nếu có hoạt động so tài giữa các nhóm, nộp `mappo_geo` (argmax) là lựa chọn tốt nhất hiện tại.
- QTRAN floor_b16 vẫn là model value-based mạnh nhất trên S_B nhưng yếu trong đối đầu trực tiếp.
