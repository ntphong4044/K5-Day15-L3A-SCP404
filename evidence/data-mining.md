# Đào data — cách đếm và kết quả (Review công khai Google Play)

> Điền ở guide bước 1.2. Script chạy lại được: `evidence/fetch_reviews.py` (tải mẫu ẩn danh) và `evidence/count.py` (gắn nhãn & đếm).
> Không chép tên người viết review, mỗi ví dụ trích tối đa 2 câu, có link nguồn và ngày xem.

## 1. Cách đếm — viết TRƯỚC khi chạy

- **Data dùng:** 80 review mới nhất (mọi mức sao 1–5★, không lọc riêng sao thấp) của ứng dụng **Traveloka** trên Google Play Việt Nam (`com.traveloka.android`), từ ngày `2026-08-01` đến `2026-11-27`.
  - Link nguồn: `https://play.google.com/store/apps/details?id=com.traveloka.android&hl=vi&gl=VN` · Ngày xem/tải: `28/11/2026`.
  - *(Lưu ý: nhóm thử tải thêm Vietnam Airlines `com.vietnamairlines.uc` và VietJet Air `com.vietjetair.vietjet` bằng cùng API nhưng cửa hàng trả về 0 review VN công khai qua endpoint này nên mẫu chính giữ 80 review Traveloka).*
- **Đếm gì:** số review nhắc trực tiếp các pain liên quan tới lát cắt **C3 (xử lý huỷ/đổi chuyến bay & hỗ trợ khẩn cấp)**, gồm 3 nhãn định nghĩa trước:
  1. `huy_doi_chuyen`: nhắc sự cố huỷ chuyến, đổi lịch/giờ bay, đổi vé hoặc không rõ chính sách đổi/huỷ chuyến bay.
  2. `hoan_tien_lau`: phản ánh thủ tục/thời gian hoàn vé, hoàn tiền chậm hoặc điều kiện hoàn không rõ ràng.
  3. `ket_ho_tro_cskh`: kẹt không liên hệ được CSKH/tổng đài hoặc bị bot/trợ lý ảo chặn không chuyển tới nhân viên (chỉ tính với review 1–3★).
  - Loại trừ rõ ràng các review nhắc lỗi khác dù có chữ "liên hệ/hỗ trợ" (ví dụ: mua bảo hiểm Chubb, lỗi hoá đơn VAT, đổi SĐT, voucher Phúc Long, đặt khách sạn đơn lẻ).
- **Mẫu số là gì:** `N = 80` (toàn bộ 80 review mới nhất đã tải và gắn nhãn, **kể cả review 4–5★ và review không liên quan**).
- **Script:** `python evidence/count.py` (đọc `evidence/reviews_raw.json` đã bỏ hoàn toàn tên tác giả).

## 2. Đọc trước, đếm sau

Đã đọc thử 30 review đầu và kiểm lại toàn bộ 34 ứng viên khớp từ khoá. Các *kiểu* hành vi/vấn đề thấy được:
- Khách bị hãng/app đổi giờ bay hoặc huỷ chuyến liên tục nhưng không rõ chính sách miễn phí hay phí phát sinh (`#004`, `#005`, `#018`, `#067`, `#070`).
- Khách gửi yêu cầu huỷ/hoàn tiền nhưng phải chờ nhiều tuần đến hơn 1 tháng, hoặc bị hoàn bằng tín dụng du lịch không dùng được (`#011`, `#035`, `#042`, `#044`, `#078`).
- Khi sự cố xảy ra sát giờ bay, khách gọi tổng đài hoặc chat app đều kẹt ở trả lời tự động / AI, không chuyển được sang nhân viên (`#004`, `#007`, `#062`, `#069`, `#075`).

## 3. Kết quả (`python evidence/count.py`)

| Đếm gì | x / N | % | Ghi chú |
|---|---:|---:|---|
| Review mức 1–3★ trong mẫu ngẫu nhiên theo thời gian | 60 / 80 | 75.0% | Mẫu không lọc sao trước (1★: 57, 2★: 1, 3★: 2, 4★: 2, 5★: 18) |
| **`pain_lien_quan_c3`** *(thuộc ít nhất 1 trong 3 nhãn dưới)* | **31 / 80** | **38.8%** | **Vượt ngưỡng giả thuyết ≥1/3 (33.3%)** |
| — Nhãn `huy_doi_chuyen` | 14 / 80 | 17.5% | Bị huỷ/đổi lịch, không hỗ trợ đổi vé, mập mờ phí đổi |
| — Nhãn `hoan_tien_lau` | 12 / 80 | 15.0% | Chờ hoàn tiền hàng tháng, hoàn bằng tín dụng không dùng được |
| — Nhãn `ket_ho_tro_cskh` | 20 / 80 | 25.0% | Kẹt tổng đài/bot AI không gặp được nhân viên hỗ trợ |

