from playwright.sync_api import sync_playwright
from PIL import Image
src=open('/home/claude/topacademy-media/templates/carousel_4x5.html').read()
HEAD=src[:src.index('<section')].replace('</style>','''
.ph{background:#13294b;border-radius:16px;padding:20px 28px;margin-top:18px;border-left:8px solid #f2b134}
.ph p{font-size:34px;font-weight:700;line-height:1.22}.ph small{display:block;font-size:26px;color:#8fb3d1;margin-top:6px;font-weight:500}
.ph i{font-style:normal;color:#f2b134;font-weight:800;margin-right:12px}
.mail{background:#f4f7fb;color:#0b1b33;border-radius:18px;padding:30px 34px;margin-top:30px;font-size:29px;line-height:1.42}
.mail .sub{font-weight:800;border-bottom:2px solid #d5dde8;padding-bottom:12px;margin-bottom:14px}
.mail b{color:#1a7f6a}
.note{margin-top:26px;background:#13294b;border-left:8px solid #2bc4a0;border-radius:14px;padding:20px 26px;font-size:30px;line-height:1.3;font-weight:600}
.note .az{display:block;font-size:26px;margin-top:6px}
</style>''')
BR='<div class="brand"><span class="logo"><i>TA</i>TOP ACADEMY</span><span class="web">topacademy.az</span></div>'
def foot(i,n): return f'<div class="foot"><span><b>Anar Abbasov</b> · Lead Instructor, Top Academy</span><span><b>topacademy.az</b> · {i}/{n}</span></div>'
def phs(L,s): return ''.join(f'<div class="ph"><p><i>{s+i}</i>{a}</p><small>{b}</small></div>' for i,(a,b) in enumerate(L))
P1=[("Could you please share your holiday schedule?","Bayram iş qrafikinizi paylaşa bilərsinizmi?"),
("When is your last working day before the New Year holidays?","Yeni il bayramlarından əvvəl son iş gününüz hansıdır?"),
("What is the last order date for delivery before 31 December?","31 dekabradək çatdırılma üçün son sifariş tarixi nədir?"),
("When will you be back in the office in January?","Yanvarda nə vaxt işə qayıdırsınız?")]
P2=[("Please confirm that our order will be shipped <u>by</u> 20 December.","Sifarişimizin 20 dekabradək göndəriləcəyini təsdiqləyin."),
("Who can we contact in an emergency during the holidays?","Bayram günlərində təcili halda kimlə əlaqə saxlaya bilərik?"),
("Could you please send the invoice before the end of the year?","Fakturanı ilin sonunadək göndərə bilərsinizmi?"),
("Thank you for your support this year. Season's greetings!","Bu il göstərdiyiniz dəstəyə görə təşəkkür edirik. Bayramınız mübarək!")]
slides=[
'''<div class="tag">English for Supply Chain · December</div><h1 style="font-size:100px">Ask your suppliers before they close 🎄<span class="az">Təchizatçılar bağlanmazdan əvvəl soruşun</span></h1>
<p class="lead">8 English phrases for year-end supplier emails ✉️<span class="az">İlin sonu təchizatçılara məktub üçün 8 ifadə</span></p><div class="swipe">Swipe →</div>''',
f'<div class="tag">01 · Ask about the schedule · Qrafiki soruşun</div>{phs(P1,1)}',
f'<div class="tag">02 · Confirm &amp; close the year · Təsdiqləyin</div>{phs(P2,5)}',
'''<div class="tag">03 · Copy this email · Bu məktubu kopyalayın</div>
<div class="mail"><div class="sub">Subject: Holiday schedule and last order date</div>
Dear Supplier Team,<br><br>Could you please share your <b>holiday schedule</b> and the <b>last order date</b> for delivery before 31 December?<br><br>Please also confirm your <b>emergency contact</b> during the holidays.<br><br>Thank you for your support this year.<br>Best regards,</div>
<div class="note">⏰ Send it this week, not on 28 December 😅<span class="az">Bu həftə göndərin, 28 dekabrda yox 😅</span></div>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>English for Supply Chain<span class="az">Təchizat Zənciri üçün İngilis Dili</span></h2>
<p class="lead" style="font-size:38px">✉️ Supplier emails · 🤝 Negotiations · 📞 Calls &amp; meetings<span class="az">Yazışmalar · Danışıqlar · Zənglər və görüşlər</span></p>
<p class="lead" style="font-size:36px;margin-top:30px">Groups of 5–10 · online or in-centre · certificate<span class="az">5–10 nəfərlik qruplar · onlayn və ya mərkəzdə · sertifikat</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']
name='holiday-emails'; n=len(slides)
open(f'{name}.html','w').write(HEAD+''.join(f'<section class="s">{BR}{b}{foot(i+1,n)}</section>' for i,b in enumerate(slides))+'</body></html>')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=b.new_page(viewport={"width":1080,"height":1350}); pg.goto(f"file://{__import__('os').getcwd()}/{name}.html"); pg.wait_for_timeout(600)
    for i,e in enumerate(pg.query_selector_all("section"),1): e.screenshot(path=f"{name}-{i}.png")
    # story frame of slide 1
    pg2=b.new_page(viewport={"width":1080,"height":1920})
    pg2.set_content(f'''<html><body style="margin:0;width:1080px;height:1920px;background:#0b1b33;font-family:Inter;color:#fff;position:relative">
<div style="position:absolute;top:150px;width:100%;text-align:center"><div style="font-size:64px;font-weight:700">Year-end emails 🎄</div>
<div style="font-size:42px;color:#8fb3d1;margin-top:18px;font-weight:500">İlin sonu məktubları</div></div>
<img src="file://{__import__('os').getcwd()}/{name}-1.png" style="position:absolute;left:100px;top:360px;width:880px;height:1100px">
<div style="position:absolute;top:1520px;width:100%;text-align:center"><div style="font-size:52px;font-weight:700;color:#f2b134">Enrolment open · Qeydiyyat açıqdır</div>
<div style="font-size:44px;margin-top:26px;font-weight:500">topacademy.az &nbsp;·&nbsp; +994 77 542 67 36</div></div></body></html>''')
    pg2.wait_for_timeout(500); pg2.screenshot(path=f"{name}-story.png")
    b.close()
ims=[Image.open(f"{name}-{i}.png").convert("RGB") for i in range(1,n+1)]
ims[0].save(f"{name}.pdf",save_all=True,append_images=ims[1:])
w=Image.new('RGB',(1080*n,1350)); [w.paste(im,(i*1080,0)) for i,im in enumerate(ims)]
w.resize((540*n,675)).save('strip.png')
