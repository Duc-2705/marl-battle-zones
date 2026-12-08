# vdn_qtran_featq — QTRAN with FeatureQ (valid)

Config: `VALUE_ALGO=qtran`, `FEATURE_Q=True`, imitation 0.2 + ranking 0.8, v13 curriculum. S_B = **0.193** (hard 0.175 / transfer 0.193).

## Kết quả
- Hard vs base: win 4%, draw 12%, thua 84%, kill 4.3%, death 9.1% → 0.175.
- Easy vs base: thua 70%, kill 10.1%, death 38.6% → 0.105.
- Transfer vs base: draw 30%, thua 70%, kill 9.7% → 0.193.
- Vs random: easy/transfer thắng 100%, **hard hoà 98% với 0 kill** — policy "đứng hình" trước random ở hard.

## Đánh giá
- FeatureQ + QTRAN còn tệ hơn + VDN (0.031–0.061): kill trước base chỉ 4–10%.
- Hiện tượng mới: hard vs random hoà 98% — Q network bị mask/dueling khiến policy chọn đứng yên hàng loạt.
- Xác nhận lần thứ ba: **kiến trúc FeatureQ không phù hợp** với pipeline của ta, bất kể mixer hay shaping.

## Kết luận
- Đóng hồ sơ FeatureQ. Trọng tâm value-based tiếp tục là CNN AgentQ + các đòn bẩy tín hiệu đã chứng minh: sàn guidance, đối thủ v13 thuần, batch lớn cho transfer.
- Kết quả tốt nhất value-based: `vdn_qtran_geo_floor` 0.927/0.934, `vdn_geo` 0.939, `vdn_geo_shaping` 0.966.
