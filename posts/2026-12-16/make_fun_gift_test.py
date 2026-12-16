# CIPS fun chat video, 16 Dec 2026: the supplier's New Year gift (ethics test)
import sys
sys.path.insert(0, '/home/claude/topacademy-media/templates')
from fun_lib import *
OUT = '/home/claude/topacademy-media/posts/2026-12-16'
SCR = '/tmp/claude-0/-home-claude-topacademy-media/9f7150fa-a938-5c7e-9211-4dc0ef80e62b/scratchpad'
def mini(x, col, face, t):  # little devil / angel floating beside the buyer's head
    horns = '<path d="M-44,-44 L-60,-96 L-18,-60Z M44,-44 L60,-96 L18,-60Z" fill="#a52a30"/>' if face == 'd' else '<ellipse cx="0" cy="-92" rx="46" ry="13" fill="none" stroke="#f2b134" stroke-width="10"/>'
    wings = '' if face == 'd' else '<ellipse cx="-84" cy="26" rx="42" ry="26" fill="#fff" transform="rotate(24 -84 26)"/><ellipse cx="84" cy="26" rx="42" ry="26" fill="#fff" transform="rotate(-24 84 26)"/>'
    brow = '<path d="M-38,-26 L-12,-14 M38,-26 L12,-14" stroke="#222" stroke-width="7" stroke-linecap="round"/>' if face == 'd' else ''
    return f'''<g class="pop" style="animation-delay:{t}s;transform-box:fill-box;transform-origin:center"><g class="bob"><g transform="translate({x},330) scale(1.15)">{wings}{horns}<circle r="62" fill="{col}"/>{brow}
<g class="blink"><circle cx="-22" cy="-2" r="8" fill="#222"/><circle cx="22" cy="-2" r="8" fill="#222"/></g><path d="M-24,20 Q0,46 24,20" stroke="#222" stroke-width="7" fill="none" stroke-linecap="round"/></g></g></g>'''

def dilemma(h=980):
    s = f'<svg width="920" height="{h}" viewBox="0 0 920 {h}"><rect width="920" height="{h}" fill="#dbe7f3"/>'
    s += person(460, 520, 1.45, '#2bc4a0', '#3b2a1e', sweat=True)
    s += f'<rect y="{h-170}" width="920" height="170" fill="#a0703f"/><rect y="{h-170}" width="920" height="22" fill="#b98451"/>'
    # gift box on the desk
    s += f'<g class="sway"><rect x="350" y="{h-330}" width="220" height="165" rx="8" fill="#e0565b"/><rect x="446" y="{h-330}" width="28" height="165" fill="#f2b134"/><rect x="340" y="{h-345}" width="240" height="38" rx="8" fill="#f2b134"/><ellipse cx="425" cy="{h-360}" rx="34" ry="17" fill="none" stroke="#f2b134" stroke-width="11"/><ellipse cx="495" cy="{h-360}" rx="34" ry="17" fill="none" stroke="#f2b134" stroke-width="11"/></g>'
    return s + mini(150, '#e0565b', 'd', .8) + mini(745, '#ffe9c9', 'a', 2.2) + '</svg>'

def opt(l, az, en, t, extra=''):
    return f'<div class="pt up {extra}" style="animation-delay:{t}s"><i style="width:84px;height:84px;border-radius:50%;background:#f2b134;color:#0b1b33;font-weight:800;font-size:50px;text-align:center;line-height:84px;flex:none">{l}</i><div><b style="font-size:44px">{az}</b><small>{en}</small></div></div>'

scenes = [
(2.8, f'''<div class="hook"><div class="e pop">🎁🤔</div><h1 class="up" {d(.3)} style="font-size:108px">Təchizatçıdan<br>hədiyyə gəldi.<br><em>Götürüm?</em></h1><p class="en up" {d(.8)}>A supplier sent me a gift. Should I take it?</p><p class="up" {d(1.3)} style="font-size:42px;font-weight:700;margin-top:30px">Satınalmaçının etika testi</p></div>''', ''),
(9.6, chat('Təchizatçı · Supplier', '😎', '#ff8a3d', [
 ("boss", 0.4, "Yeni iliniz mübarək! 🎄 Sizə kiçik bir hədiyyəmiz var 🎁", "Happy New Year! We have a small gift for you"),
 ("me", 2.0, "Çox sağ olun! Təqvimdir? 📅", "Thank you! Is it a calendar?"),
 ("boss", 3.4, "Yox… Yeni telefon 📱 və oteldə 3 günlük istirahət 🏨", "No… A new phone and 3 days at a hotel"),
 ("me", 5.4, "😳 Bəs səbəb nədir?", "And what's the occasion?"),
 ("boss big", 6.8, "Heç nə… Yanvarda tender var, hə? 😉", "Nothing… There's a tender in January, right?")]), 'chatpad'),
(5.2, f'''<div class="cap up">Daxili səs… 😅<span class="en">The voices in your head…</span></div><div class="panel pop" {d(.3)}>{dilemma()}
<div class="bub r pop" style="animation-delay:1.0s;left:30px;top:30px">Götür! Heç kim bilməz 😈<small>Take it! Nobody will know</small></div>
<div class="bub pop" style="animation-delay:2.4s;right:20px;top:610px;font-size:40px">Bəs tender?! 😇<small>What about the tender?!</small></div></div>''', 'stack mid'),
(4.8, f'''<div class="h up" style="text-align:center">Siz nə edərdiniz?<span class="en">What would you do?</span></div>
{opt('A','Götürərəm, bayramdır da 😎',"I'd take it, it's the holidays",.6)}{opt('B','Evə aparıb susaram 🤫',"I'd take it home and say nothing",1.1)}{opt('C','İmtina edib müdirə bildirərəm ✋',"I'd decline and tell my manager",1.6)}
<p class="pop" {d(2.1)} style="font-size:170px;text-align:center;margin-top:40px">⏳</p>''', 'center'),
(7.4, f'''<div class="h up" style="font-size:76px">Düzgün cavab: <span style="color:#2bc4a0">C ✅</span><span class="en">The right answer: C</span></div>
<div class="pt up" {d(.9)}><i>📅</i><div><b style="font-size:42px">Təqvim, qələm?</b><small>Şirkət icazə verirsə və bildirmisinizsə, olar<br>Small gifts: only if declared and approved</small></div></div>
<div class="pt up" style="animation-delay:1.7s;border-left-color:#e0565b"><i>📱</i><div><b style="font-size:42px">Bahalı hədiyyə?</b><small>Nəzakətlə imtina edin, müdirə yazın<br>Expensive: decline politely, tell your manager</small></div></div>
<div class="pt up" style="animation-delay:2.5s;border-left-color:#e0565b"><i>🏆</i><div><b style="font-size:42px">Tender yaxındır?</b><small>Ən kiçik hədiyyə belə şübhə yaradır<br>Near a tender, even a small gift looks bad</small></div></div>
<p class="up" {d(3.3)} style="font-size:29px;margin-top:30px;text-align:center;color:#8fb3d1">Mənbə · Based on: CIPS Code of Conduct</p>''', 'center'),
(5.0, cta(0), 'center'),
]
html = f'{SCR}/fun_gift.html'
build(html, scenes)
if 'stills' in sys.argv:
    stills(html, [(0, 2.5), (1, 9), (2, 4.6), (3, 4.3), (4, 6.5), (5, 4)], f'{SCR}/gift_stills.png')
else:
    print(render(html, f'{OUT}/fun-supplier-gift-test.mp4'))
