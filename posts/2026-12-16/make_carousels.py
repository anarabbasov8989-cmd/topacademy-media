exec(open('/home/claude/topacademy-media/posts/2026-12-16/_base.py').read())
S="style='font-weight:500;font-size:30px'"
A="style='color:#8fb3d1;font-weight:500;font-size:30px'"
def words(L,s): return ''.join(f'<div class="ph" style="margin-top:16px;padding:22px 28px"><p><i>{s+i}</i>{a} <span {A}>· {b}</span></p><small style="font-size:29px;color:#fff;margin-top:8px">{c}</small></div>' for i,(a,b,c) in enumerate(L))
# ---------- English for SC: stock count words ----------
eng=[
'''<div class="tag">English for Supply Chain</div><h1 style="font-size:112px">“8 boxes are missing.” 📦<br>Can you explain it in English?<span class="az">“8 qutu çatışmır.” Bunu ingiliscə izah edə bilirsiniz?</span></h1>
<p class="lead">10 words for your year-end stock count.<span class="az">İlin sonu inventarizasiyası üçün 10 söz.</span></p><div class="swipe">Swipe →</div>''',
f'''<div class="tag">Counting · Sayım</div>{words([
("stocktake","inventarizasiya","“Our stocktake is on 28 December.”"),
("count sheet","sayım vərəqi","“Please sign every count sheet.”"),
("bin location","malın anbardakı yeri","“Check bin location A-12.”"),
("stock on hand","faktiki qalıq","“Stock on hand is 112 boxes.”"),
("recount","yenidən saymaq","“Can we recount aisle 3?”")],1)}
<div class="note">🇬🇧 stocktake = 🇺🇸 physical inventory<span class="az">Hər ikisi “inventarizasiya” deməkdir</span></div>''',
f'''<div class="tag">Problems · Problemlər</div>{words([
("discrepancy","uyğunsuzluq, fərq","“We found a discrepancy of 8 boxes.”"),
("surplus","artıq qalıq","“There is a surplus of 3 boxes.”"),
("shrinkage","itki: oğurluq, zədə, səhv","“Shrinkage was 1% this year.”"),
("obsolete stock","köhnəlmiş, lazımsız mal","“We have 40 obsolete parts.”"),
("write off","balansdan silmək","“We wrote off 5 damaged boxes.”")],6)}
<div class="note">💡 We found a discrepancy <b>of</b> 8 boxes <b>between</b> the system and the shelf.<span class="az">Ön sözlərə diqqət: of + say, between + iki mənbə</span></div>''',
'''<div class="tag">3 mistakes · 3 səhv</div>
<div class="ph" style="border-left-color:#e0565b;margin-top:14px"><p style="font-size:31px">❌ “We made inventarization.”<br>✅ “We did a stocktake.”</p></div>
<div class="ph" style="border-left-color:#e0565b;margin-top:14px"><p style="font-size:31px">❌ “It is not enough 8 boxes.”<br>✅ “We are 8 boxes short.”</p></div>
<div class="ph" style="border-left-color:#e0565b;margin-top:14px"><p style="font-size:31px">❌ “5 damage boxes”<br>✅ “5 damaged boxes”</p></div>
<div class="mail"><div class="sub">Subject: Stocktake result: 8 boxes short</div>Hello Leyla,<br>We finished the stocktake yesterday. The system shows 120 boxes, but <b>stock on hand</b> is 112. We did a <b>recount</b> and confirmed a <b>discrepancy</b> of 8 boxes.<br>We will <b>write off</b> 5 damaged boxes and look into the other 3.<br>Best regards,<br>Murad</div>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>English for Supply Chain<span class="az">Təchizat Zənciri üçün İngilis Dili</span></h2>
<p class="lead" style="font-size:38px">The English you need at work: warehouse, emails, calls and negotiations.<span class="az">İşdə lazım olan ingilis dili: anbar, e-məktublar, zənglər və danışıqlar.</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">Groups of 5–10 · online and in-centre · certificate<span class="az">5–10 nəfərlik qruplar · onlayn və mərkəzdə · sertifikat</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']
# ---------- Fundamentals: safety stock ----------
fund=[
'''<div class="tag">Procurement &amp; Supply Fundamentals</div><h1 style="font-size:96px">🚢 Only 6.4% of ships are on time.<br>How much safety stock do you need?<span class="az">Gəmilərin cəmi 6,4%-i vaxtında gəlir. Nə qədər ehtiyat stok lazımdır?</span></h1>
<p class="lead" style="font-size:32px">Far East → North Europe, December 2026 (Xeneta)<span class="az">Uzaq Şərq → Şimali Avropa, dekabr 2026</span></p><div class="swipe">Swipe →</div>''',
'''<div class="tag">Why now? · Niyə indi?</div>
<div class="calc" style="border-top-color:#e0565b"><p>🚢 On time: June 38.2% → December 6.4%</p><small>Vaxtında gələn gəmilər: iyunda 38,2% → dekabrda 6,4%</small></div>
<div class="calc" style="border-top-color:#f2b134"><p>⏳ Average delay: 6.6 days</p><small>Orta gecikmə: 6,6 gün</small></div>
<div class="calc"><p>🧧 China’s holiday: 5–13 February 2027</p><small>Çində Bahar bayramı tətili: 5–13 fevral 2027</small></div>
<div class="note">Safety stock is the extra stock that protects you when a delivery is late or demand jumps.<span class="az">Ehtiyat stok: çatdırılma gecikəndə və ya tələbat artanda sizi qoruyan əlavə mal.</span></div>
<p style="font-size:24px;color:#8fb3d1;margin-top:18px">Sources: Xeneta, 11 Dec 2026 (Far East → North Europe, December to date); China holiday dates: DSCP, 15 Dec 2026</p>''',
f'''<div class="tag">Do the maths · Hesablayaq</div>
<div class="calc"><p>Safety stock = worst case − normal case</p><small>Ehtiyat stok = ən pis hal − adi hal</small></div>
<div class="ph" style="border-left-color:#2bc4a0"><p>🙂 Normal case<br><span {S}>20 boxes a day × 21 days = <b style="color:#f2b134">420 boxes</b></span></p><small>Adi hal: gündə 20 qutu × 21 gün = 420 qutu</small></div>
<div class="ph" style="border-left-color:#e0565b"><p>😱 Worst case<br><span {S}>25 boxes a day × 28 days = <b style="color:#f2b134">700 boxes</b></span></p><small>Ən pis hal: gündə 25 qutu × 28 gün = 700 qutu (1 həftə gecikmə)</small></div>
<div class="calc" style="border-top-color:#f2b134"><p>700 − 420 = 280 boxes of safety stock</p><small>Ehtiyat stok: 280 qutu</small></div>
<div class="note">💡 A simple method: (max. daily usage × max. lead time) − (average daily usage × average lead time)<span class="az">(maks. günlük istifadə × maks. tədarük müddəti) − (orta günlük istifadə × orta tədarük müddəti)</span></div>''',
f'''<div class="tag">Not for everything · Hər mal üçün yox</div>
<div class="ph" style="border-left-color:#e0565b"><p>🔴 Critical, long lead time: MORE<br><span {S}>Work stops without it, and it comes by sea.</span></p><small>Kritik mal, uzun tədarük müddəti: daha çox saxlayın</small></div>
<div class="ph"><p>🟡 Regular, local supplier: A LITTLE<br><span {S}>Cover the holiday days: 31 December – 4 January.</span></p><small>Adi mal, yerli təchizatçı: bayram günlərini əhatə edin</small></div>
<div class="ph" style="border-left-color:#2bc4a0"><p>🟢 Slow, easy to buy: NONE<br><span {S}>Order it when you need it.</span></p><small>Az işlənən, asan tapılan mal: lazım olanda sifariş edin</small></div>
<div class="note">💸 Too much stock also costs you: cash, space and expired goods.<span class="az">Artıq stok da xərcdir: dondurulmuş pul, anbar yeri, vaxtı keçən mallar.</span></div>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>Procurement &amp; Supply Fundamentals<span class="az">Satınalma və Təchizatın Əsasları</span></h2>
<p class="lead" style="font-size:38px">How much to order, when and from whom, step by step. Based on my book “Procurement and Supply in 20 Steps”.<span class="az">Nə qədər, nə vaxt və kimdən sifariş etməli, addım-addım. “Satınalma və Təchizat 20 addımda” kitabıma əsaslanır.</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">For beginners · no experience needed<span class="az">Yeni başlayanlar üçün · təcrübə tələb olunmur</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']
build('stock-count-words',eng,'10 words for your stock count 📦','İnventarizasiya üçün 10 ingiliscə söz')
build('safety-stock',fund,'How much safety stock? 🚢','Nə qədər ehtiyat stok lazımdır?')
