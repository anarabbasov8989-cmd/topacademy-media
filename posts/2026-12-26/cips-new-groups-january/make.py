# CIPS: "classes are in progress, new groups after New Year, register now" (Anar's request, 26 Dec)
import base64, os
from playwright.sync_api import sync_playwright
A = '/home/claude/topacademy-media/assets/'
D = os.path.dirname(os.path.abspath(__file__)) + '/'
b64 = lambda f: 'data:image/png;base64,' + base64.b64encode(open(A + f, 'rb').read()).decode()

CSS = '''*{margin:0;padding:0;box-sizing:border-box}
body{font-family:Inter;color:#fff;background:#0b1b33;position:relative;overflow:hidden}
.glow{position:absolute;right:-200px;top:-200px;width:820px;height:820px;border-radius:50%;background:radial-gradient(circle,#1f6f8b77,transparent 68%)}
.top{position:absolute;left:64px;right:64px;top:48px;display:flex;justify-content:space-between;align-items:center;z-index:5}
.web{border:2px solid #f2b134;color:#f2b134;padding:10px 24px;border-radius:30px;font-weight:700;font-size:26px;background:#13294bcc}
.photo{position:absolute;right:0;z-index:1}
.photo img{display:block;height:100%}
.photo:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#0b1b33 0%,#0b1b3300 40%),linear-gradient(0deg,#0b1b33 0%,#0b1b3300 30%),linear-gradient(180deg,#0b1b33 0%,#0b1b3300 24%),linear-gradient(270deg,#0b1b33 0%,#0b1b3300 10%)}
.name{position:absolute;z-index:3;background:#13294bee;border-left:6px solid #f2b134;border-radius:14px;padding:12px 20px}
.name b{display:block;font-size:28px}.name span{font-size:21px;color:#8fb3d1}
.main{position:absolute;left:64px;z-index:4}
.tag{display:inline-block;background:#f2b134;color:#0b1b33;font-weight:800;font-size:26px;padding:9px 22px;border-radius:30px;letter-spacing:1px}
h1{font-weight:800;letter-spacing:-2px;line-height:1.04;margin-top:22px}
h1 em{font-style:normal;color:#f2b134;display:block}
.az{color:#8fb3d1;font-weight:500}
.step{display:flex;gap:20px;align-items:center;background:#13294b;border-radius:18px;padding:14px 22px;margin-top:14px}
.step i{font-style:normal;font-size:44px}
.step small{display:block;font-size:20px;letter-spacing:3px;font-weight:800;text-transform:uppercase}
.step b{display:block;font-size:31px;line-height:1.18;margin-top:4px}
.step span{display:block;font-size:23px;color:#8fb3d1;margin-top:3px}
.why{margin-top:20px}
.why p{font-size:26px;font-weight:600;margin-top:8px}.why p i{font-style:normal;color:#2bc4a0;margin-right:10px}
.price{display:inline-block;margin-top:18px;background:#13294b;border:2px solid #f2b134;border-radius:16px;padding:12px 22px;font-size:28px;font-weight:700}
.price s{color:#e0565b}.price b{color:#f2b134;font-size:36px}
.cta{position:absolute;left:64px;right:64px;z-index:4;background:#f2b134;color:#0b1b33;border-radius:22px;padding:22px 30px;display:flex;justify-content:space-between;align-items:center}
.cta b{font-size:36px;font-weight:800}.cta span{font-size:26px;font-weight:700}
.foot{position:absolute;left:64px;right:64px;z-index:4;display:flex;justify-content:space-between;font-size:24px;color:#8fb3d1;border-top:2px solid #1f3a63;padding-top:16px}
.foot b{color:#fff}
'''

def content(w):
    return f'''<div class="tag">CIPS · LEVEL 2 · 3 · 4</div>
<h1 style="font-size:{int(64*w)}px">Our CIPS classes are in full swing.<em>New groups start in January.</em></h1>
<p class="az" style="font-size:{int(30*w)}px;margin-top:14px">Dərslərimiz davam edir. Yeni qruplar yanvarda başlayır.</p>
<div class="step" style="border-left:8px solid #2bc4a0"><i>📚</i><div><small style="color:#2bc4a0">Now · İndi</small><b>Current groups are studying</b><span>Hazırkı qruplarda dərslər gedir</span></div></div>
<div class="step" style="border-left:8px solid #f2b134"><i>🚀</i><div><small style="color:#f2b134">After New Year · Yeni ildən sonra</small><b>New groups and new modules</b><span>Yeni qruplar və yeni modullar</span></div></div>
<div class="why"><p><i>✔</i>Register now, choose your group first</p><p><i>✔</i>Online classes available</p><p><i>✔</i>CIPS Approved Study Centre in Baku</p></div>
<div class="price"><s>500</s> → <b>300 AZN</b> per module</div>'''

def page(W, H, photo_h, photo_top, name_xy, main_top, main_w, cta_top, foot_top, scale=1.0):
    return f'''<html><head><meta charset="utf-8"><style>{CSS}body{{width:{W}px;height:{H}px}}</style></head><body>

<div class="top"><img src="{b64('logo-topacademy.png')}" style="height:84px"><div style="display:flex;gap:22px;align-items:center"><img src="{b64('logo-cips-approved-centre.png')}" style="height:84px"><span class="web">topacademy.az</span></div></div>
<div class="photo" style="top:{photo_top}px;height:{photo_h}px"><img src="{b64('anar-standing.png')}"></div>
<div class="name" style="right:{name_xy[0]}px;top:{name_xy[1]}px"><b>Anar Abbasov</b><span>CIPS Lead Instructor</span></div>
<div class="main" style="top:{main_top}px;width:{main_w}px">{content(scale)}</div>
<div class="cta" style="top:{cta_top}px"><b>📩 Register now</b><span>WhatsApp +994 77 542 67 36</span></div>
<div class="foot" style="top:{foot_top}px"><span><b>Anar Abbasov</b> · Lead Instructor, Top Academy</span><b>topacademy.az</b></div>
</body></html>'''

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for name, W, H, kw in [
        ('cips-new-groups-january', 1080, 1350, dict(photo_h=1060, photo_top=120, name_xy=(40, 900), main_top=170, main_w=650, cta_top=1160, foot_top=1272)),
        ('cips-new-groups-january-story', 1080, 1920, dict(photo_h=1060, photo_top=600, name_xy=(40, 1480), main_top=250, main_w=580, cta_top=1650, foot_top=1800, scale=1.2)),
    ]:
        pg = b.new_page(viewport={'width': W, 'height': H})
        pg.set_content(page(W, H, **kw)); pg.wait_for_timeout(700)
        gap = pg.evaluate("document.querySelector('.cta').getBoundingClientRect().top-document.querySelector('.main').getBoundingClientRect().bottom")
        print(name, 'gap above CTA', round(gap))
        pg.screenshot(path=f'{D}{name}.png'); pg.close()
    b.close()
