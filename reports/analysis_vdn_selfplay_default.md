# vdn_selfplay_default — VDN vs self-play snapshot (valid)

Config: `VALUE_ALGO=vdn`, `OPPONENT_MODE=selfplay`, `BASE_MIX_PROB=0`. S_B = **0.220** (hard 0.220 / easy 0.003).

## Tốt ở đâu
- Hard vs base: draw 34%, death chỉ 16.1% (thấp hơn nhiều run khác).
- Easy vs random: thắng 85%, kill 14.4%.
- Transfer random: thắng 68%, kill 9.7%.

## Chưa tốt ở đâu
- Hard vs base: thua 66%, **kill 0%**, 476 bước.
- Hard vs random: **draw 72%, thua 28%, kill 0%** — thụ động.
- Easy vs base: thua 100%, kill 0.6%, death 97.5%.
- Easy→hard vs base: thua 100%, kill 0.6% → S_B easy 0.003.
- S_B 0.220 chủ yếu nhờ draw ở hard, không phải thắng.

## Nguyên nhân khả dĩ
- VDN self-play hội tụ về né tránh: kill 0% ở hard, draw cao; Q-learning không có tín hiệu buộc giao chiến.
- Easy policy sụp khi gặp base (death 97.5%) — transfer kém như các run value-based khác.
- Self-play không giải quyết được điểm yếu cốt lõi của VDN trong protocol baseline-free.

## Đề xuất
- Không queue thêm VDN self-play. Kết luận: VDN tốt nhất vẫn là random opponent + default shaping (S_B 0.029) hoặc league (0.247), nhưng đều thấp; value-based khó cạnh tranh với MAPPO trong protocol này.
