# Duel — teammate v17 (apex_vanguard) vs our strongest MAPPO and QTRAN

Kernel: `phongnguyen0301/duel-v17-vs-ours` · hard · 25 seed pairs mỗi cặp (cả hai bên) · 500 cycles.
- Đối thủ: `v17.pt` (apex_vanguard, S_B 0.953/0.951, teammate mkdayyyy) — greedy
- Ta: `mappo_geo` (0.981) — argmax + sample; `vdn_qtran_geo_floor_b16` (0.976) — greedy

## Kết quả

| Cặp đấu | Thắng | Hoà | Thua | Kill | Death | Bước TB |
|---|---:|---:|---:|---:|---:|---:|
| **MAPPO (argmax)** vs v17 | **22/50 (44%)** | 5 | 23 (46%) | 76.0% | 77.1% | 500 |
| MAPPO (sample) vs v17 | 0/50 | 0 | 50 | 72.2% | 93.0% | 438 |
| QTRAN (argmax) vs v17 | 0/50 | 0 | 50 | 58.5% | 77.3% | 500 |

Theo bên (MAPPO argmax): đỏ 12 thắng / 3 hoà / 10 thua; xanh 10 / 2 / 13 → cân bằng.

## Đánh giá

1. **MAPPO greedy gần như hoà với v17** (44% thắng, 10% hoà) — đây là kết quả tốt nhất của ta trước một model của teammate (trước đó vs VDN h8_s chỉ 25%).
2. **QTRAN thua sạch trước v17**, dù trên giấy 0.976 gần bằng MAPPO 0.981 — xác nhận lần nữa S_B staff không dự báo được đối đầu trực tiếp.
3. MAPPO **sample lại 0%** — policy lấy mẫu kém ổn định khi gặp đối thủ mạnh; bản greedy mới là "con át chủ bài".
4. QTRAN giữ được quân hơn (death 77.3%) nhưng không hạ được đủ địch (kill 58.5%) → thua trên điểm sau 500 bước.

## Xếp hạng đối đầu của ta (tổng hợp)

| Đối thủ | Model của ta tốt nhất | Kết quả |
|---|---|---|
| VDN h8_s (nhóm khác) | MAPPO mappo_geo (argmax) | 10–30 (25%) |
| **v17 apex_vanguard (teammate)** | **MAPPO mappo_geo (argmax)** | **22–23, 5 hoà (44%)** |
| QTRAN floor_b16 (nội bộ) | QTRAN (argmax) | 33–16 nhỉnh hơn MAPPO |

## Kết luận

- **MAPPO `mappo_geo` (greedy) là model đấu tốt nhất của ta**: 44% trước v17, 25% trước VDN h8_s.
- QTRAN `qtran_floor_b16` mạnh trên S_B và trong duel nội bộ nhưng **không chuyển hoá được thành thắng trận trước đối thủ mạnh bên ngoài**.
- Nếu chỉ chọn 1 model để nộp/đấu: MAPPO `mappo_geo` với chế độ **argmax**.
