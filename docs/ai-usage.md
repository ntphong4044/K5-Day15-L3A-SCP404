# Khai báo dùng AI

README của nhóm có mục "Dùng AI vào việc gì" (2–3 dòng, bắt buộc). Ghi chi tiết vào bảng dưới đây.

> Luật của đề: dùng AI để làm bài thoải mái, nhưng **ai không giải thích được phần có tên mình thì phần đó nhận 0 điểm**. Khai thiếu không bị trừ; giấu mới bị.

| Việc | Công cụ AI | AI làm gì | Người kiểm/sửa gì | Ai phụ trách |
|---|---|---|---|---|
| Code bản chạy thử | Coding agent / LLM | Hỗ trợ viết khung `codebase/agent.py`, `tools.py`, `ai.py` (nối OpenRouter), giao diện web `codebase/web.py`, công cụ `tra_cuu_khach_san` và các lớp chặn mã cứng (`chan_de_xuat_thieu_cho`, `chan_sai_trang_thai`, `chan_khach_san_khong_phu_hop`, `bo_sung_canh_bao_hoan_ve`, `bo_sung_hoi_hanh_khach`) | Chạy thử web/CLI, kiểm tra toàn bộ lớp chặn rủi ro bằng unit test, duyệt code trước khi commit | Nguyễn Tuấn Phong |
| Prompt / thiết kế lời gọi mô hình | Coding agent / LLM | Gợi ý cấu trúc `SYSTEM` prompt JSON, luật đếm chỗ, luật cảnh báo 3 ý hoàn vé và ràng buộc khách sạn | Chốt thiết kế §4, điều chỉnh luật cứng theo lỗi thực tế ở `run-1` → `run-3` | Nguyễn Tuấn Phong |
| Đào data (viết script đếm, gợi ý nhãn) | Coding agent / LLM | Hỗ trợ viết `evidence/fetch_reviews.py` (ẩn danh tác giả) và `evidence/count.py` đếm 80 review công khai Google Play Traveloka | Kiểm tay 30 review đầu + toàn bộ 34 ứng viên khớp từ khoá, loại trừ ca sai (Chubb/VAT), khớp `31/80 (38.8%)` | Kim Đức Thắng |
| Rà câu hỏi phỏng vấn / khảo sát | Coding agent / LLM | Gợi ý bộ 10 câu hỏi khảo sát ẩn danh hành vi quá khứ theo mẫu Mom Test và mã QR | Rà soát bỏ câu dẫn dắt, tự phát form thu 4 phiếu thật từ người ngoài nhóm và xoá cột liên hệ trước khi lưu `results.csv` | Kim Đức Thắng |
| Viết câu thử (benchmark) | Coding agent / LLM | Gợi ý cấu trúc lưới input 4 chiều và mở rộng bộ câu thử lên 22 câu (`8/22` nguồn thật từ khảo sát & review Google Play) | Nhóm rà soát từng câu, giữ rõ `source` (`nguoi_dung` / `data_that` / `tu_viet` / `sinh_seed`); không sửa chuẩn "đạt" sau CP2 | Lê Anh Quân |
| Sinh data `synthetic` (nếu có) | Không dùng AI sinh | `data/dat_cho.json` viết tay hoàn toàn (6 đặt chỗ + 9 khách sạn dựng tại 4 thành phố, không dùng seed) | Cả nhóm đọc kiểm tay toàn bộ bản ghi trước khi chạy | Lê Anh Quân |
| Chấm cột `pass` bằng LLM (nếu có) | Không dùng LLM chấm | Chấm thủ công đối chiếu trace và `eval/metric_spec.yaml` | Kiểm tra thủ công `11/11` câu cho `run-1`, `run-2` và `22/22` câu cho `run-3`, `run-4`; chấm chéo 5 câu khớp `5/5` | Lê Anh Quân |
| Slide, văn bản | Coding agent / LLM | Hỗ trợ dàn trang `slides/slides.html` → `demo-slides.pdf` và đồng bộ tài liệu (`README.md`, `canvas.md`, `eval/README.md`, `eval/report.md`, `spec.md`, `cost/cost-estimate.md`) | Thành viên phụ trách rà lại toàn bộ số liệu, bảo đảm mọi con số trên slide truy ngược được về file trong repo | Trần Đức Mạnh / cả nhóm |

**Không dùng AI để:** tạo người được phỏng vấn, trích dẫn, câu trả lời khảo sát; sửa kết quả các lượt đã chạy (`eval/run-*.csv`, `cost/simulate-*.csv`, `traces/`).
