# Duel — 3 ứng viên value-based của ta vs VDN h8_s (nhóm khác)

Kernel: `phongnguyen0301/duel-champions-vs-vdn` · hard · 25 seed pairs mỗi cặp (cả hai bên) · 500 cycles · greedy.

## Kết quả

| Model của ta | S_B staff | Tỉ số vs VDN h8_s | Kill | Death | Bước TB |
|---|---:|---|---:|---:|---:|
| `vdn_geo_imit01_b16` | 0.932 | **0 – 50** | 74.2% | **100%** | 43 |
| `vdn_qtran_geo_floor` | 0.934 | **0 – 50** | 70.0% | 99.8% | 105 |
| **`vdn_qtran_geo_floor_b16`** | **0.976** | **2 – 48** | 59.3% | **78.4%** | 500 |

- `qtran_geo_floor_b16` thắng **2 trận** (cả hai khi đá xanh) — lần đầu một model value-based của ta thắng được VDN h8_s, dù chỉ 4%.
- Hai bản còn lại thua sạch, bị quét trong 43–105 bước.
- `qtran_geo_floor_b16` kéo dài trận tới 500 bước và giảm death 100% → 78.4%: đây là model duy nhất "đứng vững" trước họ.

## So sánh với các model khác của ta

| Model | vs VDN h8_s | Kill | Death |
|---|---|---:|---:|
| **MAPPO mappo_geo** (0.981) | **10 – 30** (25%) | 72.1% | 75.1% |
| **QTRAN qtran_floor_b16** (0.976) | **2 – 48** (4%) | 59.3% | 78.4% |
| QTRAN qtran_geo_floor (0.934) | 0 – 50 | 70.0% | 99.8% |
| VDN imit01_b16 (0.932) | 0 – 50 | 74.2% | 100% |

## Nhận xét

1. **Vẫn chưa beat được VDN h8_s.** MAPPO `mappo_geo` vẫn là model thắng nhiều nhất (25%).
2. Nhưng S_B staff **có tương quan một phần** với khả năng trụ trước đối thủ mạnh: model 0.976/0.944 (death staff 13.5%) là model duy nhất thắng trận và giữ được quân (death 78% so với 100%).
3. `vdn_geo_imit01_b16` — dù 0.932 trên staff — bị phạt nặng: nó lao vào giao tranh (kill 74%) và bị quét trong 43 bước. S_B cao trên staff không bảo đảm trước đối thủ chủ động.

## Kết luận

- Giá trị thật của `vdn_qtran_geo_floor_b16`: vừa là kỷ lục S_B value-based (0.976/0.944, 100% win trên staff), vừa là model duy nhất của nhánh value-based thắng được VDN h8_s (2/50) và sống sót tới 500 bước.
- Để beat hẳn họ, cần hướng khác: train với đối thủ mạnh hơn staff (self-play/league hoặc v13) trong khi giữ batch 16 + floors — hiện chưa có cấu hình nào làm được cả hai.
