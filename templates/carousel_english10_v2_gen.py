# English-10 carousel v2 (3 Dec 2026): slide 4 mistakes changed (old ones were used in the 1 Dec post), plus 9:16 story frames
import os, sys
from playwright.sync_api import sync_playwright
from PIL import Image
T='/home/claude/topacademy-media/templates/'
src=open(T+'carousel_4x5.html').read()
HEAD=src[:src.index('<section')].replace('</style>','''
.ph{background:#13294b;border-radius:16px;padding:18px 26px;margin-top:14px;border-left:8px solid #f2b134}
.ph p{font-size:33px;font-weight:700;line-height:1.2}.ph small{display:block;font-size:26px;color:#8fb3d1;margin-top:4px;font-weight:500}
.ph i{font-style:normal;color:#f2b134;font-weight:800;margin-right:10px}
.note{margin-top:26px;background:#2a1830;border-left:8px solid #e0565b;border-radius:14px;padding:22px 26px;font-size:31px;line-height:1.3;font-weight:600}
.note .az{display:block;font-size:26px;margin-top:6px;font-weight:500}
</style>''')
BR='<div class="brand"><span class="logo"><i>TA</i>TOP ACADEMY</span><span class="web">topacademy.az</span></div>'
def foot(i,n): return f'<div class="foot"><span><b>Anar Abbasov</b> · Lead Instructor, Top Academy</span><span><b>topacademy.az</b> · {i}/{n}</span></div>'
def phs(L,s): return ''.join(f'<div class="ph"><p><i>{s+i}</i>{a}</p><small>{b}</small></div>' for i,(a,b) in enumerate(L))
P1=[("Could you please send us your best quotation for…?","Ən yaxşı qiymət təklifinizi göndərə bilərsinizmi…?"),
("Please confirm the delivery date.","Zəhmət olmasa, çatdırılma tarixini təsdiqləyin."),
("What is the lead time for this order?","Bu sifariş üçün icra müddəti nə qədərdir?"),
("We would like to place an order for…","… üçün sifariş vermək istəyirik."),
("Please find the purchase order attached.","Satınalma sifarişi əlavə olunub.")]
P2=[("Is there any room for a discount?","Endirim imkanı varmı?"),
("Could you please expedite the shipment?","Göndərişi sürətləndirə bilərsinizmi?"),
("The invoice does not match the purchase order.","Faktura satınalma sifarişinə uyğun gəlmir."),
("Please share the tracking number.","Zəhmət olmasa, izləmə nömrəsini göndərin."),
("We look forward to a long-term partnership.","Uzunmüddətli əməkdaşlığa ümid edirik.")]
slides=[
'''<div class="tag">English for Supply Chain</div><h1 style="font-size:100px">10 English phrases every buyer needs<span class="az">Hər satınalmaçıya lazım olan 10 ingilis dili ifadəsi</span></h1>
<p class="lead">Copy, paste, sound professional. ✉️<span class="az">Kopyalayın, istifadə edin, peşəkar səslənin.</span></p><div class="swipe">Swipe →</div>''',
f'<div class="tag">Requests &amp; orders · Sorğular və sifarişlər</div>{phs(P1,1)}',
f'<div class="tag">Follow-up &amp; problems · İzləmə və problemlər</div>{phs(P2,6)}',
'''<div class="tag">Avoid these · Bunlardan qaçın</div>
<div class="note" style="margin-top:40px">❌ “We are waiting your answer.” → ✅ “We are waiting for your reply.”<span class="az">“Wait” sözündən sonra “for” lazımdır.</span></div>
<div class="note">❌ “Please send more informations.” → ✅ “Please send more information.”<span class="az">“Information” cəm formada işlənmir.</span></div>
<div class="note">❌ “Let’s discuss about the price.” → ✅ “Let’s discuss the price.”<span class="az">“Discuss” sözündən sonra “about” yazılmır.</span></div>
<p class="lead" style="font-size:34px">💾 Save this post for your next supplier email!<span class="az">Növbəti məktub üçün yadda saxlayın!</span></p>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>English for Supply Chain<span class="az">Təchizat Zənciri üçün İngilis Dili</span></h2>
<p class="lead" style="font-size:38px">✉️ Supplier emails · 🤝 Negotiations · 📞 Calls &amp; meetings<span class="az">Yazışmalar · Danışıqlar · Zənglər və görüşlər</span></p>
<p class="lead" style="font-size:36px;margin-top:30px">Groups of 5–10 · online or in-centre · certificate<span class="az">5–10 nəfərlik qruplar · onlayn və ya mərkəzdə · sertifikat</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']
def story(b,img,out,t1,t2):
    pg=b.new_page(viewport={"width":1080,"height":1920})
    open('/tmp/story.html','w').write(f'''<html><body style="margin:0;width:1080px;height:1920px;background:#0b1b33;font-family:Inter;color:#fff;position:relative">
<div style="position:absolute;top:150px;width:100%;text-align:center"><div style="font-size:64px;font-weight:700">{t1}</div>
<div style="font-size:42px;color:#8fb3d1;margin-top:18px;font-weight:500">{t2}</div></div>
<img src="file://{img}" style="position:absolute;left:100px;top:360px;width:880px;height:1100px">
<div style="position:absolute;top:1520px;width:100%;text-align:center"><div style="font-size:52px;font-weight:700;color:#f2b134">Enrolment open · Qeydiyyat açıqdır</div>
<div style="font-size:44px;margin-top:26px;font-weight:500">topacademy.az &nbsp;·&nbsp; +994 77 542 67 36</div></div></body></html>''')
    pg.goto('file:///tmp/story.html'); pg.wait_for_timeout(800); pg.screenshot(path=out)
os.chdir('/home/claude/topacademy-media/posts/2026-12-03/english-10'); name='english-10'; n=len(slides)
open('/tmp/e10.html','w').write(HEAD+''.join(f'<section class="s">{BR}{s}{foot(i+1,n)}</section>' for i,s in enumerate(slides))+'</body></html>')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=b.new_page(viewport={"width":1080,"height":1350}); pg.goto("file:///tmp/e10.html"); pg.wait_for_timeout(700)
    for i,e in enumerate(pg.query_selector_all("section"),1): e.screenshot(path=f"{name}-{i}.png")
    story(b,os.getcwd()+'/english-10-1.png','english-10-story.png','Save this for your emails 💾','Məktublarınız üçün yadda saxlayın')
    story(b,'/home/claude/topacademy-media/posts/2026-12-03/cips-l2/cips-l2-1.png','/home/claude/topacademy-media/posts/2026-12-03/cips-l2/cips-l2-story.png','Start CIPS in December 🎓','CIPS-ə dekabrda başlayın')
    b.close()
ims=[Image.open(f"{name}-{i}.png").convert("RGB") for i in range(1,n+1)]
ims[0].save(f"{name}.pdf",save_all=True,append_images=ims[1:])
w=Image.new('RGB',(1080*n,1350)); [w.paste(im,(i*1080,0)) for i,im in enumerate(ims)]
w.resize((432*n,540)).save('/tmp/claude-0/e10_strip.png')
