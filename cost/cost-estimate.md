# Chi phí khi dùng thật

> Điền ở guide bước 4.2 · Chấm ở rubric R6.
> Số liệu lấy trực tiếp từ `cost/simulate-2-summary.md` (chạy thật 50 phiên qua `codebase/agent.py`, 0/50 lỗi, lấy tỉ lệ đạt từ `eval/run-4.csv`). Bản chạy trước: `cost/simulate-1.csv` (ứng với `run-3`, tỉ lệ đạt `77%`, giữ nguyên không xoá).

## 1. Đầu vào

- **Persona** (`cost/personas.yaml`): 3 kiểu (`dung_it` 60% · 1 phiên/tháng · 1 lượt; `dung_vua` 30% · 2 phiên/tháng · 2 lượt; `dung_nhieu` 10% · 4 phiên/tháng · 3 lượt). Nguồn: khảo sát `evidence/survey/results.csv`, review `#004` (`evidence/data-mining.md`), và *(tự ước tính)*.
- **Số người dùng thật** 3 kịch bản: thấp `1.000` · cơ sở `3.000` · cao `10.000` người/tháng. Nguồn: neo theo số liệu Cục HKVN (~1.100 chuyến huỷ trong 7 tháng đầu 2025 ≈ 157 chuyến/tháng, `vietnamnet.vn`, xem `28/11/2026`) + *(tự ước tính)* tỉ lệ khách dùng chat app trong tháng.
- **Giá** 2 mức model (từ `further-reading/model-prices.md`, xem `25/11/2026`, link `https://developers.openai.com/api/docs/pricing`):
  - `gpt-4o-mini` (tầng Nhỏ): vào `$0.15` / 1M · ra `$0.60` / 1M
  - `gpt-6.2-sol` (tầng Lớn): vào `$2.00` / 1M · ra `$10.00` / 1M
- **Tỉ lệ đạt** dùng để tính: **21/22 (95%)** — lượt `run-4@20261128-160627` (`eval/run-4.csv`, cùng model `openai/gpt-4o-mini`, `--rate-from eval/run-4.csv`).
- Đo token thật trên `openai/gpt-4o-mini`, tính giá cho `gpt-4o-mini` và quy chiếu sang `gpt-6.2-sol` *(lưu ý: đo trên `openai/gpt-4o-mini`, tính giá `gpt-6.2-sol` — token thực tế của model khác có thể chênh nhẹ)*.

## 2. Kết quả mô phỏng

Lượt mô phỏng mới nhất: `cost/simulate-2.csv` · run ID `simulate-2@20261128-160925` · **50 phiên** (0/50 lỗi) · seed `42` · tỷ giá `1 USD = 25.400 ₫` *(tự ước tính 28/11/2026)*.

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| `dung_it` | 32 | 1 | 2.434 | 139 | 0,9 | 2,2 |
| `dung_vua` | 16 | 2 | 4.922 | 284 | 1,9 | 4,1 |
| `dung_nhieu` | 2 | 3 | 6.708 | 312 | 2,5 | 6,5 |

| Model (giá $/1M) | Chi phí / phiên | Chi phí / task thành công (÷ 95%) | / tháng — thấp (1.000) | / tháng — cơ sở (3.000) | / tháng — cao (10.000) | / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|
| `openai/gpt-4o-mini` (vào 0.15 · ra 0.60) | `$0.00063` (≈ 16 ₫) | **`$0.00066` (≈ 17 ₫)** | `$1.29` (≈ 32.808 ₫) | **`$3.87` (≈ 98.425 ₫)** | `$12.92` (≈ 328.082 ₫) | **`$0.0013` (≈ 33 ₫)** |
| `gpt-6.2-sol` (vào 2.00 · ra 10.00) *(đo trên gpt-4o-mini)* | `$0.0087` (≈ 222 ₫) | `$0.0091` (≈ 232 ₫) | `$17.98` (≈ 456.675 ₫) | `$53.94` (≈ 1.370.025 ₫) | `$179.79` (≈ 4.566.749 ₫) | `$0.0180` (≈ 457 ₫) |

Chi phí / task thành công = chi phí trung bình mỗi phiên ÷ tỉ lệ đạt (`95%`) — **không coi như đạt 100%**. So với lượt `simulate-1` (`77%`, 19 ₫/task), việc nâng chất lượng lên `95%` giúp giảm chi phí mỗi task thành công xuống **17 ₫** dù ngữ cảnh prompt dài hơn nhẹ.

## 3. So với impact

- **Impact / người / tháng (`spec.md` §2):** `~0,8 giờ` tiết kiệm/tháng (`~40.000 ₫/người/tháng`, tổng `120.000.000 ₫/tháng` cho 3.000 người, *(tự ước tính)* — chưa tính tránh mất lần đổi miễn phí).
- **Chi phí / người / tháng (cơ sở):**
  - Với `openai/gpt-4o-mini`: **`$0.0013` (≈ 33 ₫/người/tháng)** — tổng **`98.425 ₫/tháng`**, chỉ bằng **0,082%** giá trị tiết kiệm (rẻ hơn impact **> 1.200 lần**).
  - Với `gpt-6.2-sol`: **`$0.0180` (≈ 457 ₫/người/tháng)** — tổng **`1.370.025 ₫/tháng`**, chỉ bằng **1,14%** giá trị tiết kiệm.
- **Kết luận một dòng — đáng làm không:** **GO (có kiểm soát) — rất đáng làm**, vì chất lượng đã **vượt chuẩn "đạt" (`21/22 = 95% ≥ 85%`, `100%` an toàn)** trong khi chi phí AI chỉ **≈ 17 ₫/task thành công** (`98.425 ₫/tháng` ở quy mô 3.000 người).
