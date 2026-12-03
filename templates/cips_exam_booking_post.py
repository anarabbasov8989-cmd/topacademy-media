# CIPS January 2027 exam bookings post (feed 4:5 + story 9:16), 3 Dec 2026. v2: CIPS + dates first, Top Academy invite small (Anar's request).
# Facts verified on cips.org/students/exam-success/exam-schedules (3 Dec 2026):
#   January 2027 series (Objective Response only): booking 1-8 Dec 2026, exams 12-14 Jan 2027, results 29 Jan 2027.
import os
from playwright.sync_api import sync_playwright
R = '/home/claude/topacademy-media'
OUT = R + '/posts/2026-12-03/cips-exam-booking'
os.makedirs(OUT, exist_ok=True)

CSS = '''*{margin:0;padding:0;box-sizing:border-box}
body{font-family:Inter,sans-serif;color:#fff}
.s{position:relative;overflow:hidden;background:linear-gradient(160deg,#081530 0%,#0b1f45 50%,#13398a 100%);display:flex;flex-direction:column;align-items:center;text-align:center}
.arc{position:absolute;border-radius:50%;border:100px solid rgba(43,110,200,.12)}
.logo{position:relative;z-index:1}
.tag{position:relative;background:#e0393e;font-weight:800;letter-spacing:3px;padding:8px 20px;border-radius:6px}
h1{position:relative;font-weight:800;line-height:1.03;letter-spacing:-1px}
.en{color:#8fb3d1;font-weight:500}
.date{position:relative;font-weight:800;color:#f2b134;line-height:1;letter-spacing:-2px}
.lbl{position:relative;font-weight:700;letter-spacing:4px;text-transform:uppercase;color:#fff}
.lbl .en{letter-spacing:2px}
.row{position:relative;display:flex;gap:18px}
.row div{background:rgba(8,21,48,.6);border:2px solid rgba(143,179,209,.22);border-radius:16px;font-weight:700}
.row small{display:block;color:#8fb3d1;font-weight:500}
.inv{position:relative;display:flex;align-items:center;gap:22px;background:rgba(5,14,32,.72);border-radius:16px;text-align:left;border-left:6px solid #f2b134}
.inv b{display:block;color:#fff}.inv span{color:#8fb3d1}
.src{position:relative;color:#7d97b5}
.foot{position:absolute;left:0;right:0;bottom:0;background:rgba(5,14,32,.85);display:flex;justify-content:center;align-items:center;color:#8fb3d1;white-space:nowrap}
.foot b{color:#fff}
'''
CIPS = f'{R}/assets/logo-cips-approved-centre.png'
TA = f'{R}/assets/logo-topacademy.png'

def body(sc):  # sc = spacing scale (story is taller)
    g = lambda px: int(px * sc)
    return f'''<div class="arc" style="width:900px;height:900px;right:-480px;top:{g(560)}px"></div><div class="arc" style="width:700px;height:700px;left:-480px;top:-260px;border-width:80px"></div>
<img class="logo" src="file://{CIPS}" style="height:170px;margin-top:{g(96)}px">
<div class="tag" style="font-size:26px;margin-top:{g(44)}px">YANVAR 2027 · JANUARY 2027</div>
<h1 style="font-size:92px;margin-top:{g(26)}px">CIPS imtahan<br>qeydiyyatı açıqdır!</h1>
<div class="en" style="font-size:36px;margin-top:{g(14)}px">CIPS exam bookings are open</div>
<div class="date" style="font-size:150px;margin-top:{g(46)}px">1–8 dekabr</div>
<div class="lbl" style="font-size:26px;margin-top:{g(14)}px">Qeydiyyat müddəti · <span class="en" lang="en">Booking window</span></div>
<div class="row" style="margin-top:{g(40)}px">
 <div style="padding:16px 30px;font-size:32px">🗓️ İmtahanlar: 12–14 yanvar<small style="font-size:21px">Exams: 12–14 January 2027</small></div>
 <div style="padding:16px 30px;font-size:32px">📊 Nəticələr: 29 yanvar<small style="font-size:21px">Results: 29 January 2027</small></div></div>
<div class="inv" style="margin-top:{g(48)}px;padding:16px 26px 16px 22px">
 <img src="file://{TA}" style="height:58px">
 <div style="font-size:24px;line-height:1.3"><b>CIPS hazırlığı: L2M1 dərsləri dekabrda başlayır</b><span>WhatsApp +994 77 542 67 36 · topacademy.az</span></div></div>
<div class="src" style="font-size:18px;margin-top:{g(22)}px">Mənbə / Source: cips.org · January 2027 series: Objective Response exams only</div>
<div class="foot" style="height:{g(52)}px;font-size:20px"><b>Anar Abbasov</b>&nbsp;· Lead Instructor, Top Academy · CIPS Approved Study Centre, Baku</div>'''

def page(W, H, sc):
    return f'<html lang="az"><head><meta charset="utf-8"><style>{CSS}</style></head><body><section class="s" style="width:{W}px;height:{H}px">{body(sc)}</section></body></html>'

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for name, W, H, sc in [('cips-exam-booking-feed', 1080, 1350, 1.0), ('cips-exam-booking-story', 1080, 1920, 2.45)]:
        open(f'/tmp/{name}.html', 'w').write(page(W, H, sc))
        pg = b.new_page(viewport={'width': W, 'height': H})
        pg.goto(f'file:///tmp/{name}.html'); pg.wait_for_timeout(800)
        pg.screenshot(path=f'{OUT}/{name}.png')
    b.close()
print('ok')
