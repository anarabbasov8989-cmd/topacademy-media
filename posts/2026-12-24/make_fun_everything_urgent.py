# Fundamentals fun chat + cartoon, 24 Dec 2026: "Hamı TƏCİLİ yazır" (everyone says URGENT): the magic question to prioritise
import sys
sys.path.insert(0, '/home/claude/topacademy-media/templates')
from fun_lib import *
OUT = '/home/claude/topacademy-media/posts/2026-12-24'
SCR = '/tmp/claude-0/-home-claude-topacademy-media/e49b4c93-bfa3-5d46-aab1-74a0f0f17692/scratchpad'
def tree(x=110, y=330):
    return f'<g transform="translate({x},{y}) scale(.55)"><path d="M0,0 L90,150 L-90,150Z" fill="#1f8a5b"/><path d="M0,90 L120,280 L-120,280Z" fill="#1f8a5b"/><rect x="-18" y="280" width="36" height="34" fill="#7a4a22"/><circle cx="-30" cy="130" r="12" fill="#e0565b"/><circle cx="35" cy="210" r="12" fill="#f2b134"/><circle cx="-50" cy="250" r="12" fill="#57c1ff"/><path d="M0,-40 l11,25 27,2 -21,18 6,26 -23,-14 -23,14 6,-26 -21,-18 27,-2Z" fill="#ffd34d"/></g>'
def sort(em, item, az, verdict, col, why, delay):
    return f'''<div class="pt up" style="animation-delay:{delay}s;border-left:8px solid {col}"><i>{em}</i><div><b style="font-size:40px">{item} → <span style="color:{col}">{verdict}</span></b><small>{why}<br>{az}</small></div></div>'''
CSS = '.panel .bub{max-width:560px}'
scenes = [
(3.0, f'''<div class="hook"><div class="e pop">🚨📦</div><h1 class="up" {d(.3)} style="font-size:104px">24 dekabr.<br>Hamı yazır: <em>TƏCİLİ!</em></h1><p class="en up" {d(.8)}>24 December. Everyone writes: URGENT!</p><p class="up" {d(1.2)} style="font-size:42px;font-weight:700;margin-top:30px">Satınalmaçı nə etsin? 😅</p></div>''', ''),
(7.6, chat('Satınalmaçıya · To the buyer', '📥', '#3d5a99', [
 ("boss", 0.4, "Marketinq: 2027 təqvimləri TƏCİLİ! 📅", "Marketing: 2027 calendars, URGENT!"),
 ("boss", 1.6, "Müdir: yeni ofis kreslosu TƏCİLİ! 🪑", "Boss: a new office chair, URGENT!"),
 ("boss", 2.8, "Anbar: forklift xarab oldu, ehtiyat hissə TƏCİLİ! 🛠️", "Warehouse: the forklift broke, spare part URGENT!"),
 ("boss", 4.0, "Maliyyə: 3 açıq sifarişi il bitmədən bağlayın, TƏCİLİ! 🧾", "Finance: close 3 open POs before year-end, URGENT!"),
 ("me big", 5.4, "Hamısı təcilidir?! 🤯", "They're ALL urgent?!")]), 'chatpad'),
(5.4, f'''<div class="cap up">4 “təcili” iş, 1 satınalmaçı 🫠<span class="en">4 “urgent” jobs, 1 buyer</span></div><div class="panel pop" {d(.2)}>{office(screen="TƏCİLİ: 4 🚨", td=1.2, tn=10, sweat=True, phone=True, clock_fast=True, extra=tree(), screen_col="#ff9a9d")}
<div class="bub r shake" style="animation-delay:1.2s;right:30px;top:40px">Hansından başlayım?! 😭<small>Where do I even start?!</small></div></div>''', 'stack mid'),
(8.0, f'''<div class="h up">Sehrli sual 🪄 <span style="color:#f2b134">“5 yanvarda olsa, nə olar?”</span><span class="en">The magic question: “What happens if it’s 5 January?”</span></div>
{sort('🛠️','Forklift','Anbar dayanır','BU GÜN','#e0565b','The warehouse stops',.9)}
{sort('🧾','Açıq sifarişlər','İl bağlanmır','BU GÜN','#e0565b','The year-end close is blocked',1.7)}
{sort('🪑','Kreslo','Heç nə olmur 😌','YANVAR','#2bc4a0','Nothing happens',2.5)}
{sort('📅','Təqvimlər','1 yanvar onsuz da bayramdır 🎄','YANVAR','#2bc4a0','1 January is a holiday anyway',3.3)}''', 'center'),
(6.4, f'''<div class="h up">Təcili ≠ <span style="color:#f2b134">vacib</span><span class="en">Urgent is not the same as important</span></div>
<div class="pt up" {d(.9)}><i>🪄</i><div><b style="font-size:42px">Sehrli sualı verin</b><small>“Gecikərsə, nə dayanır?”<br>Ask: “If it’s late, what stops?”</small></div></div>
<div class="pt up" {d(1.8)}><i>🔥</i><div><b style="font-size:42px">İş dayanırsa: bu gün</b><small>İstehsal, anbar, il sonu bağlanışı<br>If work stops: today</small></div></div>
<div class="pt up" {d(2.7)}><i>📅</i><div><b style="font-size:42px">Qalanına yazılı tarix verin</b><small>“Sizin sifariş 6 yanvarda” · Tətil 31 dek – 4 yan<br>Give the rest a date, in writing</small></div></div>''', 'center'),
(5.2, cta(1).replace('Dekabrda başlayır · Starts in December','Qeydiyyat açıqdır · Enrolment open'), 'center'),
]
html = f'{SCR}/fun_everything_urgent.html'
build(html, scenes, CSS)
if 'stills' in sys.argv:
    stills(html, [(0, 2.8), (1, 7.4), (2, 5), (3, 7.8), (4, 6.2), (5, 5)], f'{SCR}/urgent_stills.png')
else:
    print(render(html, f'{OUT}/fun-everything-urgent.mp4'))
