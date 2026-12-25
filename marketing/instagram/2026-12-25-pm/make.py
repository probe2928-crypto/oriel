# 2026-12-25(금) 저녁 회차(12/26 08:4x KST 지연 실행)에서 만든 예비분: PLAN 12/23 회의 결정 ① "영수증을 아직 드릴 수 없어요." (12/23 미제작·미게시분, 실험 아님)
# 근거: 칼럼 9호(content/columns/2026-12-16-a-receipt-we-cannot-give-yet.md) 문장만. 실행: python3 marketing/instagram/2026-12-25-pm/make.py
import base64, pathlib
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parents[3]; OUT = pathlib.Path(__file__).parent
BG = base64.b64encode((R/"public/brand/hero-tall.jpg").read_bytes()).decode()
# (파일, 쪽, 머리, 큰 글(html), 작은 글, 바닥 줄, 큰 글 크기)
C = [
 ("1.jpg","1/5","기부금 영수증","영수증을<br>아직 드릴 수<br>없어요.","A receipt we cannot give yet.<br>그래서 기부도 아직 받지 않아요.","설립 준비 중",112),
 ("2.jpg","2/5","왜냐하면","오리엘은 아직<br>등록 전이에요.","세무 당국이 인정하는 영수증을 낼 수 없어요.<br>We are not registered yet.","",96),
 ("3.jpg","3/5","받게 되면 지킬 약속 ①②","<span class='n'>①</span> 제대로 적을 수 있기 전엔 받지 않아요. ‘미리’도 없어요.<br><br><span class='n'>②</span> 어떤 영수증인지, 어디서 공제되는지 정확히 말할게요. 안 되는 공제는 암시하지 않아요.","No early gifts. Say exactly what a receipt covers.","",56),
 ("4.jpg","4/5","받게 되면 지킬 약속 ③④","<span class='n'>③</span> 공식 경로가 있으면 그 길로. 한국에서 승인되면 첫 영수증부터 전자로.<br><br><span class='n'>④</span> 영수증 한 장 = 장부 한 줄.","Official channel. One receipt, one ledger line.","",56),
 ("5.jpg","5/5","지금 장부","돈 기록 없음.","기준일 2026-12-26<br>칼럼 9호 전문은 프로필 링크에서 · Full column via link in bio","설립 준비 중 · 기부는 아직 받지 않아요",112),
 ("linkedin-en.jpg","","YEAR-END RECEIPTS","A receipt we<br>cannot give yet.","Not registered yet — so we are not taking gifts yet.<br>Four promises for when we can.","Oriel Foundation · in preparation · not accepting donations",100),
]
def html(n,pg,k,h,s,f,fs):
    foot=f'<div class="f">{f}</div>' if f else ""
    pgs=f'{pg} · ' if pg else ""
    return f"""<html><head><style>
*{{margin:0;box-sizing:border-box}} body{{width:1080px;height:1350px;overflow:hidden;font-family:Inter,'Noto Sans CJK KR','Noto Sans KR',sans-serif;color:#161514;position:relative;background:#E9CFBB;word-break:keep-all}}
.bg{{position:absolute;inset:0;background:url(data:image/jpeg;base64,{BG}) center/cover;opacity:.9}}
.rc{{position:absolute;left:90px;right:90px;top:110px;bottom:110px;background:#FBF8F3;padding:70px 64px;display:flex;flex-direction:column;justify-content:flex-end;
 -webkit-mask:conic-gradient(from -45deg at bottom,#0000,#000 1deg 89deg,#0000 90deg) bottom/40px 51% repeat-x,conic-gradient(from 135deg at top,#0000,#000 1deg 89deg,#0000 90deg) top/40px 51% repeat-x;box-shadow:0 10px 30px rgba(0,0,0,.15)}}
.k{{font:700 26px/1.2 Inter,'Noto Sans CJK KR';letter-spacing:.06em;margin-bottom:28px;padding-bottom:18px;border-bottom:3px dashed #161514}}
.h{{font-weight:900;line-height:1.18;letter-spacing:-.03em;margin-bottom:34px}}
.n{{font-weight:900}}
.s{{font-size:34px;line-height:1.45;font-weight:600}}
.f{{margin-top:30px;padding-top:20px;border-top:3px dashed #161514;font-size:27px;line-height:1.4;font-weight:700}}
</style></head><body><div class="bg"></div><div class="rc">
<div class="k">{pgs}{k} · ORIEL FOUNDATION</div><div class="h" style="font-size:{fs}px">{h}</div><div class="s">{s}</div>{foot}</div></body></html>"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for c in C:
        pg=b.new_page(viewport={"width":1080,"height":1350}); pg.set_content(html(*c)); pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT/c[0]),type="jpeg",quality=90); pg.close()
    b.close()
print("ok")
