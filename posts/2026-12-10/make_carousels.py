exec(open('/home/claude/topacademy-media/posts/2026-12-10/_base.py').read())

# ---------- CIPS: year-end supplier performance review ----------
K1=[("OTIF: On Time In Full<br><span style='font-weight:500;font-size:29px'>Orders delivered on time AND complete ÷ all orders</span>","Vaxtında və tam çatdırılan sifarişlər ÷ bütün sifarişlər"),
("Quality<br><span style='font-weight:500;font-size:29px'>% of deliveries rejected, returned or reworked</span>","Rədd edilən, qaytarılan və ya düzəldilən çatdırılmaların faizi"),
("Price vs contract<br><span style='font-weight:500;font-size:29px'>Did every invoice match the agreed price?</span>","Hər faktura razılaşdırılmış qiymətə uyğun idimi?")]
K2=[("Lead time reliability<br><span style='font-weight:500;font-size:29px'>Promised days vs actual days</span>","Vəd edilən gün sayı ilə faktiki gün sayı"),
("Responsiveness<br><span style='font-weight:500;font-size:29px'>How fast they answer and fix problems</span>","Nə qədər tez cavab verir və problemi həll edir")]
SC=[("Delivery (OTIF, lead time)","30%"),("Quality","30%"),("Cost (price vs contract)","20%"),("Service (responsiveness)","20%")]
sc=''.join(f'<div class="ph" style="padding:12px 24px;margin-top:10px;display:flex;justify-content:space-between"><p style="font-size:31px">{a}</p><p style="font-size:31px;color:#f2b134">{b}</p></div>' for a,b in SC)
kpi=[
'''<div class="tag">CIPS · Year-end review</div><h1 style="font-size:100px">Rate your suppliers before 2027 📊<span class="az">2027-dən əvvəl təchizatçılarınızı qiymətləndirin</span></h1>
<p class="lead">Contracts renew in January. Decide with numbers, not feelings: 5 KPIs that matter.<span class="az">Müqavilələr yanvarda yenilənir. Hisslərlə yox, rəqəmlərlə qərar verin: 5 əsas göstərici.</span></p><div class="swipe">Swipe →</div>''',
f'<div class="tag">5 KPIs · 5 göstərici</div>{tips(K1,1)}{tips(K2,4)}',
'''<div class="tag">Example · Nümunə</div>
<div class="calc"><p>OTIF = 46 ÷ 50 orders = 92%</p><small>50 orders this year, 46 arrived on time and complete.<br>Bu il 50 sifariş, 46-sı vaxtında və tam gəlib.</small></div>
<div class="calc" style="border-top-color:#e0565b"><p>Not counted as OTIF ❌</p><small>On time but 90 of 100 units · Complete but 3 days late<br>Vaxtında, amma 100-dən 90 ədəd · Tam, amma 3 gün gec</small></div>
<div class="note">💡 One rule: agree how you measure BEFORE you measure. Share it with the supplier.<span class="az">Ölçməzdən ƏVVƏL necə ölçəcəyinizi razılaşdırın və təchizatçıya bildirin.</span></div>''',
f'''<div class="tag">Simple scorecard · Sadə qiymət kartı</div>{sc}
<div class="calc" style="margin-top:20px;padding:18px 30px"><p style="font-size:30px">🟢 85+ &nbsp;Keep and grow · Saxla, inkişaf etdir</p><p style="font-size:30px;margin-top:8px">🟡 70–84 &nbsp;Improvement plan · Təkmilləşmə planı</p><p style="font-size:30px;margin-top:8px">🔴 under 70 &nbsp;Look for alternatives · Alternativ axtar</p></div>
<p style="font-size:24px;color:#8fb3d1;margin-top:16px">Weights and bands are an example: set your own · Çəkilər nümunədir, özünüz müəyyən edin</p>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>CIPS Level 2 at Top Academy<span class="az">Top Academy-də CIPS 2-ci səviyyə</span></h2>
<p class="lead" style="font-size:38px">Learn to choose, measure and manage suppliers the professional way. First module L2M1 starts in December.<span class="az">Təchizatçını peşəkar şəkildə seçməyi, ölçməyi və idarə etməyi öyrənin. İlk modul L2M1 dekabrda başlayır.</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">🎓 CIPS Approved Study Centre<span class="az">CIPS tərəfindən təsdiqlənmiş tədris mərkəzi</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']

# ---------- English for SC: negotiating January price increases ----------
P1=[("“Could you share the cost breakdown behind this increase?”","Bu artımın xərc bölgüsünü paylaşa bilərsinizmi?"),
("“Which index is the fuel surcharge linked to?”","Yanacaq əlavəsi hansı indeksə bağlıdır?"),
("“Our contract fixes prices until 31 March. We expect the current price until then.”","Müqavilə qiyməti 31 marta qədər sabitləyir. O vaxta qədər cari qiyməti gözləyirik.")]
P2=[("“Could we split the increase: half in January, half in July?”","Artımı bölə bilərikmi: yarısı yanvarda, yarısı iyulda?"),
("“If we commit to 12 months of volume, can you hold the price?”","12 aylıq həcm öhdəliyi versək, qiyməti saxlaya bilərsinizmi?"),
("“Please confirm the new prices in writing before we update our POs.”","Sifarişləri yeniləməzdən əvvəl yeni qiymətləri yazılı təsdiqləyin.")]
BL=[("“Your price is too expensive.”","“This is above our budget for 2027.”"),
("“We can't accept this!”","“This doesn't work for us yet. Can we look at options?”"),
("“Give us discount.”","“Is there any flexibility on the price?”")]
bl=''.join(f'<div class="ph" style="border-left-color:#e0565b;padding:14px 24px;margin-top:12px"><p style="font-size:30px;color:#e0565b;text-decoration:line-through">{a}</p><p style="font-size:32px;color:#2bc4a0;margin-top:6px">✓ {b}</p></div>' for a,b in BL)
eng=[
'''<div class="tag">English for Supply Chain · January prices</div><h1 style="font-size:96px">“Prices go up from 1 January.” Now what? 📈<span class="az">“1 yanvardan qiymətlər artır.” İndi nə?</span></h1>
<p class="lead">6 polite English phrases to question, negotiate and confirm a price increase.<span class="az">Qiymət artımını soruşmaq, danışıqlar aparmaq və təsdiqləmək üçün 6 nəzakətli ifadə.</span></p><div class="swipe">Swipe →</div>''',
f'<div class="tag">Ask and check · Soruşun və yoxlayın</div>{tips(P1,1)}',
f'<div class="tag">Negotiate and confirm · Danışın və təsdiqləyin</div>{tips(P2,4)}',
f'<div class="tag">Too blunt → professional · Kobud → peşəkar</div>{bl}<div class="note">💡 Be firm on the facts, soft on the words.<span class="az">Faktlarda qətiyyətli, sözlərdə yumşaq olun.</span></div>',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>English for Supply Chain<span class="az">Təchizat zənciri üçün ingilis dili</span></h2>
<p class="lead" style="font-size:38px">Emails, calls and negotiations with foreign suppliers: real phrases for real work 🤝<span class="az">Xarici təchizatçılarla yazışma, zəng və danışıqlar: real iş üçün real ifadələr</span></p>
<p class="lead" style="font-size:34px;margin-top:26px">Groups of 5–10 · online and in-centre · certificate<span class="az">5–10 nəfərlik qruplar · onlayn və mərkəzdə · sertifikat</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']

build('supplier-review',kpi,'Rate your suppliers before 2027 📊','Təchizatçını 5 göstəricilə qiymətləndirin')
build('price-increase',eng,'“Prices go up from 1 January.” 📈','Qiymət artımı: 6 ingiliscə ifadə')
