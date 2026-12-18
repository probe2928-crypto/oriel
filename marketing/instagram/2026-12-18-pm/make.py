# 2026-12-18(금) 저녁 게시: 금·봉사 "떠나기 전에 먼저 약속해요." (PLAN 12/11 회의 결정 ① — 12/11 미제작·미게시분, 실험 아님). 실행: python3 marketing/instagram/2026-12-18-pm/make.py
import base64, pathlib
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parents[3]; OUT = pathlib.Path(__file__).parent
BG = base64.b64encode((R/"public/brand/hero-tall.jpg").read_bytes()).decode()
# (파일, 쪽, 키워드, '안 해요' 줄, 큰 글, 작은 글, 바닥 줄, 큰 글 크기)
C = [
 ("1.jpg", "1/5 · ", "PROMISES", "", "떠나기 전에<br>먼저 약속해요.", "Promises before we pack.", "필리핀 5일 봉사 · 설립 준비 중", 120),
 ("2.jpg", "2/5 · ", "PROMISE 1", "우리 마음대로 정하기", "현지 봉사 단체의 아동보호 규칙을 따라요.", "Their rules, not ours.", "", 84),
 ("3.jpg", "3/5 · ", "PROMISE 2", "보육원 방문 · 아이와 단둘이", "봉사자는 아이와 단둘이 있지 않아요.", "Never alone with a child.", "", 88),
 ("4.jpg", "4/5 · ", "PROMISE 3", "묻지 않고 찍기", "사진 전에 두 번 물어요. 보호자에게, 그리고 아이에게.", "We ask twice.", "", 80),
 ("5.jpg", "5/5 · ", "FOLLOW", "", "팔로우하면 날짜가 정해지는 날 가장 먼저 보여요.", "Follow for the dates.", "설립 준비 중 · 기부는 아직 받지 않아요", 84),
 ("linkedin-en.jpg", "", "PROMISES", "", "Promises before we pack.", "Their rules, not ours. Never alone with a child. We ask twice before any photo.", "Oriel Foundation · in preparation · not accepting donations", 116),
]
def html(n, pg, k, no, h, s, f, fs):
    nohtml = f'<div class="no"><span>안 해요</span> <s>{no}</s></div>' if no else ""
    foot = f'<div class="f">{f}</div>' if f else ""
    return f"""<html><head><style>
*{{margin:0;box-sizing:border-box}} body{{width:1080px;height:1350px;overflow:hidden;font-family:Inter,'Noto Sans CJK KR','Noto Sans KR',sans-serif;color:#161514;position:relative;background:#E9CFBB;word-break:keep-all}}
.bg{{position:absolute;inset:0;background:url(data:image/jpeg;base64,{BG}) center/cover;opacity:.9}}
.wrap{{position:absolute;inset:72px;display:flex;flex-direction:column;justify-content:flex-end}}
.k{{font:700 26px/1 Inter;letter-spacing:.06em;margin-bottom:22px}}
.no{{font-size:34px;font-weight:700;margin-bottom:26px;opacity:.75}} .no span{{background:#161514;color:#E9CFBB;padding:4px 14px;border-radius:6px;margin-right:10px}}
.h{{font-weight:900;font-size:{fs}px;line-height:1.14;letter-spacing:-.03em}}
.s{{font-size:38px;line-height:1.4;font-weight:600;margin-top:28px;max-width:920px}}
.f{{margin-top:30px;padding-top:20px;border-top:2px solid #161514;font-size:27px;line-height:1.4;font-weight:700}}
</style></head><body><div class="bg"></div><div class="wrap">
<div class="k">{pg}{k} · ORIEL FOUNDATION</div>{nohtml}<div class="h">{h}</div><div class="s">{s}</div>{foot}</div></body></html>"""
with sync_playwright() as p:
    b = p.chromium.launch()
    for c in C:
        pg = b.new_page(viewport={"width":1080,"height":1350}); pg.set_content(html(*c)); pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT/c[0]), type="jpeg", quality=90); pg.close()
    b.close()
print("ok")
