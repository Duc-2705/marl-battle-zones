# vdn_qmix_selfplay_default — QMIX vs self-play snapshot (valid)

Config: `VALUE_ALGO=qmix`, `OPPONENT_MODE=selfplay`, `BASE_MIX_PROB=0`. S_B = **0.015** (hard 0.013 / easy 0.015).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 65–85%.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 13.3%, death **99.9%**, chỉ 72 bước.
- Easy vs base: thua 100%, kill 14.8%, death 100%, 54 bước.
- Easy→hard vs base: thua 100%, kill 15.5%, death 100%.
- S_B 0.015 — gần như thấp nhất trong toàn bộ batch valid.

## Nguyên nhân khả dĩ
- QMIX self-play không hội tụ: mixer + hypernetwork với đối thủ snapshot thay đổi liên tục → Q_tot lệch, policy lao vào chết ngay (54–72 bước).
- Kill trước base chỉ 13–15%: gần như không gây sát thương.
- Value-based (VDN/QMIX) đều thất bại với self-play/league trong 55 phút; vấn đề là thiếu base-init (bị cấm), không phải đối thủ.

## Đề xuất
- Không queue thêm QMIX self-play/league. Kết luận: value-based không cạnh tranh được trong protocol baseline-free; MAPPO vẫn là hướng chính.
