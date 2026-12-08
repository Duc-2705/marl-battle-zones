# vdn_featq — VDN with dueling FeatureQ (valid)

Config: `VALUE_ALGO=vdn`, v13 curriculum, `FEATURE_Q=True` (per-action geometric features + dueling + legality mask), imitation 0.2 + ranking 0.8. S_B = **0.064** (hard 0.031 / easy 0.033).

## Kết quả
- Hard vs base: **thua 100%**, kill 44.0%, **death 87.3%**, 396 bước → 0.031.
- Easy vs base: thua 100%, kill 43.3%, death 79.5% → 0.033.
- Transfer vs base: thua 100%, kill 42.1%, death 78.1% → 0.036.
- Vs random: 100% thắng, kill ~43–50%, 500 bước.

## Đánh giá: kiến trúc FeatureQ thất bại ở cấu hình này
| VDN | S_B hard | kill | death |
|---|---:|---:|---:|
| **vdn_geo** (CNN AgentQ + guidance) | **0.939** | 93.0% | 54.1% |
| **vdn_featq** (FeatureQ + guidance) | **0.031** | 44.0% | 87.3% |

- Policy vẫn **giao chiến** (kill 44%, thắng random 100%) nhưng **thua sạch trước base** và chết 87% quân.
- Đây là dạng "đánh đổi quân" cũ mà guidance từng sửa được với CNN — với FeatureQ thì không.

## Giả thuyết nguyên nhân

1. **Năng lực biểu diễn**: FeatureQ chỉ ~2k tham số, Q(o,a) là hàm tuyến tính–2 lớp của 28 đặc trưng thủ công. CNN AgentQ (~600k) học được tương tác không gian mà 14 đặc trưng không chứa (ví dụ: đội hình, đường rút nhiều bước, tương quan giữa các action liên tiếp).
2. **Không có thông tin trạng thái toàn cục**: features chỉ mô tả action tại chỗ; VDN mixer nhận 81 Q nhưng không có state toàn cục như QMIX/QTRAN.
3. **Masking cứng**: action bất hợp lệ bị −1e4, nên khi mọi action "hợp lệ" đều tệ (ví dụ đứng giữa 2 địch), policy không còn lựa chọn "đánh liều" để thoát — khác CNN vẫn có thể chọn action biên.
4. Teammate đạt 0.943 với kiến trúc này **nhưng** dùng thêm survivor/outcome shaping + replay 4096 + training dài — tức kiến trúc nhỏ cần tín hiệu reward dày hơn, không chỉ imitation.

## Kết luận tạm

- FeatureQ **một mình chưa đủ** trong pipeline của ta; cần xem `vdn_featq_shaping` (đang chạy) để kiểm tra giả thuyết (4) — nếu có shaping mà vẫn thấp thì kiến trúc không phù hợp.
- Kết quả này cũng cho thấy "đột phá" không nằm ở việc đổi kiến trúc Q đơn thuần; có thể phải đổi **cách tạo tín hiệu** (shaping/n-step) trên nền CNN hiện có — `vdn_nstep3` đang chạy là phép thử cho hướng đó.
