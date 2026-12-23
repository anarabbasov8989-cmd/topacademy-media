# Anar's personal LinkedIn, 23 Dec 2026: photo post about his CIPS classes (real photo of Anar, real logos). 4:5.
import base64
from playwright.sync_api import sync_playwright
A='/home/claude/topacademy-media/assets/'; D='/home/claude/topacademy-media/posts/2026-12-23/personal-cips-classes/'
b64=lambda f:'data:image/png;base64,'+base64.b64encode(open(A+f,'rb').read()).decode()
def li(e,az,en): return f'<div class="li"><i>{e}</i><div><b>{az}</b><small>{en}</small></div></div>'
html=f'''<html><head><meta charset="utf-8"><style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;font-family:Inter;color:#fff;position:relative;overflow:hidden;
background:radial-gradient(circle at 78% 38%,#1c3f7a 0,#0e2652 38%,#0b1b33 75%)}}
.photo{{position:absolute;right:-20px;bottom:0;height:1060px;-webkit-mask-image:linear-gradient(to right,transparent 0,#000 22%),linear-gradient(to bottom,transparent 0,#000 12%);-webkit-mask-composite:source-in}}
.top{{position:absolute;left:64px;right:64px;top:48px;display:flex;justify-content:space-between;align-items:center;z-index:3}}
.top .ta{{height:92px}}.top .cips{{height:104px}}
.main{{position:absolute;left:64px;top:210px;width:600px;z-index:2}}
.tag{{display:inline-block;background:#f2b134;color:#0b1b33;font-weight:800;font-size:28px;padding:10px 22px;border-radius:30px}}
h1{{font-size:68px;line-height:1.04;font-weight:800;letter-spacing:-1.5px;margin-top:26px}}h1 em{{font-style:normal;color:#f2b134}}
.en{{font-size:31px;color:#8fb3d1;font-weight:500;margin-top:14px;line-height:1.25}}
.li{{display:flex;gap:18px;align-items:center;background:#13294bdd;border-left:7px solid #2bc4a0;border-radius:16px;padding:14px 20px;margin-top:14px;width:600px}}
.li:first-of-type{{margin-top:34px}}.li i{{font-style:normal;font-size:40px}}.li b{{font-size:31px;display:block;line-height:1.15}}.li small{{font-size:24px;color:#8fb3d1;display:block;margin-top:2px}}
.bar{{position:absolute;left:0;right:0;bottom:0;height:150px;background:linear-gradient(to top,#0b1b33 55%,transparent);z-index:3}}
.name{{position:absolute;left:64px;bottom:44px;z-index:4}}.name b{{font-size:40px;display:block}}.name span{{font-size:27px;color:#cfe0ee}}
.levels{{position:absolute;right:64px;bottom:52px;z-index:4;background:#f2b134;color:#0b1b33;border-radius:18px;padding:14px 24px;text-align:center;font-weight:800;font-size:30px;line-height:1.2}}
.levels small{{display:block;font-size:22px;font-weight:600}}
</style></head><body>
<img class="photo" src="{b64('anar-standing.png')}">
<div class="top"><img class="ta" src="{b64('logo-topacademy.png')}"><img class="cips" src="{b64('logo-cips-approved-centre.png')}"></div>
<div class="main"><div class="tag">CIPS · Top Academy</div>
<h1>CIPS-i əzbərləməyin. <em>Real işdə anlayın.</em></h1>
<div class="en">Don’t memorise CIPS. Understand it through real work.</div>
{li('💼','Real satınalma nümunələri','Real procurement examples')}
{li('📝','Testlər və sınaq sualları','Tests and practice questions')}
{li('🎯','İmtahana hazırlıq üsulları','Exam preparation methods')}
{li('💻','Onlayn dərslər','Online classes')}
</div>
<div class="bar"></div>
<div class="name"><b>Anar Abbasov</b><span>CIPS Instructor · Top Academy, Baku</span></div>
<div class="levels">Yeni qruplar yanvarda<small>New groups in January · Level 2 · 3 · 4</small></div>
</body></html>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=b.new_page(viewport={'width':1080,'height':1350})
    pg.set_content(html); pg.wait_for_timeout(700)
    print(pg.evaluate("[document.querySelector('.main').getBoundingClientRect().bottom, document.querySelector('.name').getBoundingClientRect().top]"))
    pg.screenshot(path=D+'cips-classes-anar.png'); b.close()
