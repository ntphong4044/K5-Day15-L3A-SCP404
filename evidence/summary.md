# Tổng hợp bằng chứng pain

> Điền ở guide bước 1.2 · Chấm ở rubric R1.
> Ba nguồn ngang nhau — tối thiểu **≥1 nguồn đạt ngưỡng**. Nguồn chính của nhóm: **Đào review công khai (`N = 80`)** đạt ngưỡng; nguồn kiểm lại: **Khảo sát (`n = 4`, chưa đạt ngưỡng 20)**.

## 1. Nguồn đã dùng

| Nguồn | Đạt ngưỡng? | File |
|---|---|---|
| Đào data (x/N, %, cách đếm chạy lại được, ≥5 ví dụ) | ☑ **Đạt ngưỡng** (`31/80`, `38.8%`) | `evidence/data-mining.md`, `evidence/count.py` |
| Phỏng vấn (≥3 người ngoài nhóm, đúng người dùng) | ☐ *(chưa thực hiện kịp)* | `evidence/interviews/TEMPLATE.md` |
| Khảo sát (≥20 người ngoài nhóm, đúng người dùng) | ☐ *(mới thu 4/20 phiếu — dùng làm nguồn kiểm chéo)* | `evidence/survey/results.csv`, `evidence/survey/questions.md` |

## 2. Số chính

- **Đào data (review công khai Google Play — Traveloka VN, `2026-08-01` → `2026-11-27`, xem `28/11/2026`):**
  - Tổng hợp các pain liên quan lát cắt C3 (`pain_lien_quan_c3`): **31/80 (38.8%)** — vượt ngưỡng giả thuyết ≥1/3.
  - Chi tiết theo nhãn: huỷ/đổi chuyến & mập mờ chính sách **14/80 (17.5%)** · hoàn tiền/hoàn vé chậm **12/80 (15.0%)** · kẹt tổng đài/bot AI không gặp được nhân viên **20/80 (25.0%)**.
- **Khảo sát bổ sung (`evidence/survey/results.csv`, `n = 4` người ngoài nhóm — chưa đạt ngưỡng 20):**
  - **3/4** người từng bị huỷ hoặc đổi giờ chuyến bay đột ngột (1 người chưa từng gặp).
  - Trong **3** người từng gặp sự cố: **2/3** đi cùng trẻ nhỏ / gia đình; **2/3** mất **30–90 phút** để xử lý xong (1 người 30–60 phút, 1 người 60–90 phút, 1 người 15–30 phút).
  - Khó khăn ghi nhận ở người đi cùng trẻ nhỏ (phiếu 3): chọn cả 6/6 khó khăn (không biết chuyến nào đủ chỗ cho cả gia đình, chính sách dài khó hiểu, lỡ chuyến sớm nhất khi dò, lo sợ bấm nhầm đổi/hoàn không rút lại được, gọi tổng đài chờ lâu, chờ hoàn tiền lâu).

| Phiếu khảo sát | Bối cảnh đi cùng | Đã gặp huỷ/đổi giờ? | Thời gian xử lý xong | Đang xoay xở bằng |
|---|---|---|---|---|
| S1 (27/11 19:11) | Nhóm bạn / đồng nghiệp | Có (1–6 tháng trước) | 30–60 phút | Gọi tổng đài hãng bay / app đặt vé |
| S2 (27/11 19:14) | Trẻ nhỏ / gia đình | Có (> 1 năm trước) | 60–90 phút | Nhờ đại lý / người đặt giúp xử lý |
| S3 (27/11 19:15) | Trẻ nhỏ / gia đình | Có (6–12 tháng trước) | 15–30 phút | Tự bấm đổi/hoàn trong app + gọi tổng đài |
| S4 (27/11 19:29) | — | Chưa từng gặp | — | — |

## 3. ≥5 trích dẫn hoặc ví dụ nguyên văn (có nguồn, bỏ tên)

