# mappo_appr10 — approach shaping 0.10

Config: `APPROACH_COEF=0.10`, mix 0.7. S_B = **0.9636** (hard 0.9634 / easy 0.9636).

## Tốt ở đâu
- Hard vs base: thắng 100%, kill 100%, 81 bước; easy transfer cũng 100% win/kill.
- Random hoàn hảo; cả hai policy đều cân bằng (S_B hard ≈ easy ≈ 0.964).

## Chưa tốt ở đâu
- Hard vs base death **36.6%** (mappo_mix70: 7.8%); easy→hard death 36.4%.
- S_B 0.9636 < mappo_mix70 (0.992) và thấp hơn `appr0.05` (mix70 gốc).
- Episode 81/61 bước — nhanh nhưng đổi quân nhiều.

## Nguyên nhân khả dĩ
- Tăng approach shaping 0.05 → 0.10 không cải thiện tìm địch (đã đủ tốt ở 0.05); chỉ làm policy lao vào nhanh hơn → death tăng.
- So sánh: `appr0` (0) làm hard thụ động (0.409); `0.05` cân bằng nhất (0.992); `0.10` quá aggressive.
- Approach shaping có điểm ngọt quanh 0.05; tăng thêm chỉ đánh đổi survivability.

## Đề xuất
- Không queue thêm. Giữ `APPROACH_COEF=0.05`; hướng giảm death nên đến từ death penalty + base-init (đang có trong pipeline).
