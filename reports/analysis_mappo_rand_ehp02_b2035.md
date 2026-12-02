# mappo_rand_ehp02_b2035 — enemy-HP 0.2 + easy 20 / hard 35 (valid)

Config: `ENEMY_HP_SHAPING=0.2`, `EASY_MINUTES=20`, `HARD_MINUTES=35`, `BASE_MIX_PROB=0`. S_B = **0.059** (hard 0.059 / easy 0.057).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 100%.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 58.9%, death **99.98%**, chỉ 42 bước.
- Easy vs base: thua 100%, kill 64.2%, death 99.75%.
- Easy→hard vs base: thua 100%, kill 55.9%, death 99.3%.
- S_B 0.059 — sụp so với `ehp02` 25/30 (0.880).

## Nguyên nhân khả dĩ
- Giảm easy xuống 20 phút + tăng hard 35 phút với ehp02 khiến policy cực kỳ aggressive nhưng không có thời gian học giữ quân → chết gần như ngay (42–95 bước).
- Easy 20 phút quá ít để ổn định policy easy; hard 35 phút bị chi phối bởi shaping mạnh.
- Xác nhận: **25/30 là phân bổ tốt nhất**; thêm thời gian hard không bù được việc cắt easy.

## Đề xuất
- Không queue thêm biến thể budget + ehp. Giữ `ehp02` với 25/30 (hard 0.880) và chấp nhận easy yếu; hướng sửa easy nên là step penalty/self-play chứ không phải đổi budget.
