<!-- Bản bài báo theo template ACL (python -m src.cli report_acl). Bản đầy đủ: reports/report.md.
     Chỉ dùng số qua {{num:…}}; trích dẫn [@key] trong reports/acl/references.bib. -->

## 1. Giới thiệu

Chấm điểm tín dụng là một trong những bài toán học máy được triển khai rộng rãi nhất, và các mô hình boosting trên dữ liệu bảng thường cho độ phân biệt cao nhất [@lessmann2015]. Tuy nhiên, với một hệ thống **tư vấn tài chính cá nhân**, độ phân biệt chỉ là một phần của yêu cầu. Người dùng cần biết *vì sao* rủi ro của mình cao, *điều gì xảy ra nếu* gặp biến cố như mất việc hay chi phí y tế lớn, và *cần thay đổi gì* để đạt một mục tiêu cụ thể. Những câu hỏi này mang bản chất nhân quả và can thiệp [@pearl2009], vốn nằm ngoài khả năng của một hàm dự báo hộp đen. Ngoài ra, hồ sơ người dùng thực tế thường thiếu thông tin, và lời khuyên phải nhất quán với tri thức chuyên gia: một mô hình học ra quan hệ "vay nặng hơn thì an toàn hơn" từ dữ liệu có thiên lệch chọn mẫu sẽ cho lời khuyên nguy hại.

Chuyên đề này nghiên cứu cách **biểu diễn và kết hợp tri thức chuyên gia với dữ liệu trong Mạng Bayes** (BN) [@pearl1988; @koller2009] cho bài toán dự báo khả năng tài chính cá nhân theo ngành nghề. Chúng tôi mô hình hóa chuỗi nhân quả *Ngành → Thu nhập → Biến cố → Khả năng vỡ nợ* và đặt ba câu hỏi nghiên cứu:

- **RQ1.** Có thể kết hợp tri thức vĩ mô (không có trong dữ liệu tín dụng) với tham số học từ dữ liệu trong cùng một BN mà không làm sai lệch phần đã học hay không?
- **RQ2.** So với các mô hình học máy hộp đen, BN có tri thức đánh đổi những gì về độ chính xác, khả năng chịu thiếu thông tin, dữ liệu ít, dịch chuyển phân phối, nhất quán tri thức, ổn định giải thích và chi phí?
- **RQ3.** Có thể dùng mô hình ngôn ngữ lớn (LLM) để diễn giải kết quả BN thành lời khuyên tiếng Việt mà không để LLM tự sinh con số hay không?

**Bối cảnh và khác biệt so với đề tài trước.** Đề tài này tiếp nối một đề tài chấm điểm tín dụng giả lập theo luật FICO, gồm năm nhóm yếu tố với trọng số cố định [@myfico]. Hệ luật đó cho điểm tất định, không học từ dữ liệu, không mô hình hóa ngành nghề hay biến cố, gán điểm trung tính khi thiếu thông tin, và không trả lời được câu hỏi ngược. Chúng tôi tái hiện bộ luật này làm mốc so sánh định lượng.

**Đóng góp.** (1) Một BN hai lớp, trong đó lớp dữ liệu học CPT từ Home Credit và lớp tri thức sinh CPT tự động từ số liệu vĩ mô Việt Nam có trích dẫn; hai lớp nối với nhau bằng một dạng **calibrated noisy-OR** bảo toàn xác suất đã học khi không có bằng chứng biến cố. (2) Biến thể **BN-Expert-Mono** chiếu CPT lên ràng buộc đơn điệu chuyên gia. (3) Suy luận ngược bằng **can thiệp do() có chi phí** trên các đòn bẩy người dùng điều khiển được. (4) Quy trình LLM "BN tính, LLM chỉ diễn đạt" có kiểm tra độ trung thành tự động và chấm tay. (5) Một thực nghiệm so sánh 15 mô hình trên 9 tiêu chí, báo cáo cả các tiêu chí BN thua.

## 2. Nghiên cứu liên quan

**Chấm điểm tín dụng bằng học máy.** Các khảo sát quy mô lớn cho thấy ensemble cây quyết định và boosting thường dẫn đầu về độ phân biệt trên dữ liệu tín dụng [@lessmann2015]. XGBoost [@chen2016xgboost] và LightGBM [@ke2017lightgbm] là các mốc chuẩn mạnh; giải thích hậu nghiệm thường dùng SHAP [@lundberg2020]. Các mô hình này học quan hệ tương quan nên không phân biệt được quan sát với can thiệp.

**Mạng Bayes và tri thức chuyên gia.** BN biểu diễn phân phối đồng thời bằng đồ thị có hướng và CPT, cho phép suy luận chính xác khi thiếu bằng chứng [@koller2009]. Các bộ phân lớp Bayes như Naive Bayes và TAN [@friedman1997] học cấu trúc phục vụ phân loại. Tri thức định tính có thể đưa vào BN dưới dạng ràng buộc thứ tự lên tham số [@feelders2006], và ràng buộc đơn điệu đặc biệt hữu ích khi dữ liệu thưa [@altendorf2005]. Ước lượng tham số với dữ liệu ít thường dùng làm trơn kiểu m-estimate [@cestnik1990]; mô hình noisy-OR [@pearl1988] mô tả nhiều nguyên nhân độc lập cùng gây ra một hiệu ứng.

