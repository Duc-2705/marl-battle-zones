# mappo_rand_focus05 — focus-fire shaping 0.5 (valid)

Config: `BASE_MIX_PROB=0`, `FOCUS_SHAPING=0.5`. S_B = **0.705** (hard 0.705 / easy 0.050).

## Tốt ở đâu
- Hard vs base: thắng **74%**, kill 96.3%, 156 bước — nhỉnh hơn `mappo_rand_nopen` (72%, 96.0%).
- Hard/easy vs random: 100% thắng, kill 100%, 34–37 bước.
- Transfer random: 100% thắng.
- S_B 0.705 — **cao nhất trong leaderboard valid hiện tại** (hơn nopen 0.695 một chút).

## Chưa tốt ở đâu
- Hard vs base death vẫn **83.1%**.
- Easy policy sụp hoàn toàn: easy vs base trên easy **thua 100%**, kill 51.9%, death 100%, chỉ 35 bước.
- Easy→hard vs base: thua 100%, kill 50.0%, death 99.7% → S_B easy 0.050 (tệ nhất từ trước tới nay).

## Nguyên nhân khả dĩ
- Focus shaping thưởng dứt điểm địch yếu nhất → policy hard tập trung đúng mục tiêu, kill tăng nhẹ.
- Ở easy setting, policy lao vào mục tiêu yếu mà bỏ qua đội hình → bị quét sạch trong ~35 bước, death 100%.
- Hệ số 0.5 có thể quá mạnh, tạo hành vi “chasing” cực đoan; hard chịu được vì địa hình/zone khác, easy thì không.

## Đề xuất
1. `mappo_rand_focus02` — `FOCUS_SHAPING=0.2`: giảm lực shaping để cứu easy policy, kỳ vọng hard vẫn ~0.7.
2. `mappo_rand_focus05_nopen` — `FOCUS_SHAPING=0.5` + `ATTACK_PENALTY=0`: kết hợp focus với đòn bẩy mạnh nhất hiện tại (nopen), kỳ vọng hard >0.72.
