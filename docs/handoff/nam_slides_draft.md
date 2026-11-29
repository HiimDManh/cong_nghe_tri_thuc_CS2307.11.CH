# Bản thảo Slide 4–6 của Nam (nguồn tri thức, DAG, CPT tri thức và giả định)

> Cập nhật: 29/11/2026. Người trình bày: Nam. Thời lượng: khoảng 45–50 giây mỗi slide (cả ba slide ~2,5 phút).
> Mọi con số lấy nguyên văn từ `reports/chapters/02_tri_thuc.md`, `reports/bn/expert_params.md`, `reports/eda/bn_expert_edge_support.md`, `configs/bn_expert.yaml`. Không tự tính lại.
> File `.pptx`/`.pdf` gửi riêng cho Phúc để ghép, không commit vào repo.

---

## SLIDE 4 – Dữ liệu và nguồn tri thức (nguồn: `02_tri_thuc.md` §2.1)

**Tiêu đề:** Hai loại tri thức đi vào mạng Bayes, mỗi loại có nguồn riêng

**Nội dung trên slide (bảng 7 dòng, chữ lớn):**

| Tri thức | Nguồn | Dùng cho |
|---|---|---|
| Ngành → 10 nhóm | ISIC Rev.4 (UN), cách gộp của GSO | nút Ngành |
| Nghề → 5 nhóm | ISCO-08 (ILO) | nút Nhóm nghề |
| Lạm phát, thất nghiệp, GDP VN 2000–2024 | World Bank WDI | CPT Lạm phát, Chu kỳ KT, Mất việc |
| Chi y tế thảm họa theo tuổi | WHO GHO (SDG 3.8.2) | CPT Biến cố sức khỏe |
| Thu nhập, chi tiêu theo ngũ phân vị 2024 | GSO, KSMS 2024 (Biểu 4, 11) | đệm tài chính, quy đổi VND trong demo |
| Ngưỡng DSTI/LTI | FCA (UK), HCSF (Pháp), Eesti Pank (Estonia) | ngưỡng rời rạc hóa |
| Trọng số FICO | myFICO | baseline FICO |

**Ô nhấn mạnh (cuối slide):** "Đã đối chiếu văn bản gốc: UK LTI 4,5 (FCA FG14/8, FG17/2); Pháp DSTI 35% (HCSF D-HCSF-2021-7, Điều 1(i)); Estonia DSTI 50% (Decree No. 17, §4(2), §6)."

**Một dòng nhỏ:** "Dữ liệu học: Home Credit, 307.511 hồ sơ (không công bố quốc gia nên thu nhập chia theo ngũ phân vị)."

> **Lời thoại gợi ý (~45 giây):** "Mạng Bayes của nhóm dùng hai loại tri thức. Loại thứ nhất học từ dữ liệu Home Credit. Loại thứ hai là tri thức vĩ mô và biến cố như lạm phát, thất nghiệp, chi y tế, lấy từ World Bank, WHO và GSO của Việt Nam. Mỗi con số đều có file nguồn trong `knowledge_base`. Riêng các ngưỡng nợ DSTI và LTI, ban đầu chúng em chỉ đọc qua nguồn thứ cấp, nên đã mở lại văn bản gốc của FCA, HCSF Pháp và Eesti Pank để đối chiếu số hiệu, ngày hiệu lực và điều khoản. Cả ba đều khớp."

---

## SLIDE 5 – DAG BN-Expert hai lớp (nguồn: `02_tri_thuc.md` §2.2–2.3, `configs/bn_expert.yaml`)

**Tiêu đề:** DAG nhân quả: 20 nút, 35 cạnh, mỗi cạnh có lý do và bằng chứng

**Hình:** `reports/figures/bn_expert_dag.png` chiếm 60% slide.

**Chú thích hình (bên phải):**
- **14 nút dữ liệu (xanh):** học CPT từ Home Credit. Ví dụ Ngành → Nhóm nghề → Thu nhập → Trả góp/Thu nhập (DSTI); Lịch sử tín dụng → Vỡ nợ.
- **6 nút tri thức (cam):** Lạm phát, Chu kỳ kinh tế, Mất việc, Biến cố sức khỏe, Chi phí sinh hoạt, Hụt dòng tiền. Không có trong dữ liệu; CPT sinh từ `knowledge_base/` hoặc giả định ghi rõ.
- Chuỗi của đề: **Ngành → Thu nhập → Biến cố (Hụt dòng tiền) → Vỡ nợ**.

