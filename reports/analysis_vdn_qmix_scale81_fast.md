# vdn_qmix_scale81_fast — QMIX ×81 + cường độ cao (valid)

Config: `VALUE_ALGO=qmix`, `REWARD_SCALE=81`, `VDN_LR=5e-4`, `VDN_BATCH=32`, `VDN_TRAIN_EVERY=1`, `VDN_WARMUP=256`, `VDN_REPLAY=2000`. S_B = **0.395** (hard 0.395 / easy 0.370).

## Tốt ở đâu
- S_B 0.395 — cao thứ hai trong toàn bộ value-based, sát `qmix_scale81` (0.433).
- Death rất thấp (hard 9.2%, easy 10.4%, vs random 0.05%); easy không sụp (0.370).

## Chưa tốt ở đâu
- **Kill 0.00% và win 0% ở cả 6 dòng** — toàn bộ S_B đến từ draw (hard vs base 76% draw; hard vs random 96% draw).
- Đây là policy “đứng yên”: không thua, không thắng, không đánh.

## Nguyên nhân khả dĩ
- `fast` (lr 5e-4, batch 32, mỗi bước) + scale ×81 khiến Q_mix bão hoà; argmax sụp về một action cố định (không đánh). Cùng cơ chế đã thấy ở `qmix_scale81_step005` (kill 0) và `vdn_scale81_step005`.
- Chỉ cấu hình gốc chậm của QMIX ×81 mới giữ được hành vi đánh (kill 1.7%, win 8%).

## Kết luận
- **`qmix_scale81` (0.433) là giá trị cuối cùng của nhánh value-based.** Mọi biến thể (nopen 0.282, step005 0.395 thoái hoá, ehp02 0.283, selfplay 0.289, fast 0.395 thoái hoá, fast 0.395) đều ≤ bản gốc.
- Dừng tinh chỉnh value-based; giữ các run còn lại (`vdn_double_scale81`, `vdn_qmix_double_scale81`, `vdn_scale81_eps`) chạy nốt để hoàn thiện bảng so sánh.
