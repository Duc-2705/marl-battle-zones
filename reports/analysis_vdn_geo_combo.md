# vdn_geo_combo — VDN + guidance floors + v13-only opponent (valid)

Config: `OPPONENT_MODE=heuristic13` (v13 thuần), imitation 0.2→0.02, ranking 0.8→0.08. S_B = **0.814** (hard 0.814 / transfer 0.716).

## Kết quả
- Hard vs base: win 88%, thua 12%, kill 99.0%, **death 89.1%**, 113 bước → 0.814.
- Easy vs base: win 85%, kill 98.8%, death 89.6%, 130 bước → 0.836.
- Transfer vs base: win 76%, kill 97.0%, death 89.1%, 130 bước → 0.716.
- Vs random: 100% thắng, kill 96–98%.

## Đánh giá: hai đòn bẩy KHÔNG cộng dồn
| VDN | hard | transfer | death hard |
|---|---:|---:|---:|
| vdn_geo_floor (chỉ sàn) | **0.930** | 0.748 | 70.2% |
| vdn_geo_opp13 (chỉ v13 thuần) | 0.927 | 0.777 | 72.6% |
| **vdn_geo_combo (cả hai)** | **0.814** | 0.716 | **89.1%** |

- Kết hợp lại **thấp hơn cả hai bản riêng lẻ** ở cả hard và transfer.
- Nguyên nhân rõ: **death nhảy lên 89%** (so với 70–72%). Tín hiệu teacher bị giữ suốt run + đối thủ v13 thuần quá mạnh → policy lao vào giao tranh tuyệt đối, thắng bằng cách giết sạch nhưng mất gần hết quân.
- Trận kết thúc cực nhanh (113 bước) — đổi hướng từ "đánh có kiểm soát" sang "all-in".

## Kết luận
- **Các đòn bẩy có tương tác, không cộng tuyến tính**: sàn guidance và đối thủ mạnh riêng rẽ đều tốt, nhưng cùng lúc thì đẩy policy sang cực đoan.
- Nếu muốn kết hợp, cần giảm một trong hai: imitation mạnh hơn nhưng đối thủ trộn nhẹ, hoặc v13 thuần với guidance tắt sớm hơn (không sàn). `vdn_geo_imit01` (imitation 0.1) đang chạy là phép thử cho hướng đầu.
- Kết quả tốt nhất value-based vẫn là các cấu hình đơn lẻ: `vdn_qtran_geo_floor` 0.927/0.934, `vdn_geo` 0.939/0.353.
