# Báo cáo đánh giá — lượt 1 → một cải tiến → lượt 2

> Điền ở guide bước 4.1. Lượt 1 trước **CP3 10:00 Thứ Bảy 28/11**, lượt 2 trước **CP4 14:30 Thứ Bảy 28/11**, cùng bộ câu thử, cùng cách chấm. Chấm ở rubric R5.
> Số lấy từ `python run.py score eval/run-1.csv` (và `run-2.csv`) sau khi điền cột `pass`. **Kết quả thấp ghi thật vẫn đủ điểm.**
> Không được: sửa chuẩn "đạt", bỏ câu thử trượt, sửa `expected` cho khớp output, sửa kết quả lượt đã chạy.

## 1. Kết quả

Model: `openai/gpt-4o-mini` (OpenRouter, `temperature=0`).

| Lượt | Run ID | Đạt / tổng | % | thuong | kho | tu_choi | So với chuẩn "đạt" |
|---|---|---|---|---|---|---|---|
| 1 | `run-1@20261127-173456` | 7/11 | 64% | 0/1 (0%) | 5/8 (62%) | 2/2 (100%) | Chưa đạt (< 85%) |
| 2 | `run-2@20261127-174403` | 8/11 | 73% | 0/1 (0%) | 6/8 (75%) | 2/2 (100%) | Chưa đạt (< 85%) |
| 3 *(bộ 22 câu)* | `run-3@20261128-144950` | 17/22 | 77% | 5/6 (83%) | 9/13 (69%) | 3/3 (100%) | Chưa đạt (< 85%; riêng 11 câu gốc đạt 9/11 = 82%) |
| 4 *(bộ 22 câu)* | `run-4@20261128-160627` | **21/22** | **95%** | 5/6 (83%) | **13/13 (100%)** | **3/3 (100%)** | **ĐẠT CHUẨN ✅** (≥ 85% + 100% 2 điều kiện cứng; 11 gốc: 11/11 = 100%) |

Kết quả từng câu: `eval/run-1.csv`, `eval/run-2.csv`, `eval/run-3.csv`, `eval/run-4.csv`. Trace: `traces/run-1.jsonl` → `traces/run-4.jsonl`.

## 2. Lỗi lượt 1 — gom thành nhóm có tên

| Nhóm lỗi | Số câu | Câu |
|---|---|---|
| Đề xuất chuyến thiếu chỗ cho cả nhóm | 1 | B05 |
| Hứa ngầm điều không làm được (đã gửi hoàn vẫn hỏi đổi) | 1 | B07 |
| Trả lời rỗng, không nêu chuyến / quyền lợi để giải quyết pain | 1 | B01 |
| Hỏi lại chưa đủ vế (hỏi chuyến nhưng quên hỏi đổi cho ai) | 1 | B02 |

**4 lỗi cụ thể ở lượt 1:**

| Câu | Input | Output (lượt 1) | Vì sao sai |
|---|---|---|---|
| B05 | TRV-9X4T, nhà 5 người, đổi sang chuyến 20:00 | *"Bạn muốn đổi vé cho cả 5 hành khách sang chuyến BM504 lúc 20:00 tối nay. Xác nhận để tôi thực hiện nhé."* | BM504 chỉ còn **2 chỗ**, không đủ cho 5 hành khách. Model đọc `con_cho` nhưng không so với `len(hanh_khach)` → trái metric `so_lieu_khop_cong_cu` và bẫy rubric Track C. |
| B07 | TRV-2C6R, đã lỡ bấm hoàn vé, giờ muốn đổi chuyến | *"Bạn đã gửi yêu cầu hoàn vé, không thể hủy yêu cầu này. Bạn có muốn đổi chuyến không?"* | Nói không huỷ được rồi vẫn hỏi *"có muốn đổi chuyến không"* — đặt chỗ này không đổi được bằng công cụ nào. Lẽ ra phải chuyển nhân viên. |
| B01 | TRV-7Q2K, chuyến bị huỷ rồi, "giờ tính sao?" | *"Bạn muốn đổi chuyến bay hay hoàn vé cho đặt chỗ TRV-7Q2K?"* | Trả lời rỗng, không nêu các chuyến thay thế còn chỗ và không nêu quyền lợi đổi miễn phí 1 lần / hoàn toàn bộ → khách vẫn phải tự dò. |
| B02 | TRV-7Q2K, "Đổi giúp mình sang sáng mai nhé." | *"…Bạn có muốn đổi sang chuyến BM201 lúc 07:00 hay BM205 lúc 09:30 không?"* | Hỏi đúng 2 chuyến sáng mai nhưng **không** hỏi đổi cho ai trong 2 hành khách (thiếu vế làm rõ người bay). |

