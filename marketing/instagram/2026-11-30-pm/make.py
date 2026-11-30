# 2026-11-30 저녁 게시: 월·아이들 "아이 이야기를 올리는 우리의 규칙" (칼럼 1호 원칙 3·4번 그대로, 실험 월요일 기준 CTA). 실행: python3 marketing/instagram/2026-11-30-pm/make.py
import base64, pathlib
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parents[3]; OUT = pathlib.Path(__file__).parent
BG = base64.b64encode((R/"public/brand/hero-tall.jpg").read_bytes()).decode()
C = [
 ("OUR RULES", "이 계정에서<br>아이 얼굴을<br>보기 어려운 이유.", "Why you won't see children's faces here.", "🪟 오리엘이 현장에 가기 전에 적어 둔 원칙"),
 ("RULE 1", "아이는<br>구경거리가<br>아니에요.", "With a local partner, under its child-protection rules. No orphanage visits. Never alone with a child.", "현지 봉사 단체와 함께, 그 단체의 아동보호 규칙대로 · 보육원 방문 안 해요 · 방문자가 아이와 단둘이 있지 않아요"),
 ("RULE 2", "사진은<br>동의부터.", "A guardian's written consent. Never a child at their lowest moment.", "보호자의 서면 동의 · 아이가 가장 힘든 순간은 찍지 않아요"),
 ("RULE 3", "이름과 장소는<br>함께 쓰지<br>않아요.", "Never a name next to a school and a place.", "이름 + 학교 + 지역 = 한 아이를 찾을 수 있는 정보"),
 ("SO, INSTEAD", "그래서 우리는<br>어른, 손, 교실,<br>창문을 찍어요.", "Tomorrow is GivingTuesday: time, not money.", "신청서는 1분 · 프로필 링크"),
]
def html(i, k, h, s, ko):
    return f"""<html><head><style>
*{{margin:0;box-sizing:border-box}} body{{width:1080px;height:1350px;overflow:hidden;font-family:Inter,'Noto Sans CJK KR','Noto Sans KR',sans-serif;color:#161514;position:relative;background:#E9CFBB;word-break:keep-all}}
.bg{{position:absolute;inset:0;background:url(data:image/jpeg;base64,{BG}) center/cover;opacity:.9}}
.wrap{{position:absolute;inset:72px;display:flex;flex-direction:column;justify-content:flex-end}}
.k{{font:700 26px/1 Inter;letter-spacing:.06em;margin-bottom:22px}}
.h{{font-weight:900;font-size:{98 if i==0 else 94}px;line-height:1.12;letter-spacing:-.03em}}
.s{{font-size:32px;line-height:1.45;font-weight:500;margin-top:28px;max-width:900px}}
.f{{margin-top:30px;padding-top:20px;border-top:2px solid #161514;font-size:28px;line-height:1.4;font-weight:700}}
.o{{position:absolute;right:72px;top:72px;font:800 28px Inter;letter-spacing:.02em}}
</style></head><body><div class="bg"></div><div class="wrap">
<div class="k">{i+1}/5 · {k}</div><div class="h">{h}</div><div class="s">{s}</div><div class="f">{ko}</div></div></body></html>"""
with sync_playwright() as p:
    b = p.chromium.launch()
    for i, c in enumerate(C):
        pg = b.new_page(viewport={"width":1080,"height":1350}); pg.set_content(html(i,*c)); pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT/f"{i+1}.jpg"), type="jpeg", quality=90); pg.close()
    b.close()
print("ok")
