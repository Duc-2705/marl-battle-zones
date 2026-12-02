# vdn_fast — VDN cường độ cập nhật cao (lr 5e-4, batch 32, train mỗi bước) (valid)

Config: `VDN_LR=5e-4`, `VDN_BATCH=32`, `VDN_TRAIN_EVERY=1`, `VDN_WARMUP=256`, `VDN_REPLAY=2000`, `BASE_MIX_PROB=0`. S_B = **0.289** (hard 0.289 / easy 0.008).

## Tốt ở đâu
- **Hard tốt nhất trong họ VDN:** S_B 0.289 — vượt `vdn_scale81` (0.210), `vdn_rand_qmix` (0.252), gần bằng QMIX ×81 (0.433).
- Hard vs base: draw 50%, thua 50%, death chỉ 11.6%, cầm cự đủ 500 bước; so với VDN gốc (death 100%, S_B 0.029) là bước tiến lớn.
- Hard vs random: win 52%, draw 40%, death 0.37%; transfer vs random win 82%; easy vs random win 70%.

## Chưa tốt ở đâu
- Hard vs base vẫn **0% win**, kill 0.15% — vẫn là chế độ kéo dài trận, chỉ giảm được chết.
- **Easy policy sụp:** easy (transfer) vs base thua 100%, death 92.6%, 232 bước → S_B easy 0.008.
- Easy vs random chỉ thắng 70% (thấp hơn 100% của các cấu hình tốt).

## Nguyên nhân khả dĩ
- Tăng cường độ cập nhật giúp VDN học được chính sách sống sót tốt hơn nhiều (hard), nhưng budget easy 25 phút với lr 5e-4/batch 32 bị chi phối bởi phân phối random → overfit sang thế trận dài, mất khả năng thắng base.
- “Fast” là đòn bẩy **có tác dụng thật** cho value-based (khác mọi shaping/penalty đã thử) — đáng chuyển sang QMIX vì QMIX ×81 đang là cấu hình tốt nhất.

## Đề xuất (đã queue)
- `qmix_fast` — QMIX + cường độ cao (kiểm chứng đòn bẩy trên họ mixer).
- `qmix_scale81_fast` — QMIX ×81 (0.433) + fast, kỳ vọng phá 68% draw của cấu hình tốt nhất.