**Suy luận nhân quả và giải thích phản thực.** Toán tử do() và phẫu thuật đồ thị [@pearl2009] phân biệt can thiệp với quan sát. Trong học máy có trách nhiệm, giải thích phản thực [@wachter2017] và *actionable recourse* [@ustun2019] tìm thay đổi nhỏ nhất trên các biến điều khiển được để đổi kết quả. Chúng tôi thực hiện ý tưởng này trực tiếp trên cấu trúc nhân quả của BN thay vì trên một bộ phân lớp hộp đen.

**Độ trung thành của văn bản sinh.** LLM có xu hướng sinh nội dung không được hỗ trợ bởi nguồn [@ji2023hallucination], và độ trung thành với dữ kiện đầu vào là một tiêu chí đánh giá riêng [@maynez2020]. Thiết kế của chúng tôi tách hẳn phần tính toán (BN) khỏi phần diễn đạt (LLM) và kiểm tra tự động mọi con số trong văn bản.

## 3. Bài toán và dữ liệu

**Định nghĩa.** Mỗi hồ sơ là một vector biến rời rạc $\mathbf{x}$ (ngành, nghề, học vấn, tuổi, thâm niên, thu nhập, số con, tài sản, DSTI, LTI, lịch sử tín dụng, số lần tra cứu tín dụng, vùng), có thể thiếu một phần. Nhãn $D \in \{0,1\}$ cho biết khách hàng vỡ nợ. Bài toán gồm: (i) **suy luận xuôi**, tính $p = P(D{=}1 \mid \mathbf{x}_{obs})$ và quy đổi sang điểm 300–850; (ii) **suy luận ngược**, với mục tiêu điểm $s^*$, tìm thay đổi $do(\mathbf{a})$ trên tập biến điều khiển được $\mathcal{A}$ có chi phí nhỏ nhất sao cho điểm sau can thiệp đạt $s^*$; (iii) **what-if**, tính $p$ khi biết thêm một biến cố (mất việc, biến cố sức khỏe, lạm phát cao, suy thoái).

**Dữ liệu.** Dữ liệu chính là Home Credit Default Risk [@homecredit2018]: 307.511 khoản vay, tỷ lệ vỡ nợ 8,07%, có loại tổ chức (58 loại, gộp thành 10 nhóm ngành theo ISIC Rev.4), nghề (18 loại, gộp thành 5 nhóm theo ISCO-08), thu nhập, khoản vay, thâm niên và điểm tín dụng ngoài. German Credit [@hofmann1994german] (1.000 hồ sơ) dùng cho thí nghiệm dữ liệu ít. Thu nhập và điểm tín dụng ngoài chia theo ngũ phân vị, ước lượng lại trên tập train của từng fold vì Home Credit không công bố đơn vị tiền tệ; các biến còn lại dùng ngưỡng nghiệp vụ. Chúng tôi không dùng giới tính và tình trạng hôn nhân.

**Nguồn tri thức.** Lớp tri thức dùng số liệu Việt Nam: lạm phát, thất nghiệp và tăng trưởng GDP 2000–2024 từ World Bank [@worldbank_wdi]; tỷ lệ chi y tế thảm họa theo tuổi từ WHO [@who_gho]; thu nhập và chi tiêu theo ngũ phân vị từ Khảo sát mức sống dân cư 2024 [@gso2025ksms]. Ngưỡng DSTI và LTI được đối chiếu với văn bản gốc của FCA [@fca2017fg172], HCSF [@hcsf2021] và Eesti Pank [@eestipank2025]. Mỗi tệp tri thức lưu kèm URL và năm truy xuất; mọi hệ số không có nguồn được ghi rõ là *giả định*.

## 4. Phương pháp

### 4.1. Cấu trúc hai lớp

![Cấu trúc BN-Expert: 14 nút dữ liệu (xanh) và 6 nút tri thức (cam).](figures/bn_expert_dag.png)

DAG BN-Expert (Hình 1) có 20 nút và 35 cạnh; mỗi cạnh được ghi lý do và bằng chứng trong cấu hình. **Lớp dữ liệu** gồm 13 biến đầu vào và nút Vỡ nợ; Vỡ nợ có năm cha dữ liệu (lịch sử tín dụng, thâm niên, nhóm nghề, DSTI, vùng). **Lớp tri thức** gồm sáu nút không có trong dữ liệu: Lạm phát, Chu kỳ kinh tế, Mất việc, Biến cố sức khỏe, Chi phí sinh hoạt và Hụt dòng tiền; Hụt dòng tiền là cha thứ sáu của Vỡ nợ. Kiểm tra bằng Cramér's V cho thấy dữ liệu ủng hộ các cạnh Ngành → Nghề, Ngành → Thâm niên và Lịch sử tín dụng → Vỡ nợ, nhưng DSTI → Vỡ nợ rất yếu và không đơn điệu, có thể do thiên lệch chọn mẫu (chỉ các khoản vay đã được duyệt mới có trong dữ liệu). Chúng tôi giữ cạnh này theo tri thức và báo cáo mâu thuẫn.

### 4.2. Học tham số lớp dữ liệu

