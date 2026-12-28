# Personal LinkedIn: "English for Supply Chain" book announcement (4:5). Usage: python3 make.py [cover.png|jpg]
import sys, base64, mimetypes
from playwright.sync_api import sync_playwright
A='/home/claude/topacademy-media/assets/'
def b64(path):
    m=mimetypes.guess_type(path)[0] or 'image/png'
    return f'data:{m};base64,'+base64.b64encode(open(path,'rb').read()).decode()
cover=sys.argv[1] if len(sys.argv)>1 else None
OUT='/home/claude/topacademy-media/posts/2026-12-28/personal-book/'+('english-for-supply-chain-book.png' if cover else 'english-for-supply-chain-book-PREVIEW.png')
book=(f'<img class="cv" src="{b64(cover)}">' if cover else
 '<div class="cv ph"><div>YOUR BOOK<br>COVER<br>HERE</div><small>the real cover goes in this slot</small></div>')
rows=[('📚','12 units of real supply chain work','Suppliers, orders, deliveries, invoices, negotiations'),
 ('🏭','Examples from many industries','Not just one sector'),
 ('🗣️','Lots of speaking tasks','In our job, English is spoken more than written'),
 ('🔤','Glossary in 3 languages','English–Azerbaijani and English–Russian, plus a Teacher’s Guide')]
r=''.join(f'<div class="r"><i>{e}</i><div><b>{b}</b><small>{s}</small></div></div>' for e,b,s in rows)
html=f'''<html><head><meta charset="utf-8"><style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:radial-gradient(circle at 0 35%,#2bc4a033,transparent 40%),radial-gradient(circle at 100% 0,#1f6f8b55,transparent 45%),#0b1b33;font-family:Inter;color:#fff;position:relative;overflow:hidden}}
.top{{position:absolute;left:72px;right:72px;top:52px;display:flex;justify-content:space-between;align-items:center}}
.tag{{position:absolute;left:72px;top:176px;background:#f2b134;color:#0b1b33;font-weight:800;font-size:30px;padding:10px 24px;border-radius:30px}}
h1{{position:absolute;left:72px;right:72px;top:250px;font-size:66px;line-height:1.06;font-weight:800;letter-spacing:-1.5px}}h1 em{{font-style:normal;color:#f2b134}}
.cv{{position:absolute;left:72px;top:490px;width:400px;height:566px;object-fit:cover;border-radius:6px 14px 14px 6px;box-shadow:-10px 0 0 #081426 inset,24px 30px 60px #000a,0 0 0 2px #ffffff22;transform:rotate(-3deg)}}
.ph{{background:repeating-linear-gradient(45deg,#13294b,#13294b 22px,#16304f 22px,#16304f 44px);border:5px dashed #f2b134;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;font-weight:800;font-size:46px;color:#f2b134;line-height:1.15}}.ph small{{font-size:22px;color:#8fb3d1;font-weight:500;margin-top:18px}}
.list{{position:absolute;left:520px;right:60px;top:488px}}
.r{{display:flex;gap:18px;align-items:center;background:#13294b;border-left:7px solid #2bc4a0;border-radius:16px;padding:12px 20px;margin-bottom:12px}}
.r i{{font-style:normal;font-size:40px}}.r b{{font-size:29px;line-height:1.18;display:block}}.r small{{display:block;font-size:22px;color:#8fb3d1;margin-top:4px;line-height:1.25}}
.goal{{position:absolute;left:72px;right:60px;top:1066px;background:#f2b134;color:#0b1b33;border-radius:18px;padding:18px 26px;font-size:30px;font-weight:700;line-height:1.28}}
.me{{position:absolute;left:0;right:0;bottom:0;height:150px;background:#13294b;border-top:6px solid #f2b134;display:flex;align-items:center;gap:28px;padding:0 72px}}
.me img{{width:112px;height:112px;border-radius:50%;border:5px solid #f2b134}}.me b{{font-size:40px;display:block}}.me span{{font-size:27px;color:#cfe0ee;display:block;margin-top:4px}}
</style></head><body>
<div class="top"><img src="{b64(A+'logo-topacademy.png')}" style="height:100px"><div style="background:#13294b;border:2px solid #2bc4a0;border-radius:30px;padding:10px 24px;font-size:26px;font-weight:700;color:#2bc4a0">topacademy.az</div></div>
<div class="tag">📘 My new book</div>
<h1>For people who know supply chain, <em>but freeze when it’s in English</em></h1>
{book}<div class="list">{r}</div>
<div class="goal">🎯 Goal: write a clear email, hold a work call, and be ready for CIPS in English.</div>
<div class="me"><img src="{b64(A+'anar-portrait.png')}"><div><b>Anar Abbasov</b><span>Author · Lead Instructor, Top Academy, Baku</span></div></div>
</body></html>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=b.new_page(viewport={'width':1080,'height':1350})
    pg.set_content(html); pg.wait_for_timeout(700)
    g=pg.evaluate("[document.querySelector('.goal').getBoundingClientRect(), document.querySelector('.me').getBoundingClientRect(), document.querySelector('.list').getBoundingClientRect(), document.querySelector('h1').getBoundingClientRect()].map(r=>[Math.round(r.top),Math.round(r.bottom)])")
    print(g); pg.screenshot(path=OUT); b.close()
print(OUT)
