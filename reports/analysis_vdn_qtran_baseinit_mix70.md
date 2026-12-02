# vdn_qtran_baseinit_mix70 — QTRAN + base-init

Config: `VALUE_ALGO=qtran`, `INIT_FROM_BASE=True`, mix 0.7. S_B = **0.460** (hard 0.105 / easy 0.460).

## Tốt ở đâu
- Hard vs random: thắng 100%, kill 98.4%.
- Easy vs random: thắng 100%, kill 94.2%.
- Transfer random: thắng 100%, kill 94.8%.
- Base-init cải thiện nhẹ so với QTRAN không init (0.401 → 0.460).

## Chưa tốt ở đâu
- Hard vs base: **thua 96%**, kill 70.4%, death **97.1%**, 473 bước.
- Easy vs base: thua 60%, death 75.4%.
- Easy→hard vs base: thắng 44%, death 75.5% → S_B 0.460.
- S_B 0.460, kém xa VDN/QMIX base-init (~0.97) và không đủ để coi là hướng khả thi.

## Nguyên nhân khả dĩ
- Base-init chỉ giúp QTRAN học kỹ năng vs random; khi gặp base, policy vẫn lao vào chết (death 97%).
- QTRAN factorisation loss (`L_opt`, `L_nopt`) có thể đang xung đột với TD loss: Q_tot bị kéo lệch, actor/Q-value không học được hành vi đúng trước base.
- Ngân sách 55 phút không đủ để QTRAN hội tụ phần factorization; QTRAN vốn nhạy cảm hyperparameter.

## Đề xuất
- **Bỏ QTRAN** (giống QPLEX): không queue thêm biến thể. Nếu báo cáo cần, ghi nhận QTRAN không hội tụ trong ngân sách này và giữ VDN/QMIX làm value-based chính.
