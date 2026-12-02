# 9. Hướng dẫn thực hiện demo (user guide + kịch bản trình bày)

> Dành cho người **thao tác** và người **thuyết minh** demo trong buổi báo cáo 02/12/2026.
> Mọi con số "kết quả mong đợi" dưới đây lấy từ lần chạy thật app trên `main` ngày 30/11/2026, với mô hình
> `BN-Expert-Mono` và nguồn lời khuyên `template`. Nếu mô hình trong `models/` được huấn luyện lại thì số sẽ đổi. Khi
> đó Mạnh sẽ chạy lại và cập nhật file này.
> Kiến thức nền về LLM và demo: `06_llm_demo.md`. Triển khai: `docs/DEPLOY.md`.

---

## 1. Chuẩn bị

### 1.1. Trước buổi báo cáo một ngày
- [ ] Mở link demo trên Streamlit Cloud <https://congnghetrithuccs230711ch-qqbq3en2jbwbtqmn8q54nj.streamlit.app/> và nạp thử
      hồ sơ "Nhân viên bán hàng trẻ (TP.HCM)". Kết quả phải là **573 điểm**, mức **Kém**.
- [ ] Trên Streamlit Cloud, mục *Secrets* có `GROQ_API_KEY`, và `LLM_PROVIDER = "groq"`. Nhóm **không** dùng Gemini
      khi demo, vì model Gemini mới chưa được nhóm tự kiểm.
- [ ] Máy dự phòng chạy được bản local (mục 1.3).
- [ ] Mở sẵn 6 ảnh dự phòng `reports/figures/demo_01..06_*.png` (phương án cuối nếu mất mạng và máy hỏng).
- [ ] Tập trọn kịch bản chính (mục 3) ít nhất một lần, bấm giờ. Mục tiêu 8–10 phút.

### 1.2. Trước khi lên trình bày 15 phút
1. Mở link demo. App trên Streamlit Cloud **ngủ** khi lâu không có người dùng. Nếu thấy nút *"Yes, get this app
   back up!"* thì bấm và chờ app khởi động lại (có thể mất vài phút).
2. Ở thanh bên trái, chọn **Mô hình BN = BN-Expert-Mono** và **Nguồn lời khuyên = template**. Chỉ chuyển sang
   `groq` ở Cảnh 5.
3. Trình duyệt: zoom 80–90% để thấy đủ 3 cột biểu mẫu; tắt thông báo hệ điều hành và chat; đóng tab không liên quan.
4. **Không** mở `.env`, trang Secrets hay trang API key trên màn hình chiếu.
5. Nạp sẵn hồ sơ "Nhân viên bán hàng trẻ (TP.HCM)" để mở đầu.

### 1.3. Chạy bản local (dự phòng, hoặc khi chưa deploy)
```powershell
cd <thư mục repo>
.venv\Scripts\python -m src.cli app      # mở http://localhost:8501
```
- Key đặt trong `.env` (xem `.env.example`). Không có key thì app vẫn chạy với lời khuyên `template`.
- Lần mở đầu tiên mất khoảng 5 giây để nạp mô hình. Sau đó mỗi lần đổi hồ sơ khoảng 1–2 giây (đo trên máy local
  30/11).
- Bản local **không cần** dữ liệu Home Credit. Mọi mô hình đã nằm trong `models/*.json`.

---

## 2. Làm quen giao diện

### 2.1. Thanh bên (sidebar)
| Mục | Dùng để |
|---|---|
| **Mô hình BN** | `BN-Expert-Mono` là mô hình chính, có ràng buộc đơn điệu. `BN-Expert` không có ràng buộc; chỉ dùng ở kịch bản B2 |
| **Nguồn lời khuyên (LLM)** | `template` là lời khuyên sinh từ dữ kiện, luôn chạy được. `groq` là LLM thật, cần mạng và key |
| **Nạp hồ sơ mẫu** | 54 hồ sơ có sẵn (`data/samples/profiles.csv`). "(tự nhập)" để điền tay |

### 2.2. Biểu mẫu nhập liệu
- **Tình trạng việc làm** nằm phía trên biểu mẫu và **áp dụng ngay**. Chọn "Không đi làm" thì ô Ngành và Thâm niên
  khóa lại, và ô "Mất việc" ở tab What-if cũng khóa.
