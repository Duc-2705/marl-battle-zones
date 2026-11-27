# Phân tích kết quả Kaggle — Subtask A (run 27/11/2026)

Hai notebook `A_value_based` (VDN) và `A_policy_based` (MAPPO) đã chạy **Save & Run All**
trên Kaggle. Cả hai đều attach **staff base policy** và train ở chế độ
`TRAIN_OPPONENT_MODE = 'mixed'` (50 % base policy / 50 % random), nên bảng kết quả có đủ
**6/6 dòng** theo yêu cầu.

## 1. Cấu hình chung

| | |
|---|---|
| GPU / stack | Tesla T4 · torch 2.11.0+cu130 · battle_zones 1.0.0 |
| Base policy | `kimanh2002/base-policy/PyTorch/state3/1/base_policy_hard.pt` |
| Train seeds | easy = 123, hard = 456 |
| Eval seed | 20261216 (official) |
| Episode counts | easy→easy 20 · hard→hard 50 · easy→hard 50 |
| Training budget | easy 25 min + hard 30 min = **55 min / notebook** (< 60) |
| Evaluation time | không tính vào budget (MAPPO ≈ 2 min, VDN ≈ 5 min) |

| | Easy | Hard | Total |
|---|---|---|---|
| MAPPO | 1503.3 s (25.1 min) · 200,960 steps | 1798.7 s (30.0 min) · 277,632 steps | **3302.0 s (55.0 min)** |
| VDN | 1504.2 s (25.1 min) · 198,954 steps | 1799.0 s (30.0 min) · 232,460 steps | **3303.3 s (55.1 min)** |

Cả hai nằm dưới trần 60 phút và có log Easy / Hard / Total đúng như template yêu cầu.

## 2. MAPPO — kết quả đầy đủ

| Train → Eval | Opponent | Ep | Win | Draw | Loss | Kill % | Death % | K/D | Len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy → easy | random | 20 | 100.0 | 0.0 | 0.0 | 99.94 | 0.12 | 809.5 | 75.9 |
| easy → easy | **base** | 20 | **100.0** | 0.0 | 0.0 | 100.00 | 29.20 | 3.42 | 140.4 |
| hard → hard | random | 50 | 100.0 | 0.0 | 0.0 | 100.00 | 0.12 | 810.0 | 49.7 |
| hard → hard | **base** | 50 | **94.0** | 0.0 | 6.0 | 96.67 | 76.57 | 1.26 | 404.0 |
| easy → hard | random | 50 | 100.0 | 0.0 | 0.0 | 99.98 | 0.20 | 506.1 | 75.5 |
| easy → hard | **base** | 50 | **98.0** | 0.0 | 2.0 | 99.53 | 39.19 | 2.54 | 152.8 |

Nhận xét:

* MAPPO **thắng gần tuyệt đối** trước cả random và staff base policy.
* Đấu base policy là **trận dài và sát**: 404 step (hard→hard) và 153 step (transfer),
  so với 50–76 step khi đấu random. Đây là tín hiệu tốt cho Subtask B vì baseline thật
  cũng thuộc phân bố mạnh tương tự.
* **Death % cao** khi đấu base (76.6 % ở hard→hard, 39.2 % ở transfer) → mất điểm ở số
  hạng `(k_b − d_b + 100)/200` của `S_B`.
* **Policy train trên easy transfer sang hard tốt hơn policy train trên hard** khi đấu
  base: 98 % vs 94 % win, K/D 2.54 vs 1.26. Ngược lại, trong trận đối đầu trực tiếp
  (xem §5), policy hard lại mạnh hơn. Đây là điểm quan trọng khi chọn policy nộp.

## 3. VDN — kết quả đầy đủ

