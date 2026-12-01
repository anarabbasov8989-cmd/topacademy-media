import re
from playwright.sync_api import sync_playwright
from PIL import Image
src=open('/home/claude/day1/slides.html').read()
HEAD=src[:src.index('<section')].replace('</style>','''.mod{display:flex;gap:22px;align-items:center;background:#13294b;border-radius:16px;padding:18px 26px;margin-top:14px}
.mod b{font-size:30px;color:#0b1b33;background:#2bc4a0;border-radius:10px;padding:6px 12px;font-weight:800}
.mod span{font-size:33px;font-weight:700;line-height:1.15}.mod small{display:block;font-size:25px;color:#8fb3d1;font-weight:500}
.ph{background:#13294b;border-radius:16px;padding:18px 26px;margin-top:14px;border-left:8px solid #f2b134}
.ph p{font-size:33px;font-weight:700;line-height:1.2}.ph small{display:block;font-size:26px;color:#8fb3d1;margin-top:4px;font-weight:500}
.ph i{font-style:normal;color:#f2b134;font-weight:800;margin-right:10px}
.who{font-size:40px;line-height:1.35;margin-top:22px}.who .az{display:block;font-size:30px}
.bar{display:flex;margin-top:40px;border-radius:16px;overflow:hidden;font-size:26px;font-weight:800;text-align:center}
.bar div{padding:22px 6px}
.big3{font-size:64px;font-weight:800;line-height:1.05;margin-top:24px}
.note{margin-top:30px;background:#2a1830;border-left:8px solid #e0565b;border-radius:14px;padding:22px 26px;font-size:30px;line-height:1.3}
.note .az{display:block;font-size:26px;margin-top:6px}
</style>''')
BR='<div class="brand"><span class="logo"><i>TA</i>TOP ACADEMY</span><span class="web">topacademy.az</span></div>'
def foot(i,n): return f'<div class="foot"><span><b>Anar Abbasov</b> · Lead Instructor, Top Academy</span><span><b>topacademy.az</b> · {i}/{n}</span></div>'
def build(name,slides):
    n=len(slides)
    h=HEAD+''.join(f'<section class="s">{BR}{b}{foot(i+1,n)}</section>' for i,b in enumerate(slides))+'</body></html>'
    open(f'{name}.html','w').write(h)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg=b.new_page(viewport={"width":1080,"height":1350}); pg.goto(f"file:///home/claude/edu/{name}.html"); pg.wait_for_timeout(500)
        for i,e in enumerate(pg.query_selector_all("section"),1): e.screenshot(path=f"{name}-{i}.png")
        b.close()
    ims=[Image.open(f"{name}-{i}.png").convert("RGB") for i in range(1,n+1)]
    ims[0].save(f"{name}.pdf",save_all=True,append_images=ims[1:])
    w=Image.new('RGB',(1080*n,1350)); [w.paste(im,(i*1080,0)) for i,im in enumerate(ims)]
    w.resize((360*n,450)).save(f'/tmp/{name}_strip.png')
