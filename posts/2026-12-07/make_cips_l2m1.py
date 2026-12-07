# CIPS L2M1 carousel, rebuilt 7 Dec 2026 with a year-end slide 2 + 9:16 stories for it and for the Incoterms carousel
import os
from playwright.sync_api import sync_playwright
from PIL import Image
R='/home/claude/topacademy-media/'
src=open(R+'templates/carousel_4x5.html').read()
HEAD=src[:src.index('<section')].replace('</style>','''.mod{display:flex;gap:22px;align-items:center;background:#13294b;border-radius:16px;padding:20px 26px;margin-top:16px}
.mod b{font-size:34px;color:#0b1b33;background:#2bc4a0;border-radius:10px;padding:6px 14px;font-weight:800}
.mod span{font-size:34px;font-weight:700;line-height:1.15}.mod small{display:block;font-size:26px;color:#8fb3d1;font-weight:500}
.who{font-size:38px;line-height:1.3;margin-top:24px}.who .az{display:block;font-size:29px}
.note{margin-top:30px;background:#2a1830;border-left:8px solid #e0565b;border-radius:14px;padding:22px 26px;font-size:31px;line-height:1.3;font-weight:600}
.note .az{display:block;font-size:26px;margin-top:8px;font-weight:500}
.src{font-size:22px;color:#8fb3d1;margin-top:18px}
</style>''')
BR='<div class="brand"><span class="logo"><i>TA</i>TOP ACADEMY</span><span class="web">topacademy.az</span></div>'
def foot(i,n): return f'<div class="foot"><span><b>Anar Abbasov</b> · Lead Instructor, Top Academy</span><span><b>topacademy.az</b> · {i}/{n}</span></div>'
slides=[
'''<div class="tag">CIPS · Level 2 · L2M1</div><h1 style="font-size:100px">What you learn in your first CIPS module<span class="az">İlk CIPS modulunda nə öyrənirsiniz?</span></h1>
<p class="lead">Introducing Procurement and Supply (L2M1), starting in December.<span class="az">Satınalma və təchizata giriş (L2M1), dekabrda başlayır.</span></p><div class="swipe">Swipe →</div>''',
'''<div class="tag">01 · Why now · Niyə indi</div><h2>December shows who really knows procurement.<span class="az">Dekabr satınalmanı kimin həqiqətən bildiyini göstərir.</span></h2>
<div class="mod"><b>🧾</b><span>Close open POs and invoices<small>Açıq sifarişləri və fakturaları bağlamaq</small></span></div>
<div class="mod"><b>📑</b><span>Renew contracts before January price rises<small>Yanvar qiymət artımlarından əvvəl müqavilələri yeniləmək</small></span></div>
<div class="mod"><b>🚚</b><span>Plan around supplier and carrier holidays<small>Təchizatçı və daşıyıcı bayramlarını nəzərə alıb planlamaq</small></span></div>
<p class="who" style="color:#f2b134;font-weight:800">Processes, procedures and contracts = what L2M1 teaches.<span class="az">Proseslər, prosedurlar və müqavilələr: L2M1 məhz bunu öyrədir.</span></p>''',
'''<div class="tag">02 · What you learn · Nə öyrənirsiniz</div>
<div class="mod"><b>1</b><span>The roles and activities of procurement and supply<small>Satınalma və təchizatın əsas rolları və fəaliyyətləri</small></span></div>
<div class="mod"><b>2</b><span>Systems and procedures<small>Sistemlər və prosedurlar</small></span></div>
<div class="mod"><b>3</b><span>Processes and contracts<small>Proseslər və müqavilələr</small></span></div>
<div class="mod"><b>4</b><span>Key concepts and terminology<small>Əsas anlayışlar və terminologiya</small></span></div>
<p class="src" style="font-size:24px;margin-top:26px">Based on the official CIPS description of L2M1 · CIPS-in rəsmi modul təsvirinə əsasən</p>''',
'''<div class="tag">03 · How it works · Necə keçir</div><h2>Made for beginners<span class="az">Yeni başlayanlar üçün</span></h2>
<p class="who">🎯 For newcomers and anyone building procurement knowledge<span class="az">Sahəyə yeni gələnlər və biliyini artırmaq istəyənlər üçün</span></p>
<p class="who">📝 Exam: objective-response questions (multiple choice, drag and drop)<span class="az">İmtahan: test sualları (variant seçimi, sürüşdür-yerləşdir)</span></p>
<p class="who">🪜 The first module of the CIPS Level 2 Certificate<span class="az">CIPS 2-ci səviyyə sertifikatının ilk modulu</span></p>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>CIPS L2M1 at Top Academy<span class="az">Top Academy-də CIPS L2M1</span></h2>
<p class="lead">Small groups, practical classes, real supply chain experience.<span class="az">Kiçik qruplar, praktik dərslər, real təchizat zənciri təcrübəsi.</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>
<p style="font-size:26px;margin-top:10px;color:#8fb3d1">CIPS Approved Study Centre · Baku</p>''']
def story(b,img,out,t1,t2):
    pg=b.new_page(viewport={"width":1080,"height":1920})
    open('/tmp/claude-0/-home-claude-topacademy-media/08e81838-aa61-5c4a-adcb-9f61513a746c/scratchpad/story.html','w').write(f'''<html><body style="margin:0;width:1080px;height:1920px;background:#0b1b33;font-family:Inter;color:#fff;position:relative">
<div style="position:absolute;top:150px;width:100%;text-align:center"><div style="font-size:64px;font-weight:700">{t1}</div>
<div style="font-size:42px;color:#8fb3d1;margin-top:18px;font-weight:500">{t2}</div></div>
<img src="file://{img}" style="position:absolute;left:100px;top:360px;width:880px;height:1100px">
<div style="position:absolute;top:1520px;width:100%;text-align:center"><div style="font-size:52px;font-weight:700;color:#f2b134">Enrolment open · Qeydiyyat açıqdır</div>
<div style="font-size:44px;margin-top:26px;font-weight:500">topacademy.az &nbsp;·&nbsp; +994 77 542 67 36</div></div></body></html>''')
    pg.goto('file:///tmp/claude-0/-home-claude-topacademy-media/08e81838-aa61-5c4a-adcb-9f61513a746c/scratchpad/story.html'); pg.wait_for_timeout(800); pg.screenshot(path=out)
