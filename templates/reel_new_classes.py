# Reel version of the approved 2 Dec "Dekabr qruplarına qeydiyyat başladı" photo post (for Instagram ads), 9:16, ~22 s.
# Same look as the photo (blue gradient, red accent, Poppins/Inter), animated; ends on the original story image.
# Text kept inside the Reels safe area (approx. y 230-1480). Run: python3 reel_new_classes.py [render]
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fun_lib import render, stills
R = '/home/claude/topacademy-media'
OUT = R + '/posts/2026-12-03/reel-new-classes'
os.makedirs(OUT, exist_ok=True)
A = R + '/assets'

HEAD = '''<!DOCTYPE html><html lang="az"><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:Poppins,Inter,sans-serif;background:#081530;width:1080px;height:1920px;overflow:hidden;color:#fff}
.s{width:1080px;height:1920px;position:absolute;inset:0;display:none;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:250px 70px 440px;overflow:hidden;
 background:linear-gradient(160deg,#081530 0%,#0b1f45 45%,#13398a 100%)}
.s.on{display:flex}
.arc{position:absolute;border-radius:50%;border:120px solid rgba(43,110,200,.14);animation:drift var(--d) linear both}
@keyframes drift{to{transform:translate(-60px,50px)}}
.veil{position:absolute;inset:0;background:#081530;z-index:9;animation:veil var(--d) linear both}
@keyframes veil{0%{opacity:1}5%{opacity:0}95%{opacity:0}100%{opacity:1}}
.brand{position:absolute;left:70px;right:70px;top:110px;display:flex;justify-content:space-between;align-items:center;z-index:3}
.brand img{height:84px}.web{border:2px solid #f2b134;color:#f2b134;padding:8px 22px;border-radius:30px;font-weight:700;font-size:28px;font-family:Inter}
.foot{position:absolute;left:0;right:0;bottom:300px;text-align:center;font-family:Inter;font-size:28px;color:#8fb3d1;z-index:3}.foot b{color:#fff}
.up{animation:up .55s cubic-bezier(.2,.8,.2,1) both}@keyframes up{from{opacity:0;transform:translateY(60px)}to{opacity:1;transform:none}}
.pop{animation:pop .5s cubic-bezier(.3,1.6,.5,1) both}@keyframes pop{from{opacity:0;transform:scale(.5)}to{opacity:1;transform:scale(1)}}
.shake{animation:pop .5s cubic-bezier(.3,1.6,.5,1) both,shake .5s .55s both}
@keyframes shake{0%,100%{transform:translateX(0)}20%{transform:translateX(-16px)}40%{transform:translateX(16px)}60%{transform:translateX(-10px)}80%{transform:translateX(10px)}}
.left{animation:left .6s cubic-bezier(.2,.8,.2,1) both}@keyframes left{from{opacity:0;transform:translateX(-120px)}to{opacity:1;transform:none}}
.zoom{animation:zoom var(--d) linear both}@keyframes zoom{from{transform:scale(1.12)}to{transform:scale(1)}}
h1{font-weight:800;text-transform:uppercase;line-height:1.08;letter-spacing:-.5px}
.red{background:#e0393e;padding:0 18px;display:inline-block}
.en{font-family:Inter;color:#8fb3d1;font-weight:500}
.card{display:flex;align-items:center;gap:22px;background:rgba(19,41,75,.9);border-left:8px solid #e0393e;border-radius:16px;padding:24px 30px;font-size:42px;font-weight:700;text-align:left;width:900px}
.card i{font-style:normal;font-size:50px}.card small{display:block;font-family:Inter;font-size:26px;color:#8fb3d1;font-weight:500;margin-top:2px}
.bul{font-size:36px;line-height:1.3;text-align:left;width:900px;display:flex;gap:18px;align-items:flex-start}.bul::before{content:"";flex:none;width:14px;height:14px;border-radius:50%;background:#e0393e;margin-top:20px}
.bar{background:#e0393e;border-radius:16px;padding:22px 40px;font-size:56px;font-weight:800;font-style:italic}
.pill{background:#f2b134;color:#0b1b33;border-radius:22px;padding:26px 40px;font-weight:800}
</style></head><body>
'''
BR = f'<div class="brand"><img src="file://{A}/logo-topacademy.png"><span class="web">topacademy.az</span></div>'
FT = '<div class="foot"><b>Anar Abbasov</b> · Lead Instructor, Top Academy</div>'
ARCS = '<div class="arc" style="width:1000px;height:1000px;right:-520px;top:820px"></div><div class="arc" style="width:760px;height:760px;right:-470px;top:-300px;border-width:90px"></div>'
def d(x): return f'style="animation-delay:{x}s"'

