# mappo_selfplay_step01_hi — MAPPO self-play + step -0.01 + hard init from easy

Config: `OPPONENT_MODE=selfplay`, `STEP_REWARD=-0.01`, `INIT_HARD_FROM_EASY=True`, `BASE_MIX_PROB=0`. S_B = **0.628** (hard 0.628 / easy 0.092).

## Tốt ở đâu
- **Hard vs base: thắng 62%, draw 10%, chỉ thua 28%, death 33.0%** — hard policy tốt nhất trong nhóm step/self-play.
- Hard vs random: thắng 100%, kill 66.8%.
- Hard episode 454 bước.

## Chưa tốt ở đâu
- **Easy policy sụp:** easy vs base thua 80%, kill 0.12%; easy→hard vs base thua 92%, kill 0.05% → S_B easy 0.092.
- Easy vs random chỉ thắng 95% nhưng kill 3.4%.
- S_B tổng 0.628, thấp hơn bản không hard-init của IPPO (0.909) và MAPPO (0.783/0.426 tùy step).

## Nguyên nhân khả dĩ
- Hard-init giúp hard policy rất nhiều: từ 0% lên 62% thắng base, death giảm còn 33%.
- Nhưng easy policy lại sụp (từ 40–95% xuống 0%) — hiện tượng đã gặp ở IPPO hard-init. Nguyên nhân có thể do tương tác train/eval giữa hai setting hoặc dao động self-play; chưa đủ bằng chứng để khẳng định.
- Kết quả không nhất quán: hard-init tốt cho hard, hại easy.

## Đề xuất
- Không queue thêm hard-init cho đến khi hiểu vì sao easy policy sụp.
- Nếu chấp nhận tối ưu hard, cấu hình này cho hard policy mạnh nhất (62% win) — nhưng không dùng được cho cả 6 dòng.