Với nút $X_i$ có cấu hình cha $j$ và trạng thái $k$, CPT được ước lượng bằng m-estimate [@cestnik1990] với prior là phân phối biên:

$$\theta_{ijk} = \frac{N_{ijk} + m\,P(X_i{=}k)}{N_{ij} + m}, \qquad m = 10.$$

Khác với BDeu đồng nhất (cho $P(D{=}1) = 0{,}5$ ở tổ hợp cha chưa gặp), cách này lùi về tỷ lệ nền 8%, phù hợp với dữ liệu mất cân bằng.

### 4.3. CPT lớp tri thức

CPT của lớp tri thức được sinh tự động từ nguồn. $P(\text{Lạm phát})$ và $P(\text{Suy thoái})$ là tần suất các năm 2000–2024 theo ngưỡng lạm phát 4%/8% và ngưỡng tăng trưởng GDP 5% (giả định). Xác suất mất việc là tích của các hệ số:

$$P(\text{MV}) = u_0 \, c_{\text{ck}} \, c_{\text{ng}} \, c_{\text{tn}} \, h,$$

trong đó $u_0$ là tỷ lệ thất nghiệp nền (World Bank), $c_{\text{ck}}$ là hệ số theo chu kỳ kinh tế, $c_{\text{ng}}$ là proxy độ biến động lao động theo ngành tính từ Home Credit, còn hệ số thâm niên $c_{\text{tn}}$ và kỳ hạn $h$ là giả định. Biến cố sức khỏe lấy theo tuổi từ WHO. Hụt dòng tiền là một noisy-OR có leak [@pearl1988] của mất việc, biến cố sức khỏe và chi phí sinh hoạt, nhân với hệ số đệm theo ngũ phân vị thu nhập (từ tỷ lệ chi tiêu/thu nhập của GSO) và theo tài sản.

### 4.4. Nối hai lớp: calibrated noisy-OR

Gọi $P_{data}(D{=}1 \mid pa)$ là CPT học từ dữ liệu (dữ liệu không có biến cố) và $\pi = P(\text{Hụt dòng tiền})$ tiên nghiệm của quần thể. Chúng tôi đặt

$$P(D{=}1 \mid pa, S) = \begin{cases} p_0 & S = 0 \\ 1 - (1-p_0)(1-\lambda) & S = 1 \end{cases}$$
với
$$p_0 = \frac{P_{data}(D{=}1 \mid pa) - \lambda\pi}{1 - \lambda\pi}.$$

Lấy biên theo $S$ cho $P(D{=}1 \mid pa) = P_{data}$ một cách chính xác, nên lớp tri thức không làm sai phần học từ dữ liệu khi người dùng không khai báo biến cố, trừ các ô có $P_{data} < \lambda\pi$ nơi $p_0$ phải bị cắt ở $10^{-4}$. Tham số $\lambda = 0{,}3$ là giả định; độ nhạy được phân tích ở mục 6.7. Đây là câu trả lời cho RQ1.

### 4.5. Ràng buộc đơn điệu chuyên gia

Tri thức tín dụng yêu cầu: DSTI tăng thì rủi ro không giảm; lịch sử tín dụng tốt hơn thì rủi ro không tăng. BN-Expert-Mono chiếu bảng $P_{data}(D{=}1 \mid pa)$ lên giao của các tập đơn điệu theo hai chiều này. Mỗi phép chiếu là một isotonic regression có trọng số $N_{ij}$ [@barlow1972], lặp luân phiên (projection onto convex sets), sau đó một bước đóng cummax/cummin bảo đảm thỏa chính xác mọi ràng buộc. Khác với học có ràng buộc thứ tự trong [@feelders2006], chúng tôi áp ràng buộc sau ước lượng nên giữ nguyên quy trình đếm. Hệ quả thực tế: mô hình không bao giờ khuyên người dùng tăng nợ để giảm rủi ro.

### 4.6. Suy luận xuôi chính xác và thang điểm

Các truy vấn $P(D \mid \mathbf{x}_{obs})$ được gom theo mẫu biến quan sát. Với mỗi mẫu, bộ suy luận loại nút cằn, lấy lát CPT theo bằng chứng của từng hồ sơ (gather) và khử biến ẩn bằng phép co tensor (`numpy.einsum`) theo thứ tự tham lam. Đây là suy luận chính xác, tương đương variable elimination; kết quả khớp pgmpy [@ankan2024pgmpy] tới sai số $10^{-8}$ nhưng đủ nhanh cho hàng triệu truy vấn trong thực nghiệm. Xác suất được quy đổi sang điểm

$$s = A + B \ln\frac{1-p}{p}, \qquad s \in [300, 850],$$

với hai điểm neo $p = 50\% \mapsto 400$ và $p = 0{,}5\% \mapsto 800$ ($B \approx 75{,}6$, tức khoảng 52 điểm mỗi lần odds tăng gấp đôi).

### 4.7. Suy luận ngược

