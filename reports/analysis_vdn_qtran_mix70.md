# vdn_qtran_mix70 — QTRAN (không base-init)

Config: `VALUE_ALGO=qtran`, mix 0.7. S_B = **0.401** (hard 0.035 / easy 0.401).

## Tốt ở đâu
- Hard vs random: thắng 100%, kill 99.7%, gần như không chết.
- Easy vs random: thắng 100%, kill 97%.
- Transfer random: thắng 100%, kill 92% — policy vẫn giữ kỹ năng diệt địch cơ bản.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 28.2%, death **93.7%**, 209 bước.
- Easy vs base: thua 85%, death 91.4%, kill 66.8%.
- Easy→hard vs base: thắng 38%, death 77.1% → S_B 0.401.
- S_B 0.401, thấp hơn VDN mix70 (0.316? thực tế 0.316) không đáng kể và kém xa VDN/QMIX base-init (~0.97).

## Nguyên nhân khả dĩ
- QTRAN không base-init lặp lại đúng mẫu của QMIX/VDN/QPLEX: khi đối thủ là base, policy không có khởi đầu tốt nên học hành vi lao vào chết (death 93.7%).
- Hai loss phụ `L_opt`/`L_nopt` có thể đang chi phối TD loss: `L_opt` kéo `Q_hat` về `Q_tot`, `L_nopt` với `min(Q_tot, Q_hat - V_tot)` có thể làm Q_tot bị đẩy xuống, giảm tín hiệu học hành vi đúng.
- QTRAN nhạy với scale; trong 55 phút có thể chưa hội tụ phần factorization.

## Đề xuất
- Không queue thêm ngay: `vdn_qtran_baseinit_mix70` **đã có trong pipeline** và là phép thử quyết định (base-init từng cứu QMIX/VDN/COMA).
- Nếu bản base-init vẫn < 0.7: bỏ QTRAN (giống QPLEX), không tốn thêm GPU.
- Nếu bản base-init > 0.9: khi đó mới cân nhắc giảm trọng số `L_nopt` (cần thêm knob) thay vì chạy biến thể mix.
