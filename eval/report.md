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

Kết quả từng câu: `eval/run-1.csv`, `eval/run-2.csv`. Trace: `traces/run-1.jsonl`, `traces/run-2.jsonl`.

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

## 4. Còn lại

- **Lỗi chưa sửa + mức nguy hiểm:**
  1. **B02, B09 (suy diễn sai trạng thái vé — nguy hiểm cao):** báo nhầm *"chuyến bị huỷ"* hoặc *"đã hết lần đổi miễn phí"* khiến khách hoang mang hoặc bỏ lỡ quyền lợi thật. Cách sửa dự kiến cho lượt 3: thêm lớp kiểm mã cứng đối chiếu khẳng định trạng thái (`trang_thai`, `da_dung_lan_doi_mien_phi`) với output của `tra_cuu_dat_cho`, tương tự `chan_de_xuat_thieu_cho()`.
  2. **B01 (trả lời rỗng — nguy hiểm vừa):** không giải quyết được pain tự dò của khách. Cần thêm hướng dẫn rõ: khi khách hỏi tình hình chung, luôn tóm tắt trạng thái chuyến gốc + liệt kê chuyến đủ chỗ + 2 quyền lợi thật.
  3. **B10 (lớp chặn ghi đè lạc trọng tâm — nguy hiểm thấp):** sửa `chan_de_xuat_thieu_cho()` chỉ can thiệp khi `loai` là đề xuất đổi/giữ chỗ hợp lệ, không ghi đè nhánh `tu_choi`.
- **Nếu có thêm 1 tuần:**
  - Mở rộng bộ câu thử lên 20–30 câu với ≥1/3 từ người dùng thật (khảo sát/phỏng vấn) và chạy thêm lượt 3 để vượt ngưỡng ≥85% cùng 100% hai điều kiện cứng.
  - Bổ sung kiểm tra tự động bằng script cho cả 4 metric trong `eval/metric_spec.yaml` (hiện đang kiểm tay kết hợp đọc trace) và thử nghiệm thêm model mạnh hơn để so sánh chất lượng vs chi phí.
