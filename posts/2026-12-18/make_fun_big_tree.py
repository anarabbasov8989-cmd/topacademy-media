# CIPS fun chat video, 18 Dec 2026: "A big tree" is not a specification (6 m tree, 2.7 m ceiling)
import sys
sys.path.insert(0, '/home/claude/topacademy-media/templates')
from fun_lib import *
OUT = '/home/claude/topacademy-media/posts/2026-12-18'
SCR = '/tmp/claude-0/-home-claude-topacademy-media/f76bb0c5-764e-5a3e-bace-2c142a270c6b/scratchpad'

def tree_room(h=900):  # 6 m tree bent under a 2.7 m office ceiling
    s = f'<svg width="920" height="{h}" viewBox="0 0 920 {h}"><rect width="920" height="{h}" fill="#dbe7f3"/><rect width="920" height="70" fill="#9fb0c2"/>'
    s += f'<rect y="{h-150}" width="920" height="150" fill="#b9c7d6"/>'
    # trunk + lower tiers standing, top bent along the ceiling
    s += '<g class="sway"><rect x="580" y="700" width="44" height="60" fill="#7a4a22"/>'
    s += '<path d="M602,330 L790,710 L414,710Z" fill="#1f8a5b"/><path d="M602,190 L740,450 L464,450Z" fill="#1f8a5b"/>'
    s += '<path d="M540,72 L602,200 L664,72Z" fill="#1f8a5b"/><path d="M380,72 L560,72 L560,150 Z" fill="#1f8a5b"/><path d="M200,72 L400,72 L400,130Z" fill="#1f8a5b"/>'
    s += ''.join(f'<circle cx="{x}" cy="{y}" r="15" fill="{c}"/>' for x, y, c in [(560,600,'#e0565b'),(650,640,'#f2b134'),(700,560,'#57c1ff'),(520,480,'#f2b134'),(610,400,'#e0565b'),(640,300,'#57c1ff'),(470,100,'#e0565b'),(300,90,'#f2b134')])
    s += '<path d="M190,76 l12,26 28,2 -22,18 7,28 -25,-15 -25,15 7,-28 -22,-18 28,-2Z" fill="#ffd34d"/></g>'
    s += '<g class="shake" style="animation-delay:2.2s;transform-box:fill-box;transform-origin:center"><line x1="860" y1="74" x2="860" y2="750" stroke="#e0565b" stroke-width="8" stroke-dasharray="20 12"/><text x="845" y="420" text-anchor="end" font-family="Inter" font-weight="800" font-size="52" fill="#e0565b">2,7 m</text></g>'
    return s + person(190, 520, 1.25, '#2bc4a0', '#3b2a1e', sweat=True, td=2.4, tn=10) + '</svg>'

scenes = [
(3.2, f'''<div class="hook"><div class="e pop">🎄😅</div><h1 class="up" {d(.3)}>Müdir:<br><em>“Ofisə yolka alın. Böyük olsun!”</em></h1><p class="en up" {d(.8)}>Boss: “Buy a tree for the office. A big one!”</p></div>''', ''),
(11.4, chat('Müdir · Boss', '👔', '#7fa8ff', [
 ("me", 0.5, "Tapdım! 🎄 6 metr, həm də endirimlə! 💪", "Found one! 6 metres, and it's on sale!"),
 ("boss", 2.4, "Əla! 😍 Böyükdür!", "Great! It's big!"),
 ("boss", 4.0, "…Bir dəqiqə. Bəs tavanımız neçə metrdir? 😳", "…Wait. How high is our ceiling?"),
 ("me", 6.0, "2,7 metr… 🫠", "2.7 metres…"),
 ("boss big", 7.8, "Onda yolkanı UZANDIRIB qoyarıq! 😤🎄", "Then we'll lay the tree down sideways!")]), 'chatpad'),
(5.6, f'''<div class="cap up">Ertəsi gün ofisdə… 🏢<span class="en">The next day at the office…</span></div><div class="panel pop" {d(.2)}>{tree_room()}
<div class="bub r shake" style="animation-delay:2.4s;left:24px;top:200px;font-size:40px">Amma ucuz idi! 😭<small>But it was cheap!</small></div></div>''', 'stack mid'),
(8.2, f'''<div class="h up">“Böyük” <span style="color:#f2b134">spesifikasiya deyil</span><span class="en">“Big” is not a specification</span></div>
<div class="pt up" {d(1.0)}><i>📏</i><div><b>Ölçülə bilən tələb yazın</b><small>Write it so you can measure it: “max 2.5 m, with a stand”</small></div></div>
<div class="pt up" {d(2.0)}><i>🗣️</i><div><b>Almadan əvvəl istifadəçidən soruşun</b><small>Ask the user first: where, what for, how many?</small></div></div>
<div class="pt up" {d(3.0)}><i>✅</i><div><b>Ucuz ≠ düzgün</b><small>The right quality is the one that fits the need</small></div></div>''', 'center'),
(5.6, cta(0), 'center'),
]
html = f'{SCR}/fun_tree.html'
build(html, scenes)
if 'stills' in sys.argv:
    stills(html, [(0, 2.5), (1, 11), (2, 4.5), (3, 6), (4, 5)], f'{SCR}/tree_stills.png')
else:
    print(render(html, f'{OUT}/fun-big-tree-spec.mp4'))
