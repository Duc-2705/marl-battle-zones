# vdn_double_scale81 — VDN ×81 + Double-Q (valid)

Config: `VALUE_ALGO=vdn`, `REWARD_SCALE=81`, `DOUBLE_Q=True`, `BASE_MIX_PROB=0`. S_B = **0.015** (hard 0.015 / easy 0.014).

## Tốt ở đâu
- **Vs random rất mạnh:** hard 100% win, **kill 82.3%**, death 8.5%; easy random 100% win (kill 55.7%); transfer random 100% win (kill 59.9%).
- Kill vs random cao nhất trong toàn bộ nhánh VDN — Double-Q + scale giúp policy chủ động tấn công khi đối thủ yếu.

## Chưa tốt ở đâu
- **Vs base sụp hoàn toàn:** hard thua 100%, death 100%, chỉ **57 bước** (kill 14.7%); transfer thua 100%, 74 bước.
- S_B 0.015 — thấp hơn `vdn_scale81` (0.210) và `qmix_scale81` (0.433).

## Nguyên nhân khả dĩ
- Double-Q + reward scale ×81 đẩy policy sang kiểu “lao lên đánh”: hiệu quả trước random (không phối hợp) nhưng bị base trừng phạt ngay (chết 100% trong ~60 bước).
- Không có cơ chế giữ đội hình/HP như các cấu hình có phạt đánh hoặc draw dài; hành vi aggressive tối ưu reward ngắn hạn nhưng thua trận.
- Đối chiếu: `qmix_scale81` (không Double-Q) thận trọng hơn, death 4.8%, draw 68%, S_B 0.433 — nghĩa là Double-Q đổi “sống sót” lấy “sát thương”, và trong setting này sống sót quan trọng hơn.

## Đề xuất
- Không thêm biến thể Double-Q cho value-based.
- Chờ `vdn_qmix_double_scale81` (đang chạy) để xác nhận liệu mixer có trung hoà được tác dụng phụ của Double-Q không.