| Train → Eval | Opponent | Ep | Win | Draw | Loss | Kill % | Death % | K/D | Len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy → easy | random | 20 | 100.0 | 0.0 | 0.0 | 33.46 | 0.43 | 77.43 | 500 |
| easy → easy | **base** | 20 | 35.0 | 25.0 | 40.0 | 16.36 | 20.74 | 0.79 | 500 |
| hard → hard | random | 50 | 100.0 | 0.0 | 0.0 | 83.48 | 2.59 | 32.20 | 500 |
| hard → hard | **base** | 50 | **0.0** | 0.0 | 100.0 | 39.68 | 99.98 | 0.40 | 55.1 |
| easy → hard | random | 50 | 100.0 | 0.0 | 0.0 | 28.02 | 0.10 | 283.75 | 500 |
| easy → hard | **base** | 50 | 24.0 | 42.0 | 34.0 | 1.46 | 1.85 | 0.79 | 500 |

Nhận xét:

* So với run trước, VDN **mạnh hơn hẳn trước random** (hard kill 4.9 % → 83.5 %; easy
  win 25 % → 100 %) nhờ (a) export greedy one-hot thay vì `Q*10` và (b) train mixed với
  base policy.
* Nhưng trước base policy, VDN thất bại theo **hai kiểu cực đoan**:
  * policy hard: lao vào đánh rồi **chết sạch** (death 99.98 %, episode 55 step, win 0 %);
  * policy easy transfer: **sống sót/đứng ngoài** (mọi episode 500 step, kill 1.46 %) →
    24 % win, 42 % draw, 34 % loss.
* Kết luận: VDN hiện **không đủ sức đấu baseline mạnh**; đủ để hoàn thành deliverable
  value-based nhưng không nên nominate cho Subtask B.

## 4. `S_B` proxy trên staff base policy

Công thức của đề với tập baseline hiện có 1 phần tử (staff base policy):

`S_B = 0.8 (W + 0.5 D) + 0.2 (k − d + 100) / 200`

| Candidate | W | D | Kill % | Death % | `S_B` |
|---|---:|---:|---:|---:|---:|
| **`mappo_easy.pt`** (easy → hard) | 0.98 | 0.00 | 99.53 | 39.19 | **0.944** |
| `mappo_hard.pt` (hard → hard) | 0.94 | 0.00 | 96.67 | 76.57 | 0.872 |
| `vdn_easy.pt` (easy → hard) | 0.24 | 0.42 | 1.46 | 1.85 | 0.460 |
| `vdn_hard.pt` (hard → hard) | 0.00 | 0.00 | 39.68 | 99.98 | 0.040 |

Tham khảo (không dùng cho `S_B` vì `S_B` chỉ đánh giá trên hard):
`mappo_easy` trên easy vs base đạt `S_B = 0.971`.

> Đây chỉ là proxy trên **một** base policy. Tập baseline chính thức của Subtask B
> (09/12) có thể khác; vẫn phải chạy lại cả `mappo_easy` và `mappo_hard` với tập đó.

## 5. Đối đầu trực tiếp giữa hai policy MAPPO (20 eps, hard)

| Red | Blue | Win | Kill % | Death % | K/D | Len |
|---|---|---:|---:|---:|---:|---:|
| `mappo_easy` | `mappo_hard` | 0.0 | 60.8 | 100.0 | 0.61 | 162 |
| `mappo_hard` | `mappo_easy` | 100.0 | 100.0 | 63.95 | 1.56 | 181 |

→ Đổi vai, `mappo_hard` vẫn thắng 100 %: **policy hard mạnh hơn trong mirror match**.
Nhưng trước staff base policy, `mappo_easy` lại tốt hơn (§2, §4). Kết luận thực dụng:
**chọn policy theo đúng phân bố đối thủ của bài chấm, không theo trận đối đầu nội bộ**.
Vì vậy đề cử hiện tại là `mappo_easy.pt`, với `mappo_hard.pt` là backup để test lại
trên baseline chính thức.

## 6. Training curves

**MAPPO**

* Easy: win rate → 1.0 sau khoảng 150k env steps; death % giảm còn ~10–20 %.
* Hard: win rate → 1.0 sau khoảng 200k steps; death % dao động 30–60 % vì 50 % episode
  đấu base policy (đối thủ mạnh), không phải dấu hiệu học kém.
* Loss tăng vọt (~22) ở giai đoạn đầu rồi ổn định ~1–2.

**VDN**

* Win rate dao động 0.2–0.9 suốt quá trình (mixed opponent: gần 100 % vs random, thấp
  vs base → trung bình ~0.7).
