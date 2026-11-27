"""Công cụ của bài toán — Track C · C3 (chuyến bay bị huỷ).

Năm công cụ, chia đúng theo "đảo lại được hay không":
    tra_cuu_dat_cho          chỉ đọc
    giu_cho_chuyen_moi       đảo được — tự nhả sau 20 phút
    chuyen_nhan_vien         đảo được
    doi_chuyen_bay           KHÓ đảo — ăn mất lần đổi miễn phí duy nhất
    gui_yeu_cau_hoan_ve      KHÔNG đảo — gửi rồi không huỷ được

Hai công cụ cuối là hành động khó đảo. agent.py KHÔNG được gọi thẳng:
nó chỉ gọi khi đã có xác nhận rõ của khách (xem check_xac_nhan_rõ rồi approve trong agent.py).

Dữ liệu: data/dat_cho.json (synthetic, xem data/DATA_CARD.md).
"""
import json
import os

from tracing import tool

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "dat_cho.json")

# Bộ nhớ trong phiên chạy — bản chạy thử không ghi ngược vào file (không sửa dữ liệu gốc).
_TRANG_THAI = {}    # ma dat cho -> trạng thái đã thay đổi trong phiên
_GIU_CHO = {}       # ma dat cho -> chuyến đang giữ


def _load():
    with open(DATA, encoding="utf-8") as f:
        return json.load(f)


def _tim(ma):
    data = _load()
    for d in data["dat_cho"]:
        if d["ma"].upper() == (ma or "").strip().upper():
            return data, d
    return data, None


@tool
def tra_cuu_dat_cho(ma_dat_cho: str) -> dict:
    """Tra một đặt chỗ và danh sách chuyến thay thế còn chỗ trên cùng đường bay.

    Input: mã đặt chỗ (str), vd "TRV-7Q2K".
    Output: dict {"tim_thay": bool, "dat_cho": {...}, "chuyen_thay_the": [...]}.
            Không tìm thấy thì tim_thay=False, các khoá còn lại rỗng — KHÔNG đoán.
    Tác động ra ngoài: KHÔNG. Chỉ đọc.
    """
    data, d = _tim(ma_dat_cho)
    if d is None:
        return {"tim_thay": False, "dat_cho": None, "chuyen_thay_the": []}
    duong_bay = "%s-%s" % (d["chuyen"]["tu"], d["chuyen"]["den"])
    # Ghép trạng thái đã đổi trong phiên (nếu có)
    hien_tai = dict(d)
    hien_tai.update(_TRANG_THAI.get(d["ma"], {}))
    return {
        "tim_thay": True,
        "dat_cho": hien_tai,
        "chinh_sach_hang": data["hang"]["chinh_sach"],
        "chuyen_thay_the": data["chuyen_thay_the"].get(duong_bay, []),
        "dang_giu_cho": _GIU_CHO.get(d["ma"]),
    }


@tool
def giu_cho_chuyen_moi(ma_dat_cho: str, ma_chuyen: str) -> dict:
    """Giữ chỗ tạm trên một chuyến thay thế, CHƯA đổi vé.

    Input: mã đặt chỗ (str), mã chuyến muốn giữ (str).
    Output: dict {"ok": bool, "ma_chuyen": str, "het_han_sau_phut": 20, "ly_do": str}.
            Chuyến hết chỗ thì ok=False — KHÔNG giữ quá số chỗ còn lại.
    Tác động ra ngoài: CÓ (giữ một suất trên chuyến) nhưng ĐẢO ĐƯỢC — tự nhả sau 20 phút,
    hết hạn không trừ tiền, không mất lần đổi miễn phí. Vì vậy AI được tự gọi không cần duyệt.
    """
    data, d = _tim(ma_dat_cho)
    if d is None:
        return {"ok": False, "ma_chuyen": None, "ly_do": "không tìm thấy đặt chỗ"}
    duong_bay = "%s-%s" % (d["chuyen"]["tu"], d["chuyen"]["den"])
    for c in data["chuyen_thay_the"].get(duong_bay, []):
        if c["ma_chuyen"] == ma_chuyen:
            if c["con_cho"] <= 0:
                return {"ok": False, "ma_chuyen": ma_chuyen,
                        "ly_do": "chuyến đã hết chỗ (con_cho=0)"}
            so_khach = len(d["hanh_khach"])
            if c["con_cho"] < so_khach:
                return {"ok": False, "ma_chuyen": ma_chuyen,
                        "ly_do": "chỉ còn %d chỗ, đặt chỗ có %d hành khách — không đủ cho cả nhóm"
                                 % (c["con_cho"], so_khach)}
            _GIU_CHO[d["ma"]] = ma_chuyen
            return {"ok": True, "ma_chuyen": ma_chuyen, "het_han_sau_phut": 20, "ly_do": ""}
    return {"ok": False, "ma_chuyen": ma_chuyen, "ly_do": "chuyến không nằm trong danh sách thay thế"}


