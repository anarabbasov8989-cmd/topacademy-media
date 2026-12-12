# Fundamentals fun cartoon, 12 Dec 2026: "A buyer's New Year resolutions" (resolution vs reality)
import sys
sys.path.insert(0, '/home/claude/topacademy-media/templates')
from fun_lib import *
OUT = '/home/claude/topacademy-media/posts/2026-12-12'
SCR = '/tmp/claude-0/-home-claude-topacademy-media/e06487f8-8803-5b78-a34f-60bbc1ae6abe/scratchpad'

def res(n, emoji, line, line_en, real, real_en, screen, scol, ln=5.6):
    pic = office(screen=screen, h=760, td=None, sweat=True, phone=False, screen_col=scol)
    return (ln, f'''<div class="tag up">Satınalmaçının Yeni il qərarları 🎄 · A buyer's New Year resolutions</div>
<div class="bub pop" style="animation-delay:.3s;position:relative;align-self:center;margin-top:34px;text-align:center;font-size:44px"><b style="color:#2bc4a0">Qərar #{n} {emoji}</b><br>{line}<small>{line_en}</small></div>
<div class="panel pop" style="animation-delay:.9s;margin-top:30px">{pic}
<div class="bub r shake" style="animation-delay:2.4s;left:30px;bottom:40px">{real}<small>{real_en}</small></div></div>''', 'stack mid')

scenes = [
(3.4, f'''<div class="hook"><div class="e pop">🎄</div><h1 class="up" {d(.3)}>Satınalmaçının<br><em>Yeni il qərarları</em></h1><p class="en up" {d(.8)}>A buyer's New Year resolutions</p><p class="up" {d(1.3)} style="font-size:42px;font-weight:700;margin-top:30px">Qərar vs Reallıq 😂</p></div>''', ''),
res(1, '😇', '2027-də bütün sifarişləri vaxtında verəcəyəm', 'I will place every order on time',
    '2 yanvar: “TƏCİLİ lazımdır!” 🔥', 'Jan 2: “We need it URGENTLY!”', 'TƏCİLİ!', '#ffb3b3'),
res(2, '📑', 'Hər alış üçün 3 təklif alacağam', 'I will get 3 quotes for every purchase',
    'Bazarda cəmi 1 təchizatçı var 🫠', 'There is only 1 supplier in the market', '1 təklif', '#ffe08a'),
res(3, '📧', 'Bütün e-poçtlara həmin gün cavab verəcəyəm', 'I will answer every email the same day',
    'Inbox: 1 248 oxunmamış 📩', 'Inbox: 1,248 unread', '1 248 📩', '#ffb3b3'),
(7.0, f'''<div class="h up">Qərar yox,<br><span style="color:#f2b134">sistem lazımdır</span><span class="en">You don't need a resolution. You need a system.</span></div>
<div class="pt up" {d(1.0)}><i>📅</i><div><b>Tələbatı və tədarük müddətini planlayın</b><small>Plan demand and lead times</small></div></div>
<div class="pt up" {d(1.7)}><i>🤝</i><div><b>Yeni təchizatçılar tapın və inkişaf etdirin</b><small>Find and develop new suppliers</small></div></div>
<div class="pt up" {d(2.4)}><i>✅</i><div><b>Prioritetləri müəyyən edin</b><small>Set priorities: urgent vs important</small></div></div>
<p class="up" {d(3.2)} style="font-size:38px;font-weight:700;margin-top:30px;text-align:center;color:#f2b134">Satınalma və Təchizatın Əsasları kursu bunu öyrədir 🎓<span class="en" style="display:block;font-size:28px;margin-top:8px;color:#8fb3d1">Procurement &amp; Supply Fundamentals teaches this</span></p>''', 'center'),
(6.5, cta(1), 'center'),
]
html = f'{SCR}/fun_resolutions.html'
build(html, scenes)
if 'stills' in sys.argv:
    stills(html, [(0, 2.5), (1, 4.5), (2, 4.5), (3, 4.5), (4, 5), (5, 4)], f'{SCR}/resolutions_stills.png')
else:
    print(render(html, f'{OUT}/fun-new-year-resolutions.mp4'))
