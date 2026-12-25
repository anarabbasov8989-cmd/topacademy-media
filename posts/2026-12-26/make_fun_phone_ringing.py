# Fundamentals fun cartoon + chat, 26 Dec 2026: "Şənbə. İstirahət. Telefon zəng çalır…" (the buyer's day off; lesson: put it in a shared file, not in your head)
import sys
sys.path.insert(0, '/home/claude/topacademy-media/templates')
from fun_lib import *
OUT = '/home/claude/topacademy-media/posts/2026-12-26'
SCR = '/tmp/claude-0/-home-claude-topacademy-media/5cddc6ed-599e-589e-80aa-46534b35db2f/scratchpad'

def tree(x, y):
    t = f'<g transform="translate({x},{y})">'
    t += '<polygon points="0,-230 -95,-60 95,-60" fill="#1f8a5b"/><polygon points="0,-160 -120,20 120,20" fill="#1a7a50"/><polygon points="0,-80 -140,110 140,110" fill="#176b46"/>'
    t += '<rect x="-18" y="110" width="36" height="40" fill="#7a4a24"/><polygon points="0,-262 9,-238 34,-238 14,-223 21,-198 0,-213 -21,-198 -14,-223 -34,-238 -9,-238" fill="#f2b134"/>'
    for cx, cy, c in [(-40, -110, '#e0565b'), (35, -60, '#f2b134'), (-60, 0, '#2bc4a0'), (55, 30, '#e0565b'), (-20, 70, '#f2b134'), (80, 90, '#7fb7ff'), (-90, 90, '#e0565b')]:
        t += f'<circle class="blink" cx="{cx}" cy="{cy}" r="13" fill="{c}"/>'
    return t + '</g>'

def room(h=760, ringing=True, stressed=False, td=None, tn=0):
    s = f'<svg width="920" height="{h}" viewBox="0 0 920 {h}"><rect width="920" height="{h}" fill="#f3e3cf"/>'
    s += '<rect x="80" y="70" width="250" height="200" rx="10" fill="#bfe3ff" stroke="#fff" stroke-width="12"/><line x1="205" y1="70" x2="205" y2="270" stroke="#fff" stroke-width="8"/>'
    s += ''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#fff"/>' for x, y in [(110, 100), (160, 150), (250, 110), (290, 200), (130, 230), (230, 240)])
    s += tree(760, 360)
    # sofa
    s += f'<rect x="120" y="{h-360}" width="520" height="170" rx="40" fill="#3d5a99"/><rect x="90" y="{h-300}" width="80" height="170" rx="30" fill="#334d85"/><rect x="590" y="{h-300}" width="80" height="170" rx="30" fill="#334d85"/>'
    if stressed:
        s += person(380, int(h * 0.47), 1.25, '#2bc4a0', '#3b2a1e', phone=True, td=td, tn=tn, sweat=True)
    else:
        s += person(380, int(h * 0.47), 1.25, '#2bc4a0', '#3b2a1e', drink=True, smile=True)
    s += f'<rect x="120" y="{h-220}" width="520" height="70" rx="20" fill="#4a6bb0"/>'
    s += f'<rect x="0" y="{h-130}" width="920" height="130" fill="#c99a6b"/>'
    # coffee table + phone
    s += f'<rect x="560" y="{h-170}" width="300" height="24" rx="8" fill="#8a5a33"/><rect x="590" y="{h-146}" width="18" height="80" fill="#8a5a33"/><rect x="812" y="{h-146}" width="18" height="80" fill="#8a5a33"/>'
    if ringing:
        s += f'<g class="bob"><rect x="690" y="{h-232}" width="44" height="64" rx="9" fill="#222"/><rect x="696" y="{h-226}" width="32" height="48" rx="4" fill="#7fb7ff"/></g>'
        s += f'<text x="712" y="{h-250}" text-anchor="middle" font-size="44" class="bob">📳</text>'
    return s + '</svg>'

def phrase(em, en, az, delay):
    return f'<div class="pt up" style="animation-delay:{delay}s"><i>{em}</i><div><b style="font-size:42px">{en}</b><small>{az}</small></div></div>'

