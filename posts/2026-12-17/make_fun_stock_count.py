# Fundamentals fun cartoon, 17 Dec 2026: year-end stock count chaos (same shelf, 3 people, 3 numbers)
import sys
sys.path.insert(0, '/home/claude/topacademy-media/templates')
from fun_lib import *
OUT = '/home/claude/topacademy-media/posts/2026-12-17'
SCR = '/tmp/claude-0/-home-claude-topacademy-media/2f6a2de5-b10f-5b03-b57c-e73abf18a7f2/scratchpad'
def box(x, y, w=92, h=78, c='#c99a5b'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{c}" stroke="#a87b40" stroke-width="4"/><rect x="{x+w/2-9}" y="{y}" width="18" height="{h}" fill="#e6c48f"/>'
def rack(x, y, cols=4, rows=3, gaps=()):  # warehouse shelf; y = top
    W = cols*104+24; s = ''
    for r in range(rows):
        for c in range(cols):
            if (r, c) not in gaps: s += box(x+18+c*104, y+r*128+36)
        s += f'<rect x="{x}" y="{y+r*128+114}" width="{W}" height="14" fill="#e0565b"/>'
    return s + f'<rect x="{x-8}" y="{y}" width="16" height="{rows*128+60}" fill="#3d5a99"/><rect x="{x+W-8}" y="{y}" width="16" height="{rows*128+60}" fill="#3d5a99"/>'
def room(h, body):
    return f'<svg width="920" height="{h}" viewBox="0 0 920 {h}"><rect width="920" height="{h}" fill="#e4ebf3"/><rect y="{h-170}" width="920" height="170" fill="#b9c7d6"/>{body}</svg>'
def clip(x, y, n, t):  # number on a clipboard
    return f'<g class="pop" style="animation-delay:{t}s;transform-box:fill-box;transform-origin:center"><rect x="{x-82}" y="{y-58}" width="164" height="128" rx="12" fill="#8a5a2e"/><rect x="{x-68}" y="{y-40}" width="136" height="98" fill="#fff"/><rect x="{x-30}" y="{y-70}" width="60" height="24" rx="8" fill="#556"/><text x="{x}" y="{y+32}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="62" fill="#e0565b">{n}</text></g>'
def count_scene(h=940):
    b = rack(60, 50, 7, 2, {(0, 3), (1, 5)})
    b += person(165, 520, 1.15, '#2bc4a0', '#3b2a1e', td=.8, tn=8) + person(460, 520, 1.15, '#e08a2e', '#777', td=2.2, tn=8) + person(755, 520, 1.15, '#3d5a99', '#555', td=3.6, tn=10)
    return room(h, b + clip(165, 790, 97, .7) + clip(460, 790, 104, 2.1) + clip(755, 790, 89, 3.5))
def truck_scene(h=940):
    t = '<g class="truckin"><rect x="360" y="330" width="530" height="330" rx="14" fill="#f4f7fb" stroke="#9fb0c2" stroke-width="6"/>' + ''.join(box(400+i*112, 560-r*84) for r in range(2) for i in range(4))
    t += '<path d="M360,660 L360,430 L270,430 L215,540 L215,660Z" fill="#e0565b"/><path d="M345,450 L283,450 L240,540 L345,540Z" fill="#9fd3ff"/><rect x="205" y="650" width="690" height="26" fill="#33475b"/>'
    t += ''.join(f'<circle cx="{c}" cy="690" r="46" fill="#222"/><circle cx="{c}" cy="690" r="18" fill="#9fb0c2"/>' for c in (300, 660, 790)) + '</g>'
    return room(h, t + person(130, 600, 1.1, '#2bc4a0', '#3b2a1e', sweat=True, td=3.6, tn=10) + '<g class="pop" style="animation-delay:1s;transform-box:fill-box">' + person(560, 560, 1.15, '#ff8a3d', '#1f1f1f', glasses=True, td=1.2, tn=12) + '</g>')
def tree_scene(h=1010):
    b = '<g transform="translate(0,60)"><g class="sway"><path d="M630,110 L740,300 L520,300Z" fill="#1f8a5b"/><path d="M630,210 L780,440 L480,440Z" fill="#1f8a5b"/><path d="M630,330 L820,600 L440,600Z" fill="#1f8a5b"/><rect x="606" y="600" width="48" height="40" fill="#7a4a22"/>'
    b += ''.join(f'<circle cx="{x}" cy="{y}" r="15" fill="{c}"/>' for x, y, c in [(600,270,'#e0565b'),(665,250,'#f2b134'),(560,410,'#57c1ff'),(640,390,'#e0565b'),(710,415,'#f2b134'),(510,565,'#f2b134'),(590,540,'#e0565b'),(670,560,'#57c1ff'),(750,570,'#e0565b')])
    b += '<path d="M630,62 l14,32 35,3 -27,23 8,34 -30,-18 -30,18 8,-34 -27,-23 35,-3Z" fill="#ffd34d"/></g>'
    b += box(490, 640, 140, 120) + box(634, 640, 140, 120) + box(562, 762, 140, 120)
    b += '<g class="shake" style="animation-delay:2.4s;transform-box:fill-box;transform-origin:center"><ellipse cx="632" cy="760" rx="205" ry="150" fill="none" stroke="#e0565b" stroke-width="14" stroke-dasharray="34 18"/></g></g>'
    return room(h, b + person(190, 590, 1.35, '#2bc4a0', '#3b2a1e', sweat=True, td=2.6, tn=12))
CSS = '.truckin{animation:tin 1s cubic-bezier(.2,.8,.2,1) .2s both}@keyframes tin{from{transform:translateX(900px)}to{transform:none}}'
scenes = [
(3.2, f'''<div class="hook"><div class="e pop">📦😱</div><h1 class="up" {d(.3)} style="font-size:112px">Eyni rəf.<br>3 nəfər.<br><em>3 fərqli rəqəm.</em></h1><p class="en up" {d(.8)}>Same shelf. 3 people. 3 different numbers.</p><p class="up" {d(1.3)} style="font-size:42px;font-weight:700;margin-top:30px">İl sonu inventarizasiyası 😂</p></div>''', ''),
(6.6, f'''<div class="cap up">Sistemdə: 100 qutu 🖥️<span class="en">The system says: 100 boxes</span></div><div class="panel pop" {d(.2)}>{count_scene()}
<div class="bub pop" style="animation-delay:.8s;left:24px;top:290px;font-size:40px">97!<small>Satınalmaçı</small></div><div class="bub pop" style="animation-delay:2.2s;left:355px;top:290px;font-size:40px">Yox, 104!<small>Anbardar</small></div><div class="bub r shake" style="animation-delay:3.6s;right:24px;top:290px;font-size:40px">89!<small>Müdir · Boss</small></div></div>
<div class="cap up" style="animation-delay:4.8s;font-size:50px;color:#f2b134">“Yaxşı… yenidən sayırıq” 🫠<span class="en" style="font-size:30px">“OK… we count everything again”</span></div>''', 'stack mid'),
(6.2, f'''<div class="cap up">Sayımın tən ortasında… 🚚<span class="en">Right in the middle of the count…</span></div><div class="panel pop" {d(.2)}>{truck_scene()}
<div class="bub y pop" style="animation-delay:1.3s;right:30px;top:30px">Yük gəldi! 😎 20 qutu!<small>Your delivery is here! 20 boxes!</small></div>
<div class="bub r shake" style="animation-delay:3.5s;left:30px;top:200px;font-size:42px">3 həftə “yoldadır” dedin…<br>İNDİ gəldin?! 😭<small>3 weeks “on the way”… and you come NOW?!</small></div></div>''', 'stack mid'),
(6.4, f'''<div class="cap up">Saat 23:47. 3 qutu yoxdur<span class="en">11:47 pm. 3 boxes are still missing</span></div><div class="panel pop" {d(.2)}>{tree_scene()}
<div class="bub r shake" style="animation-delay:2.5s;left:30px;top:230px;font-size:42px">Yolkanın<br>altındadır?! 🎄😱<small>They're under the New Year tree?!</small></div></div>
<div class="cap up" style="animation-delay:4.0s;font-size:46px;color:#f2b134">Müdir: “Ayaqlıq lazım idi…” 😇<span class="en" style="font-size:30px">Boss: “We needed a stand…”</span></div>''', 'stack mid'),
(7.0, f'''<div class="h up">Sayımın <span style="color:#f2b134">3 qaydası</span><span class="en">3 rules for a calm stock count</span></div>
<div class="pt up" {d(.9)}><i>🛑</i><div><b style="font-size:44px">Mal hərəkətini dayandırın</b><small>Sayım vaxtı nə giriş, nə çıxış<br>Nothing in, nothing out while you count</small></div></div>
<div class="pt up" {d(1.7)}><i>👥</i><div><b style="font-size:44px">2 nəfər ayrı-ayrı saysın</b><small>Sistemdəki rəqəmi görmədən, sonra müqayisə edin<br>Two separate blind counts, then compare</small></div></div>
<div class="pt up" {d(2.5)}><i>📝</i><div><b style="font-size:44px">Hər qutunu sənədləşdirin</b><small>Yolkanın altına gedəni də 🎄<br>Record every box that moves</small></div></div>''', 'center'),
(5.6, cta(1), 'center'),
]
html = f'{SCR}/fun_stock.html'
build(html, scenes, CSS)
if 'stills' in sys.argv:
    stills(html, [(0, 2.5), (1, 6), (2, 5.5), (3, 5.6), (4, 5), (5, 4)], f'{SCR}/stock_stills.png')
else:
    print(render(html, f'{OUT}/fun-stock-count-chaos.mp4'))
