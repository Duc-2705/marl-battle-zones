# mappo_kl01_bi — KL 0.1 + base-init

Config: `BASE_KL_COEF=0.1`, `INIT_FROM_BASE=True`, mix 0.7. S_B = **0.9719** (hard 0.9719 / easy 0.9705).

## Tốt ở đâu
- Hard vs base: thắng **100%**, kill 99.9%, death 28.0%, 191 bước.
- Easy policy transfer: thắng **100%**, kill 99.5%, death 29.0% → S_B 0.9705.
- So với KL 0.1 không base-init (0.9566, easy 0.625): base-init **sửa hoàn toàn transfer** (+0.345) và giảm death 43.4% → 28.0%.
- So với base-init thuần (0.977): KL 0.1 giữ kill cao nhưng death tương đương (28 vs 23).

## Chưa tốt ở đâu
- Death 28–29% vẫn cao hơn mappo_mix70 (7.8%) → S_B 0.972 < 0.992.
- Hard episode 191 bước, easy 237 bước — chậm hơn mix70 (69/91).

## Nguyên nhân khả dĩ
- KL giữ policy gần base (kill cao, ổn định) còn base-init cho khởi đầu tốt → hai cơ chế bổ trợ, khắc phục nhược điểm của nhau.
- Death cao là hệ quả của việc neo vào base (base đánh đổi quân); giảm KL sẽ giảm death nhưng có thể mất kill.

## Đề xuất
1. `mappo_kl005_bi` — `BASE_KL_COEF=0.05` + `INIT_FROM_BASE=True`, mix 0.7: giảm lực neo một nửa, kỳ vọng death < 20% và tiến gần 0.99.
