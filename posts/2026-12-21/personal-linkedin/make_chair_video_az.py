# Personal LinkedIn video for Anar, 21 Dec 2026: "Why does it take 3 weeks to buy ONE chair?"
import sys, base64
sys.path.insert(0, '/home/claude/topacademy-media/templates')
from fun_lib import *
OUT = '/home/claude/topacademy-media/posts/2026-12-21/personal-linkedin'
SCR = '/tmp/claude-0/-home-claude-topacademy-media/efd107ca-3262-56d5-92ee-41034ca13e8f/scratchpad'
PORT = 'data:image/png;base64,' + base64.b64encode(open('/home/claude/topacademy-media/assets/anar-portrait.png','rb').read()).decode()
def chair(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-55" y="-150" width="110" height="130" rx="22" fill="#33475b"/>'
            f'<rect x="-70" y="-25" width="140" height="34" rx="14" fill="#33475b"/><rect x="-7" y="9" width="14" height="60" fill="#777"/>'
            f'<path d="M-55,75 L55,75 M0,69 L-45,95 M0,69 L45,95" stroke="#777" stroke-width="9" stroke-linecap="round"/>'
            f'<circle cx="-48" cy="98" r="9" fill="#222"/><circle cx="48" cy="98" r="9" fill="#222"/></g>')
def punch_scene(h=900):
    s = f'<svg width="920" height="{h}" viewBox="0 0 920 {h}"><rect width="920" height="{h}" fill="#dbe7f3"/>'
    s += f'<rect y="{h-180}" width="920" height="180" fill="#b9c7d6"/><rect x="600" y="90" width="250" height="180" rx="10" fill="#9fd3ff" stroke="#fff" stroke-width="12"/>'
    s += '<g class="truckin">' + chair(470, 700, 1.25) + '<rect x="395" y="610" width="150" height="40" rx="8" fill="#f2b134" transform="rotate(-8 470 630)"/></g>'
    s += person(190, 540, 1.2, '#2bc4a0', '#3b2a1e', smile=True)
    s += '<g class="pop" style="animation-delay:1.6s;transform-box:fill-box">' + person(740, 540, 1.2, '#3d5a99', '#555', td=2.0, tn=12) + '</g>'
    return s + '</svg>'
CSS = '''.truckin{animation:tin .9s cubic-bezier(.2,.8,.2,1) .2s both}@keyframes tin{from{transform:translateX(-700px)}to{transform:none}}
.st{width:920px;box-sizing:border-box;display:flex;align-items:center;gap:22px;background:#13294b;border-radius:18px;padding:14px 26px;margin-top:12px;border-left:8px solid #2bc4a0}
.st b{font-size:28px;color:#f2b134;min-width:140px}.st span{font-size:38px;font-weight:700}.st small{display:block;font-size:24px;color:#8fb3d1;font-weight:500}
.st.bad{border-left-color:#e0565b}
.end img{width:300px;height:300px;border-radius:50%;border:8px solid #f2b134;display:block;margin:0 auto}
.panel .bub{max-width:520px}'''
def st(day, t, az, delay, bad=False):
    return f'<div class="st up{" bad" if bad else ""}" {d(delay)}><b>{day}</b><div><span>{t}</span><small>{az}</small></div></div>'
steps = [('1-ci gün','“Hansı stul? Kimin üçün?”','“Which chair? For whom?”',0.3,False),
 ('2-ci gün','3 təchizatçıdan 3 təklif','3 quotes from 3 suppliers',1.0,False),
 ('4-cü gün','Müdir məzuniyyətdədir 🏖️','Manager on holiday',1.7,True),
 ('8-ci gün','Büdcə təsdiqləndi ✅','Budget approved',2.4,False),
 ('9-cu gün','Sifariş göndərildi 📄','Purchase order sent',3.1,False),
 ('12-ci gün','Təchizatçı: “Stokda yoxdur 🙃”','Supplier: “Out of stock”',3.8,True),
 ('19-cu gün','Çatdırılma 🚚','Delivery',4.5,False),
 ('20-ci gün','Faktura uyğun gəlmir 🧾','Invoice doesn’t match',5.2,True)]
