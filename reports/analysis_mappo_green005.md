# mappo_green005 — green-zone shaping +0.005

Config: `BASE_MIX_PROB=0.7`, `GREEN_SHAPING=0.005`, các knob khác mặc định. S_B = **0.220**.

## Tốt ở đâu
- Easy policy vẫn áp đảo random: easy_to_easy 100% thắng, kill 100%, chết 0.6%.
- Easy policy đánh base trên hard: thắng 100%, kill 99.9% (dù chết 77.9%) — cho thấy kỹ năng combat cơ bản không mất.

## Chưa tốt ở đâu
- Hard policy sụp: hard_to_hard vs base thua 94%, kill **0%**, draw 6%, episode 500 bước.
- Hard vs random: draw 86%, kill 0% — policy đứng yên/camping.
- Transfer easy→hard vs base chỉ 0.220, thua xa mappo_mix70 (0.890).

## Nguyên nhân khả dĩ
- Thưởng green zone tạo lợi ích đứng trong vùng xanh; ở setting hard (zone ngẫu nhiên) policy học cách giữ zone thay vì tìm địch → kill 0, draw cao.
- Đây là dạng reward hacking của potential shaping: tín hiệu zone lấn át tín hiệu kill.
- Kết quả khớp với `mappo_hp01` (0.826) và d2 (0.4x): mọi shaping dương đều kéo policy sang thụ động.

## Đề xuất
1. `mappo_greenneg` — `GREEN_SHAPING=-0.005`, mix 0.7: đảo dấu để **phạt** camping, xem có tăng kill/aggression không. Đây là phép thử sạch cho giả thuyết "zone reward gây thụ động".