D=R+'posts/2026-12-07/'
os.chdir(D+'cips-l2m1'); name='cips-l2m1'; n=len(slides)
open('/tmp/l2m1.html','w').write(HEAD+''.join(f'<section class="s">{BR}{s}{foot(i+1,n)}</section>' for i,s in enumerate(slides))+'</body></html>')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=b.new_page(viewport={"width":1080,"height":1350}); pg.goto("file:///tmp/l2m1.html"); pg.wait_for_timeout(700)
    for i,e in enumerate(pg.query_selector_all("section"),1): e.screenshot(path=f"{name}-{i}.png")
    story(b,os.getcwd()+'/cips-l2m1-1.png','cips-l2m1-story.png','Your first CIPS module 🎓','İlk CIPS modulunuz')
    b.close()
ims=[Image.open(f"{name}-{i}.png").convert("RGB") for i in range(1,n+1)]
ims[0].save(f"{name}.pdf",save_all=True,append_images=ims[1:])
w=Image.new('RGB',(1080*n,1350)); [w.paste(im,(i*1080,0)) for i,im in enumerate(ims)]
os.makedirs('/tmp/claude-0/-home-claude-topacademy-media/08e81838-aa61-5c4a-adcb-9f61513a746c/scratchpad',exist_ok=True); w.resize((432*n,540)).save('/tmp/claude-0/-home-claude-topacademy-media/08e81838-aa61-5c4a-adcb-9f61513a746c/scratchpad/l2m1_strip.png')
