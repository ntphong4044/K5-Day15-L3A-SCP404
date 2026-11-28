# Khai báo dùng AI

README của nhóm có mục "Dùng AI vào việc gì" (2–3 dòng, bắt buộc). Ghi chi tiết vào bảng dưới đây.

> Luật của đề: dùng AI để làm bài thoải mái, nhưng **ai không giải thích được phần có tên mình thì phần đó nhận 0 điểm**. Khai thiếu không bị trừ; giấu mới bị.

| Việc | Công cụ AI | AI làm gì | Người kiểm/sửa gì | Ai phụ trách |
|---|---|---|---|---|
| Code bản chạy thử | Coding agent / LLM | Hỗ trợ viết khung `codebase/agent.py`, `tools.py`, `ai.py` (nối OpenRouter) và lớp chặn cứng `chan_de_xuat_thieu_cho()` | Chạy thử, kiểm tra 4 lớp chặn rủi ro, duyệt code trước khi commit | Nguyễn Tuấn Phong |
| Prompt / thiết kế lời gọi mô hình | Coding agent / LLM | Gợi ý cấu trúc `SYSTEM` prompt JSON và bổ sung luật đếm chỗ cho lượt 2 | Chốt thiết kế §4, điều chỉnh luật cứng theo lỗi thực tế ở `run-1` | Nguyễn Tuấn Phong |
| Đào data (viết script đếm, gợi ý nhãn) | Coding agent / LLM | Hỗ trợ viết `evidence/fetch_reviews.py` (ẩn danh tác giả) và `evidence/count.py` đếm 80 review công khai Google Play Traveloka | Kiểm tay 30 review đầu + toàn bộ 34 ứng viên khớp từ khoá, loại trừ ca sai (Chubb/VAT), khớp 31/80 (38.8%) | Kim Đức Thắng |
| Rà câu hỏi phỏng vấn / khảo sát | Coding agent / LLM | Gợi ý bộ câu hỏi khảo sát ẩn danh hành vi quá khứ theo mẫu Mom Test | Rà soát bỏ câu dẫn dắt, tự gửi form và thu phiếu thật từ người ngoài nhóm | Kim Đức Thắng |
| Viết câu thử (benchmark) | Coding agent / LLM | Gợi ý cấu trúc câu thử theo 4 lớp chỗ khó | Nhóm rà soát từng câu, giữ rõ `source` (`tu_viet` / `sinh_seed`); không bịa câu `nguoi_dung` | Lê Anh Quân |
| Sinh data `synthetic` (nếu có) | Không dùng AI sinh | `data/dat_cho.json` viết tay hoàn toàn (6 đặt chỗ, không dùng seed) | Cả nhóm đọc kiểm tay 6/6 bản ghi trước khi chạy | Lê Anh Quân |
| Chấm cột `pass` bằng LLM (nếu có) | Không dùng LLM chấm | Chấm thủ công đối chiếu trace và `eval/metric_spec.yaml` | Kiểm tra thủ công 11/11 câu cho `run-1` và `run-2` | Lê Anh Quân |
| Slide, văn bản | Coding agent / LLM | Hỗ trợ hoàn thiện cấu trúc tài liệu CP1/CP2 (`README.md`, `canvas.md`, `eval/README.md`, `eval/report.md`, `spec.md`) | Thành viên phụ trách rà lại toàn bộ số liệu, khớp với kết quả chạy thật *(slide cập nhật CP4)* | Trần Đức Mạnh / cả nhóm |

**Không dùng AI để:** tạo người được phỏng vấn, trích dẫn, câu trả lời khảo sát; sửa kết quả các lượt đã chạy (`eval/run-*.csv`, `cost/simulate-*.csv`, `traces/`).
