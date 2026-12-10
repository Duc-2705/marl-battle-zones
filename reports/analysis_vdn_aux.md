# vdn_aux — VDN + aux return head per-action (valid)

Config: VDN + floors 0.02/0.08, batch 16, n-step 1, **`AUX_LOSS_WEIGHT=0.2`** (aux head dự đoán return của action được chọn). S_B = **0.816** (hard 0.816 / transfer 0.755).

## Kết quả
- Hard vs base: win 88%, thua 12%, kill 92.8%, death 80.9%, 362 bước → 0.816.
- Easy vs base: **win 100%**, kill 93.6%, death 58.9% → 0.888.
- Transfer vs base: win 80%, kill 86.5%, death 71.3% → 0.755.
- Vs random: 100% thắng.

## Đánh giá
| VDN | hard | transfer |
|---|---:|---:|
| **vdn_geo** (không aux) | **0.939** | 0.353 |
| **vdn_geo_imit01** (không aux) | **0.939** | **0.767** |
| **vdn_aux** | 0.816 | 0.755 |

- Aux head **không cải thiện hard** (0.939 → 0.816), transfer gần ngang bản tốt nhất (0.755 vs 0.767).
- Có thể do ta dùng **aux target 1-bước**, trong khi v19 dùng **aux target n-step (γ riêng)**; thiếu phần n-step thì aux chỉ là bản sao Q head, thêm nhiễu.
- Death vẫn cao (71–81%) — lối đánh đổi quân.

## Kết luận tạm
- Aux head một mình chưa đủ; nếu muốn đúng công thức v19 phải ghép **aux n-step + n-step Q** cùng lúc — nhưng n-step Q đã được chứng minh phá pipeline của ta (0.194–0.938 ở các lần trước).
- Chờ `qtran_aux`, `*_aux_b24`, `qtran_aux_shaping` để xác nhận aux không hiệu quả với mọi mixer.
