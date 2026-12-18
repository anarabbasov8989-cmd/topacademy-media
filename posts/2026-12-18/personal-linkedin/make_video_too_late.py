# Anar's PERSONAL LinkedIn video (4:5), 18 Dec 2026: "Procurement is invited too late" (his opinion, option A)
import sys, re, base64
sys.path.insert(0, '/home/claude/topacademy-media/templates')
from fun_lib import render, stills, d
OUT = '/home/claude/topacademy-media/posts/2026-12-18/personal-linkedin'
SCR = '/tmp/claude-0/-home-claude-topacademy-media/f76bb0c5-764e-5a3e-bace-2c142a270c6b/scratchpad'
A = '/home/claude/topacademy-media/assets/'
img = lambda f: 'data:image/png;base64,' + base64.b64encode(open(A + f, 'rb').read()).decode()

HEAD = open('/home/claude/topacademy-media/templates/fun_head.html').read()
HEAD = HEAD.replace('</style></head><body>', '''
body{height:1350px}.s{height:1350px;padding:190px 80px 120px}
.me-h{position:absolute;left:80px;top:56px;display:flex;align-items:center;gap:20px;z-index:3}
.me-h img{width:92px;height:92px;border-radius:50%;border:4px solid #f2b134;object-fit:cover}
.me-h b{font-size:36px;display:block}.me-h span{font-size:24px;color:#8fb3d1}
.foot{bottom:44px;font-size:24px}
.tagq{font-size:34px;letter-spacing:5px;color:#f2b134;font-weight:800;text-transform:uppercase}
.big1{font-size:104px;font-weight:800;line-height:1.03;letter-spacing:-2px;margin-top:26px}.big1 em{font-style:normal;color:#f2b134}
.az{display:block;font-size:34px;color:#8fb3d1;font-weight:500;margin-top:22px;letter-spacing:0}
.msgs{gap:18px;margin-top:26px}.m{font-size:40px;padding:22px 30px}.m small{font-size:24px}
.who{display:block;font-size:22px;font-weight:800;opacity:.7;margin-bottom:4px;letter-spacing:1px;text-transform:uppercase}
.big{font-size:52px}
.chathead{padding:18px 26px}.av{width:66px;height:66px;line-height:66px;font-size:36px}
.quote{font-size:66px;font-weight:800;line-height:1.12;letter-spacing:-1px}
.quote em{font-style:normal;color:#f2b134}
.card{display:flex;align-items:center;gap:26px;background:#13294b;border-top:6px solid #f2b134;border-radius:22px;padding:24px 30px;margin-top:44px}
.card img{width:120px;height:120px;border-radius:50%;border:5px solid #f2b134;object-fit:cover}
.card b{font-size:40px;display:block}.card span{font-size:26px;color:#cfe0ee}
</style></head><body>''')
ME = f'<div class="me-h"><img src="{img("anar-portrait.png")}"><div><b>Anar Abbasov</b><span>CIPS Instructor · Baku</span></div></div>'
FOOT = '<div class="foot"><b>Anar Abbasov</b> · Lead Instructor, Top Academy · topacademy.az</div>'

def msg(cls, t, who, a, e):
    return f'<div class="m {cls} {"shake" if "big" in cls else "pop"}" {d(t)}><span class="who">{who}</span>{a}<small>{e}</small></div>'

scenes = [
(3.4, f'''<div style="margin-top:150px"><div class="tagq up">Unpopular opinion 🤔</div>
<div class="big1 up" {d(.5)}>Procurement is invited <em>too late.</em><span class="az">Satınalmanı çox gec çağırırlar.</span></div></div>'''),
(10.4, f'''<div class="chathead up"><div class="av" style="background:#7fa8ff">💬</div><div><b>New project</b><small>Sales · Manager · Procurement</small></div></div><div class="msgs">
{msg("boss", .5, "Sales", "We promised the client delivery on Friday 🤝", "Müştəriyə cümə günü çatdırılma vəd etdik")}
{msg("boss", 2.3, "Manager", "Supplier is already chosen 👍", "Təchizatçı artıq seçilib")}
{msg("boss big", 4.2, "Manager", "Procurement, buy it. URGENTLY! 🔥", "Satınalma, alın. TƏCİLİ!")}
{msg("me", 6.6, "Procurement", "…So now I can only buy faster. And more expensive. 🫠", "İndi yalnız daha tez və daha baha ala bilərəm")}</div>'''),
(4.0, f'''<div style="margin-top:170px;text-align:center"><div class="e pop" style="font-size:150px">📊</div>
<div class="quote up" {d(.4)} style="margin-top:20px">December:<br>“Why didn’t procurement <em>save more?</em>”<span class="az">Dekabr: “Satınalma niyə daha çox qənaət etmədi?”</span></div></div>'''),
(6.2, f'''<div style="margin-top:90px"><div class="quote up">The biggest savings don’t happen at the negotiation table.</div>
<div class="quote up" {d(2.0)} style="margin-top:40px;color:#2bc4a0">They happen weeks earlier, when someone asks the buyer: <em>“What do you think?”</em></div>
<span class="az up" {d(3.2)}>Ən böyük qənaət danışıqlardan həftələr əvvəl başlayır.</span></div>'''),
(6.0, f'''<div style="margin-top:60px"><div class="tagq up">My wish for 2027</div>
<div class="quote up" {d(.4)} style="margin-top:20px">Invite your buyer to the <em>first</em> meeting, not the last one.</div>
<div class="up" {d(1.6)} style="font-size:40px;font-weight:700;margin-top:34px">Buyers, when does your company call you? 👇</div>
<div class="card up" {d(2.4)}><img src="{img("anar-portrait.png")}"><div><b>Anar Abbasov</b><span>CIPS Instructor · Top Academy, Baku</span></div></div></div>'''),
]
h = HEAD
for k, (dd, body) in enumerate(scenes):
    h += f'<section class="s" id="s{k}" data-d="{dd}" style="--d:{dd}s"><div class="veil"></div><div class="glow"></div>{ME}{body}{FOOT}</section>\n'
h = re.sub(r'style="(animation-delay:[\d.]+s)" style="', r'style="\1;', h)
html = f'{SCR}/too_late.html'
open(html, 'w').write(h + '</body></html>')
if 'stills' in sys.argv:
    stills(html, [(0, 3), (1, 10), (2, 3.5), (3, 5.5), (4, 5.5)], f'{SCR}/too_late_stills.png', 1080, 1350)
else:
    print(render(html, f'{OUT}/procurement-invited-too-late.mp4', 1080, 1350))
