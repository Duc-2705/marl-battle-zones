# mappo_v19tech_sym — MAPPO v19-techniques + symplay (valid)

Config: features + quad + hard mask + warm start + `SYMPLAY=0.5` (curriculum opponent). S_B = **0.954** (hard 0.954 / transfer 0.948).

## Kết quả — thắng 100% cả 3 setting
- Hard vs base: **win 100%**, kill 97.7%, death 43.4%, 353 bước → 0.954.
- Easy vs base: win 100%, kill 99.1%, death 45.8% → 0.951.
- Transfer vs base: **win 100%**, kill 98.1%, death 49.9% → 0.948.

## Đánh giá
| MAPPO | hard | transfer |
|---|---:|---:|
| **v19tech_sym** | **0.954** | **0.948** |
| v19tech | 0.953 | 0.944 |
| v19tech_full (league + sym) | 0.930 | 0.871 |
| v19tech_league | 0.851 | 0.783 |
| mappo_geo (kỷ lục) | **0.981** | **0.964** |

- Symplay **có lợi nhẹ** khi đối thủ là curriculum: +0.001 hard, +0.004 transfer, death giảm (43.4% như cũ nhưng ổn định hơn).
- Tác dụng rõ hơn khi ghép với league (+0.08 hard) — tức symplay chủ yếu **bù đắp** thiệt hại của đối thủ yếu, không phải đòn bẩy mạnh độc lập.

## Kết luận vòng 39 (port kỹ thuật v19 sang policy-based)

| Kỹ thuật | Tác dụng đo được |
|---|---|
| Features 33-dim + quadrant + hard mask + warm start | +0.0 so với mappo_geo? → **−0.028 hard**, −0.020 transfer |
| League4 + PFSP | **−0.10 hard** (hại) |
| Symplay | +0.001…+0.08 (tùy nền) — **trung tính đến có lợi nhẹ** |

- Bộ kỹ thuật v19 **không giúp policy-based của ta vượt teacher thuần**; tốt nhất là 0.954 vs kỷ lục 0.981.
- Giá trị thực của vòng này: xác nhận **features/mask/warm-start an toàn** (không phá như với value-based) và **league4/PFSP có hại** trong cả hai nhánh.
- Hướng còn lại đáng thử: `mappo_geo` (imitation 0.2, không features) **+ symplay**, vì symplay là kỹ thuật duy nhất không gây hại.
