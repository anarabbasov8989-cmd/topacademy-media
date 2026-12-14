# 14 Dec 2026: personal LinkedIn video for Anar (4:5): "I'd love to do CIPS, but..." 5 excuses and my answers
import sys, base64, re
sys.path.insert(0, '/home/claude/topacademy-media/templates')
from fun_lib import HEAD, render, stills, d
OUT = '/home/claude/topacademy-media/posts/2026-12-14/personal-linkedin'
SCR = '/tmp/claude-0/-home-claude-topacademy-media/74f4969e-a50f-5295-b9ee-370dca0802d1/scratchpad'
PH = 'data:image/png;base64,' + base64.b64encode(open('/home/claude/topacademy-media/assets/anar-portrait.png', 'rb').read()).decode()

css = '''
body{height:1350px}
.s{height:1350px;padding:170px 80px 130px}
.brand{top:56px}
.foot{bottom:44px;font-size:26px;display:flex;justify-content:space-between;text-align:left}
.ph{border-radius:50%;border:8px solid #f2b134;box-shadow:0 12px 40px #0008}
.ex{align-self:flex-start;max-width:820px;background:#13294b;border:3px solid #e0565b;border-radius:34px 34px 34px 6px;padding:26px 34px;font-size:56px;font-weight:700;line-height:1.2;margin-top:40px}
.ex small,.an small{display:block;font-size:32px;font-weight:500;color:#8fb3d1;margin-top:10px}
.an{align-self:flex-end;display:flex;gap:22px;align-items:flex-end;margin-top:40px;max-width:900px}
.an .tx{background:#2bc4a0;color:#0b1b33;border-radius:34px 34px 6px 34px;padding:30px 38px;font-size:54px;font-weight:800;line-height:1.2}
.an .tx small{color:#0b1b33;opacity:.8}
.an img{width:170px;height:170px;border-radius:50%;border:5px solid #f2b134;flex:none}
.s.mid{justify-content:center}
.num{font-size:34px;letter-spacing:5px;color:#f2b134;font-weight:800;text-transform:uppercase}
'''
brand = '<div class="glow"></div><div class="brand"><span class="logo"><i>TA</i>TOP ACADEMY</span><span class="web">topacademy.az</span></div>'
foot = '<div class="foot"><span><b>Anar Abbasov</b> · Lead Instructor, Top Academy</span><span><b>topacademy.az</b></span></div>'

def exc(n, q, qaz, a, aaz):
    return (4.8, f'''<div class="num up">“I’d love to do CIPS, but…” · {n}/5</div>
<div class="ex pop" {d(.3)}>“{q}”<small>“{qaz}”</small></div>
<div class="an up" {d(1.6)}><div class="tx">{a}<small>{aaz}</small></div><img src="{PH}"></div>''', 'mid')

scenes = [
(3.8, f'''<div style="display:flex;flex-direction:column;align-items:center;text-align:center;margin-top:20px">
<img class="ph pop" src="{PH}" style="width:330px;height:330px">
<h1 class="up" {d(.5)} style="font-size:78px;line-height:1.08;margin-top:44px">“I’d love to do CIPS, but…” 🙈</h1>
<p class="en up" {d(1.0)} style="font-size:40px;margin-top:22px">5 things people tell me, and what I answer<br>Mənə deyilən 5 bəhanə və cavabım</p></div>''', ''),
exc(1, 'I have no procurement experience.', 'Satınalma təcrübəm yoxdur.',
    'Perfect. Level 2 is made for beginners. No entry requirements. ✅', 'Əla! 2-ci səviyyə yeni başlayanlar üçündür.'),
exc(2, 'I have years of experience. Level 2 is too basic.', 'İllərlə təcrübəm var, 2-ci səviyyə sadədir.',
    'Then you may be able to start at Level 3 or 4. 🎯', 'Onda 3-cü və ya 4-cü səviyyədən başlaya bilərsiniz.'),
exc(3, 'I work full-time. I have no time.', 'Tam gün işləyirəm, vaxtım yoxdur.',
    'About 3–4 hours a week, in a small group, with a plan. ⏱️', 'Həftədə 3–4 saat, kiçik qrupda, planla.'),
exc(4, 'My English isn’t good enough.', 'İngilis dilim zəifdir.',
    'We learn the key terms in English together, step by step. 📘', 'Əsas terminləri birlikdə, addım-addım öyrənirik.'),
exc(5, 'Is it recognised outside the UK?', 'Britaniyadan kənarda tanınırmı?',
    '60,000+ members in 150+ countries. 🌍', '150-dən çox ölkədə 60 000-dən çox üzv.'),
(7.0, f'''<div style="display:flex;flex-direction:column;align-items:center;text-align:center">
<img class="ph pop" src="{PH}" style="width:230px;height:230px">
<h1 class="up" {d(.4)} style="font-size:64px;line-height:1.1;margin-top:30px">The only real excuse:<br><span style="color:#f2b134">not starting.</span> 😉</h1>
<p class="en up" {d(.8)} style="font-size:34px;margin-top:14px">Yeganə real bəhanə: başlamamaq.</p>
<p class="up" {d(1.4)} style="font-size:36px;font-weight:700;margin-top:30px">CIPS Level 2 · module L2M1 starts in December<span class="en" style="display:block;font-size:28px;margin-top:6px">Top Academy · CIPS Approved Study Centre, Baku</span></p>
<p class="up" {d(1.9)} style="font-size:28px;color:#8fb3d1;margin-top:16px">Also: Procurement &amp; Supply Fundamentals · English for Supply Chain</p>
<div class="pill pop" {d(2.5)} style="margin-top:30px;padding:22px 40px"><b style="font-size:42px">📩 Message me to join</b><span style="font-size:30px">WhatsApp +994 77 542 67 36</span></div></div>''', 'center'),
]

h = HEAD.replace('</style></head><body>', css + '</style></head><body>')
for k, (dd, body, cls) in enumerate(scenes):
    h += f'<section class="s {cls}" id="s{k}" data-d="{dd}" style="--d:{dd}s"><div class="veil"></div>{brand}{body}{foot}</section>\n'
h = re.sub(r'style="(animation-delay:[\d.]+s)" style="', r'style="\1;', h)
html = f'{SCR}/cips_excuses.html'
open(html, 'w').write(h + '</body></html>')
if 'stills' in sys.argv:
    stills(html, [(0, 3), (1, 4), (2, 4), (3, 4), (4, 4), (5, 4), (6, 5)], f'{SCR}/cips_excuses_stills.png', H=1350)
else:
    print(render(html, f'{OUT}/cips-excuses-4x5.mp4', H=1350))
