exec(open('/home/claude/topacademy-media/posts/2026-12-14/_base.py').read())
S="style='font-weight:500;font-size:29px'"
# ---------- CIPS: the contract renews on 1 January, 5 clauses to check ----------
cips=[
'''<div class="tag">CIPS · Contract management</div><h1 style="font-size:90px">Your contract renews on 1&nbsp;January. 🔁<br>Did anyone read it?<span class="az">Müqaviləniz 1 yanvarda yenilənir. Kimsə oxudu?</span></h1>
<p class="lead">5 clauses to check before it rolls over into 2027.<span class="az">2027-yə keçməmişdən əvvəl yoxlamalı olduğunuz 5 bənd.</span></p><div class="swipe">Swipe →</div>''',
'''<div class="tag">Why now? · Niyə indi?</div>
<div class="calc"><p>🚢 Shanghai → Rotterdam: $4,244</p><small>per 40ft container, +6% in one week<br>40 futluq konteyner üçün, bir həftədə +6%</small></div>
<div class="calc" style="border-top-color:#f2b134"><p>🚢 Shanghai → Genoa: $5,793</p><small>per 40ft container, +4% in one week<br>40 futluq konteyner üçün, bir həftədə +4%</small></div>
<div class="note">📈 Carriers are raising rates ahead of contract renewals. Your suppliers will try too. Read the contract before they call.<span class="az">Daşıyıcılar müqavilə yenilənməsindən əvvəl tarifləri qaldırır. Təchizatçılar da cəhd edəcək. Zəngdən əvvəl müqaviləni oxuyun.</span></div>
<p style="font-size:24px;color:#8fb3d1;margin-top:18px">Source: Drewry World Container Index, 10 Dec 2026</p>''',
f'''<div class="tag">Clauses 1–3 · Bənd 1–3</div>{tips([
(f"Term and auto-renewal<br><span {S}>When is the notice deadline? Missed it = same terms for another year.</span>","Müddət və avtomatik yenilənmə: bildiriş tarixi nə vaxtdır?"),
(f"Price and indexation<br><span {S}>Fixed or linked to an index? Which index, how often, is there a cap?</span>","Qiymət və indeksasiya: sabit, yoxsa indeksə bağlı? Limit varmı?"),
(f"Surcharges<br><span {S}>Fuel, freight, currency: who pays, and how is it calculated?</span>","Əlavə haqlar: yanacaq, daşıma, valyuta: kim ödəyir?")],1)}''',
f'''<div class="tag">Clauses 4–5 · Bənd 4–5</div>{tips([
(f"Performance and KPIs<br><span {S}>OTIF, quality, lead time. What happens when the supplier misses them?</span>","Göstəricilər: OTIF, keyfiyyət, müddət. Pozulanda nə olur?"),
(f"Exit and risk<br><span {S}>Termination rights, force majeure, holiday closures, a back-up supplier.</span>","Çıxış və risk: xitam, fors-major, bayram bağlanmaları, ehtiyat təchizatçı")],4)}
<div class="note">💡 Bring your 2026 numbers to the table: spend, OTIF, price changes. Data beats “we’ve always worked together”.<span class="az">Danışıqlara 2026 rəqəmləri ilə gəlin: xərc, OTIF, qiymət dəyişikliyi. Rəqəm “həmişə birlikdə işləmişik”dən güclüdür.</span></div>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>CIPS Level 2<span class="az">CIPS 2-ci səviyyə</span></h2>
<p class="lead" style="font-size:38px">Contracts, suppliers and costs: learn to manage them the professional way.<span class="az">Müqavilələr, təchizatçılar və xərclər: onları peşəkar kimi idarə etməyi öyrənin.</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">Top Academy · CIPS Approved Study Centre, Baku<span class="az">Top Academy · CIPS tərəfindən təsdiq edilmiş tədris mərkəzi, Bakı</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']

# ---------- English for SC: how to say no to a supplier politely ----------
eng=[
'''<div class="tag">English for Supply Chain</div><h1 style="font-size:96px">How to say “no” to a supplier, politely 🙅<span class="az">Təchizatçıya nəzakətlə “yox” demək</span></h1>
<p class="lead">“Buy now, prices go up in January!” “Delivery after the holidays.” 6 phrases for a clear, polite no.<span class="az">“İndi alın, yanvarda bahalaşır!” “Bayramdan sonra çatdırarıq.” Aydın və nəzakətli “yox” üçün 6 ifadə.</span></p><div class="swipe">Swipe →</div>''',
f'''<div class="tag">Phrases 1–3 · İfadə 1–3</div>{tips([
(f"Thank them first<br><span {S}>“Thank you for the offer, but we won’t be able to accept it at this time.”</span>","Əvvəlcə təşəkkür edin"),
(f"Give a short reason<br><span {S}>“Our budget for this year is already closed.”</span>","Qısa səbəb göstərin"),
(f"Say no to the price<br><span {S}>“I’m afraid this price is above our budget. Could you review it?”</span>","Qiymətə “yox” deyin")],1)}''',
f'''<div class="tag">Phrases 4–6 · İfadə 4–6</div>{tips([
(f"Say no to the date<br><span {S}>“Unfortunately, 10 January is too late for us. We need it by 28 December.”</span>","Tarixə “yox” deyin"),
(f"Offer an alternative<br><span {S}>“We can’t take 500 units now, but we could take 200 in January.”</span>","Alternativ təklif edin"),
(f"Keep the door open<br><span {S}>“We’d be happy to look at this again in the first quarter.”</span>","Qapını açıq saxlayın")],4)}''',
'''<div class="tag">3 common mistakes · 3 tipik səhv</div>
<div class="ph" style="border-left-color:#e0565b"><p>❌ “No. Impossible.”</p><small>✅ “I’m afraid that won’t be possible.” (polite, still clear)</small></div>
<div class="ph" style="border-left-color:#e0565b"><p>❌ “We can’t to accept it.”</p><small>✅ “We can’t accept it.” (no “to” after can)</small></div>
<div class="ph" style="border-left-color:#e0565b"><p>❌ “Maybe later…” (when you mean no)</p><small>✅ “We will not go ahead with this order.” Be clear.</small></div>
<div class="mail"><div class="sub">Subject: Your offer of 10 December</div>Dear Ms Kaya,<br>Thank you for your offer. <b>Unfortunately, we won’t be able to accept it</b>, as our 2026 budget is closed.<br><b>We’d be happy to discuss it again in January.</b></div>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>English for Supply Chain<span class="az">Təchizat Zənciri üçün İngilis Dili</span></h2>
<p class="lead" style="font-size:38px">Emails, calls and negotiations: say yes, say no, and sound professional.<span class="az">Yazışma, zəng və danışıqlar: “hə” və “yox”u peşəkar şəkildə deyin.</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">Groups of 5–10 · online and in-centre · certificate<span class="az">5–10 nəfərlik qruplar · onlayn və mərkəzdə · sertifikat</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']

build('contract-renewal',cips,'Your contract renews on 1 January 🔁','5 bəndi yoxlamısınız?')
build('say-no-politely',eng,'How to say “no” to a supplier 🙅','Nəzakətlə “yox” demək: 6 ifadə')
