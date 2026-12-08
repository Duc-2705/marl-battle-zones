# vdn_geo_replay_b32 — VDN + guidance + engagement replay, batch 32 (valid)

Config: `VALUE_ALGO=vdn`, v13 curriculum, imitation 0.2 + ranking 0.8 + `ENGAGEMENT_REPLAY=True`, **`VDN_BATCH=32`**. S_B = **0.597** (hard 0.417 / transfer 0.597).

## Kết quả
- Hard vs base: win 38%, draw 6%, thua 56%, kill 61.4%, death 72.0%, 412 bước → 0.417.
- Easy vs base: win 30%, **draw 60%**, kill 2.2%, death 1.9% → 0.537.
- Transfer vs base: win 36%, draw 52%, kill 2.3%, death 1.7% → **0.597**.
- Vs random: 100% thắng, kill 11–70%.

## Đánh giá: batch lớn giúp replay nhưng không cứu được
| VDN | S_B hard | S_B transfer |
|---|---:|---:|
| **vdn_geo** (không replay, batch 8) | **0.939** | 0.353 |
| vdn_geo_replay (replay, batch 8) | 0.400 | 0.419 |
| **vdn_geo_replay_b32** (replay, batch 32) | **0.417** | **0.597** |

- Tăng batch từ 8 → 32 **không cải thiện hard** (0.400 → 0.417) nhưng **transfer tăng mạnh** (0.419 → 0.597) — replay + batch lớn tạo policy ổn định, chơi hoà tốt ở easy/transfer.
- Vẫn kém xa bản không replay ở hard (0.939). Kết luận: replay **thật sự có hại** cho hard, không phải chỉ do batch nhỏ.

## Kết luận
- Nếu mục tiêu là **transfer**, replay + batch 32 (0.597) là con số transfer tốt nhất của nhánh VDN tới giờ — hơn cả batch 16 (0.508).
- Nếu mục tiêu là **hard**, bỏ replay là bắt buộc.
- Hướng tối ưu còn lại: sàn guidance (`vdn_geo_floor`, `vdn_geo_b16_floor` đang chạy).
