# Fundamentals fun cartoon + chat, 30 Dec 2026: "İlin son iş günü. Anbar." (everyone wants something at 16:55 on the last working day before the 31 Dec–4 Jan break; lesson: a 5-step close-down checklist)
import sys
sys.path.insert(0, '/home/claude/topacademy-media/templates')
from fun_lib import *
OUT = '/home/claude/topacademy-media/posts/2026-12-30'
SCR = '/tmp/claude-0/-home-claude-topacademy-media/b75c4ebb-8e47-52b9-8ac0-3400efb06548/scratchpad'

def racks(h):
    s = ''
    for x0 in (30, 330):
        s += f'<rect x="{x0}" y="150" width="14" height="{h-360}" fill="#e98a2c"/><rect x="{x0+250}" y="150" width="14" height="{h-360}" fill="#e98a2c"/>'
        for k, y in enumerate((230, 360, 490)):
            s += f'<rect x="{x0}" y="{y}" width="264" height="12" fill="#2f6db3"/>'
            for j in range(3):
                c = ['#c8925a', '#b07a45', '#d6a46b'][(j + k) % 3]
                s += f'<rect x="{x0+22+j*80}" y="{y-70}" width="66" height="70" rx="4" fill="{c}"/><line x1="{x0+22+j*80}" y1="{y-40}" x2="{x0+88+j*80}" y2="{y-40}" stroke="#8a5a2c" stroke-width="4"/>'
    return s

def warehouse(h=760, night=False, td=None, tn=0):
    wall = '#1c2a3d' if night else '#e4ebf2'
    s = f'<svg width="920" height="{h}" viewBox="0 0 920 {h}"><rect width="920" height="{h}" fill="{wall}"/>'
    s += racks(h)
    # rolling door
    s += f'<rect x="640" y="150" width="250" height="{h-360}" fill="{"#5b6b7d" if night else "#9aa9b8"}" stroke="#334" stroke-width="6"/>'
    s += ''.join(f'<line x1="640" y1="{y}" x2="890" y2="{y}" stroke="#7d8c9b" stroke-width="4"/>' for y in range(180, h-210, 30))
    if night:
        # door closed and locked, sign, lamp left on, heater
        s += f'<g class="shake" style="animation-delay:1.2s"><rect x="655" y="230" width="220" height="96" rx="12" fill="#e0565b"/><text x="765" y="275" text-anchor="middle" font-size="36" font-family="Inter" font-weight="900" fill="#fff">5 GÜN</text><text x="765" y="312" text-anchor="middle" font-size="30" font-family="Inter" font-weight="800" fill="#fff">BAĞLIDIR</text></g>'
        s += f'<rect x="735" y="{h-300}" width="40" height="34" rx="6" fill="#f2b134"/><path d="M742,{h-300} v-16 a13,13 0 0 1 26,0 v16" stroke="#f2b134" stroke-width="7" fill="none"/>'
        s += '<line x1="460" y1="0" x2="460" y2="60" stroke="#999" stroke-width="4"/><path d="M420,60 h80 l-15,30 h-50z" fill="#f2b134"/><circle class="bob" cx="460" cy="105" r="70" fill="#f2b13455"/>'
        s += person(470, int(h*0.52), 1.15, '#2bc4a0', '#3b2a1e', td=td, tn=tn, sweat=True)
    else:
        s += f'<g transform="translate(470,80)"><circle r="46" fill="#fff" stroke="#0b1b33" stroke-width="7"/><g class="fast"><line x1="0" y1="0" x2="0" y2="-32" stroke="#0b1b33" stroke-width="5" stroke-linecap="round"/></g><line x1="0" y1="0" x2="-22" y2="0" stroke="#e0565b" stroke-width="5" stroke-linecap="round"/></g>'
        s += f'<rect x="665" y="230" width="200" height="70" rx="10" fill="#fff" stroke="#e0565b" stroke-width="5"/><text x="765" y="278" text-anchor="middle" font-size="38" font-family="Inter" font-weight="900" fill="#e0565b">17:00 🔒</text>'
        s += person(470, int(h*0.52), 1.15, '#2bc4a0', '#3b2a1e', td=td, tn=tn, extra='<rect x="-40" y="140" width="70" height="90" rx="6" fill="#fff" stroke="#0b1b33" stroke-width="4"/><line x1="-28" y1="165" x2="18" y2="165" stroke="#0b1b33" stroke-width="5"/><line x1="-28" y1="185" x2="18" y2="185" stroke="#0b1b33" stroke-width="5"/><line x1="-28" y1="205" x2="8" y2="205" stroke="#0b1b33" stroke-width="5"/>')
    s += f'<rect x="0" y="{h-210}" width="920" height="210" fill="{"#2a3646" if night else "#b9c4cf"}"/><rect x="0" y="{h-210}" width="920" height="12" fill="#f2b134"/>'
    if not night:
        # pallet with boxes
        s += f'<rect x="90" y="{h-150}" width="200" height="22" fill="#a0703f"/><rect x="110" y="{h-250}" width="80" height="100" fill="#c8925a"/><rect x="195" y="{h-230}" width="80" height="80" fill="#d6a46b"/>'
    return s + '</svg>'

