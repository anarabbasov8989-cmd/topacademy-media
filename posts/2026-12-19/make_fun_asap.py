# English for SC fun chat video, 19 Dec 2026: "Email English decoder" (Noted / looking into it / slight delay / ASAP)
import sys
sys.path.insert(0, '/home/claude/topacademy-media/templates')
from fun_lib import *
OUT = '/home/claude/topacademy-media/posts/2026-12-19'
SCR = '/tmp/claude-0/-home-claude-topacademy-media/e495f110-be3c-5a13-9584-422124fa0be9/scratchpad'

scenes = [
(3.4, f'''<div class="hook"><div class="e pop">📧🕵️</div><h1 class="up" {d(.3)}>Supplier email English:<br><em>what they write vs what they mean</em></h1><p class="en up" {d(.9)}>Təchizatçının e-məktub dili: yazdığı və nəzərdə tutduğu 😅</p></div>''', ''),
(15.0, chat('Supplier · Təchizatçı', '😎', '#ff9f43', [
 ("me", 0.5, "Hi! Where is our order? 🙂", "Salam! Sifarişimiz haradadır?"),
 ("boss", 2.2, "Noted with thanks 🙏", "🕵️ = Oxumamışam. (I haven't read it.)"),
 ("me", 4.4, "Could you check, please?", "Yoxlaya bilərsinizmi?"),
 ("boss", 6.0, "We are looking into it.", "🕵️ = Hələ başlamamışıq. (We haven't started.)"),
 ("boss", 8.0, "Kindly note a slight delay.", "🕵️ = 3 həftə. (3 weeks.)"),
 ("me", 10.0, "When EXACTLY? 😤", "Dəqiq NƏ VAXT?"),
 ("boss big", 12.0, "ASAP 😎🎄", "🕵️ = 2027-də nə vaxtsa. (Sometime in 2027.)")]), 'chatpad'),
(9.0, f'''<div class="h up">Write emails that <span style="color:#f2b134">get answers</span><span class="en">Cavab alan e-məktub yazın</span></div>
<div class="pt up" {d(1.0)}><i>📅</i><div><b>“By 12:00 on Tuesday, 22 December”</b><small>A date, not “ASAP” · “ASAP” yox, dəqiq tarix</small></div></div>
<div class="pt up" {d(2.3)}><i>❓</i><div><b>“Could you confirm the quantity and the date?”</b><small>One clear question · Bir aydın sual</small></div></div>
<div class="pt up" {d(3.6)}><i>✍️</i><div><b>“Noted” ≠ “Confirmed”</b><small>Ask: “Could you confirm this in writing?” · Yazılı təsdiq istəyin</small></div></div>''', 'center'),
(5.6, cta(2), 'center'),
]
html = f'{SCR}/fun_asap.html'
build(html, scenes)
if 'stills' in sys.argv:
    stills(html, [(0, 3), (1, 14.5), (2, 8.5), (3, 5)], f'{SCR}/asap_stills.png')
else:
    print(render(html, f'{OUT}/fun-email-decoder.mp4'))
