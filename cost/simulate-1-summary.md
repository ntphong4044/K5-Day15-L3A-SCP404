# Tóm tắt mô phỏng simulate-1@20261128-150031

Do `python run.py simulate` sinh ra — không sửa tay. Chép bảng sang `cost/cost-estimate.md`.

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| dung_it | 32 | 1 | 2253 | 129 | 0.9 | 2.2 |
| dung_vua | 16 | 2 | 4577 | 249 | 1.9 | 4.1 |
| dung_nhieu | 2 | 3 | 6062 | 320 | 2.5 | 6.5 |

Tỉ lệ đạt dùng để tính: 17/22 (77%) — lượt run-3@20261128-144950

- Tỉ lệ đạt lấy từ lượt nhóm chọn: eval/run-3.csv (--rate-from).

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (1.000 người) | Chi phí / tháng — cơ sở (3.000 người) | Chi phí / tháng — cao (10.000 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| openai/gpt-4o-mini (vào 0.15 · ra 0.6 $/1M) | $0.00058 (≈ 15 ₫) | $0.00075 (≈ 19 ₫) | $0.00053 (≈ 14 ₫) | $1.19 (≈ 30.266 ₫) | $3.57 (≈ 90.797 ₫) | $11.92 (≈ 302.657 ₫) | $0.0012 (≈ 30 ₫) |
| gpt-6.2-sol (vào 2.0 · ra 10.0 $/1M) | $0.0081 (≈ 204 ₫) | $0.0104 (≈ 265 ₫) | $0.0074 (≈ 189 ₫) | $16.60 (≈ 421.596 ₫) | $49.79 (≈ 1.264.789 ₫) | $165.98 (≈ 4.215.962 ₫) | $0.0166 (≈ 422 ₫) |

- Chi phí / task thành công = chi phí / phiên ÷ tỉ lệ đạt. Chi phí / câu hỏi đạt = chi phí / phiên ÷ số lượt hỏi trung bình mỗi phiên (1.4) ÷ tỉ lệ đạt — tỉ lệ đạt đo theo từng câu thử.
- Token đo trên model: openai/gpt-4o-mini. Giá tính theo từng model trong bảng — model khác bộ tách token thì số token thật có thể lệch; ghi rõ "đo trên model X, tính giá model Y" trong cost/cost-estimate.md.
- Phiên lỗi (không tính vào trung bình): 0/50.
- Tỷ giá: 1 USD = 25.400 ₫ ((tự ước tính) tỷ giá quy đổi tham khảo 28/11/2026).
