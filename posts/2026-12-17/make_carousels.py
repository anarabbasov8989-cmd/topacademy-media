import sys
exec(open('/home/claude/topacademy-media/posts/2026-12-17/_base.py').read())
S="style='font-weight:500;font-size:30px'"
# ---------- English for SC: phone phrases ----------
eng=[
'''<div class="tag">English for Supply Chain</div><h1 style="font-size:104px">📞 One call before the holidays can save your order.<span class="az">Bayramdan əvvəl bir zəng sifarişinizi xilas edə bilər.</span></h1>
<p class="lead">6 phone phrases to confirm a delivery.<span class="az">Çatdırılmanı təsdiqləmək üçün 6 telefon ifadəsi.</span></p><div class="swipe">Swipe →</div>''',
f'''<div class="tag">Start the call · Zəngə başlayın</div>{tips([
("“Hello, this is Leyla from ABC Company. I’m calling about PO 4512.”","Salam, mən ABC şirkətindən Leylayam. 4512 nömrəli sifarişlə bağlı zəng edirəm."),
("“Could you confirm the delivery date, please?”","Çatdırılma tarixini təsdiq edə bilərsinizmi?"),
("“What is your last delivery day before the holidays?”","Bayramdan əvvəl son çatdırılma gününüz nə vaxtdır?")],1)}
<div class="note">📅 Why ask? In 18 EU markets, only 11 to 13 of the 15 weekdays from 21 December to 8 January are delivery days.<span class="az">21 dekabr – 8 yanvar: 15 iş günündən yalnız 11–13-ü çatdırılma günüdür (18 Aİ bazarı).</span></div>
<p style="font-size:24px;color:#8fb3d1;margin-top:16px">Source: WAPI, via The Loadstar, 9 October 2026</p>''',
f'''<div class="tag">Make it certain · Dəqiqləşdirin</div>{tips([
("“Let me read that back to you: 200 boxes, Wednesday 23 December.”","İcazə verin, təkrar edim: 200 qutu, 23 dekabr, çərşənbə."),
("“Who can we contact if there is a problem during the holidays?”","Bayramda problem olsa, kiminlə əlaqə saxlaya bilərik?"),
("“Could you confirm that by email today, please?”","Bunu bu gün e-poçtla təsdiq edə bilərsinizmi?")],4)}
<div class="note">💡 A call is fast. An email is proof. Always do both.<span class="az">Zəng sürətlidir, e-məktub isə sübutdur. Hər ikisini edin.</span></div>''',
'''<div class="tag">3 mistakes · 3 səhv</div>
<div class="ph" style="border-left-color:#e0565b;margin-top:14px"><p style="font-size:31px">❌ “I am Leyla from ABC.”<br>✅ “This is Leyla from ABC.”</p></div>
<div class="ph" style="border-left-color:#e0565b;margin-top:14px"><p style="font-size:31px">❌ “I call you about order.”<br>✅ “I’m calling about our order.”</p></div>
<div class="ph" style="border-left-color:#e0565b;margin-top:14px"><p style="font-size:31px">❌ “Say me the date, please.”<br>✅ “Could you tell me the date, please?”</p></div>
<div class="mail"><div class="sub">Subject: PO 4512: delivery on 23 December</div>Hello Mark,<br>Thank you for your time on the phone today. <b>As we discussed</b>, you will deliver 200 boxes on <b>Wednesday 23 December</b>.<br>Could you please <b>reply to confirm</b>?<br>Best regards,<br>Leyla</div>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>English for Supply Chain<span class="az">Təchizat Zənciri üçün İngilis Dili</span></h2>
<p class="lead" style="font-size:38px">Practise real calls, emails and negotiations, so you can pick up the phone with confidence.<span class="az">Real zənglər, e-məktublar və danışıqlar üzərində məşq edin, telefonu əminliklə götürün.</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">Groups of 5–10 · online and in-centre · certificate<span class="az">5–10 nəfərlik qruplar · onlayn və mərkəzdə · sertifikat</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']
# ---------- CIPS: why employers ask for MCIPS ----------
NUM,NUM_EN,NUM_AZ,SRC=('52%','Over 52% of employers request MCIPS, or studying towards it, when recruiting','İşəgötürənlərin 52%-dən çoxu işə qəbulda MCIPS və ya ona doğru təhsil istəyir','CIPS Procurement &amp; Supply Salary Guide 2025 (cips.org)')
cips=[
'''<div class="tag">CIPS · Career 2027</div><h1 style="font-size:112px">Why do employers ask for “MCIPS”? 🎓<span class="az">İşəgötürənlər niyə “MCIPS” istəyir?</span></h1>
<p class="lead">4 reasons, and how to start in 2027.<span class="az">4 səbəb və 2027-də necə başlamalı.</span></p><div class="swipe">Swipe →</div>''',
f'''<div class="tag">The number · Rəqəm</div>
<div class="calc" style="border-top-color:#f2b134;text-align:center;padding:44px 34px"><p style="font-size:210px;line-height:1;color:#f2b134;letter-spacing:-6px">{NUM}+</p><p style="font-size:38px;margin-top:22px">{NUM_EN}</p><small style="font-size:29px">{NUM_AZ}</small></div>
<div class="note">👀 Read the small print: “or studying towards it”. You don’t need to finish before you stand out.<span class="az">Diqqət: “və ya ona doğru təhsil”. Seçilmək üçün sona çatmağı gözləməyə ehtiyac yoxdur.</span></div>
<p style="font-size:24px;color:#8fb3d1;margin-top:18px">Source: {SRC}</p>''',
f'''<div class="tag">What it tells them · Nə deyir?</div>{tips([
("📚 You know the method<br><span "+S+">Sourcing, contracts, negotiation, supplier management</span>","Metodu bilirsiniz: mənbə seçimi, müqavilə, danışıqlar, təchizatçı idarəetməsi"),
("🛠️ You have done the job<br><span "+S+">At least 3 years in a responsible procurement role</span>","İşi görmüsünüz: satınalmada ən azı 3 il məsuliyyətli vəzifə"),
("⚖️ You follow a code<br><span "+S+">CIPS members sign up to its Code of Conduct</span>","Etik qaydalara əməl edirsiniz: CIPS Davranış Kodeksi"),
("🌍 You speak the same language<br><span "+S+">One standard that international companies recognise</span>","Eyni dildə danışırsınız: beynəlxalq şirkətlərin tanıdığı standart")],1)}''',
f'''<div class="tag">Your route · Sizin yolunuz</div>
<div class="ph" style="border-left-color:#2bc4a0"><p>🟢 New to procurement<br><span {S}>Level 2 → Level 3, then Level 4</span></p><small>Yeni başlayanlar: 2-ci və 3-cü səviyyə, sonra 4-cü</small></div>
<div class="ph"><p>🟡 2+ years of business experience<br><span {S}>Level 4: the journey to MCIPS begins here</span></p><small>2+ il iş təcrübəsi: MCIPS yolu 4-cü səviyyədən başlayır</small></div>
<div class="ph" style="border-left-color:#e0565b"><p>🏅 MCIPS<br><span {S}>Levels 4, 5 and 6 + at least 3 years in a responsible role</span></p><small>4, 5 və 6-cı səviyyələr + ən azı 3 il məsuliyyətli vəzifə</small></div>
<div class="note">📝 CV tip: write “CIPS Level 2, in progress”. Use the letters MCIPS only after CIPS awards them.<span class="az">CV-də “CIPS Level 2, in progress” yazın. MCIPS hərflərini yalnız CIPS verəndən sonra istifadə edin.</span></div>
<p style="font-size:24px;color:#8fb3d1;margin-top:16px">Source: cips.org</p>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>CIPS Level 2 at Top Academy<span class="az">Top Academy-də CIPS 2-ci səviyyə</span></h2>
<p class="lead" style="font-size:38px">Your first step: module L2M1. Taught in Baku by a practitioner with real supply chain experience.<span class="az">İlk addımınız: L2M1 modulu. Bakıda, real təchizat zənciri təcrübəsi olan müəllimlə.</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">🎓 CIPS Approved Study Centre<span class="az">CIPS tərəfindən təsdiqlənmiş tədris mərkəzi</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']
build('phone-phrases',eng,'6 phone phrases for buyers 📞','Bayramdan əvvəl sifarişi təsdiqləyin')
build('why-mcips',cips,'Why employers want MCIPS 🎓','İşəgötürənlər niyə MCIPS istəyir?')
