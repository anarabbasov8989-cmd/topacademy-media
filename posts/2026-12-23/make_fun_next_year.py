# English for SC fun chat + cartoon, 23 Dec 2026: "We'll deliver next year!"
import sys
sys.path.insert(0, '/home/claude/topacademy-media/templates')
from fun_lib import *
OUT = '/home/claude/topacademy-media/posts/2026-12-23'
SCR = '/tmp/claude-0/-home-claude-topacademy-media/32bf4932-e896-5d2b-a75d-ef0f2f61aace/scratchpad'
def ph(t, sub, em, delay): return f'<div class="pt up" {d(delay)}><i>{em}</i><div><b style="font-size:44px">{t}</b><small>{sub}</small></div></div>'
CSS = '.panel .bub{max-width:600px}'
scenes = [
(3.0, f'''<div class="hook"><div class="e pop">📧🎄</div><h1 class="up" {d(.3)} style="font-size:104px">Supplier:<br><em>“We’ll deliver next year!”</em></h1><p class="en up" {d(.8)}>Təchizatçı: “Gələn il çatdırarıq!”</p><p class="up" {d(1.2)} style="font-size:42px;font-weight:700;margin-top:30px">Today is 23 December 😅</p></div>''', ''),
(8.6, chat('Supplier 😎', '😎', '#ff8a3d', [
 ("me", 0.4, "Hi! When will you deliver our order?", "Salam! Sifarişimizi nə vaxt çatdırırsınız?"),
 ("boss", 1.7, "Next year! 🎉", "Gələn il!"),
 ("me", 2.9, "Great! January?", "Əla! Yanvarda?"),
 ("boss", 4.1, "Next year 😊", "Gələn il"),
 ("me", 5.3, "Next year has 12 months… 🤨", "Gələn ilin 12 ayı var…"),
 ("boss", 6.6, "Happy New Year! 🎄", "Yeni iliniz mübarək!")]), 'chatpad'),
(5.6, f'''<div class="cap up">The buyer reading “next year” 🫠<span class="en">Satınalmaçı “gələn il” sözünü oxuyur</span></div><div class="panel pop" {d(.2)}>{office(screen="ETA: 2027?", td=1.2, tn=10, sweat=True, phone=True, clock_fast=True, screen_col="#ff9a9d")}
<div class="bub r shake" style="animation-delay:1.2s;right:30px;top:40px">January… or DECEMBER 2027?! 😭<small>Yanvar… yoxsa 2027-nin dekabrı?!</small></div></div>''', 'stack mid'),
(8.0, f'''<div class="h up">Ask these 3 questions <span style="color:#f2b134">before they close</span><span class="en">Bağlanmadan əvvəl bu 3 sualı verin</span></div>
{ph('“What is your last dispatch date this year?”','Bu il son göndərmə tarixiniz nədir?','🚚',.9)}
{ph('“When do you reopen after the holidays?”','Bayramdan sonra nə vaxt açılırsınız?','🔓',1.8)}
{ph('“So the delivery date is 12 January, correct?”','Deməli, çatdırılma 12 yanvardır, düzdür?','📅',2.7)}''', 'center'),
(5.2, cta(2), 'center'),
]
html = f'{SCR}/fun_next_year.html'
build(html, scenes, CSS)
if 'stills' in sys.argv:
    stills(html, [(0, 2.6), (1, 8.2), (2, 5), (3, 7.5), (4, 4.8)], f'{SCR}/next_year_stills.png')
else:
    print(render(html, f'{OUT}/fun-next-year.mp4'))