- Biểu mẫu có 3 cột: Nghề nghiệp, Thu nhập & gia đình, Khoản vay & tín dụng. Tiền nhập theo **triệu đồng/tháng**.
- Mọi ô đều có thể để **Không rõ**: ô chọn thì chọn "— Không rõ —", ô số thì tick ô **?** bên phải.
- ⚠️ **Mọi thay đổi trong biểu mẫu, kể cả tick ô ?, chỉ có hiệu lực sau khi bấm "Tính điểm".** Khi đó ô số mới
  bị khóa. Đây là thiết kế của Streamlit, không phải lỗi.
- Expander **"Trạng thái BN sau quy đổi"** cho thấy VND được quy về trạng thái của Mạng Bayes như thế nào. Mở ra
  khi hội đồng hỏi "nhập 9 triệu thì mô hình hiểu là gì".
  - DSTI = trả góp / thu nhập cá nhân.
  - LTI = dư nợ / (12 × thu nhập cá nhân).
  - Thu nhập = thu nhập hộ / số người, so với ngũ phân vị GSO 2024.

### 2.3. Sáu tab kết quả
Các tab tự cập nhật theo hồ sơ hiện tại, không cần bấm lại "Tính điểm".

| Tab | Nội dung | Thông điệp |
|---|---|---|
| 1. Kết quả | Điểm 300–850, mức rủi ro, P(vỡ nợ), số ô Không rõ; bảng so sánh BN, FICO, XGBoost; biểu đồ yếu tố | BN cho xác suất kèm giải thích |
| 2. Đồ thị nhân quả | DAG 20 nút (xanh: dữ liệu, cam: tri thức, hồng: Vỡ nợ); viền đậm là nút có bằng chứng | Ngành → Thu nhập → Biến cố → Vỡ nợ |
| 3. Suy luận ngược | Thanh trượt điểm mục tiêu → phương án rẻ nhất (do()); bảng "Điều kiện cần" | Cần thay đổi gì để đạt mục tiêu |
| 4. What-if biến cố | Mất việc, sức khỏe, lạm phát, suy thoái, chi phí sinh hoạt → điểm mới | Tri thức vĩ mô Việt Nam ở lớp chuyên gia |
| 5. Lời khuyên (LLM) | Nút "Tạo lời khuyên" → 4 mục; nhãn ✅/⚠️; dữ kiện JSON | LLM chỉ diễn đạt, không tự tính |
| 6. Tri thức & CPT | Chọn nút → nguồn CPT, bảng CPT; bảng lý do từng cạnh; khác biệt so với FICO | Tri thức truy vết được nguồn |

### 2.4. Chú giải chỉ số và ký hiệu

**Thang điểm BN: 300–850**, cùng khoảng với FICO. Điểm được quy đổi từ P(vỡ nợ) do Mạng Bayes tính:

> Điểm = 400 + 75,6 × ln((1 − p) / p), cắt về khoảng [300, 850] (`configs/bn_expert_cpt.yaml`, mục `scoring`).

- Có hai điểm neo: p = 50% ↔ 400 điểm, p = 0,5% ↔ 800 điểm.
- Cứ thêm khoảng **52 điểm** thì tỷ lệ "trả được / vỡ nợ" (odds) tốt gấp đôi. Chỉ số này gọi là PDO.
- Điểm cao nghĩa là rủi ro thấp. Đây là điểm **minh họa**, không phải điểm tín dụng chính thức.

| Mức rủi ro | Điểm | P(vỡ nợ) tương ứng |
|---|---|---|
| Rất tốt | ≥ 740 | ≤ 1,1% |
| Tốt | 670–739 | ≈ 1,1–2,7% |
| Trung bình | 580–669 | ≈ 2,7–8,5% |
| Kém | 500–579 | ≈ 8,5–21% |
| Rất kém | 300–499 | > 21% |

Mốc tham khảo: 850 ↔ 0,26%, 400 ↔ 50%, 300 ↔ 79%. Tỷ lệ vỡ nợ chung của quần thể Home Credit khoảng 7,9%.

