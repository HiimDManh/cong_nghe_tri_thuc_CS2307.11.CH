# Dàn ý slide (~15–18 slide, 15 phút) – Khôi & Phúc dựng, cả nhóm trình bày

Nguyên tắc: **mọi con số lấy từ `reports/results_summary.md` hoặc `reports/results/key_numbers.json`** (không gõ lại
từ trí nhớ, không để AI tự điền). Hình lấy nguyên từ `reports/figures/`. Slide nộp là PDF/PPT – **không commit vào repo**.

| # | Nội dung | Hình / nguồn | Người nói |
|---|---|---|---|
| 1 | Tên đề tài, nhóm | – | Mạnh |
| 2 | Bài toán & chuỗi nhân quả Ngành → Thu nhập → Biến cố → Vỡ nợ | `01_gioi_thieu.md` §1.1 | Mạnh |
| 3 | Khác biệt so với FICO rule-based cũ (bảng) | `01_gioi_thieu.md` §1.3 | Mạnh |
| 4 | Dữ liệu & nguồn tri thức (Home Credit, World Bank, WHO, GSO) | `02_tri_thuc.md` §2.1 | Nam |
| 5 | DAG BN-Expert 2 lớp | `figures/bn_expert_dag.png` | Nam |
| 6 | CPT tri thức sinh từ nguồn + giả định | `reports/bn/expert_params.md` | Nam |
| 7 | Học tham số, calibrated noisy-OR, ràng buộc đơn điệu | `03_mo_hinh.md` §3.3–3.5 | Mạnh |
| 8 | Suy luận xuôi chính xác + điểm 300–850; suy luận ngược do() | `03_mo_hinh.md` §3.6–3.8 | Mạnh |
| 9 | Thiết lập thực nghiệm: 15 mô hình, 5-fold × 3 seed, công bằng thông tin | `03_mo_hinh.md` §3.9 | Khôi |
| 10 | (1)(2)(3) Phân biệt, hiệu chỉnh, kiểm định – **nói thẳng ML phân biệt tốt hơn** | `exp_roc.png`, `exp_reliability.png`, Bảng 1–2 | Khôi |
| 11 | (4) Thiếu thông tin | `exp_missing.png`, Bảng 3 | Khôi |
| 12 | (5) Dữ liệu ít (Home Credit + German) | `exp_learning_curve.png`, Bảng 4 | Khôi |
| 13 | (6) Dịch chuyển theo ngành | `exp_sector_shift.png`, Bảng 5 | Khôi |
| 14 | (7)(8) Nhất quán tri thức & ổn định giải thích | `exp_consistency.png`, `exp_stability.png` | Khôi |
| 15 | (9) Chi phí + độ nhạy λ | Bảng 8, `exp_lambda.png` | Khôi |
| 16 | Demo trực tiếp (hoặc ảnh chụp 6 tab) | `figures/demo_*.png` | Phúc |
| 17 | LLM diễn giải + kiểm tra độ trung thành | Bảng 10 | Phúc |
| 18 | Kết luận, hạn chế, hướng phát triển | `06_ket_luan.md` | Mạnh |

Câu hỏi hội đồng có thể hỏi (chuẩn bị trả lời – Khôi & Nam bổ sung):
- Vì sao BN thua XGBoost về AUC mà vẫn chọn BN? (→ thiếu thông tin, nhất quán, ổn định, suy luận ngược, what-if)
- λ = 0,3 lấy ở đâu? (→ giả định, độ nhạy, không ảnh hưởng độ chính xác khi không có bằng chứng biến cố)
- Dữ liệu Home Credit không phải của Việt Nam thì tri thức vĩ mô VN có hợp lệ không? (→ chỉ dùng cho lớp what-if)
- LLM có bịa số không? Kiểm tra thế nào? (→ faithfulness tự động + đối chứng âm + chấm tay)
- Thiên lệch chọn mẫu ở DSTI là gì? Vì sao cần ràng buộc đơn điệu?

## Câu hỏi phản biện bổ sung (Nam, 29/11) – hội đồng có thể hỏi, kèm hướng trả lời và nơi lấy số

Mọi số trích từ `reports/results_summary.md` (Bảng 1–10) và các chương trong `reports/chapters/`. Hướng trả lời dưới đây chỉ là gợi ý để Mạnh duyệt, không thay số liệu gốc.