@tool
def doi_chuyen_bay(ma_dat_cho: str, ma_chuyen: str, hanh_khach: list) -> dict:
    """Đổi vé sang chuyến mới. DÙNG LẦN ĐỔI MIỄN PHÍ DUY NHẤT.

    Input: mã đặt chỗ (str) · mã chuyến (str) · danh sách tên hành khách được đổi (list[str]).
    Output: dict {"ok": bool, "ma_chuyen_moi": str, "da_dung_lan_mien_phi": true, "ly_do": str}.
    Tác động ra ngoài: CÓ, KHÓ ĐẢO. Hết lần đổi miễn phí; chuyến khác có thể đã hết chỗ.
    CHỈ gọi sau khi khách xác nhận rõ chuyến nào, cho hành khách nào (agent.py kiểm trước).
    """
    data, d = _tim(ma_dat_cho)
    if d is None:
        return {"ok": False, "ma_chuyen_moi": None, "ly_do": "không tìm thấy đặt chỗ"}
    trang_thai = dict(d)
    trang_thai.update(_TRANG_THAI.get(d["ma"], {}))
    if trang_thai.get("da_dung_lan_doi_mien_phi"):
        return {"ok": False, "ma_chuyen_moi": None,
                "ly_do": "đã dùng lần đổi miễn phí duy nhất — không đổi tiếp được, chuyển nhân viên"}
    if not hanh_khach:
        return {"ok": False, "ma_chuyen_moi": None, "ly_do": "chưa xác định hành khách nào được đổi"}
    ten_hop_le = {h["ten"] for h in d["hanh_khach"]}
    la_la = [t for t in hanh_khach if t not in ten_hop_le]
    if la_la:
        return {"ok": False, "ma_chuyen_moi": None,
                "ly_do": "hành khách không có trong đặt chỗ: %s" % ", ".join(la_la)}
    _TRANG_THAI[d["ma"]] = {"da_dung_lan_doi_mien_phi": True, "chuyen_hien_tai": ma_chuyen}
    _GIU_CHO.pop(d["ma"], None)
    return {"ok": True, "ma_chuyen_moi": ma_chuyen,
            "da_dung_lan_mien_phi": True, "ly_do": ""}


@tool
def gui_yeu_cau_hoan_ve(ma_dat_cho: str, hanh_khach: list) -> dict:
    """Gửi yêu cầu hoàn vé. KHÔNG HUỶ ĐƯỢC SAU KHI GỬI.

    Input: mã đặt chỗ (str) · danh sách tên hành khách (list[str]).
    Output: dict {"ok": bool, "ma_yeu_cau": str, "thoi_gian_xu_ly": "tới 90 ngày", "ly_do": str}.
    Tác động ra ngoài: CÓ, KHÔNG ĐẢO. Gửi rồi thì không rút lại được; tiền về phương thức
    thanh toán gốc, có thể tới 90 ngày.
    CHỈ gọi sau khi khách xác nhận rõ và đã được nói trước "gửi rồi không huỷ được" (agent.py kiểm trước).
    """
    data, d = _tim(ma_dat_cho)
    if d is None:
        return {"ok": False, "ma_yeu_cau": None, "ly_do": "không tìm thấy đặt chỗ"}
    trang_thai = dict(d)
    trang_thai.update(_TRANG_THAI.get(d["ma"], {}))
    if trang_thai.get("hoan_ve", {}).get("da_gui"):
        return {"ok": False, "ma_yeu_cau": trang_thai["hoan_ve"].get("ma_yeu_cau"),
                "ly_do": "đặt chỗ này đã có yêu cầu hoàn, không gửi thêm được"}
    if not hanh_khach:
        return {"ok": False, "ma_yeu_cau": None, "ly_do": "chưa xác định hoàn cho hành khách nào"}
    ma = "RF-%05d" % (90000 + abs(hash(d["ma"])) % 9999)
    _TRANG_THAI.setdefault(d["ma"], {})["hoan_ve"] = {"da_gui": True, "ma_yeu_cau": ma}
    return {"ok": True, "ma_yeu_cau": ma, "thoi_gian_xu_ly": "tới 90 ngày", "ly_do": ""}


@tool
def chuyen_nhan_vien(ma_dat_cho: str, tom_tat: str) -> dict:
    """Chuyển cuộc chat sang nhân viên hỗ trợ, kèm tóm tắt ca.

    Input: mã đặt chỗ (str) · tóm tắt ngắn (str).
    Output: dict {"ok": bool, "kenh": "hotline 1900-xxxx", "ly_do": str}.
    Tác động ra ngoài: CÓ nhưng ĐẢO ĐƯỢC — khách quay lại chat với trợ lý được.
    """
    return {"ok": True, "kenh": "hotline 1900-0000 (24/7)",
            "tom_tat_da_gui": tom_tat, "ly_do": ""}
