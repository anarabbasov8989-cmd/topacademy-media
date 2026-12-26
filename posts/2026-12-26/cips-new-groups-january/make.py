# CIPS: "classes in progress, new groups in January" (Anar's request, 26 Dec). v2: minimal, no photo, no price; portrait + landscape
import base64, os
from playwright.sync_api import sync_playwright
A = '/home/claude/topacademy-media/assets/'
D = os.path.dirname(os.path.abspath(__file__)) + '/'
b64 = lambda f: 'data:image/png;base64,' + base64.b64encode(open(A + f, 'rb').read()).decode()

def page(W, H, s, head_size, pad, gap):
    return f'''<html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;font-family:Inter;color:#fff;overflow:hidden;position:relative;
background:radial-gradient(circle at 100% 0,#1f6f8b55,transparent 50%),radial-gradient(circle at 0 100%,#f2b13418,transparent 45%),#0b1b33}}
.wrap{{position:absolute;inset:{pad}px;display:flex;flex-direction:column;justify-content:space-between}}
.top{{display:flex;justify-content:space-between;align-items:center}}
.tag{{display:inline-block;color:#f2b134;font-weight:800;font-size:{int(26*s)}px;letter-spacing:{int(6*s)}px;text-transform:uppercase}}
h1{{font-size:{head_size}px;font-weight:800;line-height:1.04;letter-spacing:-2px;margin-top:{int(22*s)}px}}
h1 em{{font-style:normal;color:#f2b134;display:block}}
.line{{display:flex;align-items:center;gap:{int(18*s)}px;margin-top:{gap}px;font-size:{int(30*s)}px;font-weight:600;color:#8fb3d1}}
.dot{{width:{int(18*s)}px;height:{int(18*s)}px;border-radius:50%}}
.bar{{flex:0 0 {int(70*s)}px;height:3px;background:linear-gradient(90deg,#2bc4a0,#f2b134)}}
.bottom{{display:flex;justify-content:space-between;align-items:center}}
.pill{{background:#f2b134;color:#0b1b33;font-weight:800;font-size:{int(32*s)}px;padding:{int(18*s)}px {int(34*s)}px;border-radius:{int(40*s)}px}}
.web{{font-size:{int(28*s)}px;font-weight:700}}
</style></head><body><div class="wrap">
<div class="top"><img src="{b64('logo-topacademy.png')}" style="height:{int(84*s)}px"><img src="{b64('logo-cips-approved-centre.png')}" style="height:{int(84*s)}px"></div>
<div><div class="tag">CIPS · Level 2 · 3 · 4</div>
<h1>Classes are in progress.<em>New groups start in January.</em></h1>
<div class="line"><span class="dot" style="background:#2bc4a0"></span>Now: in class<span class="bar"></span><span class="dot" style="background:#f2b134"></span>January: new modules</div></div>
<div class="bottom"><span class="pill">Register now</span><span class="web">topacademy.az</span></div>
</div></body></html>'''

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for name, W, H, kw in [
        ('cips-new-groups-portrait', 1080, 1350, dict(s=1.0, head_size=104, pad=80, gap=56)),
        ('cips-new-groups-landscape', 1200, 627, dict(s=0.7, head_size=72, pad=50, gap=28)),
    ]:
        pg = b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=2 if W == 1200 else 1)
        pg.set_content(page(W, H, **kw)); pg.wait_for_timeout(600)
        pg.screenshot(path=f'{D}{name}.png'); pg.close()
    b.close()
