# CIPS with Anar #8, video version for Anar's personal LinkedIn (23 Dec 2026):
# "OLAR, yoxsa OLMAZ?" 5 quick situations from the CIPS Code of Conduct. Azerbaijani with English subtitles, 9:16.
import sys, base64
sys.path.insert(0, '/home/claude/topacademy-media/templates')
from fun_lib import *
OUT = '/home/claude/topacademy-media/posts/2026-12-23/personal-linkedin'
SCR = '/tmp/claude-0/-home-claude-topacademy-media/32bf4932-e896-5d2b-a75d-ef0f2f61aace/scratchpad'
A = '/home/claude/topacademy-media/assets/'
img = lambda f: 'data:image/png;base64,' + base64.b64encode(open(A + f, 'rb').read()).decode()
CSS = '''
.series{display:inline-block;background:#f2b134;color:#0b1b33;font-weight:800;font-size:34px;padding:10px 26px;border-radius:30px}
.num{font-size:34px;font-weight:800;color:#f2b134;letter-spacing:4px}
.sit{background:#13294b;border-radius:30px;padding:46px 46px 40px;margin-top:26px;border-top:10px solid #57c1ff;position:relative}
.sit .em{font-size:190px;line-height:1;text-align:center}
.sit .az{font-size:64px;font-weight:800;line-height:1.15;text-align:center;margin-top:24px}
.sit .ensub{font-size:37px;color:#8fb3d1;font-weight:500;text-align:center;margin-top:16px;line-height:1.3}
.cd{position:relative;height:260px;margin-top:60px}
.cd span{position:absolute;left:0;right:0;text-align:center;font-size:170px;font-weight:800;color:#8fb3d1;opacity:0;animation:cd .8s both}
@keyframes cd{0%{opacity:0;transform:scale(1.8)}25%{opacity:1;transform:scale(1)}75%{opacity:1}100%{opacity:0;transform:scale(.8)}}
.stamp{position:absolute;left:50%;top:1170px;width:780px;margin-left:-380px;text-align:center;border:12px solid;border-radius:30px;padding:22px 10px;font-size:120px;font-weight:900;letter-spacing:4px;background:#0b1b33ee;z-index:4}
.stamp small{display:block;font-size:36px;letter-spacing:0;font-weight:600;margin-top:6px}
.ok{color:#2bc4a0;border-color:#2bc4a0;transform:rotate(-6deg)}.no{color:#e0565b;border-color:#e0565b;transform:rotate(5deg)}
@keyframes stampin{0%{opacity:0;scale:2.4}60%{opacity:1;scale:.92}100%{opacity:1;scale:1}}
.stamp{animation:stampin .45s cubic-bezier(.3,1.4,.5,1) both}
.why{position:absolute;left:80px;right:80px;top:1500px;background:#f2b134;color:#0b1b33;border-radius:24px;padding:26px 34px;font-size:40px;font-weight:800;line-height:1.2;z-index:4}
.why small{display:block;font-size:31px;font-weight:600;margin-top:8px}
.anar{display:flex;gap:34px;align-items:center;background:#13294b;border-radius:28px;padding:30px 36px;margin-top:50px;border-top:8px solid #f2b134}
.anar img{width:180px;height:180px;border-radius:50%;border:7px solid #f2b134}
.anar b{font-size:50px;display:block}.anar span{font-size:32px;color:#cfe0ee;display:block;margin-top:6px}
.score{display:flex;justify-content:center;gap:18px;margin-top:40px}
.score i{font-style:normal;font-size:130px}
'''
def sit(n, em, az, en, ok, verdict_en, why_az, why_en):
    stamp = f'<div class="stamp {"ok" if ok else "no"} shake" style="animation-delay:3.1s,3.6s">{"OLAR ✅" if ok else "OLMAZ ❌"}<small>{verdict_en}</small></div>'
    return (6.4, f'''<div class="num up">VƏZİYYƏT {n}/5 · SITUATION {n}/5</div>
<div class="sit pop" {d(.15)}><div class="em">{em}</div><div class="az">{az}</div><div class="ensub">{en}</div></div>
<div class="cd"><span style="animation-delay:.8s">3</span><span style="animation-delay:1.55s">2</span><span style="animation-delay:2.3s">1</span></div>
{stamp}<div class="why up" style="animation-delay:3.7s">{why_az}<small>{why_en}</small></div>''', '')

