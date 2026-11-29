# 2026-11-29 저녁 게시: 일요일 한 주 돌아보기 "봉사 신청 전에, 솔직한 목록부터" (✓ 정해진 것 · ○ 정해지는 중 · GivingTuesday 12/1). 실행: python3 marketing/instagram/2026-11-29-pm/make.py
import base64, pathlib
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parents[3]; OUT = pathlib.Path(__file__).parent
BG = base64.b64encode((R/"public/brand/hero-tall.jpg").read_bytes()).decode()
C = [
 ("SUNDAY LOOK-BACK", "Before you<br>apply, the<br>honest list.", "This week we talked a lot about our first volunteer trip. Here is what is decided, and what is not yet.", "봉사 신청 전에, 솔직한 목록부터. ✓ 정해진 것 · ○ 아직 정해지는 것"),
 ("✓ DECIDED", "Winter.<br>Philippines.<br>5 days.", "With a local volunteer organisation, following their child-protection rules.", "✓ 이번 겨울 · 필리핀 · 5일 · 현지 봉사 단체와 함께, 그 단체의 아동보호 규칙을 따라요"),
 ("✓ WHAT WE DON'T DO", "No orphanage<br>visits.", "No photos of children without consent. No donations yet: Oriel is still in formation.", "✓ 고아원 방문 안 해요 · 보호자 동의 없는 사진 안 올려요 · 지금은 기부 받지 않아요(설립 준비 중)"),
 ("○ STILL BEING DECIDED", "Dates. Region.<br>Partner. Costs.", "We will not guess. We will tell you when each one is confirmed.", "○ 아직 정해지는 중: 날짜 · 지역 · 함께할 현지 단체 이름 · 참가 비용 안내"),
 ("SAVE THIS", "You'll hear<br>it here first.", "Interested? The application is open: link in profile, or DM us. GivingTuesday is this Tuesday, Dec 1.", "정해지면 여기서 가장 먼저 알려 드릴게요 · 신청은 프로필 링크 · 저장해 두세요"),
]
def html(i, k, h, s, ko):
    return f"""<html><head><style>
*{{margin:0;box-sizing:border-box}} body{{width:1080px;height:1350px;overflow:hidden;font-family:Inter,'Noto Sans CJK KR','Noto Sans KR',sans-serif;color:#161514;position:relative;background:#E8CDBB;word-break:keep-all}}
.bg{{position:absolute;inset:0;background:url(data:image/jpeg;base64,{BG}) center/cover;opacity:.9}}
.wrap{{position:absolute;inset:72px;display:flex;flex-direction:column;justify-content:flex-end}}
.k{{font:700 26px/1 Inter;letter-spacing:.06em;margin-bottom:22px}}
.h{{font-weight:800;font-size:{96 if i==0 else 92}px;line-height:1.04;letter-spacing:-.03em}}
.s{{font-size:32px;line-height:1.45;font-weight:500;margin-top:26px;max-width:900px}}
.f{{margin-top:30px;padding-top:20px;border-top:2px solid #161514;font-size:27px;line-height:1.4;font-weight:700}}
</style></head><body><div class="bg"></div><div class="wrap">
<div class="k">{i+1}/5 · {k}</div><div class="h">{h}</div><div class="s">{s}</div><div class="f">{ko}</div></div></body></html>"""
with sync_playwright() as p:
    b = p.chromium.launch()
    for i, c in enumerate(C):
        pg = b.new_page(viewport={"width":1080,"height":1350}); pg.set_content(html(i,*c)); pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT/f"{i+1}.jpg"), type="jpeg", quality=90); pg.close()
    b.close()
print("ok")
