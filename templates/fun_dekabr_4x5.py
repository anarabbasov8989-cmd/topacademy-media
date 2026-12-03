# "Dekabr. Satinalmacinin en cetin ayi" re-laid out for 4:5 (1080x1350), for Anar's personal LinkedIn (3 Dec 2026)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fun_lib import *
HAT='<path d="M-66,-40 Q-10,-150 76,-128 L62,-40Z" fill="#d62828"/><rect x="-74" y="-54" width="148" height="28" rx="14" fill="#fff"/><circle cx="78" cy="-126" r="17" fill="#fff"/>'
def tree(x,y,s=1):
    t=f'<g transform="translate({x},{y}) scale({s})"><g class="sway">'
    t+='<rect x="-14" y="150" width="28" height="40" fill="#7a4a24"/>'
    for i,(w,yy) in enumerate([(170,150),(140,95),(110,45),(80,0)]):
        t+=f'<path d="M{-w/2},{yy} L0,{yy-80} L{w/2},{yy}Z" fill="#1f8f4e"/>'
    for cx,cy,c in [(-40,120,'#e0565b'),(30,130,'#f2b134'),(-20,70,'#7fa8ff'),(25,60,'#e0565b'),(0,15,'#f2b134'),(-45,135,'#fff')]:
        t+=f'<circle cx="{cx}" cy="{cy}" r="9" fill="{c}"/>'
    return t+'<path d="M0,-108 l8,18 l20,2 l-15,13 l5,20 l-18,-10 l-18,10 l5,-20 l-15,-13 l20,-2Z" fill="#ffd23f"/></g></g>'
def snowwin(x,y,w,h):
    s=''.join(f'<circle class="zzz" style="animation:snowf {2.5+i%3*.6}s linear {i*.37}s infinite" cx="{x+20+(i*53)%(w-30)}" cy="{y+10}" r="{4+i%3}" fill="#fff"/>' for i in range(10))
    return s
cal='<g transform="translate(600,330)"><rect width="200" height="180" rx="14" fill="#fff" stroke="#0b1b33" stroke-width="6"/><rect width="200" height="50" rx="14" fill="#e0565b"/><text x="100" y="37" text-anchor="middle" font-size="28" font-family="Inter" font-weight="800" fill="#fff">DEKABR</text><text x="100" y="150" text-anchor="middle" font-size="92" font-family="Inter" font-weight="800" fill="#0b1b33">28</text></g>'
off=office(screen='SİFARİŞ ⚠️',h=740,td=0.8,tn=12,sweat=True,phone=True,extra=snowwin(560,80,290,200)+tree(120,300,0.9)+cal.replace('translate(600,330)','translate(380,40) scale(.75)').replace('width="200" height="180"','width="200" height="180"'),screen_col='#ffb3b3')
off=off.replace('<g transform="translate(150,120)">','<g transform="translate(150,120)" opacity="0">')  # hide clock (tree there)
def home():
    s='<svg width="920" height="740" viewBox="0 0 920 740"><rect width="920" height="740" fill="#f6e3c8"/>'
    s+='<rect x="560" y="70" width="290" height="210" rx="10" fill="#26476b" stroke="#fff" stroke-width="12"/>'+snowwin(560,75,290,200)
    s+=tree(160,330,1.3)
    s+='<rect x="90" y="560" width="70" height="60" fill="#e0565b"/><rect x="118" y="560" width="14" height="60" fill="#f2b134"/><rect x="180" y="575" width="60" height="45" fill="#2bc4a0"/><rect x="204" y="575" width="12" height="45" fill="#fff"/>'
    s+='<rect x="0" y="620" width="920" height="120" fill="#b98451"/>'
    s+='<rect x="330" y="470" width="470" height="170" rx="40" fill="#7a3b5e"/><rect x="310" y="430" width="80" height="210" rx="30" fill="#6a3152"/><rect x="740" y="430" width="80" height="210" rx="30" fill="#6a3152"/>'
    s+=person(560,370,1.15,'#ff8a3d','#1f1f1f',glasses=True,drink=True,td=3.1,tn=12,extra=HAT)
    return s+'</svg>'
