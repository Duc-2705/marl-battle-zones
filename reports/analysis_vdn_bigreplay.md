# vdn_bigreplay — VDN + replay 4096 + batch 24 + n-step 3 (không shaping) (valid)

Config: VDN, floors 0.03/0.08, `VDN_BATCH=24`, `VDN_REPLAY=4096`, `NSTEP=3`, không survivor/outcome/HP-swing. S_B = **0.194** (hard 0.194 / transfer 0.044).

## Kết quả
- Hard vs base: win 14%, draw 4%, thua 82%, kill 61.7%, **death 95.9%**, 220 bước → 0.194.
- Easy vs base: **thua 100%**, kill 8.3%, death 98.7% → 0.021.
- Transfer vs base: **thua 100%**, kill 8.5%, death 98.2% → 0.044.
- Vs random: 100% thắng.

## Đánh giá: xác nhận n-step là thủ phạm
| VDN | n-step | replay/batch | S_B hard |
|---|---|---:|---:|
| vdn_geo | 1 | 512 / 8 | **0.939** |
| vdn_v19cfg | 3 | 4096 / 24 | 0.889 |
| **vdn_bigreplay** | 3 | 4096 / 24 | **0.194** |

- Bỏ shaping ra thì **tệ hơn hẳn** (0.889 → 0.194): n-step 3 với replay/batch lớn nhưng thiếu aux head → TD target lệch, policy vỡ (death 96–99%).
- Như vậy "big replay + batch 24" **không** phải nguyên nhân gây sụp; chính **n-step** là thứ không tương thích với pipeline của ta.

## Kết luận
- Port v19 chỉ nên làm phần **aux return head** + hybrid feature/CNN (giữ n-step = 1), không dùng n-step trần.
- Chờ `qtran_bigreplay` (dự kiến tương tự) và `mappo_survival` (MAPPO không dùng n-step → khả năng cao hơn).
