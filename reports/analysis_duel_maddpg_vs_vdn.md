# Duel — MADDPG combat + self-play (ta) vs VDN h8_s (nhóm khác)

Kernel: `phongnguyen0301/duel-maddpg-vs-vdn` · hard · 25 seed pairs (mỗi seed chơi cả hai bên) · 500 cycles · cả hai policy chọn action **greedy**.

## Kết quả: **thua 0 – 50**

| | giá trị |
|---|---|
| Thắng / Hoà / Thua | **0 / 0 / 50** |
| Kill (quân địch bị hạ) | **32.9%** |
| Death (quân ta mất) | **98.9%** |
| Số bước trung bình | 258 (44–500) |

Theo bên (loại yếu tố sân):
- Ta đỏ: 0 thắng, kill 32.9%, death 99.1%, 232 bước
- Ta xanh: 0 thắng, kill 32.8%, death 98.8%, 284 bước

Không có lợi thế bên — khoảng cách là thực lực, không phải do màu quân.

## Nhận xét

- Ta vẫn giao chiến và hạ được ~33% quân địch (≈27/81), nhưng bị quét sạch gần như toàn bộ (death 98.9%) — đúng kiểu "đánh đổi quân" mà MADDPG thể hiện khi gặp đối thủ chủ động.
- Model `vdn_h8_s_hard.pt` này **mạnh hơn hẳn** cả staff baseline: ta từng thắng staff 100% (kill 100%, death 32.8%) trong khi chỉ hạ được 33% quân của VDN.
- Kết quả nhất quán với duel lưu trong `reports/evidence/policy-runs/outputs/maddpg_discrete_vdn_eval/`: MADDPG combat seed 0 cũng thua 0/20 (easy) trước chính đối thủ VDN này.
- Hash của file lần này (`4fa17a4e…`) khác bản lưu trước (`fddb3e83…`) → đây là checkpoint VDN mới hơn của nhóm bạn.

## Kết luận

- Trong cặp đấu này, **VDN của nhóm bạn mạnh hơn MADDPG mạnh nhất của ta** một cách dứt khoát (50–0).
- S_B 0.967 của ta đo trên staff baseline, không dự phóng được sức mạnh tuyệt đối: staff yếu hơn nhiều so với VDN h8_s.
- Nếu cần so tiếp: chạy cùng duel với `mappo_rand_combat` (0.940) và `ippo_heur13c` (0.914) — chi phí ~4 phút/kernel, có thể cho kết quả khác vì MAPPO có phong cách giữ quân tốt hơn.
