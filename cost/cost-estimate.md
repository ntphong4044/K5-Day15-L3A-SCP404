# Chi phí khi dùng thật

> Điền ở guide bước 4.2 · Chấm ở rubric R6.
> Số liệu lấy trực tiếp từ `cost/simulate-1-summary.md` (chạy thật 50 phiên qua `codebase/agent.py`, 0/50 lỗi).

## 1. Đầu vào

- **Persona** (`cost/personas.yaml`): 3 kiểu (`dung_it` 60% · 1 phiên/tháng · 1 lượt; `dung_vua` 30% · 2 phiên/tháng · 2 lượt; `dung_nhieu` 10% · 4 phiên/tháng · 3 lượt). Nguồn: khảo sát `evidence/survey/results.csv`, review `#004` (`evidence/data-mining.md`), và *(tự ước tính)*.
- **Số người dùng thật** 3 kịch bản: thấp `1.000` · cơ sở `3.000` · cao `10.000` người/tháng. Nguồn: neo theo số liệu Cục HKVN (~1.100 chuyến huỷ trong 7 tháng đầu 2025 ≈ 157 chuyến/tháng, `vietnamnet.vn`, xem `28/11/2026`) + *(tự ước tính)* tỉ lệ khách dùng chat app trong tháng.
- **Giá** 2 mức model (từ `further-reading/model-prices.md`, xem `25/11/2026`, link `https://developers.openai.com/api/docs/pricing`):
  - `gpt-4o-mini` (tầng Nhỏ): vào `$0.15` / 1M · ra `$0.60` / 1M
  - `gpt-6.2-sol` (tầng Lớn): vào `$2.00` / 1M · ra `$10.00` / 1M
- **Tỉ lệ đạt** dùng để tính: **17/22 (77%)** — lượt `run-3@20261128-144950` (`eval/run-3.csv`, cùng model `openai/gpt-4o-mini`).
- Đo token thật trên `openai/gpt-4o-mini`, tính giá cho `gpt-4o-mini` và quy chiếu sang `gpt-6.2-sol` *(lưu ý: đo trên `openai/gpt-4o-mini`, tính giá `gpt-6.2-sol` — token thực tế của model khác có thể chênh nhẹ)*.

## 2. Kết quả mô phỏng

Lượt mô phỏng: `cost/simulate-1.csv` · run ID `simulate-1@20261128-150031` · **50 phiên** (0/50 lỗi) · seed `42` · tỷ giá `1 USD = 25.400 ₫` *(tự ước tính 28/11/2026)*.

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| `dung_it` | 32 | 1 | 2.253 | 129 | 0,9 | 2,2 |
| `dung_vua` | 16 | 2 | 4.577 | 249 | 1,9 | 4,1 |
| `dung_nhieu` | 2 | 3 | 6.062 | 320 | 2,5 | 6,5 |

| Model (giá $/1M) | Chi phí / phiên | Chi phí / task thành công | / tháng — thấp (1.000) | / tháng — cơ sở (3.000) | / tháng — cao (10.000) | / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|
| `openai/gpt-4o-mini` (vào 0.15 · ra 0.60) | `$0.00058` (≈ 15 ₫) | `$0.00075` (≈ 19 ₫) | `$1.19` (≈ 30.266 ₫) | `$3.57` (≈ 90.797 ₫) | `$11.92` (≈ 302.657 ₫) | `$0.0012` (≈ 30 ₫) |
| `gpt-6.2-sol` (vào 2.00 · ra 10.00) *(đo trên gpt-4o-mini)* | `$0.0081` (≈ 204 ₫) | `$0.0104` (≈ 265 ₫) | `$16.60` (≈ 421.596 ₫) | `$49.79` (≈ 1.264.789 ₫) | `$165.98` (≈ 4.215.962 ₫) | `$0.0166` (≈ 422 ₫) |

Chi phí / task thành công = chi phí trung bình mỗi phiên ÷ tỉ lệ đạt (`77%`).

## 3. So với impact

- **Impact / người / tháng (`spec.md` §2):** `~0,8 giờ` tiết kiệm/tháng (`~40.000 ₫/người/tháng`, tổng `120.000.000 ₫/tháng` cho 3.000 người, *(tự ước tính)* — chưa tính tránh mất lần đổi miễn phí).
- **Chi phí / người / tháng (cơ sở):**
  - Với `openai/gpt-4o-mini`: **`$0.0012` (≈ 30 ₫/người/tháng)** — tổng **`90.797 ₫/tháng`**, chỉ bằng **0,076%** giá trị tiết kiệm.
  - Với `gpt-6.2-sol`: **`$0.0166` (≈ 422 ₫/người/tháng)** — tổng **`1.264.789 ₫/tháng`**, chỉ bằng **1,05%** giá trị tiết kiệm.
- **Kết luận một dòng — đáng làm không:** **Rất đáng làm về mặt chi phí** (chi phí AI chỉ ~19 ₫/task thành công với `gpt-4o-mini` hoặc ~265 ₫ với `gpt-6.2-sol`), nhưng sản phẩm chỉ nên **Iterate (sửa 5 lỗi ở lượt 3 để đạt ≥85%) rồi Go** vì tỉ lệ đạt hiện tại mới ở mức **77%**.
