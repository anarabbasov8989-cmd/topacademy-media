# Anar's PERSONAL LinkedIn image (4:5): his CIPS exam results in single exam periods (facts as stated by Anar, 18 Dec 2026)
import base64
from playwright.sync_api import sync_playwright
A = '/home/claude/topacademy-media/assets/'
OUT = '/home/claude/topacademy-media/posts/2026-12-18/personal-linkedin/cips-13-exams.png'
b64 = lambda f: 'data:image/png;base64,' + base64.b64encode(open(A + f, 'rb').read()).decode()
def row(n, lvl, name):
    return f'<div class="r"><div class="n">{n}</div><div><small class="lv">{lvl} · {name}</small><b>{n} exams passed in the <u>same</u> exam period</b></div></div>'
html = f'''<html><head><meta charset="utf-8"><style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:radial-gradient(circle at 100% 0,#1f6f8b66,transparent 50%),#0b1b33;font-family:Inter;color:#fff;position:relative;overflow:hidden}}
.photo{{position:absolute;right:0;bottom:150px;height:1010px;-webkit-mask-image:linear-gradient(to left,#000 70%,transparent),linear-gradient(to bottom,transparent,#000 16%);-webkit-mask-composite:source-in;mask-image:linear-gradient(to left,#000 70%,transparent),linear-gradient(to bottom,transparent,#000 16%);mask-composite:intersect}}
.main{{position:absolute;left:72px;top:80px;width:690px}}
.tag{{display:inline-block;background:#f2b134;color:#0b1b33;font-weight:800;font-size:28px;padding:10px 22px;border-radius:30px;letter-spacing:1px}}
h1{{font-size:74px;line-height:1.02;font-weight:800;letter-spacing:-2px;margin-top:30px}}h1 em{{font-style:normal;color:#f2b134}}
.r{{display:flex;align-items:center;gap:26px;background:#13294bee;border-left:8px solid #2bc4a0;border-radius:20px;padding:18px 26px;margin-top:22px;width:640px}}
.r:first-of-type{{margin-top:22px}}
.n{{font-size:110px;font-weight:800;color:#f2b134;line-height:1;width:90px;text-align:center}}
.r b{{font-size:34px;display:block;line-height:1.2;margin-top:4px}}.r .lv{{font-size:26px;color:#2bc4a0;font-weight:800;display:block;letter-spacing:.5px}}.ex{{font-size:28px;color:#cfe0ee;line-height:1.35;margin-top:22px;background:#13294bcc;border-radius:16px;padding:16px 22px;width:640px}}.ex b{{color:#f2b134}}.r u{{color:#fff;text-decoration-color:#f2b134;text-decoration-thickness:4px}}
.q{{font-size:38px;font-weight:700;margin-top:26px;line-height:1.25}}.q em{{font-style:normal;color:#2bc4a0}}
.me{{position:absolute;left:0;right:0;bottom:0;height:150px;background:#13294b;border-top:6px solid #f2b134;display:flex;align-items:center;justify-content:space-between;padding:0 72px}}
.me b{{font-size:42px;display:block}}.me span{{font-size:27px;color:#cfe0ee}}
</style></head><body>
<img class="photo" src="{b64('anar-standing.png')}">
<div class="main"><div class="tag">MY CIPS EXAM RESULTS</div>
<h1>I passed <em>13 CIPS exams</em> in just 3 exam periods.</h1>
<div class="ex">💡 An <b>exam period</b> is one CIPS exam window. CIPS runs up to 6 a year.</div>
{row(4, 'Level 4', 'Diploma')}{row(6, 'Level 5', 'Advanced Diploma')}{row(3, 'Level 6', 'Professional Diploma')}
<div class="q">Now I teach my students <em>how to plan and pass</em>, step by step.</div></div>
<div class="me"><div><b>Anar Abbasov</b><span>CIPS Instructor · Top Academy, Baku</span></div><img src="{b64('logo-cips-approved-centre.png')}" style="height:92px"></div>
</body></html>'''
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    pg.set_content(html); pg.wait_for_timeout(600); pg.screenshot(path=OUT); b.close()
print(OUT)
