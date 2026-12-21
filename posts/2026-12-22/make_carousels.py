# 22 Dec 2026: Fundamentals (holiday cover plan) + English for SC (year-end report)
exec(open('/home/claude/topacademy-media/posts/2026-12-22/_base.py').read())
SRC='<p style="font-size:24px;color:#8fb3d1;margin-top:16px">'
def row(a,b,c,col): return f'<div class="ph" style="border-left-color:{col};margin-top:12px;padding:14px 26px"><p style="font-size:31px">{a} <span style="color:{col}">→ {b}</span></p><small style="font-size:25px">{c}</small></div>'
def bad(a,b): return f'<div class="ph" style="border-left-color:#e0565b;margin-top:14px"><p style="font-size:31px">❌ “{a}”<br>✅ “{b}”</p></div>'
cover=[
'''<div class="tag">Procurement Fundamentals</div><h1 style="font-size:96px">🚚 You’re on holiday. The truck arrives. Who signs?<span class="az">Siz tətildəsiniz. Yük gəldi. Kim qəbul edir?</span></h1>
<p class="lead">Your holiday cover plan, on one page.<span class="az">Tətil üçün əvəzetmə planı: bir səhifədə.</span></p><div class="swipe">Swipe →</div>''',
f'''<div class="tag">4 jobs that can’t wait · Gözləməyən 4 iş</div>{tips([
("Approving urgent orders","Who can say yes, and up to what amount? · Təcili sifarişi kim, hansı məbləğədək təsdiqləyir?"),
("Receiving deliveries","Who counts, checks and signs? · Yükü kim sayır, yoxlayır və imzalayır?"),
("Answering suppliers","Who replies when a delivery is late? · Çatdırılma gecikəndə kim cavab verir?"),
("Passing on invoices","Who sends them to finance on time? · Fakturaları maliyyəyə kim ötürür?")],1)}
{SRC}Azerbaijan’s New Year break: 31 December – 4 January · APA, 30 November 2026</p>''',
f'''<div class="tag">3 rules for safe cover · 3 qayda</div>{tips([
("Put it in writing","Name, task, spending limit, start and end date · Ad, iş, məbləğ limiti, başlama və bitmə tarixi"),
("Keep duties separate","One person should not order, receive and approve payment · Sifariş, qəbul və ödəniş təsdiqi bir nəfərdə olmasın"),
("Tell the people who need it","Suppliers, warehouse, finance, security desk · Təchizatçı, anbar, maliyyə və mühafizə bilsin")],1)}
<div class="note">⚠️ Never share your password “just for the holidays”. Ask IT to give your cover their own access.<span class="az">Şifrənizi heç kimlə bölüşməyin. Əvəz edən şəxsin öz girişi olsun.</span></div>''',
f'''<div class="tag">Your one-page plan · Bir səhifəlik plan</div>
{row('✍️ Urgent orders','Kamran, up to 2,000 AZN','Above that: call the head of department · Yuxarı məbləğ: şöbə müdiri','#f2b134')}
{row('📦 Deliveries','Aysel, 09:00–17:00','2 expected: 30 Dec and 5 Jan · 2 yük gözlənilir','#2bc4a0')}
{row('📞 Suppliers','Kamran','List of 5 key contacts with mobile numbers · 5 əsas əlaqə nömrəsi','#57c1ff')}
{row('🧾 Invoices','Nigar, finance','Match with the PO and the delivery note · Sifariş və qaimə ilə tutuşdurun','#8fb3d1')}
{row('🚨 Emergency','call me only if…','…production stops or goods are damaged · İstehsal dayansa və ya mal zədələnsə','#e0565b')}
{SRC}Illustrative example, invented names · Nümunə, adlar şərtidir</p>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>Procurement &amp; Supply Fundamentals<span class="az">Satınalma və Təchizatın Əsasları</span></h2>
<p class="lead" style="font-size:38px">Orders, deliveries, invoices, suppliers: the whole process, step by step.<span class="az">Sifariş, çatdırılma, faktura, təchizatçı: bütün proses, addım-addım.</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">For beginners · based on the book “Procurement and Supply in 20 Steps”<span class="az">Yeni başlayanlar üçün · “Satınalma və Təchizat 20 addımda” kitabı əsasında</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']
rep=[
'''<div class="tag">English for Supply Chain</div><h1 style="font-size:96px">📊 Your year-end report in 6 sentences<span class="az">İllik hesabatınız: 6 cümlədə</span></h1>
<p class="lead">Results, problems and your plan for 2027, in clear English.<span class="az">Nəticələr, problemlər və 2027 planı, aydın ingiliscə.</span></p><div class="swipe">Swipe →</div>''',
f'''<div class="tag">Start with results · Əvvəl nəticə</div>{tips([
("“In 2026, we saved 45,000 AZN, 6% of our total spend.”","2026-da 45 000 AZN, ümumi xərcin 6%-nə qənaət etdik."),
("“This was mainly because we combined orders with two suppliers.”","Əsas səbəb: sifarişləri iki təchizatçıda birləşdirdik."),
("“On-time delivery improved from 84% to 91%.”","Vaxtında çatdırılma 84%-dən 91%-ə yüksəldi.")],1)}
<div class="note">💡 Number first, reason second. Your manager may only read the first line.<span class="az">Əvvəl rəqəm, sonra səbəb. Rəhbər bəlkə yalnız ilk sətri oxuyacaq.</span></div>
{SRC}Illustrative figures · Rəqəmlər nümunədir</p>''',
f'''<div class="tag">Then problems and plan · Problem və plan</div>{tips([
("“Our biggest challenge was late deliveries in autumn.”","Ən böyük çətinliyimiz payızda gecikən çatdırılmalar oldu."),
("“To solve this, we approved a second supplier.”","Bunu həll etmək üçün ikinci təchizatçını təsdiqlədik."),
("“For 2027, I recommend booking freight earlier.”","2027 üçün daşımaları daha tez sifariş etməyi tövsiyə edirəm.")],4)}
<div class="note">🚢 Support it with a fact: “Shanghai–Rotterdam rates rose 15% in one week, to $4,869 per 40ft container.”<span class="az">Tövsiyənizi faktla əsaslandırın: bir həftədə +15%.</span></div>
{SRC}Source: Drewry WCI, week 51, via Shipping Telegraph, 18 December 2026</p>''',
f'''<div class="tag">3 mistakes · 3 səhv</div>{bad('We reached to our target.','We reached our target.')}{bad('Costs raised by 5%.','Costs rose by 5%.')}{bad('Thanks to the delay, we lost two days.','Because of the delay, we lost two days.')}
<div class="mail" style="font-size:26px"><div class="sub">Subject: Procurement summary 2026</div>Dear Mr Aliyev,<br><b>In 2026, we saved</b> 45,000 AZN, 6% of our total spend. <b>Our biggest challenge was</b> late deliveries in autumn. <b>To solve this,</b> we approved a second supplier.<br><b>For 2027, I recommend</b> booking freight earlier. Could we discuss this on Thursday?<br>Best regards,<br>Leyla</div>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>English for Supply Chain<span class="az">Təchizat Zənciri üçün İngilis Dili</span></h2>
<p class="lead" style="font-size:38px">Write reports, emails and recommendations your manager reads to the end.<span class="az">Rəhbərinizin sonadək oxuyacağı hesabat və məktublar yazın.</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">Groups of 5–10 · online and in-centre · certificate<span class="az">5–10 nəfərlik qruplar · onlayn və mərkəzdə · sertifikat</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']
build('holiday-cover-plan',cover,'Who signs while you’re away? 🚚','Tətildə yükü kim qəbul edir?')
build('year-end-report',rep,'Your year-end report 📊','İllik hesabat: 6 ingiliscə cümlə')
