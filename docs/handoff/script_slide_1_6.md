# Script thuyết trình slide 1–6 (Nam, lượt 1) – bản viết lại dễ hiểu

Nguồn: `Project6_MangBayes_19Slides_Nhom_V4.pptx` (chỉ sửa phần ghi chú slide 1–6; slide 7–19 giữ nguyên).
Số liệu đã đối chiếu với `reports/results_summary.md`, `reports/results/key_numbers.json`, `reports/bn/expert_params.md`, `reports/eda/bn_expert_edge_support.md`, `configs/bn_expert.yaml`.
Độ dài: bản mới 925 chữ so với 985 chữ của bản cũ (cùng tốc độ nói ≈ 220 chữ/phút), nên thời lượng ≈ 4 phút 10 giây – 4 phút 25 giây, vẫn trong mức 30+45+45+45+50+50 giây của bản cũ.

Quy ước đổi từ: "bảng xác suất" thay cho CPT · "chia 5 nhóm" thay cho ngũ phân vị · "mối liên hệ" thay cho Cramér's V · "thử thay đổi một yếu tố" thay cho do() · "mô hình học máy khó giải thích" thay cho hộp đen · "lần chia dữ liệu" thay cho fold.

---

## Slide 1 – Trang bìa · Nam · ~30 giây

Kính chào Thầy và các bạn. Em là Nam, thay mặt nhóm gồm Mạnh, Nam, Khôi và Phúc, xin trình bày đồ án Project 6: dự báo khả năng tài chính cá nhân theo ngành nghề bằng Mạng Bayes.

Bài chia làm bốn phần. Em nói về bài toán và nguồn tri thức. Bạn Mạnh nói về mô hình và cách tính. Bạn Khôi trình bày chín thí nghiệm so sánh với các mô hình học máy khó giải thích. Bạn Phúc trình bày phần demo, phần LLM viết lời khuyên và kết luận.

## Slide 2 – Bài toán và chuỗi nguyên nhân – kết quả · Nam · ~45 giây

Một người có trả được nợ hay không không chỉ phụ thuộc vào các con số lúc vay. Nghề nghiệp quyết định thu nhập cao hay thấp, ổn định hay không. Ngoài ra còn có những biến cố bất ngờ như mất việc, chi phí chữa bệnh lớn, hay giá cả tăng.

Vì vậy nhóm vẽ thành một chuỗi, như trên slide: ngành và nghề dẫn đến thu nhập và độ ổn định. Cùng với các biến cố, chúng quyết định tiền có bị hụt hay không. Từ đó ra khả năng vỡ nợ.

Trên chuỗi này, nhóm làm bốn việc. Một, tính xác suất vỡ nợ và đổi thành điểm 300 đến 850. Hai, làm ngược lại: đặt mục tiêu điểm, rồi tìm cần thay đổi gì. Ba, nhờ LLM viết lời khuyên tiếng Việt và kiểm tra để không bịa số. Bốn, thử trên 307.511 hồ sơ vay thật của Home Credit.

## Slide 3 – Khác biệt so với đề tài FICO cũ · Nam · ~75 giây (dài hơn bản trước ~30 giây)

Đề tài này nối tiếp đề tài cũ là chấm điểm theo luật FICO. Vì không còn mã nguồn cũ, nhóm làm lại bộ luật FICO với 5 nhóm yếu tố, trọng số cố định 35, 30, 15, 10, 10, để làm mốc so sánh.

Điểm khác đầu tiên là cách tạo ra điểm. Ở FICO, người ta tự đặt luật: mức nào được bao nhiêu điểm, yếu tố nào nặng bao nhiêu. Các con số này cố định, không học từ dữ liệu. Ở Mạng Bayes, nhóm chỉ vẽ cấu trúc: yếu tố nào ảnh hưởng đến yếu tố nào, và mỗi mũi tên đều có lý do. Còn các con số xác suất thì máy học từ 307.511 hồ sơ thật. Điểm 300 đến 850 chỉ là bước cuối, đổi từ xác suất vỡ nợ.

Điểm khác thứ hai là cách nhìn người vay. FICO chỉ nhìn hồ sơ hiện tại, không có ngành nghề, không có biến cố. Mạng Bayes đi theo chuỗi nguyên nhân: ngành và nghề quyết định thu nhập và độ ổn định, thêm các biến cố như mất việc, bệnh nặng, lạm phát, rồi mới ra khả năng vỡ nợ.

