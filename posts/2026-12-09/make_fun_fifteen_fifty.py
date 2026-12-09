# English for SC fun cartoon, 9 Dec 2026: "Fifteen or fifty?" (a phone call with a foreign supplier goes wrong)
import sys
sys.path.insert(0, '/home/claude/topacademy-media/templates')
from fun_lib import *

OUT = '/home/claude/topacademy-media/posts/2026-12-09'
SCR = '/tmp/claude-0/-home-claude-topacademy-media/2e458cbe-483b-53e5-b9fa-9c39ff58b16d/scratchpad'

def pallets(n_rows=3, x0=40, y_base=700):
    t = ''
    for r in range(n_rows):
        for c in range(3):
            x = x0 + c * 150 + (r % 2) * 20
            y = y_base - r * 95
            t += (f'<g class="pop" style="animation-delay:{0.4 + 0.15 * (r * 3 + c)}s">'
                  f'<rect x="{x}" y="{y}" width="140" height="90" rx="6" fill="#c8924f" stroke="#8a5a2b" stroke-width="5"/>'
                  f'<line x1="{x}" y1="{y + 45}" x2="{x + 140}" y2="{y + 45}" stroke="#8a5a2b" stroke-width="4"/>'
                  f'<rect x="{x + 50}" y="{y}" width="40" height="90" fill="#e6c08a" opacity=".7"/></g>')
    return t

call_scene = office(screen='PO: 15 📦', h=900, td=0.8, tn=7, sweat=False, phone=True, screen_col='#9be7c4')
inset = (f'<div class="pop" style="animation-delay:2.4s;position:absolute;right:20px;bottom:20px;width:240px;height:240px;'
         f'border-radius:50%;overflow:hidden;border:8px solid #f2b134;background:#57c1ff;z-index:3">'
         f'<svg width="240" height="240" viewBox="-115 -95 230 230">'
         f'{person(0, 0, 1.1, "#ff8a3d", "#1f1f1f", glasses=True, headonly=True, td=2.7, tn=8)}</svg></div>')
friday_scene = office(screen='50 ?!', h=900, td=1.2, tn=8, sweat=True, phone=False, clock_fast=True,
                      screen_col='#ffb3b3', extra=pallets(4, x0=470, y_base=520))

scenes = [
(3.4, f'''<div class="hook"><div class="e pop">📞</div><h1 class="up" {d(.3)}>Xarici təchizatçıya<br><em>zəng…</em></h1><p class="en up" {d(.8)}>A phone call with a foreign supplier…</p><p class="up" {d(1.3)} style="font-size:42px;font-weight:700;margin-top:30px">English for Supply Chain 🇬🇧</p></div>''', ''),
(8.0, f'''<div class="cap up">Çərşənbə, telefonda ☎️<span class="en">Wednesday, on the phone</span></div><div class="panel pop" {d(.3)}>{call_scene}
<div class="bub pop" style="animation-delay:.8s;left:30px;top:30px">We need fifteen pallets by Friday. 📦<small>Cüməyə 15 palet lazımdır</small></div>{inset}
<div class="bub y pop" style="animation-delay:2.9s;right:40px;bottom:290px">FIFTY pallets? No problem! 😎<small>50 palet? Problem yoxdur!</small></div>
<div class="bub pop" style="animation-delay:5.2s;left:30px;bottom:30px;width:430px">Yes, perfect! 👍<small>Bəli, əla! (eşitmədi 🙉)</small></div></div>''', 'stack mid'),
(6.4, f'''<div class="cap up">Cümə, anbar 😱<span class="en">Friday, the warehouse</span></div><div class="panel pop" {d(.3)}>{friday_scene}
<div class="bub r shake" style="animation-delay:2.2s;left:30px;top:30px">50 palet gəldi?! Hara qoyaq?! 🤯<small>50 pallets arrived?! Where do we put them?!</small></div>
<div class="bub y pop" style="animation-delay:4.0s;left:30px;bottom:30px">Faktura da 50-yədir 🧾<small>And the invoice is for 50 too</small></div></div>''', 'stack mid'),
(7.4, f'''<div class="h up">Fifteen 🆚 fifty<span class="en">Telefonda rəqəmlər asanlıqla qarışır</span></div>
<div class="pt up" {d(1.0)}><i>🔢</i><div><b>Spell the number</b><small>“One-five. Fifteen.” · Rəqəmləri tək-tək deyin</small></div></div>
<div class="pt up" {d(1.7)}><i>🔁</i><div><b>Repeat it back</b><small>“Just to confirm: 15 pallets by Friday.” · Təkrar edin</small></div></div>
<div class="pt up" {d(2.4)}><i>✉️</i><div><b>Confirm in writing</b><small>“I'll send you an email to confirm.” · Yazılı təsdiqləyin</small></div></div>''', 'center'),
(6.5, cta(2), 'center'),
]

html = f'{SCR}/fun_fifteen.html'
build(html, scenes)
if 'stills' in sys.argv:
    stills(html, [(0, 2.5), (1, 6.5), (2, 5), (3, 4), (4, 4)], f'{SCR}/fifteen_stills.png')
else:
    print(render(html, f'{OUT}/fun-fifteen-or-fifty.mp4'))
