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
P1=[("Just a quick follow-up on PO 4512, which was due on 1 December.","1 dekabrda çatmalı olan 4512 nömrəli sifarişlə bağlı kiçik xatırlatma."),
("Could you please give us an update on the current status?","Hazırkı vəziyyət barədə məlumat verə bilərsinizmi?"),
("Could you let us know the revised delivery date?","Yeni çatdırılma tarixini bildirə bilərsinizmi?")]
P2=[("This delay is affecting our production schedule.","Bu gecikmə istehsal qrafikimizə təsir edir."),
("We need the goods on site <u>by</u> 18 December at the latest.","Mallar ən gec 18 dekabradək bizdə olmalıdır."),
("If this is not possible, please let us know today so we can plan alternatives.","Mümkün deyilsə, alternativ planlaşdırmaq üçün bu gün bildirin.")]
DS=[("WHERE IS MY ORDER?!!","Could you please update us on the status of our order?"),
("You are always late!","This is the second delay this month. Can we discuss how to prevent it?"),
("Send it ASAP!!!","Please confirm the earliest possible delivery date.")]
def ds(L): return ''.join(f'<div class="ds"><div class="no">❌ {a}</div><div class="yes">✅ {b}</div></div>' for a,b in L)
HEAD=HEAD.replace('</style>','.ds{margin-top:26px}.ds .no{background:#3a1d2a;border-left:8px solid #e0565b;border-radius:14px 14px 0 0;padding:16px 24px;font-size:32px;font-weight:700;color:#ffb3b5}.ds .yes{background:#13294b;border-left:8px solid #2bc4a0;border-radius:0 0 14px 14px;padding:16px 24px;font-size:32px;font-weight:700;line-height:1.25}</style>')
slides=[
'''<div class="tag">English for Supply Chain · December</div><h1 style="font-size:96px">Your delivery is late. Now what? 🚚<span class="az">Çatdırılma gecikir. İndi nə edək?</span></h1>
<p class="lead">6 polite English phrases to chase a late delivery ✉️<span class="az">Gecikən sifarişi nəzakətlə izləmək üçün 6 ifadə</span></p><div class="swipe">Swipe →</div>''',
f'<div class="tag">01 · Friendly reminder · Nəzakətli xatırlatma</div>{phs(P1,1)}<div class="note">💡 Always quote the PO number and the original date.<span class="az">Həmişə PO nömrəsini və ilkin tarixi yazın.</span></div>',
f'<div class="tag">02 · Be firm, stay polite · Qətiyyətli, amma nəzakətli</div>{phs(P2,4)}',
f'<div class="tag">03 · Don\'t say ❌ · Say ✅</div>{ds(DS)}<div class="note">🎯 Firm on the date, soft on the tone.<span class="az">Tarixdə qətiyyətli, tonda yumşaq olun.</span></div>',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>English for Supply Chain<span class="az">Təchizat Zənciri üçün İngilis Dili</span></h2>
<p class="lead" style="font-size:38px">✉️ Supplier emails · 🤝 Negotiations · 📞 Calls &amp; meetings<span class="az">Yazışmalar · Danışıqlar · Zənglər və görüşlər</span></p>
<p class="lead" style="font-size:36px;margin-top:30px">Groups of 5–10 · online or in-centre · certificate<span class="az">5–10 nəfərlik qruplar · onlayn və ya mərkəzdə · sertifikat</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']
name='chasing-deliveries'; n=len(slides)
open(f'{name}.html','w').write(HEAD+''.join(f'<section class="s">{BR}{b}{foot(i+1,n)}</section>' for i,b in enumerate(slides))+'</body></html>')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=b.new_page(viewport={"width":1080,"height":1350}); pg.goto(f"file://{__import__('os').getcwd()}/{name}.html"); pg.wait_for_timeout(600)
    for i,e in enumerate(pg.query_selector_all("section"),1): e.screenshot(path=f"{name}-{i}.png")
    # story frame of slide 1
    pg2=b.new_page(viewport={"width":1080,"height":1920})
    pg2.set_content(f'''<html><body style="margin:0;width:1080px;height:1920px;background:#0b1b33;font-family:Inter;color:#fff;position:relative">
<div style="position:absolute;top:150px;width:100%;text-align:center"><div style="font-size:64px;font-weight:700">Late delivery? 🚚</div>
<div style="font-size:42px;color:#8fb3d1;margin-top:18px;font-weight:500">Gecikən çatdırılma?</div></div>
<img src="data:image/png;base64,{__import__('base64').b64encode(open(name+'-1.png','rb').read()).decode()}" style="position:absolute;left:100px;top:360px;width:880px;height:1100px">
<div style="position:absolute;top:1520px;width:100%;text-align:center"><div style="font-size:52px;font-weight:700;color:#f2b134">Enrolment open · Qeydiyyat açıqdır</div>
<div style="font-size:44px;margin-top:26px;font-weight:500">topacademy.az &nbsp;·&nbsp; +994 77 542 67 36</div></div></body></html>''')
    pg2.wait_for_timeout(500); pg2.screenshot(path=f"{name}-story.png")
    b.close()
ims=[Image.open(f"{name}-{i}.png").convert("RGB") for i in range(1,n+1)]
ims[0].save(f"{name}.pdf",save_all=True,append_images=ims[1:])
w=Image.new('RGB',(1080*n,1350)); [w.paste(im,(i*1080,0)) for i,im in enumerate(ims)]
w.resize((540*n,675)).save('strip.png')
