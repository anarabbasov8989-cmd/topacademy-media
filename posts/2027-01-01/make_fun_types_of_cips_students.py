# CIPS fun character series, 1 Jan 2027: "Types of CIPS students" (New Year study resolutions;
# lesson: choose your exam date first, one module at a time, a little every day; March 2027 series dates from cips.org)
import sys
sys.path.insert(0, '/home/claude/topacademy-media/templates')
from fun_lib import *
OUT = '/home/claude/topacademy-media/posts/2027-01-01'
SCR = '/tmp/claude-0/-home-claude-topacademy-media/24df4946-7bb1-5875-a543-8fbc037ad9a0/scratchpad'

def typecard(n, emoji, name, en, line, len_, shirt, hair, glasses=False, sleep=False, sweat=False, smile=False):
    face = f'<svg width="460" height="460" viewBox="-200 -130 400 400">{person(0,0,1.25,shirt,hair,glasses=glasses,sleep=sleep,sweat=sweat,td=None if (sleep or smile) else 0.9,tn=10,smile=smile)}</svg>'
    return (len_, f'''<div class="tag up">CIPS tələbə növləri · Types of CIPS students</div>
<div style="position:relative;align-self:center;margin-top:36px"><div class="pop" style="animation-delay:.2s;width:460px;height:460px;border-radius:50%;background:#13294b;border:8px solid #f2b134;overflow:hidden;display:flex;align-items:center;justify-content:center">{face}</div><div class="pop" style="animation-delay:.7s;position:absolute;right:-20px;bottom:0;font-size:130px">{emoji}</div></div>
<div class="h up" style="animation-delay:.6s;text-align:center;margin-top:36px;font-size:76px">#{n} {name}<span class="en">{en}</span></div>
<div class="bub pop" style="animation-delay:1.2s;position:relative;align-self:center;margin-top:34px;text-align:center;font-size:40px;max-width:900px">{line[0]}<small>{line[1]}</small></div>''', 'center')

def pt(em, b, s, delay, size=42):
    return f'<div class="pt up" style="animation-delay:{delay}s"><i>{em}</i><div><b style="font-size:{size}px">{b}</b><small>{s}</small></div></div>'

cta_html = cta(0).replace('Dekabrda başlayır · Starts in December', 'Yeni qruplar yanvarda · New groups in January').replace('CIPS 2-ci səviyyə<small>CIPS Level 2', 'CIPS 2, 3, 4-cü səviyyələr<small>CIPS Level 2, 3, 4')

scenes = [
(3.4, f'''<div class="hook"><div class="e pop">🎓🎆</div><h1 class="up" {d(.3)}>CIPS tələbə<br><em>növləri</em></h1><p class="en up" {d(.8)}>Types of CIPS students · 2027 edition</p><p class="up" {d(1.3)} style="font-size:42px;font-weight:700;margin-top:30px">Siz hansısınız? 👇</p></div>''', ''),
typecard(1, '😴', '"Bazar ertəsi başlayıram"', 'The "I\'ll start on Monday"', ('1 yanvar: "Bazar ertəsindən!" … 3 bazar ertəsi keçdi 😅', 'Jan 1: "From Monday!" …3 Mondays later'), 4.3, '#2bc4a0', '#3b2a1e', sleep=True),
typecard(2, '☕', 'Gecə əzbərçisi', 'The night-before crammer', ('İmtahan sabahdır? Bu gecə hamısını oxuyaram! ☕☕☕', 'Exam tomorrow? I\'ll read it all tonight!'), 4.3, '#7fa8ff', '#1f1f1f', glasses=True, sweat=True),
typecard(3, '🤹', 'Hamısı birdən', 'The all-at-once', ('4 modul, 1 ay. Problem yoxdur! 💪 …🫠', '4 modules in 1 month. No problem! …'), 4.3, '#e0565b', '#6b4a2f', sweat=True),
typecard(4, '🎯', 'Planlı tələbə', 'The planner', ('Tarix seçildi. Hər dəfə 1 modul. Hər gün bir az ✅', 'Date chosen. One module at a time. A little every day.'), 4.6, '#f2b134', '#3b2a1e', smile=True),
(7.4, f'''<div class="h up">Planlı olmaq asandır 📌<span class="en">Being the planner is easy</span></div>
{pt('🗓️', 'Əvvəl imtahan tarixini seçin', 'Choose your exam date first', 0.8)}
{pt('📘', 'Hər dəfə 1 modul', 'One module at a time', 1.8)}
{pt('⏱️', 'Hər gün 30 dəqiqə', '30 minutes a day beats one long night', 2.8)}
<div class="pt up" style="animation-delay:3.8s;border-left-color:#2bc4a0"><i>⏰</i><div><b style="font-size:38px">Mart 2027 (OR): qeydiyyat 19 yanvar – 9 fevral</b><small>March 2027 OR exams 8–12 March · Source: cips.org</small></div></div>''', 'center'),
(3.6, f'''<div class="q"><div class="e pop">👇</div><h1 class="up" {d(.3)} style="font-size:110px">Siz hansısınız?</h1><p class="en up" style="animation-delay:.6s;font-size:48px;margin-top:20px">Which one are you? Tell us in the comments!</p><p class="up" style="animation-delay:1.2s;font-size:42px;font-weight:700;margin-top:40px;color:#f2b134">4-cü olmağa biz kömək edirik 😉</p></div>''', ''),
(4.6, cta_html, 'center'),
]
html = f'{SCR}/fun_types_cips.html'
build(html, scenes)
if 'stills' in sys.argv:
    stills(html, [(0, 3.2), (1, 4.1), (2, 4.1), (3, 4.1), (4, 4.4), (5, 7.2), (6, 3.4), (7, 4.4)], f'{SCR}/types_stills.png')
else:
    print(render(html, f'{OUT}/fun-types-of-cips-students.mp4'))