Chúng tôi dùng ba công cụ bổ trợ. (i) **Hậu nghiệm ngược**: so sánh $P(a \mid \mathbf{x}, \text{mục tiêu})$ với $P(a \mid \mathbf{x})$ qua hệ số nâng (lift), cho biết mức nào của đòn bẩy $a$ là điều kiện thường gặp ở người đạt mục tiêu (không vỡ nợ, sở hữu nhà, sở hữu xe). (ii) **MAP** trên tập đòn bẩy. (iii) **Phản thực do() có chi phí** [@pearl2009]: với tập đòn bẩy $\mathcal{A}$ gồm thu nhập, DSTI, LTI, chi phí sinh hoạt, số lần tra cứu và hai đòn bẩy dài hạn (lịch sử tín dụng, thâm niên), chúng tôi giải

$$\begin{aligned} \min_{\mathbf{a}} \;& \textstyle\sum_{i} c_i(a_i) \\ \text{s.t.} \;& s\big(P(D{=}1 \mid do(\mathbf{a}), \mathbf{x}_{obs})\big) \ge s^*, \end{aligned}$$

bằng cách duyệt toàn bộ lưới tổ hợp (vài nghìn tổ hợp, suy luận theo lô) và trả về các kế hoạch không bị trội theo (chi phí, rủi ro). Phép can thiệp cắt các cạnh đi vào nút đòn bẩy, nên không suy diễn ngược chiều nhân quả. Chi phí $c_i$ là giả định. Khác với *actionable recourse* trên bộ phân lớp tuyến tính [@ustun2019], mọi tác động lan truyền qua cấu trúc nhân quả của BN.

### 4.8. Diễn giải bằng LLM

Mọi con số (điểm, xác suất, đóng góp của từng yếu tố so với mức phổ biến của quần thể, kế hoạch do(), kết quả what-if) được BN tính và đóng gói thành một JSON dữ kiện. LLM chỉ được viết lại dữ kiện này thành bốn mục tiếng Việt (Tóm tắt, Yếu tố chính, Nên làm gì, Lưu ý) và bị cấm tự tính. Bộ kiểm tra tự động đánh giá ba tiêu chí: mọi con số trong văn bản có trong dữ kiện (`number_precision`), các dữ kiện bắt buộc được nhắc (`fact_coverage`), và không nói ngược hướng tác động (`direction_ok`). Một lời khuyên chỉ được coi là trung thành khi đạt cả ba; nếu LLM lỗi, hệ thống quay về lời khuyên mẫu (template) sinh trực tiếp từ dữ kiện.

## 5. Thiết lập thực nghiệm

**Mô hình.** 15 mô hình dùng cùng 13 nhóm biến: FICO tái hiện đề tài cũ (hiệu chỉnh Platt để so sánh xác suất); 6 mô hình Bayes (BN-Expert, BN-Expert-Mono, Naive Bayes, TAN [@friedman1997], BN-Learned học cấu trúc bằng Hill-Climb + BIC, BN-Hybrid có cạnh bắt buộc); 8 mô hình học máy: LR, RF, MLP, XGBoost [@chen2016xgboost], LightGBM [@ke2017lightgbm] trên đặc trưng liên tục, LR-disc và XGBoost-disc trên đúng trạng thái rời rạc của BN (để tách phần mất mát do rời rạc hóa), và XGBoost-Mono có cùng ràng buộc đơn điệu với BN-Expert-Mono. XGBoost được tinh chỉnh bằng Optuna [@akiba2019optuna] (25 trial, chỉ trên train).

**Giao thức.** Stratified 5-fold × 3 seed (15 lần đánh giá). Mọi bước học, kể cả ngưỡng rời rạc hóa và tinh chỉnh, chỉ dùng train của fold. Không resample để giữ xác suất hiệu chỉnh.

**Chỉ số và kiểm định.** ROC-AUC, Log-loss, ECE [@guo2017calibration] (15 bin cùng số mẫu). Khác biệt AUC được kiểm định bằng DeLong [@delong1988] với hiệu chỉnh Holm [@holm1979] và t-test hiệu chỉnh cho fold chồng lấn [@nadeau2003]; chỉ kết luận khi cả hai cùng ủng hộ. Các tiêu chí khác: thiếu thông tin lúc suy luận (che ngẫu nhiên và che có cấu trúc), dữ liệu ít (1–100% train, German Credit), dịch chuyển theo ngành (leave-one-sector-out), nhất quán tri thức (tỷ lệ hồ sơ có đường ICE đi ngược hướng tri thức), ổn định giải thích giữa các fold (Spearman, Jaccard top-3) và chi phí.

## 6. Kết quả

**Bảng 1: Kết quả chính trên Home Credit (5-fold × 3 seed).** Δ che 50%: thay đổi AUC khi che ngẫu nhiên 50% nhóm biến lúc suy luận; 1% dữ liệu: AUC khi chỉ học trên 1% train; Vi phạm: % hồ sơ có ICE ngược tri thức (TB 6 biến); Ổn định: Spearman cục bộ giữa các fold.

