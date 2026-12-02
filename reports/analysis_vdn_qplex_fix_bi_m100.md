# vdn_qplex_fix_bi_m100 — QPLEX + base-init + base-only

Config: `VALUE_ALGO=qplex`, `INIT_FROM_BASE=True`, mix 1.0. S_B = **0.057** (hard 0.028 / easy 0.057).

## Tốt ở đâu
- Gần như không có điểm tốt: thua cả random ở hard (thua 78%), easy thua 100%.
- So với QPLEX mix70 + base-init (0.484): mix100 còn tệ hơn.

## Chưa tốt ở đâu
- Hard vs base: thua 100%, kill **0%**, death 71.6%, 500 bước.
- Hard vs random: thua 78%, kill 0%, draw 22%.
- Easy vs random: thua 100%, kill 0%, death 25.3%.
- Easy→hard vs base: thua 90%, death 83.2%.
- S_B 0.057 — sụp hoàn toàn, kém cả QPLEX mix70 (0.449) và QPLEX mix70 + bi (0.484).

## Nguyên nhân khả dĩ
- QPLEX với `V_i = mean_a Q_i` tạo advantage rất nhỏ; khi mix100 + base-init, phân phối hẹp làm Q_tot gần như phẳng, policy không phân biệt được hành động → đứng yên/không tấn công.
- Base-init kéo policy về base nhưng mixer không đủ tín hiệu để học hành vi base; kết quả tệ hơn cả không init.
- QPLEX đã kém ở mix70; mix100 là điều kiện xấu nhất — không phải vấn đề thiếu dữ liệu.

## Đề xuất
- **Dừng QPLEX** sau khi `vdn_qplex_fix_bi_nopen` (đang pending) trả kết quả; nếu vẫn kém, loại QPLEX khỏi báo cáo chính (giữ làm thí nghiệm thất bại).
- Không queue thêm biến thể QPLEX mix100.
