# mappo_coma_fix_mix70 — COMA "fixed" không base-init

Config: `CRITIC_MODE=coma`, mix 0.7, không init. S_B = **0.046** (hard 0.037 / easy 0.046).

## Tốt ở đâu
- Hard vs random: thắng 100%, kill 87.1%, death 3.1% — vẫn đánh được đối thủ yếu.
- Kill trước base đạt 36.5% (hard) — có giao chiến, không hoàn toàn thụ động.

## Chưa tốt ở đâu
- Hard vs base: thua **100%**, death **99.85%**, kill 36.5%, episode 80 bước — lao vào chết.
- Easy policy transfer: thua 100%, death 99.9%, kill 45.8%.
- S_B 0.046, tệ hơn cả COMA cũ không init (0.399).

## Nguyên nhân khả dĩ
- Bản "fix" (critic lr 1e-3, Polyak τ=0.01, entropy 0.02, Q head orthogonal 0.01) làm critic Q lệch/ phân kỳ: advantage counterfactual sai dấu → actor học hành vi tự sát.
- Death ~100% ở mọi trận base cho thấy policy chủ động lao vào chết, không phải thiếu exploration.
- So sánh: COMA cũ (hard target copy, critic lr = actor, entropy 0.01) + base-init đạt 0.970 → các thay đổi "fix" là nguyên nhân, không phải thiếu dữ liệu.

## Đề xuất
- **Revert hyperparameter COMA về bản cũ** (critic lr 3e-4, target copy cứng τ=1.0, entropy 0.01, bỏ orthogonal 0.01) rồi chạy lại với base-init.
- Không queue thêm biến thể COMA mới cho đến khi revert; experiment `mappo_coma_fix_bi_m100` đang pending sẽ được rebuild bằng code đã revert.