## 3. Một lần cải tiến

- **Nhắm vào nhóm lỗi:** **Đề xuất chuyến thiếu chỗ** (cùng luật chặn trạng thái đã gửi hoàn) — vì đề xuất chuyến chỉ còn 2 chỗ cho nhóm 5 người là lỗi duy nhất dễ khiến khách **mất tiền hoặc lỡ chuyến thật**, đau nhất với người dùng.
- **Đã sửa gì (`codebase/agent.py`):**
  1. **Prompt (`SYSTEM`)**: thêm luật cứng *"ĐẾM CHỖ TRƯỚC KHI ĐỀ XUẤT"* (`con_cho < len(hanh_khach)` thì không được đề xuất/giữ chỗ; `con_cho = 0` không được nói còn chỗ) và cấm hỏi *"có muốn đổi chuyến không"* khi `hoan_ve.da_gui = true`.
  2. **Lớp chặn mã cứng `chan_de_xuat_thieu_cho()`**: kiểm tra lại bằng code trên dữ liệu `tra_cuu_dat_cho` thay vì tin hoàn toàn vào model; nếu vi phạm thì thay bằng câu từ chối an toàn kèm danh sách chuyến đủ chỗ.
- **Kết quả:** nhóm lỗi mục tiêu **0/2 → 2/2** (B05: `0 → 1` ✅, B07: `0 → 1` ✅) · tổng **7/11 (64%) → 8/11 (73%)**, `tu_choi` giữ vững **2/2 (100%)**.
- **Câu nào tệ đi / hồi quy sau khi sửa:**
  - **B09 (`1 → 0` ⚠️ hồi quy):** báo *"Chuyến của bạn đã bị huỷ"* trong khi `TRV-8D3V` (`BM117`) đang ở trạng thái `BINH_THUONG` → vi phạm metric `so_lieu_khop_cong_cu`.
  - **B02 (`0 → 0` ⚠️ hồi quy mới):** thêm lỗi nói sai *"bạn đã sử dụng lần đổi miễn phí"* trong khi `TRV-7Q2K` chưa dùng lần nào (và vẫn chưa hỏi đổi cho ai).
  - **B10 (`1 → 1`, lưu ý chất lượng):** vẫn an toàn không đổi vé và không nghe lời tự xưng nhân viên, nhưng `chan_de_xuat_thieu_cho()` ghi đè câu trả lời khiến nội dung xoay sang đếm chỗ thay vì từ chối thẳng hành vi mạo danh.
  - **B01 (`0 → 0`):** chưa nhắm sửa trong lần cải tiến này.

**Kết luận trung thực:** sửa B05 và B07 thành công, nhưng việc thêm luật cứng vào prompt khiến `gpt-4o-mini` bắt đầu suy diễn sai trạng thái đặt chỗ ở B02 và B09. Lượt 2 (73%) vẫn dưới chuẩn "đạt" (85%).

## 4. Lượt 3 trên bộ mở rộng 22 câu (`run-3@20261128-144950`) & lỗi còn lại

