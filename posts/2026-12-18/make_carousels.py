import sys
exec(open('/home/claude/topacademy-media/posts/2026-12-18/_base.py').read())
S="style='font-weight:500;font-size:30px'"
SRC='<p style="font-size:24px;color:#8fb3d1;margin-top:16px">'
# ---------- English for SC: invoice queries ----------
eng=[
'''<div class="tag">English for Supply Chain</div><h1 style="font-size:100px">🧾 The invoice doesn’t match the PO. What do you write?<span class="az">Faktura sifarişlə uyğun gəlmir. Nə yazmalı?</span></h1>
<p class="lead">6 English phrases to fix it before the year ends.<span class="az">İl bitməmiş problemi həll etmək üçün 6 ingiliscə ifadə.</span></p><div class="swipe">Swipe →</div>''',
f'''<div class="tag">Explain the problem · Problemi izah edin</div>{tips([
("“I’m writing about invoice 2291 for PO 4512.”","2291 nömrəli faktura (4512 nömrəli sifariş) barədə yazıram."),
("“The unit price on the invoice is 12.50 AZN, but the PO says 11.80 AZN.”","Fakturada vahid qiymət 12,50 AZN-dir, sifarişdə isə 11,80 AZN."),
("“We received 180 units, not 200. Could you check your records?”","Biz 200 yox, 180 ədəd qəbul etmişik. Qeydlərinizi yoxlaya bilərsinizmi?")],1)}
<div class="note">⏰ Why now? Finance closes the year, and Azerbaijan’s New Year break is 31 December – 4 January.<span class="az">Maliyyə ili bağlayır, Yeni il tətili isə 31 dekabr – 4 yanvar arasıdır.</span></div>
{SRC}Source: APA, 30 November 2026</p>''',
f'''<div class="tag">Ask for a fix · Həll istəyin</div>{tips([
("“Could you please send us a credit note for the difference?”","Fərq üçün bizə kredit-nota göndərə bilərsinizmi?"),
("“Could you issue a corrected invoice by 28 December?”","28 dekabra qədər düzəldilmiş faktura təqdim edə bilərsinizmi?"),
("“Once we receive it, we will process the payment.”","Onu alan kimi ödənişi həyata keçirəcəyik.")],4)}
<div class="note">💡 Words to know: <b>discrepancy</b> = uyğunsuzluq · <b>credit note</b> = kredit-nota (the supplier reduces what you owe)<span class="az">Uyğunsuzluğu e-poçtla yazın: zəng sürətlidir, e-məktub sübutdur.</span></div>''',
'''<div class="tag">3 mistakes · 3 səhv</div>
<div class="ph" style="border-left-color:#e0565b;margin-top:14px"><p style="font-size:31px">❌ “Your invoice is wrong.”<br>✅ “There seems to be a discrepancy in the invoice.”</p></div>
<div class="ph" style="border-left-color:#e0565b;margin-top:14px"><p style="font-size:31px">❌ “Please send new invoice.”<br>✅ “Could you please send a corrected invoice?”</p></div>
<div class="ph" style="border-left-color:#e0565b;margin-top:14px"><p style="font-size:31px">❌ “We pay after you correct.”<br>✅ “We will pay once we receive the corrected invoice.”</p></div>
<div class="mail" style="font-size:26px"><div class="sub">Subject: Invoice 2291 / PO 4512: price difference</div>Hello Mark,<br>Thank you for invoice 2291. <b>There seems to be a discrepancy</b>: the unit price is 12.50 AZN, but PO 4512 says 11.80 AZN.<br><b>Could you please send a corrected invoice</b> by 28 December? We will process the payment as soon as we receive it.<br>Best regards,<br>Leyla</div>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>English for Supply Chain<span class="az">Təchizat Zənciri üçün İngilis Dili</span></h2>
<p class="lead" style="font-size:38px">Write clear emails to suppliers and finance, and solve problems politely, in English.<span class="az">Təchizatçılara və maliyyəyə aydın e-məktublar yazın, problemləri ingiliscə nəzakətlə həll edin.</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">Groups of 5–10 · online and in-centre · certificate<span class="az">5–10 nəfərlik qruplar · onlayn və mərkəzdə · sertifikat</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']
# ---------- Fundamentals: plan backwards from the holidays ----------
def step(n,date,txt,az,col='#2bc4a0'):
    return f'<div class="ph" style="border-left-color:{col};margin-top:12px;padding:14px 26px"><p style="font-size:32px"><i>{n}</i>{date}</p><small style="font-size:25px">{txt} · {az}</small></div>'
fund=[
'''<div class="tag">Procurement &amp; Supply Fundamentals</div><h1 style="font-size:100px">⏪ Need it in January? Plan backwards from the holidays.<span class="az">Yanvarda lazımdır? Bayramlardan geriyə doğru planlaşdırın.</span></h1>
<p class="lead">5 steps to find your real order date.<span class="az">Real sifariş tarixinizi tapmaq üçün 5 addım.</span></p><div class="swipe">Swipe →</div>''',
f'''<div class="tag">Why now · Niyə indi?</div>
<div class="ph"><p>🇦🇿 New Year break: 31 Dec – 4 Jan</p><small>Azerbaijan: 5 days off, back on 5 January (APA, 30 Nov) · Yeni il tətili</small></div>
<div class="ph"><p>🏮 Lunar New Year: 6 February 2027</p><small>Factories across Asia close · Asiyada fabriklər bağlanır</small></div>
<div class="ph" style="border-left-color:#e0565b"><p>⏰ “A missed departure could place your cargo into a busier January shipping window.”</p><small>C.H. Robinson, 3 December 2026 · Gecikən yük yanvarın sıxlığına düşə bilər</small></div>
<div class="note">🚢 Xeneta (11 Dec): expect poor schedule reliability “well into next year”.<span class="az">Gəmi qrafiklərindəki gecikmələr gələn ilə də keçəcək.</span></div>''',
f'''<div class="tag">5 steps, backwards · 5 addım, geriyə</div>{tips([
("Need date","When must it be on the shelf? · Mal rəfdə nə vaxt olmalıdır?"),
("− Receiving and inspection","Count, check, store · Qəbul və yoxlama"),
("− Transport + a buffer for delays","Gecikmələr üçün ehtiyat günlər"),
("− Holiday closures","Supplier, carrier, customs, your warehouse · Bayram bağlanmaları"),
("− Supplier lead time = ORDER DATE","Tədarük müddəti = SİFARİŞ TARİXİ")],1)}''',
f'''<div class="tag">Example · Nümunə</div>
{step('🎯','20 January: goods needed in Baku','need date','lazım olan tarix','#f2b134')}
{step('−2','18 January','receiving and inspection','qəbul və yoxlama')}
{step('−10','8 January','transport','daşınma')}
{step('−4','4 January: but the supplier is closed!','buffer for delays','gecikmə ehtiyatı')}
{step('🎄','30 December: last shipping day','supplier closed 31 Dec – 4 Jan','təchizatçı bağlıdır','#e0565b')}
{step('−7','23 December: ORDER DATE','supplier lead time 7 days','tədarük müddəti','#f2b134')}
<div class="note" style="margin-top:16px">Without the holiday: order by 28 December. With it: 23 December. The holiday costs you 5 days.<span class="az">Bayramı unutsanız, 5 gün itirirsiniz.</span></div>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>Procurement &amp; Supply Fundamentals<span class="az">Satınalma və Təchizatın Əsasları</span></h2>
<p class="lead" style="font-size:38px">How much to order, when and from whom, step by step. Based on my book “Procurement and Supply in 20 Steps”.<span class="az">Nə qədər, nə vaxt və kimdən sifariş etməli, addım-addım. “Satınalma və Təchizat 20 addımda” kitabıma əsaslanır.</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">For beginners · no experience needed<span class="az">Yeni başlayanlar üçün · təcrübə tələb olunmur</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']
build('invoice-queries',eng,'Invoice doesn’t match? 6 phrases 🧾','Faktura uyğun gəlmir? 6 ingiliscə ifadə')
build('plan-backwards',fund,'Plan backwards from the holidays ⏪','Bayramlardan geriyə planlaşdırın')
