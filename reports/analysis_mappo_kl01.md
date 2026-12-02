# mappo_kl01 — KL-to-base 0.1

Config: `BASE_KL_COEF=0.1`, mix 0.7. S_B = **0.9566** (hard 0.9566 / easy 0.625).

## Tốt ở đâu
- Hard vs base: thắng **100%**, kill 99.9% — độ tin cậy diệt địch rất cao.
- Hard vs random: 100% thắng, kill 99.95%, gần như không chết.
- S_B 0.9566 nằm trong nhóm khá; KL không phá khả năng thắng.

## Chưa tốt ở đâu
- Hard vs base death **43.4%** (mappo_mix70: 7.8%) — thắng nhưng đổi quân rất nhiều.
- Easy policy transfer sụp: easy→hard vs base chỉ thắng 62%, thua 32%, kill 43.3% → S_B 0.625 (mix70: 0.890).
- Easy vs base trên easy chỉ thắng 80%, kill 62%, death 54% — KL kéo policy về hành vi base.

## Nguyên nhân khả dĩ
- KL 0.1 quá mạnh: actor bị neo vào base policy, mà base có death cao khi đấu base → policy học cả hành vi “đổi quân”.
- KL áp trên mọi obs, kể cả hard states nơi base yếu → easy policy mất khả năng transfer.
- Kill vẫn 100% vì base vốn giỏi diệt địch; cái mất là survivability và transfer.

## Đề xuất
1. `mappo_kl005` — `BASE_KL_COEF=0.05`, mix 0.7: giảm một nửa lực neo, kỳ vọng giữ kill ~100% nhưng giảm death và cải thiện transfer.