def phrase(em, en, az, delay):
    return f'<div class="pt up" style="animation-delay:{delay}s"><i>{em}</i><div><b style="font-size:40px">{en}</b><small>{az}</small></div></div>'

CSS = '.chatpad .msgs{gap:16px} .chatpad .m{font-size:38px;padding:18px 26px}'
cta_html = cta(1).replace('Dekabrda başlayır · Starts in December', 'Qeydiyyat açıqdır · Enrolment open')
scenes = [
(2.8, f'''<div class="hook"><div class="e pop">📦🔒</div><h1 class="up" {d(.3)} style="font-size:96px">İlin <em>son</em> iş günü. Anbar.</h1><p class="en up" {d(.8)}>The last working day of the year. The warehouse.</p></div>''', ''),
(4.4, f'''<div class="cap up">Plan sadədir 🙂<span class="en">The plan is simple</span></div><div class="panel pop" {d(.2)}>{warehouse(td=0.8, tn=4)}
<div class="bub y pop" style="animation-delay:.8s;left:20px;top:120px;font-size:38px;max-width:440px">Saat 17:00-da bağlayırıq. Sakit gün 😌<small>We close at 17:00. A quiet day</small></div></div>''', 'stack mid'),
(9.2, chat('Anbar qrupu · Warehouse group', '📦', '#2bc4a0', [
 ("boss", 0.4, "🛒 Satış: Bu sifarişi BU GÜN göndərək? 🙏 (16:52)", "Sales: Can we ship this order TODAY?"),
 ("boss", 1.8, "🏭 İstehsal: 2 palet lazımdır, TƏCİLİ! (16:55)", "Production: We need 2 pallets, URGENT!"),
 ("boss", 3.2, "🚚 Təchizatçı: Maşın yoldadır, 18:30-da gəlir 😇", "Supplier: The truck is on its way, arriving 18:30"),
 ("boss", 4.6, "💰 Maliyyə: Qalıq hesabatı da bu gün, hə? (16:58)", "Finance: The stock report is today too, right?"),
 ("me", 6.0, "Mən 17:00-da bağlayıram axı… 😰", "But I close at 17:00…"),
 ("boss big", 7.4, "🔑 Mühafizə: Açarlar kimdədir? İşıqları kim söndürür?! 😱", "Security: Who has the keys? Who turns off the lights?!")]), 'chatpad'),
(4.6, f'''<div class="cap up">Saat 20:40… 🌙<span class="en">8:40 pm, still at work…</span></div><div class="panel pop" {d(.2)}>{warehouse(night=True, td=1.4, tn=6)}
<div class="bub r shake" style="animation-delay:1.4s;left:20px;top:130px;font-size:38px;max-width:430px">İşıq yanır? Qızdırıcı? Faktura?! 😭<small>Lights on? Heater? The invoice?!</small></div></div>''', 'stack mid'),
(8.0, f'''<div class="h up">Anbarı bağlamazdan ƏVVƏL 5 addım 📋<span class="en">5 steps before you close for the break</span></div>
{phrase('⏰','Son sifariş saatını əvvəlcədən elan edin','Announce the cut-off time in advance (e.g. 12:00)',1.0)}
{phrase('🧾','Son qəbul və buraxılışları sistemə yazın','Record the last receipts and issues in the system',1.8)}
{phrase('❄️','Həssas mallar: temperatur, su, rütubət','Check sensitive stock: temperature, water, damp',2.6)}
{phrase('🔒','Bağlama siyahısı: qapı, işıq, enerji, siqnal','Lock-up list: doors, lights, power, alarm',3.4)}
{phrase('📞','Növbətçinin nömrəsi qapıda','The on-call number on the door',4.2)}''', 'center'),
(4.2, f'''<div class="h up">Qayda 📌<span class="en">The rule</span></div>
<div class="pt up" {d(.8)}><i>✅</i><div><b style="font-size:46px">Son gün yoxlama günüdür, sürpriz günü yox</b><small>The last day is for checking, not for surprises</small></div></div>
<div class="pt up" {d(1.6)}><i>📅</i><div><b style="font-size:46px">5 yanvarda hər şey yerində olsun</b><small>So everything is in place on 5 January</small></div></div>''', 'center'),
(4.6, cta_html, 'center'),
]
html = f'{SCR}/fun_last_day.html'
build(html, scenes, CSS)
if 'stills' in sys.argv:
    stills(html, [(0, 2.6), (1, 4.2), (2, 9.0), (3, 4.4), (4, 7.8), (5, 4.0), (6, 4.4)], f'{SCR}/last_day_stills.png')
else:
    print(render(html, f'{OUT}/fun-last-day-warehouse.mp4'))
