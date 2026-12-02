# mappo_coma_fix_bi_m100 — COMA (reverted) + base-init + base-only

Config: `CRITIC_MODE=coma`, `INIT_FROM_BASE=True`, mix 1.0. S_B = **0.9798** (hard 0.9798 / easy 0.291).

## Tốt ở đâu
- Hard vs base: thắng **100%**, kill 99.4%, death 19.7%, 122 bước — kết quả COMA tốt nhất từ trước tới nay.
- So với COMA cũ + base-init mix70 (0.970): tăng +0.010, death giảm 25.9% → 19.7%.
- Hard vs random: 100% thắng, kill 84.9%, không chết.
- Đây là bằng chứng bản COMA sau revert hoạt động đúng; các bản "fix" trước đó (0.05) là lỗi hyperparameter.

## Chưa tốt ở đâu
- Easy policy sụp hoàn toàn: easy vs random **draw 100%, kill 0%**; easy vs base thua 70%, kill 0%.
- Easy→hard vs base chỉ 0.291 (draw 52%, kill 0.2%).
- Death hard 19.7% vẫn cao hơn mappo_mix70 (7.8%).

## Nguyên nhân khả dĩ
- Mix100 + base-init làm easy policy mất đa dạng đối thủ → học hành vi đứng yên; hard policy vẫn tốt nhờ base-init và tín hiệu base mạnh.
- COMA critic Q(s,a) cần nhiều dữ liệu; ở easy (ít địch hơn) tín hiệu yếu, dễ collapse.
- Kết quả tách biệt: hard rất mạnh, easy chết — cho thấy mix100 không phù hợp để tối ưu cả hai policy.

## Đề xuất
1. `mappo_coma_bi_m85` — COMA (reverted) + `INIT_FROM_BASE=True` + mix 0.85: giữ 15% random để easy policy không collapse, kỳ vọng hard vẫn >0.97 và easy được cứu.