CSS = '.panel .bub{max-width:620px} .chatpad .msgs{gap:20px} .chatpad .m{font-size:42px;padding:22px 30px}'
scenes = [
(2.8, f'''<div class="hook"><div class="e pop">🛋️☕</div><h1 class="up" {d(.3)} style="font-size:104px">Şənbə. Nəhayət <em>istirahət</em></h1><p class="en up" {d(.8)}>Saturday. Finally, a day off.</p></div>''', ''),
(4.2, f'''<div class="cap up">Telefonu söndürmək? Yox, olmaz… 😌<span class="en">Turn off the phone? No, can't do that…</span></div><div class="panel pop" {d(.2)}>{room(ringing=False)}
<div class="bub y pop" style="animation-delay:1.6s;left:30px;top:30px;max-width:470px">Bu gün heç kim zəng etməz 😎<small style="display:block;font-size:28px;font-weight:600">Nobody will call today</small></div>
<div class="bub r shake" style="animation-delay:3.2s;right:30px;top:40px">📳 ZZZZ!</div></div>''', 'stack mid'),
(8.2, chat('Buraxılmış zənglər · Missed calls', '📱', '#e0565b', [
 ("boss", 0.4, "📦 Anbar: Forklift hissəsi hansı rəfdədir?", "Warehouse: Which shelf is the forklift part on?"),
 ("boss", 1.9, "🧾 Maliyyə: Bu faktura hansı sifarişə aiddir?", "Finance: Which PO is this invoice for?"),
 ("boss", 3.4, "🚚 Təchizatçı: Bazar ertəsi yükü kim qəbul edir?", "Supplier: Who receives Monday's delivery?"),
 ("boss", 4.9, "👔 Müdir: Tez bir sual… 🙂", "Boss: Just a quick question…"),
 ("me big", 6.6, "📵 14 buraxılmış zəng! 😱", "14 missed calls!")]), 'chatpad'),
(4.6, f'''<div class="cap up">Hər şey mənim başımda idi! 🤯<span class="en">It was all in my head!</span></div><div class="panel pop" {d(.2)}>{room(ringing=True, stressed=True, td=0.6, tn=10)}
<div class="bub r shake" style="animation-delay:1.4s;right:30px;top:40px">Alo? Alo?! 😭<small style="display:block;font-size:28px;font-weight:600">Hello? Hello?!</small></div></div>''', 'stack mid'),
(7.2, f'''<div class="h up">Niyə zəng edirlər? 🤔<span class="en">Why do they call? Because the answers are only in YOUR head.</span></div>
{phrase('📁','Ortaq fayl: açıq sifarişlər və tarixlər','Shared file: open POs and delivery dates',1.0)}
{phrase('📇','Əlaqələr: təchizatçı, daşıyıcı, anbar','Contacts: suppliers, carriers, warehouse',1.8)}
{phrase('✍️','Kim nəyi təsdiqləyir?','Who approves what while you are away',2.6)}
{phrase('🔥','Zəng yalnız iş dayananda','Call only if work stops',3.4)}''', 'center'),
(4.2, f'''<div class="h up">Qayda 📌<span class="en">The rule</span></div>
<div class="pt up" {d(.8)}><i>📁</i><div><b style="font-size:46px">Başınızdakını fayla köçürün</b><small>Move it from your head into a file</small></div></div>
<div class="pt up" {d(1.6)}><i>🎄</i><div><b style="font-size:46px">Sonra telefonu rahat söndürün</b><small>Then switch off in peace</small></div></div>''', 'center'),
(4.6, cta(1).replace('Dekabrda başlayır · Starts in December', 'Qeydiyyat açıqdır · Enrolment open'), 'center'),
]
html = f'{SCR}/fun_phone_ringing.html'
build(html, scenes, CSS)
if 'stills' in sys.argv:
    stills(html, [(0, 3.0), (1, 4.4), (2, 9.8), (3, 4.8), (4, 8.2), (5, 4.4), (6, 5)], f'{SCR}/ring_stills.png')
else:
    print(render(html, f'{OUT}/fun-phone-ringing.mp4'))
