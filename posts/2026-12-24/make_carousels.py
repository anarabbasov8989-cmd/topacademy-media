# 24 Dec 2026: English for SC (contract phrases for 2027) + CIPS (2026 in review, moved from 23 Dec, CTA updated to January groups)
src23=open('/home/claude/topacademy-media/posts/2026-12-23/make_carousels.py').read()
exec(src23[:src23.index('grn=[')])          # gives `review` (the 23 Dec CIPS slides) and helpers
exec(open('/home/claude/topacademy-media/posts/2026-12-24/_base.py').read())   # build() now writes to 2026-12-24
SRC='<p style="font-size:24px;color:#8fb3d1;margin-top:16px">'
def bad(a,b): return f'<div class="ph" style="border-left-color:#e0565b;margin-top:12px;padding:14px 26px"><p style="font-size:30px">❌ “{a}”<br>✅ “{b}”</p></div>'

review[4]='''<div class="tag">Starts in January · Yanvarda başlayır</div>
<h2>CIPS Level 2, 3 and 4<span class="az">CIPS 2, 3 və 4-cü səviyyələr</span></h2>
<p class="lead" style="font-size:38px">Start 2027 with an international qualification in procurement and supply.<span class="az">2027-ni satınalma və təchizat üzrə beynəlxalq sertifikatla başlayın.</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">Top Academy, a CIPS Approved Study Centre in Baku · online classes available<span class="az">CIPS tərəfindən təsdiq edilmiş tədris mərkəzi · onlayn dərslər mümkündür</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>'''

contract=[
'''<div class="tag">English for Supply Chain</div><h1 style="font-size:92px">📄 New contract for 2027? 6 small phrases that change the deal<span class="az">2027 üçün yeni müqavilə? Hər şeyi dəyişən 6 kiçik ifadə</span></h1>
<p class="lead">Read them carefully before you sign in January.<span class="az">Yanvarda imzalamadan əvvəl diqqətlə oxuyun.</span></p><div class="swipe">Swipe →</div>''',
f'''<div class="tag">Dates and promises · Tarix və vədlər</div>{tips([
("“effective from 1 January 2027”","The date the terms start to apply, not the date you sign · İmza günü yox, qüvvəyə minmə tarixi"),
("“no later than 15 January”","15 January is the LAST day. Earlier is fine · 15 yanvar son gündür, daha tez ola bilər"),
("“subject to stock availability”","Only if they have stock. It is not a promise · Yalnız anbarda olarsa. Bu, vəd deyil")],1)}
<div class="note">🚢 Why the words matter: in early December only 6.4% of Far East–North Europe container ships arrived on time.<span class="az">Dekabrın əvvəlində Uzaq Şərq–Şimali Avropa gəmilərinin cəmi 6,4%-i vaxtında çatıb.</span></div>
{SRC}Source: Xeneta weekly market update, 11 December 2026</p>''',
f'''<div class="tag">Duties and money · Öhdəlik və pul</div>{tips([
("“The supplier shall deliver…”","shall = must. “may deliver” = can, if they choose · shall = məcburi, may = istəyə bağlı"),
("“…30 days or 31 March, whichever is earlier”","The earlier of the two dates applies · İki tarixdən hansı daha tezdirsə"),
("“Payment terms: net 30 days”","Pay the full amount within 30 days, usually from the invoice date. Check the contract · Tam məbləğ 30 gün ərzində")],4)}
<div class="note">💡 One word can move a deadline or a payment by weeks. If a phrase is unclear, ask before you sign.<span class="az">Bir söz müddəti həftələrlə dəyişə bilər. Aydın deyilsə, imzadan əvvəl soruşun.</span></div>''',
f'''<div class="tag">3 mistakes + 1 clause · 3 səhv + 1 bənd</div>{bad('according the contract','according to the contract')}{bad('We must to sign it today.','We must sign it today.')}{bad('The price is valid till end of year.','The price is valid until 31 December 2026.')}
<div class="mail" style="font-size:27px;margin-top:20px"><div class="sub">Clause 4.2</div>“The Supplier <b>shall</b> deliver the goods <b>no later than</b> 15 January 2027, <b>subject to</b> receipt of the advance payment.”<br><br>👉 They MUST deliver by 15 January at the latest, BUT only after you pay the advance.<br><span style="color:#55657a">Ən gec 15 yanvarda çatdırmalıdırlar, AMMA avans ödənəndən sonra.</span></div>
{SRC}Illustrative clause · Nümunə bənddir</p>''',
'''<div class="tag">Enrolment open · Qeydiyyat açıqdır</div>
<h2>English for Supply Chain<span class="az">Təchizat Zənciri üçün İngilis Dili</span></h2>
<p class="lead" style="font-size:38px">Read contracts, write emails and negotiate in clear, professional English.<span class="az">Müqavilələri oxuyun, məktub yazın və aydın ingiliscə danışıqlar aparın.</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">Groups of 5–10 · online and in-centre · certificate<span class="az">5–10 nəfərlik qruplar · onlayn və mərkəzdə · sertifikat</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']
build('contract-phrases-2027',contract,'New contract for 2027? 📄','Müqavilədə 6 vacib ifadə')
build('year-in-review-2026',review,'2026: 5 lessons for 2027 📅','2026: 2027 üçün 5 dərs')
