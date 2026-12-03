# "CIPS sizə lazımdırmı? 5 sual" - CIPS quiz video for Anar's personal LinkedIn, 4:5, Azerbaijani-first with English subtitles (3 Dec 2026)
# Ends with Anar's instructor card (photo: assets/anar-portrait.png, cut from his approved 2 Dec announcement).
# Run: python3 cips_quiz_4x5.py [render]
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fun_lib
from fun_lib import *
fun_lib.foot = '<div class="foot"><b>Anar Abbasov</b> · CIPS müəllimi · Top Academy</div>'
ROOT = '/home/claude/topacademy-media'

Q = [
 ("Satınalma və ya təchizatda işləyirsiniz, amma bunu heç vaxt sistemli öyrənməmisiniz?", "You work in procurement or supply but never studied it formally?"),
 ("CV-nizdə beynəlxalq tanınan sertifikat olsun istəyirsiniz?", "Want an internationally recognised qualification on your CV?"),
 ("Danışıqlarda və tenderlərdə daha inamlı olmaq istəyirsiniz?", "Want more confidence in negotiations and tenders?"),
 ("Bu sahəyə yeni başlayırsınız və ya keçmək istəyirsiniz?", "Just starting out, or moving into procurement?"),
 ("2027-də karyeranızda bir addım irəli getmək istəyirsiniz?", "Want to take your career a step forward in 2027?"),
]
def prog(k):
    return '<div class="prog">' + ''.join(f'<i class="{"on" if j<=k else ""}"></i>' for j in range(5)) + '</div>'
def qcard(k, az, en, length=3.9):
    return (length, f'''{prog(k)}<div class="tag up" style="text-align:center">CIPS testi · Sual {k+1}/5</div>
<div class="num pop" {d(.15)}>{k+1}</div>
<div class="qq up" {d(.35)}>{az}<span class="en">{en}</span></div>
<div class="yn"><div class="yes pop" {d(1.3)}>✅ Bəli<small>Yes</small></div><div class="no pop" {d(1.5)}>❌ Xeyr<small>No</small></div></div>''', 'center')

S = [
(3.4, f'''<div class="hook"><div class="e pop">🤔</div><h1 class="up" {d(.3)}>CIPS sizə<br><em>lazımdırmı?</em></h1><p class="en up" {d(.8)}>Do you need CIPS?</p><p class="up" {d(1.3)} style="font-size:44px;font-weight:800;margin-top:26px;color:#2bc4a0">5 sual. Səmimi cavab verin 👇<span class="en" style="display:block;font-size:30px;font-weight:500;margin-top:6px">5 questions. Be honest.</span></p></div>''', ''),
] + [qcard(k, az, en) for k, (az, en) in enumerate(Q)] + [
(4.8, f'''<div class="res"><div class="e pop">🎓</div>
<p class="up" {d(.3)} style="font-size:46px;font-weight:700">2 və ya daha çox “Bəli”?<span class="en" style="display:block;font-size:30px;margin-top:6px">2 or more “yes”?</span></p>
<h1 class="shake" {d(1.0)}>CIPS sizin<br><em>üçündür!</em></h1><p class="en up" {d(1.4)} style="font-size:36px">CIPS is for you!</p>
<p class="up" {d(2.2)} style="font-size:38px;font-weight:700;margin-top:30px;color:#2bc4a0">Neçə “Bəli” topladınız? Şərhdə yazın 👇<span class="en" style="display:block;font-size:28px;font-weight:500;margin-top:6px">How many “yes”? Tell me in the comments</span></p></div>''', ''),
(6.6, f'''<div class="intro"><div class="ph pop" {d(.15)}><img src="file://{ROOT}/assets/anar-portrait.png"></div>
<div class="up" {d(.5)}><div class="nm">Anar Abbasov</div><div class="rl">CIPS müəllimi · Top Academy<span class="en">CIPS instructor · Top Academy, Baku</span></div></div></div>
<div class="pt up" {d(1.2)}><i>💼</i><div><b>9 ildən artıq satınalma və təchizat təcrübəsi</b><small>9+ years in procurement and supply</small></div></div>
<div class="pt up" {d(1.7)}><i>🏅</i><div><b>CIPS Associate Member</b><small>Member of the Chartered Institute of Procurement &amp; Supply</small></div></div>
<div class="pt up" {d(2.2)}><i>📘</i><div><b>“20 addımda satınalma və təchizat” kitabının müəllifi</b><small>Author of “Procurement and Supply in 20 Steps”</small></div></div>''', 'center'),
(5.6, f'''<div class="tag up">Dekabrda başlayır · Starts in December</div>
<div class="ct up" {d(.2)}>CIPS 2-ci səviyyə<span class="en">CIPS Level 2</span></div>
<div class="cl"><div class="up" {d(.7)}>✅ Təcrübə tələb olunmur<small>No experience needed</small></div>
<div class="up" {d(1.0)}>🪜 MCIPS yolunda ilk addım<small>The first step towards MCIPS</small></div>
<div class="up" {d(1.3)}>🏫 CIPS tərəfindən təsdiqlənmiş tədris mərkəzi<small>CIPS Approved Study Centre, Baku</small></div></div>
<div class="pill pop" {d(1.9)}><b>📩 Qeydiyyat üçün yazın</b><span>topacademy.az · +994 77 542 67 36</span></div>''', 'center'),
]

