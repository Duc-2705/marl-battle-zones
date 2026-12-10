# Duel — teammate v19 (QMIX apex spatial vanguard) vs our strongest MAPPO and QTRAN

Kernel: `phongnguyen0301/duel-v19-vs-ours` · hard · 25 seed pairs mỗi cặp (cả hai bên) · 500 cycles.
- Đối thủ: `v19_hard.pt` (chạy lại từ notebook của teammate, S_B 0.951 — tái lập khớp) — greedy
- Ta: `mappo_geo` (0.981) argmax + sample; `vdn_qtran_geo_floor_b16` (0.976) greedy

## Kết quả

| Cặp đấu | Thắng | Hoà | Thua | Kill | Death | Bước |
|---|---:|---:|---:|---:|---:|---:|
| **MAPPO ta (argmax) vs v19** | **12/50 (24%)** | 2 | 36 | 77.5% | 80.2% | 500 |
| MAPPO ta (sample) vs v19 | 0/50 | 0 | 50 | 71.9% | 94.3% | 401 |
| QTRAN ta (argmax) vs v19 | 0/50 | 0 | 50 | 61.8% | 81.1% | 500 |

Theo bên (MAPPO argmax): đỏ 6–0–19, xanh 6–2–17 → cân bằng.

## Đánh giá

1. **v19 mạnh hơn v17** đúng như họ ghi nhận nội bộ: MAPPO ta thắng v17 44% nhưng chỉ **24% trước v19**.
2. Nhưng **v19 yếu hơn "strongest MAPPO" của truonghoange** trong đối đầu với ta: checkpoint đó khiến MAPPO ta chỉ thắng 6%, còn v19 cho ta 24%.
3. Ta vẫn giao chiến tốt (kill 77.5% — cao nhất từ trước tới nay trước một đối thủ mạnh) nhưng death 80.2% nên thua trên điểm sau 500 bước.
4. QTRAN thua sạch (0%) — tiếp tục xác nhận value-based của ta yếu trong đối kháng trực tiếp.

## Bảng đối đầu tổng hợp (MAPPO mappo_geo, argmax)

| Đối thủ | Tỉ số | Tỉ lệ thắng |
|---|---|---|
| "Strongest MAPPO" (truonghoange) | 3–2–45 | 6% |
| v19 QMIX (teammate, S_B 0.951) | 12–2–36 | **24%** |
| v17 VDN (teammate, S_B 0.953) | 22–5–23 | **44%** |
| VDN h8_s (nhóm khác) | 10–30 | 25% |
| MAPPO nhóm khác | 48–1 | 96% |

## Kết luận

- Thứ tự sức mạnh đối kháng thực tế (trước mặt ta): **"strongest MAPPO" > v19 ≈ VDN h8_s > v17 > MAPPO nhóm khác**.
- Điều này **không khớp** với S_B trên staff (v19 0.951 < v17 0.953 nhưng v19 mạnh hơn trong duel) — thêm bằng chứng S_B không đo được khả năng đối kháng.
- QTRAN `qtran_floor_b16` vẫn chỉ mạnh trên giấy, thua sạch mọi đối thủ ngoài.

## Ghi chú kỹ thuật

- Lần tải đầu, `kaggle kernels output` chỉ trả `.log` (file `duel_results.json` cũ còn sót từ thư mục copy) → phải tải lại vào thư mục trống và đọc lại. Kết quả trong báo cáo này lấy từ bản tải đúng.
