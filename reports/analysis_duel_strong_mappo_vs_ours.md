# Duel — teammate "strongest MAPPO" (v13 balanced 18m) vs our MAPPO and QTRAN

Kernel: `phongnguyen0301/duel-strong-mappo-vs-ours` · hard · 25 seed pairs mỗi cặp (cả hai bên) · 500 cycles.
- Đối thủ: `submission/MAPPO_Hard_v13_balanced_18m.pt` (nhánh `policy-strong`, commit `3221d0d`) — greedy
- Ta: `mappo_geo` (0.981) argmax + sample; `vdn_qtran_geo_floor_b16` (0.976) greedgy

## Kết quả: **họ thắng đậm cả hai model của ta**

| Cặp đấu | Thắng | Hoà | Thua | Kill | Death | Bước |
|---|---:|---:|---:|---:|---:|---:|
| MAPPO ta (argmax) vs họ | **3/50 (6%)** | 2 | 45 | 66.2% | 76.4% | 494 |
| MAPPO ta (sample) vs họ | 0/50 | 0 | 50 | 62.4% | 92.2% | 338 |
| QTRAN ta (argmax) vs họ | **4/50 (8%)** | 1 | 45 | 73.1% | 83.0% | 500 |

Theo bên: MAPPO ta đỏ 1–1–23, xanh 2–1–22 (không lệch sân). QTRAN thắng 4 trận đều khi đá xanh.

## Đánh giá

1. **Checkpoint của họ mạnh hơn hẳn mappo_geo trong đối đầu trực tiếp** (45–3), dù `mappo_geo` có S_B 0.981 trên staff và từng thắng MAPPO nhóm khác 96%.
2. Điều này khẳng định: **S_B trên staff không đo được sức mạnh đối kháng**. Model của họ được tối ưu trực tiếp cho **K/D và survivor margin** trong đối đầu nội bộ, nên thắng duel.
3. MAPPO ta vẫn giao chiến (kill 66%) nhưng bị hạ nhiều hơn (death 76%) — thua trên số quân sống sau 500 bước.
4. QTRAN cũng chỉ 8% — nhất quán với mọi duel trước: value-based của ta yếu trong đối kháng.

## Notebook của họ có gì đáng học

- `survival_coef=3` (survivor margin) + `dead_penalty=-0.35` — thưởng chênh lệch quân sống, không chỉ thắng/thua.
- **Chọn checkpoint theo K/D** trên validation (best-of-4: incumbent, 6m, 12m, final) với điều kiện không giảm số trận thắng.
- Finetune tiếp từ checkpoint 20 phút + 18 phút (tổng 38 phút), luân phiên hai bên khi train.
- Đối thủ train: random 10% + heuristic13 45% + checkpoint của chính họ 45%.

## Hệ quả cho ta

- Nếu mục tiêu là **đối đầu**, cần đổi mục tiêu huấn luyện: thêm survivor-margin mạnh hơn và **chọn checkpoint theo K/D**, thay vì tối ưu S_B trên staff.
- `mappo_geo` vẫn là model tốt nhất cho **S_B/transfer**, nhưng không phải model mạnh nhất khi so tài.
- Đề xuất vòng sau: MAPPO + `survival_coef≈3` + K/D-based selection + finetune từ `mappo_geo`, đánh giá bằng duel với chính checkpoint này.
