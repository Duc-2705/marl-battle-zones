# vdn_m100_bi_qmix — QMIX + base-init + base-only

Config: `VALUE_ALGO=qmix`, `INIT_FROM_BASE=True`, mix 1.0. S_B = **0.269** (hard 0.269 / easy 0.267).

## Tốt ở đâu
- Hard vs random: thắng 100% (kill 7.6%, 500 bước).
- Easy vs random: thắng 65%, draw 25%.

## Chưa tốt ở đâu
- Hard vs base: **thua 52%, draw 48%, kill 0%** — hoàn toàn không giao chiến.
- Easy policy transfer: thua 52%, draw 48%, kill 1.0%.
- Easy vs base: thua 75%, death 61.9%, kill 1.0%.
- S_B 0.269, sụp so với QMIX base-init mix70 (**0.975**) và QMIX mix100 không init (0.786).

## Nguyên nhân khả dĩ
- Mix100 + base-init là tổ hợp tệ cho QMIX: base-init đã kéo policy về base, mix100 lại bỏ hết random → exploration sụp, Q value phẳng và policy camping.
- So với QMIX mix100 không init (0.786): base-init không giúp mà còn làm policy bám hành vi base thụ động.
- Kết quả khớp với VDN mix100 + bi (0.371): **mix100 không phù hợp với value-based có base-init**; mix70 là điểm ngọt.

## Đề xuất
- Không queue thêm. Kết luận: value-based nên dùng mix70; mix100 chỉ đáng thử với QMIX không init (0.786) và vẫn kém xa mix70.
