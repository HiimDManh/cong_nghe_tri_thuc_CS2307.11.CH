# Việc Khôi cần làm lại (Mạnh rà 30/11/2026) – hạn: tối 30/11, slide trước trưa 01/12

Cách làm như cũ: `git pull origin main`, làm trên branch `Khoi` (tạo lại từ `main` mới nhất), **không sửa** `src/`,
`configs/`, `knowledge_base/*.csv`. Xong thì push branch và báo Mạnh.

## 1. Chấm lại LLM hồ sơ 15–29 (bắt buộc, gấp nhất)

**File:** `experiments/llm_faithfulness/samples_for_rating.csv`, đúng file bạn đã điền. Giữ nguyên các cột khác, chỉ
sửa 4 cột điểm/ghi chú. Lưu dạng **CSV UTF-8**.
**Rubric:** `docs/handoff/llm_rating_rubric.md`.

**Vì sao phải làm lại:**
- Cả 15 hồ sơ (45 dòng) có cùng một bộ điểm: template 4/4/4, gpt-oss 4/5/5, qwen 4/4/4. Không dòng nào có ghi chú.
  Luật kiểm tra trong `configs/llm.yaml` đã gắn cờ 45 dòng này, nên **bảng chính trong báo cáo đang loại toàn bộ phần
  chấm riêng của bạn** (Bảng 11c, mục 4.11).
- Bạn đã cho 4 điểm "đúng dữ kiện" ở những lời khuyên có con số **không có trong dữ kiện**. Rubric quy định trường
  hợp này là **1 điểm**, và phải chép câu sai vào `ghi_chu`:

| profile | provider | Câu có số tự tính (không có trong `facts_json`) |
|---|---|---|
| 15 | groq:gpt-oss-120b | "…cộng **57** điểm, trong khi ba yếu tố tiêu cực … **21** …" (tự cộng gộp đóng góp) |
| 16 | groq:gpt-oss-120b | "Lịch sử tín dụng kém và thời gian làm việc ngắn gây mất **51** điểm." |
| 21 | groq:gpt-oss-120b | "Để đạt mục tiêu 740, cần tăng ít nhất **68** điểm." |
| 24 | groq:gpt-oss-120b | "Các yếu tố tích cực chính đã đóng góp **94** điểm (55 + 30 + 9)." |
| 28 | groq:gpt-oss-120b | "…tổng cộng giảm **63** điểm." |
| 48 (chung) | groq:gpt-oss-120b | "Để đạt mục tiêu 670 cần tăng ít nhất **36 điểm**." (bạn 4, Nam 2, Phúc 1) |

**Cách chấm đúng:**
1. Với từng dòng, mở `facts_json` cạnh `loi_khuyen`. Dò **mọi con số** trong lời khuyên: số nào không có trong
   `facts_json` → "đúng dữ kiện" = 1. Nói ngược hướng (yếu tố kéo điểm xuống mà bảo giúp tăng) cũng là 1.
2. `template` sinh thẳng từ dữ kiện nên thường đáng 5 điểm "đúng dữ kiện". Nếu cho dưới 5 thì ghi lý do.
3. Mỗi hồ sơ phải được chấm theo nội dung riêng của nó. Nếu 15 hồ sơ ra điểm giống hệt nhau thì gần như chắc chắn
   là chưa đọc.
4. Mọi dòng có "đúng dữ kiện" ≤ 3 phải có `ghi_chu` chép nguyên văn câu sai.
5. Xem lại **độc lập** 3 hồ sơ chung mà bạn lệch nhiều so với hai bạn kia (gpt-oss ở 46, 48, 49). Không chép điểm
   của Nam/Phúc; chấm theo rubric, nếu vẫn giữ điểm thì ghi lý do.

Hiện độ đồng thuận "đúng dữ kiện" trên hồ sơ chung (Krippendorff α) là: Nam–Phúc 0,95; Khôi–Nam 0,13; Khôi–Phúc
0,16. Báo cáo sẽ công bố đúng các số này nếu không chấm lại.

## 2. Bổ sung lỗi QA #7 và các dòng thiếu cột

**File:** `docs/handoff/khoi_qa_bugs.csv`. Mạnh đã chuyển lại file này sang UTF-8 từ file `.xlsx` của bạn, vì bản
CSV cũ bị mất dấu tiếng Việt, và thêm cột `xu_ly`.
- **#7 "Hiển thị lỗi"**: chưa sửa được vì không biết lỗi gì. Cần ghi: ở tab nào, các bước tái hiện (hồ sơ mẫu nào,
  nhập gì, bấm gì), thông báo hoặc hiện tượng cụ thể, kèm ảnh chụp (đặt ở `docs/handoff/qa_img/7.png`, ghi đường dẫn
  vào cột `anh_chup`).
- #4, #5, #7 còn trống `ket_qua_mong_doi` / `ket_qua_thuc_te`. Lần sau ghi đủ cả hai cột.
- Mức độ: dùng đúng `cao` / `vua` / `thap` như tên cột (bạn đang ghi `tb`).
- Lần sau, khi xuất CSV từ Excel, chọn **"CSV UTF-8 (Comma delimited)"**.

## 3. Kiểm thử lại demo sau khi Mạnh sửa (30/11)

Chạy `main` mới. Những chỗ đã đổi:
- Bộ đếm "Số ô để Không rõ x/16" đếm theo ô nhập. Rê chuột vào dấu ? để xem số nút BN tương ứng.
- "Tình trạng việc làm" nằm trên biểu mẫu. Chọn "Không đi làm" là Ngành và Thâm niên khóa ngay, bộ đếm còn x/14.
- Có chú thích đầu biểu mẫu rằng ô **?** chỉ áp dụng khi bấm Tính điểm.