Điểm khác thứ ba là hai lớp hiểu biết. Phần học từ dữ liệu và phần hiểu biết chuyên gia được nối bằng một cách tính riêng, để thêm biến cố vào mà không làm lệch phần đã học. Nhóm cũng ép mô hình theo lẽ thường: nợ nặng hơn thì rủi ro không được thấp đi.

Điểm khác thứ tư là khi thiếu thông tin. FICO gán sẵn mức trung bình 0,5. Mạng Bayes chỉ tính từ những gì đã biết. Cuối cùng, Mạng Bayes làm được những việc FICO không làm được: đặt mục tiêu rồi tìm điều cần thay đổi, và thử giả định như "nếu mất việc thì điểm giảm bao nhiêu".

Về kết quả, mô hình này nhỉnh hơn FICO một chút: AUC 0,715 so với 0,692, ở cả 15 trên 15 lần chia dữ liệu.

## Slide 4 – Dữ liệu và nguồn tri thức · Nam · ~45 giây

Mô hình dùng hai loại hiểu biết, và loại nào cũng có nguồn rõ ràng.

Loại thứ nhất học trực tiếp từ 307.511 hồ sơ Home Credit. Ngành và nghề được xếp theo chuẩn quốc tế: 10 nhóm ngành theo Liên Hợp Quốc, 5 nhóm nghề theo Tổ chức Lao động Quốc tế.

Loại thứ hai là hiểu biết bên ngoài về lạm phát, thất nghiệp, chi phí y tế lớn và mức thu nhập. Nhóm lấy từ World Bank, Tổ chức Y tế Thế giới và Tổng cục Thống kê Việt Nam năm 2024.

Với giới hạn nợ trên thu nhập, nhóm không chỉ trích nguồn thứ cấp. Nhóm mở thẳng văn bản gốc của cơ quan quản lý Anh, Pháp và Estonia, và đối chiếu từng số hiệu, điều khoản, ngày hiệu lực. Cả ba đều khớp.

## Slide 5 – Cấu trúc Mạng Bayes · Nam · ~50 giây

Đây là đồ thị nguyên nhân – kết quả gồm 20 nút và 35 mũi tên, nhóm đã duyệt ngày 22 tháng 11. 14 nút xanh là dữ liệu có thật, bảng xác suất học từ Home Credit. 6 nút cam là phần chuyên gia: lạm phát, chu kỳ kinh tế, mất việc, biến cố sức khỏe, chi phí sinh hoạt, và hụt dòng tiền. Phần này dữ liệu không có, nên dựa vào nguồn bên ngoài.

Nhóm còn kiểm tra xem dữ liệu có ủng hộ các mũi tên không. Chỉ số này từ 0 là không liên quan đến 1 là gắn chặt. Dữ liệu ủng hộ rõ: ngành với nghề là 0,47, ngành với độ ổn định việc làm là 0,51, điểm tín dụng bên ngoài với vỡ nợ là 0,21.

Nhưng tỷ lệ trả nợ trên thu nhập với vỡ nợ chỉ có 0,02, rất yếu, và không tăng đều. Nhóm giữ nguyên và nói thẳng. Nhóm đoán nguyên nhân là ngân hàng chỉ cho người rất an toàn vay nặng. Đây mới là giả thuyết, nhóm chưa kiểm chứng.

## Slide 6 – Con số có nguồn và con số giả định · Nam · ~55 giây

Ở slide trước, 6 nút màu cam cần có con số. Slide này nói con số lấy ở đâu, và con số nào là nhóm tự giả định.

Trước hết là các số có nguồn, trong bảng. Về lạm phát, nhóm nhìn 25 năm của Việt Nam: hơn một nửa số năm lạm phát thấp. Thất nghiệp bình thường là 1,75%. Về chữa bệnh, theo Tổ chức Y tế Thế giới, khoảng 9% người dưới 60 tuổi và 13% người từ 60 tuổi trở lên gặp khoản chi y tế quá lớn. Về thu nhập, người thu nhập cao chi tiêu ít hơn thu nhập nhiều hơn, nên chịu cú sốc tốt hơn. Nhóm lấy tỷ lệ này từ khảo sát của Tổng cục Thống kê năm 2024.