**Tab Kết quả**
| Chỉ số | Ý nghĩa |
|---|---|
| Điểm BN-Expert-Mono | Điểm 300–850 của Mạng Bayes với hồ sơ đang nhập |
| Mức rủi ro | Nhãn theo bảng trên |
| Xác suất vỡ nợ | P(vỡ nợ \| hồ sơ): xác suất hồ sơ này không trả được nợ, theo mô hình |
| Số ô để Không rõ x/16 | Số ô nhập đang để trống. Rê chuột vào dấu ? để xem số nút BN tương ứng thiếu bằng chứng (x/13). Khi "Không đi làm" thì tổng là 14 ô |
| Bảng so sánh – FICO | Điểm theo luật cố định của đề tài cũ (trọng số 35/30/15/10/10). Không có xác suất |
| Bảng so sánh – XGBoost | Mô hình hộp đen trên cùng đầu vào; cùng công thức quy đổi điểm |
| Biểu đồ yếu tố | Số điểm một yếu tố kéo lên hoặc xuống, **so với một người giống hệt nhưng yếu tố đó ở mức phổ biến**. 🟦 xanh: giúp tăng; 🟧 cam: kéo xuống |

**Tab Đồ thị nhân quả**
| Ký hiệu | Ý nghĩa |
|---|---|
| Nút xanh | Biến học từ dữ liệu (13 đầu vào) |
| Nút cam | Tri thức chuyên gia (6 nút: lạm phát, chu kỳ kinh tế, mất việc, sức khỏe, chi phí sinh hoạt, hụt dòng tiền) |
| Nút hồng | Vỡ nợ, hiển thị P(vỡ nợ) |
| Viền đậm | Nút có bằng chứng, tức người dùng đã nhập |
| Viền mảnh "Trạng thái (x%)" | Nút chưa biết: trạng thái có khả năng nhất và xác suất hậu nghiệm của nó |
| Nút cam "P(…) = x%" | Xác suất biến cố xảy ra với hồ sơ này |
| Mũi tên A → B | A là nguyên nhân trực tiếp của B (có lý do ở tab 6) |

**Tab Suy luận ngược**
| Chỉ số | Ý nghĩa |
|---|---|
| Điểm mục tiêu | Điểm muốn đạt (400–800) |
| Phương án | Tổ hợp thay đổi do() trên các đòn bẩy điều chỉnh được (thu nhập, trả góp, dư nợ, chi tiêu, lịch sử, tra cứu…). "A → B" là đổi từ mức A sang mức B |
| Điểm đạt được | Điểm sau khi áp dụng phương án, tính bằng suy luận chính xác |
| Chi phí (giả định) | Độ khó tương đối (`configs/backward.yaml`), **không phải tiền**. Bảng xếp theo chi phí tăng dần |
| "tối đa ≈ …" | Mục tiêu không đạt được; điểm cao nhất có thể đạt với mọi đòn bẩy |
| "Đã đánh giá N tổ hợp" | Số phương án mô hình đã thử |
| P(mức \| hồ sơ) | Phân phối của đòn bẩy ở những người giống hồ sơ này |
| P(mức \| hồ sơ, đạt mục tiêu) | Phân phối đó, nhưng chỉ xét những người đạt mục tiêu (suy luận Bayes ngược) |
| Hệ số nâng (lift) | Tỷ số của hai cột trên. **> 1** là mức này phổ biến hơn ở người đạt mục tiêu, nên là "điều kiện thuận lợi"; **< 1** là ngược lại |

**Tab What-if**
| Chỉ số | Ý nghĩa |
|---|---|
| Điểm khi có biến cố (±Δ) | Điểm mới sau khi bật biến cố; Δ là chênh lệch với điểm gốc |
| Xác suất vỡ nợ (± điểm %) | P mới; "điểm %" là chênh lệch tuyệt đối (9,2% → 17,1% là +7,9 điểm %). Màu đỏ nghĩa là xấu đi |
| P(hụt dòng tiền), P(mất việc) | Xác suất của hai nút tri thức sau khi bật biến cố |
| λ = 0,3 | Tham số giả định: mức truyền của "hụt dòng tiền" sang vỡ nợ. Độ lớn của Δ phụ thuộc λ, nên chỉ đọc hướng và thứ tự |

