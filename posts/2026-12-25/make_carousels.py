# 25 Dec 2026: Fundamentals (first PO of 2027: 5 checks) + CIPS (total cost of ownership)
exec(open('/home/claude/topacademy-media/posts/2026-12-25/_base.py').read())
SRC='<p style="font-size:24px;color:#8fb3d1;margin-top:16px">'
TB='<table style="width:100%;border-collapse:collapse;margin-top:22px;font-size:29px">'
def row(a,b,c,bold=False,col='#fff'):
    w='800' if bold else '500'
    return f'<tr style="border-bottom:2px solid #1f3a63"><td style="padding:11px 8px;font-weight:{w};color:{col}">{a}</td><td style="padding:11px 8px;text-align:right;font-weight:{w};color:{col}">{b}</td><td style="padding:11px 8px;text-align:right;font-weight:{w};color:{col}">{c}</td></tr>'

# ---------- Fundamentals: first PO of 2027 ----------
firstpo=[
'''<div class="tag">Procurement &amp; Supply Fundamentals</div><h1 style="font-size:92px">📨 Your first PO of 2027: 5 checks before you press “Send”<span class="az">2027-nin ilk sifarişi: “Göndər”dən əvvəl 5 yoxlama</span></h1>
<p class="lead">New year, new prices, new budgets. Old mistakes? No, thank you.<span class="az">Yeni il, yeni qiymətlər, yeni büdcə. Köhnə səhvlər? Yox, sağ olun.</span></p><div class="swipe">Swipe →</div>''',
f'''<div class="tag">Checks 1–3 · Yoxlama 1–3</div>{tips([
("💰 Price: is it the 2027 price?","Many prices change on 1 January. Match the PO to the new quote or contract · PO-dakı qiymət yeni qiymətlə eynidirmi?"),
("🏦 Supplier details: still the same?","New bank account by email? Call the supplier on a number you already know before you change it · Bank rekvizitləri dəyişib? Əvvəlcə zəng edin"),
("⏱️ Lead time: what is it in January?","Asian factories close for Lunar New Year (6 Feb 2027). Ask for the real dispatch date · Yanvarda real çatdırılma müddətini soruşun")],1)}
<div class="note">🚢 Carriers have announced January price increases on Far East–Europe routes (e.g. Maersk, from 4 January). Check who pays freight.<span class="az">Daşıyıcılar yanvar üçün yük qiymətlərini artırır. Yükü kim ödəyir, yoxlayın.</span></div>
{SRC}Sources: C.H. Robinson, 3 Dec 2026; ShipUniverse (Drewry WCI), 10 Dec 2026</p>''',
f'''<div class="tag">Checks 4–5 · Yoxlama 4–5</div>{tips([
("📦 Quantity: based on today’s stock?","Use the year-end stock count, not last month’s number · Keçən ayın yox, il sonu sayımının rəqəmi"),
("✅ Approval: the 2027 budget and the right person","New budget code, new limits. A PO without approval is a problem in March · Yeni büdcə kodu, düzgün təsdiq")],4)}
<div class="note">💡 Why it matters: a wrong price or quantity on the PO means the invoice will not match. Then payment stops and the supplier calls you.<span class="az">PO-da səhv qiymət = faktura uyğun gəlmir = ödəniş dayanır.</span></div>''',
f'''<div class="tag">Example · Nümunə</div><h2 style="font-size:64px">PO 2027-0001: packaging boxes<span class="az">PO 2027-0001: qablaşdırma qutuları</span></h2>
<div class="mail" style="font-size:29px">
❌ Price: <b style="color:#c0392b">2.40 AZN</b> (from the 2026 price list) → ✅ <b>2.55 AZN</b> (2027 quote)<br>
✅ Bank details: checked by phone, 4 January<br>
❌ Delivery: “10 January” → ✅ <b>“dispatch 12 Jan, arrive 15 Jan”</b>, confirmed in writing<br>
❌ Quantity: 5,000 (last order) → ✅ <b>3,200</b> (after stock count)<br>
✅ Approved: 2027 budget code, by the right manager</div>
<div class="note">3 errors found in 5 minutes. 5 minutes now saves 5 emails later. ⏱️<span class="az">5 dəqiqəlik yoxlama 5 e-məktubun qarşısını alır.</span></div>
{SRC}Illustrative example · Nümunədir</p>''',
'''<div class="tag">Enrolment open · Qeydiyyat açıqdır</div>
<h2>Procurement &amp; Supply Fundamentals<span class="az">Satınalma və Təchizatın Əsasları</span></h2>
<p class="lead" style="font-size:38px">For beginners: from the first request to the paid invoice, step by step.<span class="az">Yeni başlayanlar üçün: sorğudan ödənişə qədər, addım-addım.</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">Based on the book “Procurement and Supply in 20 Steps”<span class="az">“Satınalma və Təchizat 20 addımda” kitabı əsasında</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']

# ---------- CIPS: total cost of ownership ----------
A=[40000,3000,15000,12000,6000,-4000]; B=[48000,0,10000,6000,2000,-8000]
assert sum(A)==72000 and sum(B)==58000
f=lambda x:f'{x:,}'.replace('-','−')
tco=[
'''<div class="tag">CIPS · Total cost of ownership</div><h1 style="font-size:96px">🧊 The cheapest offer won. Then it cost more.<span class="az">Ən ucuz təklif qalib gəldi. Sonra daha baha başa gəldi.</span></h1>
<p class="lead">The price is only the tip of the iceberg. Here is how to see the rest.<span class="az">Qiymət aysberqin yalnız görünən hissəsidir.</span></p><div class="swipe">Swipe →</div>''',
f'''<div class="tag">What is TCO? · TCO nədir?</div><h2 style="font-size:60px">Total cost of ownership = every cost, from buying to disposal<span class="az">Alışdan utilizasiyaya qədər bütün xərclər</span></h2>{tips([
("Buy: the price","The number on the quote · Təklifdəki qiymət"),
("Get it here: freight, duty, insurance, installation","Who pays? Check the Incoterm · Daşınma, gömrük, sığorta, quraşdırma"),
("Use it: energy, spare parts, maintenance, training, downtime","Often the biggest part · Çox vaxt ən böyük hissə"),
("End: disposal or resale value","What is it worth after 5 years? · 5 ildən sonra dəyəri")],1)}''',
f'''<div class="tag">Packing machine, 5 years · Nümunə</div>{TB}
{row('AZN','Offer A','Offer B',True,'#f2b134')}
{row('Price',f(A[0]),f(B[0]))}{row('Delivery + installation',f(A[1])+' (EXW)',f(B[1])+' (included)')}
{row('Energy + consumables',f(A[2]),f(B[2]))}{row('Maintenance + spare parts',f(A[3]),f(B[3]))}
{row('Downtime (lost production)',f(A[4]),f(B[4]))}{row('Resale value after 5 years',f(A[5]),f(B[5]))}
{row('TOTAL COST OF OWNERSHIP',f(sum(A)),f(sum(B)),True,'#2bc4a0')}</table>
<div class="note">Offer B is 8,000 AZN more expensive to buy, but 14,000 AZN cheaper to own. 🏆<span class="az">B təklifi 8 000 AZN bahadır, amma 5 ildə 14 000 AZN qənaət edir.</span></div>
{SRC}Illustrative figures · Nümunə rəqəmlərdir</p>''',
f'''<div class="tag">TCO in 5 steps · 5 addım</div>{tips([
("List every cost stage","Buy, get, use, end · Bütün mərhələləri yazın"),
("Compare on the same delivery terms","EXW vs DAP is not a fair fight · Eyni Incoterms ilə müqayisə edin"),
("Use the same period for every offer","e.g. 5 years for all · Hamısı üçün eyni müddət"),
("Ask suppliers for the missing numbers","Energy use, service price, spare parts · Rəqəmləri istəyin"),
("Decide on total cost AND risk","Not on price alone · Yalnız qiymətə görə yox")],1)}
<div class="note">🚢 Freight is part of TCO: Drewry’s index rose 6% to $4,609/40ft on 17 Dec, the highest since July.<span class="az">Yük haqqı da TCO-nun hissəsidir.</span></div>
{SRC}Source: Drewry World Container Index, via Container News, 17 Dec 2026</p>''',
'''<div class="tag">Starts in January · Yanvarda başlayır</div>
<h2>CIPS Level 2, 3 and 4<span class="az">CIPS 2, 3 və 4-cü səviyyələr</span></h2>
<p class="lead" style="font-size:38px">Learn to compare offers, costs and risks like a procurement professional.<span class="az">Təklifləri, xərcləri və riskləri peşəkar kimi müqayisə etməyi öyrənin.</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">Top Academy, a CIPS Approved Study Centre in Baku · online classes available<span class="az">CIPS tərəfindən təsdiq edilmiş tədris mərkəzi · onlayn dərslər mümkündür</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']

build('first-po-2027',firstpo,'Your first PO of 2027 📨','İlk sifarişdən əvvəl 5 yoxlama')
build('tco-cheapest-offer',tco,'The cheapest offer cost more 🧊','Ən ucuz təklif baha başa gəldi')
