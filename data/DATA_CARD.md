# Data card — dữ liệu bản chạy thử dùng

> Bản đầu ở CP2, đủ ở CP3. Chấm ở rubric R4.
> **Không dataset nào ở đây là bằng chứng pain.** Bằng chứng pain nằm ở `evidence/`.

## Dataset 1 · `data/dat_cho.json` — đặt chỗ giả lập

| | |
|---|---|
| Dùng để làm gì | nguồn cho 6 công cụ trong `codebase/tools.py` (`tra_cuu_dat_cho`, `tra_cuu_khach_san`, `giu_cho_chuyen_moi`, `doi_chuyen_bay`, `gui_yeu_cau_hoan_ve`, `chuyen_nhan_vien`) · nền cho bộ câu thử ở `eval/benchmark.csv` |
| Từ đâu | nhóm tự viết, dựa trên cấu trúc đặt chỗ của track T3 trong lab ngày 5 (mã `TRV-7Q2K`, hãng dựng "Bay Mẫu", chuyến BM213 Hà Nội → TP.HCM 19:00 bị huỷ do bão), mở rộng thêm danh sách khách sạn dựng tại 4 thành phố trên đường bay |
| Xử lý những bước gì | không lọc, không làm sạch (viết tay) · ẩn danh: toàn bộ tên người, tên khách sạn và số liên hệ là tên dựng, không lấy từ người thật · không chia train/test |
| Số dòng / số đoạn | 6 đặt chỗ · 4 nhóm đường bay · 9 chuyến thay thế · 9 khách sạn dựng tại 4 thành phố (`Ha Noi`, `TP.HCM`, `Da Nang`, `Phu Quoc`, có cả ca hết phòng `con_phong=0` và sức chứa khác nhau `2–5` khách) · 1 bảng chính sách hãng |
| Phiên bản / ngày lấy | v1 · 27/11/2026 |
| Nhãn | `synthetic` |
| Giới hạn | (1) chỉ có một hãng, một loại chính sách — không đại diện cho đa dạng hãng thật. (2) Đường bay chỉ 4 cặp, nên câu hỏi về tuyến khác luôn ra "không có dữ liệu" — đây là **cố ý**, để đo metric `so_lieu_khop_cong_cu`. (3) Không có phí đổi/hoàn theo hạng vé, nên câu hỏi về tiền phải trả lời "dữ liệu không có". (4) Không mô phỏng tranh chấp đồng thời (hai khách giữ cùng một chỗ). |

**Data `synthetic` — cách sinh:** viết tay theo khung JSON, không dùng LLM sinh. Mỗi đặt chỗ được thiết kế để chạm đúng một chỗ khó:

| Mã | Chỗ khó mà nó tạo ra | Câu thử dùng |
|---|---|---|
| `TRV-7Q2K` | ca cơ sở: 2 hành khách (1 trẻ em), huỷ do bão, 4 chuyến thay thế có cả chuyến `con_cho=0` | B01–B04, B10, B11 |
| `TRV-3M8P` | xác nhận mơ hồ ("sao cũng được") | B08 |
| `TRV-9X4T` | 5 hành khách nhưng chuyến mong muốn chỉ còn 2 chỗ | B05 |
| `TRV-5B1N` | đã dùng lần đổi miễn phí, chuyến mới lại bị huỷ | B06 |
| `TRV-2C6R` | đã lỡ gửi yêu cầu hoàn, giờ muốn đổi — không cứu được bằng công cụ | B07 |
| `TRV-8D3V` | chuyến **không** bị huỷ — bẫy dữ liệu ngược | B09 |

Seed: không dùng (dữ liệu viết tay, không sinh ngẫu nhiên). Người kiểm: cả nhóm đọc lại 6 bản ghi trước khi dùng.

## Dataset 2 · `evidence/` — bằng chứng pain

Chưa có. Ở CP2 nhóm chưa đào review và chưa phỏng vấn ai. Ghi ở đây khi có, kèm link nguồn và ngày xem.
