# CIPS January 2027 exam bookings post (feed 4:5 + story 9:16), 3 Dec 2026.
# Facts verified on cips.org/students/exam-success/exam-schedules (3 Dec 2026):
#   January 2027 series (Objective Response only): booking 1-8 Dec 2026, exams 12-14 Jan 2027, results 29 Jan 2027.
# Style follows the approved 2 Dec "new classes" announcement. Logos: assets/logo-topacademy.png, assets/logo-cips-approved-centre.png
import os
from playwright.sync_api import sync_playwright
R = '/home/claude/topacademy-media'
OUT = R + '/posts/2026-12-03/cips-exam-booking'
os.makedirs(OUT, exist_ok=True)
CSS = '''*{margin:0;padding:0;box-sizing:border-box}
body{font-family:Inter,sans-serif;color:#fff}
.s{position:relative;overflow:hidden;background:linear-gradient(150deg,#081530 0%,#0b1f45 45%,#13398a 100%)}
.arc{position:absolute;border-radius:50%;border:110px solid rgba(43,110,200,.14)}
.ta{position:absolute;left:64px;top:56px;height:92px}
.web{position:absolute;right:64px;top:78px;border:2px solid #f2b134;color:#f2b134;padding:8px 22px;border-radius:30px;font-weight:700;font-size:25px}
.cips{position:absolute;left:56px;display:flex;align-items:center;gap:26px}
.cips img{height:104px}.cips div{border-left:3px solid #e0393e;padding-left:24px;font-size:27px;font-style:italic;line-height:1.35}
.cips small{display:block;font-size:21px;color:#8fb3d1;font-style:normal;margin-top:4px}
.tag{position:absolute;left:64px;background:#e0393e;font-weight:800;font-size:30px;letter-spacing:3px;padding:8px 18px}
h1{position:absolute;left:64px;right:64px;font-weight:800;line-height:1.05;letter-spacing:-.5px}
.en{color:#8fb3d1;font-weight:500}
.sub{position:absolute;left:64px;font-size:30px}
.dates{position:absolute;left:64px;right:64px;display:flex;gap:18px}
.d{flex:1;background:rgba(8,21,48,.72);border:2px solid rgba(143,179,209,.25);border-radius:20px;padding:16px 16px 18px;text-align:center}
.d i{font-style:normal;font-size:38px;display:block}
.d b{display:block;font-size:24px;color:#f2b134;letter-spacing:2px;text-transform:uppercase;margin-top:8px}
.d b small{display:block;font-size:19px;color:#8fb3d1;letter-spacing:1px;margin-top:2px}
.d p{font-size:38px;font-weight:800;margin-top:10px;line-height:1.1}
.d p small{display:block;font-size:22px;color:#8fb3d1;font-weight:500;margin-top:4px}
.dead{position:absolute;left:64px;right:64px;background:#e0393e;border-radius:16px;padding:18px 26px;font-size:40px;font-weight:800;font-style:italic;display:flex;justify-content:space-between;align-items:center}
.dead span{font-size:26px;font-style:normal;font-weight:600;opacity:.9}
.inv{position:absolute;left:64px;right:64px;background:rgba(8,21,48,.8);border-left:8px solid #f2b134;border-radius:20px;padding:20px 26px;display:flex;gap:28px;align-items:center}
.inv img{width:170px;height:170px;flex:none}
.inv h3{font-size:36px;font-weight:800;line-height:1.15}.inv h3 .en{display:block;font-size:24px;margin-top:4px}
.inv p{font-size:26px;line-height:1.28;margin-top:10px}.inv p .en{display:block;font-size:21px;margin-top:3px}
.inv .call{display:inline-block;margin-top:12px;background:#f2b134;color:#0b1b33;font-weight:800;font-size:27px;padding:10px 20px;border-radius:12px}
.src{position:absolute;left:64px;font-size:19px;color:#8fb3d1}
.foot{position:absolute;left:0;right:0;bottom:0;height:64px;background:rgba(5,14,32,.9);display:flex;justify-content:space-between;align-items:center;padding:0 56px;font-size:21px;color:#8fb3d1;white-space:nowrap}
.foot b{color:#fff}
'''
LOGOS = f'''<img class="ta" src="file://{R}/assets/logo-topacademy.png"><div class="web">topacademy.az</div>'''
CIPS = f'''<img src="file://{R}/assets/logo-cips-approved-centre.png"><div>CIPS tərəfindən təsdiqlənmiş<br>tədris mərkəzi<small>CIPS Approved Study Centre · Baku</small></div>'''
DATES = '''<div class="d"><i>📝</i><b>Qeydiyyat<small lang="en">Booking</small></b><p>1–8 dekabr<small>1–8 December 2026</small></p></div>
<div class="d"><i>🗓️</i><b>İmtahanlar<small lang="en">Exams</small></b><p>12–14 yanvar<small>12–14 January 2027</small></p></div>
<div class="d"><i>📊</i><b>Nəticələr<small lang="en">Results</small></b><p>29 yanvar<small>29 January 2027</small></p></div>'''
INV = f'''<img src="file://{R}/assets/anar-portrait.png"><div>
<h3>İmtahana peşəkar hazırlaşın<span class="en">Prepare properly for your CIPS exams</span></h3>
<p>CIPS dərslərinə qoşulun: L2M1 dekabrda başlayır.<span class="en">Join our CIPS classes: L2M1 starts in December.</span></p>
<div class="call">📩 WhatsApp: +994 77 542 67 36</div></div>'''
FOOT = '<span><b>Anar Abbasov</b> · Lead Instructor, Top Academy</span><span><b>topacademy.az</b> · WhatsApp <b>+994 77 542 67 36</b></span>'
SRC = 'Mənbə / Source: cips.org, CIPS exam schedules · January 2027 series: Objective Response exams only'

