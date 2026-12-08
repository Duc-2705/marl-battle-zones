# vdn_nstep3 — CNN AgentQ + 3-step returns (valid)

Config: `VALUE_ALGO=vdn`, CNN AgentQ, imitation 0.2 + ranking 0.8, `NSTEP=3`, v13 curriculum. S_B = **0.548** (hard 0.548 / transfer 0.158).

## Kết quả
- Hard vs base: win 16%, **draw 80%**, kill 1.2%, death 0.9%, 500 bước → 0.548 (điểm từ hoà).
- Easy vs base: thua 100%, kill 6.9%, death 69.3% → 0.038.
- Transfer vs base: thua 88%, kill 6.0%, death 35.8% → 0.158.
- Vs random: 100% thắng nhưng hard chỉ kill 8.5% (500 bước).

## Đánh giá: n-step không giúp, mà còn làm policy thụ động
| VDN (CNN) | S_B hard | kill hard | ghi chú |
|---|---:|---:|---|
| vdn_geo (1-step) | **0.939** | 93.0% | thắng 100% |
| **vdn_nstep3** | 0.548 | 1.2% | hoà 80%, không giết ai |

## Nguyên nhân khả dĩ

1. **Số update giảm 3 lần**: mỗi 3 bước môi trường mới sinh 1 transition; `train_every=4` giữ nguyên → cùng 55 phút nhưng ít gradient step hơn nhiều, agent học không kịp.
2. **Reward thưa + n-step**: reward chủ yếu là approach shaping/team mean, không có tín hiệu dày để n-step "nhìn xa" có lợi; ngược lại n-step khuếch đại nhiễu.
3. Off-policy target với n-step cần hiệu chỉnh (importance ratio hoặc Retrace) — bản đơn giản dễ lệch.

## Kết luận

- n-step **không phải đòn bẩy** ở cấu hình hiện tại; có thể thử lại với `VDN_TRAIN_EVERY=1` để bù số update, nhưng kỳ vọng thấp.
- Hai đòn bẩy thật sự đã chứng minh: **sàn guidance** (transfer 0.353 → 0.748 với VDN, 0.673 → 0.934 với QTRAN) và **bỏ mix random** (transfer → 0.777). Batch 16 chỉ nên dùng khi ưu tiên transfer.
- Cấu hình value-based tốt nhất hiện tại: `vdn_qtran_geo_floor` (0.927/0.934) và `vdn_geo` (0.939/0.353).
