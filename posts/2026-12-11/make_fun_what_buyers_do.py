# CIPS fun cartoon, 11 Dec 2026: "What does a buyer actually do?" (what people think vs reality)
import sys
sys.path.insert(0, '/home/claude/topacademy-media/templates')
from fun_lib import *
OUT = '/home/claude/topacademy-media/posts/2026-12-11'
SCR = '/tmp/claude-0/-home-claude-topacademy-media/f872e17c-2825-5fb0-89a6-d803dd5a4a4a/scratchpad'

def card(who, who_en, emoji, line, line_en, shirt, hair, glasses=False, ln=4.2):
    face = f'<svg width="500" height="500" viewBox="-200 -130 400 400">{person(0, 0, 1.25, shirt, hair, glasses=glasses, td=0.9, tn=10)}</svg>'
    return (ln, f'''<div class="tag up">Satınalmaçı nə iş görür? · What does a buyer do?</div>
<div class="h up" style="animation-delay:.2s;text-align:center;margin-top:30px">{who}<span class="en">{who_en}</span></div>
<div style="position:relative;align-self:center;margin-top:30px"><div class="pop" style="animation-delay:.4s;width:460px;height:460px;border-radius:50%;background:#13294b;border:8px solid #f2b134;overflow:hidden;display:flex;align-items:center;justify-content:center">{face}</div><div class="pop" style="animation-delay:.9s;position:absolute;right:-20px;bottom:0;font-size:130px">{emoji}</div></div>
<div class="bub pop" style="animation-delay:1.3s;position:relative;align-self:center;margin-top:36px;text-align:center">{line}<small>{line_en}</small></div>''', 'center')

reality = office(screen='47 açıq PO', h=900, td=None, sweat=True, phone=True, clock_fast=True, screen_col='#ffb3b3')
scenes = [
(3.4, f'''<div class="hook"><div class="e pop">🤔</div><h1 class="up" {d(.3)}>Satınalmaçı<br><em>nə iş görür?</em></h1><p class="en up" {d(.8)}>What does a buyer actually do?</p><p class="up" {d(1.3)} style="font-size:42px;font-weight:700;margin-top:30px">Düşüncə vs Reallıq 😂</p></div>''', ''),
card('Dostlarım düşünür:', 'My friends think:', '🛍️', 'Bütün günü alış-veriş edir 😎', 'He goes shopping all day', '#7fa8ff', '#1f1f1f'),
card('Müdirim düşünür:', 'My boss thinks:', '📞', 'Bir zəng, endirim hazırdır 😌', 'One call and the discount is done', '#f2b134', '#6b4a2f', glasses=True),
card('Maliyyə düşünür:', 'Finance thinks:', '💸', 'Sadəcə pul xərcləyir 🙄', 'He just spends money', '#e0565b', '#3b2a1e'),
(6.4, f'''<div class="cap up">Reallıq: 😅<span class="en">Reality:</span></div><div class="panel pop" {d(.3)}>{reality}
<div class="bub r pop" style="animation-delay:.9s;left:30px;top:30px">3 tender, 2 müqavilə, 1 gecikən yük… 🫠<small>3 tenders, 2 contracts, 1 late delivery…</small></div>
<div class="bub y shake" style="animation-delay:3.2s;left:30px;bottom:30px">Və bu hələ bazar ertəsidir! 🤯<small>And it's only Monday!</small></div></div>''', 'stack mid'),
(7.0, f'''<div class="h up">Satınalma =<br><span style="color:#f2b134">dəyər yaratmaq</span><span class="en">Procurement = creating value</span></div>
<div class="pt up" {d(1.0)}><i>🔍</i><div><b>Doğru təchizatçını seçmək</b><small>Choose the right supplier</small></div></div>
<div class="pt up" {d(1.7)}><i>💰</i><div><b>Qiymətə yox, ümumi xərcə baxmaq</b><small>Look at total cost, not just price</small></div></div>
<div class="pt up" {d(2.4)}><i>🛡️</i><div><b>Riski idarə etmək</b><small>Manage risk before it hits</small></div></div>
<p class="up" {d(3.2)} style="font-size:38px;font-weight:700;margin-top:30px;text-align:center;color:#f2b134">CIPS məhz bunu öyrədir 🎓<span class="en" style="display:block;font-size:28px;margin-top:8px;color:#8fb3d1">This is what CIPS teaches</span></p>''', 'center'),
(6.5, cta(0), 'center'),
]
html = f'{SCR}/fun_buyer.html'
build(html, scenes)
if 'stills' in sys.argv:
    stills(html, [(0, 2.5), (1, 3.5), (2, 3.5), (3, 3.5), (4, 5.5), (5, 5), (6, 4)], f'{SCR}/buyer_stills.png')
else:
    print(render(html, f'{OUT}/fun-what-buyers-do.mp4'))