1. *"đổi lịch khách 2 chuyến liên tục, đồi giờ bay 2 lần, nhắn tin tổng đài viên 29/10 tới 8/11 mới trả lời. Lúc cần hỗ trợ thì ko có để nút nào để có thể liên lạc được vs tổng đài viên để đc hỗ trợ gọi toàn là cuộc gọi tự động."* — Google Play Traveloka `com.traveloka.android#004` (25/11/2026 · 1★, xem 28/11/2026)
2. *"Chuyến bay của tôi bị hủy, tôi được quyền đổi lịch trình sang 1 ngày trước đó miễn phí nhưng app lựa dối khách hàng. Mail charge tôi phí 200k nhưng khi bấm thanh toán thì số tiền nhảy lên hơn 900k..."* — Google Play Traveloka `com.traveloka.android#018` (09/11/2026 · 1★, xem 28/11/2026)
3. *"Thời gian xử lý hoàn vé rất lâu nha, yêu cầu hủy vé hoàn tiền từ ngày 1 tháng 9 đến giờ vẫn chưa nhận được tiền luôn nè! Đừng nên mua dịch vụ gì cả, tổng đài gọi lúc nào cũng chỉ gặp AI, không giải quyết được vấn đề gì!"* — Google Play Traveloka `com.traveloka.android#035` (07/10/2026 · 1★, xem 28/11/2026)
4. *"Trước đây rất thích Travoloka nhưng vài năm không sử dụng, bây giờ vào dùng lại bị đặt nhầm muốn đổi chuyến bay liên lạc tổng đài trực tiếp thì không được, đưa hệ thống AI."* — Google Play Traveloka `com.traveloka.android#067` (19/08/2026 · 1★, xem 28/11/2026)
5. *"nếu liên lạc dc nhân viên hỗ trợ khá tốt nhưng để mà liên lạc dc với nhân viên nó khó hơn đào vàng, tối ngày bắt nói chuyện với trợ lý ảo, gọi tổng đài cũng trợ lý ảo nốt."* — Google Play Traveloka `com.traveloka.android#075` (12/08/2026 · 1★, xem 28/11/2026)
6. *"Tôi bị lỡ chuyến bay hãy hỗ trợ tôi"* — Câu gõ mở đầu mục chat hỗ trợ của người đi cùng trẻ nhỏ, Phiếu khảo sát S3 (`evidence/survey/results.csv`, câu 9, 27/11/2026)
7. *"Sao huỷ vé của tôi"* — Câu gõ mở đầu mục chat hỗ trợ của người đi cùng trẻ nhỏ, Phiếu khảo sát S2 (`evidence/survey/results.csv`, câu 9, 27/11/2026)

## 4. Các nguồn có khớp nhau không

- **Khớp:** Cả dữ liệu review (`31/80 = 38.8%`) lẫn khảo sát (`2/3` ca mất `30–90 phút`, `1/3` ca lỡ chuyến sớm nhất lúc dò) đều xác nhận chỗ đau thật là **mất thời gian xoay chuyến khi sự cố xảy ra, mập mờ chính sách đổi/hoàn, và kẹt ở tổng đài/bot AI không giải quyết được việc**.
- **Chỗ bổ sung / lưu ý:** Review chỉ ra rất rõ một pain mà khảo sát ít chạm tới: người dùng **ghét gặp chatbot AI trả lời vòng vo không chuyển được cho người thật** (`20/80 = 25.0%`). Điều này trực tiếp xác nhận thiết kế của nhóm: **giữ chỗ / tra cứu rõ ràng bằng AI, nhưng không tự đổi/hoàn khi chưa xác nhận và phải có nút `chuyen_nhan_vien` kèm tóm tắt ca**. Ngược lại, tỷ lệ `38.8%` từ review có độ lệch vì người đang bực mới viết review (75% mẫu là 1–3★), còn khảo sát mới chỉ có `n = 4` nên chỉ dùng để đối chiếu định tính.

## 5. Kết luận

- Giả thuyết ở `evidence/hypothesis.md`: **Đúng một phần lớn và cần tinh chỉnh thêm** — `31/80 (38.8%)` review khớp giả thuyết `≥1/3`, thời gian xử lý trong khảo sát `15–90 phút` (`2/3` ca từ `30–90 phút`), nhưng thực tế cho thấy **nỗi sợ lớn nhất của người dùng với chatbot AI là bị giữ chân vòng vo không gặp được người thật**. Vì vậy nhóm giữ nguyên lát cắt C3 nhưng nhấn mạnh nhánh **chuyển nhân viên có tóm tắt** và **chặn cứng 2 thao tác không đảo được**.
- **Điều vẫn chưa biết:** Chưa có mẫu khảo sát đủ lớn (`n ≥ 20`) hoặc phỏng vấn sâu `≥3` người để đo chính xác tần suất bị huỷ chuyến trung bình/tháng của khách đi công tác vs khách gia đình (cần ghi rõ *(tự ước tính)* khi đưa vào bảng impact và persona chi phí).
