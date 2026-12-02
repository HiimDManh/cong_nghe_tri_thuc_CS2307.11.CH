# Slide 9–15 (Thực nghiệm BN vs ML hộp đen) – Mạnh soạn thay Khôi, 02/12/2026

> Mọi số chép từ `reports/results_summary.md` (Bảng 1–9, sinh tự động). Hình dùng nguyên `reports/figures/exp_*.png`.
> Phúc ghép vào bộ 18 slide. Người nói: Khôi (nếu Khôi không nắm kịp → Mạnh nói). ~50 giây/slide.

---

### SLIDE 9 – Thiết lập thực nghiệm
- Home Credit `application_train` (307.511 hồ sơ, tỷ lệ vỡ nợ ≈ 8%); German Credit cho thí nghiệm dữ liệu ít.
- 15 mô hình: luật FICO · 6 Bayes (Naive Bayes, TAN, BN-Learned (HC), BN-Hybrid, BN-Expert, **BN-Expert-Mono**) · 8 ML (LR, LR-disc, RF, MLP, LightGBM, XGBoost, XGBoost-disc, XGBoost-Mono).
- **Công bằng thông tin:** mọi mô hình dùng cùng 13 nhóm biến; ngưỡng rời rạc fit chỉ trên train; không resample.
- 5-fold phân tầng × 3 seed = 15 lần đo; XGBoost tinh chỉnh Optuna 25 trial chỉ trên train fold 0.
- 9 tiêu chí theo đề: phân biệt, hiệu chỉnh, kiểm định, thiếu thông tin, dữ liệu ít, dịch chuyển ngành, nhất quán tri thức, ổn định giải thích, chi phí.

> 🎤 "Nhóm so sánh công bằng: cùng biến, cùng fold, cùng seed; ML được tinh chỉnh, không bị làm yếu đi."

### SLIDE 10 – (1)(2)(3) Phân biệt, hiệu chỉnh, kiểm định · hình `exp_roc.png`, `exp_reliability.png`
| Mô hình | ROC-AUC | ECE |
|---|---|---|
| XGBoost | 0,7404 | 0,0031 |
| LightGBM | 0,7392 | 0,0031 |
| LR | 0,7314 | 0,0038 |
| TAN | 0,7265 | 0,0111 |
| **BN-Expert-Mono** | **0,7146** | **0,0047** |
| BN-Expert | 0,7107 | 0,0050 |
| FICO (đề tài cũ) | 0,6923 | 0,0069 |
- **Nói thẳng: ML hộp đen phân biệt tốt hơn** (XGBoost hơn Mono ~0,026 AUC, thắng 15/15 fold). Khác biệt có ý nghĩa theo DeLong + Holm và t-test Nadeau–Bengio (Bảng 2).
- BN-Expert-Mono hiệu chỉnh tốt (ECE 0,0047) và hơn FICO ở 15/15 fold.

### SLIDE 11 – (4) Thiếu thông tin · hình `exp_missing.png`, Bảng 3
- Che ngẫu nhiên (MCAR) 50% biến: BN-Expert-Mono 0,7146 → 0,6656 (**−0,049**); XGBoost giảm **−0,1187**. Từ mức che 20% Mono vượt XGBoost (0,699 vs 0,689).
- Lý do: BN **lấy tổng theo phân phối biến thiếu** (suy luận chính xác), không cần điền giá trị.
- **Nhưng** thiếu đúng biến mạnh nhất (điểm tín dụng ngoài): Mono 0,622 < XGBoost 0,6504 – cấu trúc thưa, không thay được bằng biến khác. Không tổng quát hóa "BN luôn tốt khi thiếu".

### SLIDE 12 – (5) Dữ liệu ít · hình `exp_learning_curve.png`, Bảng 4
| Cỡ tập học | 1% (≈2.460) | 10% | 100% |
|---|---|---|---|
| LR | 0,7151 | 0,7299 | 0,7315 |
| Naive Bayes | 0,7012 | 0,7049 | 0,7085 |
| BN-Expert-Mono | 0,6606 | 0,6980 | 0,7146 |
| BN-Expert | 0,6145 | 0,6771 | 0,7111 |
- **Trái kỳ vọng:** BN-Expert có 6.989 tham số CPT → nhiều ô ít dữ liệu khi n nhỏ; Mono khôi phục một phần. German Credit (n=200): Naive Bayes 0,754 > BN-Expert 0,663.
- XGBoost-disc @1% = 0,5032 do `min_child_weight` tinh chỉnh trên dữ liệu đầy đủ; với mcw=1 lên 0,7017 (Bảng 5b). Bảng chính giữ nguyên số gốc.