CTA=lambda title,az: f'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>{title}<span class="az">{az}</span></h2>
<p class="lead">Small groups, practical classes, real supply chain experience.<span class="az">Kiçik qruplar, praktik dərslər, real təchizat zənciri təcrübəsi.</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>
<p style="font-size:26px;margin-top:10px;color:#8fb3d1">CIPS Approved Study Centre · Baku</p>'''
# 1 CIPS Level 2
build('cips-l2',[
'''<div class="tag">CIPS · Level 2</div><h1>CIPS Level 2<br>explained in<br>5 slides<span class="az">CIPS 2-ci səviyyə 5 slaydda</span></h1>
<p class="lead">Your first step into a recognised procurement career.<span class="az">Tanınan satınalma karyerasına ilk addımınız.</span></p><div class="swipe">Swipe →</div>''',
'''<div class="tag">01 · Who is it for? · Kimin üçündür?</div><h2>Entry level.<br>No experience needed.<span class="az">Başlanğıc səviyyə. Təcrübə tələb olunmur.</span></h2>
<p class="who">🎓 Students and graduates<span class="az">Tələbələr və məzunlar</span></p>
<p class="who">🛒 Purchasing &amp; admin assistants<span class="az">Satınalma və inzibati köməkçilər</span></p>
<p class="who">📦 Stock controllers, logistics staff<span class="az">Anbar və logistika əməkdaşları</span></p>
<p class="who">🔄 Career changers into procurement<span class="az">Satınalmaya keçmək istəyənlər</span></p>''',
'''<div class="tag">02 · 5 core modules · 5 əsas modul</div>
<div class="mod"><b>L2M1</b><span>Introducing Procurement and Supply<small>Satınalma və təchizata giriş</small></span></div>
<div class="mod"><b>L2M2</b><span>Procurement and Supply Operations<small>Satınalma və təchizat əməliyyatları</small></span></div>
<div class="mod"><b>L2M3</b><span>Stakeholder Relationships<small>Maraqlı tərəflərlə münasibətlər</small></span></div>
<div class="mod"><b>L2M4</b><span>Systems Technology<small>Sistem texnologiyaları</small></span></div>
<div class="mod"><b>L2M5</b><span>Inventory, Logistics and Expediting<small>Ehtiyatlar, logistika və sifarişlərin izlənməsi</small></span></div>''',
'''<div class="tag">03 · What you get · Nə qazanırsınız</div><h2>Certificate in Procurement and Supply Operations<span class="az">Satınalma və Təchizat Əməliyyatları üzrə Sertifikat</span></h2>
<p class="who">🏅 18 credits, internationally regulated qualification<span class="az">18 kredit, beynəlxalq tənzimlənən sertifikat</span></p>
<p class="who">🪜 The first step on the path to MCIPS<span class="az">MCIPS yolunda ilk addım</span></p>
<p class="who">💼 Practical skills you use from day one<span class="az">İlk gündən işə yarayan praktik bacarıqlar</span></p>''',
CTA('CIPS Level 2: module L2M1 starts in December','CIPS 2-ci səviyyə: L2M1 modulu dekabrda başlayır')])
# 2 Incoterms
build('incoterms',[
'''<div class="tag">Incoterms® 2020 · Made simple</div><h1 style="font-size:104px">EXW vs FOB<br>vs DDP<span class="az">Kim ödəyir? Risk kimdədir?</span></h1>
<p class="lead">Who pays? Who carries the risk? 3 terms every buyer must know.<span class="az">Hər satınalmaçının bilməli olduğu 3 termin.</span></p><div class="swipe">Swipe →</div>''',
'''<div class="tag">01 · EXW · Ex Works</div><h2>Buyer does (almost) everything<span class="az">Alıcı (demək olar ki) hər şeyi edir</span></h2>
<p class="who">🏭 Seller makes goods available at its own premises<span class="az">Satıcı malı öz ərazisində hazır saxlayır</span></p>
<p class="who">🚚 Buyer arranges loading, export, transport and import<span class="az">Yükləmə, ixrac, daşınma və idxal alıcının üzərindədir</span></p>
<p class="who">⚠️ Risk passes to the buyer at the seller's door<span class="az">Risk satıcının qapısında alıcıya keçir</span></p>''',
'''<div class="tag">02 · FOB · Free On Board</div><h2>Seller loads it on the ship<span class="az">Satıcı malı gəmiyə yükləyir</span></h2>
<p class="who">🚢 Sea and inland waterway transport only<span class="az">Yalnız dəniz və daxili su nəqliyyatı üçün</span></p>
<p class="who">📑 Seller clears export and loads at the named port<span class="az">Satıcı ixrac rəsmiləşdirməsini edir və adı çəkilən limanda yükləyir</span></p>
<p class="who">⚠️ Risk passes once goods are on board the vessel<span class="az">Risk mal gəmiyə yükləndikdə alıcıya keçir</span></p>''',
'''<div class="tag">03 · DDP · Delivered Duty Paid</div><h2>Seller does everything<span class="az">Satıcı hər şeyi edir</span></h2>
<p class="who">🏠 Delivery to the buyer's named place<span class="az">Alıcının göstərdiyi yerə çatdırılma</span></p>
<p class="who">💰 Seller pays transport, import duties and clearance<span class="az">Daşınma, idxal rüsumları və gömrük satıcının üzərindədir</span></p>
<p class="who">⚠️ Maximum responsibility for the seller<span class="az">Satıcı üçün maksimum məsuliyyət</span></p>
<div class="bar"><div style="flex:1;background:#2bc4a0;color:#0b1b33">EXW<br>Buyer ⬆</div><div style="flex:1;background:#f2b134;color:#0b1b33">FOB<br>Shared</div><div style="flex:1;background:#e0565b">DDP<br>Seller ⬆</div></div>''',
'''<div class="tag">Pro tip · Peşəkar məsləhət</div><h2>Always write the place and the version<span class="az">Həmişə yeri və versiyanı yazın</span></h2>
<p class="big3">✅ “FOB Poti Incoterms® 2020”</p><p class="big3" style="color:#e0565b;font-size:52px">❌ “FOB”</p>
<div class="note">Incoterms® 2020 are still the rules in force. ICC has started work towards Incoterms 2030.<span class="az">Hazırda Incoterms® 2020 qüvvədədir. ICC Incoterms 2030 üzərində işə başlayıb.</span></div>
<p style="font-size:28px;margin-top:24px;color:#8fb3d1">Learn it properly → CIPS &amp; Procurement Fundamentals · topacademy.az</p>'''])
# 3 English phrases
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
def phs(L,start): return ''.join(f'<div class="ph"><p><i>{start+i}</i>{a}</p><small>{b}</small></div>' for i,(a,b) in enumerate(L))
build('english-10',[
'''<div class="tag">English for Supply Chain</div><h1 style="font-size:100px">10 English phrases every buyer needs<span class="az">Hər satınalmaçıya lazım olan 10 ingilis dili ifadəsi</span></h1>
<p class="lead">Copy, paste, sound professional. ✉️<span class="az">Kopyalayın, istifadə edin, peşəkar səslənin.</span></p><div class="swipe">Swipe →</div>''',
f'<div class="tag">Requests &amp; orders · Sorğular və sifarişlər</div>{phs(P1,1)}',
f'<div class="tag">Follow-up &amp; problems · İzləmə və problemlər</div>{phs(P2,6)}',
'''<div class="tag">Avoid these · Bunlardan qaçın</div>
<div class="note" style="margin-top:40px">❌ “Please revert to me.” → ✅ “Please reply.”<span class="az">“Revert” geri qayıtmaq deməkdir, cavab vermək yox.</span></div>
<div class="note">❌ “Deliver until Monday.” → ✅ “Deliver by Monday.”<span class="az">Son tarix üçün “by” işlədin.</span></div>
<div class="note">❌ “Make us a discount.” → ✅ “Give / offer us a discount.”<span class="az">Endirim “give / offer” olunur.</span></div>
<p class="lead" style="font-size:34px">💾 Save this post for your next supplier email!<span class="az">Növbəti məktub üçün yadda saxlayın!</span></p>''',
CTA('English for Supply Chain','Təchizat Zənciri üçün İngilis Dili')])
