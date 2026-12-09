# 2026-12-09 저녁 게시: 회의 결정(12/9 ①) "기부 한 건 = 장부 한 줄" 빈 장부 카드. 실행: python3 marketing/instagram/2026-12-09-pm/make.py
import base64, pathlib
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parents[3]; OUT = pathlib.Path(__file__).parent
BG = base64.b64encode((R/"public/brand/hero-tall.jpg").read_bytes()).decode()
T = {
 "ko": ("오리엘이 준비하는 것", "기부 한 건 =<br>장부 한 줄.", "One gift, one line.",
        [("날짜","Date"),("무엇에","What for"),("어느 프로그램","Programme"),("받은 파트너","Paid to"),("영수증","Receipt")],
        "기부가 열리면 이 칸을 채워요 · 설립 준비 중 · 기부는 아직 받지 않아요"),
 "en": ("WHAT WE ARE PREPARING", "One gift,<br>one line.", "기부 한 건 = 장부 한 줄.",
        [("Date",""),("What for",""),("Programme",""),("Paid to",""),("Receipt","")],
        "We fill these in when giving opens · Preparing to register · Not taking donations yet"),
}
def html(lang):
    k, big, sub, cols, foot = T[lang]
    head = "".join(f'<th>{a}{f"<small>{b}</small>" if b else ""}</th>' for a,b in cols)
    empty = "".join('<td></td>' for _ in cols)
    return f"""<html><head><style>
*{{margin:0;box-sizing:border-box}} body{{width:1080px;height:1350px;overflow:hidden;font-family:Inter,'Noto Sans CJK KR','Noto Sans KR',sans-serif;color:#161514;position:relative;background:#E9CFBB;word-break:keep-all}}
.bg{{position:absolute;inset:0;background:url(data:image/jpeg;base64,{BG}) center/cover;opacity:.9}}
.wrap{{position:absolute;inset:72px;display:flex;flex-direction:column;justify-content:flex-end}}
.k{{font:700 26px/1 Inter,'Noto Sans CJK KR';letter-spacing:.06em;margin-bottom:26px}}
.big{{font-weight:800;font-size:108px;line-height:1.06;letter-spacing:-.04em}}
.s{{font-size:40px;font-weight:700;margin-top:24px}}
table{{width:100%;border-collapse:collapse;background:rgba(255,255,255,.4)}}
th{{border:2px solid #161514;padding:14px 8px;font-size:25px;font-weight:800;text-align:left;vertical-align:top;line-height:1.2}}
th small{{display:block;font-size:19px;font-weight:600;opacity:.75;margin-top:4px}}
td{{border:2px solid #161514;height:100px}}
.f{{margin-top:26px;padding-top:16px;border-top:2px solid #161514;font-size:28px;font-weight:600;line-height:1.4}}
</style></head><body><div class="bg"></div><div class="wrap">
<div class="k">🪟 {k}</div><div class="big">{big}</div><div class="s">{sub}</div>
<div style="margin-top:40px"><table><tr>{head}</tr><tr>{empty}</tr></table><div class="f">{foot}</div></div>
</div></body></html>"""
with sync_playwright() as p:
    b = p.chromium.launch()
    for lang in T:
        pg = b.new_page(viewport={"width":1080,"height":1350}); pg.set_content(html(lang)); pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT/f"01-portrait-{lang}.jpg"), type="jpeg", quality=90); pg.close()
    b.close()
print("ok")
