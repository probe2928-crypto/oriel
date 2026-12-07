# 2026-12-07 저녁 게시: 월·아이들·교육 "10명 중 9명. 그 교실을 지키는 건 선생님" (PLAN 12/7 회의 결정 ①, CTA 실험 기준값). 실행: python3 marketing/instagram/2026-12-07-pm/make.py
import base64, pathlib
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parents[3]; OUT = pathlib.Path(__file__).parent
BG = base64.b64encode((R/"public/brand/hero-tall.jpg").read_bytes()).decode()
SRC = "World Bank, Philippines Learning Poverty Brief (2024) · 코로나 휴교 이전 자료"
C = [
 ("1.jpg", "LEARNING", "10명 중<br>9명", "9 in 10", "", 210),
 ("2.jpg", "THE NUMBER", "필리핀 초등 고학년 나이 아이 10명 중 9명이 아직 간단한 글을 읽고 이해하기 어려워요.", "9 in 10 children in the Philippines can't yet read a simple text by late primary age.", SRC, 74),
 ("3.jpg", "WHO IS THERE", "이 숫자 앞에 매일 서 있는 사람은 현지 선생님이에요.", "The teacher is there every day.", "", 86),
 ("4.jpg", "OUR PART", "오리엘은 그 선생님 옆에서 돕는 쪽이 되려고 해요.", "We want to help, not lead. (설립 준비 중)", "보충수업 · 책 · 독서 공간", 86),
 ("5.jpg", "JOIN US", "봉사 신청서는 1분 · 프로필 링크", "Apply in a minute · link in profile", "설립 준비 중 · 기부는 아직 받지 않아요", 92),
 ("linkedin-en.jpg", "LEARNING", "9 in 10", "children in the Philippines can't yet read a simple text by late primary age.", "Source: World Bank, Philippines Learning Poverty Brief (2024), pre-pandemic data", 230),
]
def html(n, k, h, s, f, fs):
    pg = "" if n.startswith("linkedin") else f"{int(n[0])}/5 · "
    foot = f'<div class="f">{f}</div>' if f else ""
    return f"""<html><head><style>
*{{margin:0;box-sizing:border-box}} body{{width:1080px;height:1350px;overflow:hidden;font-family:Inter,'Noto Sans CJK KR','Noto Sans KR',sans-serif;color:#161514;position:relative;background:#E9CFBB;word-break:keep-all}}
.bg{{position:absolute;inset:0;background:url(data:image/jpeg;base64,{BG}) center/cover;opacity:.9}}
.wrap{{position:absolute;inset:72px;display:flex;flex-direction:column;justify-content:flex-end}}
.k{{font:700 26px/1 Inter;letter-spacing:.06em;margin-bottom:22px}}
.h{{font-weight:900;font-size:{fs}px;line-height:1.12;letter-spacing:-.03em}}
.s{{font-size:36px;line-height:1.4;font-weight:600;margin-top:28px;max-width:920px}}
.f{{margin-top:30px;padding-top:20px;border-top:2px solid #161514;font-size:27px;line-height:1.4;font-weight:700}}
</style></head><body><div class="bg"></div><div class="wrap">
<div class="k">{pg}{k} · ORIEL FOUNDATION</div><div class="h">{h}</div><div class="s">{s}</div>{foot}</div></body></html>"""
with sync_playwright() as p:
    b = p.chromium.launch()
    for c in C:
        pg = b.new_page(viewport={"width":1080,"height":1350}); pg.set_content(html(*c)); pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT/c[0]), type="jpeg", quality=90); pg.close()
    b.close()
print("ok")
