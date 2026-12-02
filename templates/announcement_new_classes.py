import os
from playwright.sync_api import sync_playwright
D=os.getcwd()
CSS='''*{margin:0;padding:0;box-sizing:border-box}
body{font-family:Poppins,Inter,sans-serif;color:#fff}
.s{position:relative;overflow:hidden;background:linear-gradient(140deg,#081530 0%,#0b1f45 45%,#13398a 100%)}
.arc{position:absolute;border-radius:50%;border:120px solid rgba(43,110,200,.16)}
.ta{position:absolute;left:70px;top:60px;height:96px}
.web{position:absolute;right:70px;top:84px;border:2px solid #f2b134;color:#f2b134;padding:8px 22px;border-radius:30px;font-weight:600;font-size:24px;font-family:Inter}
h1{position:absolute;left:60px;font-weight:800;font-size:76px;line-height:1.12;letter-spacing:-.5px;text-transform:uppercase}
h1 .r{background:#e0393e;padding:0 16px;margin-right:14px}
.cips{position:absolute;left:44px;display:flex;align-items:center;gap:26px}
.cips img{height:118px}.cips div{border-left:3px solid #e0393e;padding-left:26px;font-size:29px;font-style:italic;line-height:1.35;font-weight:400}
.line{position:absolute;left:0;height:3px;background:#e0393e}
.name{position:absolute;left:66px;font-size:66px;font-weight:800;letter-spacing:1px}
ul{position:absolute;left:66px;list-style:none;font-size:27px;font-weight:500;line-height:1.38}
ul li{padding-left:22px;position:relative;margin-bottom:8px}ul li::before{content:"";position:absolute;left:0;top:16px;width:8px;height:8px;border-radius:50%;background:#e0393e}
.courses{position:absolute;left:60px;display:flex;flex-direction:column;gap:12px}
.c{display:flex;align-items:center;gap:16px;background:rgba(19,41,75,.85);border-left:6px solid #e0393e;border-radius:12px;padding:12px 22px;font-size:28px;font-weight:600}
.c i{font-style:normal;font-size:30px}
.bar{position:absolute;left:46px;background:#e0393e;border-radius:10px;padding:10px 26px;font-size:40px;font-weight:800;font-style:italic;white-space:nowrap}
.tagl{position:absolute;left:66px;border-left:4px solid #e0393e;padding-left:30px;font-size:38px;line-height:1.3;font-weight:400}
.photo{position:absolute;right:-40px;bottom:0}
.foot{position:absolute;left:0;right:0;bottom:0;background:rgba(5,14,32,.88);display:flex;justify-content:space-between;align-items:center;padding:0 60px;font-family:Inter;font-size:21px;color:#8fb3d1;white-space:nowrap}
.foot b{color:#fff}
'''
def page(W,H,body): return f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><section class="s" style="width:{W}px;height:{H}px">{body}</section></body></html>'
COURSES='''<div class="c"><i>🏅</i>CIPS Level 2 · L2M1</div>
<div class="c"><i>📘</i>Satınalma və Təchizatın Əsasları</div>
<div class="c"><i>💬</i>Təchizat Zənciri üçün İngilis Dili</div>'''
BUL='''<li>9 ildən artıq satınalma və təchizat sahəsində<br>təcrübəyə malik CIPS Associate Member</li>
<li>“20 addımda satınalma və təchizat”<br>kitabının müəllifi</li><li>Supply Chain Talks təliminin rəhbəri</li>'''
FOOT='''<span><b>Anar Abbasov</b> · Lead Instructor, Top Academy</span><span><b>topacademy.az</b> · WhatsApp <b>+994 77 542 67 36</b></span>'''
feed=page(1080,1350,f'''
<div class="arc" style="width:900px;height:900px;right:-420px;top:380px"></div><div class="arc" style="width:700px;height:700px;right:-460px;top:-260px;border-width:90px"></div>
<img class="ta" src="file://{D}/logo_ta.png"><div class="web">topacademy.az</div>
<h1 style="top:190px"><span class="r">DEKABR</span>QRUPLARINA<br>QEYDİYYAT BAŞLADI!</h1>
<div class="cips" style="top:400px"><img src="file://{D}/logo_cips.png"><div>Beynəlxalq akkreditasiyalı,<br>CIPS tərəfindən təsdiqlənmiş<br>tədris mərkəzi</div></div>
<div class="line" style="top:548px;width:720px"></div>
<img class="photo" src="file://{D}/anar_cut.png" style="height:780px;bottom:64px">
<div class="name" style="top:568px">ANAR ABBASOV</div>
<ul style="top:672px">{BUL}</ul>
<div class="courses" style="top:900px">{COURSES}</div>
<div class="bar" style="top:1172px">Başlama tarixi: Dekabr</div>
<div class="foot" style="height:64px;z-index:3">{FOOT}</div>''')
story=page(1080,1920,f'''
<div class="arc" style="width:1100px;height:1100px;right:-520px;top:700px"></div><div class="arc" style="width:800px;height:800px;right:-500px;top:-300px;border-width:100px"></div>
<img class="ta" src="file://{D}/logo_ta.png" style="top:110px"><div class="web" style="top:134px">topacademy.az</div>
<h1 style="top:270px;font-size:86px"><span class="r">DEKABR</span>QRUPLARINA<br>QEYDİYYAT BAŞLADI!</h1>
<div class="cips" style="top:520px"><img src="file://{D}/logo_cips.png"><div>Beynəlxalq akkreditasiyalı,<br>CIPS tərəfindən təsdiqlənmiş<br>tədris mərkəzi</div></div>
<div class="line" style="top:672px;width:760px"></div>
<img class="photo" src="file://{D}/anar_cut.png" style="height:880px;bottom:440px;right:-60px">
<div class="name" style="top:700px">ANAR ABBASOV</div>
<ul style="top:804px">{BUL}</ul>
<div class="courses" style="top:1040px">{COURSES}</div>
<div class="tagl" style="top:1290px">Sən də uğurlu<br>tələbələrimiz siyahısında ol!</div>
<div class="bar" style="top:1460px;left:60px;right:60px;text-align:center;font-size:38px">Başlama tarixi: Dekabr</div>
<div style="position:absolute;top:1600px;width:100%;text-align:center;font-size:44px;font-weight:700">topacademy.az · +994 77 542 67 36</div>
<div class="foot" style="height:80px;bottom:130px;background:none;justify-content:center;font-size:26px"><span><b>Anar Abbasov</b> · Lead Instructor, Top Academy</span></div>''')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
    for name,html,W,H in [('feed',feed,1080,1350),('story',story,1080,1920)]:
        open(f'{name}.html','w').write(html)
        pg=b.new_page(viewport={"width":W,"height":H}); pg.goto(f'file://{D}/{name}.html'); pg.wait_for_timeout(700)
        pg.screenshot(path=f'new-classes-{name}.png')
    b.close()
