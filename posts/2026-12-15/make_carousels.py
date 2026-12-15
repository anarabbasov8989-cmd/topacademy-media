exec(open('/home/claude/topacademy-media/posts/2026-12-15/_base.py').read())
S="style='font-weight:500;font-size:30px'"
# ---------- Fundamentals: close the year clean (open POs and invoices) ----------
fund=[
'''<div class="tag">Procurement &amp; Supply Fundamentals</div><h1 style="font-size:104px">12 working days left in 2026. ⏳<br>Are your POs closed?<span class="az">2026-da 12 iş günü qalıb. Sifarişləriniz bağlanıb?</span></h1>
<p class="lead">A simple checklist for open orders and invoices.<span class="az">Açıq sifariş və fakturalar üçün sadə yoxlama siyahısı.</span></p><div class="swipe">Swipe →</div>''',
'''<div class="tag">Why now? · Niyə indi?</div>
<div class="calc"><p>📅 Last working day: Wed 30 December</p><small>Son iş günü: 30 dekabr, çərşənbə</small></div>
<div class="calc" style="border-top-color:#e0565b"><p>🎄 5 days off: 31 December – 4 January</p><small>5 qeyri-iş günü: 31 dekabr – 4 yanvar</small></div>
<div class="calc" style="border-top-color:#f2b134"><p>🔁 Back to work: Tue 5 January 2027</p><small>İşə qayıdış: 5 yanvar 2027, çərşənbə axşamı</small></div>
<div class="note">What you don’t close by 30 December will be waiting for you on 5 January.<span class="az">30 dekabra qədər bağlamadığınız hər şey 5 yanvarda sizi gözləyəcək.</span></div>
<p style="font-size:24px;color:#8fb3d1;margin-top:18px">Azerbaijan, 5-day working week. Holiday dates: APA, 30 Nov 2026</p>''',
f'''<div class="tag">Pull 3 lists · 3 siyahı çıxarın</div>{tips([
(f"Ordered, not received 📦<br><span {S}>Is it still coming? Ask the supplier for a date in writing.</span>","Sifariş verilib, mal gəlməyib: yazılı tarix istəyin"),
(f"Received, not invoiced 🧾<br><span {S}>Ask for the invoice now, and tell Finance what has arrived.</span>","Mal gəlib, faktura yoxdur: fakturanı istəyin, Maliyyəyə məlumat verin"),
(f"Invoiced, not matched ⚠️<br><span {S}>Quantity or price is different? Solve it before the holidays.</span>","Faktura uyğun gəlmir: say və ya qiymət fərqini bayramdan əvvəl həll edin")],1)}
<div class="note">💡 Start with the oldest and the most expensive lines.<span class="az">Ən köhnə və ən bahalı sətirlərdən başlayın.</span></div>''',
f'''<div class="tag">Every open PO: decide · Qərar verin</div>
<div class="ph" style="border-left-color:#2bc4a0"><p>✅ KEEP<br><span {S}>Still needed. Confirm the new delivery date and the price.</span></p><small>Saxla: hələ lazımdır. Yeni tarixi və qiyməti təsdiqləyin</small></div>
<div class="ph"><p>✂️ CLOSE<br><span {S}>98 of 100 arrived and you don’t need the last 2? Close the rest.</span></p><small>Bağla: 100-dən 98-i gəlib, qalan 2-si lazım deyil? Qalığı bağlayın</small></div>
<div class="ph" style="border-left-color:#e0565b"><p>❌ CANCEL<br><span {S}>No longer needed. Check the contract, then cancel in writing.</span></p><small>Ləğv et: artıq lazım deyil. Müqaviləni yoxlayın, yazılı ləğv edin</small></div>
<div class="note">📦 Goods received by 31 December are usually a 2026 cost, even if the invoice comes in January. Tell Finance.<span class="az">31 dekabra qədər qəbul edilən mal, faktura yanvarda gəlsə də, adətən 2026-nın xərcidir. Maliyyəyə bildirin.</span></div>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>Procurement &amp; Supply Fundamentals<span class="az">Satınalma və Təchizatın Əsasları</span></h2>
<p class="lead" style="font-size:38px">From the first order to the last invoice, step by step. Based on my book “Procurement and Supply in 20 Steps”.<span class="az">İlk sifarişdən son fakturaya qədər, addım-addım. “Satınalma və Təchizat 20 addımda” kitabıma əsaslanır.</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">For beginners · no experience needed<span class="az">Yeni başlayanlar üçün · təcrübə tələb olunmur</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']

# ---------- CIPS: year-end spend analysis ----------
def row(n,az,amt,pc,sup,col):
    return f'''<div style="margin-top:20px"><div style="display:flex;justify-content:space-between;align-items:baseline;font-size:32px;font-weight:700"><span>{n} <span style="color:#8fb3d1;font-weight:500;font-size:26px">· {az}</span></span><span>{amt} AZN</span></div>
<div style="display:flex;align-items:center;gap:18px;margin-top:8px"><div style="height:30px;border-radius:6px;background:{col};width:{pc*11}px"></div><span style="font-size:26px;color:#8fb3d1">{pc}% · {sup}</span></div></div>'''
cips=[
'''<div class="tag">CIPS · Spend analysis</div><h1 style="font-size:112px">Where did the money go in 2026? 💸<span class="az">2026-da pul hara getdi?</span></h1>
<p class="lead">Before you plan the 2027 budget, analyse 2026. Spend analysis in 5 steps.<span class="az">2027 büdcəsini planlamazdan əvvəl 2026-nı təhlil edin. 5 addımda xərc təhlili.</span></p><div class="swipe">Swipe →</div>''',
'''<div class="tag">Why it matters · Niyə vacibdir?</div>
<div class="calc" style="border-top-color:#f2b134;padding:36px 34px"><p style="font-size:42px;line-height:1.3;font-weight:700">“[AI] has actually liberated the procurement profession from doing processing to adding value at the enterprise level.”</p>
<small style="font-size:28px;margin-top:20px"><b style="color:#fff">Ben Farrell</b>, global chief executive of CIPS<br>CIPS Caribbean Conference, December 2026</small></div>
<p class="az" style="font-size:31px;line-height:1.35;margin-top:24px">Sİ satınalma peşəsini rutin əməliyyatlardan azad edib, onu şirkət səviyyəsində dəyər yaratmağa yönəldib.</p>
<div class="note">📊 Adding value starts with one question: what do we buy, from whom, and for how much?<span class="az">Dəyər yaratmaq bir sualdan başlayır: nə alırıq, kimdən və neçəyə?</span></div>
<p style="font-size:24px;color:#8fb3d1;margin-top:18px">Source: Jamaica Observer, 9 Dec 2026</p>''',
f'''<div class="tag">5 steps · 5 addım</div>{tips([
(f"Collect<br><span {S}>All 2026 invoices and POs in one file.</span>","Toplayın: bütün faktura və sifarişlər bir faylda"),
(f"Clean<br><span {S}>“ABC LLC” and “A.B.C.” are one supplier, not two.</span>","Təmizləyin: eyni təchizatçının təkrar adlarını birləşdirin"),
(f"Categorise<br><span {S}>Packaging, transport, cleaning, IT…</span>","Kateqoriyalara bölün: qablaşdırma, daşıma, təmizlik, İT"),
(f"Analyse<br><span {S}>Biggest categories, number of suppliers, spend without a contract.</span>","Təhlil edin: ən böyük kateqoriyalar, təchizatçı sayı, müqaviləsiz xərc"),
(f"Act<br><span {S}>Choose 2 or 3 projects for 2027.</span>","Hərəkət edin: 2027 üçün 2–3 layihə seçin")],1)}''',
f'''<div class="tag">Example: 1,000,000 AZN · Nümunə</div>
{row('Packaging','Qablaşdırma','450,000',45,'9 suppliers','#f2b134')}
{row('Transport','Daşıma','300,000',30,'2 suppliers','#2bc4a0')}
{row('Cleaning','Təmizlik','150,000',15,'1 supplier, no contract','#e0565b')}
{row('Everything else','Digər','100,000',10,'40 suppliers','#8fb3d1')}
<div class="note" style="border-left-color:#f2b134"><b>What would you do in 2027?</b><br>📦 9 packaging suppliers → compare and consolidate<br>🧽 Cleaning without a contract → run a tender<br>🧾 40 small suppliers → fewer, bigger orders<span class="az">Qablaşdırma: təchizatçıları müqayisə edib azaldın · Təmizlik: tender keçirin · 40 kiçik təchizatçı: daha az, daha böyük sifarişlər</span></div>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>CIPS Level 2<span class="az">CIPS 2-ci səviyyə</span></h2>
<p class="lead" style="font-size:38px">Learn how professional buyers think: needs, suppliers, costs and value.<span class="az">Peşəkar satınalmaçılar kimi düşünməyi öyrənin: ehtiyac, təchizatçı, xərc və dəyər.</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">Top Academy · CIPS Approved Study Centre, Baku<span class="az">Top Academy · CIPS tərəfindən təsdiq edilmiş tədris mərkəzi, Bakı</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']

build('close-the-year',fund,'12 working days left in 2026 ⏳','Sifariş və fakturalarınız bağlanıb?')
build('spend-analysis',cips,'Where did the money go? 💸','5 addımda xərc təhlili')