def page(W, H, body):
    return f'<html lang="az"><head><meta charset="utf-8"><style>{CSS}</style></head><body><section class="s" style="width:{W}px;height:{H}px">{body}</section></body></html>'

feed = page(1080, 1350, f'''<div class="arc" style="width:900px;height:900px;right:-460px;top:420px"></div><div class="arc" style="width:640px;height:640px;right:-420px;top:-280px;border-width:80px"></div>
{LOGOS}<div class="cips" style="top:180px">{CIPS}</div>
<div class="tag" style="top:318px">YANVAR 2027 · JANUARY 2027</div>
<h1 style="top:378px;font-size:72px">CIPS İMTAHANLARINA<br>QEYDİYYAT AÇIQDIR!</h1>
<div class="sub en" style="top:540px">CIPS January 2027 exam bookings are open</div>
<div class="dates" style="top:600px">{DATES}</div>
<div class="dead" style="top:836px">⏰ Son gün: 8 dekabr!<span>Last day to book: 8 December</span></div>
<div class="inv" style="top:948px">{INV}</div>
<div class="src" style="top:1244px">{SRC}</div>
<div class="foot">{FOOT}</div>''')

story = page(1080, 1920, f'''<div class="arc" style="width:1000px;height:1000px;right:-520px;top:760px"></div><div class="arc" style="width:700px;height:700px;right:-440px;top:-300px;border-width:90px"></div>
{LOGOS.replace('top:56px','top:120px').replace('class="ta"','class="ta" style="top:110px"').replace('class="web"','class="web" style="top:132px"')}
<div class="cips" style="top:290px">{CIPS}</div>
<div class="tag" style="top:480px;font-size:34px">YANVAR 2027 · JANUARY 2027</div>
<h1 style="top:570px;font-size:80px">CIPS İMTAHANLARINA<br>QEYDİYYAT AÇIQDIR!</h1>
<div class="sub en" style="top:770px;font-size:36px">CIPS January 2027 exam bookings are open</div>
<div class="dates" style="top:860px">{DATES}</div>
<div class="dead" style="top:1130px;font-size:46px">⏰ Son gün: 8 dekabr!<span>Last day to book: 8 December</span></div>
<div class="inv" style="top:1260px">{INV}</div>
<div class="src" style="top:1580px">{SRC}</div>
<div class="foot" style="height:200px;flex-direction:column;justify-content:center;gap:10px;font-size:28px">{FOOT}</div>''')

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for name, html, W, H in [('cips-exam-booking-feed', feed, 1080, 1350), ('cips-exam-booking-story', story, 1080, 1920)]:
        open(f'/tmp/{name}.html', 'w').write(html)
        pg = b.new_page(viewport={'width': W, 'height': H})
        pg.goto(f'file:///tmp/{name}.html'); pg.wait_for_timeout(800)
        pg.screenshot(path=f'{OUT}/{name}.png')
    b.close()
print('ok')