**Tab Lời khuyên (LLM)**
| Ký hiệu | Ý nghĩa |
|---|---|
| ✅ Trung thành với dữ kiện | Đạt cả 3 kiểm tra tự động |
| ⚠️ Có điểm chưa khớp dữ kiện | Ít nhất một kiểm tra không đạt; xem "số không có trong dữ kiện" |
| Số khớp x% | Tỷ lệ con số trong lời khuyên có trong dữ kiện BN gửi (`number_precision`) |
| Bao phủ x% | Lời khuyên có nhắc đủ điểm, mức rủi ro và yếu tố kéo xuống mạnh nhất không (`fact_coverage`) |
| nguồn: template / groq (model) · cache | Ai viết lời khuyên; "cache" là lấy lại kết quả đã sinh trước đó |

**Tab Tri thức & CPT**
| Mục | Ý nghĩa |
|---|---|
| Lớp | "dữ liệu" (CPT học từ Home Credit) hoặc "tri thức chuyên gia" (CPT sinh từ `knowledge_base/` + giả định) |
| Cha | Các nút ảnh hưởng trực tiếp đến nút này |
| Bảng CPT | Mỗi hàng là một tổ hợp trạng thái cha; mỗi cột là P(trạng thái của nút \| cha); mỗi hàng cộng bằng 1 |

**Một số trạng thái hay gặp:** DSTI = trả góp hằng tháng / thu nhập cá nhân; LTI = tổng dư nợ / thu nhập năm;
Thu nhập "Nhóm 1–5" = ngũ phân vị thu nhập bình quân đầu người theo GSO 2024 (nhóm 5 cao nhất); Vùng 1/2/3 = đô
thị lớn / đô thị khác / nông thôn.

---

## 3. Kịch bản demo chính (8–10 phút, một hồ sơ xuyên suốt)

Hồ sơ: **"Nhân viên bán hàng trẻ (TP.HCM)"**. Thu nhập cá nhân 9 triệu, thu nhập hộ 16 triệu cho 3 người, trả
góp 3 triệu/tháng, dư nợ 60 triệu, lịch sử trả nợ "Trung bình". Đây là một người bình thường, điểm chưa tốt, nên có
nhiều thứ để phân tích.

### Cảnh 1 – Kết quả (khoảng 2 phút)
**Thao tác:** sidebar → Nạp hồ sơ mẫu → "Nhân viên bán hàng trẻ (TP.HCM)" → tab **Kết quả**.

**Kết quả mong đợi:**
| Chỉ số | Giá trị |
|---|---|
| Điểm BN-Expert-Mono | **573**, mức **Kém** |
| Xác suất vỡ nợ | **9.2%** (trung bình quần thể 7.9%, ghi trong lời khuyên ở Cảnh 5) |
| Số ô để Không rõ | 0/16 |
| FICO rule-based (đề tài cũ) | 552 |
| XGBoost (hộp đen) | 626 (P = 4.8%) |

Biểu đồ yếu tố, so với một người có mức phổ biến ở yếu tố đó:
- Nhóm nghề Dịch vụ & Bán hàng: **−15**.
- Thâm niên 1–3 năm: **−12**.
- DSTI 30–40%: **−10**.
- Thu nhập nhóm 4: **+3**.

**Lời thoại gợi ý:**
- "Mạng Bayes tính ra xác suất vỡ nợ 9,2%, đổi sang thang điểm là 573."
- "Khác với FICO của đề tài cũ chỉ cộng trọng số cố định, ở đây mỗi thanh là số điểm một yếu tố kéo lên hay xuống."
- "XGBoost cho điểm khác. Nó phân biệt tốt hơn trên tập kiểm thử, nhưng không giải thích được bằng nhân quả và không
  suy luận ngược được."

### Cảnh 2 – Đồ thị nhân quả (khoảng 1 phút)
**Thao tác:** tab **Đồ thị nhân quả**. Có thể phóng to bằng nút ⤢ ở góc hình.

**Chỉ ra trên hình:**
- 13 nút xanh là đầu vào học từ dữ liệu; các nút này đều viền đậm vì hồ sơ đủ thông tin.
- 6 nút cam là tri thức chuyên gia: Lạm phát, Chu kỳ kinh tế, Mất việc, Sức khỏe, Chi phí sinh hoạt, Hụt dòng tiền.
- Nút hồng là Vỡ nợ, hiển thị `P(vỡ nợ) = 9.2%`, khớp với tab Kết quả.

**Lời thoại:** "Đây là chuỗi Ngành → Nghề → Thu nhập → Biến cố → Vỡ nợ mà đề bài yêu cầu. Mỗi cạnh có lý do và bằng
chứng, xem ở tab cuối."

