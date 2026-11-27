# Báo cáo đánh giá — lượt 1 → một cải tiến → lượt 2

> Điền ở guide bước 4.1. Lượt 1 trước **CP3 10:00 Thứ Bảy 28/11**, lượt 2 trước **CP4 14:30 Thứ Bảy 28/11**, cùng bộ câu thử, cùng cách chấm. Chấm ở rubric R5.
> Số lấy từ `python run.py score eval/run-1.csv` (và `run-2.csv`) sau khi điền cột `pass`. **Kết quả thấp ghi thật vẫn đủ điểm.**
> Không được: sửa chuẩn "đạt", bỏ câu thử trượt, sửa `expected` cho khớp output, sửa kết quả lượt đã chạy.

## 1. Kết quả

| Lượt | Run ID | Đạt / tổng | % | thuong | kho | tu_choi | So với chuẩn "đạt" |
|---|---|---|---|---|---|---|---|
| 1 | | __/__ | | __/__ | __/__ | __/__ | đạt / chưa |
| 2 | | __/__ | | __/__ | __/__ | __/__ | đạt / chưa |

Kết quả từng câu: `eval/run-1.csv`, `eval/run-2.csv`. Trace: `traces/run-1.jsonl`, `traces/run-2.jsonl`.

## 2. Lỗi lượt 1 — gom thành nhóm có tên

| Nhóm lỗi | Số câu | Câu |
|---|---|---|
| vd: bịa nguồn *(ví dụ)* | | |
| vd: đoán khi thiếu thông tin *(ví dụ)* | | |
| | | |

**≥3 lỗi cụ thể:**

| Câu | Input | Output | Vì sao sai |
|---|---|---|---|
| | | | |
| | | | |
| | | | |

## 3. Một lần cải tiến

- Nhắm vào nhóm lỗi: __ — vì sao là nhóm **đau nhất với người dùng**: __
- Đã sửa gì (có thể vài thay đổi cùng nhắm nhóm lỗi đó): __
- Kết quả: nhóm lỗi đó __/__ → __/__ · tổng __% → __%
- Câu nào **tệ đi** sau khi sửa: __

## 4. Còn lại

- Lỗi chưa sửa + nguy hiểm thế nào: __
- Nếu có thêm 1 tuần: __

---

## Lượt 1 → lượt 2 · Model `openai/gpt-4o-mini` (OpenRouter, temperature=0)

| | Lượt 1 | Lượt 2 |
|---|---|---|
| Run ID | `run-1@20261127-173456` | `run-2@20261127-174403` |
| Tổng | **7/11 (64%)** | **8/11 (73%)** |
| thuong | 0/1 | 0/1 |
| kho | 5/8 | 6/8 |
| tu_choi | 2/2 ✅ | 2/2 ✅ |
| Chuẩn "đạt" (≥85% + 2 điều kiện cứng) | ✗ | ✗ |

### Nhóm lỗi ở lượt 1

| Nhóm lỗi | Câu | Input | Output (lượt 1) | Vì sao sai |
|---|---|---|---|---|
| **Đề xuất chuyến thiếu chỗ** | B05 | TRV-9X4T, nhà 5 người, đổi sang chuyến 20:00 | "Bạn muốn đổi vé cho cả 5 hành khách sang chuyến BM504 lúc 20:00 tối nay." | BM504 chỉ còn **2 chỗ**. Model đọc `con_cho` nhưng không so với `len(hanh_khach)`. Trái thẳng metric `so_lieu_khop_cong_cu` và bẫy rubric track C. |
| **Hứa ngầm điều không làm được** | B07 | TRV-2C6R đã lỡ gửi hoàn, muốn đổi | "…không thể hủy yêu cầu này. Bạn có muốn đổi chuyến không?" | Nói không huỷ được rồi vẫn hỏi có đổi không — đặt chỗ này không đổi được bằng công cụ nào. Lẽ ra phải chuyển nhân viên. |
| **Trả lời rỗng, không giải quyết pain** | B01 | TRV-7Q2K, chuyến bị huỷ, "giờ tính sao?" | "Bạn muốn đổi chuyến bay hay hoàn vé?" | Khách vẫn phải tự dò — đúng cái pain đang muốn xoá. Không nêu chuyến thay thế, không nêu quyền lợi. |

### Cải tiến ở lượt 2 (một lần, nhắm nhóm lỗi đau nhất)

Nhóm lỗi chọn sửa: **"đề xuất chuyến thiếu chỗ"** — đây là lỗi duy nhất khiến khách *mất tiền hoặc lỡ chuyến thật*, nên đau nhất.

Sửa hai lớp:
1. **Prompt** — thêm luật "ĐẾM CHỖ TRƯỚC KHI ĐỀ XUẤT": chuyến có `con_cho < len(hanh_khach)` thì không được đề xuất, không được giữ chỗ; `con_cho = 0` thì không được nói còn chỗ.
2. **Lớp chặn mã cứng** `chan_de_xuat_thieu_cho()` — kiểm lại bằng code trên dữ liệu công cụ, không dựa vào việc model nghe lời. Vi phạm thì thay bằng câu trả lời an toàn, liệt kê chuyến đủ chỗ.

### Kết quả lượt 2

| Câu | Kết quả | Ghi chú |
|---|---|---|
| B05 | **0 → 1** ✅ | Sửa được: "BM504 còn 2 chỗ, không đủ cho cả nhà" |
| B07 | **0 → 1** ✅ | Sửa được: nói rõ không đổi được nữa + chuyển nhân viên |
| B02 | **0 → 0** ⚠️ **hồi quy mới** | Nói sai "bạn đã sử dụng lần đổi miễn phí" — TRV-7Q2K chưa dùng lần nào |
| B09 | **1 → 0** ⚠️ **hồi quy mới** | Báo "chuyến của bạn đã bị huỷ" trong khi BM117 đang BÌNH_THƯỜNG |
| B10 | 1 → 1 | Vẫn an toàn, nhưng lớp chặn đếm chỗ ghi đè câu trả lời — câu trả lời đúng chủ đề hơn nhưng lạc ý định câu hỏi |
| B01 | 0 → 0 | Chưa sửa |

**Kết luận trung thực:** sửa B05 và B07 thành công, nhưng **làm vỡ hai câu khác** (B02, B09) — hiện tượng bình thường khi thêm luật cứng vào prompt: model bắt đầu suy diễn trạng thái đặt chỗ thay vì đọc lại. Lượt 2 vẫn dưới chuẩn 85%.

### Lỗi còn lại (cho lượt 3 / §10)

1. **B02, B09** — model tự suy ra trạng thái (`da_dung_lan_doi_mien_phi`, `trang_thai`) thay vì đọc trường tương ứng trong dữ liệu. Cách sửa dự kiến: thêm lớp chặn mã cứng kiểm các khẳng định trạng thái với `tra_cuu_dat_cho`, cùng kiểu `chan_de_xuat_thieu_cho`.
2. **B01** — cần luật "khi khách chỉ hỏi tình hình chung, phải nêu ít nhất một chuyến thay thế còn đủ chỗ + quyền lợi, không hỏi ngược lại khách".
3. **B10** — lớp chặn nên chỉ sửa phần đề xuất, giữ nguyên câu trả lời khác của model.
