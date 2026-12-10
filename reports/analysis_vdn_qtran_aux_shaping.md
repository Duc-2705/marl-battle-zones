# vdn_qtran_aux_shaping — QTRAN aux head + shaping (valid)

Config: QTRAN + aux 0.2 + survivor 2.0/outcome 0.6/HP-swing 0.8, floors, batch 16. S_B = **0.818** (hard 0.666 / transfer 0.818).

## Kết quả
- Hard vs base: win 70%, thua 30%, kill 94.2%, **death 88.2%**, 314 bước → 0.666.
- Easy vs base: win 95%, kill 98.9%, death 80.6% → 0.860.
- Transfer vs base: win 88%, kill 95.6%, death 81.3% → 0.818.

## Đánh giá
| QTRAN | hard | transfer |
|---|---:|---:|
| **qtran_floor_b16** (kỷ lục) | **0.976** | **0.944** |
| qtran_aux | 0.934 | 0.928 |
| **qtran_aux_shaping** | 0.666 | 0.818 |

- Ghép aux + shaping **tệ hơn từng thành phần**: death hard 88.2%, hard chỉ 0.666.
- Cùng quy luật đã thấy nhiều lần: **tối đa 2 núm tín hiệu**, thêm aux vào shaping đẩy policy sang đánh đổi quân cực đoan.

## Kết luận vòng 37 (aux head)

| Run | S_B hard |
|---|---:|
| vdn_aux | 0.816 |
| qtran_aux | 0.934 |
| vdn_aux_b24 | 0.016 |
| qtran_aux_b24 | 0.126 |
| qtran_aux_shaping | 0.666 |

- **Aux head 1-bước không vượt kỷ lục**; kết hợp với replay lớn hoặc shaping đều có hại.
- Recipe v19 coi như đóng hồ sơ: chỉ giữ floors + batch 16 + đối thủ v13.