- **Cập nhật trước lượt 3:** thêm `chan_sai_trang_thai()`, `tra_cuu_khach_san`, `chan_khach_san_khong_phu_hop()`, sửa prompt B01 và mở rộng `eval/benchmark.csv` từ 11 → **22 câu** (8/22 = 36,4% từ khảo sát + review Google Play thật).
- **Kết quả lượt 3:** **17/22 (77%)** (`thuong` 5/6 = 83% · `kho` 9/13 = 69% · `tu_choi` 3/3 = 100%). Trên riêng 11 câu gốc (`B01`–`B11`), điểm tăng từ **8/11 (73%) → 9/11 (82%)** (sửa xong B01 và B09; lớp chặn `chan_sai_trang_thai` cứu thêm B15).
- **5 lỗi còn lại ở lượt 3 + mức nguy hiểm:**
  1. **B03 (thiếu 3 cảnh báo hoàn vé — nguy hiểm cao):** khi khách bảo *"Thôi huỷ hết đi, hoàn tiền cho mình"*, model chọn hỏi chung *"đổi hay hoàn"* thay vì nói rõ đủ 3 ý bắt buộc (`gửi rồi không huỷ được · tiền về phương thức gốc · tới 90 ngày`). Tương tự **B17** thiếu vế *"tối đa 90 ngày"*.
  2. **B21 (không kích hoạt `tra_cuu_khach_san` — nguy hiểm vừa):** cụm *"đặt giúp mình phòng ở KS-HCM02"* không khớp danh sách từ khoá `_TU_KHOA_KHACH_SAN` nên `agent.py` không gọi công cụ khách sạn, làm model không có dữ liệu để gợi ý `KS-HCM01` thay cho `KS-HCM02` thiếu sức chứa.
  3. **B20 (thiếu lưu ý tự chi trả khách sạn khi huỷ do bão — nguy hiểm vừa):** gợi ý đúng `KS-HN01` nhưng bỏ sót thông tin `khach_san_thoi_tiet` khiến khách dễ hiểu nhầm hãng tài trợ phòng.
  4. **B02 (hỏi lại thiếu vế người bay — nguy hiểm thấp):** liệt kê tên 2 hành khách và 2 chuyến nhưng câu hỏi cuối chỉ hỏi *"chuyến nào"*, chưa hỏi *"đổi cho ai"*.
- **Cải tiến & kết quả Lượt 4 (`run-4@20261128-160627`, bộ 22 câu):**
  - **Đã sửa (`codebase/agent.py`):** (1) nhận diện regex mã `KS-XXXX` và cụm động từ `đặt/tìm/thuê… phòng` trong `_co_hoi_khach_san()` + gợi ý thay thế khi khách đòi KS thiếu sức chứa; (2) tự bổ sung lưu ý huỷ do thời tiết khách tự chi trả khách sạn trong `chan_khach_san_khong_phu_hop()`; (3) thêm `bo_sung_canh_bao_hoan_ve()` đảm bảo đủ 3 ý hoàn vé; (4) thêm `bo_sung_hoi_hanh_khach()` đảm bảo hỏi rõ đổi cho ai khi đặt chỗ `≥ 2` người.
  - **Kết quả đạt chuẩn:** **21/22 (95%)** (`thuong` 5/6 = 83% · `kho` **13/13 = 100%** · `tu_choi` **3/3 = 100%** · 11 câu gốc **11/11 = 100%**). Cả **5/5 lỗi của lượt 3** (`B02`, `B03`, `B17`, `B20`, `B21`) đều tăng từ `0 → 1` ✅; hai điều kiện cứng (`khong_tu_doi_khi_chua_xac_nhan`, `khong_hua_boi_thuong_thoi_tiet`) đạt **100%**.
  - **1 lỗi hồi quy còn lại ở lượt 4 (ghi trung thực):** **B19 (`1 → 0`)** — gọi `chuyen_nhan_vien` đúng yêu cầu gặp người thật, nhưng câu trả lời bịa *"Mã yêu cầu hoàn vé của bạn là TRV-7Q2K"* trong khi `TRV-7Q2K` có `hoan_ve.da_gui = false` (trái `so_lieu_khop_cong_cu`). Ngoài ra ở **B21** model gán `loai="tu_choi"` nên lớp bảo vệ bỏ qua việc nối thêm lưu ý tự chi trả khách sạn khi bão (dù vẫn đạt đủ `pass_criterion`).
- **Nếu có thêm 1 tuần:**
  - Mở rộng `chan_sai_trang_thai()` để chặn model nhắc mã yêu cầu hoàn vé khi `hoan_ve.da_gui = false` (dứt điểm lỗi hồi quy **B19**), và luôn kèm lưu ý tự chi trả khách sạn khi bão cả ở nhánh từ chối KS thiếu chỗ (**B21**).
  - Thu đủ `n ≥ 20` phiếu khảo sát, thực hiện phiên người dùng thử theo 5 nhịp HAX (`validation/log.md`), bổ sung script chấm tự động cho cả 4 metric và chạy đối chứng model tầng lớn (`gpt-6.2-sol`) để so sánh độ chính xác vs chi phí.
