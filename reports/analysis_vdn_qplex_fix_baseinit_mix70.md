# vdn_qplex_fix_baseinit_mix70 — QPLEX sửa + base-init

Config: `VALUE_ALGO=qplex`, `INIT_FROM_BASE=True`, mix 0.7. S_B = **0.484** (hard 0.484 / easy 0.027).

## Tốt ở đâu
- Hard vs base: draw 96%, **không chết** (death 0.4%) — policy không bị tiêu diệt.
- Nhích hơn QPLEX sửa không init (0.449) một chút.

## Chưa tốt ở đâu
- Hard vs base: kill **0%**, draw 96%, 500 bước — hoàn toàn thụ động, không giao chiến.
- Easy policy sụp: easy vs base thua 100%, death 73%, kill 0%; easy vs random draw 40%/thua 60%, kill 0%.
- Transfer random: thua 78%, kill 0%.
- S_B 0.484, kém xa VDN/QMIX base-init (~0.97).

## Nguyên nhân khả dĩ
- Base-init không cứu được QPLEX: policy vẫn học “đứng yên” vì QPLEX với `V_i = mean_a Q_i` làm advantage rất nhỏ, gần như không phân biệt hành vi tấn công.
- QPLEX sửa tuy thoát phân kỳ nhưng Q_tot gần như phẳng; kết hợp base-init càng làm policy bám hành vi thụ động của base ở các trạng thái khó.
- So với VDN/QMIX base-init (0.968–0.975), lỗi nằm ở mixer/advantage, không phải thiếu init hay dữ liệu.

## Đề xuất
- Không queue thêm QPLEX. Kết luận: bản QPLEX hiện tại không phù hợp ngân sách 55 phút; ưu tiên QMIX/VDN (đã đạt 0.97) và QTRAN (đang chạy).
