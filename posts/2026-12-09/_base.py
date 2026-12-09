# 9 Dec 2026: Fundamentals "Chinese New Year 2027: order early" + CIPS "Which CIPS level is right for you?"
import os
from playwright.sync_api import sync_playwright
from PIL import Image
ROOT='/home/claude/topacademy-media'
SCR='/tmp/claude-0/-home-claude-topacademy-media/2e458cbe-483b-53e5-b9fa-9c39ff58b16d/scratchpad'
src=open(f'{ROOT}/templates/carousel_4x5.html').read()
HEAD=src[:src.index('<section')].replace('</style>','''
.ph{background:#13294b;border-radius:16px;padding:20px 28px;margin-top:18px;border-left:8px solid #f2b134}
.ph p{font-size:34px;font-weight:700;line-height:1.22}.ph small{display:block;font-size:26px;color:#8fb3d1;margin-top:6px;font-weight:500}
.ph i{font-style:normal;color:#f2b134;font-weight:800;margin-right:12px}
.mail{background:#f4f7fb;color:#0b1b33;border-radius:18px;padding:28px 34px;margin-top:26px;font-size:28px;line-height:1.4}
.mail .sub{font-weight:800;border-bottom:2px solid #d5dde8;padding-bottom:12px;margin-bottom:14px}
.mail b{color:#1a7f6a}
.note{margin-top:24px;background:#13294b;border-left:8px solid #2bc4a0;border-radius:14px;padding:20px 26px;font-size:29px;line-height:1.3;font-weight:600}
.note .az{display:block;font-size:25px;margin-top:6px}
.calc{background:#13294b;border-radius:18px;padding:26px 30px;margin-top:22px;border-top:8px solid #2bc4a0}
.calc p{font-size:36px;font-weight:800}.calc small{display:block;font-size:26px;color:#8fb3d1;margin-top:8px;font-weight:500}
.calc .ex{font-size:30px;font-weight:600;color:#f2b134;margin-top:12px}
</style>''')
BR='<div class="brand"><span class="logo"><i>TA</i>TOP ACADEMY</span><span class="web">topacademy.az</span></div>'
def foot(i,n): return f'<div class="foot"><span><b>Anar Abbasov</b> · Lead Instructor, Top Academy</span><span><b>topacademy.az</b> · {i}/{n}</span></div>'
def tips(L,s): return ''.join(f'<div class="ph"><p><i>{s+i}</i>{a}</p><small>{b}</small></div>' for i,(a,b) in enumerate(L))


def build(name,slides,st_en,st_az):
    d=f'{ROOT}/posts/2026-12-09/{name}'; os.makedirs(d,exist_ok=True); os.chdir(d); n=len(slides)
    open(f'{name}.html','w').write(HEAD+''.join(f'<section class="s">{BR}{b}{foot(i+1,n)}</section>' for i,b in enumerate(slides))+'</body></html>')
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg=b.new_page(viewport={"width":1080,"height":1350}); pg.goto(f"file://{d}/{name}.html"); pg.wait_for_timeout(700)
        for i,e in enumerate(pg.query_selector_all("section"),1): e.screenshot(path=f"{name}-{i}.png")
        pg2=b.new_page(viewport={"width":1080,"height":1920})
        pg2.set_content(f'''<html><body style="margin:0;width:1080px;height:1920px;background:#0b1b33;font-family:Inter;color:#fff;position:relative">
<div style="position:absolute;top:56px;left:96px;right:96px;display:flex;justify-content:space-between;align-items:center;font-size:26px">
<span style="display:flex;align-items:center;gap:14px;font-weight:800;letter-spacing:3px"><i style="display:inline-block;width:38px;height:38px;border-radius:9px;background:#f2b134;color:#0b1b33;font-style:normal;font-size:20px;text-align:center;line-height:38px;letter-spacing:0">TA</i>TOP ACADEMY</span>
<span style="border:2px solid #f2b134;color:#f2b134;padding:8px 20px;border-radius:30px;font-weight:700;background:#13294b">topacademy.az</span></div>
<div style="position:absolute;top:170px;width:100%;text-align:center"><div style="font-size:62px;font-weight:700">{st_en}</div>
<div style="font-size:42px;color:#8fb3d1;margin-top:18px;font-weight:500">{st_az}</div></div>
<img src="data:image/png;base64,{__import__('base64').b64encode(open(f'{d}/{name}-1.png','rb').read()).decode()}" style="position:absolute;left:100px;top:380px;width:880px;height:1100px">
<div style="position:absolute;top:1530px;width:100%;text-align:center"><div style="font-size:50px;font-weight:700;color:#f2b134">Enrolment open · Qeydiyyat açıqdır</div>
<div style="font-size:42px;margin-top:24px;font-weight:500">topacademy.az &nbsp;·&nbsp; +994 77 542 67 36</div>
<div style="font-size:30px;margin-top:40px;color:#8fb3d1"><b style="color:#fff">Anar Abbasov</b> · Lead Instructor, Top Academy</div></div></body></html>''')
        pg2.wait_for_timeout(500); pg2.screenshot(path=f"{name}-story.png")
        b.close()
    ims=[Image.open(f"{name}-{i}.png").convert("RGB") for i in range(1,n+1)]
    ims[0].save(f"{name}.pdf",save_all=True,append_images=ims[1:])
    w=Image.new('RGB',(1080*3,1350*2),'#000'); [w.paste(im,((i%3)*1080,(i//3)*1350)) for i,im in enumerate(ims)]
    st=Image.open(f"{name}-story.png").resize((759,1350)); w.paste(st,(2*1080+160,1350))
    w.resize((1620,1350)).save(f'{SCR}/{name}_check.png')
    os.remove(f'{name}.html')

