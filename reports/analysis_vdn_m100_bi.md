# vdn_m100_bi — VDN base-init + base-only opponent

Config: `VALUE_ALGO=vdn`, `INIT_FROM_BASE=True`, mix 1.0. S_B = **0.371** (hard 0.134 / easy 0.371).

## Tốt ở đâu
- Hard vs random: thắng 100%, kill 29.2%, death 0.2%.
- Easy vs random: thắng 100% (kill 6.8%, 500 bước).

## Chưa tốt ở đâu
- Hard vs base: **thua 82%**, draw 18%, kill 1.8%, death 39.7%, 500 bước.
- Easy policy trên hard: thua 32%, draw 68%, kill 0.02% — thụ động.
- Transfer random: thắng nhưng kill chỉ 7.3%, 500 bước.
- S_B 0.371, sụp so với VDN base-init mix70 (**0.968**).

## Nguyên nhân khả dĩ
- Mix100 loại bỏ hoàn toàn đối thủ random → Q-learning mất đa dạng trạng thái, Q value overfit vào hành vi base và không học cách dứt điểm.
- VDN (TD + ε-greedy) nhạy với phân phối hẹp hơn QMIX: QMIX mix100 không init đạt 0.786, còn VDN mix100 + init chỉ 0.371.
- Base-init giữ được kỹ năng cơ bản (thắng random) nhưng không đủ để chống base khi exploration sụp.

## Đề xuất
- Không queue thêm VDN ở mix100. Kết luận: VDN dùng mix70 + base-init (0.968); nếu muốn mix cao, QMIX là lựa chọn tốt hơn.
