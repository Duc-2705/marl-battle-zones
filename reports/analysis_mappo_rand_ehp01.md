# mappo_rand_ehp01 — enemy-HP shaping 0.1 (valid)

Config: `BASE_MIX_PROB=0`, `ENEMY_HP_SHAPING=0.1`. S_B = **0.051** (hard 0.051 / easy 0.017).

## Tốt ở đâu
- Hard vs random: thắng 100%, kill 100%, 45 bước.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 51.2%, death **100%**, chỉ 32 bước.
- Easy vs random: **thua 70%, draw 30%, kill 0%**, 500 bước — policy hoàn toàn thụ động.
- Easy→hard vs base: thua 100%, kill 0%, death 83.3%.
- S_B 0.051 — tệ hơn rất nhiều so với `ehp02` (hard 0.880).

## Nguyên nhân khả dĩ
- Enemy-HP shaping rất nhạy với hệ số: 0.2 giúp hard bùng nổ (kill 98.7%), nhưng 0.1 lại làm policy thụ động ở easy (kill 0% vs random) và chết ngay trước base.
- Có thể do tương tác phi tuyến với reward gốc: hệ số nhỏ không đủ định hướng, nhưng vẫn đủ làm lệch cân bằng exploration/exploitation.
- Không có “cửa sổ ổn định” rõ ràng cho shaping này.

## Đề xuất
- Không queue thêm biến thể enemy-HP đơn lẻ. Chờ `mappo_rand_ehp02_nopen` (ehp 0.2 + bỏ attack penalty) để xem có cứu được easy policy không.
