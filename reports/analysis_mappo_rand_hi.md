# mappo_rand_hi — hard init from easy (valid)

Config: `INIT_HARD_FROM_EASY=True`, `BASE_MIX_PROB=0`. S_B = **0.192** (hard 0.192 / easy 0.191).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 100%, 37–42 bước.
- Transfer random: 100% thắng.

## Chưa tốt ở đâu
- Hard vs base: chỉ thắng 14%, kill 77.6%, death **97.4%**, 94 bước.
- Easy vs base: thua 100% (trên easy) và 14% win khi transfer sang hard.
- S_B 0.192, tệ hơn `mappo_rand` (0.472) — hard-init từ easy không giúp mà còn hại.

## Nguyên nhân khả dĩ
- Easy policy (học với random) chưa đủ mạnh trước base; hard khởi tạo từ nó kế thừa hành vi yếu và bị base trừng phạt.
- Việc copy trọng số làm hard policy mất đa dạng khởi đầu, không học được chiến thuật riêng cho hard.
- Kết quả khớp với các run cũ (dùng baseline): hard-init từ easy làm transfer kém hơn.

## Đề xuất
- Không queue thêm hard-init. Kết luận: trong protocol random-only, hard-init từ easy không có lợi; nên huấn luyện hard độc lập.
