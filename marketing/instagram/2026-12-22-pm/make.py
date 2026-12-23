# 2026-12-22(화) 저녁 회차(12/23 11:2x KST 지연 실행)에서 만든 예비분: PLAN 12/18 회의 결정 ① "아직 빈칸이 있는 공고예요." (12/19 미제작·미게시분, 실험 아님)
# 실행: python3 marketing/instagram/2026-12-22-pm/make.py
import base64, pathlib
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parents[3]; OUT = pathlib.Path(__file__).parent
BG = base64.b64encode((R/"public/brand/hero-tall.jpg").read_bytes()).decode()
CK = '<b class="ck">✓</b>'; OO = '<b class="oo"></b>'
def rows(items): return "".join(f'<div class="row">{m}<span>{t}</span></div>' for m, t in items)
# (파일, 쪽, 머리, 큰 글, 칸 목록 html, 작은 글, 바닥 줄, 큰 글 크기)
C = [
 ("1.jpg", "1/5", "봉사 모집 공고 · 필리핀", "아직 빈칸이 있는<br>공고예요.", f'<div class="row">{OO}<span>날짜 : ______</span></div>', "A volunteer notice — with blanks, for now.", "설립 준비 중", 116),
 ("2.jpg", "2/5", "정해진 것", "", rows([(CK,"기간 — 5일"),(CK,"나라 — 필리핀"),(CK,"함께 — 현지 봉사 단체, 그 단체의 아동보호 규칙대로")]), "Decided.", "", 0),
 ("3.jpg", "3/5", "정해진 약속", "", rows([(CK,"봉사자는 아이와 단둘이 있지 않아요"),(CK,"보육원 방문은 하지 않아요"),(CK,"사진 전에 두 번 물어요")]), "Promises, already set.", "", 0),
 ("4.jpg", "4/5", "아직 빈칸", "정해지는 대로<br>여기서 먼저.", rows([(OO,"날짜"),(OO,"지역"),(OO,"비용"),(OO,"하는 일(자세히)")]), "Not yet. You'll see it here first.", "", 92),
 ("5.jpg", "5/5", "약속 하나 더", "공고가 끝나면<br>'마감'이라고<br>적어 둘게요.", "", "팔로우하면 빈칸이 채워지는 날 보여요. · Follow for the dates.", "설립 준비 중 · 기부는 아직 받지 않아요", 100),
 ("linkedin-en.jpg", "", "VOLUNTEER NOTICE · PHILIPPINES", "A notice with<br>blanks, for now.", rows([(CK,"Five days · the Philippines"),(CK,"With a local volunteer organisation, under its rules"),(OO,"Dates · region · cost")]), "When it closes, we'll mark it closed.", "Oriel Foundation · in preparation · not accepting donations", 80),
]
def html(n, pg, k, h, box, s, f, fs):
    hh = f'<div class="h" style="font-size:{fs}px">{h}</div>' if h else ""
    bx = f'<div class="box">{box}</div>' if box else ""
    foot = f'<div class="f">{f}</div>' if f else ""
    pgs = f'{pg} · ' if pg else ""
    return f"""<html><head><style>
*{{margin:0;box-sizing:border-box}} body{{width:1080px;height:1350px;overflow:hidden;font-family:Inter,'Noto Sans CJK KR','Noto Sans KR',sans-serif;color:#161514;position:relative;background:#E9CFBB;word-break:keep-all}}
.bg{{position:absolute;inset:0;background:url(data:image/jpeg;base64,{BG}) center/cover;opacity:.9}}
.wrap{{position:absolute;inset:72px;display:flex;flex-direction:column;justify-content:flex-end}}
.k{{font:700 26px/1.2 Inter,'Noto Sans CJK KR';letter-spacing:.06em;margin-bottom:26px}}
.h{{font-weight:900;line-height:1.14;letter-spacing:-.03em;margin-bottom:34px}}
.box{{border:4px solid #161514;border-radius:14px;padding:12px 34px;background:rgba(233,207,187,.55)}}
.row{{display:flex;align-items:center;gap:26px;padding:22px 0;border-bottom:2px solid rgba(22,21,20,.35);font-size:46px;font-weight:800;line-height:1.25}}
.row:last-child{{border-bottom:0}}
.ck{{flex:none;width:60px;height:60px;border-radius:8px;background:#161514;color:#E9CFBB;display:flex;align-items:center;justify-content:center;font-size:40px}}
.oo{{flex:none;width:60px;height:60px;border-radius:50%;border:5px solid #161514}}
.s{{font-size:38px;line-height:1.4;font-weight:600;margin-top:30px;max-width:930px}}
.f{{margin-top:30px;padding-top:20px;border-top:2px solid #161514;font-size:27px;line-height:1.4;font-weight:700}}
</style></head><body><div class="bg"></div><div class="wrap">
<div class="k">{pgs}{k} · ORIEL FOUNDATION</div>{hh}{bx}<div class="s">{s}</div>{foot}</div></body></html>"""
with sync_playwright() as p:
    b = p.chromium.launch()
    for c in C:
        pg = b.new_page(viewport={"width":1080,"height":1350}); pg.set_content(html(*c)); pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT/c[0]), type="jpeg", quality=90); pg.close()
    b.close()
print("ok")
