# Fundamentals fun cartoon + chat, 21 Dec 2026: "Bayramdan əvvəl son həftə": the buyer's to-do list vs reality
import sys
sys.path.insert(0, '/home/claude/topacademy-media/templates')
from fun_lib import *
OUT = '/home/claude/topacademy-media/posts/2026-12-21'
SCR = '/tmp/claude-0/-home-claude-topacademy-media/efd107ca-3262-56d5-92ee-41034ca13e8f/scratchpad'
def tree(x=110, y=330):
    return f'<g transform="translate({x},{y}) scale(.55)"><path d="M0,0 L90,150 L-90,150Z" fill="#1f8a5b"/><path d="M0,90 L120,280 L-120,280Z" fill="#1f8a5b"/><rect x="-18" y="280" width="36" height="34" fill="#7a4a22"/><circle cx="-30" cy="130" r="12" fill="#e0565b"/><circle cx="35" cy="210" r="12" fill="#f2b134"/><circle cx="-50" cy="250" r="12" fill="#57c1ff"/><path d="M0,-40 l11,25 27,2 -21,18 6,26 -23,-14 -23,14 6,-26 -21,-18 27,-2Z" fill="#ffd34d"/></g>'
CSS = '.panel .bub{max-width:560px}'
scenes = [
(3.0, f'''<div class="hook"><div class="e pop">🎄📋</div><h1 class="up" {d(.3)} style="font-size:104px">Bayramdan əvvəl<br><em>son iş həftəsi</em></h1><p class="en up" {d(.8)}>The last working week before the holidays</p><p class="up" {d(1.2)} style="font-size:42px;font-weight:700;margin-top:30px">Satınalmaçının planı vs reallıq 😂</p></div>''', ''),
(5.5, f'''<div class="cap up">Bazar ertəsi, 09:00 ☕<span class="en">Monday, 9:00</span></div><div class="panel pop" {d(.2)}>{office(screen="İşlər: 3 ✅", td=1.0, tn=10, sweat=False, smile=False, phone=False, extra=tree(), screen_col="#9be7c4")}
<div class="bub y pop" style="animation-delay:1.0s;right:30px;top:40px">Bu həftə cəmi 3 iş.<br>Sakit həftədir 😌<small>Only 3 tasks this week. A calm week.</small></div></div>''', 'stack mid'),
(7.6, chat('Ofis 🎄 · Office group', '👥', '#3d5a99', [
 ("boss", 0.4, "Satış: 31-dək 500 ədəd lazımdır! 🙏", "Sales: we need 500 units by the 31st!"),
 ("boss", 1.7, "Anbar: rəfdə yer yoxdur 📦", "Warehouse: there's no space on the shelves"),
 ("boss", 3.0, "Maliyyə: fakturaları BU GÜN bağlayırıq! 🧾", "Finance: we close invoices TODAY!"),
 ("boss", 4.3, "Müdir: hədiyyələr də sizdədir 🎁", "Boss: and the gifts are on you"),
 ("boss big", 5.6, "Təchizatçı: biz 26-dan bağlıyıq 🎄😎", "Supplier: we close on the 26th")]), 'chatpad'),
(6.0, f'''<div class="cap up">Cümə axşamı, 19:47 🫠<span class="en">Thursday, 7:47 pm</span></div><div class="panel pop" {d(.2)}>{office(screen="İşlər: 27 ❗", td=1.3, tn=12, sweat=True, phone=True, clock_fast=True, extra=tree(), screen_col="#ff9a9d")}
<div class="bub r shake" style="animation-delay:1.3s;right:30px;top:40px">3 iş idi…<br>27 oldu?! 😭<small>It was 3 tasks… now it's 27?!</small></div></div>''', 'stack mid'),
(7.4, f'''<div class="h up">Son həftənin <span style="color:#f2b134">3 qaydası</span><span class="en">3 rules for the last week before the break</span></div>
<div class="pt up" {d(.9)}><i>📢</i><div><b style="font-size:42px">“Son sorğu tarixi” elan edin</b><small>Satışa, anbara, müdirə: məs. 24 dekabr<br>Tell everyone your last request date</small></div></div>
<div class="pt up" {d(1.8)}><i>📋</i><div><b style="font-size:42px">Açıq sifarişləri siyahılayın</b><small>Çatdırılması 30 dekabrdan sonra olanlara indi zəng edin<br>List open orders, call the late ones now</small></div></div>
<div class="pt up" {d(2.7)}><i>🔥</i><div><b style="font-size:42px">Yanvara sürüşə bilən iş əvvəl</b><small>Tətil 31 dekabr – 4 yanvar<br>Do first what could slip into January</small></div></div>''', 'center'),
(5.5, cta(1), 'center'),
]
html = f'{SCR}/fun_last_week.html'
build(html, scenes, CSS)
if 'stills' in sys.argv:
    stills(html, [(0, 2.8), (1, 5), (2, 7.4), (3, 5.8), (4, 7), (5, 5)], f'{SCR}/last_week_stills.png')
else:
    print(render(html, f'{OUT}/fun-last-week-todo.mp4'))