## 4. ≥5 ví dụ cụ thể (trích ≤2 câu/review, ẩn danh, Google Play Traveloka · xem 28/11/2026)

1. **`com.traveloka.android#004`** *(2026-11-25 · 1★)*: *"đổi lịch khách 2 chuyến liên tục, đồi giờ bay 2 lần, nhắn tin tổng đài viên 29/10 tới 8/11 mới trả lời. Lúc cần hỗ trợ thì ko có để nút nào để có thể liên lạc được vs tổng đài viên để đc hỗ trợ gọi toàn là cuộc gọi tự động."*
2. **`com.traveloka.android#018`** *(2026-11-09 · 1★)*: *"Chuyến bay của tôi bị hủy, tôi được quyền đổi lịch trình sang 1 ngày trước đó miễn phí nhưng app lựa dối khách hàng. Mail charge tôi phí 200k nhưng khi bấm thanh toán thì số tiền nhảy lên hơn 900k, gọi cskh phải chọn mục khác, nếu chọn mục hỗ trợ đúng chuyến bay đó thì sẽ không có nhân viên bắt máy mà chỉ có tin nhắn vô thưởng vô phạt bảo chờ."*
3. **`com.traveloka.android#035`** *(2026-10-07 · 1★)*: *"Thời gian xử lý hoàn vé rất lâu nha, yêu cầu hủy vé hoàn tiền từ ngày 1 tháng 9 đến giờ vẫn chưa nhận được tiền luôn nè! Đừng nên mua dịch vụ gì cả, tổng đài gọi lúc nào cũng chỉ gặp AI, không giải quyết được vấn đề gì!"*
4. **`com.traveloka.android#067`** *(2026-08-19 · 1★)*: *"Trước đây rất thích Travoloka nhưng vài năm không sử dụng, bây giờ vào dùng lại bị đặt nhầm muốn đổi chuyến bay liên lạc tổng đài trực tiếp thì không được, đưa hệ thống AI. Muốn hoàn tiền thì chơi chiêu ép chỉ được hủy hoàn tiền khi do lỗi của bên máy bay, đổi lịch bay thì vé mới chênh lệch có 59k mà bắt đóng phí dịch vụ 45k thêm phí hãng bay 1.442k, trong khi phí đổi lịch bay của hãng chỉ có 360k đối với vé phổ thông tiết kiệm."*
5. **`com.traveloka.android#070`** *(2026-08-17 · 1★)*: *"Trải nghiệm TỆ với dịch vụ của traveloka, cụ thể là đổi lịch bay: Mình gửi yêu cầu đổi lịch, được thông báo là sẽ gửi thông báo về phí đổi sau 1h, sau 2h nhân viên gọi báo k đổi đc, m phải tự liên hệ hãng bay (với lí do là thay đổi chính sách, cần thực hiện với hãng hàng k). Kết quả là 2 bên đá bóng qua lại, tiêng người mua tự bỏ mà đặt vé mới, sẽ k bh mua của bọn này."*
6. **`com.traveloka.android#007`** *(2026-11-23 · 1★)*: *"Xuất vé xong tới ngày check-in thì hãng báo mã đặt chỗ không tồn tại là sao????? Cần gấp mà nhắn tin hay gọi gì cũng gặp mấy con AI trả lời, nhắn fanpage rồi threads cũng im re không thấy phản hồi."*
7. **`com.traveloka.android#075`** *(2026-08-12 · 1★)*: *"cơ sở CSKH tệ hại nhất từng biết. nếu liên lạc dc nhân viên hỗ trợ khá tốt nhưng để mà liên lạc dc với nhân viên nó khó hơn đào vàng, tối ngày bắt nói chuyện với trợ lý ảo, gọi tổng đài cũng trợ lý ảo nốt."*

## 5. Giới hạn của data

- Người viết review trên cửa hàng ứng dụng thường thiên về nhóm đang gặp sự cố bực xúc (75.0% mẫu là 1–3★ dù đã lấy 80 review mới nhất mọi mức sao), nên tỉ lệ **38.8%** không đại diện cho tỉ lệ gặp sự cố trên tổng mọi chuyến bay bình thường.
- Review cho biết khách **gặp lỗi gì và bị kẹt ở đâu**, nhưng không ghi chi tiết hoàn cảnh đi cùng con nhỏ hay thao tác bấm qua từng màn hình mất bao nhiêu phút.
- → **Kiểm lại bằng nguồn thứ hai:** khảo sát thực tế (`evidence/survey/results.csv`, hiện mới có `n = 4` phiếu — cần ghi nhận trung thực là chưa đủ ngưỡng 20 phiếu).