| Mô hình | AUC | ECE | Δ che 50% | 1% dữ liệu | Vi phạm | Ổn định |
|---|---|---|---|---|---|---|
| XGBoost | {{num:auc.XGBoost}} | {{num:ece.XGBoost}} | {{num:missing_drop50.XGBoost}} | {{num:lc_auc_1pct.XGBoost}} | {{num:violation.XGBoost}} | {{num:stab_local.XGBoost}} |
| LightGBM | {{num:auc.LightGBM}} | {{num:ece.LightGBM}} | {{num:missing_drop50.LightGBM}} | {{num:lc_auc_1pct.LightGBM}} | {{num:violation.LightGBM}} | {{num:stab_local.LightGBM}} |
| XGBoost-Mono | {{num:auc.XGBoost-Mono}} | {{num:ece.XGBoost-Mono}} | – | – | {{num:violation.XGBoost-Mono}} | {{num:stab_local.XGBoost-Mono}} |
| LR | {{num:auc.LR}} | {{num:ece.LR}} | {{num:missing_drop50.LR}} | {{num:lc_auc_1pct.LR}} | {{num:violation.LR}} | {{num:stab_local.LR}} |
| XGBoost-disc | {{num:auc.XGBoost-disc}} | {{num:ece.XGBoost-disc}} | {{num:missing_drop50.XGBoost-disc}} | {{num:lc_auc_1pct.XGBoost-disc}} | {{num:violation.XGBoost-disc}} | – |
| TAN | {{num:auc.TAN}} | {{num:ece.TAN}} | {{num:missing_drop50.TAN}} | {{num:lc_auc_1pct.TAN}} | {{num:violation.TAN}} | {{num:stab_local.TAN}} |
| Naive Bayes | {{num:auc.Naive Bayes}} | {{num:ece.Naive Bayes}} | {{num:missing_drop50.Naive Bayes}} | {{num:lc_auc_1pct.Naive Bayes}} | {{num:violation.Naive Bayes}} | {{num:stab_local.Naive Bayes}} |
| **BN-Expert-Mono** | **{{num:auc.BN-Expert-Mono}}** | **{{num:ece.BN-Expert-Mono}}** | **{{num:missing_drop50.BN-Expert-Mono}}** | **{{num:lc_auc_1pct.BN-Expert-Mono}}** | **{{num:violation.BN-Expert-Mono}}** | **{{num:stab_local.BN-Expert-Mono}}** |
| BN-Expert | {{num:auc.BN-Expert}} | {{num:ece.BN-Expert}} | {{num:missing_drop50.BN-Expert}} | {{num:lc_auc_1pct.BN-Expert}} | {{num:violation.BN-Expert}} | {{num:stab_local.BN-Expert}} |
| FICO (đề tài cũ) | {{num:auc.FICO}} | {{num:ece.FICO}} | {{num:missing_drop50.FICO}} | {{num:lc_auc_1pct.FICO}} | {{num:violation.FICO}} | {{num:stab_local.FICO}} |

### 6.1. Phân biệt, hiệu chỉnh và kiểm định

Mô hình hộp đen phân biệt tốt nhất (Bảng 1): XGBoost đạt AUC {{num:auc.XGBoost}}, cao hơn BN-Expert-Mono {{num:gap_best_vs_bnmono}} và thắng ở 15/15 cặp fold (DeLong p = {{num:delong_p.XGBoost}}). Để phân tách nguyên nhân, XGBoost-disc dùng đúng đầu vào rời rạc của BN vẫn đạt {{num:auc.XGBoost-disc}}: rời rạc hóa giải thích phần nhỏ hơn của khoảng cách, phần lớn hơn đến từ **cấu trúc thưa** của BN, trong đó nút Vỡ nợ chỉ nhận thông tin trực tiếp từ sáu cha và CPT dạng bảng không học được tương tác nằm ngoài DAG. BN-Expert-Mono hơn luật FICO {{num:gap_bnmono_vs_fico}} AUC và hơn BN-Expert học thuần ở 15/15 fold, nghĩa là ràng buộc tri thức không làm giảm độ chính xác. Về hiệu chỉnh, BN-Expert-Mono (ECE {{num:ece.BN-Expert-Mono}}) gần với các mô hình hộp đen, trong khi TAN và Naive Bayes kém rõ. Với $n$ lớn, mọi khác biệt đều có ý nghĩa thống kê, nên chúng tôi đọc kèm độ lớn hiệu ứng.

### 6.2. Thiếu thông tin lúc suy luận

![AUC khi che ngẫu nhiên một tỷ lệ nhóm biến lúc suy luận (mô hình học trên dữ liệu đầy đủ).](figures/exp_missing.png)

Khi che ngẫu nhiên (Hình 2), họ Bayes suy giảm chậm nhất: ở mức che 50%, AUC của BN-Expert-Mono giảm {{num:missing_drop50.BN-Expert-Mono}}, còn XGBoost giảm {{num:missing_drop50.XGBoost}}. Từ mức che 20%, BN-Expert-Mono vượt XGBoost ({{num:missing_auc20.BN-Expert-Mono}} so với {{num:missing_auc20.XGBoost}}). Lý do là BN lấy tổng chính xác theo phân phối của biến thiếu, còn XGBoost đi theo nhánh mặc định cho giá trị thiếu, nhánh gần như chưa được học vì dữ liệu train đầy đủ. Kết quả trái chiều khi **thiếu có cấu trúc**: nếu mất điểm tín dụng ngoài, biến mạnh nhất, XGBoost tốt hơn ({{num:missing_no_ext_score.XGBoost}} so với {{num:missing_no_ext_score.BN-Expert-Mono}}), vì trong cấu trúc thưa của BN các biến nhân khẩu chỉ đến nút Vỡ nợ qua vài đường gián tiếp. Với khách hàng mới chỉ có nhân khẩu và nghề nghiệp, BN-Expert-Mono ({{num:missing_thin_file.BN-Expert-Mono}}) hơn XGBoost ({{num:missing_thin_file.XGBoost}}) nhưng thua TAN ({{num:missing_thin_file.TAN}}).

