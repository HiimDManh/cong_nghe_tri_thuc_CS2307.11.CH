<!-- sinh tự động bởi `python -m src.cli eval tables` – không sửa tay -->
**Bảng 11 – Chấm tay lời khuyên LLM (rubric 1–5)**

| provider          |   n_ho_so |   dung_du_kien_1_5 |   de_hieu_1_5 |   huu_ich_1_5 |   n_dong_cham |   n_nguoi_cham |   dung_khi_auto_dat |   dung_khi_auto_khong_dat |
|:------------------|----------:|-------------------:|--------------:|--------------:|--------------:|---------------:|--------------------:|--------------------------:|
| groq:gpt-oss-120b |        50 |               2.59 |          3.65 |          3.88 |            60 |              3 |                3.04 |                      1.45 |
| groq:qwen3.8-27b  |        50 |               4.71 |          4.83 |          4.5  |            60 |              3 |                4.73 |                      4.33 |
| template          |        50 |               4.8  |          3.97 |          4.11 |            60 |              3 |                4.8  |                    nan    |

_Mỗi (hồ sơ, nguồn) lấy TB các người chấm trước rồi TB theo nguồn; dòng bị cờ điền đồng loạt không tính (xem bảng kiểm tra người chấm). dung_khi_auto_dat / _khong_dat: điểm 'đúng dữ kiện' TB khi bộ kiểm tra tự động (Bảng 10) đánh giá đạt / không đạt._

**Bảng 11b – Độ đồng thuận trên hồ sơ chấm chung (Krippendorff α, thang khoảng)**

| cap       | tieu_chi         |   n_muc |   alpha |   lech_tb |   trung_khop |   lech_le_1 |
|:----------|:-----------------|--------:|--------:|----------:|-------------:|------------:|
| tất cả    | dung_du_kien_1_5 |      15 |   0.499 |   nan     |      nan     |     nan     |
| Khoi–Nam  | dung_du_kien_1_5 |      15 |   0.131 |     0.733 |        0.533 |       0.8   |
| Khoi–Phúc | dung_du_kien_1_5 |      15 |   0.157 |     0.867 |        0.467 |       0.8   |
| Nam–Phúc  | dung_du_kien_1_5 |      15 |   0.952 |     0.133 |        0.867 |       1     |
| tất cả    | de_hieu_1_5      |      15 |  -0.048 |   nan     |      nan     |     nan     |
| Khoi–Nam  | de_hieu_1_5      |      15 |  -0.595 |     0.867 |        0.267 |       0.867 |
| Khoi–Phúc | de_hieu_1_5      |      15 |  -0.45  |     0.8   |        0.333 |       0.867 |
| Nam–Phúc  | de_hieu_1_5      |      15 |   0.762 |     0.2   |        0.8   |       1     |
| tất cả    | huu_ich_1_5      |      15 |   0.194 |   nan     |      nan     |     nan     |
| Khoi–Nam  | huu_ich_1_5      |      15 |  -0.208 |     0.533 |        0.533 |       0.933 |
| Khoi–Phúc | huu_ich_1_5      |      15 |  -0.033 |     0.733 |        0.333 |       0.933 |
| Nam–Phúc  | huu_ich_1_5      |      15 |   0.619 |     0.333 |        0.667 |       1     |

_alpha: 1 = đồng thuận hoàn toàn, 0 = như ngẫu nhiên, < 0 = bất đồng có hệ thống. lech_tb: độ lệch tuyệt đối TB; trung_khop / lech_le_1: tỷ lệ mục cho cùng điểm / lệch ≤ 1 điểm._

**Bảng 11c – Kiểm tra chất lượng người chấm**

| nguoi_cham   |   n_dong |   n_ho_so |   n_dong_bi_co |   n_co_ghi_chu |   n_auto_so_ngoai_du_kien |   n_cham_dung_ge4_khi_auto_bao_so_ngoai |   dung_tb_khi_auto_bao_so_ngoai |
|:-------------|---------:|----------:|---------------:|---------------:|--------------------------:|----------------------------------------:|--------------------------------:|
| Khoi         |       15 |         5 |              0 |              0 |                         1 |                                       1 |                            4    |
| Nam          |      105 |        35 |              0 |             55 |                         7 |                                       0 |                            1.29 |
| Phúc         |       60 |        20 |              0 |             28 |                         6 |                                       0 |                            1    |

_n_dong_bi_co: dòng thuộc khối hồ sơ riêng (≥ 10 hồ sơ) mà mọi nguồn, mọi tiêu chí đều cùng một điểm (luật cố định trong `configs/llm.yaml`). n_cham_dung_ge4_khi_auto_bao_so_ngoai: số lần cho 'đúng dữ kiện' ≥ 4 dù bộ tự động thấy con số không có trong dữ kiện (rubric quy định 1 điểm)._
