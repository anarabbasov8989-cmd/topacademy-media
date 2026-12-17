# Anar's PERSONAL LinkedIn series "CIPS with Anar": one 4:5 card per day (same look every day so people recognise it).
# Usage: card(out_png, number, headline_html, azerbaijani_line, [(emoji, bold, small), ... 4 rows], source)
import base64
from playwright.sync_api import sync_playwright
A = '/home/claude/topacademy-media/assets/'
b64 = lambda f: 'data:image/png;base64,' + base64.b64encode(open(A + f, 'rb').read()).decode()
def card(out, n, head, az, rows, source, size=92, note='', page='', css=''):
    r = ''.join(f'<div class="r"><i>{e}</i><div><b>{b}</b><small>{s}</small></div></div>' for e, b, s in rows)
    html = f'''<html><head><meta charset="utf-8"><style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:radial-gradient(circle at 100% 0,#1f6f8b55,transparent 45%),#0b1b33;font-family:Inter;color:#fff;position:relative;overflow:hidden}}
.top{{position:absolute;left:72px;right:72px;top:52px;display:flex;justify-content:space-between;align-items:center}}
.tag{{position:absolute;left:72px;top:172px;background:#f2b134;color:#0b1b33;font-weight:800;font-size:30px;padding:10px 24px;border-radius:30px}}
.main{{position:absolute;left:72px;right:72px;top:244px}}
h1{{font-size:{size}px;line-height:1.04;font-weight:800;letter-spacing:-2px}}h1 em{{font-style:normal;color:#f2b134}}
.az{{font-size:36px;color:#8fb3d1;font-weight:500;margin-top:14px}}
.r{{display:flex;gap:24px;align-items:center;background:#13294b;border-left:8px solid #2bc4a0;border-radius:18px;padding:16px 26px;margin-top:14px}}
.r:first-of-type{{margin-top:30px}}.r i{{font-style:normal;font-size:48px}}.r b{{font-size:35px;line-height:1.2;display:block}}.r small{{display:block;font-size:27px;color:#8fb3d1;margin-top:4px;line-height:1.25}}
.src{{font-size:22px;color:#8fb3d1;margin-top:16px}}
.me{{position:absolute;left:0;right:0;bottom:0;height:196px;background:#13294b;border-top:6px solid #f2b134;display:flex;align-items:center;gap:30px;padding:0 72px}}
.me img{{width:150px;height:150px;border-radius:50%;border:6px solid #f2b134}}.me b{{font-size:44px;display:block}}.me span{{font-size:29px;color:#cfe0ee;display:block;margin-top:4px}}.me .q{{color:#f2b134;font-weight:700;margin-top:10px}}.note{{background:#f2b134;color:#0b1b33;border-radius:18px;padding:20px 26px;margin-top:18px;font-size:31px;font-weight:700;line-height:1.28}}.pg{{position:absolute;right:72px;top:176px;font-size:30px;font-weight:700;color:#8fb3d1}}.n{{display:inline-block;width:74px;height:74px;border-radius:50%;background:#f2b134;color:#0b1b33;font-weight:800;font-size:38px;text-align:center;line-height:74px}}.r small b{{display:inline;font-size:inherit;color:#fff}}{css}</style></head><body>
<div class="top"><img src="{b64('logo-topacademy.png')}" style="height:100px"><img src="{b64('logo-cips-approved-centre.png')}" style="height:108px"></div>
<div class="tag">CIPS with Anar · #{n}</div><div class="pg">{page}</div>
<div class="main"><h1>{head}</h1><div class="az">{az}</div>{r}{note and '<div class="note">'+note+'</div>'}<div class="src">{source}</div></div>
<div class="me"><img src="{b64('anar-portrait.png')}"><div><b>Anar Abbasov</b><span>CIPS Instructor · Top Academy, Baku</span><span class="q">Any question about CIPS? Ask me. · topacademy.az</span></div></div></body></html>'''
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
        pg.set_content(html); pg.wait_for_timeout(600)
        gap = pg.evaluate("document.querySelector('.me').getBoundingClientRect().top-document.querySelector('.main').getBoundingClientRect().bottom")
        pg.screenshot(path=out); b.close(); print(out.split('/')[-1], 'gap', round(gap)); assert gap > 15 or 'draft' in css, 'text too close to footer'

def pdf(pngs, out):  # LinkedIn document carousel
    from PIL import Image
    ims = [Image.open(f).convert('RGB') for f in pngs]; ims[0].save(out, save_all=True, append_images=ims[1:])