### Cảnh 3 – Suy luận ngược (khoảng 2 phút)
**Thao tác:** tab **Suy luận ngược**. Thanh trượt mặc định là **610**.

**Kết quả mong đợi**, đã đánh giá 576 tổ hợp thay đổi:
| Phương án (rẻ nhất trước) | Điểm đạt | Chi phí (giả định) |
|---|---|---|
| Trả nợ đúng hạn ≥ 12 tháng: lịch sử Trung bình → Tốt | 621 | 4.0 |
| Giảm DSTI 30–40% → 20–30% + lịch sử → Tốt | 623 | 5.0 |
| … | … | … |

**Bước 2:** kéo thanh trượt lên **800**. App cảnh báo không đạt được, **tối đa ≈ 713 điểm**, kèm danh sách đòn bẩy:
tăng thu nhập lên nhóm 5, giảm DSTI, giảm chi tiêu, cải thiện lịch sử.

**Bước 3 (nếu còn thời gian):** ở phần "Điều kiện cần", chọn mục tiêu **"Sở hữu nhà"**, mở expander **Thu nhập**. So
cột "P(mức | hồ sơ)" với "P(mức | hồ sơ, đạt mục tiêu)": cột lift > 1 cho biết mức thu nhập nào phổ biến hơn ở
những người giống hồ sơ này mà có nhà.

**Lời thoại:**
- "Đây là suy luận ngược. Mô hình thử can thiệp do() trên các yếu tố người dùng điều chỉnh được, rồi tìm cách rẻ
  nhất để đạt mục tiêu."
- "Chi phí là giả định về độ khó, ghi rõ trong `configs/backward.yaml`."
- "Mục tiêu quá cao thì hệ thống nói thẳng là không đạt, thay vì bịa ra phương án."

### Cảnh 4 – What-if biến cố (khoảng 1 phút)
**Thao tác:** tab **What-if biến cố**. Tick **Mất việc**, sau đó tick thêm **Biến cố sức khỏe**.

| Biến cố | Điểm | P(vỡ nợ) |
|---|---|---|
| (không có) | 573 | 9.2% |
| Mất việc | **519 (−54)** | 17.1% (+7.9 điểm %) |
| Mất việc + sức khỏe | **510 (−64)** | – |

**Lời thoại:** "Biến cố là nút tri thức. CPT của chúng lấy từ World Bank, WHO, GSO, kèm giả định λ = 0,3. Độ lớn
của mức giảm phụ thuộc λ, nên chỉ nên đọc **hướng và thứ tự**. Phân tích độ nhạy λ có ở Chương 4."

Bỏ tick cả hai ô trước khi sang cảnh sau.

### Cảnh 5 – Lời khuyên LLM (khoảng 2 phút)
**Thao tác:**
1. Tab **Lời khuyên (LLM)** với nguồn đang là `template` → bấm **Tạo lời khuyên**.
2. Kết quả có 4 mục **Tóm tắt / Yếu tố chính / Nên làm gì / Lưu ý**.
3. Dòng kiểm tra phải là: `✅ Trung thành với dữ kiện · nguồn: template · số khớp 100%, bao phủ 100%`.
4. Mở expander **"Dữ kiện gửi cho LLM (JSON)"** và chỉ ra rằng mọi con số trong lời khuyên đều có trong JSON.
5. Sidebar → đổi nguồn sang **groq** → bấm **Tạo lời khuyên** lần nữa.
   - Lời khuyên groq sinh tại chỗ, nội dung có thể khác mỗi lần. **Đọc nhãn ✅/⚠️ to lên**, đừng hứa trước kết quả.
   - Nếu lỗi mạng hoặc quá giới hạn (HTTP 429), app tự hiện cảnh báo và dùng template. Đây cũng là một tính năng
     nên nói ra: "hệ thống có đường dự phòng".

**Lời thoại:**
- "LLM không tính bất kỳ xác suất nào. Mạng Bayes đưa dữ kiện, LLM chỉ viết lời, và bộ kiểm tra tự động đối chiếu
  từng con số."
- "Trên 50 hồ sơ, qwen3.8-27b trung thành 94%, gpt-oss-120b chỉ 72%, vì gpt-oss tự cộng trừ điểm dù prompt cấm.
  Chấm tay của nhóm cho cùng thứ tự đó."

