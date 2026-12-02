# vdn_qmix_fast — QMIX cường độ cập nhật cao (valid)

Config: `VALUE_ALGO=qmix`, `VDN_LR=5e-4`, `VDN_BATCH=32`, `VDN_TRAIN_EVERY=1`, `VDN_WARMUP=256`, `VDN_REPLAY=2000`, `BASE_MIX_PROB=0`. S_B = **0.033** (hard 0.003 / easy 0.033).

## Tốt ở đâu
- Vs random hoàn hảo: hard random win 100% (kill 19.2%, death 0.99%), easy random 100%, transfer random 98%.
- Critic/mixer học nhanh, không lỗi hội tụ về mặt TD.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, death 100%, kill 3.2%, chỉ **93 bước** — policy lao vào chết ngay.
- Easy (transfer) vs base: thua 96%, death 83.2%, 197 bước.
- S_B 0.033 — kém xa `qmix_scale81` (0.433).

## Nguyên nhân khả dĩ
- `fast` (lr 5e-4, batch 32, train mỗi bước) **chỉ có lợi cho VDN** (0.029 → 0.289) nhưng **hại QMIX**: mixer + hypernetwork cập nhật quá mạnh → Q_tot lệch nhanh, policy hard chọn “xông lên chết”.
- QMIX cần cấu hình chậm/ổn định với reward scale ×81 (0.433); mọi thay đổi cường độ/penalty/shaping đều phá.
- Xác nhận: đòn bẩy hyperparameter tối ưu **khác nhau theo thuật toán** — không thể chuyển nguyên cấu hình giữa VDN và QMIX.

## Đề xuất
- Chờ `qmix_scale81_fast` (đang queue) để kiểm tra liệu scale ×81 có bảo vệ QMIX khỏi việc tăng cường độ hay không.
- Nếu vẫn kém: chốt `qmix_scale81` (0.433) là cấu hình value-based tốt nhất và dừng nhánh tinh chỉnh.
