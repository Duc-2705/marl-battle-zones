# mappo_rand_dead05 — random opponent + death -0.5 (valid)

Config: `DEAD_PENALTY=-0.5`, `BASE_MIX_PROB=0`. S_B = **0.195** (hard 0.042 / easy 0.195).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 100%, gần như không chết (40 bước).
- Transfer random: 100% thắng.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 42.0%, death **100%**, chỉ 33 bước — thua nhanh.
- Easy→hard vs base: thắng 14%, death 97.7% → S_B 0.195.
- Easy vs base trên easy: thắng 35%, death 94.6%.
- S_B 0.195, tệ hơn hẳn `mappo_rand` (death -1.0, S_B 0.472).

## Nguyên nhân khả dĩ
- Với random opponent, phạt chết -0.5 quá nhẹ: policy lao vào đánh đổi quân, không học giữ đội hình; khi gặp base thì bị quét sạch trong ~33 bước.
- Không có baseline làm đối thủ, policy không có tín hiệu nào buộc phải thận trọng; phạt chết là tín hiệu chính để học survivability — giảm nó xuống -0.5 là phản tác dụng.
- Kết quả này xác nhận death -1.0 vẫn là điểm tốt nhất trong protocol random-only.

## Đề xuất
- Không queue thêm biến thể giảm phạt chết. Hướng đúng là tăng phạt chết khi đi kèm no-attack-penalty (`mappo_rand_nopen_dead15` đang pending) hoặc shaping tụ quân (`adv005`).