### Cảnh 6 – Tri thức & CPT (khoảng 1 phút)
**Thao tác:** tab **Tri thức & CPT**.
1. Chọn nút **Lạm phát (inflation)**. Có dòng "Nguồn CPT" và bảng CPT nhỏ.
2. Chọn nút **Mất việc (job_loss)** → xem nguồn và cha của nút.
3. Cuộn xuống bảng **"Khác biệt so với đề tài FICO rule-based cũ"**.

**Lời thoại:** "Đây là điểm khác cốt lõi so với đề tài FICO cũ: có tri thức nhân quả truy vết được nguồn, xử lý được
thiếu thông tin, có biến cố và suy luận ngược."

---

## 4. Kịch bản bổ sung (chọn theo thời gian hoặc theo câu hỏi của hội đồng)

### B1 – Thiếu thông tin: "Kỹ sư phần mềm – thiếu thông tin"
- **Kết quả:** Số ô để Không rõ **8/16**, trong đó thu nhập, tài sản, DSTI, LTI, lịch sử, tra cứu đều chưa biết.
  - BN-Expert-Mono **583** (Trung bình, 8.2%).
  - FICO **550**.
  - XGBoost **680**.
- **Ý nghĩa:**
  - BN **lấy biên** chính xác theo phân phối của các biến thiếu.
  - FICO gán điểm trung tính 0,5 cho biến thiếu.
  - XGBoost coi "thiếu" là một giá trị riêng.
  - Thực nghiệm (Ch.4.4): khi che ngẫu nhiên, BN giảm ít nhất. Nhưng nếu thiếu đúng điểm tín dụng ngoài thì XGBoost
    lại tốt hơn. Phải nói cả hai mặt.
- **Suy luận ngược:** thanh trượt mặc định 620. Phương án rẻ nhất là cải thiện lịch sử tín dụng "Không rõ → Rất tốt",
  đạt 719. App đã duyệt 51.840 tổ hợp; nhiều ô Không rõ thì nhiều đòn bẩy hơn.

### B2 – Ràng buộc đơn điệu (Mono và không Mono)
Hồ sơ: "Nhân viên bán hàng trẻ (TP.HCM)".
1. Sửa **Tổng tiền trả góp** từ 3 → **4** triệu (DSTI 33% → 44%) → bấm **Tính điểm**. Với BN-Expert-Mono, điểm
   **vẫn 573**: trả góp nặng hơn thì điểm không được tăng.
2. Sidebar → đổi sang **BN-Expert**. Điểm là **599**, trong khi ở 3 triệu (DSTI 30–40%) BN-Expert cho **566**.
   - Mô hình không ràng buộc **tăng điểm khi vay nặng hơn**. Đó là vi phạm tri thức, do thiên lệch chọn mẫu trong
     dữ liệu (Ch.2.3).
3. **Lời thoại:** "Vì vậy mô hình chính là Mono. Mức vi phạm tri thức trung bình của Mono là 11,3%, so với 53,9% của
   XGBoost (Bảng 6)."
4. **Trung thực:**
   - Mono chỉ ràng buộc DSTI và lịch sử tín dụng.
   - Ở thâm niên vẫn còn vi phạm: với hồ sơ này, ≥ 7 năm cho 583 điểm, thấp hơn 3–7 năm (610). Đây là hạn chế đã
     ghi ở Ch.4.7 và Ch.6.
5. Nhớ đổi lại **BN-Expert-Mono** và trả góp về **3**.

### B3 – Người không đi làm: "Người về hưu (Hà Nội)"
- **Kết quả:** **664** (Trung bình, 2.9%), Số ô Không rõ 1/14 (nhóm nghề). FICO 768, XGBoost 677.
- Tab What-if: ô **Mất việc bị khóa**, vì người không đi làm thì không thể mất việc. P(mất việc) hiển thị 0.0%.
- Yếu tố "Ngành: Không đi làm" **+56**. Trong dữ liệu Home Credit, nhóm hưu trí có tỷ lệ vỡ nợ thấp. Đây là điều
  dữ liệu cho thấy, không phải khuyến nghị nghỉ việc.

