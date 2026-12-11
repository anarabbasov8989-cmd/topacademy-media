# CIPS fun chat video, 11 Dec 2026: "28 December. The boss found unused budget"
import sys
sys.path.insert(0, '/home/claude/topacademy-media/templates')
from fun_lib import *
OUT = '/home/claude/topacademy-media/posts/2026-12-11'
SCR = '/tmp/claude-0/-home-claude-topacademy-media/f872e17c-2825-5fb0-89a6-d803dd5a4a4a/scratchpad'
scenes = [
(3.4, f'''<div class="hook"><div class="e pop">💰</div><h1 class="up" {d(.3)}>28 dekabr.<br><em>Müdir büdcə tapdı…</em></h1><p class="en up" {d(.8)}>28 December. The boss found unused budget…</p><p class="up" {d(1.3)} style="font-size:42px;font-weight:700;margin-top:30px">Satınalmaçı panikada 😬</p></div>''', ''),
(12.0, chat('Müdir · Boss', '👔', '#f2b134', [
 ("boss", 0.5, "Təcili! Büdcədə 50 000 AZN qalıb 💰", "Urgent! 50,000 AZN is left in the budget"),
 ("boss", 2.4, "31 dekabra qədər xərclənməlidir, yoxsa yanır 🔥", "Spend it by 31 December or we lose it"),
 ("me", 4.6, "Nə alaq? 😳", "What do we buy?"),
 ("boss", 6.0, "Nə olursa! Kreslo, printer, kofe aparatı… 🪑🖨️☕", "Anything! Chairs, printers, coffee machines…"),
 ("me big", 8.6, "Bütün təchizatçılar artıq tətildədir 🎄🫠", "All the suppliers are already on holiday")]), 'chatpad'),
(3.2, f'''<div class="q"><div class="e pop">😂</div><h1 class="up" {d(.3)}>Tanış gəlir?</h1><p class="en up" style="animation-delay:.6s;font-size:48px;margin-top:20px">Sound familiar?</p></div>''', ''),
(7.2, f'''<div class="h up">“Use it or lose it”<br><span style="color:#f2b134">pis satınalmadır</span><span class="en">is bad buying</span></div>
<div class="pt up" {d(1.0)}><i>📅</i><div><b>Xərcləri il boyu planlayın</b><small>Plan spend across the year</small></div></div>
<div class="pt up" {d(1.7)}><i>🎯</i><div><b>Lazım olanı alın, qalanı yox</b><small>Buy what you need, not what's left</small></div></div>
<div class="pt up" {d(2.4)}><i>🤝</i><div><b>Maliyyə ilə əvvəlcədən danışın</b><small>Talk to finance before December</small></div></div>''', 'center'),
(6.5, cta(0), 'center'),
]
html = f'{SCR}/fun_budget.html'
build(html, scenes)
if 'stills' in sys.argv:
    stills(html, [(0, 2.5), (1, 11.5), (2, 2.5), (3, 4.5), (4, 4)], f'{SCR}/budget_stills.png')
else:
    print(render(html, f'{OUT}/fun-unused-budget.mp4'))