1. **BN-Expert-Mono có AUC 0,7146, thấp hơn XGBoost 0,7404 (thua 15/15 fold). Giá trị của BN nằm ở đâu?**
   → Nói thẳng là ML phân biệt tốt hơn (Bảng 1–2). Giá trị của BN nằm ở chỗ khác: nhất quán tri thức (vi phạm trung bình 11,26% so với XGBoost 53,9%, Bảng 6), suy luận ngược và what-if, giải thích theo cấu trúc nhân quả. Không dùng AUC để biện hộ.
2. **Slide nói BN chịu thiếu thông tin tốt, nhưng khi mất điểm tín dụng ngoài (`no_ext_score`) BN-Expert-Mono chỉ còn AUC 0,622, thấp hơn XGBoost 0,6504. Có mâu thuẫn không?**
   → Không mâu thuẫn nếu tách hai kịch bản (Bảng 3). Che ngẫu nhiên 50% biến: BN-Expert-Mono giảm 0,049, XGBoost giảm 0,1187. Thiếu có cấu trúc (mất đúng biến quan trọng nhất): BN không hơn, và phải nói rõ điều này. Không được tổng quát hóa "BN luôn tốt hơn khi thiếu".
3. **Ít dữ liệu thì BN lẽ ra phải tốt, nhưng ở 1% dữ liệu BN-Expert-Mono chỉ đạt AUC 0,6606, thấp hơn LR 0,7151. Trên German Credit, Naive Bayes 0,754 cũng hơn BN-Expert 0,663 ở n=200. Giải thích thế nào?**
   → Bảng 4: kết quả này trái với kỳ vọng ban đầu và báo cáo ghi trung thực. BN-Expert có 6.989 tham số CPT (Bảng 8), nhiều ô ít quan sát khi dữ liệu nhỏ. Ràng buộc đơn điệu giúp khôi phục một phần. Hướng khắc phục (noisy-OR, CPT tham số hóa) nằm ở Chương 4.
4. **XGBoost-disc ở 1% dữ liệu chỉ có AUC 0,5032, gần ngẫu nhiên. Có phải bạn cấu hình sai để ML thua?**
   → Đã chẩn đoán (Bảng 5b, Chương 4.5): không phải do early stopping mà do `min_child_weight` tinh chỉnh trên dữ liệu đầy đủ chặn mọi phép tách. Với `min_child_weight=1` AUC lên 0,7017. Bảng chính thức vẫn giữ nguyên số gốc, không sửa để BN "thắng".
5. **Với 307.511 hồ sơ thì p-value nào cũng rất nhỏ (ví dụ 7e-202). Kiểm định có ý nghĩa gì?**
   → Đúng, ý nghĩa thống kê không phải ý nghĩa thực tế. Báo cáo dùng thêm Δ AUC, khoảng tin cậy bootstrap 95% của Δ Log-loss/ECE, số fold thắng (15/15) và t-test Nadeau–Bengio hiệu chỉnh cho fold chồng lấn (Bảng 2). Kết luận chỉ khi DeLong và Nadeau–Bengio cùng ủng hộ.
6. **λ = 0,3 lấy ở đâu? Hiệu ứng what-if "mất việc" giảm bao nhiêu điểm thì kiểm chứng bằng gì?**
   → λ là giả định, ghi rõ ở `configs/bn_expert_cpt.yaml`. Bảng 9 cho thấy AUC khi không có bằng chứng biến cố gần như không đổi (0,7168 ở λ=0 và 0,7146 ở λ=0,3), nhưng mức giảm điểm của what-if phụ thuộc trực tiếp vào λ (mất việc: −31,9 điểm ở λ=0,1, −71,6 ở λ=0,3). Chưa có dữ liệu để kiểm chứng độ lớn này, nên demo chỉ nên diễn giải theo hướng và thứ tự, không theo giá trị tuyệt đối.
