# vdn_qplex_fix_mix70 — QPLEX sửa (V=mean Q), không base-init

Config: `VALUE_ALGO=qplex`, mix 0.7, không init. S_B = **0.449** (hard 0.319 / easy 0.449).

## Tốt ở đâu
- Cải thiện rất lớn so với QPLEX cũ (0.006): **+0.443**, không còn phân kỳ.
- Hard vs base: thắng 4%, draw 50%, kill 0.4%, death 13.5% — không còn chết 99.7% như bản cũ.
- Hard vs random: thắng 4%, draw 16%, kill 0.7% (vẫn yếu nhưng không sụp).

## Chưa tốt ở đâu
- Policy thụ động: kill ~0.4%, draw 50–88%, episode 500 bước ở mọi cặp.
- Easy policy còn tệ hơn hard: easy vs random draw 70%, kill 0%.
- S_B 0.449, thấp hơn VDN mix70 (0.316? thực ra 0.316) một chút và kém xa VDN base-init (0.968).

## Nguyên nhân khả dĩ
- Mixer đã ổn định (không phân kỳ), nhưng QPLEX vẫn cần nhiều dữ liệu để hiệu chỉnh advantage weights; 55 phút + exploration ε-greedy có thể chưa đủ.
- Không có base-init nên policy khởi đầu yếu, khó thoát khỏi hành vi thụ động (giống VDN mix70 = 0.316).
- Việc easy policy thụ động hơn hard cho thấy QPLEX học value lệch theo setting.

## Đề xuất
1. `qplex_fix_bi_m100` — `VALUE_ALGO=qplex` + `INIT_FROM_BASE=True` + mix 1.0: kiểm tra base-init (đòn bẩy mạnh nhất cho VDN/QMIX) có cứu QPLEX ở phân phối base-only không.
2. (Chờ kết quả) `vdn_qplex_fix_baseinit_mix70` đang chạy — nếu tốt, ưu tiên QPLEX + base-init thay vì thêm biến thể không init.
