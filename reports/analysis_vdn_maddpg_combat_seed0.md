# vdn_maddpg_combat_seed0 — MADDPG rời rạc + CombatActor của thành viên (valid)

Config (nguyên bản của thành viên, chỉ thêm dòng eval base): `maddpg_discrete`, `combat_maddpg=True`, lr 2.5e-4, `replay_steps=512`, `batch_steps=8`, `tau=0.01`, reward args `step -0.002 / dead -0.2 / attack_penalty 0 / attack_opponent_reward 0.4`, `approach_coef=0.4`, train 25 phút/setting, đối thủ random. S_B = **0.607** (hard 0.607 / easy 0.222).

## Tốt ở đâu
- **Hard vs base: thắng 60%, draw 6%, kill 94.3%** — cao thứ hai trong toàn bộ các run hợp lệ (chỉ sau IPPO self-play step −0.01 = 0.909), vượt xa `qmix_scale81` (0.433) và mọi run giá trị khác.
- Vs random áp đảo tuyệt đối: hard 100% win, kill 99.95%, death 0.1%, chỉ **55 bước**; transfer 100% win, kill 100%, 49 bước; easy 100% win, 35 bước.
- Huấn luyện đúng 50 phút (3001 s), 6 dòng eval đầy đủ sau khi thêm base.

## Chưa tốt ở đâu
- **Easy (transfer) vs base yếu:** thắng 18%, thua 82%, death 95.3% → S_B easy 0.222. Actor easy chưa đủ mạnh khi gặp base.
- Death vs base rất cao (91.5% hard, 95.3% easy) — chiến thuật đánh đổi quân mạnh; thắng nhờ kill 94% nhưng nếu base giỏi hơn sẽ sụp.
- S_B trung bình 6 dòng bị kéo xuống bởi dòng easy.

## Vì sao ăn đứt MADDPG của mình (0.006)
1. **CombatActor:** head 3×3 cục bộ + **mask hành động tấn công** chỉ khi ô địch có quân → không bao giờ đánh hụt, học nhanh.
2. **Reward chiến đấu dày:** +0.4 mỗi đòn trúng, approach 0.4, dead −0.2, step −0.002 → tín hiệu tấn công rõ ràng; bản của mình chỉ có reward gốc + approach 0.05.
3. **Gumbel-softmax straight-through + replay action của các agent khác** khi tính policy gradient — actor nhận gradient đúng của Q(s,a_i) mà vẫn giữ tính rời rạc.
4. Curriculum ngầm: easy (map cố định) hội tụ combat trước, hard (map ngẫu nhiên) chỉ cần tinh chỉnh.

## Đề xuất
- Đây là **ứng viên value/actor-critic tốt nhất** cho report và là bằng chứng rằng “MADDPG + combat shaping + masking” hội tụ được.
- Hướng tiếp theo (khi có quota 05/12): (a) chạy seed khác để kiểm định độ ổn định; (b) tăng budget hard lên 30 phút; (c) port CombatActor/mask sang MAPPO để so sánh công bằng trong cùng khung của mình.
