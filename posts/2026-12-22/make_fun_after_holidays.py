# CIPS fun chat + cartoon, 22 Dec 2026: "Bayramdan sonra" (which holiday?)
import sys
sys.path.insert(0, '/home/claude/topacademy-media/templates')
from fun_lib import *
OUT = '/home/claude/topacademy-media/posts/2026-12-22'
SCR = '/tmp/claude-0/-home-claude-topacademy-media/be60040a-7c47-5372-b628-8d40bc133ec2/scratchpad'
def beach(td, tn, h=740):
    s = f'<svg width="920" height="{h}" viewBox="0 0 920 {h}"><rect width="920" height="{h}" fill="#8fdcff"/><circle cx="130" cy="330" r="62" fill="#ffd34d"/>'
    s += '<rect y="400" width="920" height="140" fill="#2f9fd8"/><g class="wave"><path d="M-80,430 q40,-22 80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0" stroke="#fff9" stroke-width="8" fill="none"/></g>'
    s += f'<rect y="530" width="920" height="{h-530}" fill="#f3d79b"/>'
    s += '<g class="sway"><path d="M770,640 Q800,460 760,300" stroke="#8a5a2b" stroke-width="30" fill="none" stroke-linecap="round"/><g fill="#1f8a5b"><path d="M760,300 q-130,-70 -190,40 q110,-40 190,-40Z"/><path d="M760,300 q110,-90 190,30 q-100,-40 -190,-30Z"/><path d="M760,300 q-60,-130 -150,-90 q90,10 150,90Z"/><path d="M760,300 q50,-130 140,-90 q-90,10 -140,90Z"/></g></g>'
    return s + person(370, 430, 1.25, '#ff8a3d', '#2a1a10', glasses=True, drink=True, td=td, tn=tn) + '</svg>'
def day(t, sub, em, delay): return f'<div class="pt up" {d(delay)}><i>{em}</i><div><b style="font-size:46px">{t}</b><small>{sub}</small></div></div>'
CSS = '.panel .bub{max-width:600px}'
scenes = [
(3.0, f'''<div class="hook"><div class="e pop">📞🎄</div><h1 class="up" {d(.3)} style="font-size:112px">Təchizatçı:<br><em>“Bayramdan sonra”</em></h1><p class="en up" {d(.8)}>Supplier: “After the holidays”</p><p class="up" {d(1.2)} style="font-size:42px;font-weight:700;margin-top:30px">Bəs… hansı bayramdan? 🤔</p></div>''', ''),
(8.4, chat('Təchizatçı 😎', '😎', '#ff8a3d', [
 ("me", 0.4, "Salam! Yük nə vaxt gəlir?", "Hi! When does the delivery arrive?"),
 ("boss", 1.6, "Bayramdan sonra 🎄", "After the holidays"),
 ("me", 2.8, "Bəs qiymət təklifi?", "And the quotation?"),
 ("boss", 3.8, "Bayramdan sonra 🎄", "After the holidays"),
 ("me", 5.0, "Hansı bayramdan sonra?! 🤨", "After WHICH holiday?!"),
 ("boss", 6.3, "…yazır ✍️", "…typing")]), 'chatpad'),
(6.4, f'''<div class="cap up">Təchizatçı bu an 🏖️<span class="en">The supplier right now</span></div><div class="panel pop" {d(.2)}>{beach(1.0, 14)}
<div class="bub y pop" style="animation-delay:1.0s;right:30px;top:36px">Yeni il… Çin Yeni ili…<br>sonra da Novruz 😎🍹<small>New Year… Chinese New Year… then Novruz</small></div></div>''', 'stack mid'),
(5.2, f'''<div class="cap up">Satınalmaçı bu an 🫠<span class="en">The buyer right now</span></div><div class="panel pop" {d(.2)}>{office(screen="ETA: 🎄?", td=1.2, tn=10, sweat=True, phone=True, clock_fast=True, screen_col="#ff9a9d")}
<div class="bub r shake" style="animation-delay:1.2s;right:30px;top:40px">Novruz MARTDADIR! 😭<small>Novruz is in MARCH!</small></div></div>''', 'stack mid'),
(7.6, f'''<div class="h up">“Bayramdan sonra” <span style="color:#f2b134">tarix deyil</span><span class="en">“After the holidays” is not a date</span></div>
{day('Dəqiq tarix istəyin','“12 yanvar, saat 12:00-dək”<br>Ask for an exact date: 12 January, by 12:00','📅',.9)}
{day('Yazılı təsdiq alın','E-poçt və ya sifariş təsdiqi, zəng yox<br>Get it in writing, not only by phone','✍️',1.8)}
{day('Gecikərsə nə olacaq?','Növbətçi əlaqə və plan B: indi razılaşın<br>Agree a duty contact and a plan B now','🔁',2.7)}''', 'center'),
(5.2, cta(0), 'center'),
]
html = f'{SCR}/fun_after.html'
build(html, scenes, CSS)
if 'stills' in sys.argv:
    stills(html, [(0, 2.6), (1, 8), (2, 5), (3, 4.5), (4, 7), (5, 4.8)], f'{SCR}/after_stills.png')
else:
    print(render(html, f'{OUT}/fun-after-the-holidays.mp4'))
