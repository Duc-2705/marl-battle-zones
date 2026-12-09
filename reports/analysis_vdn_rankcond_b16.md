# vdn_rankcond_b16 — VDN visibility-conditional ranking floors + batch 16 (valid)

Config: như `vdn_qtran_floor_b16` nhưng VDN + **ranking floor phụ thuộc tầm nhìn**: 0.10 khi thấy địch, 0.02 khi không (kỹ thuật v14). S_B = **0.952** (hard 0.952 / transfer 0.564).

## Kết quả
- Hard vs base: **win 100%**, kill 97.6%, **death 45.5%**, 345 bước → **0.952**.
- Easy vs base: win 100%, kill 90.4%, death 73.6% → 0.884.
- Transfer vs base: win 56%, draw 4%, thua 40%, kill 78.0%, death 77.7% → 0.564.
- Vs random: 100% thắng.

## Đánh giá: kỹ thuật v14 **có tác dụng** với VDN, đổi transfer lấy hard
| VDN (floor + b16) | hard | transfer | death hard |
|---|---:|---:|---:|
| imit01_b16 (floors cố định) | 0.932 | **0.907** | 63.6% |
| **rankcond_b16 (floors theo tầm nhìn)** | **0.952** | 0.564 | **45.5%** |
| shaping | 0.966 | 0.033 | 22.5% |

- Ranking mạnh khi có địch + yếu khi không có địch cho **hard tốt hơn** (0.932 → 0.952) và **giữ quân tốt hơn** (death 63.6% → 45.5%).
- Nhưng transfer giảm mạnh (0.907 → 0.564): policy chuyên biệt hoá cho pha giao tranh, kém linh hoạt khi đổi setting.
- Đây là kỹ thuật port đầu tiên **vượt được baseline tương ứng** ở một cột (hard 0.952 > 0.932).

## Kết luận
- Conditional floors là kỹ thuật đáng giá của v14; nếu cần hard, `vdn_rankcond_b16` là lựa chọn VDN tốt thứ hai sau shaping (0.966).
- Có thể tinh chỉnh cặp floor (ví dụ 0.06/0.10) để cân bằng lại transfer — hướng cho vòng sau.
- Còn `qtran_rankcond_b16` để xem QTRAN có hưởng lợi tương tự không.
