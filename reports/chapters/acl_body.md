<!-- Bản RÚT GỌN cho template ACL (python -m src.cli report_acl). Bản đầy đủ: reports/report.md.
     Chỉ dùng số qua {{num:…}}; không gõ số tay. -->

## 1. Giới thiệu

Rủi ro vỡ nợ của một cá nhân không chỉ phụ thuộc vào các chỉ số tài chính tại thời điểm vay mà còn vào **bối cảnh nghề nghiệp** (ngành nghề quyết định mức và độ ổn định thu nhập) và các **biến cố** có thể xảy ra (mất việc, chi phí y tế, lạm phát). Đề tài mô hình hóa chuỗi nhân quả *Ngành → Thu nhập → Biến cố → Khả năng vỡ nợ* bằng Mạng Bayes (BN) để: (i) suy luận xuôi ra xác suất vỡ nợ và điểm 300–850; (ii) suy luận ngược từ một mục tiêu ra điều kiện cần về thu nhập, chi tiêu và nợ; (iii) dùng LLM diễn giải kết quả thành lời khuyên tiếng Việt; (iv) so sánh BN với các mô hình học máy hộp đen trên 9 tiêu chí.

**Khác biệt so với đề tài trước.** Đề tài trước chấm điểm giả lập theo luật FICO (5 nhóm yếu tố, trọng số cố định). Nhóm tái hiện bộ luật này làm mốc so sánh. So với luật, BN (1) đưa ra xác suất thay vì điểm tất định, (2) học tham số từ dữ liệu, (3) mô hình hóa ngành nghề và biến cố, (4) lấy biên chính xác khi thiếu thông tin thay vì gán điểm trung tính, và (5) hỗ trợ suy luận ngược bằng can thiệp do().

**Đóng góp.** (1) BN-Expert hai lớp: lớp dữ liệu học CPT, lớp tri thức sinh CPT từ nguồn có trích dẫn, nối bằng *calibrated noisy-OR*; (2) BN-Expert-Mono chiếu CPT lên ràng buộc đơn điệu chuyên gia; (3) bộ suy luận chính xác theo lô và suy luận ngược phản thực có chi phí; (4) LLM chỉ diễn giải, có kiểm tra độ trung thành tự động; (5) báo cáo thực nghiệm trung thực, kể cả các tiêu chí BN thua.

## 2. Tri thức và mô hình

### 2.1. Dữ liệu và nguồn tri thức

Dữ liệu chính là **Home Credit Default Risk** (307.511 hồ sơ, tỷ lệ vỡ nợ 8,07%), có ngành, nghề, thu nhập, khoản vay, thâm niên và điểm tín dụng ngoài. Lớp tri thức dùng số liệu Việt Nam: World Bank (lạm phát, thất nghiệp, GDP 2000–2024), WHO (chi y tế thảm họa theo tuổi, SDG 3.8.2), GSO (Khảo sát mức sống dân cư 2024, thu nhập và chi tiêu theo ngũ phân vị). Ngành được gộp thành 10 nhóm theo ISIC Rev.4, nghề thành 5 nhóm theo ISCO-08; ngưỡng DSTI/LTI lấy từ văn bản gốc của FCA (Anh), HCSF (Pháp) và Eesti Pank (Estonia). Không dùng giới tính và tình trạng hôn nhân.

### 2.2. Cấu trúc BN-Expert

![DAG BN-Expert: 14 nút dữ liệu (xanh) và 6 nút tri thức (cam)](figures/bn_expert_dag.png)

DAG có 20 nút và 35 cạnh, mỗi cạnh ghi lý do và bằng chứng. **Lớp dữ liệu** (14 nút) gồm 13 biến đầu vào đã rời rạc hóa và nút Vỡ nợ; nút Vỡ nợ có 5 cha dữ liệu (lịch sử tín dụng, thâm niên, nhóm nghề, DSTI, vùng). **Lớp tri thức** (6 nút: Lạm phát, Chu kỳ kinh tế, Mất việc, Biến cố sức khỏe, Chi phí sinh hoạt, Hụt dòng tiền) không có trong dữ liệu; CPT được sinh tự động: P(mất việc) = thất nghiệp nền × hệ số chu kỳ × hệ số ngành × hệ số thâm niên, Hụt dòng tiền là noisy-OR có leak nhân với hệ số đệm theo thu nhập (GSO) và tài sản. Các hệ số không có nguồn được ghi rõ là *giả định*. Thu nhập và điểm tín dụng ngoài chia theo ngũ phân vị học lại trên train của từng fold; các biến khác dùng ngưỡng nghiệp vụ.

