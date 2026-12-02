# mappo_ippo_selfplay_step01_hi — IPPO self-play + step -0.01 + hard init from easy

Config: `CRITIC_MODE=local`, `OPPONENT_MODE=selfplay`, `STEP_REWARD=-0.01`, `INIT_HARD_FROM_EASY=True`, `BASE_MIX_PROB=0`. S_B = **0.338** (hard 0.338 / easy 0.062).

## Tốt ở đâu
- Hard vs base: thắng 28%, kill 43.9%, death 45.9% — nhỉnh hơn bản không hard-init (thắng 0%).
- Hard/easy vs random: 100% thắng, kill 93–96%.

## Chưa tốt ở đâu
- **Easy policy sụp hoàn toàn:** easy→hard vs base thua 100%, kill 45.3%, death 83.6% (bản không hard-init: **thắng 98%**).
- Easy vs base trên easy: thua 100%.
- S_B tổng 0.338, giảm mạnh so với `mappo_ippo_selfplay_step01` (0.909).
- Episode 500 bước ở mọi cặp.

## Nguyên nhân khả dĩ
- Hard-init từ easy không những không cứu hard policy mà còn **phá easy policy**: kết quả eval easy giảm từ 98% → 0%.
- Có thể việc copy trọng số giữa hai setting làm lệch quá trình train/eval (dùng chung model state), hoặc hard-init khiến policy hard dao động và ảnh hưởng checkpoint easy.
- Kết quả khớp với các run cũ: hard-init từ easy làm transfer kém hơn.

## Đề xuất
- Không queue thêm hard-init. Kết luận: **không dùng `INIT_HARD_FROM_EASY`** trong protocol hiện tại; giữ `mappo_ippo_selfplay_step01` (0.909) làm best.
