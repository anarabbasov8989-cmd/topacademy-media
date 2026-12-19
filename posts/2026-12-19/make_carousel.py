exec(open('/home/claude/topacademy-media/posts/2026-12-19/_base.py').read())
SRC='<p style="font-size:24px;color:#8fb3d1;margin-top:16px">'
def row(n,a,b,col='#2bc4a0'):
    return f'<div class="ph" style="border-left-color:{col};margin-top:12px;padding:14px 26px"><p style="font-size:32px"><i>{n}</i>{a}</p><small style="font-size:25px">{b}</small></div>'
# ---------- Fundamentals: plan the New Year peak ----------
fund=[
'''<div class="tag">Procurement &amp; Supply Fundamentals</div><h1 style="font-size:96px">🎄 The New Year peak: how much should you order?<span class="az">Yeni il pik dövrü: nə qədər sifariş etməli?</span></h1>
<p class="lead">“Same as last month” is the wrong answer. 5 steps to plan seasonal demand.<span class="az">“Keçən ayki qədər” səhv cavabdır. Mövsümi tələbi planlaşdırmaq üçün 5 addım.</span></p><div class="swipe">Swipe →</div>''',
f'''<div class="tag">Why it’s tricky · Niyə çətindir?</div>
<div class="ph"><p>📈 Demand jumps for 1–2 weeks</p><small>Juice, sweets, fruit, gifts, decorations · Tələb 1–2 həftəlik kəskin artır</small></div>
<div class="ph"><p>🗓️ Then suppliers close</p><small>Azerbaijan’s New Year break: 31 Dec – 4 Jan (APA, 30 Nov) · Sonra təchizatçılar bağlanır</small></div>
<div class="ph" style="border-left-color:#e0565b"><p>📦 Order too little: empty shelves at the peak</p><small>Az sifariş: ən vacib günlərdə boş rəflər</small></div>
<div class="ph" style="border-left-color:#e0565b"><p>🗑️ Order too much: seasonal stock nobody wants on 2 January</p><small>Çox sifariş: 2 yanvarda heç kimə lazım olmayan mövsümi mal</small></div>''',
f'''<div class="tag">5 steps · 5 addım</div>{tips([
("Start from the same weeks last year","Not last month · Keçən ayın yox, keçən ilin eyni həftələri"),
("Find the seasonal index: peak ÷ normal week","Mövsümi indeks: pik həftə ÷ adi həftə"),
("Adjust for this year","Promotions, prices, new shops, the calendar · Bu ilin dəyişiklikləri"),
("Cover the closure after the peak","Stock until the supplier reopens · Təchizatçı açılana qədər ehtiyat"),
("Agree it with the supplier now","Quantities, delivery slots, returns of unsold items · İndi razılaşın")],1)}''',
f'''<div class="tag">Example: juice in a Baku shop · Nümunə</div>
{row('📊','Normal week: 400 · last year’s New Year week: 1,000','adi həftə 400 · keçən ilin bayram həftəsi 1 000','#8fb3d1')}
{row('×2.5','Seasonal index: 1,000 ÷ 400 = 2.5','mövsümi indeks')}
{row('+10%','Promotion this year: 400 × 2.5 × 1.1 = 1,100','bu il aksiya var')}
{row('+170','Closure cover: supplier back on 5 Jan','2–4 Jan: 3 days × ~57 a day · təchizatçı 5 yanvarda açılır')}
{row('−150','Already in stock','anbarda var')}
{row('🛒','ORDER: 1,100 + 170 − 150 = 1,120 bottles','SİFARİŞ: 1 120 şüşə','#f2b134')}
<div class="note" style="margin-top:16px">Order “a normal week” (400) and the shelf is empty in the middle of the peak week.<span class="az">Adi həftə qədər (400) sifariş etsəniz, rəf pik həftənin ortasında boşalacaq.</span></div>
{SRC}Illustrative example · Nümunə şərtidir</p>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>Procurement &amp; Supply Fundamentals<span class="az">Satınalma və Təchizatın Əsasları</span></h2>
<p class="lead" style="font-size:38px">Forecasts, stock and orders, step by step. Based on my book “Procurement and Supply in 20 Steps”.<span class="az">Proqnoz, ehtiyat və sifariş, addım-addım. “Satınalma və Təchizat 20 addımda” kitabıma əsaslanır.</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">For beginners · no experience needed<span class="az">Yeni başlayanlar üçün · təcrübə tələb olunmur</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']
build('new-year-peak',fund,'How much to order for New Year? 🎄','Yeni il üçün nə qədər sifariş etməli?')