### SLIDE 13 – (6) Dịch chuyển theo ngành · hình `exp_sector_shift.png`, Bảng 5
- Leave-one-sector-out: hầu hết mô hình gần như không đổi (XGBoost +0,0003).
- BN-Expert-Mono trung bình −0,0171, nặng nhất nhóm "không đi làm" (−0,1745): trạng thái cha `not_working` chưa từng gặp khi học → CPT rơi về tỷ lệ nền. **Hạn chế thật của CPT dạng bảng.**
- Naive Bayes/TAN giữ AUC nhưng mất hiệu chỉnh.

### SLIDE 14 – (7)(8) Nhất quán tri thức & ổn định giải thích · `exp_consistency.png`, `exp_stability.png`
- Tỷ lệ hồ sơ vi phạm hướng tác động đã biết (TB): **BN-Expert-Mono 11,26%** · BN-Expert 33,1% · LR 32,2% · **XGBoost 53,9%**. Vi phạm còn lại của Mono tập trung ở thâm niên (67,53%) – biến chưa nằm trong tập ràng buộc.
- Ổn định giải thích giữa các fold (Spearman cục bộ): Naive Bayes 0,9873 · LR 0,9776 · **Mono 0,9429** · XGBoost 0,8878 · LightGBM 0,864.
- Ổn định ≠ đúng: không khẳng định giải thích BN "đúng hơn" SHAP.

### SLIDE 15 – (9) Chi phí + độ nhạy λ · Bảng 8, `exp_lambda.png`
| Mô hình | Học (s) | Suy luận/10k (s) | Kích thước (KB) |
|---|---|---|---|
| BN-Expert-Mono | 5,5 | 0,044 | 116 |
| XGBoost | 13,0 | 0,039 | 1.602 |
| RF | 15,0 | 0,049 | 29.865 |
- BN nhỏ hơn XGBoost ~14 lần, suy luận tương đương; mọi mô hình đều rẻ (CPU).
- λ (giả định, noisy-OR lớp tri thức): AUC 0,7168 (λ=0) → 0,7146 (0,3) → 0,7105 (0,5) – không hoàn toàn trung lập. What-if phụ thuộc λ: mất việc −31,9 điểm (λ=0,1) / −71,6 (λ=0,3) → diễn giải theo **hướng và thứ tự**, không theo độ lớn.

> 🎤 Chốt cụm 9–15: "ML thắng về xếp hạng; BN thắng về thiếu thông tin ngẫu nhiên, nhất quán tri thức, gọn nhẹ và – quan trọng nhất – trả lời được câu hỏi *cần thay đổi gì*. BN thua ở dữ liệu ít và trạng thái chưa gặp; nhóm báo cáo đúng như vậy."

---

## Câu hỏi phản biện bổ sung về thực nghiệm (bổ sung 13 câu của Nam ở `slides_outline.md`)

14. **Chi phí: BN-Expert-Mono học 5,5 s, lâu hơn BN-Expert 1,0 s và LR 1,2 s. Vì sao?**
    → Chủ yếu do bước chiếu đơn điệu (isotonic/POCS) lên CPT sau khi đếm. Vẫn nhỏ so với XGBoost 13,0 s, RF 15,0 s (Bảng 8). Suy luận gần như như nhau (~0,04 s/10k hồ sơ) nhờ suy luận chính xác theo lô (gather + einsum).
15. **Ổn định giải thích của BN-Expert-Mono (0,9429) thấp hơn Naive Bayes (0,9873) và LR (0,9776). Vậy "BN giải thích ổn định" có đúng?**
    → Chỉ đúng khi so với boosting (XGBoost 0,8878, LightGBM 0,864). NB/LR ổn định hơn vì là mô hình cộng tính, mỗi biến một hệ số. Mono có tương tác qua cấu trúc nên đóng góp thay đổi theo ngữ cảnh. Jaccard top-3 của Mono 0,7955 cũng thấp hơn NB 0,9639 (Bảng 7).
16. **German Credit chỉ 1.000 hồ sơ, BN-Expert kém nhất. Sao vẫn dùng?**
    → Để kiểm tra giả thuyết "BN tốt khi ít dữ liệu" trên một bộ dữ liệu khác thật sự nhỏ. Kết quả bác bỏ giả thuyết với BN-Expert (nhiều tham số); Naive Bayes ≈ LR. German không có thu nhập và `job` gần như không liên hệ vỡ nợ nên chỉ là dữ liệu phụ (quyết định 22/11).
17. **Vì sao đánh giá 5-fold × 3 seed mà không dùng tập test riêng?**
    → 15 lần đo cho phép kiểm định cặp (Nadeau–Bengio hiệu chỉnh fold chồng lấn) và ước lượng độ biến thiên (± trong Bảng 1); tinh chỉnh chỉ trên train fold 0 nên không rò rỉ.
