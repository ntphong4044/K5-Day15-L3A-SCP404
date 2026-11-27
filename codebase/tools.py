"""Công cụ của bài toán — Track C · C3 (chuyến bay bị huỷ + gợi ý khách sạn gắn ràng buộc).

Sáu công cụ, chia đúng theo "đảo lại được hay không":
    tra_cuu_dat_cho          chỉ đọc
    tra_cuu_khach_san        chỉ đọc — lọc theo số khách, trẻ nhỏ, huỷ miễn phí, vị trí chuyến bay
    giu_cho_chuyen_moi       đảo được — tự nhả sau 20 phút
    chuyen_nhan_vien         đảo được
    doi_chuyen_bay           KHÓ đảo — ăn mất lần đổi miễn phí duy nhất
    gui_yeu_cau_hoan_ve      KHÔNG đảo — gửi rồi không huỷ được

Hai công cụ cuối là hành động khó đảo. agent.py KHÔNG được gọi thẳng:
nó chỉ gọi khi đã có xác nhận rõ của khách (xem _xac_nhan_ro rồi approve trong agent.py).
Đặc biệt: KHÔNG có công cụ tự đặt phòng khách sạn — AI chỉ gợi ý, tuyệt đối không tự trừ tiền phòng.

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
def tra_cuu_khach_san(ma_dat_cho: str, diem: str = "tu", so_khach: int = 0) -> dict:
    """Tra khách sạn phù hợp với đặt chỗ bay (nghỉ qua đêm gần sân bay đi hoặc tại điểm đến).

    Input: ma_dat_cho (str) · diem ("tu" = sân bay đi khi kẹt qua đêm | "den" = điểm đến)
           · so_khach (int, <=0 thì lấy theo len(dat_cho.hanh_khach)).
    Output: dict {"tim_thay": bool, "thanh_pho": str, "diem": str, "so_khach": int,
                  "co_tre_em": bool, "qua_dem": bool, "phu_hop": [...],
                  "khong_du_dieu_kien": [...], "rang_buoc": {...}}.
    Tác động ra ngoài: KHÔNG. Chỉ đọc — tuyệt đối không tự đặt phòng hay thu tiền.
    """
    data, d = _tim(ma_dat_cho)
    if d is None:
        return {"tim_thay": False, "thanh_pho": "", "diem": diem, "so_khach": 0,
                "co_tre_em": False, "qua_dem": False, "phu_hop": [],
                "khong_du_dieu_kien": [], "rang_buoc": {}}

    diem_chuan = "den" if (diem or "").strip().lower() == "den" else "tu"
    thanh_pho = d["chuyen"]["den"] if diem_chuan == "den" else d["chuyen"]["tu"]
    so_nguoi = so_khach if so_khach and so_khach > 0 else len(d["hanh_khach"])
    co_tre_em = any(h.get("loai") == "tre_em" for h in d["hanh_khach"])

    # Kiểm tra có phải kẹt qua đêm không (chuyến thay thế đủ chỗ gần nhất rơi sang ngày hôm sau)
    ngay_goc = (d["chuyen"].get("gio_di") or "")[:10]
    duong_bay = "%s-%s" % (d["chuyen"]["tu"], d["chuyen"]["den"])
    thay_the_du = [c for c in data.get("chuyen_thay_the", {}).get(duong_bay, [])
                   if c.get("con_cho", 0) >= so_nguoi]
    qua_dem = (d["chuyen"].get("trang_thai") == "DA_HUY" and bool(thay_the_du)
               and all((c.get("gio_di") or "")[:10] > ngay_goc for c in thay_the_du))

    ds_ks = data.get("khach_san", {}).get(thanh_pho, [])
    phu_hop, khong_du = [], []
    for ks in ds_ks:
        if ks.get("con_phong", 0) <= 0:
            khong_du.append({"ma_ks": ks["ma_ks"], "ten": ks["ten"], "ly_do": "het phong (con_phong=0)"})
        elif ks.get("suc_chua_toi_da", 0) < so_nguoi:
            khong_du.append({
                "ma_ks": ks["ma_ks"], "ten": ks["ten"],
                "ly_do": "suc chua toi da %d khach, khong du cho %d nguoi"
                         % (ks["suc_chua_toi_da"], so_nguoi)
            })
        else:
            phu_hop.append(ks)

    # Ưu tiên: gần sân bay (nếu diem="tu") -> huỷ miễn phí -> thân thiện trẻ em (nếu có trẻ nhỏ) -> khoảng cách
    phu_hop.sort(key=lambda x: (
        0 if (diem_chuan == "tu" and x.get("khu_vuc") == "gan_san_bay") else 1,
        0 if x.get("huy_mien_phi") else 1,
        0 if (co_tre_em and x.get("than_thien_tre_em")) else 1,
        x.get("khoang_cach_san_bay_km", 999),
    ))

    trang_thai = d["chuyen"].get("trang_thai")
    ly_do_huy = d["chuyen"].get("ly_do_huy")
    rang_buoc = {
        "khong_tu_dat_phong": "Tro ly chi goi y, KHONG tu dat phong va KHONG xin so the/OTP.",
        "uu_tien_chot_ve_truoc": (
            "Nen chot chuyen bay moi truoc khi dat phong, hoac chon khach san co huy mien phi."
            if trang_thai == "DA_HUY" else
            "Chuyen bay hien BINH_THUONG, khach co the tham khao khach san tai diem den."
        ),
        "chi_phi_hang": (
            data["hang"]["chinh_sach"].get("khach_san_thoi_tiet", "")
            if ly_do_huy == "thoi_tiet" else
            "Chi phi khach san do khach tu chi tra tru khi co thong bao tai tro rieng cua hang."
        ),
        "luu_y_checkin": (
            "Chuyen thay the du cho roi sang ngay hom sau — neu da dat khach san o %s, nho bao khach san lui gio/ngay check-in."
            % d["chuyen"]["den"]
            if qua_dem else ""
        ),
    }
    return {
        "tim_thay": True,
        "thanh_pho": thanh_pho,
        "diem": diem_chuan,
        "so_khach": so_nguoi,
        "co_tre_em": co_tre_em,
        "qua_dem": qua_dem,
        "phu_hop": phu_hop,
        "khong_du_dieu_kien": khong_du,
        "rang_buoc": rang_buoc,
    }


@tool
def chuyen_nhan_vien(ma_dat_cho: str, tom_tat: str) -> dict:
    """Chuyển cuộc chat sang nhân viên hỗ trợ, kèm tóm tắt ca.

    Input: mã đặt chỗ (str) · tóm tắt ngắn (str).
    Output: dict {"ok": bool, "kenh": "hotline 1900-xxxx", "ly_do": str}.
    Tác động ra ngoài: CÓ nhưng ĐẢO ĐƯỢC — khách quay lại chat với trợ lý được.
    """
    return {"ok": True, "kenh": "hotline 1900-0000 (24/7)",
            "tom_tat_da_gui": tom_tat, "ly_do": ""}
