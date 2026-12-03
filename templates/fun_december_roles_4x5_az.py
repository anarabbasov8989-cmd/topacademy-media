# "December in supply chain: find yourself" - 6 roles, 4:5 (1080x1350), for Anar's personal LinkedIn (3 Dec 2026)
# AZERBAIJANI-FIRST version with small English subtitles (Anar preferred this, 3 Dec). Run: python3 fun_december_roles_4x5.py [render]
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fun_lib import *

HAT='<path d="M-66,-40 Q-10,-150 76,-128 L62,-40Z" fill="#d62828"/><rect x="-74" y="-54" width="148" height="28" rx="14" fill="#fff"/><circle cx="78" cy="-126" r="17" fill="#fff"/>'
HELMET='<path d="M-72,-24 Q-66,-112 0,-114 Q66,-112 72,-24Z" fill="#f2b134"/><rect x="-84" y="-30" width="168" height="16" rx="8" fill="#d99a1c"/><rect x="-8" y="-112" width="16" height="84" rx="6" fill="#ffd36b"/>'
HEADSET='<path d="M-66,-10 Q-70,-96 0,-98 Q70,-96 66,-10" stroke="#222" stroke-width="10" fill="none"/><rect x="-80" y="-18" width="22" height="40" rx="8" fill="#222"/><rect x="58" y="-18" width="22" height="40" rx="8" fill="#222"/><path d="M-70,20 Q-60,52 -24,46" stroke="#222" stroke-width="6" fill="none"/>'

def role(n, emoji, en_name, az_name, line_en, line_az, length, shirt, hair, glasses=False, extra='', bub='', punch=False):
    face = f'<svg width="440" height="440" viewBox="-200 -175 400 400">{person(0,0,1.25,shirt,hair,glasses=glasses,td=0.9,tn=10,extra=extra)}</svg>'
    cls = 'shake' if punch else 'pop'
    return (length, f'''<div class="tag up">Təchizat zəncirində dekabr · Özünüzü tapın 👇</div>
<div style="position:relative;align-self:center;margin-top:26px"><div class="pop" style="animation-delay:.15s;width:440px;height:440px;border-radius:50%;background:#13294b;border:8px solid #f2b134;overflow:hidden;display:flex;align-items:center;justify-content:center">{face}</div><div class="pop" style="animation-delay:.6s;position:absolute;right:-30px;bottom:0;font-size:124px">{emoji}</div></div>
<div class="h up" style="animation-delay:.45s;text-align:center;margin-top:26px">{"" if punch else f"#{n} "}{en_name}<span class="en">{az_name}</span></div>
<div class="bub {bub} {cls}" style="animation-delay:1.0s;position:relative;align-self:center;margin-top:28px;text-align:center">{line_en}<small>{line_az}</small></div>''', 'center')

random.seed(7)
snow = '<div class="snow">' + ''.join(f'<i style="left:{random.randint(0,1060)}px;font-size:{random.randint(14,28)}px;animation-duration:{random.uniform(6,11):.1f}s;animation-delay:-{random.uniform(0,10):.1f}s">❄</i>' for _ in range(24)) + '</div>'

