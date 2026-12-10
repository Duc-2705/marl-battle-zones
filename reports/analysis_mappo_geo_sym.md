# mappo_geo_sym — MAPPO mappo_geo + symplay (valid)

Config: như `mappo_geo` (imitation 0.2, curriculum) + `SYMPLAY=0.5`. S_B = **0.965** (hard 0.965 / transfer 0.963).

## Kết quả — thắng 100% cả 3 setting
- Hard vs base: **win 100%**, kill 97.8%, death 33.1%, 315 bước → 0.965.
- Easy vs base: win 100%, kill 99.5%, death 33.7% → 0.973.
- Transfer vs base: **win 100%**, kill 99.1%, death 36.1% → 0.963.

## Đánh giá
| MAPPO | hard | transfer |
|---|---:|---:|
| **mappo_geo** (không symplay) | **0.981** | **0.964** |
| **mappo_geo_sym** | 0.965 | 0.963 |
| mappo_v19tech_sym | 0.954 | 0.948 |

- Symplay trên cấu hình kỷ lục **giảm hard nhẹ** (−0.016) và gần như giữ transfer (−0.001).
- Death hard 17.8% → 33.1%: train hai phe khiến policy chơi đều hai hướng nhưng bớt "tối ưu" cho vai đỏ mà eval dùng.

## Kết luận
- **Symplay không cải thiện S_B** trên cấu hình tốt nhất; kỷ lục `mappo_geo` 0.981/0.964 vẫn giữ.
- Đây là kỹ thuật duy nhất của v19 không gây hại lớn, nhưng cũng không có lợi — nên bỏ khỏi cấu hình nộp.
- Còn `ippo_geo_sym`, `geo_sym_floor` để hoàn tất.
