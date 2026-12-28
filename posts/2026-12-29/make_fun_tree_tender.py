# CIPS fun cartoon + chat, 29 Dec 2026: "Satınalmaçı yolka almağa gedir" (the buyer negotiates a New Year tree like a tender; lesson: prepare target, limit, alternative before you negotiate)
import sys
sys.path.insert(0, '/home/claude/topacademy-media/templates')
from fun_lib import *
OUT = '/home/claude/topacademy-media/posts/2026-12-29'
SCR = '/tmp/claude-0/-home-claude-topacademy-media/679db386-64dc-512f-a4e4-811c00cb5720/scratchpad'

def tree(x, y, s=1.0):
    t = f'<g transform="translate({x},{y}) scale({s})">'
    t += '<polygon points="0,-230 -95,-60 95,-60" fill="#1f8a5b"/><polygon points="0,-160 -120,20 120,20" fill="#1a7a50"/><polygon points="0,-80 -140,110 140,110" fill="#176b46"/>'
    t += '<path d="M-60,-120 q20,10 40,0 M-90,-10 q30,12 60,0 M20,60 q30,12 60,0" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round" opacity=".85"/>'
    t += '<rect x="-18" y="110" width="36" height="40" fill="#7a4a24"/>'
    return t + '</g>'

def market(h=760, sold=False, seller_td=None, seller_tn=0, buyer_td=None, buyer_tn=0):
    s = f'<svg width="920" height="{h}" viewBox="0 0 920 {h}"><rect width="920" height="{h}" fill="#cfe3f5"/>'
    s += ''.join(f'<circle class="bob" cx="{x}" cy="{y}" r="7" fill="#fff"/>' for x, y in [(60,60),(180,140),(320,50),(470,120),(610,70),(760,150),(880,60),(120,260),(840,280)])
    # sign
    s += '<rect x="250" y="30" width="420" height="96" rx="14" fill="#e0565b"/><text x="460" y="96" text-anchor="middle" font-size="52" font-family="Inter" font-weight="900" fill="#fff">YOLKA BAZARI</text>'
    s += f'<rect x="0" y="{h-210}" width="920" height="210" fill="#ffffff"/><rect x="0" y="{h-210}" width="920" height="14" fill="#e6f0fa"/>'
    if sold:
        for x in (120, 460, 800):
            s += f'<rect x="{x-16}" y="{h-250}" width="32" height="44" fill="#7a4a24"/>'
        s += f'<g class="shake" style="animation-delay:1s"><rect x="560" y="{h-520}" width="320" height="110" rx="14" fill="#f2b134" transform="rotate(-6 720 {h-465})"/><text x="720" y="{h-450}" text-anchor="middle" font-size="58" font-family="Inter" font-weight="900" fill="#0b1b33" transform="rotate(-6 720 {h-465})">SATILDI!</text></g>'
        s += person(260, int(h*0.47), 1.2, '#2bc4a0', '#3b2a1e', td=buyer_td, tn=buyer_tn, sweat=True)
    else:
        s += tree(110, h-330, 0.9) + tree(810, h-330, 0.9) + tree(460, h-420, 0.55)
        s += f'<g class="sway"><rect x="735" y="{h-250}" width="150" height="76" rx="10" fill="#fff" stroke="#e0565b" stroke-width="6"/><text x="810" y="{h-198}" text-anchor="middle" font-size="44" font-family="Inter" font-weight="900" fill="#e0565b">120 ₼</text></g>'
        s += person(270, int(h*0.5), 1.15, '#2bc4a0', '#3b2a1e', td=buyer_td, tn=buyer_tn, extra='<rect x="-40" y="140" width="70" height="90" rx="6" fill="#fff" stroke="#0b1b33" stroke-width="4"/><line x1="-28" y1="165" x2="18" y2="165" stroke="#0b1b33" stroke-width="5"/><line x1="-28" y1="185" x2="18" y2="185" stroke="#0b1b33" stroke-width="5"/><line x1="-28" y1="205" x2="8" y2="205" stroke="#0b1b33" stroke-width="5"/>')
        s += person(650, int(h*0.5), 1.15, '#ff8a3d', '#222', glasses=True, td=seller_td, tn=seller_tn)
    return s + '</svg>'

def phrase(em, en, az, delay):
    return f'<div class="pt up" style="animation-delay:{delay}s"><i>{em}</i><div><b style="font-size:42px">{en}</b><small>{az}</small></div></div>'