S = [
# 1 hook
(3.6, f'''<div class="up" {d(.2)} style="font-size:52px;font-weight:600">Satınalma və təchizatda<br>karyera qurmaq istəyirsən? 🚀</div>
<h1 class="shake" {d(1.1)} style="font-size:104px;margin-top:70px"><span class="red">DEKABR</span><br>QRUPLARINA<br>QEYDİYYAT<br>BAŞLADI!</h1>'''),
# 2 CIPS approved centre
(3.6, f'''<img class="pop" {d(.2)} src="file://{A}/logo-cips-approved-centre.png" style="height:260px">
<div class="up" {d(.8)} style="font-size:52px;font-weight:700;line-height:1.25;margin-top:60px">Beynəlxalq akkreditasiyalı,<br><span style="color:#f2b134">CIPS tərəfindən təsdiqlənmiş</span><br>tədris mərkəzi</div>
<div class="en up" {d(1.4)} style="font-size:32px;margin-top:24px">CIPS Approved Study Centre · Baku</div>'''),
# 3 instructor
(4.8, f'''<div style="display:flex;gap:30px;align-items:flex-end;width:940px;margin-top:10px">
<div class="left" {d(.15)} style="width:420px;height:660px;border-radius:24px;overflow:hidden;flex:none;border:6px solid #f2b134"><img src="file://{A}/anar-standing.png" style="width:100%;height:100%;object-fit:cover;object-position:center 12px"></div>
<div style="text-align:left;flex:1"><div class="up" {d(.5)} style="font-size:30px;color:#f2b134;font-weight:700;letter-spacing:3px">MÜƏLLİM</div>
<h1 class="up" {d(.6)} style="font-size:66px;margin-top:8px">ANAR<br>ABBASOV</h1></div></div>
<div style="display:flex;flex-direction:column;gap:22px;margin-top:44px">
<div class="bul up" {d(1.3)}>9 ildən artıq satınalma və təchizat təcrübəsi, CIPS Associate Member</div>
<div class="bul up" {d(1.9)}>“20 addımda satınalma və təchizat” kitabının müəllifi</div>
<div class="bul up" {d(2.5)}>Supply Chain Talks təliminin rəhbəri</div></div>'''),
# 4 courses
(4.6, f'''<div class="up" {d(.1)} style="font-size:34px;color:#f2b134;font-weight:700;letter-spacing:4px">KURSLARIMIZ · OUR COURSES</div>
<div style="display:flex;flex-direction:column;gap:28px;margin-top:50px">
<div class="card left" {d(.5)}><i>🏅</i><div>CIPS Level 2 · L2M1<small>Beynəlxalq CIPS sertifikatına ilk addım</small></div></div>
<div class="card left" {d(1.1)}><i>📘</i><div>Satınalma və Təchizatın Əsasları<small>Procurement &amp; Supply Fundamentals</small></div></div>
<div class="card left" {d(1.7)}><i>💬</i><div>Təchizat Zənciri üçün İngilis Dili<small>English for Supply Chain</small></div></div></div>'''),
# 5 motivation + start
(3.4, f'''<div class="up" {d(.2)} style="font-size:70px;font-weight:700;line-height:1.2">Sən də uğurlu<br>tələbələrimiz<br>siyahısında ol! 🎓</div>
<div class="bar pop" {d(1.3)} style="margin-top:80px">Başlama tarixi: Dekabr</div>'''),
# 6 CTA
(3.6, f'''<div class="up" {d(.1)} style="font-size:48px;font-weight:600">Dekabrda başlayırıq 🎓</div>
<div class="pill pop" {d(.6)} style="margin-top:50px"><div style="font-size:62px">📩 Qeydiyyat üçün yaz</div><div style="font-size:40px;margin-top:8px;font-family:Inter">WhatsApp +994 77 542 67 36</div></div>
<div class="up" {d(1.2)} style="font-size:48px;font-weight:700;margin-top:50px">topacademy.az</div>'''),
]

html = HEAD
for k, (dd, body) in enumerate(S):
    html += f'<section class="s" id="s{k}" data-d="{dd}" style="--d:{dd}s"><div class="veil"></div>{ARCS}{BR}{body}{FT}</section>\n'
html += '</body></html>'
import re
html = re.sub(r'style="(animation-delay:[\d.]+s)" style="', r'style="\1;', html)
open(OUT + '/reel.html', 'w').write(html)
if 'render' in sys.argv:
    print(render(OUT + '/reel.html', OUT + '/new-classes-reel.mp4'))
else:
    stills(OUT + '/reel.html', [(0, 3), (1, 3), (2, 4.2), (3, 4), (4, 3), (5, 3)], '/tmp/claude-0/reel.png')
