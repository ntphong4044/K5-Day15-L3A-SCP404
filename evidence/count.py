"""Script đếm bằng chứng pain trên tập N=80 review công khai Google Play VN của Traveloka.
Chạy lại: python evidence/count.py
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
RAW_FILE = os.path.join(HERE, "reviews_raw.json")

# Định nghĩa nhãn (1 câu/nhãn, khớp mô tả trong evidence/data-mining.md):
# - huy_doi_chuyen: nhắc trực tiếp sự cố huỷ chuyến, đổi lịch/giờ bay, đổi vé hoặc chính sách đổi/huỷ chuyến bay.
# - hoan_tien_lau: phàn nàn thủ tục/thời gian hoàn vé, hoàn tiền chậm, trừ phí/hoàn tín dụng bất ngờ.
# - ket_ho_tro_cskh: kẹt không liên hệ được tổng đài/CSKH hoặc bị bot AI chặn không chuyển nhân viên.
# - pain_lien_quan_c3: thuộc ít nhất 1 trong 3 nhãn trên (đều là phần việc của lát cắt C3).
# - khong_lien_quan: khen ngợi chung hoặc lỗi khác (ví dụ voucher, khách sạn, đăng nhập, giá vé).

KW_HUY_DOI = [
    "hủy chuyến", "huỷ chuyến", "đổi lịch", "đồi giờ bay", "đổi giờ bay",
    "đổi chuyến", "đổi vé", "lịch bay", "lỡ chuyến", "hủy vé", "huỷ vé",
    "tự đỗi lịch bay", "thay đổi ngày giờ chuyến bay",
]
KW_HOAN_TIEN = [
    "hoàn tiền", "hoàn vé", "hoàn trả",
]
KW_CSKH = [
    "cskh", "tổng đài", "nhân viên", "tư vấn viên", "hỗ trợ", "support",
    "trợ lý ảo", "mấy con ai", "hệ thống ai", "liên lạc", "liên hệ", "bot",
]
KW_KHAC_LOAI = [
    "voucher phúc long", "traveloka point", "đổi số đt",
    "khách sạn 1 ngày", "bảo hiểm toàn diện chubb", "không xuất hoá đơn",
]


def label_review(r):
    low = (r.get("text") or "").lower()
    if any(k in low for k in KW_KHAC_LOAI):
        return set()
    labels = set()
    if any(k in low for k in KW_HUY_DOI):
        labels.add("huy_doi_chuyen")
    if any(k in low for k in KW_HOAN_TIEN):
        labels.add("hoan_tien_lau")
    if any(k in low for k in KW_CSKH) and r.get("rating", 5) <= 3:
        labels.add("ket_ho_tro_cskh")
    return labels


def main():
    with open(RAW_FILE, encoding="utf-8") as f:
        rows = json.load(f)
    n = len(rows)
    counts = {
        "huy_doi_chuyen": 0,
        "hoan_tien_lau": 0,
        "ket_ho_tro_cskh": 0,
        "pain_lien_quan_c3": 0,
        "rating_1_3": 0,
    }
    for r in rows:
        if r.get("rating", 5) <= 3:
            counts["rating_1_3"] += 1
        labs = label_review(r)
        for k in ("huy_doi_chuyen", "hoan_tien_lau", "ket_ho_tro_cskh"):
            if k in labs:
                counts[k] += 1
        if labs:
            counts["pain_lien_quan_c3"] += 1

    print(f"Mau so N = {n} review moi nhat (moi muc sao) · {min(r['date'] for r in rows)} -> {max(r['date'] for r in rows)}")
    print(f"Review 1-3 sao: {counts['rating_1_3']}/{n} ({counts['rating_1_3']/n*100:.1f}%)")
    for k in ("pain_lien_quan_c3", "huy_doi_chuyen", "hoan_tien_lau", "ket_ho_tro_cskh"):
        c = counts[k]
        print(f"  - {k}: {c}/{n} ({c/n*100:.1f}%)")


if __name__ == "__main__":
    main()
