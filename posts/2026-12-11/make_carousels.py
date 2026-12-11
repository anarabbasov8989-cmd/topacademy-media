exec(open('/home/claude/topacademy-media/posts/2026-12-11/_base.py').read())
S="style='font-weight:500;font-size:29px'"
# ---------- Fundamentals: why prices go up in January ----------
D1=[(f"Raw materials<br><span {S}>Metal, plastic, paper, food commodities</span>","Xammal: metal, plastik, kağız, ərzaq"),
(f"Freight and fuel<br><span {S}>Shipping, trucking, fuel surcharges</span>","Daşıma və yanacaq: dəniz, avtomobil, yanacaq əlavələri"),
(f"Exchange rates<br><span {S}>Imports priced in USD or EUR</span>","Valyuta məzənnəsi: USD və ya EUR ilə idxal")]
D2=[(f"Labour and energy<br><span {S}>Wages, electricity, gas</span>","Əmək haqqı və enerji: maaşlar, elektrik, qaz"),
(f"Demand and capacity<br><span {S}>Peak season, few suppliers, urgent orders</span>","Tələb və tutum: pik mövsüm, az təchizatçı, təcili sifarişlər")]
fund=[
'''<div class="tag">Procurement &amp; Supply Fundamentals</div><h1 style="font-size:100px">Why do prices go up in January? 📈<span class="az">Yanvarda qiymətlər niyə artır?</span></h1>
<p class="lead">Before you accept a new price, know what is behind it: 5 cost drivers every buyer should know.<span class="az">Yeni qiyməti qəbul etməzdən əvvəl arxasında nə olduğunu bilin: hər satınalmaçının bilməli olduğu 5 xərc amili.</span></p><div class="swipe">Swipe →</div>''',
f'<div class="tag">5 cost drivers · 5 xərc amili</div>{tips(D1,1)}',
f'''<div class="tag">5 cost drivers · 5 xərc amili</div>{tips(D2,4)}
<div class="note">💡 Some increases are real costs. Some are just “new year, new price list”. Your job is to tell the difference.<span class="az">Bəzi artımlar real xərcdir, bəziləri sadəcə “yeni il, yeni qiymət”. Fərqi görmək sizin işinizdir.</span></div>''',
'''<div class="tag">This week · Bu həftə</div>
<div class="calc"><p>Far East → North Europe: $3,839 per 40ft, +13.9% in one week</p><small>Container spot rate, 3 Dec 2026 (Source: Xeneta)<br>Uzaq Şərq → Şimali Avropa konteyner tarifi, bir həftədə +13,9%</small></div>
<div class="calc" style="border-top-color:#f2b134"><p>Do the maths · Hesablayın</p><small>Product 100 AZN, freight 10 AZN. Freight +15% = +1.5 AZN.<br>Your total cost rises 1.4%, not 15%.<br>Məhsul 100 AZN, daşıma 10 AZN. Daşıma +15% = +1,5 AZN. Ümumi xərc 15% yox, 1,4% artır.</small></div>
<div class="note">❓ Ask: which cost went up, by how much, and what share of my price is it?<span class="az">Soruşun: hansı xərc, nə qədər artıb və qiymətimin neçə faizidir?</span></div>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>Procurement &amp; Supply Fundamentals<span class="az">Satınalma və Təchizatın Əsasları</span></h2>
<p class="lead" style="font-size:38px">Prices, suppliers, orders and stock: the basics, step by step. Based on my book “Procurement and Supply in 20 Steps”.<span class="az">Qiymət, təchizatçı, sifariş və ehtiyat: əsaslar addım-addım. “Satınalma və Təchizat 20 addımda” kitabıma əsaslanır.</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">For beginners · no experience needed<span class="az">Yeni başlayanlar üçün · təcrübə tələb olunmur</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']

# ---------- English for SC: 10 words for year-end reports ----------
def words(L,s):
    return ''.join(f'<div class="ph" style="padding:14px 26px;margin-top:12px"><p style="font-size:33px"><i>{s+i}</i>{w} <span style="color:#8fb3d1;font-weight:500;font-size:28px">· {az}</span></p><small style="font-size:26px">“{ex}”</small></div>' for i,(w,az,ex) in enumerate(L))
W1=[("spend","xərc (məbləği)","Our total spend in 2026 was 1.2 million AZN."),
("savings","qənaət","We achieved 8% savings on packaging."),
("cost avoidance","xərcin qarşısını almaq","We avoided a 5% price increase."),
("variance","kənarlaşma, fərq","Budget variance: 3% over plan."),
("forecast","proqnoz","Our 2027 forecast shows 6% more volume.")]
W2=[("lead time","çatdırılma müddəti","Average lead time fell from 30 to 24 days."),
("backlog","yığılmış sifarişlər","We have a backlog of 12 orders."),
("open PO","açıq sifariş","14 open POs must be closed by 31 December."),
("on-time delivery","vaxtında çatdırılma","On-time delivery reached 92%."),
("year-on-year (YoY)","ötən illə müqayisədə","Spend is down 4% year-on-year.")]
BL=[("We made economy of 8%.","We made savings of 8%."),("The prognosis for 2027 is…","The forecast for 2027 is…"),("The delivery time is late.","The delivery is late. / Lead time is long.")]
bl=''.join(f'<div class="ph" style="border-left-color:#e0565b;padding:12px 24px;margin-top:10px"><p style="font-size:29px;color:#e0565b;text-decoration:line-through">{a}</p><p style="font-size:31px;color:#2bc4a0;margin-top:4px">✓ {b}</p></div>' for a,b in BL)
eng=[
'''<div class="tag">English for Supply Chain · Year-end</div><h1 style="font-size:96px">10 English words for your year-end report 📊<span class="az">İlin sonu hesabatı üçün 10 ingiliscə söz</span></h1>
<p class="lead">Your manager wants a 2026 summary. Say it like a professional.<span class="az">Rəhbəriniz 2026 yekununu istəyir. Peşəkar kimi deyin.</span></p><div class="swipe">Swipe →</div>''',
f'<div class="tag">Money and plans · Pul və plan</div>{words(W1,1)}',
f'<div class="tag">Delivery · Çatdırılma</div>{words(W2,6)}',
f'''<div class="tag">Common mistakes · Tipik səhvlər</div>{bl}
<div class="mail" style="padding:20px 30px;font-size:26px"><div class="sub">2026 in one paragraph · Bir abzasda 2026</div>Total <b>spend</b> was down 4% <b>year-on-year</b>. We made 8% <b>savings</b> on packaging, and <b>on-time delivery</b> reached 92%.</div>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>English for Supply Chain<span class="az">Təchizat zənciri üçün ingilis dili</span></h2>
<p class="lead" style="font-size:38px">Reports, emails, calls and negotiations: the English you really use at work 🤝<span class="az">Hesabat, yazışma, zəng və danışıqlar: işdə həqiqətən istifadə etdiyiniz ingilis dili</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">Groups of 5–10 · online and in-centre · certificate<span class="az">5–10 nəfərlik qruplar · onlayn və mərkəzdə · sertifikat</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']

build('price-drivers',fund,'Why do prices go up in January?','Qiymət artımının 5 səbəbi')
build('year-end-words',eng,'10 words for your year-end report','İlin sonu hesabatı: 10 ingiliscə söz')
