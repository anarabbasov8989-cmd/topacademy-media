exec(open('/home/claude/topacademy-media/posts/2026-12-09/_base.py').read())

# ---------- Fundamentals: Chinese New Year 2027 ----------
S1=[("Map what you buy from Asia.<br><span style='font-weight:500;font-size:29px'>Every item, every supplier, every lead time.</span>","Asiyadan aldığınız hər malı, təchizatçını və lead time-ı siyahıya alın."),
("Ask for the shutdown dates now.<br><span style='font-weight:500;font-size:29px'>Last production day + first full day back.</span>","Bağlanma tarixlərini indi soruşun: son istehsal günü və tam qayıdış günü."),
("Bring your POs forward.<br><span style='font-weight:500;font-size:29px'>Order before New Year's Eve, not in January.</span>","Sifarişləri irəli çəkin: yanvarda yox, Yeni ildən əvvəl.")]
S2=[("Book freight 3–4 weeks ahead.<br><span style='font-weight:500;font-size:29px'>Space before the holiday sells out fast.</span>","Yükdaşımanı 3–4 həftə əvvəl bron edin."),
("Add 1–2 weeks of buffer.<br><span style='font-weight:500;font-size:29px'>Transit is slower, factories restart slowly.</span>","Plana 1–2 həftə ehtiyat vaxt əlavə edin.")]
cny=[
'''<div class="tag">Procurement &amp; Supply Fundamentals · Plan ahead</div><h1 style="font-size:104px">Chinese New Year comes early 🧧<span class="az">Çin Yeni ili tez gəlir</span></h1>
<p class="lead">6 February 2027: 11 days earlier than in 2026. If you buy from Asia, your deadline is <b style="color:#f2b134">this month</b>.<span class="az">6 fevral 2027: 2026-dan 11 gün tez. Asiyadan alırsınızsa, son tarix bu aydır.</span></p><div class="swipe">Swipe →</div>''',
'''<div class="tag">What really closes · Nə bağlanır</div>
<div class="calc" style="border-top-color:#e0565b"><p>Before 6 Feb</p><small>Some factories stop up to 1 week early. In southern China, some close 3 weeks before.<br>Bəzi fabriklər 1 həftə, cənubda bəziləri 3 həftə əvvəl dayanır.</small></div>
<div class="calc" style="border-top-color:#f2b134"><p>After 6 Feb</p><small>Many are not fully back until after the Lantern Festival (20 Feb). Reduced staff can last into March.<br>Çoxu Fənər bayramından (20 fev) sonra tam qayıdır, işçi çatışmazlığı marta qədər çəkə bilər.</small></div>
<div class="note">⏳ So the real gap is often 3–6 weeks, not 1.<span class="az">Yəni real fasilə 1 həftə yox, çox vaxt 3–6 həftədir.</span></div>
<p style="font-size:24px;color:#8fb3d1;margin-top:22px">Source: SEKO Logistics via The Loadstar</p>''',
f'<div class="tag">5 steps · 5 addım</div>{tips(S1,1)}{tips(S2,4)}',
'''<div class="tag">Plan backwards · Geriyə doğru planlayın</div>
<div class="calc"><p>Order date = ex-factory date − production time</p><small>Sifariş tarixi = zavoddan çıxış tarixi − istehsal müddəti</small></div>
<div class="calc" style="border-top-color:#f2b134"><p style="font-size:32px">Example · Nümunə</p><div class="ex">Factory closes mid-January → goods must leave by 15 Jan</div><div class="ex">Production takes 3 weeks → confirm the PO by 25 Dec 🎄</div></div>
<div class="note">💡 Miss it, and your goods may wait until March.<span class="az">Gecikdinizsə, mallarınız marta qədər gözləyə bilər.</span></div>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>Procurement &amp; Supply Fundamentals<span class="az">Satınalma və Təchizatın Əsasları</span></h2>
<p class="lead" style="font-size:38px">Lead times, ordering, planning: step by step, based on my book “Procurement and Supply in 20 Steps” 📘<span class="az">“Satınalma və Təchizat 20 addımda” kitabım əsasında</span></p>
<p class="lead" style="font-size:36px;margin-top:30px">For beginners · no experience needed<span class="az">Yeni başlayanlar üçün · təcrübə tələb olunmur</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']

# ---------- CIPS: which level is right for you ----------
LV=[("2","Certificate in Procurement and Supply Operations","New to procurement? Start here.","Sahəyə yenisiniz? Buradan başlayın.","#2bc4a0"),
("3","Advanced Certificate","Already in an operational role.","Artıq əməliyyat vəzifəsində işləyirsiniz.","#2bc4a0"),
("4","Diploma","2+ years of business experience. The MCIPS journey begins.","2+ il iş təcrübəsi. MCIPS yolu başlayır.","#f2b134"),
("5","Advanced Diploma","The next step towards MCIPS.","MCIPS-ə doğru növbəti addım.","#f2b134"),
("6","Professional Diploma","Senior professionals. Leads to MCIPS Chartered.","Təcrübəli mütəxəssislər. MCIPS-ə aparır.","#e0565b")]
lv=''.join(f'<div class="ph" style="border-left-color:{c};padding:14px 24px;margin-top:12px"><p style="font-size:31px"><i>L{n}</i>{nm}</p><small>{e} · {a}</small></div>' for n,nm,e,a,c in LV)
Q=[("“I'm new, or I want to move into procurement.”","→ Level 2","Yeni başlayıram və ya bu sahəyə keçmək istəyirəm → 2-ci səviyyə"),
("“I already do buying or stores tasks.”","→ Level 2 or 3","Artıq alış və ya anbar işi görürəm → 2 və ya 3"),
("“I have 2+ years of business experience.”","→ Level 4","2+ il iş təcrübəm var → 4-cü səviyyə")]
qs=''.join(f'<div class="ph"><p style="font-size:32px">{a} <span style="color:#f2b134">{b}</span></p><small>{c}</small></div>' for a,b,c in Q)
cips=[
'''<div class="tag">CIPS · Plan 2027</div><h1 style="font-size:104px">Which CIPS level is right for you? 🎯<span class="az">Sizə hansı CIPS səviyyəsi uyğundur?</span></h1>
<p class="lead">5 levels, one goal: MCIPS. Here is where to start.<span class="az">5 səviyyə, bir hədəf: MCIPS. Haradan başlamaq lazımdır?</span></p><div class="swipe">Swipe →</div>''',
f'<div class="tag">The 5 levels · 5 səviyyə</div>{lv}<p style="font-size:24px;color:#8fb3d1;margin-top:18px">Source: cips.org</p>',
f'<div class="tag">Find your start · Başlanğıcınızı tapın</div>{qs}<div class="note">💡 Even with a degree, the highest starting point is Level 4. Most learners finish a level in 6–12 months. (cips.org)<span class="az">Diplomunuz olsa belə, ən yüksək başlanğıc 4-cü səviyyədir. Hər səviyyə adətən 6–12 aya bitir.</span></div>',
'''<div class="tag">The goal · Hədəf</div>
<div class="calc" style="border-top-color:#f2b134"><p>MCIPS Chartered 🏅</p><small>Levels 4, 5 and 6 + at least 3 years in a position of responsibility in procurement and supply (cips.org)</small><div class="ex">4, 5 və 6-cı səviyyələr + satınalmada ən azı 3 il məsuliyyətli vəzifə</div></div>
<div class="note">🗓️ Start in December, and 2027 is the year you earn your first CIPS qualification.<span class="az">Dekabrda başlayın: 2027 ilk CIPS sertifikatınızın ili olsun.</span></div>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>CIPS Level 2 at Top Academy<span class="az">Top Academy-də CIPS 2-ci səviyyə</span></h2>
<p class="lead" style="font-size:38px">First module L2M1 starts in December. Taught in Baku by a practitioner with real supply chain experience.<span class="az">İlk modul L2M1 dekabrda başlayır. Real təchizat zənciri təcrübəsi olan müəllimlə.</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">🎓 CIPS Approved Study Centre<span class="az">CIPS tərəfindən təsdiqlənmiş tədris mərkəzi</span></p>
<div class="pill">📩 Not sure which level? Message me · Yazın, birlikdə seçək</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']

build('chinese-new-year',cny,'Chinese New Year 2027 comes early 🧧','Asiyadan alırsınız? Sifarişi indi verin')
build('cips-which-level',cips,'Which CIPS level is right for you? 🎯','Sizə hansı CIPS səviyyəsi uyğundur?')