css='@keyframes snowf{0%{transform:translateY(0);opacity:0}10%{opacity:1}100%{transform:translateY(190px);opacity:0}}\n.snow{position:absolute;inset:0;pointer-events:none;z-index:4;overflow:hidden}.snow i{position:absolute;top:-20px;color:#fff;opacity:.45;font-style:normal;animation:fall linear infinite}\n@keyframes fall{to{transform:translateY(1980px) rotate(360deg)}}\n'
import random; random.seed(4)
snow='<div class="snow">'+''.join(f'<i style="left:{random.randint(0,1060)}px;font-size:{random.randint(14,30)}px;animation-duration:{random.uniform(6,11):.1f}s;animation-delay:-{random.uniform(0,10):.1f}s">❄</i>' for _ in range(28))+'</div>'
S=[
(3.6,snow+f'''<div class="hook"><div class="e pop">🎄</div><h1 class="up" {d(.3)}>Dekabr.<br><em>Satınalmaçının</em><br>ən çətin ayı 😅</h1><p class="en up" {d(.9)}>December: a buyer's hardest month</p></div>''',''),
(11.5,snow+chat('Müdir · Boss','👔','#e0565b',[
 ("boss",0.5,"Büdcədə 50 000 AZN qalıb! 💸","There's 50,000 AZN left in the budget!"),
 ("boss",2.0,"31 dekabra qədər xərclənməlidir!","It must be spent by 31 December!"),
 ("me",3.6,"Bu gün 28 dekabrdır… 😳","Today is 28 December…"),
 ("boss big",5.4,"Hər şey 2 yanvarda anbarda olsun! 🎄🔥","Everything must be in the warehouse on 2 January!"),
 ("me",8.4,"Təchizatçılar bayram tətilindədir… 🫠","The suppliers are on holiday…")]),'chatpad'),
(7.4,snow+f'''<div class="panel up"><div class="lbl">🏢 Ofis · 28 dekabr</div>{off}
<div class="bub r pop" style="animation-delay:.6s;right:20px;top:250px">Təcili sifariş! 😰<small>Urgent order!</small></div></div>
<div class="panel up" {d(1.8)}><div class="lbl">🏠 Təchizatçı · Supplier</div>{home()}
<div class="bub y pop" style="animation-delay:2.9s;right:14px;top:84px;white-space:nowrap">Bayramdan sonra! 🎄😎<small>After the holidays!</small></div></div>''','stack'),
(6.8,f'''<div class="h up" style="font-size:72px">Dekabr sürprizlərindən necə qaçmaq olar?<span class="en">How to avoid December surprises</span></div>
<div class="pt up" {d(1.1)}><i>📅</i><div><b>Tətil qrafikini noyabrda soruşun</b><small>Ask suppliers for holiday schedules early</small></div></div>
<div class="pt up" {d(1.7)}><i>📦</i><div><b>Son sifariş tarixlərini planlayın</b><small>Plan order &amp; shipping cut-off dates</small></div></div>
<div class="pt up" {d(2.3)}><i>💰</i><div><b>Büdcəni il boyu planlı xərcləyin</b><small>Spend the budget to plan, all year</small></div></div>
<div class="pt up" {d(2.9)} style="animation-delay:2.9s;border-left-color:#e0565b"><i>🧧</i><div><b>Çin Yeni ili də yaxınlaşır!</b><small>Chinese New Year is next: order early</small></div></div>''','center'),
(6.8,snow+f'''<div class="tag up">🎄 Yeni ildə yeni bacarıq · New year, new skills</div>
<div class="ct up" {d(.2)}>2027-ni peşəkar satınalmaçı kimi başlayın</div>
<div class="cl"><div class="up" {d(.8)}>CIPS 2-ci səviyyə<small>CIPS Level 2</small></div>
<div class="up" {d(1.1)}>Satınalma və Təchizatın Əsasları<small>Procurement &amp; Supply Fundamentals</small></div>
<div class="up" {d(1.4)}>Təchizat Zənciri üçün İngilis Dili<small>English for Supply Chain</small></div></div>
<div class="pill pop" {d(2.0)}><b>📩 Qoşulmaq üçün yazın</b><span>WhatsApp: +994 77 542 67 36</span></div>''','center')]

OUT='/home/claude/topacademy-media/posts/2026-12-03/linkedin-personal'; os.makedirs(OUT,exist_ok=True)
build(OUT+'/v.html',S,extra_css=css+'\nbody,.s{height:1350px}\n.s{padding:160px 70px 110px}\n.brand{top:52px}.logo{font-size:30px}.web{font-size:26px;padding:8px 22px}\n.foot{bottom:40px;font-size:27px}\n.glow{width:600px;height:600px}\n.hook{margin-top:70px}.hook .e{font-size:150px}.hook h1{font-size:106px;margin-top:26px}.hook p{font-size:38px;margin-top:22px}\n.chatpad{padding-top:160px}.chatpad .msgs{margin-top:26px}\n.chathead{padding:16px 26px}.av{width:66px;height:66px;line-height:66px;font-size:38px}.chathead b{font-size:36px}\n.msgs{gap:16px}.m{font-size:42px;padding:20px 30px;max-width:860px}.m small{font-size:25px;margin-top:4px}.big{font-size:52px}\n.stack{padding-top:150px;gap:16px}.stack .panel{zoom:.68}\n.stack .bub{font-size:52px;padding:20px 28px}.stack .bub small{font-size:36px}.stack .lbl{font-size:38px}\n.center{padding-top:130px}\n.h{font-size:66px}.h .en{font-size:34px;margin-top:12px}\n.pt{padding:22px 30px;margin-top:18px;gap:24px}.pt i{font-size:54px}.pt b{font-size:42px}.pt small{font-size:27px}\n.tag{font-size:28px;letter-spacing:4px}.ct{font-size:80px;margin-top:16px}\n.cl{margin-top:28px;gap:14px}.cl div{padding:18px 28px;font-size:39px}.cl small{font-size:25px}\n.pill{margin-top:30px;padding:22px}.pill b{font-size:46px}.pill span{font-size:32px}\n@keyframes fall{to{transform:translateY(1400px) rotate(360deg)}}\n')
if 'render' in sys.argv: print(render(OUT+'/v.html',OUT+'/dekabr-4x5.mp4',1080,1350))
else: stills(OUT+'/v.html',[(0,3),(1,10),(2,6.5),(3,5),(4,5)],'/tmp/claude-0/ny45.png',1080,1350)