### 6.3. Dữ liệu ít

![AUC và ECE theo cỡ tập học trên Home Credit.](figures/exp_learning_curve.png)

Trái với kỳ vọng phổ biến rằng BN phù hợp với dữ liệu ít, BN-Expert cần nhiều dữ liệu (Hình 3): ở 1% train (khoảng 2.460 hồ sơ) nó chỉ đạt {{num:lc_auc_1pct.BN-Expert}}, thấp hơn LR ({{num:lc_auc_1pct.LR}}) và Naive Bayes ({{num:lc_auc_1pct.Naive Bayes}}), vì CPT nút Vỡ nợ có hàng nghìn ô. Ràng buộc đơn điệu giúp rõ rệt ({{num:lc_auc_1pct.BN-Expert-Mono}}), phù hợp với [@altendorf2005]: phép chiếu isotonic gộp các ô kề nhau vi phạm thứ tự, nên ô ít dữ liệu mượn thông tin từ ô bên cạnh. Một bất thường là XGBoost-disc ở 1% chỉ đạt {{num:lc_auc_1pct.XGBoost-disc}}. Chẩn đoán riêng bác bỏ giả thuyết dừng sớm và xác nhận nguyên nhân là `min_child_weight` = {{num:xgbd_mcw_tuned}} tinh chỉnh trên dữ liệu đầy đủ: tham số này là ngưỡng tổng hessian mỗi lá nên không co giãn theo cỡ mẫu, chặn gần hết phép tách. Với `min_child_weight` = 1, AUC đạt {{num:xgbd_auc.disc_1%_mcw1}}, vẫn cao hơn BN; kết luận không đổi.

### 6.4. Dịch chuyển theo ngành

Khi học trên 9 nhóm ngành và kiểm tra trên nhóm còn lại, hầu hết mô hình gần như không đổi (BN-Expert-Mono {{num:sector_dauc_excl.BN-Expert-Mono}}, XGBoost {{num:sector_dauc_excl.XGBoost}} AUC trên các nhóm đang đi làm), vì ngành tác động trực tiếp yếu tới vỡ nợ. Ngoại lệ là nhóm "không đi làm": BN-Expert-Mono giảm {{num:sector_dauc_notworking.BN-Expert-Mono}} AUC, trong khi XGBoost chỉ giảm {{num:sector_dauc_notworking.XGBoost}}. Khi nhóm này bị loại khỏi train, trạng thái thâm niên `not_working` (một cha của Vỡ nợ) chưa từng xuất hiện; CPT dạng bảng lùi về tỷ lệ nền và bỏ qua thông tin từ các cha khác. Naive Bayes giữ AUC nhưng mất hiệu chỉnh nghiêm trọng (sai lệch $|\bar p - \bar y|$ = {{num:sector_citl.Naive Bayes}} so với {{num:sector_citl.BN-Expert-Mono}} của BN-Expert-Mono).

### 6.5. Nhất quán tri thức và ổn định giải thích

![Tỷ lệ hồ sơ có dự báo đi ngược hướng tri thức chuyên gia khi thay đổi từng biến (ICE).](figures/exp_consistency.png)

Trong các mô hình học từ dữ liệu, BN-Expert-Mono có tỷ lệ vi phạm hướng tri thức thấp nhất (Hình 4; {{num:violation.BN-Expert-Mono}} so với XGBoost {{num:violation.XGBoost}}, LR {{num:violation.LR}}, XGBoost-Mono {{num:violation.XGBoost-Mono}}). Con số này cần được đọc đúng: 0% ở DSTI và lịch sử tín dụng là do thiết kế; LTI và số lần tra cứu không có tác động trong BN do d-separation; vi phạm còn lại tập trung ở thâm niên ({{num:violation_feat.BN-Expert-Mono.years_employed}} hồ sơ), biến chưa được ràng buộc. Đáng chú ý, chính dữ liệu chứa quan hệ ngược tri thức: ngay cả LR vi phạm ở {{num:violation_feat.LR.income}} hồ sơ với thu nhập, dấu hiệu của thiên lệch chọn mẫu. Về ổn định giải thích, BN-Expert-Mono ({{num:stab_local.BN-Expert-Mono}}) ổn định hơn boosting (XGBoost {{num:stab_local.XGBoost}}, LightGBM {{num:stab_local.LightGBM}}) nhưng kém các mô hình cộng tính như Naive Bayes và LR. Thứ hạng độ quan trọng toàn cục giữa BN-Expert-Mono và SHAP của XGBoost [@lundberg2020] chỉ tương quan $\rho$ = {{num:importance_rho_bnmono_xgb}}: hai mô hình giải thích cùng dữ liệu theo cấu trúc nhân quả và theo tương quan.

### 6.6. Chi phí

**Bảng 2: Chi phí tính toán (trung bình trên các fold, khoảng 246 nghìn hồ sơ học, CPU 16 luồng).**