scenes = [
(3.2, f'''<div class="hook"><div class="e pop">🪑⏳</div><h1 class="up" {d(.3)} style="font-size:104px">Bir stul almaq<br>niyə <em>3 həftə</em><br>çəkir?</h1><p class="en up" {d(.9)}>Why does it take 3 weeks to buy ONE chair? 😅</p></div>''', ''),
(7.0, chat('Satınalma · Procurement', '🛒', '#2bc4a0', [
 ("me", 0.4, "Salam! Mənə sadəcə bir stul lazımdır 🪑 Bu gün ala bilərsiniz?", "Hi! I just need a chair. Can you buy it today?"),
 ("boss", 2.2, "Əlbəttə! 🙂 Hansı model? Kimin üçün? Hansı büdcədən? Kim təsdiq edir?", "Sure! Which model? For whom? What budget? Who approves?"),
 ("me big", 4.6, "…adi bir stul? 🤷", "…a normal one?")]), 'chatpad'),
(8.2, f'''<div class="cap up" style="font-size:52px">Heç kimin görmədiyi addımlar 👀<span class="en">What nobody sees</span></div>{''.join(st(*x) for x in steps)}''', 'stack'),
(6.4, f'''<div class="cap up">21-ci gün. Nəhayət! 🎉<span class="en">Day 21. Finally!</span></div><div class="panel pop" {d(.2)}>{punch_scene()}
<div class="bub y pop" style="animation-delay:1.0s;left:24px;top:30px;font-size:42px">Stulunuz gəldi! 🪑🎉<small>Your chair is here!</small></div>
<div class="bub r shake" style="animation-delay:2.4s;right:24px;top:150px;font-size:42px">Ay… mən keçən həftə başqa ofisə köçmüşəm 😅<small>Oh… I moved to another office last week</small></div></div>''', 'stack mid'),
(7.2, f'''<div class="h up">Satınalma yavaş deyil.<br><span style="color:#f2b134">Aydın olmayan sorğu yavaşdır.</span><span class="en">Procurement isn’t slow. Unclear requests are.</span></div>
<div class="pt up" {d(1.2)}><i>🎯</i><div><b>NƏ lazımdır, dəqiq</b><small>Model, ölçü, say · WHAT exactly</small></div></div>
<div class="pt up" {d(2.1)}><i>📅</i><div><b>NƏ VAXTA</b><small>Dəqiq tarix, “təcili” yox · BY WHEN: a real date</small></div></div>
<div class="pt up" {d(3.0)}><i>💡</i><div><b>NİYƏ və hansı büdcədən</b><small>Təsdiq tez olsun · WHY and WHICH budget</small></div></div>''', 'center'),
(5.0, f'''<div class="end" style="text-align:center"><img class="pop" src="{PORT}"><div class="up" {d(.4)} style="font-size:64px;font-weight:800;margin-top:36px">Anar Abbasov</div>
<div class="up" {d(.6)} style="font-size:38px;color:#8fb3d1;margin-top:10px">CIPS müəllimi · Top Academy, Bakı</div>
<div class="pop" {d(1.3)} style="margin-top:60px;background:#f2b134;color:#0b1b33;border-radius:26px;padding:28px 36px;font-size:46px;font-weight:800">Sizin şirkətdə bir stul neçə günə alınır? 👇<small style="display:block;font-size:30px;font-weight:600;margin-top:8px">How long does a chair take in your company?</small></div></div>''', 'center'),
]
html = f'{SCR}/chair_az.html'
build(html, scenes, CSS)
if 'stills' in sys.argv:
    stills(html, [(0, 3), (1, 6.8), (2, 8), (3, 6.2), (4, 7), (5, 4.8)], f'{SCR}/chair_az_stills.png')
else:
    print(render(html, f'{OUT}/bir-stul-3-hefte-az.mp4'))
