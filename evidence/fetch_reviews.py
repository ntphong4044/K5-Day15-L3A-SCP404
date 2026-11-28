"""Tải review công khai mới nhất (mọi mức sao) từ Google Play VN để đào bằng chứng pain Track C.
Tự động bỏ tên tác giả (chỉ giữ app, ngày, số sao, nội dung, link nguồn) theo luật ẩn danh dữ liệu.
"""
import datetime
import json
import os
import urllib.parse
import urllib.request

APPS = [
    ("Traveloka", "com.traveloka.android"),
    ("Vietnam Airlines", "com.vietnamairlines.uc"),
    ("VietJet Air", "com.vietjetair.vietjet"),
]

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_FILE = os.path.join(OUT_DIR, "reviews_raw.json")


def fetch_google_play_reviews(app_name, pkg, pages=2, per_page=40):
    rows = []
    token = None
    url = "https://play.google.com/_/PlayStoreUi/data/batchexecute?rpcids=oCPfdb&hl=vi&gl=VN"
    link = f"https://play.google.com/store/apps/details?id={pkg}&hl=vi&gl=VN"
    for _ in range(pages):
        pag = [per_page, None, token] if token else [per_page]
        payload = json.dumps([None, [2, 2, pag, None, []], [pkg, 7]])
        body = urllib.parse.urlencode({"f.req": json.dumps([[["oCPfdb", payload, None, "generic"]]])}).encode()
        req = urllib.request.Request(
            url,
            data=body,
            headers={"User-Agent": "Mozilla/5.0", "Content-Type": "application/x-www-form-urlencoded"},
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            txt = resp.read().decode("utf-8")
        lines = [l for l in txt.splitlines() if "wrb.fr" in l]
        if not lines:
            break
        data = json.loads(json.loads(lines[0])[0][2])
        items = (data[0] or []) if data and len(data) > 0 else []
        if not items:
            break
        for item in items:
            ts = item[5][0] if item[5] and len(item[5]) > 0 else None
            date_str = datetime.datetime.fromtimestamp(ts).strftime("%Y-%m-%d") if ts else ""
            rows.append({
                "id": f"{pkg}#{len(rows)+1:03d}",
                "app": app_name,
                "pkg": pkg,
                "date": date_str,
                "rating": int(item[2]),
                "text": (item[4] or "").strip(),
                "source_url": link,
                "accessed": "2026-11-28",
            })
        token = data[1][1] if len(data) > 1 and isinstance(data[1], list) and len(data[1]) > 1 else None
        if not token:
            break
    return rows


def main():
    all_rows = []
    for name, pkg in APPS:
        got = fetch_google_play_reviews(name, pkg, pages=2, per_page=40)
        print(f"{name} ({pkg}): {len(got)} reviews")
        all_rows.extend(got)
    with open(OUT_FILE, "w", encoding="utf-8") as f:
        json.dump(all_rows, f, ensure_ascii=False, indent=2)
    print(f"Saved {len(all_rows)} anonymized reviews to {OUT_FILE}")


if __name__ == "__main__":
    main()
