# vdn_qtran_aux_b24 — QTRAN aux head + replay 4096 + batch 24 (valid)

Config: QTRAN + aux 0.2 + floors, batch 24, replay 4096, n-step 1. S_B = **0.126** (hard 0.126 / transfer 0.126).

## Kết quả
- Hard vs base: win 2%, **thua 98%**, kill 62.0%, **death 99.9%**, 58 bước → 0.128.
- Easy vs base: **thua 100%**, kill 69.1%, death 99.3% → 0.069.
- Transfer vs base: win 6%, draw 2%, thua 92%, kill 65.8%, death 96.1% → 0.133.
- Vs random: 100% thắng.

## Đánh giá
| QTRAN | replay/batch | S_B hard |
|---|---|---:|
| qtran_aux | 512 / 16 | **0.934** |
| **qtran_aux_b24** | 4096 / 24 | **0.126** |

- Cùng kết luận với VDN: **replay 4096 + batch 24 phá sập** trong pipeline 55 phút của ta (death ~100%, trận 58 bước); replay 512 / batch 16 là vùng an toàn.
- Aux 1-bước an toàn nhưng không vượt kỷ lục; scale replay lớn của v19 không dùng được.

## Kết luận
- Recipe v19 chỉ port được phần **floors + batch 16 + đối thủ v13** (đã có), không port được n-step/replay lớn/aux-b24.
- Còn `vdn_qtran_aux_shaping` — run cuối của vòng 37.