7. **Home Credit không công bố quốc gia và tiền tệ, tri thức vĩ mô lại lấy của Việt Nam. Ghép như vậy có hợp lệ không?**
   → Chỉ lớp tri thức (lạm phát, mất việc, sức khỏe, hụt dòng tiền) dùng số Việt Nam, và lớp này chỉ tác động khi bật what-if (xem 2.4). Phần học từ dữ liệu không dùng số Việt Nam. Thu nhập chia theo ngũ phân vị chứ không theo VND. Điểm 300–850 trong demo là điểm minh họa, không phải điểm đã hiệu chuẩn cho thị trường Việt Nam.
8. **Dữ liệu cho thấy DSTI hầu như không liên hệ với vỡ nợ (Cramér's V = 0,017, không đơn điệu), vậy sao vẫn đưa DSTI làm nút cha của Vỡ nợ và còn ép đơn điệu?**
   → Chương 2.3: có thể do thiên lệch chọn mẫu, vì chỉ quan sát người đã được cấp vay (người DSTI cao có thể đã bị từ chối trước khi vào dữ liệu; nhóm chưa kiểm chứng giả thuyết này nên phải nói là giả thuyết). Ngưỡng 35%/50% của HCSF, Eesti Pank là bằng chứng tri thức bên ngoài. Đơn điệu giúp mô hình không học ra "vay nặng thì an toàn hơn", điều trái trực giác và trái các quy định.
9. **BN-Expert-Mono vẫn vi phạm tri thức ở biến thâm niên (67,53% hồ sơ). Sao gọi là nhất quán?**
   → Bảng 6: Mono chỉ được ràng buộc đơn điệu trên DSTI và lịch sử tín dụng, nên thâm niên chưa được ép. Tổng thể vi phạm 11,26% so với 33,1% (BN-Expert) và 53,9% (XGBoost). Báo cáo đã ghi lưu ý này; hướng sửa là thêm thâm niên vào tập biến ép đơn điệu.
10. **Dịch chuyển theo ngành: BN-Expert-Mono mất −0,0171 AUC trung bình, nặng nhất ở "không đi làm" (−0,1745), còn XGBoost gần như không đổi (+0,0003). BN kém ổn định hơn?**
    → Bảng 5: đúng trên số liệu, và là thất bại thật của BN. Nguyên nhân (Chương 4): khi bỏ nhóm "không đi làm" khỏi train, trạng thái thâm niên `not_working` chưa từng xuất hiện nên CPT không có hàng tương ứng. Các ngành còn lại gần như không đổi. Hạn chế này của CPT dạng bảng cần nêu thẳng.
11. **Giải thích của BN và SHAP của XGBoost khác nhau (tương quan hạng toàn cục chỉ ρ = 0,29). Giải thích nào đúng?**
    → Bảng 7: BN giải thích theo cấu trúc DAG và tri thức, SHAP theo tương quan hàm dự báo; không có đáp án đúng để so. Cái đo được là độ ổn định giữa các fold: BN-Expert-Mono Spearman cục bộ 0,9429, XGBoost 0,8878, nhưng Jaccard top-3 của BN (0,7955) thấp hơn Naive Bayes (0,9639). Không nên khẳng định "giải thích của BN đúng hơn".
12. **LLM có bịa số không? Tại sao mặc định chọn qwen3.8-27b khi độ trễ 14,6 giây so với 2,0 giây của gpt-oss-120b?**
    → Bảng 10: tỷ lệ trung thành tự động của qwen3.8-27b 0,94, gpt-oss-120b 0,72 (12/50 bài có số ngoài dữ kiện), template 1,00, đối chứng âm 0,00 nên bộ kiểm tra bắt được lỗi. Chấm tay của Nam trên 20 hồ sơ (0–14, 45–49): "đúng dữ kiện" trung bình qwen 4,35, gpt-oss 2,90, template 5,00 (`docs/handoff/samples_for_rating_nam.csv`). Chọn qwen vì độ đúng quan trọng hơn tốc độ khi giải thích tài chính.
13. **So với đề tài FICO cũ, AUC chỉ tăng từ 0,6923 lên 0,7146 (+0,0222). Có đáng để làm lại?**
    → Giá trị chính không nằm ở AUC: xác suất hiệu chỉnh (ECE 0,0047 so với 0,0069), lấy biên khi thiếu thông tin thay vì điền điểm trung tính, suy luận ngược và what-if có chi phí, nguồn tri thức truy vết được. Thắng FICO ở 15/15 fold.