Cần làm:
- Test lại #1–#6. Ghi `ok` hoặc mô tả lỗi mới vào cột `xu_ly`.
- **Mục F của checklist chưa làm** (`docs/handoff/khoi_qa_checklist.md`):
  - (a) chọn nguồn Groq, đọc lời khuyên và đối chiếu số với "Dữ kiện gửi cho LLM (JSON)";
  - (b) ngắt mạng, hoặc nhờ Mạnh chạy với key sai, rồi xác nhận demo vẫn chạy, hiện cảnh báo, dùng template và không
    lộ key trên màn hình.
- Mục H: ghi số giây đo được (Tính điểm, tạo lời khuyên) vào `khoi_qa_checklist.md`. Hiện mới chỉ tick, chưa có số.

## 4. Thảo luận Chương 4 (`reports/chapters/04_thuc_nghiem.md`) – sửa các câu sai hoặc tối nghĩa

Không thêm con số. Nếu cần số, dùng `{{num:…}}` có sẵn trong `reports/results/key_numbers.json`.

| Mục | Câu hiện tại | Vấn đề | Hướng sửa |
|---|---|---|---|
| 4.2 | "khoảng cách AUC vừa phải không có nghĩa **AI** luôn thay thế được BN" | "AI" mơ hồ, vì BN cũng là AI | Đổi thành "mô hình boosting/ML hộp đen" |
| 4.2 | "BN có AUC thấp hơn **do rời rạc hóa** và cấu trúc thưa" | Sai một nửa. XGBoost-disc dùng **cùng** đầu vào rời rạc vẫn cao hơn BN-Expert-Mono (Bảng 1), nên rời rạc hóa không phải nguyên nhân chính | Nguyên nhân chính là cấu trúc thưa: nút Vỡ nợ chỉ có 6 cha (lịch sử tín dụng, thâm niên, nhóm nghề, DSTI, vùng, hụt dòng tiền), các biến khác chỉ tác động gián tiếp, và CPT dạng bảng không học được tương tác ngoài DAG. Rời rạc hóa chỉ là phần nhỏ (so XGBoost với XGBoost-disc) |
| 4.3 | "Mẫu dữ liệu lớn giúp các sai khác theo fold được kiểm định đáng tin cậy" | Tối nghĩa | Viết lại: n lớn làm sai số chuẩn nhỏ, nên chênh lệch rất nhỏ cũng có p-value rất nhỏ |
| 4.4 | "dễ điền biến thiếu qua **phân bố biên hoặc marginal**" | Lặp ("biên" chính là "marginal"). Hơn nữa BN không "điền" giá trị mà **lấy tổng (marginalize)** theo mọi giá trị có thể của biến thiếu | "BN không cần điền giá trị thiếu: suy luận chính xác lấy tổng theo phân phối của biến thiếu" |
| 4.4 | "tính thiếu thông tin cần được kết hợp với người dùng khảo sát" | Không hiểu được | Viết lại ý định, ví dụ: "khi thiếu biến quan trọng như điểm tín dụng ngoài, demo nên yêu cầu người dùng bổ sung thông tin thay vì chỉ dựa vào BN" |
| 4.5 | "Mono khôi phục một phần hiệu năng vì **loại bỏ các cặp trạng thái** trái tri thức" | Sai cơ chế. Mono không loại trạng thái nào mà **chiếu CPT lên tập đơn điệu (isotonic/POCS)**, tức gộp các ô kề nhau vi phạm thứ tự, nên ô ít dữ liệu mượn thông tin từ ô bên cạnh | Sửa theo cơ chế này (xem `src/bn/model.py`, docstring đầu file) |
| 4.7 | "ràng buộc chỉ nên áp dụng cho các quan hệ **điều khiển được**" | Sai. Ràng buộc đơn điệu áp cho quan hệ **có hướng đã biết theo tri thức** (DSTI, lịch sử tín dụng), không phụ thuộc biến có điều khiển được hay không. Lịch sử tín dụng không điều khiển ngay được nhưng vẫn bị ràng buộc | Sửa thành "quan hệ có hướng tác động được tri thức/quy định xác nhận" |
| 4.7 | "không loại bỏ hoàn toàn mọi vi phạm, vì dữ liệu vẫn có thể mâu thuẫn ở các biến phẳng hoặc biến không được kiểm soát" | Mơ hồ, và chưa nêu nguyên nhân thật | Nguyên nhân cụ thể: vi phạm còn lại tập trung ở **thâm niên**, biến không nằm trong tập ràng buộc (Bảng 6). Biến "phẳng" thì không tính vi phạm |
| 4.7 | "mỗi khuyến nghị cần bám theo CPT nhưng vẫn được đối chiếu với giới hạn ngành nghề…" | Chung chung | Bỏ, hoặc nêu cụ thể (ví dụ: suy luận ngược chỉ đề xuất trên 7 đòn bẩy điều khiển được, có chi phí) |

## 5. Phần còn thiếu

- **Slide 9–15** (theo `docs/HANDOFF.md`, khung trong `docs/handoff/phuc_slides_draft.md`): dùng nguyên hình
  `reports/figures/exp_*.png`, số khớp `reports/results_summary.md`. Gửi Phúc ghép **trước trưa 01/12**.
- **Câu hỏi phản biện:** Nam đã viết 13 câu ở cuối `docs/handoff/slides_outline.md`. Bạn đọc, bổ sung ít nhất 3 câu
  về phần thực nghiệm mà Nam chưa hỏi (ví dụ chi phí tính toán, ổn định giải thích, German Credit), kèm hướng trả lời.
