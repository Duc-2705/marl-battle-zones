# vdn_qtran_heur — QTRAN vs heuristic bot v1 (valid)

Config: `VALUE_ALGO=qtran`, `OPPONENT_MODE=heuristic`, shaping mặc định (DEAD_PENALTY -1.0, APPROACH 0.05). S_B = **0.105** (hard 0.066 / easy 0.105).

## Kết quả
- Hard vs base: win 2%, draw 2%, **thua 96%**, kill 39.6%, death 97.3%, **117 bước** → 0.066.
- Easy (transfer) vs base: win 2%, draw 6%, thua 92%, kill 11.5%, death 46.2%, 466 bước → 0.105.
- Easy→hard vs base: thua 92%, kill 11.5%.
- Vs random: cả 3 setting **thắng 100%** (hard kill 81.7%, death 0.05%, 500 bước; easy kill 68.4%, death 0).

## Đánh giá
- Thắng random bằng cách **sống sót 500 bước** (kill 82%, death ~0) — lại đúng kiểu "đứng yên" quen thuộc của nhánh value-based khi đối thủ không chủ động.
- Trước base thì vỡ trận rất nhanh: hard chỉ 117 bước, death 97% dù kill được 39.6% quân địch → đánh đổi quân nhưng bị quét sạch.
- Xếp hạng nhánh QTRAN (v1 heuristic): 0.105, thấp hơn QPLEX (0.290) cùng đối thủ, cao hơn QMIX v2 (0.007) và tương đương VDN v2 (0.108).

## Kết luận
- QTRAN không nâng được trần value-based; toàn bộ nhánh vẫn nằm dưới **`qmix_scale81` 0.433**.
- Các run còn lại (`vdn_heur`, `vdn_qmix_heur`, `vdn_maddpg_heur`, `vdn_qplex_combat`) phụ thuộc quota; dự kiến cùng dải 0.05–0.3.