| Mô hình | Học (s) | Suy luận / 10k (s) | Số tham số | Kích thước (KB) |
|---|---|---|---|---|
| BN-Expert-Mono | {{num:cost_fit_s.BN-Expert-Mono}} | {{num:cost_pred_s.BN-Expert-Mono}} | {{num:cost_params.BN-Expert-Mono}} | {{num:cost_kb.BN-Expert-Mono}} |
| LR | {{num:cost_fit_s.LR}} | {{num:cost_pred_s.LR}} | {{num:cost_params.LR}} | {{num:cost_kb.LR}} |
| LightGBM | {{num:cost_fit_s.LightGBM}} | {{num:cost_pred_s.LightGBM}} | {{num:cost_params.LightGBM}} | {{num:cost_kb.LightGBM}} |
| XGBoost | {{num:cost_fit_s.XGBoost}} | {{num:cost_pred_s.XGBoost}} | {{num:cost_params.XGBoost}} | {{num:cost_kb.XGBoost}} |
| RF | {{num:cost_fit_s.RF}} | {{num:cost_pred_s.RF}} | {{num:cost_params.RF}} | {{num:cost_kb.RF}} |

BN-Expert-Mono học trong vài giây (phần lớn là bước chiếu đơn điệu), suy luận nhanh tương đương các mô hình khác, và nhỏ hơn XGBoost và RF một đến hai bậc độ lớn. Mô hình được lưu dưới dạng JSON nên chạy được trên máy chủ miễn phí mà không cần dữ liệu gốc.

### 6.7. Độ nhạy của tham số giả định λ

Calibrated noisy-OR không hoàn toàn trung lập: AUC giảm từ {{num:lambda_auc_0}} ($\lambda$ = 0) xuống {{num:lambda_auc_03}} ($\lambda$ = 0,3) và {{num:lambda_auc_05}} ($\lambda$ = 0,5) do phải cắt $p_0$ ở các ô có $P_{data} < \lambda\pi$. Với $\lambda$ = 0,3, what-if mất việc làm giảm trung bình {{num:whatif_job}} điểm, biến cố sức khỏe {{num:whatif_health}} điểm ở người đang đi làm. Vì độ lớn này phụ thuộc trực tiếp vào một tham số chưa được kiểm chứng, demo chỉ diễn giải kết quả what-if theo hướng và thứ tự, không theo giá trị tuyệt đối.

### 6.8. Độ trung thành của lời khuyên LLM

**Bảng 3: Lời khuyên trên 50 hồ sơ (Groq, gói miễn phí).** Trung thành: tỷ lệ đạt cả ba tiêu chí tự động; Số tự tính: số lời khuyên chứa con số không có trong dữ kiện; chấm tay theo rubric 1–5 ({{num:rating_n_rows_used}} dòng).

| Nguồn | Trung thành | Số tự tính | Đúng dữ kiện | Dễ hiểu | Hữu ích |
|---|---|---|---|---|---|
| template | {{num:llm_faithful.template}} | {{num:llm_n_bad_numbers.template}}/50 | {{num:rating_dung.template}} | {{num:rating_de_hieu.template}} | {{num:rating_huu_ich.template}} |
| qwen3.8-27b | {{num:llm_faithful.groq:qwen3.8-27b}} | {{num:llm_n_bad_numbers.groq:qwen3.8-27b}}/50 | {{num:rating_dung.groq:qwen3.8-27b}} | {{num:rating_de_hieu.groq:qwen3.8-27b}} | {{num:rating_huu_ich.groq:qwen3.8-27b}} |
| gpt-oss-120b | {{num:llm_faithful.groq:gpt-oss-120b}} | {{num:llm_n_bad_numbers.groq:gpt-oss-120b}}/50 | {{num:rating_dung.groq:gpt-oss-120b}} | {{num:rating_de_hieu.groq:gpt-oss-120b}} | {{num:rating_huu_ich.groq:gpt-oss-120b}} |
| đối chứng âm | {{num:llm_faithful.template_corrupted}} | {{num:llm_n_bad_numbers.template_corrupted}}/50 | – | – | – |

Đối chứng âm (lời khuyên bị cố ý sửa số và đảo hướng) chỉ đạt {{num:llm_faithful.template_corrupted}}, xác nhận bộ kiểm tra bắt được lỗi. Mô hình lớn hơn không trung thành hơn: gpt-oss-120b tự cộng trừ điểm ở {{num:llm_n_bad_numbers.groq:gpt-oss-120b}}/50 lời khuyên dù prompt cấm, còn qwen3.8-27b không có trường hợp nào. Chấm tay khớp thứ tự với kiểm tra tự động và phát hiện thêm lỗi ngữ nghĩa mà bộ tự động không bắt được (gắn sai đơn vị, bỏ sót việc mục tiêu không khả thi). Template đúng nhưng khô cứng; qwen3.8-27b dễ hiểu và hữu ích nhất, nên được chọn làm mặc định, có bộ kiểm tra đứng sau. Độ đồng thuận giữa người chấm (Krippendorff α [@krippendorff2004] cho "đúng dữ kiện") dao động từ {{num:rating_alpha.Khoi–Nam.dung}} đến {{num:rating_alpha.Nam–Phúc.dung}} tùy cặp, nên chấm tay chỉ dùng để xác nhận thứ tự.