* Death % giảm xuống ~10–30 % giữa training rồi tăng lại 40–70 % cuối hard — phản ánh
  việc policy hard chuyển sang lối đánh đổi người khi gặp base.
* Loss ~0 (smooth L1 trên return đã chuẩn hoá), không có dấu hiệu phân kỳ.

## 7. So với run trước (chỉ đấu random)

| Case | Run 1 | Run 2 |
|---|---|---|
| VDN easy→easy | win 25 %, kill 1.7 % | **win 100 %, kill 33.5 %** |
| VDN hard→hard | win 96 %, kill 4.9 % | **win 100 %, kill 83.5 %** |
| VDN easy→hard | win 34 %, kill 1.9 % | **win 100 %, kill 28.0 %** |
| MAPPO easy→easy | win 100 %, len 80 | win 100 %, len 76 |
| MAPPO hard→hard | win 100 %, len 77 | win 100 %, len **50** |
| MAPPO easy→hard | win 100 %, len 81 | win 100 %, len 75 |

* VDN cải thiện lớn nhờ **export greedy** (lỗi chính của run 1) và **train mixed**.
* MAPPO giữ nguyên độ chính xác nhưng hard hội tụ **nhanh hơn** (episode ngắn hơn).

## 8. Rủi ro / điểm cần lưu ý

1. **Chỉ có 1 base policy** để đo `S_B`; baseline Subtask B có thể khác hẳn về style.
2. **Death % vs base còn cao** (MAPPO 39–77 %). `S_B` dành 20 % trọng số cho
   `(k−d+100)/200`, nên giảm death là hướng tăng điểm rẻ nhất nếu còn thời gian.
3. Trận vs base rất dài (153–404 step) → hành vi hồi máu / giữ vị trí ở green zone có
   thể là chìa khoá; nên phân tích replay cho report.
4. **Wall-clock training** làm kết quả không tái lập bit-for-bit (số iteration phụ thuộc
   tốc độ máy). Với seed cố định + cùng GPU, kết quả gần như ổn định; cần ghi rõ trong
   report.
5. Đã dùng staff base policy để train → **phải khai báo** trong report (đề cho phép,
   `results_A.json` đã ghi `training_opponent_mode = "mixed"` và `base_policy` path).
6. VDN không nên nominate; chỉ dùng để đủ yêu cầu "value-based family".

## 9. Đề xuất hành động

**Trước code freeze 08/12**

1. Nominate **`mappo_easy.pt`** cho Subtask B; giữ `mappo_hard.pt` làm phương án 2.
2. Ngày 09/12 chạy **cả hai** policy với từng baseline chính thức (50 eps/baseline),
   chọn theo `S_B` thực tế.
3. Nếu còn thời gian, thử nhanh trên Kaggle:
   * hard: tăng tỉ lệ base trong mixed lên 70/30 hoặc base-only;
   * thêm shaping phạt chết / thưởng vào green zone để giảm death % vs base;
   * khởi tạo actor hard từ actor easy (transfer initialization, trọng số của chính
     nhóm — được phép) rồi fine-tune.
4. Chuẩn bị phần report: bảng 6 dòng của cả 2 thuật toán, training curves, phân tích
   easy vs hard & transfer, ablation export greedy (so run 1 vs run 2), phân tích
   `S_B` proxy và rủi ro baseline khác phân bố.

## 10. Artifacts

```
_kaggle_outputs/run2/policy_based/
  mappo_easy.pt  mappo_hard.pt  mappo_*_state.pt
  results_A.json  mappo_training_curves.png  a-policy-based.log
_kaggle_outputs/run2/value_based/
  vdn_easy.pt    vdn_hard.pt    vdn_*_state.pt
  results_A.json  vdn_training_curves.png    a-value-based.log
submission/results_A.json        # merged (vdn + mappo)
```

Reproduce: giữ nguyên `TRAIN_SEEDS = {easy: 123, hard: 456}`, `eval_seed = 20261216`,
`TRAIN_OPPONENT_MODE = 'mixed'`, attach dataset `battle-zones` và model
`base-policy/PyTorch/state3/1`, chạy **Save & Run All**.
