# vdn_league_steppen — VDN league + step penalty -0.005 (valid)

Config: `VALUE_ALGO=vdn`, `OPPONENT_MODE=league`, `STEP_REWARD=-0.005`, `BASE_MIX_PROB=0`. S_B = **0.259** (hard 0.259 / easy 0.063).

## Tốt ở đâu
- Hard vs base: draw 44%, death giảm còn 17.7% (so với 29.5% khi không phạt step).
- Hard vs random: thắng 60% (trước đó 0%) — step penalty có tác dụng buộc giao chiến nhẹ.

## Chưa tốt ở đâu
- Hard vs base vẫn **thua 56%, kill 0.77%**, 500 bước — draw equilibrium chưa bị phá.
- Hard vs random kill chỉ 4.0%, thua 32% (trước đó thua 48%, draw 52%) — chuyển từ draw sang thua.
- Easy vs base thua 100%, death 100%; easy S_B 0.063 (giảm so với 0.082).
- S_B hard 0.259 gần như không đổi (0.247 → 0.259).

## Nguyên nhân khả dĩ
- Step penalty -0.005 quá nhỏ để phá draw equilibrium trước base; chỉ đủ làm policy bớt draw trước random nhưng không tạo được kill.
- VDN Q-learning với league vẫn hội tụ về hành vi thụ động; phạt thời gian không giải quyết được thiếu tín hiệu combat.
- Tăng mạnh step penalty có thể gây thêm bất ổn (như các shaping khác).

## Đề xuất
- Không queue thêm VDN league/step. Kết luận: league không phù hợp với VDN trong protocol baseline-free; VDN tốt nhất vẫn là random opponent + default shaping.
