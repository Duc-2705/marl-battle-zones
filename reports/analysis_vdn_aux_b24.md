# vdn_aux_b24 — VDN aux head + replay 4096 + batch 24 (valid)

Config: VDN aux 0.2, batch 24, replay 4096, floors 0.02/0.08, n-step 1. S_B = **0.030** (hard 0.016 / transfer 0.030).

## Kết quả
- Hard vs base: **thua 100%**, kill 15.7%, **death 100%**, 58 bước → 0.016.
- Easy vs base: thua 100%, kill 9.9%, death 100%, 43 bước → 0.010.
- Transfer vs base: thua 100%, kill 29.5%, death 99.1% → 0.030.
- Vs random: 100% thắng.

## Đánh giá
| VDN | replay/batch | S_B hard |
|---|---|---:|
| vdn_aux | 512 / 16 | **0.816** |
| **vdn_aux_b24** | 4096 / 24 | **0.016** |

- Big replay + batch 24 **phá sập** model (death 100%, chết trong 43–58 bước).
- Nguyên nhân khả dĩ: với buffer 4096 (≈1.5 GB) nhưng chỉ ~55 phút train, phân phối mẫu cũ đi lẫn mới, target lệch; batch 24 + train_every 4 giảm số update hiệu dụng; aux head thêm nhiễu.
- Đây là lần thứ ba "replay lớn" gây hại (trước: nstep, bigreplay) — trong pipeline của ta replay 512 là phù hợp.

## Kết luận
- Loại hướng replay/batch lớn của v19.
- Còn `qtran_aux_b24` (dự kiến tương tự) và `qtran_aux_shaping` (aux + shaping) — run cuối đáng chờ.
