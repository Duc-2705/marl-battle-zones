# vdn_geo_floor — VDN + guidance decaying to floors 0.02/0.08 (valid)

Config: `VALUE_ALGO=vdn`, v13 curriculum, imitation 0.2→**0.02**, ranking 0.8→**0.08** (thay vì về 0). S_B = **0.930** (hard 0.930 / easy 0.767 / transfer 0.748).

## Kết quả
- Hard vs base: **win 100%**, kill 99.8%, death 70.2%, 132 bước → 0.930.
- Easy vs base: win 80%, draw 5%, kill 95.0%, death 87.8% → 0.767.
- Transfer vs base: **win 80%**, kill 87.0%, death 78.9% → **0.748**.
- Vs random: 100% thắng, kill 94–99%, 385–497 bước.

## Đánh giá: hard giữ nguyên, transfer tăng gấp đôi
| VDN | S_B hard | S_B transfer | death hard |
|---|---:|---:|---:|
| vdn_geo (decay về 0) | **0.939** | 0.353 | 54.1% |
| **vdn_geo_floor (sàn 0.02/0.08)** | 0.930 | **0.748** | 70.2% |
| vdn_geo_b16 (batch 16) | 0.860 | 0.508 | 48.2% |
| vdn_geo_shaping | 0.966 | 0.033 | 22.5% |

- Hard gần như không đổi (0.930 vs 0.939) nhưng **transfer tăng từ 0.353 lên 0.748** — mức transfer tốt nhất của nhánh value-based tới giờ.
- Giữ tín hiệu teacher suốt run (không tắt hẳn) giúp policy không "quên" cách chơi khi chuyển setting.
- Đánh đổi: death hard tăng 54% → 70.2% (chơi máu hơn), nhưng vẫn thắng 100%.

## Kết luận
- **Sàn guidance là một cải tiến thật cho transfer** — đây là thay đổi lịch (schedule), không phải tuning vô nghĩa.
- Ứng viên value-based cân bằng nhất: `vdn_geo_floor` (0.930 hard / 0.748 transfer), hơn `vdn_geo` về transfer, hơn `vdn_geo_b16` về hard.
- Kiểm tra tiếp: `vdn_geo_b16_floor` (batch 16 + sàn) và `vdn_featq_floor`.
