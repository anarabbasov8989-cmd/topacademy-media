# English for SC fun cartoon, 15 Dec 2026: "presence" vs "presents" (a New Year email goes wrong)
import sys
sys.path.insert(0, '/home/claude/topacademy-media/templates')
from fun_lib import *
OUT = '/home/claude/topacademy-media/posts/2026-12-15'
SCR = '/tmp/claude-0/-home-claude-topacademy-media/3daa6950-cd12-569c-b31a-53eb55d7d805/scratchpad'

def gift(x, y, w, h, c, r, t):
    return (f'<g class="pop" style="animation-delay:{t}s;transform-box:fill-box;transform-origin:center bottom">'
            f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" rx="8" fill="{c}"/><rect x="{x+w/2-11}" y="{y-h}" width="22" height="{h}" fill="{r}"/>'
            f'<rect x="{x-6}" y="{y-h}" width="{w+12}" height="26" rx="6" fill="{r}"/>'
            f'<ellipse cx="{x+w/2-24}" cy="{y-h-12}" rx="24" ry="13" fill="none" stroke="{r}" stroke-width="9"/><ellipse cx="{x+w/2+24}" cy="{y-h-12}" rx="24" ry="13" fill="none" stroke="{r}" stroke-width="9"/></g>')

# supplier in his own (warm) office, reading the email on the phone
def supplier_scene(h=820):
    s = f'<svg width="920" height="{h}" viewBox="0 0 920 {h}"><rect width="920" height="{h}" fill="#ffe3bf"/>'
    s += '<rect x="80" y="70" width="250" height="180" rx="10" fill="#57c1ff" stroke="#fff" stroke-width="12"/><circle cx="265" cy="125" r="28" fill="#ffd34d"/><path d="M86,244 q60,-50 120,0 q60,-50 118,0Z" fill="#2bc4a0"/>'
    s += person(460, 400, 1.5, '#ff8a3d', '#1f1f1f', glasses=True, phone=True, td=2.6, tn=10)
    s += f'<rect x="0" y="{h-130}" width="920" height="130" fill="#a0703f"/><rect x="0" y="{h-130}" width="920" height="20" fill="#b98451"/>'
    return s + '</svg>'

# 5 January: buyer, supplier with presents, angry boss
def gifts_scene(h=980):
    s = f'<svg width="920" height="{h}" viewBox="0 0 920 {h}"><rect width="920" height="{h}" fill="#dbe7f3"/><rect y="{h-150}" width="920" height="150" fill="#b9c7d6"/>'
    s += '<rect x="640" y="250" width="200" height="150" rx="10" fill="#9fd3ff" stroke="#fff" stroke-width="12"/>'
    s += person(160, 470, 1.15, '#2bc4a0', '#3b2a1e', sweat=True)
    s += person(470, 450, 1.2, '#ff8a3d', '#1f1f1f', glasses=True, td=1.0, tn=8)
    s += person(775, 470, 1.15, '#3d5a99', '#555', td=3.6, tn=12)
    B = h-20
    for a in [(30,B,170,130,'#e0565b','#f2b134',.5),(215,B,150,170,'#2bc4a0','#fff',.7),(380,B,190,140,'#f2b134','#e0565b',.9),(585,B,150,165,'#7a5cc4','#f2b134',1.1),(750,B,150,125,'#e0565b','#fff',1.3),
              (90,B-165,130,95,'#7a5cc4','#fff',1.5),(400,B-178,140,95,'#2bc4a0','#f2b134',1.7)]:
        s += gift(*a)
    return s + '</svg>'

scenes = [
(3.2, f'''<div class="hook"><div class="e pop">✉️🎁</div><h1 class="up" {d(.3)}>Bir söz səhvi…<br><em>otaq dolusu hədiyyə!</em></h1><p class="en up" {d(.8)}>One wrong word… and a room full of gifts!</p><p class="up" {d(1.3)} style="font-size:42px;font-weight:700;margin-top:30px">English for Supply Chain 🇬🇧</p></div>''', ''),
(6.8, f'''<div class="cap up">Satınalmaçı təbrik yazır ✍️<span class="en">The buyer writes a New Year email</span></div>
<div class="pop" style="animation-delay:.4s;width:920px;background:#f4f7fb;color:#0b1b33;border-radius:28px;padding:38px 44px;font-size:43px;line-height:1.36;font-weight:500"><div style="font-size:31px;color:#556;border-bottom:3px solid #d5dde8;padding-bottom:16px;margin-bottom:20px">To: Our supplier · <b style="color:#0b1b33">Happy New Year! 🎄</b></div>
Happy New Year!<br>We look forward to your <b class="shake" style="display:inline-block;animation-delay:2.0s;background:#f2b134;border-radius:10px;padding:0 12px">presents</b> at our meeting on 5 January.</div>
<div class="panel pop" style="animation-delay:.9s">{office(screen='Göndər ✉️',h=600,td=4.0,tn=8,sweat=False,smile=True,phone=False,screen_col='#9be7c4')}
<div class="bub pop" style="animation-delay:3.9s;left:30px;top:30px">Göndərdim! Əla ingiliscəm var 😎<small>Sent! My English is great</small></div></div>''', 'stack mid'),
(5.0, f'''<div class="cap up">Təchizatçı oxuyur… 🤔<span class="en">The supplier reads it…</span></div><div class="panel pop" {d(.3)}>{supplier_scene()}
<div class="bub pop" style="animation-delay:.9s;right:30px;top:30px">“Your presents”?<small>“Hədiyyələriniz”?</small></div>
<div class="bub y pop" style="animation-delay:2.7s;left:30px;bottom:30px">Aha, hədiyyə istəyirlər! Oldu! 🎁😎<small>They want gifts! No problem!</small></div></div>''', 'stack mid'),
(6.6, f'''<div class="cap up">5 yanvar, görüş 😱<span class="en">5 January, the meeting</span></div><div class="panel pop" {d(.3)}>{gifts_scene()}
<div class="bub y pop" style="animation-delay:1.2s;left:30px;top:30px">Here are your presents! 🎁<small>Buyurun, hədiyyələriniz!</small></div>
<div class="bub r shake" style="animation-delay:3.6s;right:30px;top:180px;font-size:39px">Təchizatçıdan hədiyyə istəmisən?! 😡<small>You asked a supplier for gifts?!</small></div></div>''', 'stack mid'),
(7.0, f'''<div class="h up">Presence 🆚 presents<span class="en">Demək olar eyni səslənir, mənası tam fərqlidir</span></div>
<div class="pt up" {d(1.0)}><i>🙋</i><div><b>presence = iştirak</b><small>“Thank you for your presence.”</small></div></div>
<div class="pt up" {d(1.8)}><i>🎁</i><div><b>presents = hədiyyələr</b><small>“The children opened their presents.”</small></div></div>
<div class="pt up" style="animation-delay:2.8s;border-left-color:#2bc4a0"><i>✅</i><div><b>Ən təbii variant:</b><small style="font-size:38px;color:#fff;font-weight:600">“We look forward to seeing you at the meeting.”</small></div></div>''', 'center'),
(6.2, cta(2), 'center'),
]
html = f'{SCR}/fun_presents.html'
build(html, scenes)
if 'stills' in sys.argv:
    stills(html, [(0, 2.5), (1, 6), (2, 4.5), (3, 5.5), (4, 5), (5, 4)], f'{SCR}/presents_stills.png')
else:
    print(render(html, f'{OUT}/fun-presence-or-presents.mp4'))
