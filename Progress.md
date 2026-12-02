# Progress

> File trạng thái cho mỗi phiên mới. Claude tự cập nhật trước mỗi commit (quy tắc trong CLAUDE.md). Chi tiết việc: `docs/TASKS.md`.
> Bàn giao nhóm: `docs/HANDOFF.md`. Tài liệu hiểu dự án: `docs/guide/`. Kết quả: `reports/results_summary.md`.

## Hiện tại (cập nhật 02/12/2026 – ngày nộp)
- **Giai đoạn:** G3 ✅, G4 ✅, G5: LLM/demo/báo cáo ✅ gần đủ; còn chấm lại của Khôi, deploy, slide.
- **Chạy được:** `python -m src.cli data|eda|knowledge|dag|train|tune|eval|llm|rating|report|app`; `pytest` **34 test pass** (02/12).
- **Việc của Khôi làm thay (02/12):** QA #1–6 kiểm lại bằng AppTest ok; F(a) Groq qwen thật 3/3 trung thành; #7 đóng (không tái hiện được); slide 9–15 + 4 câu phản biện thực nghiệm: `docs/handoff/khoi_slides_9_15.md` (Phúc ghép).
- **Repo (02/12):** đã merge ff `origin/Nam-onMac` (Nam 01/12: sửa 9 câu Ch.4, chấm lại LLM 15–29, QA F(b)+thời gian); 33 test pass. Trước đó (30/11) merge ff `origin/Nam` (gộp sẵn Khôi + Phúc: hồ sơ mẫu, Ch.5, ảnh demo, chấm LLM, câu phản biện, nháp slide, thảo luận Ch.4) vào `main`.
- **Chấm tay LLM:** `python -m src.cli rating` (`src/llm/ratings.py`) → `experiments/llm_rating/` → Bảng 11/11b/11c, Ch.4.11. Đúng dữ kiện (01/12, sau khi Nam chấm lại 15–29, 0 dòng bị cờ): template 4,80 · qwen3.8-27b 4,71 · gpt-oss-120b 2,59. α "đúng dữ kiện": Nam–Phúc 0,95; cặp có Khôi 0,13–0,16.
- **Demo sửa theo QA Khôi:** bộ đếm "Số ô để Không rõ x/16" (theo ô nhập; số nút BN ở help); "Tình trạng việc làm" ra ngoài form → Không đi làm khóa ngay Ngành/Thâm niên/Mất việc; chú thích ô "?" chỉ áp dụng khi bấm Tính điểm. Kiểm bằng AppTest.
- **Gemini:** model `gemini-3.5-flash-lite` (theo Phúc; Mạnh chưa kiểm – `.env` chưa có key), bỏ phần `thought` ở `client.py`.
- **Hướng dẫn demo:** `docs/guide/09_huong_dan_demo.md` – chuẩn bị, giao diện, kịch bản chính 6 cảnh (hồ sơ "Nhân viên bán hàng trẻ": 573/Kém) + 6 kịch bản phụ, số mong đợi lấy từ AppTest 30/11; chạy lại nếu `models/` đổi.
- **Yêu cầu Khôi sửa gấp:** `docs/handoff/khoi_fix_request.md` (chấm lại 15–29, lỗi #7, test mục F, 9 câu cần sửa ở Ch.4, slide 9–15, câu phản biện).

## Quyết định đã chốt
| Ngày | Quyết định | Lý do |
|---|---|---|
| 22/11 | Home Credit chính, German Credit phụ (thí nghiệm dữ liệu ít) | German: `job` V≈0, không có thu nhập |
| 22/11 | Ngành 10 nhóm ISIC, nghề 5 nhóm ISCO-08; không dùng giới tính/hôn nhân | Chuẩn có nguồn; thuộc tính nhạy cảm |
| 22/11 | Thu nhập, ext_score: ngũ phân vị (fit train); còn lại ngưỡng nghiệp vụ | Không rõ đơn vị tiền tệ |
| 22/11 | BN-Expert 2 lớp, calibrated noisy-OR λ=0.3 (giả định); BN-Expert-Mono là mô hình chính | Nhóm chấp nhận; Mono tốt hơn & nhất quán tri thức |
| 22/11 | CPT: m-estimate (prior biên), m=10; suy luận chính xác theo lô tự cài (khớp pgmpy 1e-8) | BDeu cho 0.5 ở ô chưa gặp; VE quá chậm |
| 22/11 | Counterfactual do() trên 7 đòn bẩy (+2 dài hạn) | Thu nhập/chi tiêu không đủ đạt mục tiêu |
| 22/11 | ML dùng cùng 13 nhóm biến (cont + disc); không resample; XGBoost tinh chỉnh Optuna 25 trial trên train fold 0 | Công bằng thông tin, không rò rỉ |
| 22/11 | Thêm XGBoost-Mono (cùng ràng buộc như BN-Mono) | So sánh công bằng về nhúng tri thức |
| 22/11 | Giải thích BN/FICO = đóng góp **so với mức phổ biến** (baseline biên), không dùng "che bằng chứng" | Che bằng chứng cho kết quả khó hiểu ("lịch sử kém giúp tăng điểm") |
| 22/11 | Thí nghiệm 7 bỏ biến tuổi; thêm cột "biến phẳng" | Tri thức về tuổi mâu thuẫn; 0% vi phạm ở biến không tác động là vô nghĩa |
| 22/11 | Báo cáo: chương ở `reports/chapters/`, số chỉ qua `{{num:…}}` từ `key_numbers.json` | Thành viên dùng AI khác nhau → không gõ số tay |
| 27/11 | Groq mặc định `qwen/qwen3.8-27b` (reasoning none), so sánh `gpt-oss-120b`; retry 429. Không chạy lại `cli llm` | faithful 94% vs 72%; giữ nguyên file chấm tay đang gửi nhóm |
| 27/11 | Ngưỡng lạm phát giữ 4% (ngưỡng rời rạc hóa, bỏ chữ "mục tiêu"); nguồn nợ trỏ văn bản gốc | Đổi 4,5% chỉ chuyển năm 2014 nhưng phải chạy lại mọi thực nghiệm trước buổi duyệt 29/11 |
| 27/11 | XGBoost-disc @1%: bảng learning curve chính thức giữ nguyên, thêm bảng 5b chẩn đoán | Minh bạch; mốc sửa (mcw=1) vẫn > BN-Expert nên kết luận không đổi |
| 24/11 | Faithfulness bỏ qua số thứ tự "kế hoạch N" (áp dụng mọi nguồn, có test) | Bắt nhầm nhãn là số bịa; chỉ đổi 70%→72% cho gpt-oss |
| 30/11 | Chấm tay: TB theo mục rồi theo nguồn; luật cờ cố định (khối ≥10 hồ sơ riêng mà mọi nguồn/tiêu chí không đổi) loại khỏi bảng chính nhưng vẫn công bố (Bảng 11c) | Không loại tay theo người; minh bạch, tự hết cờ khi chấm lại |
| 22/11 | Phân công: Mạnh làm toàn bộ code/số liệu; Nam/Khôi/Phúc việc không sinh code | Tránh lệch |

## Kết quả đã có (chính thức, 5-fold × 3 seed; chi tiết `reports/results_summary.md`)
- AUC: XGBoost 0.740 > LightGBM 0.739 > … > TAN 0.727 > **BN-Expert-Mono 0.715** > BN-Expert 0.711 > FICO 0.692. Mọi khác biệt có ý nghĩa (DeLong+Holm, Nadeau–Bengio). Mono > Expert 15/15 fold. ECE Mono 0.0047 (XGBoost 0.0031).
- Thiếu thông tin (MCAR 50%): Bayes giảm ít nhất (Mono −0.049 vs XGBoost −0.119); từ 20% che Mono > XGBoost. NHƯNG thiếu ext_score: XGBoost > Mono (cấu trúc thưa).
- Dữ liệu ít: BN-Expert yếu (1%: 0.615; Mono 0.661; LR 0.715); German: BN-Expert kém nhất, NB ≈ LR. XGBoost-disc 1% AUC≈0.5 **do `min_child_weight`≈37 tinh chỉnh trên dữ liệu đầy đủ** (≈500 hồ sơ/lá → 5 trạng thái ext_score không tách được); early stopping bị bác bỏ; mcw=1 → 0.702 (`reports/results/xgb_disc_diag.md`).
- Ngành mới: ~0 với mọi mô hình trừ BN-Expert ở nhóm not_working (−0.17: trạng thái cha chưa gặp → CPT về tỷ lệ nền); NB/TAN mất hiệu chỉnh.
- Nhất quán tri thức: Mono vi phạm TB 11.3% (thấp nhất trong mô hình học; chỉ ở thâm niên 67.5%; LTI/tra cứu phẳng) vs XGBoost 53.9%, LR 32.2%.
- Ổn định giải thích: NB 0.987, LR 0.978 > Mono 0.943 > XGBoost 0.888, LightGBM 0.864.
- λ: AUC 0.7168 (λ=0) → 0.7146 (0.3) → 0.7105 (0.5) do cắt p0 – **không hoàn toàn trung lập**; what-if λ=0.3: mất việc −72, sức khỏe −48 điểm.
- LLM (50 hồ sơ, `reports/results/llm.md`): template 100%, đối chứng âm 0%; **qwen3.8-27b 94%**, **gpt-oss-120b 72%** (12/50 lời khuyên tự tính số, dù prompt cấm). Latency bị nhiễu do chờ 429.

## Vấn đề tồn đọng
- **Chấm LLM Khôi 15–29** điền đồng loạt (4/4/4 · 4/5/5 · 4/4/4 cho cả 15 hồ sơ, 0 ghi chú, 6 lần cho ≥4 dù có số bịa) → luật cờ loại 45 dòng khỏi bảng chính. ✅ Nam chấm lại 01/12 (lần cũ trong git history), bảng 11 đã cập nhật. Template 4,80 (không phải 5) vì Nam trừ điểm câu "điểm có thể giảm còn N (0 điểm)" ở 10 hồ sơ – lỗi văn mẫu khi thay đổi = 0. 02/12 đã sửa văn mẫu cho demo (`prompt.py`, có test); file chấm/Bảng 10–11 giữ bản cũ (không chạy lại `cli llm`).
- Thu nhập theo ngành VN (GSO Biểu 3.4) chưa ánh xạ A–U → 10 nhóm – COULD, ghi ở Ch.2.4.
- Demo chưa deploy (cần tài khoản – Phúc); Ch.5.4 đã sửa thành "chuẩn bị triển khai", còn chờ link.

## Tiếp theo (02/12 – ngày nộp)
1. ✅ Deploy: https://congnghetrithuccs230711ch-qqbq3en2jbwbtqmn8q54nj.streamlit.app/ (tự cập nhật theo `main`); link đã vào Ch.5.4 + hướng dẫn demo. Repo đổi tên `HiimDManh/cong_nghe_tri_thuc_CS2307.11.CH` (public).
2. Slide `docs/Project6_MangBayes_19Slides_Nhom_V4.pptx` (ignored): Mạnh rà 02/12 – số khớp Bảng 1–9; cần sửa slide 17 (Bảng 11 cũ) và nhãn '3/13 ô' ở slide 16.
3. Bài báo ACL (~8–9 trang, từ `acl_body.md`: RQ1–3, related work, phương pháp có công thức, 4 bảng, 4 hình, Limitations/Ethics, BibTeX `reports/acl/references.bib`): `reports/acl/` (main.tex + acl.sty + figures + latexmkrc) → tải lên Overleaf, Compiler = XeLaTeX; **chưa biên dịch thử trên máy** (không có LaTeX) – kiểm lỗi trên Overleaf.
4. Tập dượt demo theo `docs/guide/09_huong_dan_demo.md`; nộp báo cáo `reports/report.md`.
5. Hạn chế còn lại (ghi khi bị hỏi): Khôi vẫn lệch ở hồ sơ chung 46/48/49 (α Khôi–Nam 0,13) – không chấm thay; Gemini chưa kiểm (không có key).

## Nhật ký
- 22/11 – G1 khởi tạo (`9d038ab`, `fc70414`, `d69f56a`); G2 tri thức & dữ liệu, DAG (`3c08196`).
- 22/11 – G3-BN: core/expert/mono/backward/variants, models/*.json, phân công lại (`74a2e44`).
- 22/11 – G4: CV, 15 mô hình, 9 thí nghiệm + λ + German (~100 phút CPU); G5: LLM, demo Streamlit, khung báo cáo, tài liệu `docs/guide/`, bàn giao `docs/HANDOFF.md`.
- 24/11 – Rà soát đầu ngày: test 32/32 pass, repo đã push, chưa có đầu vào từ nhóm; nhắc Phúc key hôm nay.
- 24/11 – LLM thật Groq (gpt-oss-120b 72%, qwen3.8-27b 94% faithful), retry 429, sửa bắt nhầm "kế hoạch N", cập nhật Ch.4/6.
- 24/11 – Rà soát TASKS.md: tick key Groq, báo cáo [~], thêm việc Mạnh (XGBoost-disc, gửi/tổng hợp chấm tay, chọn model demo).
- 27/11 – Rà soát: fetch remote (không có gì mới), test 32/32 pass, không có đầu vào nào từ nhóm; Nam trễ đối chiếu nguồn; việc XGBoost-disc @1% vẫn chưa làm.
- 27/11 – Merge branch `Nam`; cập nhật nguồn nợ theo bản gốc; chốt ngưỡng lạm phát 4%; LLM mặc định qwen3.8-27b; chẩn đoán XGBoost-disc (min_child_weight, không phải early stopping) → bảng 5b, Ch.4.5; push.
- 30/11 – Rà 3 nhánh nhóm (Nam gộp sẵn Khôi + Phúc); kiểm hồ sơ mẫu, file chấm, số trong câu phản biện, tái hiện lỗi QA bằng AppTest; ghép báo cáo trên nhánh Nam ổn.
- 30/11 – Merge `origin/Nam` (ff); `cli rating` + Bảng 11, Ch.4.11; sửa demo theo QA Khôi #1–6; Gemini model + lọc thought; sửa Ch.5 (13+6 nút, 5.4, dẫn Bảng 11); `khoi_qa_bugs.csv` UTF-8 + cột xử lý; `khoi_fix_request.md`; 33 test pass.
- 30/11 – Viết `docs/guide/09_huong_dan_demo.md` (kết quả mong đợi đo bằng AppTest), DEPLOY dùng `LLM_PROVIDER=groq`, cập nhật 06_llm_demo (Gemini, 54 hồ sơ).
- 01/12 – Nhánh `Nam-onMac`: sửa 9 câu thảo luận Ch.4 theo `khoi_fix_request.md` §4 (đã đối chiếu Bảng 1, Bảng 6, `configs/backward.yaml`); tạo `docs/handoff/khoi_rerating_worksheet.csv` (số không có trong facts ở 15 dòng, chỉ để Khôi tham khảo, KHÔNG phải điểm chấm); AppTest F(b)+thời gian vào checklist. Còn chờ Khôi: chấm lại LLM 15–29 (tự đọc), lỗi QA #7, F(a).
- 01/12 – Nam chấm lại LLM 15–29 (45 dòng, có ghi chú) → `cli rating` + `eval tables` + `report`; sửa đoạn 'Chất lượng chấm' Ch.4.11. Số bảng 11 đổi so với bản 30/11.
- 02/12 – Rà nhánh: chỉ `Nam-onMac` có mới (4 commit 01/12); kiểm số bảng 11 + ghi chú template; merge ff vào `main`, 33 test pass.
- 02/12 – Làm thay Khôi: AppTest QA #1–6, F(a) Groq thật, đóng #7, slide 9–15 + câu phản biện; sửa văn mẫu what-if = 0 điểm (+test, 34 pass); push `main`.
- 02/12 – Điền link deploy (Ch.5.4, hướng dẫn demo), ghép lại report; rà slide V4 đối chiếu Bảng 1–11.
- 02/12 – Bản báo cáo template ACL: `src/evaluation/report_acl.py` (pandoc, bảng → table*/p{}, hình, tóm tắt từ key_numbers), `cli report_acl`; tick TASKS.
- 02/12 – ACL: viết bản rút gọn `reports/chapters/acl_body.md` (giữ 9 tiêu chí, suy luận ngược, LLM, hạn chế; bỏ bảng phụ, ảnh demo); sửa tràn sơ đồ verbatim.
- 02/12 – ACL viết lại dạng bài báo (bản 5 trang quá sơ sài); thêm khóa `cost_*` vào key_numbers (tables.py); trích dẫn natbib.
- 02/12 – ACL: tách công thức noisy-OR, do() thành nhiều dòng để không tràn cột.
