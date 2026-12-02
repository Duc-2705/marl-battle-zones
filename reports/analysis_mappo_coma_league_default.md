# mappo_coma_league_default — COMA vs league of snapshots (valid)

Config: `CRITIC_MODE=coma`, `OPPONENT_MODE=league`, `RANDOM_MIX=0.2`, `BASE_MIX_PROB=0`. S_B = **0.126** (hard 0.033 / easy 0.126).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill gần 100%.
- Transfer random: 100% thắng, kill 99.2%.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 27.0%, death 94.0%, 500 bước.
- Easy vs base: thua 100%, kill 19.1%, death 93.9%.
- Easy→hard vs base: thắng 8%, kill 25.5%, death 71.7% → S_B 0.126.
- S_B 0.126, tệ hơn COMA random (0.206) và kém xa MAPPO/VND.

## Nguyên nhân khả dĩ
- COMA cần counterfactual critic hội tụ; league đa dạng làm advantage nhiễu hơn nữa → policy không học được combat trước base.
- Kill vs base chỉ 19–27% cho thấy policy gần như không gây sát thương; death 94% là bị quét sạch.
- Self-play/league không cứu được thuật toán có critic chưa ổn định.

## Đề xuất
- Không queue thêm COMA self-play/league. Kết luận: COMA chỉ từng hiệu quả khi có base-init (đã bị cấm); trong protocol hiện tại nên loại.
