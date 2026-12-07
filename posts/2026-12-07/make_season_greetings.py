# English for SC carousel, 7 Dec 2026: season's greetings to suppliers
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
P=[("Thank you for your partnership and reliable deliveries this year.","Bu il etibarlı tərəfdaşlığınız və vaxtında çatdırılmalar üçün təşəkkür edirik."),
("We really appreciate your flexibility during the busy year-end period.","İlin sonundakı gərgin dövrdə göstərdiyiniz çevikliyi yüksək qiymətləndiririk."),
("We look forward to working with you in 2027.","2027-ci ildə sizinlə əməkdaşlığı davam etdirməyi səbirsizliklə gözləyirik."),
("Wishing you and your team a happy and successful New Year.","Sizə və komandanıza xoşbəxt və uğurlu Yeni il arzulayırıq."),
("Please note that our office will be closed from [date] to [date].","Nəzərinizə çatdırırıq ki, ofisimiz [tarix] – [tarix] bağlı olacaq.")]
X=[("Thanks for all!","Thank you for everything this year.","“all” deyil, “everything”"),
("Merry Christmas! (to every supplier)","Season's greetings! / Happy holidays!","Hər mədəniyyət üçün uyğundur"),
("We wait new cooperation.","We look forward to working with you.","“wait” yox, “look forward to”")]
xs=''.join(f'<div class="ph" style="border-left-color:#e0565b"><p style="color:#e0565b;font-size:32px">❌ {a}</p><p style="margin-top:8px">✅ {b}</p><small>{c}</small></div>' for a,b,c in X)
slides=[
'''<div class="tag">English for Supply Chain · December</div><h1 style="font-size:96px">Season's greetings to suppliers 🎄<span class="az">Təchizatçılara bayram təbriki</span></h1>
<p class="lead">5 professional phrases for your year-end email ✉️<span class="az">İlin sonu məktubu üçün 5 peşəkar ifadə</span></p><div class="swipe">Swipe →</div>''',
f'<div class="tag">01 · 5 phrases · 5 ifadə</div>{phs(P,1)}',
f'<div class="tag">02 · Avoid these · Bunlardan qaçın</div>{xs}<div class="note">💡 One short, personal email beats “Reply all” to 50 suppliers 😅<span class="az">50 təchizatçıya “Reply all” yox, qısa və şəxsi məktub yazın 😅</span></div>',
'''<div class="tag">03 · Copy this email · Kopyalayın</div>
<div class="mail"><div class="sub">Subject: Season's greetings and thank you</div>
Dear Mr Smith,<br><br><b>Thank you for your partnership</b> and reliable deliveries this year. We really appreciate your flexibility during the busy year-end period.<br><br><b>We look forward to working with you in 2027.</b><br><br><b>Wishing you and your team</b> a happy and successful New Year!<br><br>Best regards,<br>Aysel</div>
<div class="note">⏰ Send it mid-December, before your suppliers close for the holidays.<span class="az">Dekabrın ortasında, təchizatçılar bayram tətilinə çıxmazdan əvvəl göndərin.</span></div>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>English for Supply Chain<span class="az">Təchizat Zənciri üçün İngilis Dili</span></h2>
<p class="lead" style="font-size:38px">✉️ Supplier emails · 🤝 Negotiations · 📞 Calls &amp; meetings<span class="az">Yazışmalar · Danışıqlar · Zənglər və görüşlər</span></p>
<p class="lead" style="font-size:36px;margin-top:30px">Groups of 5–10 · online or in-centre · certificate<span class="az">5–10 nəfərlik qruplar · onlayn və ya mərkəzdə · sertifikat</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']
import os; os.chdir('/home/claude/topacademy-media/posts/2026-12-07/season-greetings'); name='season-greetings'; n=len(slides)
open(f'{name}.html','w').write(HEAD+''.join(f'<section class="s">{BR}{b}{foot(i+1,n)}</section>' for i,b in enumerate(slides))+'</body></html>')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=b.new_page(viewport={"width":1080,"height":1350}); pg.goto(f"file://{__import__('os').getcwd()}/{name}.html"); pg.wait_for_timeout(600)
    for i,e in enumerate(pg.query_selector_all("section"),1): e.screenshot(path=f"{name}-{i}.png")
    # story frame of slide 1
    pg2=b.new_page(viewport={"width":1080,"height":1920})
    pg2.set_content(f'''<html><body style="margin:0;width:1080px;height:1920px;background:#0b1b33;font-family:Inter;color:#fff;position:relative">
<div style="position:absolute;top:150px;width:100%;text-align:center"><div style="font-size:64px;font-weight:700">Season's greetings ✉️🎄</div>
<div style="font-size:42px;color:#8fb3d1;margin-top:18px;font-weight:500">Təchizatçılara bayram təbriki</div></div>
<img src="file://{__import__('os').getcwd()}/{name}-1.png" style="position:absolute;left:100px;top:360px;width:880px;height:1100px">
<div style="position:absolute;top:1520px;width:100%;text-align:center"><div style="font-size:52px;font-weight:700;color:#f2b134">Enrolment open · Qeydiyyat açıqdır</div>
<div style="font-size:44px;margin-top:26px;font-weight:500">topacademy.az &nbsp;·&nbsp; +994 77 542 67 36</div></div></body></html>''')
    pg2.wait_for_timeout(500); pg2.screenshot(path=f"{name}-story.png")
    b.close()
ims=[Image.open(f"{name}-{i}.png").convert("RGB") for i in range(1,n+1)]
ims[0].save(f"{name}.pdf",save_all=True,append_images=ims[1:])
w=Image.new('RGB',(1080*n,1350)); [w.paste(im,(i*1080,0)) for i,im in enumerate(ims)]
w.resize((432*n,540)).save('/tmp/claude-0/-home-claude-topacademy-media/08e81838-aa61-5c4a-adcb-9f61513a746c/scratchpad/greet_strip.png')