### B4 – Hồ sơ rủi ro cao: "Chuyên viên mua hàng 35 tuổi (Bình Dương)"
- **Kết quả:** **497**, mức **Rất kém**, P = 21.8%. FICO 418, XGBoost 505.
- Yếu tố lớn nhất: lịch sử tín dụng Rất kém **−82**, DSTI ≥ 40% **−16**.
- **Suy luận ngược:**
  - Mục tiêu 540: phương án rẻ nhất là lịch sử Rất kém → Kém, đạt 558.
  - Mục tiêu 800: không đạt được, **tối đa ≈ 663**.
- Mất việc: **469 (−28)**.

### B5 – Hồ sơ tốt: "Trưởng phòng sở ngành 48 tuổi (Hà Nội)"
- **Kết quả:** **739** (Tốt, 1.1%). FICO 829, XGBoost 797.
- Kéo thanh trượt xuống **700** → app báo: "Hồ sơ đã đạt 700 điểm (hiện 739)."
- Mất việc: **612 (−127)**. Hồ sơ tốt mất nhiều *điểm* hơn hồ sơ xấu, vì thang điểm tính theo log-odds:
  - P(vỡ nợ) từ 1.1% lên 5.7%, tức gấp khoảng 5 lần;
  - trong khi hồ sơ ở Cảnh 1 chỉ từ 9.2% lên 17.1%.
  - Nên giải thích bằng P(vỡ nợ), đừng chỉ nói số điểm.

### B6 – Hội đồng yêu cầu nhập hồ sơ tùy ý
1. Sidebar → "(tự nhập)".
2. Chọn Tình trạng việc làm trước (áp dụng ngay).
3. Điền 3 cột. Ô nào người hỏi không biết thì để Không rõ, bằng cách tick **?** hoặc chọn "— Không rõ —".
4. Bấm **Tính điểm**. Mở expander "Trạng thái BN sau quy đổi" để cho thấy cách quy đổi.
- **Giới hạn nhập:** tuổi 18–90, số người trong hộ 1–20, số con 0–15, thâm niên 0–50 năm.
- Thu nhập cá nhân = 0 hoặc Không rõ thì DSTI và LTI thành Không rõ.

---

## 5. Hồ sơ mẫu hữu ích (tra nhanh)
Mô hình BN-Expert-Mono, chạy ngày 30/11. "Mất việc" là mức thay đổi điểm khi tick ô Mất việc; "khóa" nghĩa là người
không đi làm.

| Hồ sơ | Điểm | Mức | FICO | XGBoost | Mất việc | Dùng cho |
|---|---|---|---|---|---|---|
| Nhân viên bán hàng trẻ (TP.HCM) | 573 | Kém | 552 | 626 | −54 | Kịch bản chính, B2 |
| Kỹ sư phần mềm – thiếu thông tin | 583 | Trung bình | 550 | 680 | −44 | B1 thiếu thông tin |
| Người về hưu (Hà Nội) | 664 | Trung bình | 768 | 677 | khóa | B3 không đi làm |
| Chuyên viên mua hàng 35 tuổi (Bình Dương) | 497 | Rất kém | 418 | 505 | −28 | B4 rủi ro cao |
| Trưởng phòng sở ngành 48 tuổi (Hà Nội) | 739 | Tốt | 829 | 797 | −127 | B5 hồ sơ tốt |
| Tài xế xe công nghệ 29 tuổi (TP.HCM) | 507 | Kém | 475 | 572 | −28 | Ngành vận tải, DSTI ≥ 40% |
| Thiết kế đồ họa tự do 26 tuổi (TP.HCM) | 719 | Tốt | 686 | 704 | −135 | Lao động tự do, điểm tốt |
| Nông dân trồng lúa 58 tuổi (An Giang) | 575 | Kém | 676 | 637 | −73 | Nông nghiệp; FICO cao hơn BN |
| Sinh viên mới tốt nghiệp – hồ sơ mỏng (TP.HCM) | 580 | Kém | 633 | 667 | −55 | Hồ sơ mỏng (thiếu lịch sử) |
| Lao động mới thất nghiệp 32 tuổi (Bình Dương) | 579 | Kém | 483 | 545 | khóa | Thất nghiệp + DSTI cao |

---