CSS = '.chatpad .msgs{gap:18px} .chatpad .m{font-size:40px;padding:20px 28px}'
cta_html = cta(0).replace('Dekabrda başlayır · Starts in December', 'Yeni qruplar yanvarda · New groups in January').replace('CIPS 2-ci səviyyə<small>CIPS Level 2', 'CIPS 2, 3, 4-cü səviyyələr<small>CIPS Level 2, 3, 4')
scenes = [
(2.8, f'''<div class="hook"><div class="e pop">🎄🧐</div><h1 class="up" {d(.3)} style="font-size:100px">Satınalmaçı <em>yolka</em> almağa gedir</h1><p class="en up" {d(.8)}>A buyer goes to buy a New Year tree</p></div>''', ''),
(4.6, f'''<div class="cap up">Adi alış-veriş olacaq… 🙂<span class="en">Just a normal bit of shopping…</span></div><div class="panel pop" {d(.2)}>{market(seller_td=0.6, seller_tn=3, buyer_td=2.6, buyer_tn=4)}
<div class="bub r pop" style="animation-delay:.8s;right:20px;top:140px;font-size:38px;max-width:400px">Bu yolka 120 ₼! 🎄<small>This tree is 120 AZN!</small></div>
<div class="bub y pop" style="animation-delay:2.6s;left:20px;top:140px;font-size:38px;max-width:400px">3 təklif lazımdır 🧐<small>I need three quotes</small></div></div>''', 'stack mid'),
(9.0, chat('Yolka satıcısı · Tree seller', '🎄', '#ff8a3d', [
 ("me", 0.4, "📋 Spesifikasiya: 1,8 m, təbii, iynəsi tökülməyən", "Spec: 1.8 m, real, no falling needles"),
 ("boss", 1.9, "Hamısı elədir! 120 ₼", "They all are! 120 AZN"),
 ("me", 3.3, "Qonşu satıcı 90 ₼ deyir 🙂", "The seller next door says 90"),
 ("boss", 4.7, "Yaxşı… 100 ₼ + çatdırılma pulsuz", "OK… 100 + free delivery"),
 ("me", 6.0, "🧾 Ödəniş 30 gün sonra, fakturayla?", "Payment in 30 days, with an invoice?"),
 ("boss big", 7.4, "Qardaş, bu yolkadır, TENDER deyil! 😱", "Bro, it's a tree, not a TENDER!")]), 'chatpad'),
(4.6, f'''<div class="cap up">3 saat danışıq… 🕒<span class="en">3 hours of negotiation later…</span></div><div class="panel pop" {d(.2)}>{market(sold=True, buyer_td=1.6, buyer_tn=8)}
<div class="bub r shake" style="animation-delay:1.6s;left:30px;top:150px">Bəs mənim yolkam?! 😭<small>What about my tree?!</small></div></div>''', 'stack mid'),
(7.2, f'''<div class="h up">Danışıqdan ƏVVƏL 3 sual 🤔<span class="en">Before you negotiate, answer 3 questions</span></div>
{phrase('🎯','Hədəf: neçəyə almaq istəyirəm?','Target: the price I want',1.0)}
{phrase('🛑','Limit: ən çox nə qədər ödəyərəm?','Walk-away point: the most I will pay',1.8)}
{phrase('🔄','Alternativ: razılaşmasaq, plan B?','Alternative: my plan B if we don\'t agree',2.6)}
{phrase('⏰','Bonus: vaxt da xərcdir!','Bonus: time is a cost too',3.4)}''', 'center'),
(4.2, f'''<div class="h up">Qayda 📌<span class="en">The rule</span></div>
<div class="pt up" {d(.8)}><i>🏠</i><div><b style="font-size:46px">Hazırlığı evdə edin, bazarda yox</b><small>Prepare before the talks, not during them</small></div></div>
<div class="pt up" {d(1.6)}><i>📑</i><div><b style="font-size:46px">Yanvar müqavilələrində də eyni qayda</b><small>Same rule for your January contract talks</small></div></div>''', 'center'),
(4.6, cta_html, 'center'),
]
html = f'{SCR}/fun_tree_tender.html'
build(html, scenes, CSS)
if 'stills' in sys.argv:
    stills(html, [(0, 2.6), (1, 4.4), (2, 8.8), (3, 4.4), (4, 7.0), (5, 4.0), (6, 4.4)], f'{SCR}/tree_stills.png')
else:
    print(render(html, f'{OUT}/fun-tree-tender.mp4'))
