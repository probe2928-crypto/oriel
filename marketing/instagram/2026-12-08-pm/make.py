# 2026-12-08 저녁 게시: 화·파트너 "우리가 찾는 첫 파트너" (PLAN 12/8 회의 결정 ①, 실험 아님). 실행: python3 marketing/instagram/2026-12-08-pm/make.py
# 문구 근거: scripts/build.mjs PARTNERS.ko '이런 곳을 찾습니다' 4줄. 사진·그림 없음, 글자만.
import base64, pathlib
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parents[3]; OUT = pathlib.Path(__file__).parent
BG = base64.b64encode((R/"public/brand/hero-tall.jpg").read_bytes()).decode()
C = [
 ("1.jpg", "", "PARTNERS", "우리가 찾는<br>첫 파트너", "Who we're looking for first", "", 150),
 ("2.jpg", "①", "WHO WE LOOK FOR", "이미 마을 아이들과<br>일하고 있는 곳.<br>현지 사람들이 이끄는 곳.", "Already there. Led by local people.", "", 80),
 ("3.jpg", "②", "WHO WE LOOK FOR", "아동보호 정책이<br>글로 있는 곳.<br>없다면 함께 만들<br>마음이 있는 곳.", "A written safeguarding policy, or the will to write one.", "", 80),
 ("4.jpg", "③", "WHO WE LOOK FOR", "현지에 등록됐거나,<br>등록된 단체의<br>지원을 받는 곳.", "Registered locally, or hosted by someone who is.", "", 80),
 ("5.jpg", "④", "WHO WE LOOK FOR", "영수증과 결과를,<br>잘 안 된 것까지<br>공개하는 데<br>동의하는 곳.", "Open about receipts and results, misses included.", "", 80),
 ("6.jpg", "", "KNOW ONE?", "이런 곳을 아시면<br>소개해 주세요", "Know one? Introduce us.", "orielfoundation.org/partners · 설립 준비 중 · 기부는 아직 받지 않아요", 96),
]
def html(n, num, k, h, s, f, fs):
    pg = f"{int(n[0])}/6 · "
    numh = ""
    if num: k = f'<span class="n">{num}</span>' + k
    foot = f'<div class="f">{f}</div>' if f else ""
    return f"""<html><head><style>
*{{margin:0;box-sizing:border-box}} body{{width:1080px;height:1350px;overflow:hidden;font-family:Inter,'Noto Sans CJK KR','Noto Sans KR',sans-serif;color:#161514;position:relative;background:#E9CFBB;word-break:keep-all}}
.bg{{position:absolute;inset:0;background:url(data:image/jpeg;base64,{BG}) center/cover;opacity:.9}}
.n{{font-size:44px;font-weight:900;margin-right:14px;vertical-align:-6px}}
.wrap{{position:absolute;inset:72px;display:flex;flex-direction:column;justify-content:flex-end}}
.k{{font:700 26px/1 Inter;letter-spacing:.06em;margin-bottom:22px}}
.h{{font-weight:900;font-size:{fs}px;line-height:1.15;letter-spacing:-.03em}}
.s{{font-size:38px;line-height:1.4;font-weight:600;margin-top:28px;max-width:920px}}
.f{{margin-top:30px;padding-top:20px;border-top:2px solid #161514;font-size:28px;line-height:1.4;font-weight:700}}
</style></head><body><div class="bg"></div>{numh}<div class="wrap">
<div class="k">{pg}{k} · ORIEL FOUNDATION</div><div class="h">{h}</div><div class="s">{s}</div>{foot}</div></body></html>"""
with sync_playwright() as p:
    b = p.chromium.launch()
    for c in C:
        pg = b.new_page(viewport={"width":1080,"height":1350}); pg.set_content(html(*c)); pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT/c[0]), type="jpeg", quality=90); pg.close()
    b.close()
print("ok")