## 6. Phân vai đề xuất (nhóm tự chốt khi tập dượt)
- **Một người thao tác, một người thuyết minh.** Người thao tác không nói, chỉ làm theo lời thoại để tránh rối.
- Người thuyết minh cầm bản in mục 3 (lời thoại) và mục 5 (bảng tra nhanh).
- Khi hội đồng hỏi về một tab nào, người phụ trách chương tương ứng trả lời:
  - tri thức và nguồn: Nam (Ch.2);
  - thực nghiệm: Khôi (Ch.4);
  - hệ thống và LLM: Phúc (Ch.5);
  - mô hình, suy luận ngược và câu hỏi kỹ thuật: Mạnh.

---

## 7. Xử lý sự cố
| Hiện tượng | Xử lý |
|---|---|
| App ngủ, hiện "Yes, get this app back up!" | Bấm và chờ. Để tránh, mở link trước 15 phút (mục 1.2) |
| Sửa ô trong biểu mẫu mà kết quả không đổi | Chưa bấm **Tính điểm** |
| Tick ô ? mà ô số chưa khóa | Bình thường; ô khóa sau khi bấm **Tính điểm** |
| Lời khuyên groq báo lỗi hoặc ⚠️ cảnh báo, rồi dùng template | Mạng hoặc giới hạn tốc độ (429). Nói: "hệ thống tự chuyển sang lời khuyên mẫu". Không thử lại liên tục |
| Lời khuyên groq bị ⚠️ "Có điểm chưa khớp dữ kiện" | Đây là bộ kiểm tra đang hoạt động. Đọc dòng "số không có trong dữ kiện", đối chiếu với JSON và giải thích |
| Nguồn lời khuyên chỉ có `template` | Chưa đặt `GROQ_API_KEY` (Secrets hoặc `.env`) |
| Bảng XGBoost không hiện | Thiếu thư viện `xgboost` ở môi trường chạy. Demo phần còn lại vẫn đúng; nói rõ |
| Mất mạng hoàn toàn | Chuyển sang máy chạy local (mục 1.3). Nếu không được thì chiếu ảnh `reports/figures/demo_*.png` |
| Số trên màn hình khác bảng trong file này | Kiểm tra sidebar: mô hình có phải BN-Expert-Mono không, có đang tick biến cố ở tab What-if không |

---

## 8. Câu hỏi hay gặp khi demo (trả lời ngắn)
- **"Sao điểm BN khác XGBoost?"**
  - Hai mô hình khác nhau. XGBoost phân biệt tốt hơn: AUC 0,740 so với 0,715 của BN-Expert-Mono.
  - BN có xác suất hiệu chỉnh tốt, giải thích theo nhân quả, suy luận ngược được và nhất quán tri thức hơn.
  - Demo không nhằm chứng minh BN "chính xác hơn".
- **"Điểm 573 có phải điểm tín dụng thật không?"** Không. Đây là quy đổi minh họa từ P(vỡ nợ): neo p = 50% → 400,
  p = 0,5% → 800. Mô hình học từ Home Credit, dữ liệu không phải của Việt Nam.
- **"Mất việc làm giảm 54 điểm, con số đó tin được không?"** Chỉ tin được về hướng và thứ tự. Độ lớn phụ thuộc tham
  số λ = 0,3, là giả định; độ nhạy theo λ có ở Bảng 9.
- **"Chi phí phương án lấy ở đâu?"** Là giả định về độ khó, nằm ở `configs/backward.yaml`, có ghi "giả định" ngay
  trên màn hình.
- **"LLM có bịa số không?"** Có thể bịa, nên mới cần bộ kiểm tra tự động (nhãn ✅/⚠️). Đối chứng âm cố ý sửa sai bị
  bắt 100%, và nhóm có chấm tay (Bảng 10, 11).
- **"Thu nhập 9 triệu được hiểu thế nào?"** Mở expander "Trạng thái BN sau quy đổi". Thu nhập tính theo bình quân
  đầu người của hộ, so với ngũ phân vị GSO 2024; ranh giới giữa các nhóm là giả định trung điểm.

## 9. Không nên làm
- Không mở `.env`, Secrets hay trang API key trên màn hình chiếu. Không đọc key thành tiếng.
- Không bật Gemini khi demo (model chưa được nhóm tự kiểm).
- Không hứa trước lời khuyên groq sẽ "đúng 100%". Kết quả sinh tại chỗ, hãy để nhãn kiểm tra nói.
- Không nói BN "tốt hơn" XGBoost về độ chính xác. Không nói điểm là "điểm tín dụng chính thức".
- Không sửa `configs/` hay `models/` ngay trước buổi demo.
