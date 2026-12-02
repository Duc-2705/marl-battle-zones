# mappo_rand_focus02 — focus-fire shaping 0.2 (valid)

Config: `BASE_MIX_PROB=0`, `FOCUS_SHAPING=0.2`. S_B = **0.032** (hard 0.032 / easy 0.019).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 100%, 40–49 bước.
- Transfer random: 100% thắng.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 32.3%, death **100%**, chỉ 31 bước.
- Easy vs base: thua 100%, kill 19.1%, death 100%.
- Easy→hard vs base: thua 100%, kill 18.7%, death 99.8%.
- S_B 0.032 — tệ hơn rất nhiều so với `focus05` (0.5, S_B 0.705).

## Nguyên nhân khả dĩ
- Focus shaping cực kỳ nhạy hệ số: 0.5 giúp hard (0.705), 0.2 lại phá cả hai nhánh.
- Có thể 0.2 đủ làm lệch tín hiệu nhưng không đủ mạnh để tạo hành vi “dứt điểm” rõ ràng → policy rơi vào trạng thái hỗn loạn, chết ngay.
- Lưu ý: đây là single-seed; độ nhạy có thể một phần do phương sai seed, nhưng mức sụp 0.705 → 0.032 quá lớn để chỉ là nhiễu.

## Đề xuất
- Không queue thêm focus. Kết luận: focus shaping không ổn định; nếu báo cáo, chỉ ghi nhận `focus05` như một điểm may mắn/không reproducible, không dùng làm cấu hình chính.
