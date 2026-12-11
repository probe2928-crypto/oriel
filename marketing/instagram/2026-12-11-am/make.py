# 2026-12-11 아침 게시: 기본 순환 ① '아침의 창' — 시편 119:105 (KJV, 공개 저작권). 실행: python3 marketing/instagram/2026-12-11-am/make.py
import base64, pathlib
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parents[3]; OUT = pathlib.Path(__file__).parent
BG = base64.b64encode((R/"public/brand/hero-tall.jpg").read_bytes()).decode()
def html(w, h, big, fs):
    return f"""<html><head><style>
*{{margin:0;box-sizing:border-box}} body{{width:{w}px;height:{h}px;overflow:hidden;font-family:Inter,'Noto Sans CJK KR','Noto Sans KR',sans-serif;color:#161514;position:relative;background:#E9CFBB;word-break:keep-all}}
.bg{{position:absolute;inset:0;background:url(data:image/jpeg;base64,{BG}) center/cover;opacity:.9}}
.wrap{{position:absolute;inset:72px;display:flex;flex-direction:column;justify-content:flex-end}}
.k{{font:700 26px/1 Inter;letter-spacing:.06em;margin-bottom:26px}}
.big{{font-weight:800;font-size:{big}px;line-height:1.1;letter-spacing:-.03em}}
.s{{font-size:{fs}px;line-height:1.35;font-weight:700;margin-top:30px}}
.f{{margin-top:26px;padding-top:16px;border-top:2px solid #161514;font-size:{fs-8}px;font-weight:600;line-height:1.4}}
</style></head><body><div class="bg"></div><div class="wrap">
<div class="k">MORNING WINDOW · 아침의 창</div>
<div class="big">“Thy word is a lamp unto my feet, and a light unto my path.”</div>
<div class="s">주의 말씀은 내 발의 등불, 내 길의 빛.</div>
<div class="f">Psalm 119:105 (KJV) · 🪟 오리엘 · 설립 준비 중</div></div></body></html>"""
with sync_playwright() as p:
    b = p.chromium.launch()
    for name, w, h, big, fs in [("01-portrait.jpg",1080,1350,84,40)]:
        pg = b.new_page(viewport={"width":w,"height":h}); pg.set_content(html(w,h,big,fs)); pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT/name), type="jpeg", quality=90); pg.close()
    b.close()
print("ok")
