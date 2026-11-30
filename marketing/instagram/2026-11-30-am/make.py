# 2026-11-30 아침 게시: 회의 결정(11/29 ②) '날짜 하나' D-1 리마인더 카드. 실행: python3 marketing/instagram/2026-11-30-am/make.py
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
.big{{font-weight:800;font-size:{big}px;line-height:1.05;letter-spacing:-.04em}}
.m{{font-size:{fs+14}px;line-height:1.25;font-weight:800;margin-top:30px}}
.s{{font-size:{fs}px;line-height:1.35;font-weight:700;margin-top:22px}}
.f{{margin-top:26px;padding-top:16px;border-top:2px solid #161514;font-size:{fs-8}px;font-weight:600}}
</style></head><body><div class="bg"></div><div class="wrap">
<div class="k">D-1 · GIVINGTUESDAY</div>
<div class="big">내일,<br>12월 1일.</div>
<div class="m">돈 말고, 시간 한 시간.</div>
<div class="s">Tomorrow is GivingTuesday.<br>Give an hour, not money.</div>
<div class="f">🪟 oriel</div></div></body></html>"""
with sync_playwright() as p:
    b = p.chromium.launch()
    for name, w, h, big, fs in [("01-portrait.jpg",1080,1350,150,38),("02-story.jpg",1080,1920,170,40)]:
        pg = b.new_page(viewport={"width":w,"height":h}); pg.set_content(html(w,h,big,fs)); pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT/name), type="jpeg", quality=90); pg.close()
    b.close()
print("ok")
