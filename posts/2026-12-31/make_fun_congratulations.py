# English for SC fun chat + cartoon, 31 Dec 2026: "Congratulations with New Year!?" (a literal New Year wish to a supplier goes wrong;
# lesson: 3 calques to avoid, the same wish for a card, an email and WhatsApp, congratulations = achievement, Happy New Year = holiday)
import sys
sys.path.insert(0, '/home/claude/topacademy-media/templates')
from fun_lib import *
OUT = '/home/claude/topacademy-media/posts/2026-12-31'
SCR = '/tmp/claude-0/-home-claude-topacademy-media/47b5964d-adf5-5d7d-9578-b4b8f089ae8b/scratchpad'

def row(em, en, az, delay, size=40):
    return f'<div class="pt up" style="animation-delay:{delay}s"><i>{em}</i><div><b style="font-size:{size}px">{en}</b><small>{az}</small></div></div>'

def fix(bad, good, note, delay):
    return (f'<div class="pt up" style="animation-delay:{delay}s"><i>🔁</i><div>'
            f'<b style="font-size:36px;color:#e0565b;text-decoration:line-through">{bad}</b>'
            f'<b style="font-size:40px;color:#2bc4a0;display:block">{good}</b><small>{note}</small></div></div>')

fireworks = ('<g class="bob"><circle cx="760" cy="150" r="10" fill="#f2b134"/>'
             + ''.join(f'<line x1="760" y1="150" x2="{760+60*c}" y2="{150+60*s}" stroke="#f2b134" stroke-width="6" stroke-linecap="round"/>'
                       for c, s in [(1,0),(-1,0),(0,1),(0,-1),(.7,.7),(-.7,.7),(.7,-.7),(-.7,-.7)])
             + '</g>')

CSS = '.chatpad .msgs{gap:16px} .chatpad .m{font-size:38px;padding:18px 26px}'
cta_html = cta(2).replace('Dekabrda başlayır · Starts in December', 'Qeydiyyat açıqdır · Enrolment open')
scenes = [
(2.8, f'''<div class="hook"><div class="e pop">🎆✉️</div><h1 class="up" {d(.3)} style="font-size:92px">"Congratulations <em>with</em> New Year!" 🤔</h1><p class="en up" {d(.8)}>Yeni il təbriki… ingiliscə 😅</p></div>''', ''),
(4.2, f'''<div class="cap up">31 December 🎄🎆<span class="en">31 dekabr</span></div><div class="panel pop" {d(.2)}>{office(screen='✉️ 31.12', td=0.8, tn=4, sweat=False, phone=False, extra='')}
<div class="bub y pop" style="animation-delay:.8s;left:430px;top:40px;font-size:38px;max-width:460px">I'll write to our supplier in English. Easy! 😎<small>Təchizatçıya ingiliscə yazacağam. Asandır!</small></div></div>''', 'stack mid'),
(8.6, chat('David · Supplier', '🧑‍💼', '#ff8a3d', [
 ("me", 0.4, "Dear David! Congratulations with coming New Year! 🎉", "Yeni iliniz mübarək! (hərfi tərcümə ❌)"),
 ("boss", 1.9, "Thank you! 😊 …Congratulations? Did I win something? 🏆", "Təbriklər? Nəsə qazanmışam?"),
 ("me", 3.4, "I wish you to be healthy, rich and with good mood! 🥳", "Sağlam, varlı və kefi kök olun! (hərfi tərcümə ❌)"),
 ("boss big", 5.0, "Rich?! 😄 Then please pay invoice #117!", "Varlı? Onda 117 nömrəli fakturanı ödəyin!"),
 ("me", 6.6, "🙈 I mean… Happy New Year!", "Yəni… Yeni iliniz mübarək!")]), 'chatpad'),
(6.6, f'''<div class="h up">3 səhv ❌ → ✅<span class="en">3 literal translations to avoid</span></div>
{fix('Congratulations with New Year!', 'Happy New Year!', 'Sadə və düzgün · Simple and correct', 0.8)}
{fix('I wish you to be healthy and rich', 'Wishing you good health and a great 2027', 'Təbii ingiliscə · Natural English', 2.0)}
{fix('Happy New Year with your family', 'Happy New Year to you and your family', '"with" yox, "to" · "to", not "with"', 3.2)}''', 'center'),
(7.6, f'''<div class="h up">Eyni təbrik, 3 kanal 🎆<span class="en">The same wish, 3 channels</span></div>
{row('🎴', 'Card: "Wishing you a happy, healthy and successful New Year."', 'Açıqca: rəsmi və qısa', 0.8, 36)}
{row('✉️', 'Email: "It has been a pleasure working with you this year. All the best for 2027!"', 'E-poçt: təşəkkür + 2027', 2.0, 36)}
{row('💬', 'WhatsApp: "Happy New Year, David! 🎆 See you on 5 January 🙂"', 'WhatsApp: isti, qısa, emoji olar', 3.2, 36)}
{row('↩️', 'Reply: "Thank you, and the same to you!"', 'Cavab: "Sağ olun, sizə də!"', 4.4, 36)}''', 'center'),
(4.0, f'''<div class="h up">Qayda 📌<span class="en">The rule</span></div>
<div class="pt up" {d(.8)}><i>🏆</i><div><b style="font-size:44px">Congratulations = for an achievement</b><small>Uğur üçün: vəzifə, yeni müqavilə, imtahan</small></div></div>
<div class="pt up" {d(1.6)}><i>🎆</i><div><b style="font-size:44px">Happy New Year = for the holiday</b><small>Bayram üçün: sadəcə "Happy New Year!"</small></div></div>''', 'center'),
(4.4, cta_html, 'center'),
]
html = f'{SCR}/fun_congrats.html'
build(html, scenes, CSS)
if 'stills' in sys.argv:
    stills(html, [(0, 2.6), (1, 4.0), (2, 8.4), (3, 6.4), (4, 7.4), (5, 3.8), (6, 4.2)], f'{SCR}/congrats_stills.png')
else:
    print(render(html, f'{OUT}/fun-congratulations-new-year.mp4'))
