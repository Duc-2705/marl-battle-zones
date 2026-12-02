# mappo_rand_nopen_adv005 — no attack penalty + numerical-advantage 0.05 (valid)

Config: `BASE_MIX_PROB=0`, `ATTACK_PENALTY=0`, `ADV_SHAPING=0.05`. S_B = **0.068** (hard 0.029 / easy 0.068).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 100%, 39–53 bước.
- Transfer random: 100% thắng, kill 100%.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 28.8%, death **100%**, chỉ 34 bước.
- Easy→hard vs base: thắng 2%, kill 51.5%, death 99.1%.
- S_B 0.068 — tệ hơn hẳn từng thành phần:
  - `adv005` một mình: 0.365
  - `nopen` một mình: 0.695

## Nguyên nhân khả dĩ
- Tương tác tiêu cực tương tự `focus05 + nopen`: bỏ attack penalty (lao vào đánh) + advantage shaping (bám cụm/tìm số đông) tạo hành vi hỗn loạn, không giữ đội hình.
- Cả hai shaping đều làm lệch tín hiệu reward gốc; cộng lại khiến policy chết ngay trước base (34 bước).
- Xác nhận: **không nên stack các shaping với nhau**, đặc biệt khi một cái đã làm tăng aggression.

## Đề xuất
- Không queue thêm tổ hợp adv + nopen. Nếu muốn thử advantage, dùng đơn lẻ với hệ số nhỏ hơn (nhưng `adv005` đơn lẻ cũng đã gây camping, 0.365).