Tiếp theo là các giả định, ở khung bên dưới, chưa có dữ liệu để kiểm chứng. Ví dụ: người làm dưới một năm dễ mất việc gấp 2 lần, người làm từ 7 năm trở lên chỉ bằng 0,6 lần. Quan trọng nhất là hệ số 0,3, cho biết hụt tiền ảnh hưởng đến vỡ nợ mạnh đến đâu.

Hệ số này ảnh hưởng thế nào? Nếu không có biến cố nào, nó gần như không đổi kết quả: AUC chỉ giảm từ 0,717 xuống 0,715. Nhưng với kịch bản mất việc, chọn 0,1 thì điểm giảm khoảng 32, chọn 0,3 thì giảm khoảng 72. Vì vậy nhóm chỉ dùng phần này để xem điều gì làm điểm giảm nhiều hay ít hơn, không coi số điểm là chính xác.

Em xin mời bạn Mạnh trình bày cách học và cách tính.

---

## Những chỗ đã đổi so với bản cũ (để Nam kiểm tra nhanh)

| Slide | Đổi gì | Lý do |
|---|---|---|
| 1 | Bỏ "đại diện nhóm", "mở đầu bài báo cáo", "9 thí nghiệm đối chứng với học máy hộp đen" → "các mô hình học máy khó giải thích" | Ngắn, đỡ từ trừu tượng |
| 2 | Bỏ "Ngành, Nhóm nghề, Độ ổn định, tác động qua khả năng chống chịu"; thay bằng chuỗi 4 bước; "suy luận ngược/do()" → "đặt mục tiêu điểm rồi tìm cần thay đổi gì"; bỏ liệt kê World Bank/WHO/GSO (đã nói ở slide 4) | Trùng nguồn với slide 4; từ chuyên môn |
| 3 | "tất định", "Platt", "lấy biên chính xác", "hiệu chỉnh" → nói bằng ví dụ; thêm AUC 0,715 vs 0,692 (đúng `key_numbers.json`) | Người nghe không rành xác suất; bỏ "+0,022" vì 0,715−0,692 = 0,023 dễ gây thắc mắc do làm tròn (số chính xác 0,0222) |
| 3 (soạn lại lần 2) | Tập trung vào *cách triển khai* khác nhau: (1) luật đặt tay vs cấu trúc vẽ + xác suất học từ dữ liệu, (2) chuỗi nguyên nhân có ngành nghề và biến cố, (3) hai lớp dữ liệu + chuyên gia và ràng buộc "nợ nặng hơn không được rủi ro thấp hơn", (4) cách xử lý thiếu thông tin, (5) suy luận ngược/what-if. Số liệu chỉ còn 1 câu cuối | Theo yêu cầu: nói kỹ khác biệt, bớt số. Mọi ý đều có trong `01_gioi_thieu.md` §1.3–1.4, `03_mo_hinh.md` §3.4–3.5, `configs/fico.yaml` |
| 4 | "ISIC/ISCO/DSTI/LTI/CPT" → mô tả bằng lời; bỏ "mở trực tiếp… khớp chính xác" dài dòng | Dễ nghe |
| 5 | "Cramér's V" → "mối liên hệ 0 đến 1"; V của DSTI nói 0,02 (repo: 0,017 ở `bn_expert_edge_support.md`, 0,019 trong yaml); thêm câu "mới là giả thuyết" | Đúng Progress/Ch.2: chưa kiểm chứng giả thuyết thiên lệch chọn mẫu |
| 6 | Bỏ câu hệ số biến động ngành (có trong bảng slide); sửa câu "λ gần như không đổi độ chính xác" → nêu số thật 0,717 → 0,715; thêm "chỉ xem hướng và thứ tự" (khớp câu phản biện #6) | Tránh nói quá; Progress.md ghi λ "không hoàn toàn trung lập" |

## Khuyến nghị sửa chữ trên slide (không sửa trong file này, chỉ gợi ý)

- Slide 3, hàng cuối: ghi "+0,022 AUC" đúng số gốc (0,0222) nên giữ; khi nói miệng dùng "0,715 so với 0,692".
- Slide 6, ô cuối khung giả định: "Nút vĩ mô VN chỉ phục vụ what-if" – nên nói thêm miệng "Home Credit không rõ nước nào nên phần học từ dữ liệu không dùng số Việt Nam" nếu hội đồng hỏi (câu phản biện #7).
