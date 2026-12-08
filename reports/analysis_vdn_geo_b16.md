# vdn_geo_b16 — VDN + guidance with batch 16 (valid)

Config: `VALUE_ALGO=vdn`, v13 curriculum, imitation 0.2 + ranking 0.8, **`VDN_BATCH=16`** (mặc định 8). S_B = **0.860** (hard 0.860 / transfer 0.508).

## Kết quả
- Hard vs base: win 90%, draw 8%, thua 2%, kill 56.1%, death 48.2%, 500 bước → 0.860.
- Easy vs base: win 25%, **draw 70%**, kill 0.6%, death 0.2% → 0.580.
- Transfer vs base: win 20%, **draw 62%**, kill 0.8%, death 0.8% → **0.508**.
- Vs random: 100% thắng cả 3 setting, kill 10–53%.

## Đánh giá: batch lớn hơn đổi hard lấy transfer
| VDN | S_B hard | S_B transfer | death hard |
|---|---:|---:|---:|
| **vdn_geo** (batch 8) | **0.939** | 0.353 | 54.1% |
| **vdn_geo_b16** (batch 16) | 0.860 | **0.508** | 48.2% |
| vdn_geo_shaping | 0.966 | 0.033 | 22.5% |

- Hard **giảm** 0.939 → 0.860 (thua 2% thay vì 0%, death 48.2%), nhưng **transfer tăng** 0.353 → 0.508 — policy ổn định hơn, bớt chuyên biệt hoá hard.
- Ở easy/transfer, policy chuyển sang lối hoà (draw 62–70%, kill <1%) — vẫn là "phòng thủ".
- Batch lớn làm học chậm hơn trên cùng 30 phút hard (ít update hơn), nên giảm độ "khéo" ở hard.

## Kết luận
- Batch 16 **không** vượt baseline ở metric chính, nhưng là cải thiện đáng kể về transfer — hữu ích cho Subtask B.
- Nếu muốn dùng: kết hợp batch 16 + hard 35 phút (run `vdn_geo_h35` đang chạy) để bù số update.
- Chờ `vdn_geo_floor`, `vdn_geo_h35`, `vdn_geo_b16_floor` để tìm cấu hình tối ưu.
