# 2026-12-18 아침 게시: '오늘의 사실' 카드(회의 지시 없음 → 기본 순환 ②). 실행: python3 marketing/instagram/2026-12-18-am/make.py
# 출처: UNICEF Philippines, Education (PSA APIS 2022 인용) — "7 per cent (over 1.5 million) of 10 to 19-year-olds are out of school"
import base64, pathlib
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parents[3]; OUT = pathlib.Path(__file__).parent
BG = base64.b64encode((R/"public/brand/hero-tall.jpg").read_bytes()).decode()
def html(w, h):
    return f"""<html><head><style>
*{{margin:0;box-sizing:border-box}} body{{width:{w}px;height:{h}px;overflow:hidden;font-family:Inter,'Noto Sans CJK KR','Noto Sans KR',sans-serif;color:#161514;position:relative;background:#E9CFBB;word-break:keep-all}}
.bg{{position:absolute;inset:0;background:url(data:image/jpeg;base64,{BG}) center/cover;opacity:.9}}
.wrap{{position:absolute;inset:72px;display:flex;flex-direction:column;justify-content:flex-end}}
.k{{font:700 26px/1 Inter;letter-spacing:.06em;margin-bottom:22px}}
.num{{font-weight:800;font-size:200px;line-height:.95;letter-spacing:-.05em}}
.big{{font-weight:800;font-size:56px;line-height:1.2;letter-spacing:-.03em;margin-top:18px}}
.s{{font-size:34px;line-height:1.35;font-weight:700;margin-top:24px}}
.f{{margin-top:26px;padding-top:16px;border-top:2px solid #161514;font-size:24px;font-weight:600;line-height:1.45}}
</style></head><body><div class="bg"></div><div class="wrap">
<div class="k">TODAY'S FACT · 오늘의 사실</div>
<div class="num">150만+</div>
<div class="big">필리핀에서 학교에 다니지 않는<br>10~19세 청소년의 수.<br>또래 100명 중 7명이에요.</div>
<div class="s">Over 1.5 million young people aged 10–19<br>in the Philippines are out of school.</div>
<div class="f">출처 Source: UNICEF Philippines (PSA APIS 2022)<br>🪟 Oriel Foundation · 설립 준비 중</div></div></body></html>"""
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width":1080,"height":1350}); pg.set_content(html(1080,1350)); pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT/"01-portrait.jpg"), type="jpeg", quality=90); b.close()
print("ok")