## 7. Thảo luận

**Khi nào dùng BN, khi nào dùng ML hộp đen?** Bảng 4 tổng hợp chín tiêu chí. Kết quả không ủng hộ việc thay thế mô hình này bằng mô hình kia. Nếu mục tiêu chỉ là xếp hạng rủi ro trên dữ liệu đầy đủ, boosting là lựa chọn tốt hơn. Nếu mục tiêu là tư vấn (giải thích, what-if, tìm điều kiện cần), BN-Expert-Mono có những đặc tính mà mô hình hộp đen không có. Một kiến trúc thực tế là dùng ML để sàng lọc và BN để giải thích và tư vấn, kèm kiểm tra nhất quán giữa hai mô hình.

**Bảng 4: Tổng hợp chín tiêu chí.**

| Tiêu chí | Tốt hơn |
|---|---|
| Phân biệt (AUC) | ML hộp đen |
| Hiệu chỉnh | ML ≈ BN-Expert-Mono |
| Thiếu thông tin ngẫu nhiên | **Họ Bayes** |
| Thiếu biến mạnh nhất | ML, TAN |
| Dữ liệu ít | LR, Naive Bayes |
| Dịch chuyển theo ngành | Ngang nhau; BN thua ở trạng thái chưa gặp |
| Nhất quán tri thức | **BN-Expert-Mono** |
| Ổn định giải thích | NB, LR > **BN** > boosting |
| Chi phí | **BN**, LR |
| Suy luận ngược, what-if | **Chỉ BN** |

**Tri thức và dữ liệu mâu thuẫn.** Dữ liệu tín dụng chỉ gồm các khoản vay đã được duyệt, nên quan hệ quan sát được có thể ngược với quan hệ nhân quả (DSTI, thu nhập). Mô hình học thuần, kể cả LR, hấp thụ các quan hệ này. Đưa tri thức vào cấu trúc và ràng buộc chặn được chúng mà không làm giảm AUC, đây là lập luận chính cho cách tiếp cận dựa trên tri thức trong bài toán tư vấn.

**Trả lời các câu hỏi nghiên cứu.** RQ1: calibrated noisy-OR cho phép thêm lớp tri thức với chi phí AUC nhỏ và đo được (mục 6.7). RQ2: BN đánh đổi độ phân biệt và khả năng học từ dữ liệu ít để có khả năng chịu thiếu thông tin ngẫu nhiên, nhất quán tri thức và suy luận nhân quả. RQ3: tách tính toán khỏi diễn đạt cùng kiểm tra tự động giữ được độ trung thành cao, nhưng phụ thuộc mạnh vào mô hình LLM cụ thể.

## 8. Kết luận

Chúng tôi xây dựng và đánh giá một Mạng Bayes hai lớp cho dự báo khả năng tài chính cá nhân theo ngành nghề, kết hợp tham số học từ 307.511 hồ sơ với tri thức vĩ mô Việt Nam, ràng buộc đơn điệu chuyên gia, suy luận ngược có chi phí và LLM diễn giải có kiểm soát. So với mô hình hộp đen, BN-Expert-Mono kém về phân biệt nhưng vượt trội ở các tiêu chí quan trọng cho tư vấn. So với hệ luật FICO của đề tài trước, mô hình chính xác hơn, hiệu chỉnh tốt hơn và trả lời được các câu hỏi what-if và suy luận ngược. Mã nguồn, cấu hình, kết quả thô và demo trực tuyến được công bố kèm bài.

## Limitations

(1) Home Credit không phải dữ liệu Việt Nam và không công bố tiền tệ; quy đổi VND sang trạng thái BN trong demo là giả định, và tri thức vĩ mô Việt Nam chỉ tác động qua what-if. (2) Các tham số lớp tri thức ($\lambda$, hệ số noisy-OR, hệ số thâm niên, chi phí đòn bẩy) chưa được kiểm chứng bằng dữ liệu biến cố thật. (3) CPT dạng bảng cần nhiều dữ liệu và không ngoại suy sang trạng thái cha chưa gặp; cấu trúc thưa thua khi thiếu biến mạnh nhất. Hướng khắc phục là CPT tham số hóa (noisy-OR, logistic) cho nút nhiều cha. (4) Ràng buộc đơn điệu mới áp cho hai biến; thâm niên vẫn còn vi phạm. (5) Bộ kiểm tra hướng tác động của LLM là heuristic; chỉ thử hai LLM trên một nhà cung cấp, và chấm tay có ít người với độ đồng thuận không đều.

## Ethics Statement

Mô hình không dùng giới tính và tình trạng hôn nhân, nhưng ngành, nghề và vùng có thể tương quan với các thuộc tính nhạy cảm; chúng tôi chưa đo các chỉ số công bằng như demographic parity hay equalized odds. Điểm 300–850 là điểm minh họa, chưa hiệu chuẩn cho thị trường Việt Nam, và không được dùng để ra quyết định cấp tín dụng. Khi dùng LLM, dữ kiện của hồ sơ (không gồm tên hay định danh) được gửi tới nhà cung cấp bên ngoài và lưu đệm trên máy chủ demo; khóa API chỉ nằm trong biến môi trường hoặc kho bí mật của máy chủ.
