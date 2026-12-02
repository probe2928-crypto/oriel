# 2026-12-02 저녁 게시: 회의 결정(12/1 ①) "기부 버튼이 없는 재단입니다. 아직은." 단일 카드(ko: 인스타·페북 / en: 링크드인)
# 실행: python3 marketing/instagram/2026-12-02-pm/make.py
import base64, pathlib
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parents[3]; OUT = pathlib.Path(__file__).parent
BG = base64.b64encode((R/"public/brand/hero-tall.jpg").read_bytes()).decode()
def html(k, big, s, f, bigpx):
    return f"""<html><head><style>
*{{margin:0;box-sizing:border-box}} body{{width:1080px;height:1350px;overflow:hidden;font-family:Inter,'Noto Sans CJK KR','Noto Sans KR',sans-serif;color:#161514;position:relative;background:#E9CFBB;word-break:keep-all}}
.bg{{position:absolute;inset:0;background:url(data:image/jpeg;base64,{BG}) center/cover;opacity:.9}}
.wrap{{position:absolute;inset:72px;display:flex;flex-direction:column;justify-content:flex-end}}
.k{{font:700 26px/1 Inter;letter-spacing:.06em;margin-bottom:26px}}
.big{{font-weight:800;font-size:{bigpx}px;line-height:1.08;letter-spacing:-.04em}}
.s{{font-size:40px;line-height:1.35;font-weight:700;margin-top:30px}}
.f{{margin-top:26px;padding-top:16px;border-top:2px solid #161514;font-size:32px;font-weight:600;line-height:1.4}}
</style></head><body><div class="bg"></div><div class="wrap">
<div class="k">{k}</div><div class="big">{big}</div><div class="s">{s}</div><div class="f">{f}</div></div></body></html>"""
cards = [
 ("01-portrait-ko.jpg", "NOT YET", "기부 버튼이 없는<br>재단입니다.<br>아직은.", "No donate button. Not yet.", "🪟 oriel · 등록을 마치면 — 공개 장부 · 영수증", 112),
 ("01-portrait-en.jpg", "NOT YET", "No donate<br>button.<br>Not yet.", "기부 버튼이 없는 재단입니다. 아직은.", "🪟 oriel · Once registered — a public ledger · receipts", 132),
]
with sync_playwright() as p:
    b = p.chromium.launch()
    for name, k, big, s, f, px in cards:
        pg = b.new_page(viewport={"width":1080,"height":1350}); pg.set_content(html(k,big,s,f,px)); pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT/name), type="jpeg", quality=90); pg.close()
    b.close()
print("ok")