css = '''
body,.s{height:1350px}
.s{padding:160px 70px 110px}
.brand{top:52px}.logo{font-size:30px}.web{font-size:26px;padding:8px 22px}
.foot{bottom:40px;font-size:27px}
.glow{width:600px;height:600px}
.hook{margin-top:110px}.hook .e{font-size:150px}.hook h1{font-size:112px;margin-top:26px}.hook p{font-size:38px;margin-top:20px}
.center{padding-top:140px}
.tag{font-size:28px;letter-spacing:3px;margin-top:0}
.prog{position:absolute;left:70px;right:70px;top:128px;display:flex;gap:12px;z-index:3}.prog i{flex:1;height:10px;border-radius:5px;background:#13294b}.prog i.on{background:#f2b134}
.num{align-self:center;margin-top:34px;width:150px;height:150px;border-radius:50%;background:#f2b134;color:#0b1b33;font-size:92px;font-weight:800;text-align:center;line-height:150px}
.qq{font-size:60px;font-weight:800;line-height:1.15;text-align:center;margin-top:40px;letter-spacing:-.5px}
.qq .en{display:block;font-size:34px;margin-top:18px;letter-spacing:0;font-weight:500}
.yn{display:flex;gap:30px;justify-content:center;margin-top:50px}
.yn div{border-radius:24px;padding:22px 46px;font-size:46px;font-weight:800;text-align:center;min-width:300px}
.yn small{display:block;font-size:26px;font-weight:600;opacity:.8}
.yes{background:#2bc4a0;color:#0b1b33}.no{background:#13294b;color:#8fb3d1}
.res{margin-top:70px;text-align:center}.res .e{font-size:140px;line-height:1}.res h1{font-size:110px;font-weight:800;line-height:1.02;margin-top:26px}.res h1 em{font-style:normal;color:#f2b134}
.intro{display:flex;align-items:center;gap:34px;margin-bottom:10px}
.ph{width:300px;height:300px;border-radius:50%;border:8px solid #f2b134;overflow:hidden;flex:none;background:#13294b}.ph img{width:100%;height:100%;display:block}
.nm{font-size:62px;font-weight:800;line-height:1.05}.rl{font-size:34px;font-weight:700;color:#f2b134;margin-top:12px}.rl .en{display:block;font-size:27px;margin-top:6px}
.pt{padding:20px 28px;margin-top:20px;gap:24px}.pt i{font-size:50px}.pt b{font-size:38px;line-height:1.15}.pt small{font-size:26px;margin-top:4px}
.ct{font-size:84px;margin-top:16px}.ct .en{display:block;font-size:36px;margin-top:8px;letter-spacing:0}
.cl{margin-top:28px;gap:14px}.cl div{padding:18px 28px;font-size:38px}.cl small{font-size:25px}
.pill{margin-top:30px;padding:22px}.pill b{font-size:46px}.pill span{font-size:32px}
'''
OUT = ROOT + '/posts/2026-12-03/linkedin-personal'
os.makedirs(OUT, exist_ok=True)
build(OUT + '/cips-quiz.html', S, extra_css=css)
if 'render' in sys.argv:
    print(render(OUT + '/cips-quiz.html', OUT + '/cips-quiz-4x5-az.mp4', 1080, 1350))
else:
    stills(OUT + '/cips-quiz.html', [(0,3),(1,3.5),(3,3.5),(6,4.5),(7,6),(8,5)], '/tmp/claude-0/quiz.png', 1080, 1350)
