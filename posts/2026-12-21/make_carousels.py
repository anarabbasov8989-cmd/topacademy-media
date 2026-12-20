exec(open('/home/claude/topacademy-media/posts/2026-12-21/_base.py').read())
SRC='<p style="font-size:24px;color:#8fb3d1;margin-top:16px">'
# ---------- English for SC: January kick-off call ----------
eng=[
'''<div class="tag">English for Supply Chain</div><h1 style="font-size:96px">📞 Book your January kick-off call now<span class="az">Yanvar görüşünü indi təyin edin</span></h1>
<p class="lead">6 English phrases to restart smoothly after the holidays.<span class="az">Bayramdan sonra işi rahat başlamaq üçün 6 ingiliscə ifadə.</span></p><div class="swipe">Swipe →</div>''',
f'''<div class="tag">Set up the call · Görüşü təyin edin</div>{tips([
("“Could we schedule a short call in the first week of January?”","Yanvarın ilk həftəsində qısa görüş təyin edə bilərikmi?"),
("“When will your team be back, and when do you restart shipping?”","Komandanız nə vaxt qayıdır, göndərişlər nə vaxt bərpa olunur?"),
("“Are there any price changes from 1 January that we should know about?”","1 yanvardan bilməli olduğumuz qiymət dəyişikliyi varmı?")],1)}
<div class="note">⏰ Why this week? Azerbaijan’s New Year break is 31 December – 4 January. Many suppliers close even earlier.<span class="az">Yeni il tətili 31 dekabr – 4 yanvar arasıdır. Bir çox təchizatçı daha tez bağlanır.</span></div>
{SRC}Source: APA, 30 November 2026</p>''',
f'''<div class="tag">On the call · Görüş zamanı</div>{tips([
("“What is your lead time for our first orders of 2027?”","2027-ci ilin ilk sifarişləri üçün tədarük müddətiniz nə qədərdir?"),
("“Could you share your shipping schedule for January and February?”","Yanvar və fevral üçün göndəriş qrafikinizi paylaşa bilərsinizmi?"),
("“Let’s agree on the next steps. I’ll send a summary by email.”","Növbəti addımları razılaşdıraq. Xülasəni e-poçtla göndərəcəyəm.")],4)}
<div class="note">🏮 Buying from Asia? Lunar New Year is on 6 February 2027: ask about it on the same call.<span class="az">Asiyadan alırsınız? Çin Yeni ili 6 fevral 2027-dədir: eyni görüşdə soruşun.</span></div>''',
'''<div class="tag">3 mistakes · 3 səhv</div>
<div class="ph" style="border-left-color:#e0565b;margin-top:14px"><p style="font-size:31px">❌ “Let’s make a call.”<br>✅ “Let’s have a call.” / “Let’s set up a call.”</p></div>
<div class="ph" style="border-left-color:#e0565b;margin-top:14px"><p style="font-size:31px">❌ “We will discuss about prices.”<br>✅ “We will discuss prices.”</p></div>
<div class="ph" style="border-left-color:#e0565b;margin-top:14px"><p style="font-size:31px">❌ “I propose you a meeting.”<br>✅ “I’d like to suggest a meeting.”</p></div>
<div class="mail" style="font-size:26px"><div class="sub">Subject: Kick-off call, first week of January</div>Hello Mark,<br>Before you close for the holidays, <b>could we schedule a short call</b> in the first week of January? I’d like to <b>discuss prices</b>, lead times and your January shipping schedule.<br>Would Wednesday, 6 January at 11:00 (Baku time) work for you?<br>Best regards,<br>Leyla</div>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>English for Supply Chain<span class="az">Təchizat Zənciri üçün İngilis Dili</span></h2>
<p class="lead" style="font-size:38px">Lead calls with suppliers, ask the right questions and follow up in writing, in English.<span class="az">Təchizatçılarla görüşləri aparın, düzgün suallar verin və yazılı xülasə göndərin, ingiliscə.</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">Groups of 5–10 · online and in-centre · certificate<span class="az">5–10 nəfərlik qruplar · onlayn və mərkəzdə · sertifikat</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']
# ---------- CIPS: 2027 sourcing plan ----------
def plan(cat,seg,act,col):
    return f'<div class="ph" style="border-left-color:{col};margin-top:12px;padding:14px 26px"><p style="font-size:31px">{cat} <span style="color:{col}">· {seg}</span></p><small style="font-size:25px">{act}</small></div>'
cips=[
'''<div class="tag">CIPS · Procurement planning</div><h1 style="font-size:100px">🗺️ Your 2027 sourcing plan in 5 steps<span class="az">2027 satınalma planınız: 5 addım</span></h1>
<p class="lead">Budgets are being approved now. Your plan should be too.<span class="az">Büdcələr indi təsdiqlənir. Planınız da hazır olmalıdır.</span></p><div class="swipe">Swipe →</div>''',
f'''<div class="tag">Why timing matters · Vaxt niyə vacibdir</div>
<div class="ph"><p>🚢 Shanghai → Rotterdam: $4,244 per 40ft container</p><small>Up 6% in one week (Drewry WCI, 10 December 2026) · Bir həftədə +6%</small></div>
<div class="ph" style="border-left-color:#e0565b"><p>📉 “The key test will come in February”</p><small>Analysts expect rates to be tested after Chinese New Year (Linerlytica, via Seatrade Maritime, 14 Dec) · Fevralda qiymətlər sınağa çəkiləcək</small></div>
<div class="note">💡 Lesson: don’t lock a 12-month price at the peak. A sourcing plan tells you WHEN to go to market, not only WHAT to buy.<span class="az">12 aylıq qiyməti pik nöqtədə bağlamayın. Plan nəyi yox, NƏ VAXT almağı da göstərir.</span></div>''',
f'''<div class="tag">Steps 1–3 · Addım 1–3</div>{tips([
("Start from your 2026 spend","Top categories, top suppliers, where the money went · 2026 xərclərindən başlayın"),
("Segment your categories","High or low spend × high or low supply risk (Kraljic matrix) · Kateqoriyaları qruplaşdırın"),
("Read the market for each key category","Prices, capacity, new suppliers, risks · Hər əsas kateqoriya üçün bazarı öyrənin")],1)}
<div class="note">The 4 boxes: <b>strategic</b> (high spend, high risk), <b>leverage</b> (high spend, low risk), <b>bottleneck</b> (low spend, high risk), <b>routine</b> (low spend, low risk).<span class="az">Strateji · rıçaq · darboğaz · adi</span></div>''',
f'''<div class="tag">Steps 4–5 · Addım 4–5</div>{tips([
("Choose a strategy for each category","Tender, renegotiate, long-term agreement, second supplier · Hər kateqoriya üçün strategiya"),
("Put it on a calendar, with owners","Contract end dates, tender start dates, who approves · Təqvim və məsul şəxslər")],4)}
{plan('📦 Packaging','leverage','Tender in March, after rates settle · Martda tender','#2bc4a0')}
{plan('⚙️ Spare parts','bottleneck','Qualify a second supplier by April · İkinci təchizatçı','#e0565b')}
{plan('🖨️ Office supplies','routine','One framework agreement, less admin · Çərçivə müqaviləsi','#8fb3d1')}
{SRC}Illustrative example · Nümunə</p>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>CIPS Level 2<span class="az">CIPS 2-ci səviyyə</span></h2>
<p class="lead" style="font-size:38px">Learn how professional buyers plan: needs, suppliers, costs and the market.<span class="az">Peşəkar satınalmaçılar kimi planlaşdırmağı öyrənin: ehtiyac, təchizatçı, xərc və bazar.</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">Top Academy · CIPS Approved Study Centre, Baku<span class="az">Top Academy · CIPS tərəfindən təsdiq edilmiş tədris mərkəzi, Bakı</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']
build('january-kickoff-call',eng,'Book your January kick-off call 📞','Yanvar görüşü: 6 ingiliscə ifadə')
build('sourcing-plan-2027',cips,'Your 2027 sourcing plan 🗺️','5 addımda satınalma planı')