Kiểm tra bằng dữ liệu (Cramér's V) ủng hộ các cạnh Ngành → Nghề, Ngành → Thâm niên và Lịch sử tín dụng → Vỡ nợ, nhưng DSTI → Vỡ nợ rất yếu và không đơn điệu, có thể do thiên lệch chọn mẫu (chỉ quan sát khoản vay đã được duyệt). Nhóm giữ nguyên và báo cáo các mâu thuẫn này.

### 2.3. Học tham số và nối hai lớp

CPT lớp dữ liệu dùng **m-estimate** với prior là phân phối biên, θ_ijk = (N_ijk + m·P(k)) / (N_ij + m), m = 10, để ô chưa gặp lùi về tỷ lệ nền thay vì 0,5 như BDeu. Lớp tri thức nối vào nút đích bằng **calibrated noisy-OR**: P(D=1 | pa, shock) = 1 − (1 − p0)(1 − λ), với p0 = (P_data − λπ)/(1 − λπ) và π là xác suất hụt dòng tiền tiên nghiệm. Khi không có bằng chứng biến cố, mô hình gần như giữ nguyên P_data. λ = 0,3 là giả định và được phân tích độ nhạy (mục 4.7).

**BN-Expert-Mono** (mô hình chính) chiếu P_data(D=1 | pa) lên tập đơn điệu theo hai ràng buộc chuyên gia: DSTI tăng thì rủi ro không giảm, lịch sử tín dụng tốt hơn thì rủi ro không tăng. Mỗi bước là isotonic regression có trọng số N_ij, lặp luân phiên (POCS), rồi đóng cummax/cummin để thỏa chính xác mọi ràng buộc. Nhờ vậy mô hình không bao giờ khuyên "tăng nợ để giảm rủi ro".

### 2.4. Suy luận

**Xuôi.** Truy vấn được gom theo mẫu biến quan sát; bỏ nút cằn, lấy lát CPT theo từng dòng và khử biến ẩn bằng `numpy.einsum`. Đây là suy luận chính xác, khớp `pgmpy` tới 1e-8. Điểm = A + B·ln((1−p)/p), neo p = 50% → 400 và p = 0,5% → 800.

**Ngược.** (i) Hậu nghiệm ngược P(đòn bẩy | hồ sơ, đạt mục tiêu) so với tiên nghiệm (lift); (ii) MAP; (iii) **phản thực do() có chi phí** trên 7 đòn bẩy điều khiển được (thu nhập, DSTI, LTI, chi phí sinh hoạt, tra cứu tín dụng, và hai đòn bẩy dài hạn: lịch sử tín dụng, thâm niên). Thuật toán duyệt lưới tổ hợp và trả về các kế hoạch không bị trội về chi phí và rủi ro. Phát hiện chính: chỉ tăng thu nhập hay giảm chi tiêu thường không đủ, lịch sử trả nợ chi phối kết quả.

## 3. Thiết lập thực nghiệm

15 mô hình dùng **cùng 13 nhóm biến**: FICO (luật cũ); 6 mô hình Bayes (BN-Expert, BN-Expert-Mono, Naive Bayes, TAN, BN-Learned học cấu trúc bằng Hill-Climb + BIC, BN-Hybrid); 8 mô hình ML (LR, RF, MLP, XGBoost, LightGBM trên đặc trưng liên tục; LR-disc, XGBoost-disc trên đúng trạng thái BN để tách phần mất do rời rạc hóa; XGBoost-Mono có cùng ràng buộc đơn điệu). Đánh giá bằng stratified 5-fold × 3 seed; mọi bước học (ngưỡng rời rạc, m-estimate, Optuna 25 trial cho XGBoost) chỉ dùng train của fold. Kiểm định bằng DeLong (hiệu chỉnh Holm) và t-test Nadeau–Bengio cho fold chồng lấn.

## 4. Kết quả: Mạng Bayes so với ML hộp đen

| Mô hình | AUC | ECE | Δ AUC che 50% | AUC @1% dữ liệu | Vi phạm tri thức | Ổn định giải thích |
|---|---|---|---|---|---|---|
| XGBoost | {{num:auc.XGBoost}} | {{num:ece.XGBoost}} | {{num:missing_drop50.XGBoost}} | {{num:lc_auc_1pct.XGBoost}} | {{num:violation.XGBoost}} | {{num:stab_local.XGBoost}} |
| LightGBM | {{num:auc.LightGBM}} | {{num:ece.LightGBM}} | {{num:missing_drop50.LightGBM}} | {{num:lc_auc_1pct.LightGBM}} | {{num:violation.LightGBM}} | {{num:stab_local.LightGBM}} |
| LR | {{num:auc.LR}} | {{num:ece.LR}} | {{num:missing_drop50.LR}} | {{num:lc_auc_1pct.LR}} | {{num:violation.LR}} | {{num:stab_local.LR}} |
| TAN | {{num:auc.TAN}} | {{num:ece.TAN}} | {{num:missing_drop50.TAN}} | {{num:lc_auc_1pct.TAN}} | {{num:violation.TAN}} | {{num:stab_local.TAN}} |
| Naive Bayes | {{num:auc.Naive Bayes}} | {{num:ece.Naive Bayes}} | {{num:missing_drop50.Naive Bayes}} | {{num:lc_auc_1pct.Naive Bayes}} | {{num:violation.Naive Bayes}} | {{num:stab_local.Naive Bayes}} |
| **BN-Expert-Mono** | {{num:auc.BN-Expert-Mono}} | {{num:ece.BN-Expert-Mono}} | {{num:missing_drop50.BN-Expert-Mono}} | {{num:lc_auc_1pct.BN-Expert-Mono}} | {{num:violation.BN-Expert-Mono}} | {{num:stab_local.BN-Expert-Mono}} |
| BN-Expert | {{num:auc.BN-Expert}} | {{num:ece.BN-Expert}} | {{num:missing_drop50.BN-Expert}} | {{num:lc_auc_1pct.BN-Expert}} | {{num:violation.BN-Expert}} | {{num:stab_local.BN-Expert}} |
| FICO | {{num:auc.FICO}} | {{num:ece.FICO}} | {{num:missing_drop50.FICO}} | {{num:lc_auc_1pct.FICO}} | {{num:violation.FICO}} | {{num:stab_local.FICO}} |

*Bảng 1: Tóm tắt các thí nghiệm chính (Home Credit, 5-fold × 3 seed). Δ AUC che 50%: thay đổi khi che ngẫu nhiên 50% nhóm biến lúc suy luận. Vi phạm tri thức: % hồ sơ có đường ICE đi ngược hướng tri thức (TB 6 biến). Ổn định giải thích: Spearman cục bộ giữa các fold. Bảng đầy đủ cho 15 mô hình ở báo cáo chi tiết trong repo.*

### 4.1. Phân biệt, hiệu chỉnh, kiểm định

ML hộp đen phân biệt tốt nhất: XGBoost đạt AUC {{num:auc.XGBoost}}, cao hơn BN-Expert-Mono {{num:gap_best_vs_bnmono}} và thắng ở mọi cặp fold (DeLong p = {{num:delong_p.XGBoost}}). XGBoost-disc trên cùng đầu vào rời rạc vẫn đạt {{num:auc.XGBoost-disc}}, nên phần lớn khoảng cách đến từ **cấu trúc thưa** của BN (Vỡ nợ chỉ có 5 cha dữ liệu, CPT bảng không học tương tác ngoài DAG), rời rạc hóa là phần nhỏ hơn. BN-Expert-Mono hơn FICO {{num:gap_bnmono_vs_fico}} AUC và hơn BN-Expert học thuần, nên ràng buộc tri thức không làm giảm độ chính xác. Hiệu chỉnh tốt (ECE {{num:ece.BN-Expert-Mono}}), trong khi TAN và Naive Bayes kém. Với n lớn, mọi khác biệt đều có ý nghĩa thống kê, nên nhóm đọc kèm độ lớn hiệu ứng.

### 4.2. Thiếu thông tin lúc suy luận

![AUC khi che ngẫu nhiên một tỷ lệ nhóm biến lúc suy luận](figures/exp_missing.png)

Khi che ngẫu nhiên (MCAR), họ Bayes suy giảm chậm nhất vì lấy biên chính xác theo phân phối biến thiếu, còn XGBoost đi theo nhánh NaN gần như chưa được học. Từ mức che 20%, BN-Expert-Mono vượt XGBoost ({{num:missing_auc20.BN-Expert-Mono}} so với {{num:missing_auc20.XGBoost}}). Nhưng khi thiếu có cấu trúc, đúng biến mạnh nhất (điểm tín dụng ngoài), XGBoost tốt hơn ({{num:missing_no_ext_score.XGBoost}} so với {{num:missing_no_ext_score.BN-Expert-Mono}}): cấu trúc thưa truyền ít thông tin từ các biến còn lại. Với khách hàng mới chỉ có nhân khẩu và nghề nghiệp, BN-Expert-Mono ({{num:missing_thin_file.BN-Expert-Mono}}) hơn XGBoost ({{num:missing_thin_file.XGBoost}}) nhưng thua TAN ({{num:missing_thin_file.TAN}}).

### 4.3. Dữ liệu ít

![AUC và ECE theo cỡ tập học (Home Credit)](figures/exp_learning_curve.png)

Trái với kỳ vọng, BN-Expert cần nhiều dữ liệu: với 1% dữ liệu chỉ đạt {{num:lc_auc_1pct.BN-Expert}}, thấp hơn LR ({{num:lc_auc_1pct.LR}}) và Naive Bayes ({{num:lc_auc_1pct.Naive Bayes}}), vì CPT nút Vỡ nợ có hàng nghìn ô. Ràng buộc đơn điệu giúp rõ ({{num:lc_auc_1pct.BN-Expert-Mono}}): chiếu isotonic gộp các ô kề nhau vi phạm thứ tự nên ô ít dữ liệu mượn thông tin từ ô bên cạnh. XGBoost-disc ở 1% chỉ đạt {{num:lc_auc_1pct.XGBoost-disc}}; chẩn đoán cho thấy nguyên nhân là `min_child_weight` = {{num:xgbd_mcw_tuned}} tinh chỉnh trên dữ liệu đầy đủ chặn gần hết phép tách, không phải early stopping. Đặt `min_child_weight` = 1 cho {{num:xgbd_auc.disc_1%_mcw1}}, vẫn cao hơn BN. Kết luận "BN-Expert cần nhiều dữ liệu" không đổi.

### 4.4. Dịch chuyển theo ngành

Khi kiểm tra trên một nhóm ngành chưa có trong tập học (leave-one-sector-out), hầu hết mô hình gần như không đổi (BN-Expert-Mono {{num:sector_dauc_excl.BN-Expert-Mono}}, XGBoost {{num:sector_dauc_excl.XGBoost}} AUC trên 9 nhóm đang đi làm). Ngoại lệ là nhóm "không đi làm": BN-Expert-Mono giảm {{num:sector_dauc_notworking.BN-Expert-Mono}} vì trạng thái thâm niên `not_working` chưa từng xuất hiện, CPT dạng bảng lùi về tỷ lệ nền và mất thông tin từ các cha khác. Đây là hạn chế ngoại suy thật của CPT bảng.

### 4.5. Nhất quán tri thức và ổn định giải thích

Với các mô hình học từ dữ liệu, BN-Expert-Mono có tỷ lệ vi phạm hướng tri thức thấp nhất ({{num:violation.BN-Expert-Mono}} so với XGBoost {{num:violation.XGBoost}}, LR {{num:violation.LR}}). Cần đọc đúng: 0% ở DSTI và lịch sử tín dụng là do thiết kế; LTI và tra cứu không có tác động trong BN (d-separation); vi phạm còn lại tập trung ở thâm niên, biến chưa được ràng buộc. Chính dữ liệu chứa quan hệ ngược tri thức (LR vi phạm gần như toàn bộ hồ sơ với thu nhập), nên cấu trúc và ràng buộc tri thức là điều kiện cần để tư vấn nhất quán. Giải thích cục bộ của BN-Expert-Mono ổn định hơn boosting ({{num:stab_local.BN-Expert-Mono}} so với {{num:stab_local.XGBoost}}) nhưng kém Naive Bayes và LR; thứ hạng độ quan trọng toàn cục giữa BN và XGBoost (SHAP) tương quan yếu, vì hai mô hình giải thích theo cấu trúc nhân quả và theo tương quan.

### 4.6. Chi phí

BN học trong vài giây trên CPU, suy luận tương đương ML, và mô hình demo lưu dạng JSON nhỏ hơn XGBoost và RF một đến hai bậc độ lớn, chạy được trên máy chủ miễn phí.

### 4.7. Độ nhạy λ

Calibrated noisy-OR không hoàn toàn trung lập: AUC giảm từ {{num:lambda_auc_0}} (λ = 0) xuống {{num:lambda_auc_03}} (λ = 0,3) và {{num:lambda_auc_05}} (λ = 0,5) do phải cắt p0 ở các ô có P_data < λπ. Ở λ = 0,3, what-if mất việc làm giảm trung bình {{num:whatif_job}} điểm, biến cố sức khỏe {{num:whatif_health}} điểm. Vì độ lớn này phụ thuộc trực tiếp vào λ (giả định), demo chỉ nên diễn giải theo hướng và thứ tự.

| Tiêu chí | Tốt hơn |
|---|---|
| Phân biệt (AUC) | ML hộp đen |
| Hiệu chỉnh | ML ≈ BN-Expert-Mono |
| Thiếu thông tin ngẫu nhiên | **Họ Bayes** |
| Thiếu biến mạnh nhất | ML, TAN |
| Dữ liệu ít | LR, Naive Bayes |
| Ngành mới | Ngang nhau (BN thua ở trạng thái chưa gặp) |
| Nhất quán tri thức | **BN-Expert-Mono** |
| Ổn định giải thích | NB, LR > **BN** > boosting |
| Chi phí | **BN**, LR |
| Suy luận ngược, what-if | **Chỉ BN** |

*Bảng 2: Tổng hợp 9 tiêu chí.*

## 5. LLM diễn giải và hệ thống demo

Toàn bộ con số (điểm, xác suất, đóng góp từng yếu tố, kế hoạch do(), what-if) được BN tính và đóng gói thành JSON; LLM chỉ viết lại thành 4 mục tiếng Việt, bị cấm tự tính. Bộ kiểm tra tự động đánh giá ba tiêu chí: mọi con số có trong dữ kiện, đủ dữ kiện bắt buộc, và đúng hướng tác động. Đối chứng âm (lời khuyên bị cố ý sửa số và đảo hướng) đạt {{num:llm_faithful.template_corrupted}}, chứng tỏ bộ kiểm tra bắt được lỗi.

| Nguồn | Trung thành (tự động) | Đúng dữ kiện (tay) | Dễ hiểu (tay) |
|---|---|---|---|
| template | {{num:llm_faithful.template}} | {{num:rating_dung.template}} | {{num:rating_de_hieu.template}} |
| qwen3.8-27b | {{num:llm_faithful.groq:qwen3.8-27b}} | {{num:rating_dung.groq:qwen3.8-27b}} | {{num:rating_de_hieu.groq:qwen3.8-27b}} |
| gpt-oss-120b | {{num:llm_faithful.groq:gpt-oss-120b}} | {{num:rating_dung.groq:gpt-oss-120b}} | {{num:rating_de_hieu.groq:gpt-oss-120b}} |

*Bảng 3: Lời khuyên LLM trên 50 hồ sơ (Groq, gói miễn phí). Chấm tay: rubric 1–5, {{num:rating_n_rows_used}} dòng.*

Mô hình lớn hơn không trung thành hơn: gpt-oss-120b có {{num:llm_n_bad_numbers.groq:gpt-oss-120b}}/50 lời khuyên chứa số tự tính dù prompt cấm, qwen3.8-27b không có trường hợp nào. Chấm tay khớp thứ tự với kiểm tra tự động; template đúng nhưng khô cứng, nên demo dùng qwen3.8-27b có bộ kiểm tra đứng sau và tự quay về template khi lỗi. Độ đồng thuận giữa người chấm không đều (Krippendorff α "đúng dữ kiện" từ {{num:rating_alpha.Khoi–Nam.dung}} đến {{num:rating_alpha.Nam–Phúc.dung}} tùy cặp), nên chấm tay chỉ dùng để xác nhận thứ tự.

Demo Streamlit có 6 màn hình: kết quả (điểm, so sánh FICO/XGBoost, đóng góp từng yếu tố), đồ thị nhân quả với hậu nghiệm từng nút, suy luận ngược, what-if biến cố, lời khuyên LLM kèm JSON dữ kiện, và tra cứu CPT cùng nguồn tri thức. Mọi ô nhập có tùy chọn "Không rõ"; người dùng nhập tiền VND, được quy đổi sang trạng thái BN (giả định quy đổi theo ngũ phân vị GSO).

## 6. Kết luận và hạn chế

BN-Expert-Mono không thắng ML hộp đen về phân biệt, hiệu chỉnh gần tương đương, và hơn ở thiếu thông tin ngẫu nhiên, nhất quán tri thức, chi phí, và là mô hình duy nhất hỗ trợ suy luận ngược, what-if và giải thích theo cấu trúc nhân quả. So với luật FICO cũ, BN chính xác hơn và giữ được tính nhất quán tri thức. Hai cách tiếp cận bổ trợ nhau: ML để xếp hạng, BN để tư vấn.

**Hạn chế.** (1) Home Credit không phải dữ liệu Việt Nam và không công bố tiền tệ; quy đổi VND là giả định, tri thức vĩ mô Việt Nam chỉ dùng cho what-if. (2) Các tham số lớp tri thức (λ, hệ số noisy-OR, chi phí đòn bẩy) chưa có dữ liệu kiểm chứng. (3) CPT dạng bảng cần nhiều dữ liệu, không ngoại suy sang trạng thái chưa gặp, và cấu trúc thưa thua khi thiếu biến mạnh nhất. (4) Ràng buộc đơn điệu mới áp cho hai biến. (5) Bộ kiểm tra hướng của LLM là heuristic; chưa đo các chỉ số công bằng.

**Hướng phát triển.** CPT tham số hóa (noisy-OR, logistic CPD) cho nút nhiều cha; mở rộng ràng buộc đơn điệu sang thâm niên; học λ từ dữ liệu có biến cố thật; dùng dữ liệu tín dụng và thu nhập theo ngành của Việt Nam; đánh giá công bằng theo vùng, ngành và tuổi.

## Tài liệu tham khảo

1. Home Credit Group. *Home Credit Default Risk*, Kaggle, 2018.
2. Hofmann, H. *Statlog (German Credit Data)*. UCI Machine Learning Repository.
3. World Bank. *World Development Indicators*. https://data.worldbank.org/
4. WHO. *Global Health Observatory, SDG 3.8.2 catastrophic health spending*.
5. Tổng cục Thống kê. *Kết quả Khảo sát mức sống dân cư năm 2024*, 2025.
6. FCA. *FG17/2: FPC recommendation on loan to income ratios in mortgage lending*, 2017.
7. HCSF. *Décision D-HCSF-2021-7*, 2021; Eesti Pank. *Decree No. 17*, 2025.
8. myFICO. *What's in my FICO Scores*.
9. Pearl, J. *Causality*, 2nd ed., Cambridge University Press, 2009.
10. Koller, D., Friedman, N. *Probabilistic Graphical Models*, MIT Press, 2009.
11. Cestnik, B. Estimating probabilities: a crucial task in machine learning. *ECAI*, 1990.
12. Friedman, N., Geiger, D., Goldszmidt, M. Bayesian network classifiers. *Machine Learning* 29, 1997.
13. DeLong, E. R. et al. Comparing the areas under two or more correlated ROC curves. *Biometrics* 44, 1988.
14. Nadeau, C., Bengio, Y. Inference for the generalization error. *Machine Learning* 52, 2003.
15. Lundberg, S. M. et al. From local explanations to global understanding with explainable AI for trees. *Nature Machine Intelligence* 2, 2020.
16. Ankan, A., Textor, J. pgmpy: a Python toolkit for Bayesian networks. *JMLR* 25, 2024.
17. Chen, T., Guestrin, C. XGBoost: a scalable tree boosting system. *KDD*, 2016.
