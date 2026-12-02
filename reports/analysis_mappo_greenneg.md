# mappo_greenneg — green-zone shaping -0.005

Config: `GREEN_SHAPING=-0.005`, mix 0.7. S_B = **0.689** (hard 0.689 / easy 0.344).

## Tốt ở đâu
- Đảo dấu shaping cải thiện rõ so với shaping dương `green005` (0.220): hard vs base thắng 72%, kill 95.8%.
- Hard vs random hoàn hảo: 100% thắng, kill 100%, không chết.

## Chưa tốt ở đâu
- Hard vs base death **82.5%** — thắng nhưng gần như mất sạch quân.
- Easy policy sụp: easy vs random draw 90%, kill 0%; easy→hard vs base kill 0%, draw 64%.
- Transfer S_B chỉ 0.344; S_B tổng 0.689.

## Nguyên nhân khả dĩ
- Phạt zone xanh đẩy policy hard lao vào giao chiến liên tục → kill cao nhưng death cực cao.
- Ở setting easy, tín hiệu phạt zone lại làm policy né zone/đứng yên → easy policy thụ động hoàn toàn.
- Tác dụng đối lập theo setting: hard quá aggressive, easy quá passive.

## Đề xuất
- Không queue thêm biến thể greenneg. Kết luận: cả shaping dương và âm đều không đáng theo đuổi; giữ `GREEN_SHAPING=0`.