**Ô "Dữ liệu có ủng hộ tri thức không?" (Cramér's V, `reports/eda/bn_expert_edge_support.md`):**
- Ủng hộ rõ: Ngành → Nhóm nghề (V = 0,465), Ngành → Ổn định việc làm (0,51), Lịch sử tín dụng → Vỡ nợ (0,213).
- Không ủng hộ: DSTI → Vỡ nợ (V = 0,017, không đơn điệu); Ngành → Thu nhập yếu (V = 0,115). **Giữ nguyên, không chỉnh mô hình cho khớp.**
- Các cạnh lớp tri thức không kiểm tra được bằng dữ liệu (Home Credit không có lạm phát, suy thoái, biến cố sức khỏe).

> **Lời thoại gợi ý (~50 giây):** "Đây là đồ thị nhân quả gồm 20 nút và 35 cạnh. 14 nút màu xanh là dữ liệu quan sát được và tham số học từ Home Credit. 6 nút màu cam là biến cố và vĩ mô, không có trong dữ liệu nên tham số lấy từ nguồn hoặc giả định. Em nhấn mạnh là chúng em có kiểm tra tri thức bằng dữ liệu. Ngành quyết định nghề và độ ổn định việc làm được dữ liệu ủng hộ khá rõ. Nhưng gánh nặng trả nợ DSTI gần như không liên hệ với vỡ nợ, V chỉ bằng 0,017. Chúng em ghi nguyên trạng điều này, giả thuyết là thiên lệch chọn mẫu vì Home Credit chỉ chứa khoản vay đã được cấp, nhưng nhóm chưa kiểm chứng giả thuyết đó."

---

## SLIDE 6 – CPT từ tri thức và các giả định (nguồn: `reports/bn/expert_params.md`, `02_tri_thuc.md` §2.2, §2.4)

**Tiêu đề:** Con số nào có nguồn, con số nào là giả định

**Bảng hai cột (nửa trái "Có nguồn", nửa phải "Giả định"):**

| Có nguồn | Giá trị | Nguồn |
|---|---|---|
| P(lạm phát) [thấp, vừa, cao] | [0,547; 0,208; 0,245] | World Bank, VN 2000–2024, ngưỡng 4%/8% |
| Thất nghiệp nền (năm bình thường) | 0,0175 | World Bank SL.UEM.TOTL.ZS |
| Nhân hệ số thất nghiệp khi suy thoái | 1,165 | World Bank |
| Chi y tế lớn <60 tuổi / ≥60 tuổi | 8,83% / 13,37% | WHO GHO SDG 3.8.2, VN 2018 |
| Đệm tài chính theo ngũ phân vị Q1…Q5 | 1,0 / 0,769 / 0,642 / 0,569 / 0,418 | GSO KSMS 2024 Biểu 4 và 11 |

| Giả định (ghi trong `configs/bn_expert_cpt.yaml`) | Giá trị |
|---|---|
| Ngưỡng suy thoái GDP | < 5% |
| Hệ số thâm niên của mất việc | <1 năm: 2,0; 1–3: 1,3; 3–7: 1,0; ≥7: 0,6 |
| Hệ số thời hạn | 2,0 |
| Hệ số tài sản của hụt dòng tiền | không 1,0; xe 0,9; nhà 0,8; cả hai 0,7 |
| **λ (nối hụt dòng tiền với vỡ nợ)** | **0,3, kèm phân tích độ nhạy 0–0,5** |

**Dòng lưu ý nhỏ:** "Hệ số ngành của mất việc là proxy tính từ Home Credit (tỷ lệ thâm niên < 1 năm theo ngành), không phải số liệu Việt Nam."

**Dòng lưu ý 2:** "Khi không có bằng chứng biến cố, mô hình trả đúng xác suất học từ dữ liệu; λ chỉ ảnh hưởng khi bật what-if."

> **Lời thoại gợi ý (~50 giây):** "Slide này trả lời câu hỏi con số nào có nguồn, con số nào là giả định. Cột trái là các số có nguồn: xác suất lạm phát tính từ tần suất năm của Việt Nam, thất nghiệp từ World Bank, chi y tế từ WHO, đệm tài chính theo ngũ phân vị từ khảo sát mức sống GSO 2024. Cột phải là các giả định: ngưỡng suy thoái, hệ số thâm niên, hệ số tài sản, và đặc biệt tham số λ bằng 0,3 nối hụt dòng tiền với vỡ nợ. Vì λ là giả định nên chúng em chạy độ nhạy từ 0 đến 0,5. Khi không bật biến cố, λ gần như không đổi AUC, nhưng mức giảm điểm của what-if phụ thuộc vào nó, nên what-if chỉ nên đọc theo hướng và thứ tự, không theo giá trị tuyệt đối."

---

## Việc cần Mạnh duyệt trước khi ghép slide
- Số 35 cạnh và 20 nút khớp `configs/bn_expert.yaml` (đã đếm: 35 dòng cạnh, 14 nút dữ liệu + 6 nút tri thức).
- Slide 6 trích các số từ `reports/bn/expert_params.md`; nếu Mạnh chạy lại `train` làm đổi số, cần cập nhật.
- Ngưỡng lạm phát: đã chốt 4% (Mạnh, 27/11), là ngưỡng rời rạc hóa quy ước, không phải mục tiêu; CPI 2026 chính thức là khoảng 4,5% (NQ 244/2025/QH15). Slide 6 ghi "ngưỡng 4%/8%" và không gọi là mục tiêu.
