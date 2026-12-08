# vdn_geo_h35 — VDN + guidance, easy 20 / hard 35 phút (valid)

Config: `VALUE_ALGO=vdn`, v13 curriculum, imitation 0.2 + ranking 0.8, **EASY 20 / HARD 35** phút. S_B = **0.917** (hard 0.917 / easy 0.803 / transfer 0.375).

## Kết quả
- Hard vs base: **win 98%**, thua 2%, kill 68.6%, death 35.5%, 500 bước → 0.917.
- Easy vs base: win 80%, draw 15%, kill 4.9%, death 2.0% → **0.803**.
- Transfer vs base: win 32%, draw 6%, kill 21.5%, death 27.0% → 0.375.
- Vs random: 100% thắng cả 3 setting, kill 36–51%.

## Đánh giá
| VDN | S_B hard | S_B easy | transfer | death hard |
|---|---:|---:|---:|---:|
| **vdn_geo** (25/30) | **0.939** | 0.763 | 0.353 | 54.1% |
| **vdn_geo_h35** (20/35) | 0.917 | **0.803** | 0.375 | **35.5%** |
| vdn_geo_b16 (25/30) | 0.860 | 0.580 | 0.508 | 48.2% |

- Thêm 5 phút hard **không** tăng điểm hard (0.939 → 0.917) dù death giảm mạnh (54% → 35.5%) — vì guidance decay trải trên ngân sách dài hơn nên tín hiệu teacher yếu sớm hơn tính theo thời gian.
- Easy (chỉ 20 phút) lại **tăng** 0.763 → 0.803 — dường như ít thời gian hơn giúp easy không bị overfit;
- Transfer gần như không đổi (0.353 → 0.375).

## Kết luận
- Đổi phân bổ ngân sách không cải thiện metric chính; ảnh hưởng chủ yếu lên death/easy.
- Nếu kết hợp H35 với batch 16 (bù số update) có thể hữu ích — nhưng chưa có run đó; `vdn_geo_b16_floor` đang chạy ở 25/30.
- Chờ `vdn_geo_floor` và `vdn_geo_b16_floor` để xem sàn guidance có phải hướng đúng.
