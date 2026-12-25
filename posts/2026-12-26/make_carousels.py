# 26 Dec 2026: CIPS (supplier risk check for 2027) + English for SC (numbers in English)
exec(open('/home/claude/topacademy-media/posts/2026-12-26/_base.py').read())
SRC='<p style="font-size:24px;color:#8fb3d1;margin-top:16px">'
TB='<table style="width:100%;border-collapse:collapse;margin-top:22px;font-size:28px">'
def row(cells,bold=False,col='#fff'):
    w='800' if bold else '500'
    return '<tr style="border-bottom:2px solid #1f3a63">'+''.join(f'<td style="padding:12px 8px;font-weight:{w};color:{c if isinstance(c,str) and False else col};vertical-align:top">{c}</td>' for c in cells)+'</tr>'
H='<b style="color:#e0565b">High</b>'; M='<b style="color:#f2b134">Medium</b>'; L='<b style="color:#2bc4a0">Low</b>'

# ---------- CIPS: supplier risk check ----------
risk=[
'''<div class="tag">CIPS · Supplier risk</div><h1 style="font-size:96px">🛡️ Supplier risk check for 2027: 5 questions to ask now<span class="az">2027 üçün təchizatçı riski: indi verilməli 5 sual</span></h1>
<p class="lead">Your supplier closes for the holidays. Will it open in January, ready to deliver?<span class="az">Təchizatçı bayrama bağlanır. Yanvarda hazır açılacaqmı?</span></p><div class="swipe">Swipe →</div>''',
f'''<div class="tag">Questions 1–3 · Sual 1–3</div>{tips([
("💳 Can they pay their own bills?","Warning signs: asks for early payment, late deliveries, short-cuts on quality · Erkən ödəniş istəyir? Gecikmələr?"),
("📅 Can they deliver in January and February?","Holiday closures, Lunar New Year (6 Feb 2027), winter weather · Bayram bağlanışları, Çin Yeni ili, qış"),
("🔗 Who do THEY depend on?","One factory, one sub-supplier, one route? · Tək zavod, tək alt-təchizatçı, tək marşrut?")],1)}
<div class="note">📊 66% of organisations rated the risk environment “high” or “very high”, up from 62%.<span class="az">Şirkətlərin 66%-i risk mühitini yüksək hesab edir.</span></div>
{SRC}Source: RapidRatings 2026 Annual Risk Report</p>''',
f'''<div class="tag">Questions 4–5 · Sual 4–5</div>{tips([
("📜 Are their documents still valid?","Certificates, licences, insurance, the contract end date · Sertifikat, lisenziya, sığorta, müqavilə müddəti"),
("👥 What changed at the supplier this year?","New owner, new manager, new address, new bank details? Ask why · Yeni sahib, yeni rəhbər? Səbəbini soruşun")],4)}
<div class="note">🚢 Freight can move fast both ways: the SCFI index reached 3,812.91 on 18 Dec, its 2026 high, while analysts warn of too many ships in 2027.<span class="az">Yük qiymətləri hər iki istiqamətdə tez dəyişə bilər.</span></div>
{SRC}Source: MoneyToday, 22 Dec 2026 (SCFI; BIMCO, Xeneta)</p>''',
f'''<div class="tag">Example · Nümunə</div><h2 style="font-size:60px">Map your risks: impact × likelihood<span class="az">Riskləri xəritələyin: təsir × ehtimal</span></h2>
{TB}{row(['Supplier','Impact','Likelihood','Action'],True,'#f2b134')}
{row(['📦 Packaging<br><small style="color:#8fb3d1">single source, asked for early payment</small>',H,H,'Find a 2nd supplier by February'])}
{row(['⚙️ Spare parts, Asia<br><small style="color:#8fb3d1">closes for Lunar New Year</small>',H,M,'Order early + safety stock'])}
{row(['🖊️ Office supplies<br><small style="color:#8fb3d1">many alternatives</small>',L,M,'Watch, no action'])}</table>
<div class="note">Start where the impact is HIGH. Not all 100 suppliers need the same attention.<span class="az">Təsiri yüksək olanlardan başlayın.</span></div>
{SRC}Illustrative example · Nümunədir</p>''',
'''<div class="tag">Starts in January · Yanvarda başlayır</div>
<h2>CIPS Level 2, 3 and 4<span class="az">CIPS 2, 3 və 4-cü səviyyələr</span></h2>
<p class="lead" style="font-size:38px">Learn to manage suppliers, risks and contracts like a procurement professional.<span class="az">Təchizatçıları, riskləri və müqavilələri peşəkar kimi idarə etməyi öyrənin.</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">Top Academy, a CIPS Approved Study Centre in Baku · online classes available<span class="az">CIPS tərəfindən təsdiq edilmiş tədris mərkəzi · onlayn dərslər mümkündür</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']

# ---------- English for SC: numbers ----------
nums=[
'''<div class="tag">English for Supply Chain</div><h1 style="font-size:104px">🔢 1,500 or 1.500? Numbers in business English<span class="az">Rəqəmləri ingiliscə necə yazmalı və deməli</span></h1>
<p class="lead">One dot or one comma can change a price a thousand times.<span class="az">Bir nöqtə və ya vergül qiyməti min dəfə dəyişə bilər.</span></p><div class="swipe">Swipe →</div>''',
f'''<div class="tag">Write it right · Düzgün yazın</div>{tips([
("1,500 = one thousand five hundred","In English, the comma separates thousands · Azərbaycanca: 1 500"),
("2.5% = two point five percent","The point is for decimals · Azərbaycanca: 2,5%"),
("$4.75 = four dollars seventy-five","Or just “four seventy-five” · Qiyməti iki hissədə deyin")],1)}
<div class="note">⚠️ An English reader sees “1.500 kg” as one and a half kilos, not 1,500!<span class="az">İngilis dilində “1.500 kg” = 1,5 kq, 1500 yox!</span></div>''',
f'''<div class="tag">Say it right · Düzgün deyin</div>{tips([
("3,812.91","“three thousand, eight hundred and twelve point nine one”: the SCFI freight index on 18 Dec · SCFI indeksi, 18 dekabr"),
("5k · 1.2m · 3bn","five thousand · one point two million · three billion (not “milliard”) · milyard = billion"),
("From 4% to 6%","“up two percentage points” (that is a 50% increase!) · 2 faiz bəndi")],1)}
{SRC}Source for the index: MoneyToday, 22 Dec 2026</p>''',
f'''<div class="tag">3 mistakes · 3 səhv</div>
<div class="mail" style="font-size:30px">
❌ five thousand<b style="color:#c0392b">s</b> units → ✅ <b>five thousand units</b><br>
❌ ten percent<b style="color:#c0392b">s</b> → ✅ <b>ten percent</b><br>
❌ 2<b style="color:#c0392b">,</b>5 tons → ✅ <b>2.5 tons</b> (two and a half tons)</div>
<div class="tag" style="margin-top:34px">Check the number · Rəqəmi yoxlayın</div>
<div class="mail" style="font-size:29px"><div class="sub">Re: 2027 price list</div>
Your price list shows <b>1.250 AZN</b> per unit. Could you please confirm: is it <b>one thousand two hundred and fifty</b>, or <b>one point two five</b>?</div>
<div class="note">📌 Not sure? Ask in writing. A wrong number costs more than one email.<span class="az">Əmin deyilsiniz? Yazılı soruşun.</span></div>''',
'''<div class="tag">Enrolment open · Qeydiyyat açıqdır</div>
<h2>English for Supply Chain<span class="az">Təchizat Zənciri üçün İngilis Dili</span></h2>
<p class="lead" style="font-size:38px">Prices, quantities, emails and calls with suppliers, in clear English.<span class="az">Qiymətlər, miqdarlar, məktublar və zənglər: aydın ingilis dilində.</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">Groups of 5–10 · online and in-centre · certificate on completion<span class="az">5–10 nəfərlik qruplar · onlayn və mərkəzdə · sertifikat</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']

build('supplier-risk-2027',risk,'Supplier risk check for 2027 🛡️','2027 üçün təchizatçı riski: 5 sual')
build('numbers-in-english',nums,'1,500 or 1.500? 🔢','Rəqəmləri ingiliscə düzgün yazın')
