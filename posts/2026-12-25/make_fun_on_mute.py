# English for SC fun chat + cartoon, 25 Dec 2026: "You're on mute!" (last supplier video call before the holidays)
import sys
sys.path.insert(0, '/home/claude/topacademy-media/templates')
from fun_lib import *
OUT = '/home/claude/topacademy-media/posts/2026-12-25'
SCR = '/tmp/claude-0/-home-claude-topacademy-media/3012189a-1a4f-51b4-9ca8-1b54d64afc32/scratchpad'
def mutebadge(x=705, y=180):
    return f'<g transform="translate({x},{y})"><circle r="62" fill="#e0565b"/><path d="M-14,-30 a14,14 0 0 1 28,0 v28 a14,14 0 0 1 -28,0Z" fill="#fff"/><path d="M-30,0 a30,30 0 0 0 60,0" stroke="#fff" stroke-width="7" fill="none"/><line x1="0" y1="30" x2="0" y2="44" stroke="#fff" stroke-width="7"/><line x1="-40" y1="-40" x2="40" y2="40" stroke="#fff" stroke-width="9" stroke-linecap="round"/></g>'
def phrase(em, en, az, delay):
    return f'<div class="pt up" style="animation-delay:{delay}s"><i>{em}</i><div><b style="font-size:40px">{en}</b><small>{az}</small></div></div>'
CSS = '.panel .bub{max-width:600px} .chatpad .msgs{gap:22px}'
scenes = [
(3.2, f'''<div class="hook"><div class="e pop">💻📞</div><h1 class="up" {d(.3)} style="font-size:100px">The last supplier call <em>of 2026</em></h1><p class="en up" {d(.8)}>İlin son video zəngi. Xarici təchizatçı ilə 😅</p><p class="up" {d(1.3)} style="font-size:44px;font-weight:700;margin-top:30px">What could go wrong? 🤔</p></div>''', ''),
(9.0, chat('Supplier · Video call', '🏭', '#ff8a3d', [
 ("me", 0.4, "So, about our January delivery… 🗣️", "Yanvar çatdırılmasına gəlincə…"),
 ("boss", 1.6, "Hello? You're on mute! 🔇", "Səsiniz bağlıdır!"),
 ("boss", 3.0, "Ah, now I hear you! We deliver on the 5th of… 📶 …uary", "5-i …uary (səs kəsilir)"),
 ("me", 4.6, "January or February?! 😱", "Yanvar, yoxsa fevral?!"),
 ("boss", 5.8, "Great, so we agree! Happy holidays! 👋", "Əla, razılaşdıq! Bayramınız mübarək!"),
 ("me big", 7.2, "Agree on WHAT?! 🤯", "NƏYƏ razılaşdıq?!")]), 'chatpad'),
(5.4, f'''<div class="cap up">Call ended. 📵 The date? Nobody knows.<span class="en">Zəng bitdi. Tarix? Heç kim bilmir.</span></div><div class="panel pop" {d(.2)}>{office(screen="Call ended", td=1.0, tn=8, sweat=True, phone=False, clock_fast=True, extra=mutebadge(), screen_col="#ff9a9d")}
<div class="bub r shake" style="animation-delay:1.3s;right:30px;top:40px">January or February?! 😭<small>Yanvar, yoxsa fevral?!</small></div></div>''', 'stack mid'),
(8.6, f'''<div class="h up">Say this instead 💬<span class="en">Bunun əvəzinə belə deyin</span></div>
{phrase('🔇','“Sorry, I was on mute.”','Bağışlayın, səsim bağlı idi.',.8)}
{phrase('📶','“You’re breaking up. Could you repeat that, please?”','Səsiniz kəsilir. Təkrar edə bilərsiniz?',1.6)}
{phrase('⌨️','“Could you type the date in the chat?”','Tarixi çatda yaza bilərsiniz?',2.4)}
{phrase('✅','“Just to confirm: Tuesday 5 January?”','Dəqiqləşdirək: 5 yanvar, çərşənbə axşamı?',3.2)}
{phrase('📧','“I’ll send a summary by email after the call.”','Zəngdən sonra xülasəni e-poçtla göndərəcəyəm.',4.0)}''', 'center'),
(5.0, f'''<div class="h up">The rule 📌<span class="en">Qayda</span></div>
<div class="pt up" {d(.8)}><i>🗓️</i><div><b style="font-size:44px">Dates and numbers: in writing</b><small>Tarix və rəqəmlər: yazılı</small></div></div>
<div class="pt up" {d(1.6)}><i>📨</i><div><b style="font-size:44px">Every call ends with a summary email</b><small>Hər zəng xülasə məktubu ilə bitir</small></div></div>''', 'center'),
(5.2, cta(2).replace('Dekabrda başlayır · Starts in December','Qeydiyyat açıqdır · Enrolment open'), 'center'),
]
html = f'{SCR}/fun_on_mute.html'
build(html, scenes, CSS)
if 'stills' in sys.argv:
    stills(html, [(0, 3.0), (1, 8.8), (2, 5.2), (3, 8.4), (4, 4.8), (5, 5)], f'{SCR}/mute_stills.png')
else:
    print(render(html, f'{OUT}/fun-on-mute.mp4'))
