# Fundamentals fun chat video, 14 Dec 2026: Boss: "Why didn't we order earlier?!" (reorder point)
import sys
sys.path.insert(0, '/home/claude/topacademy-media/templates')
from fun_lib import *
OUT = '/home/claude/topacademy-media/posts/2026-12-14'
SCR = '/tmp/claude-0/-home-claude-topacademy-media/74f4969e-a50f-5295-b9ee-370dca0802d1/scratchpad'

scenes = [
(3.4, f'''<div class="hook"><div class="e pop">😤</div><h1 class="up" {d(.3)}>Müdir:<br><em>“Niyə əvvəlcədən sifariş etmədik?!”</em></h1><p class="en up" {d(.8)}>Boss: “Why didn't we order earlier?!”</p></div>''', ''),
(12.0, chat('Müdir · Boss', '👔', '#7fa8ff', [
 ("boss", 0.5, "Qablaşdırma qutuları bitib! 📦 Sabah lazımdır!", "We're out of boxes! We need them tomorrow!"),
 ("me", 2.3, "Təchizatçının tədarük müddəti 3 həftədir… 🫠", "The supplier's lead time is 3 weeks…"),
 ("boss", 4.3, "Bəs niyə əvvəlcədən sifariş etmədik?! 😤", "So why didn't we order earlier?!"),
 ("me", 6.4, "Sentyabrda yazmışdım… “Tələsmə” dediniz 🙃", "I wrote in September… you said “no rush”"),
 ("boss big", 8.8, "Onda… TƏCİLİ çatdırılma! 🚀💸", "Then… EXPRESS delivery!")]), 'chatpad'),
(3.2, f'''<div class="q"><div class="e pop">😂</div><h1 class="up" {d(.3)}>Tanış gəlir?</h1><p class="en up" style="animation-delay:.6s;font-size:48px;margin-top:20px">Sound familiar?</p></div>''', ''),
(8.0, f'''<div class="h up">Nə vaxt sifariş etməli?<br><span style="color:#f2b134">Sifariş nöqtəsi</span><span class="en">When to order? The reorder point</span></div>
<div class="pt up" {d(1.0)}><i>🧮</i><div><b>Gündəlik istifadə × Tədarük müddəti + Ehtiyat stok</b><small>Daily usage × Lead time + Safety stock</small></div></div>
<div class="pt up" {d(2.0)}><i>📦</i><div><b>20 qutu × 21 gün + 80 = 500 qutu</b><small>20 boxes × 21 days + 80 = 500 boxes</small></div></div>
<div class="pt up" {d(3.0)}><i>🎄</i><div><b>Bayram bağlanmalarını da əlavə edin</b><small>Add holiday closures to the lead time</small></div></div>
<p class="up" {d(4.0)} style="font-size:38px;font-weight:700;margin-top:30px;text-align:center">Anbarda 500 qutu qalanda sifariş verin ✅<span class="en" style="display:block;font-size:28px;margin-top:8px;color:#8fb3d1">Order when stock falls to 500 boxes</span></p>''', 'center'),
(6.5, cta(1), 'center'),
]
html = f'{SCR}/fun_order_earlier.html'
build(html, scenes)
if 'stills' in sys.argv:
    stills(html, [(0, 2.5), (1, 11), (2, 2.5), (3, 6), (4, 5)], f'{SCR}/order_earlier_stills.png')
else:
    print(render(html, f'{OUT}/fun-why-not-order-earlier.mp4'))
