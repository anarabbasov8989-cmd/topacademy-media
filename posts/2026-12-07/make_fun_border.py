# Fundamentals fun cartoon, 7 Dec 2026: "Expectation vs reality: year-end deliveries" (border queue + customs documents)
import sys, os
sys.path.insert(0, '/home/claude/topacademy-media/templates')
from fun_lib import *

OUT = '/home/claude/topacademy-media/posts/2026-12-07'
SCR = '/tmp/claude-0/-home-claude-topacademy-media/08e81838-aa61-5c4a-adcb-9f61513a746c/scratchpad'

def truck(x, y, s, col):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="0" y="0" width="250" height="120" rx="8" fill="{col}"/>'
            f'<rect x="10" y="12" width="230" height="10" fill="#fff4"/>'
            f'<rect x="255" y="30" width="80" height="90" rx="12" fill="#e9eef5"/>'
            f'<rect x="290" y="42" width="38" height="34" rx="5" fill="#8fd0ff"/>'
            f'<rect x="0" y="118" width="335" height="14" fill="#33475b"/>'
            f'<circle cx="50" cy="140" r="22" fill="#222"/><circle cx="110" cy="140" r="22" fill="#222"/>'
            f'<circle cx="290" cy="140" r="22" fill="#222"/>'
            f'<circle cx="50" cy="140" r="8" fill="#888"/><circle cx="110" cy="140" r="8" fill="#888"/><circle cx="290" cy="140" r="8" fill="#888"/></g>')

def border(h=900):
    s = f'<svg width="920" height="{h}" viewBox="0 0 920 {h}"><rect width="920" height="{h}" fill="#bfe0f5"/>'
    s += '<circle cx="780" cy="120" r="50" fill="#fff3c4"/>'
    s += '<path d="M0,430 L160,330 L300,410 L460,300 L620,400 L760,320 L920,400 L920,470 L0,470Z" fill="#9db7c9"/>'
    s += f'<rect x="0" y="460" width="920" height="{h-460}" fill="#7d8792"/>'
    s += '<rect x="0" y="640" width="920" height="10" fill="#fff" opacity=".7"/>'
    # back lane (small trucks) and front lane
    s += ''.join(truck(x, 500, .55, c) for x, c in [(-60, '#e0565b'), (150, '#2bc4a0'), (360, '#7fa8ff'), (570, '#f2b134')])
    s += ''.join(truck(x, 680, .8, c) for x, c in [(-150, '#7fa8ff'), (160, '#e0565b'), (470, '#2bc4a0')])
    # customs post and barrier at the right
    s += '<rect x="800" y="380" width="16" height="300" fill="#33475b"/>'
    s += '<rect x="700" y="330" width="210" height="70" rx="10" fill="#0b1b33"/>'
    s += '<text x="805" y="362" text-anchor="middle" font-size="26" font-family="Inter" font-weight="800" fill="#f2b134">GÖMRÜK</text>'
    s += '<text x="805" y="388" text-anchor="middle" font-size="20" font-family="Inter" font-weight="600" fill="#fff">CUSTOMS</text>'
    s += '<g><rect x="808" y="600" width="120" height="18" fill="#fff"/>' + ''.join(f'<rect x="{808+i*30}" y="600" width="15" height="18" fill="#e0565b"/>' for i in range(4)) + '</g>'
    return s + '</svg>'

exp_scene = office(screen='Sabah ✅', h=900, sweat=False, smile=True, phone=True, screen_col='#9be7c4')
inset = (f'<div class="pop" style="animation-delay:.3s;position:absolute;left:20px;top:20px;width:220px;height:220px;border-radius:50%;'
         f'overflow:hidden;border:8px solid #f2b134;background:#dbe7f3;z-index:3"><svg width="220" height="220" viewBox="-115 -95 230 230">'
         f'{person(0,0,1.1,"#2bc4a0","#3b2a1e",headonly=True,td=5.6,tn=6,sweat=True)}</svg></div>')

scenes = [
(3.4, f'''<div class="hook"><div class="e pop">🚚</div><h1 class="up" {d(.3)}>Yük sərhəddədir,<br><em>sabah gəlir!</em></h1><p class="en up" {d(.8)}>The goods are at the border, arriving tomorrow!</p><p class="up" {d(1.3)} style="font-size:42px;font-weight:700;margin-top:30px">Gözlənti vs Reallıq 😂</p></div>''', ''),
(5.0, f'''<div class="cap up">Gözlənti: 😌<span class="en">Expectation:</span></div><div class="panel pop" {d(.3)}>{exp_scene}
<div class="bub pop" style="animation-delay:1.2s;left:30px;top:30px">Sabah anbarda olacaq! 😎<small>It'll be in the warehouse tomorrow!</small></div></div>''', 'stack mid'),
(8.4, f'''<div class="cap up">Reallıq: 😅<span class="en">Reality:</span></div><div class="panel pop" {d(.3)}>{border()}{inset}
<div class="bub y pop" style="animation-delay:.9s;right:30px;top:30px;width:360px">Gün 1 🚛</div>
<div class="bub y pop" style="animation-delay:1.9s;right:30px;top:30px;width:360px">Gün 2 🚛🚛</div>
<div class="bub y pop" style="animation-delay:2.9s;right:30px;top:30px;width:360px">Gün 3 🫠<small>Day 3, still in the queue</small></div>
<div class="bub pop" style="animation-delay:4.0s;left:30px;right:30px;bottom:30px">Broker: Faktura, qablaşdırma vərəqi, sertifikat hanı? 📄<small>Broker: Where are the invoice, packing list and certificate?</small></div>
<div class="bub r shake" style="animation-delay:5.6s;left:260px;top:200px">Hansı sertifikat?! 😱<small>What certificate?!</small></div></div>''', 'stack mid'),
(7.0, f'''<div class="h up">Lead time =<br>istehsal + yol + <span style="color:#f2b134">gömrük</span><span class="en">Lead time = production + transport + customs</span></div>
<div class="pt up" {d(1.2)}><i>⏳</i><div><b>Gömrük vaxtını lead time-a əlavə edin</b><small>Add clearance days to your lead time</small></div></div>
<div class="pt up" {d(1.9)}><i>📄</i><div><b>Sənədləri brokerə yük çatmazdan əvvəl göndərin</b><small>Send the invoice, packing list and certificates before the truck arrives</small></div></div>
<div class="pt up" {d(2.6)}><i>📅</i><div><b>Dekabrda əlavə ehtiyat vaxt planlayın</b><small>In December, plan extra buffer time</small></div></div>''', 'center'),
(6.5, cta(1), 'center'),
]
html = f'{SCR}/fun_border.html'
build(html, scenes)
if 'stills' in sys.argv:
    stills(html, [(0, 2.5), (1, 3), (2, 2.5), (2, 7.5), (3, 4), (4, 4)], f'{SCR}/border_stills.png')
else:
    print(render(html, f'{OUT}/fun-border-expectation-reality.mp4'))
