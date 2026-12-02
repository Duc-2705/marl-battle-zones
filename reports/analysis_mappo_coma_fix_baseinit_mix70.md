# mappo_coma_fix_baseinit_mix70 — COMA "fixed" + base-init

Config: `CRITIC_MODE=coma`, `INIT_FROM_BASE=True`, mix 0.7. S_B = **0.053** (hard 0.007 / easy 0.053).

## Tốt ở đâu
- Hard vs random: thắng 100%, kill 92.8%, death 0.5%.
- Easy vs random: thắng 100%, kill 89.9%, death 0.4%.

## Chưa tốt ở đâu
- Hard vs base: thua 100%, kill 6.7%, death **99.38%**, episode 221 bước.
- Easy→hard vs base: thua 100%, death 96.8%.
- S_B 0.053 — tệ hơn rất nhiều so với COMA cũ + base-init (**0.970**) và COMA cũ không init (0.399).

## Nguyên nhân khả dĩ
- Base-init vẫn tốt (đánh random hoàn hảo), nhưng critic/advantage của bản "fix" hỏng khi gặp base: Q ước lượng sai khiến policy chọn hành vi chết.
- Các thay đổi so với bản cũ: critic lr 1e-3 (quá cao), Polyak τ=0.01 (target trễ), entropy 0.02, orthogonal init 0.01 (Q≈0 ban đầu). Bất kỳ cái nào cũng có thể gây lệch; kết quả ~100% death cho thấy lỗi hệ thống, không phải nhiễu.
- Đối chứng mạnh: cùng config này với code cũ đạt 0.970 → **revert là bắt buộc**.

## Đề xuất
- Revert COMA về hyperparameter cũ, giữ base-init; rebuild `mappo_coma_fix_bi_m100` (đang pending) bằng code đã revert.
- Sau khi revert, chạy thêm `mappo_coma_revert_bi_m100` nếu cần kiểm chứng ở mix 1.0.
