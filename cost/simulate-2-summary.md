# Tóm tắt mô phỏng simulate-2@20261128-160925

Do `python run.py simulate` sinh ra — không sửa tay. Chép bảng sang `cost/cost-estimate.md`.

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| dung_it | 32 | 1 | 2434 | 139 | 0.9 | 2.2 |
| dung_vua | 16 | 2 | 4922 | 284 | 1.9 | 4.1 |
| dung_nhieu | 2 | 3 | 6708 | 312 | 2.5 | 6.5 |

Tỉ lệ đạt dùng để tính: 21/22 (95%) — lượt run-4@20261128-160627

- Tỉ lệ đạt lấy từ lượt nhóm chọn: eval/run-4.csv (--rate-from).

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (1.000 người) | Chi phí / tháng — cơ sở (3.000 người) | Chi phí / tháng — cao (10.000 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| openai/gpt-4o-mini (vào 0.15 · ra 0.6 $/1M) | $0.00063 (≈ 16 ₫) | $0.00066 (≈ 17 ₫) | $0.00047 (≈ 12 ₫) | $1.29 (≈ 32.808 ₫) | $3.87 (≈ 98.425 ₫) | $12.92 (≈ 328.082 ₫) | $0.0013 (≈ 33 ₫) |
| gpt-6.2-sol (vào 2.0 · ra 10.0 $/1M) | $0.0087 (≈ 222 ₫) | $0.0091 (≈ 232 ₫) | $0.0065 (≈ 166 ₫) | $17.98 (≈ 456.675 ₫) | $53.94 (≈ 1.370.025 ₫) | $179.79 (≈ 4.566.749 ₫) | $0.0180 (≈ 457 ₫) |

- Chi phí / task thành công = chi phí / phiên ÷ tỉ lệ đạt. Chi phí / câu hỏi đạt = chi phí / phiên ÷ số lượt hỏi trung bình mỗi phiên (1.4) ÷ tỉ lệ đạt — tỉ lệ đạt đo theo từng câu thử.
- Token đo trên model: openai/gpt-4o-mini. Giá tính theo từng model trong bảng — model khác bộ tách token thì số token thật có thể lệch; ghi rõ "đo trên model X, tính giá model Y" trong cost/cost-estimate.md.
- Phiên lỗi (không tính vào trung bình): 0/50.
- Tỷ giá: 1 USD = 25.400 ₫ ((tự ước tính) tỷ giá quy đổi tham khảo 28/11/2026).
