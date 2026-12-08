# vdn_featq_nstep3 — FeatureQ + 3-step returns (valid)

Config: `FEATURE_Q=True`, imitation 0.2 + ranking 0.8, `NSTEP=3`. S_B = **0.055** (hard 0.028 / easy 0.030).

## Kết quả
- Hard vs base: **thua 100%**, kill 36.9%, **death 82.0%**, 435 bước → 0.028.
- Easy vs base: thua 100%, kill 37.1%, death 92.3% → 0.030.
- Transfer vs base: thua 100%, kill 36.8%, death 88.1% → 0.031.
- Vs random: 100% thắng, kill 37–43%.

## Đánh giá
- n-step không cứu được FeatureQ (0.031 không n-step → 0.028 có n-step).
- Bốn biến thể FeatureQ đã thử (VDN, VDN+shaping, VDN+n-step, QTRAN): tất cả 0.03–0.19. Kết luận dứt điểm: **kiến trúc không phù hợp trong pipeline của ta**.
- Điều đáng chờ là `vdn_nstep3` — cùng n-step nhưng trên CNN AgentQ, để tách tác động của n-step khỏi FeatureQ.

## Kết luận
- FeatureQ: đóng hồ sơ sau 4 run.
- CNN AgentQ + guidance (sàn) + đối thủ v13 thuần vẫn là hướng chính; `vdn_nstep3` sẽ cho biết n-step có phải đòn bẩy tiếp theo.