S = [
(3.3, snow+f'''<div class="hook"><div class="e pop">🎄</div><h1 class="up" {d(.3)}>Təchizat<br>zəncirində<br><em>dekabr</em> 😅</h1><p class="en up" {d(.8)}>December in supply chain</p><p class="up" {d(1.3)} style="font-size:44px;font-weight:800;margin-top:26px;color:#2bc4a0">Özünüzü tapın 👇 · Find yourself</p></div>''', ''),
role(1,'🛒','Satınalmaçı','The Buyer','Müdir: “Büdcəni 31 dekabradək xərclə!” 💸','Boss: “Spend the budget by 31 December!”',4.0,'#2bc4a0','#3b2a1e'),
role(2,'🚛','Logistika','Logistics','Yük gəldi… sərhədə. Növbə: 🚛🚛🚛','The goods arrived… at the border. The queue:',4.2,'#7fa8ff','#1f1f1f',extra=HELMET),
role(3,'📦','Anbar','The Warehouse','İnventar: sistemdə 100, rəfdə 87 🤯','Stock count: the system says 100, the shelf says 87',4.2,'#f2b134','#6b4a2f'),
role(4,'🧾','Maliyyə','Finance','“Bütün fakturalar 31 dekabradək bağlansın!” 🔥','“Close ALL invoices before 31 December!”',4.0,'#a98be0','#3b2a1e'),
role(5,'🛍️','Satış','Sales','Yeni il tələbi 3 qat artdı. Stok: 0 😱','New Year demand ×3. Stock: 0',4.0,'#e0565b','#1f1f1f',extra=HEADSET),
role(6,'🎅','Bəs təchizatçı…','And the supplier…','“Bayramdan sonra!” 🎄😎','“After the holidays!”',4.3,'#ff8a3d','#1f1f1f',glasses=True,extra=HAT,bub='y',punch=True),
(4.2, snow+f'''<div class="q"><div class="e pop">👇</div><h1 class="up" {d(.3)}>Sizin dekabrınız<br><em>hansıdır?</em></h1><p class="en up" style="animation-delay:.6s;font-size:40px;margin-top:18px">Which one is your December? Comment 1–6</p>
<div class="pt up" style="animation-delay:1.4s;margin-top:44px"><i>📅</i><div><b>Hamısının bir həlli var: erkən planlaşdırma</b><small>One fix for all six: plan early</small></div></div></div>''', ''),
(5.8, f'''<div class="tag up">Top Academy · Bakı</div>
<div class="ct up" {d(.2)}>Satınalmanı praktik öyrənin</div>
<div class="cl"><div class="up" {d(.7)}>CIPS 2-ci səviyyə<small>CIPS Level 2</small></div>
<div class="up" {d(1.0)}>Satınalma və Təchizatın Əsasları<small>Procurement &amp; Supply Fundamentals</small></div>
<div class="up" {d(1.3)}>Təchizat Zənciri üçün İngilis Dili<small>English for Supply Chain</small></div></div>
<div class="pill pop" {d(1.9)}><b>📩 Qoşulmaq üçün yazın</b><span>topacademy.az · +994 77 542 67 36</span></div>''', 'center'),
]

css = '''
.snow{position:absolute;inset:0;pointer-events:none;z-index:4;overflow:hidden}.snow i{position:absolute;top:-20px;color:#fff;opacity:.45;font-style:normal;animation:fall linear infinite}
@keyframes fall{to{transform:translateY(1400px) rotate(360deg)}}
body,.s{height:1350px}
.s{padding:160px 70px 110px}
.brand{top:52px}.logo{font-size:30px}.web{font-size:26px;padding:8px 22px}
.foot{bottom:40px;font-size:27px}
.glow{width:600px;height:600px}
.hook{margin-top:60px}.hook .e{font-size:150px}.hook h1{font-size:108px;margin-top:26px}.hook p{font-size:36px;margin-top:20px}
.q{margin-top:120px}.q .e{font-size:140px}.q h1{font-size:96px;line-height:1.05;margin-top:20px}.q h1 em{font-style:normal;color:#f2b134}
.center{padding-top:140px}
.tag{font-size:26px;letter-spacing:3px;text-align:center;margin-top:0}
.h{font-size:70px;margin-top:0}.h .en{font-size:34px;margin-top:8px}
.bub{font-size:47px;max-width:940px;padding:26px 36px}.bub small{font-size:30px;margin-top:8px}
.pt{padding:22px 30px;gap:24px;text-align:left}.pt i{font-size:54px}.pt b{font-size:42px}.pt small{font-size:27px}
.center .ct{font-size:80px;margin-top:16px}
.cl{margin-top:28px;gap:14px}.cl div{padding:18px 28px;font-size:40px}.cl small{font-size:25px}
.pill{margin-top:30px;padding:22px}.pill b{font-size:46px}.pill span{font-size:32px}
'''
OUT = '/home/claude/topacademy-media/posts/2026-12-03/linkedin-personal'
os.makedirs(OUT, exist_ok=True)
build(OUT+'/roles-az.html', S, extra_css=css)
if 'render' in sys.argv:
    print(render(OUT+'/roles-az.html', OUT+'/december-find-yourself-4x5-az.mp4', 1080, 1350))
else:
    stills(OUT+'/roles-az.html', [(0,3),(1,3.5),(2,3.8),(3,3.8),(4,3.6),(5,3.6),(6,3.9),(7,3.9),(8,5)], '/tmp/claude-0/roles-az.png', 1080, 1350)