scenes = [
(3.4, f'''<div class="hook" style="margin-top:150px"><div class="series pop">CIPS with Anar · #8</div><div class="e pop" {d(.3)} style="margin-top:50px">✅ ❌</div>
<h1 class="up" {d(.5)} style="font-size:126px"><em>OLAR</em>,<br>yoxsa <span style="color:#e0565b">OLMAZ?</span></h1>
<p class="en up" {d(1.0)} style="font-size:42px">OK or NOT OK? 5 situations from the CIPS Code of Conduct</p>
<p class="up" {d(1.6)} style="font-size:46px;font-weight:700;margin-top:40px">Neçəsini düz tapacaqsınız? 🤔<span class="en" style="display:block;margin-top:14px;font-size:36px">How many will you get right?</span></p></div>''', ''),
sit(1, '📅🖊️', 'Təchizatçı loqolu kiçik təqvim və qələm göndərdi. Müdirə bildirdiniz, şirkət icazə verir.',
    'A supplier sent a small branded calendar and pen. You told your manager; company policy allows it.', True, 'OK',
    'Cüzi dəyər + bildirilib + icazə var', 'Low value, declared, allowed by your employer'),
sit(2, '👨‍👩‍👦🏆', 'Əmioğlunuzun şirkəti tenderə qatılıb. Heç kimə demədən qiymətləndirirsiniz.',
    'Your cousin’s company bids in your tender. You evaluate it and tell no one.', False, 'NOT OK',
    'Müdirə bildirin və kənara çəkilin', 'Declare the interest and step aside'),
sit(3, '💸😉', 'Təchizatçı şəxsi borc təklif edir: “Bayramdan sonra qaytararsan.”',
    'A supplier offers you a personal loan: “Pay me back after the holidays.”', False, 'NOT OK',
    'Təchizatçıdan borc alınmır, verilmir', 'Never borrow from or lend to suppliers'),
sit(4, '📧👀', 'Rəqib şirkətin qiyməti “təsadüfən” e-poçtunuza gəldi. İstifadə edirsiniz.',
    'A rival’s price lands in your inbox “by accident”. You use it.', False, 'NOT OK',
    'Məxfi məlumat məxfi qalır', 'Confidential information stays confidential'),
sit(5, '🙏✋', 'Bahalı hədiyyəyə yazırsınız: “Təşəkkür edirik, amma qəbul edə bilmərik.”',
    'You reply to an expensive gift: “Thank you, but we can’t accept it.”', True, 'OK',
    'Nəzakətli “yox” peşəkarlıqdır', 'A polite “no” is professional'),
(6.4, f'''<div class="h up" style="text-align:center;margin-top:20px">Cavablar · Answers</div>
<div class="score">{''.join(f'<i class="pop" style="animation-delay:{.4+i*.25}s">{e}</i>' for i,e in enumerate(['✅','❌','❌','❌','✅']))}</div>
<p class="up" {d(1.8)} style="font-size:50px;font-weight:800;text-align:center;margin-top:40px">5/5? Siz əsl peşəkarsınız 🏆<span class="en" style="display:block;margin-top:14px">5 out of 5? You think like a CIPS professional</span></p>
<div class="anar up" {d(2.6)}><img src="{img('anar-portrait.png')}"><div><b>Anar Abbasov</b><span>CIPS Instructor · Top Academy, Baku</span><span style="color:#f2b134;font-weight:700;margin-top:10px">Neçəsini tapdınız? Şərhdə yazın 👇<br>How many did you get? Tell me 👇</span></div></div>
<p class="up" {d(3.2)} style="font-size:27px;color:#8fb3d1;text-align:center;margin-top:34px">Mənbə · Source: cips.org, CIPS Code of Conduct and guidance notes</p>''', 'center'),
]
html = f'{SCR}/olar_olmaz.html'
build(html, scenes, CSS)
if 'stills' in sys.argv:
    stills(html, [(0, 3.2), (1, 2.0), (1, 6.2), (2, 6.2), (4, 6.2), (6, 6.2)], f'{SCR}/olar_stills.png')
else:
    print(render(html, f'{OUT}/cips-with-anar-08-olar-olmaz.mp4'))
