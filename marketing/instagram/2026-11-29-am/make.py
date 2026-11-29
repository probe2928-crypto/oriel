# 2026-11-29 아침 게시: '아침의 창' 한 문장 카드 — 시편 30:5 (KJV, 공유 저작물). 실행: python3 marketing/instagram/2026-11-29-am/make.py
import base64, pathlib
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parents[3]; OUT = pathlib.Path(__file__).parent
BG = base64.b64encode((R/"public/brand/hero-tall.jpg").read_bytes()).decode()
def html(w, h, big, fs):
    return f"""<html><head><style>
*{{margin:0;box-sizing:border-box}} body{{width:{w}px;height:{h}px;overflow:hidden;font-family:Inter,'Noto Sans CJK KR','Noto Sans KR',sans-serif;color:#161514;position:relative;background:#E8CDBB;word-break:keep-all}}
.bg{{position:absolute;inset:0;background:url(data:image/jpeg;base64,{BG}) center/cover;opacity:.9}}
.wrap{{position:absolute;inset:{64 if w>h else 72}px;display:flex;flex-direction:column;justify-content:flex-end}}
.k{{font:700 {22 if w>h else 26}px/1 Inter;letter-spacing:.06em;margin-bottom:22px}}
.big{{font-weight:800;font-size:{big}px;line-height:1.02;letter-spacing:-.04em}}
.s{{font-size:{fs}px;line-height:1.35;font-weight:700;margin-top:24px;max-width:{w-160}px}}
.f{{margin-top:22px;padding-top:16px;border-top:2px solid #161514;font-size:{fs-6}px;line-height:1.4;font-weight:600}}
</style></head><body><div class="bg"></div><div class="wrap">
<div class="k">THE MORNING WINDOW · 아침의 창</div>
<div class="big">Joy cometh<br>in the morning.</div>
<div class="s">기쁨은 아침에 와요.<br>새 한 주를 앞둔 일요일 아침, 오리엘이 보내는 인사.</div>
<div class="f">Psalm 30:5 (KJV) · 시편 30:5 · oriel</div></div></body></html>"""
with sync_playwright() as p:
    b = p.chromium.launch()
    for name, w, h, big, fs in [("01-portrait.jpg",1080,1350,120,38),("02-wide.jpg",1200,675,96,28)]:
        pg = b.new_page(viewport={"width":w,"height":h}); pg.set_content(html(w,h,big,fs)); pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT/name), type="jpeg", quality=90); pg.close()
    b.close()
print("ok")
