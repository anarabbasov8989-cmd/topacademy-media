# 8 Dec 2026: Fundamentals "Year-end stock count: 5 tips" + English for SC "Out-of-office replies"
import os
from playwright.sync_api import sync_playwright
from PIL import Image
ROOT='/home/claude/topacademy-media'
SCR='/tmp/claude-0/-home-claude-topacademy-media/aa42e15e-ecfd-5049-b65f-29c4c9d14411/scratchpad'
src=open(f'{ROOT}/templates/carousel_4x5.html').read()
HEAD=src[:src.index('<section')].replace('</style>','''
.ph{background:#13294b;border-radius:16px;padding:20px 28px;margin-top:18px;border-left:8px solid #f2b134}
.ph p{font-size:34px;font-weight:700;line-height:1.22}.ph small{display:block;font-size:26px;color:#8fb3d1;margin-top:6px;font-weight:500}
.ph i{font-style:normal;color:#f2b134;font-weight:800;margin-right:12px}
.mail{background:#f4f7fb;color:#0b1b33;border-radius:18px;padding:28px 34px;margin-top:26px;font-size:28px;line-height:1.4}
.mail .sub{font-weight:800;border-bottom:2px solid #d5dde8;padding-bottom:12px;margin-bottom:14px}
.mail b{color:#1a7f6a}
.note{margin-top:24px;background:#13294b;border-left:8px solid #2bc4a0;border-radius:14px;padding:20px 26px;font-size:29px;line-height:1.3;font-weight:600}
.note .az{display:block;font-size:25px;margin-top:6px}
.calc{background:#13294b;border-radius:18px;padding:26px 30px;margin-top:22px;border-top:8px solid #2bc4a0}
.calc p{font-size:36px;font-weight:800}.calc small{display:block;font-size:26px;color:#8fb3d1;margin-top:8px;font-weight:500}
.calc .ex{font-size:30px;font-weight:600;color:#f2b134;margin-top:12px}
</style>''')
BR='<div class="brand"><span class="logo"><i>TA</i>TOP ACADEMY</span><span class="web">topacademy.az</span></div>'
def foot(i,n): return f'<div class="foot"><span><b>Anar Abbasov</b> · Lead Instructor, Top Academy</span><span><b>topacademy.az</b> · {i}/{n}</span></div>'
def tips(L,s): return ''.join(f'<div class="ph"><p><i>{s+i}</i>{a}</p><small>{b}</small></div>' for i,(a,b) in enumerate(L))

# ---------- Fundamentals: year-end stock count ----------
T1=[("Plan the date and the cut-off.<br><span style='font-weight:500;font-size:29px'>Stop receipts and issues while you count.</span>","Tarixi və cut-off-u planlayın: sayım zamanı mədaxil və məxaric dayanır."),
("Clean and label first.<br><span style='font-weight:500;font-size:29px'>Tidy the shelves, tag every location.</span>","Əvvəlcə səliqə: rəfləri təmizləyin, hər yeri etiketləyin."),
("Count in pairs, count blind.<br><span style='font-weight:500;font-size:29px'>Counters don't see the system quantity.</span>","Cüt-cüt sayın: sayanlar sistemdəki rəqəmi görmür.")]
T2=[("Recount the big differences.<br><span style='font-weight:500;font-size:29px'>High-value items and large variances first.</span>","Böyük fərqləri yenidən sayın: əvvəlcə bahalı mallar."),
("Find the cause, then act.<br><span style='font-weight:500;font-size:29px'>Write off damaged stock, fix the process, update reorder levels.</span>","Səbəbi tapın: zədəli malı silin, prosesi düzəldin, sifariş səviyyələrini yeniləyin.")]
stock=[
'''<div class="tag">Procurement &amp; Supply Fundamentals · December</div><h1 style="font-size:100px">Year-end stock count 📦<span class="az">İlin sonu inventarizasiyası</span></h1>
<p class="lead">5 tips to count it right in December, and order right in January<span class="az">Dekabrda düzgün sayın, yanvarda düzgün sifariş edin: 5 məsləhət</span></p><div class="swipe">Swipe →</div>''',
f'<div class="tag">Before &amp; during · Əvvəl və zamanı</div>{tips(T1,1)}',
f'<div class="tag">After the count · Sayımdan sonra</div>{tips(T2,4)}<div class="note">📅 Lunar New Year begins 6 Feb 2027 and Asian factories close around it. Your count shows what to order before then. (Source: C.H. Robinson)<span class="az">Çin Yeni ili 6 fevral 2027-də başlayır, Asiya fabrikləri bağlanır. Sayım nəyi vaxtında sifariş etməli olduğunuzu göstərir.</span></div>',
'''<div class="tag">2 numbers to report · 2 rəqəm</div>
<div class="calc"><p>Variance = counted − system</p><small>Fərq = sayılan − sistemdəki</small><div class="ex">System 120 · counted 112 → variance −8</div></div>
<div class="calc"><p>Stock accuracy = lines with no variance ÷ lines counted</p><small>Dəqiqlik = fərqsiz mövqelər ÷ sayılan mövqelər</small><div class="ex">480 of 500 lines match → 96%</div></div>
<div class="note">💡 A variance is a symptom. The cause is usually a process: wrong receipt, unrecorded issue, damage.<span class="az">Fərq əlamətdir. Səbəb adətən prosesdədir: səhv qəbul, qeydə alınmayan məxaric, zədə.</span></div>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>Procurement &amp; Supply Fundamentals<span class="az">Satınalma və Təchizatın Əsasları</span></h2>
<p class="lead" style="font-size:38px">Based on my book “Procurement and Supply in 20 Steps” 📘<span class="az">“Satınalma və Təchizat 20 addımda” kitabım əsasında</span></p>
<p class="lead" style="font-size:36px;margin-top:30px">For beginners · no experience needed<span class="az">Yeni başlayanlar üçün · təcrübə tələb olunmur</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']

# ---------- English for SC: out-of-office replies ----------
P=[("Thank you for your email. I am out of the office from [date] to [date].","Məktubunuz üçün təşəkkür edirəm. [tarix] – [tarix] ofisdə deyiləm."),
("I will be back in the office on Monday, 4 January.","4 yanvar, bazar ertəsi ofisə qayıdacağam."),
("I will have limited access to email during this time.","Bu müddətdə e-poçta çıxışım məhduddur."),
("For urgent matters, please contact [name] at [email].","Təcili məsələlər üçün [ad] ilə [e-poçt] ünvanında əlaqə saxlayın."),
("I will reply to your email as soon as I return.","Qayıdan kimi məktubunuza cavab verəcəyəm.")]
X=[("I am out of office.","I am out of the office.","Cümlədə “the” lazımdır"),
("I will answer you after holidays.","I will reply when I return on 4 January.","Dəqiq tarix yazın"),
("I am on vacation until 3 January.","I will be back on 4 January.","“until 3” = 3-də qayıdır, yoxsa 4-də? 🤔")]
xs=''.join(f'<div class="ph" style="border-left-color:#e0565b"><p style="color:#e0565b;font-size:32px">❌ {a}</p><p style="margin-top:8px">✅ {b}</p><small>{c}</small></div>' for a,b,c in X)
ooo=[
'''<div class="tag">English for Supply Chain · December</div><h1 style="font-size:96px">Out of office? Say it clearly ✈️<span class="az">Ofisdə yoxam: aydın yazın</span></h1>
<p class="lead">5 phrases for your holiday auto-reply, so suppliers know exactly when you're back<span class="az">Bayram avtomatik cavabı üçün 5 ifadə: təchizatçı nə vaxt qayıdacağınızı dəqiq bilsin</span></p><div class="swipe">Swipe →</div>''',
f'<div class="tag">01 · 5 phrases · 5 ifadə</div>{tips(P,1)}',
f'<div class="tag">02 · Avoid these · Bunlardan qaçın</div>{xs}<div class="note">💡 Always write the day you are <u>back</u>, not the last day you are away.<span class="az">Həmişə qayıtdığınız günü yazın, sonuncu tətil gününü yox.</span></div>',
'''<div class="tag">03 · Copy this auto-reply · Kopyalayın</div>
<div class="mail"><div class="sub">Subject: Out of the office, back on 4 January</div>
Thank you for your email. I am out of the office and <b>will have limited access to email</b>. <b>I will be back in the office on Monday, 4 January.</b><br><br><b>For urgent matters, please contact</b> Aysel Mammadova at purchasing@company.az.<br><br><b>I will reply to your email as soon as I return.</b><br><br>Best regards,<br>Kamran</div>
<div class="note">📥 Got their auto-reply? Send urgent orders to the backup contact, not into the void 😅<span class="az">Onların avtomatik cavabını aldınız? Təcili sifarişi ehtiyat əlaqəyə göndərin.</span></div>''',
'''<div class="tag">Starts in December · Dekabrda başlayır</div>
<h2>English for Supply Chain<span class="az">Təchizat Zənciri üçün İngilis Dili</span></h2>
<p class="lead" style="font-size:38px">✉️ Supplier emails · 🤝 Negotiations · 📞 Calls &amp; meetings<span class="az">Yazışmalar · Danışıqlar · Zənglər və görüşlər</span></p>
<p class="lead" style="font-size:36px;margin-top:30px">Groups of 5–10 · online or in-centre · certificate<span class="az">5–10 nəfərlik qruplar · onlayn və ya mərkəzdə · sertifikat</span></p>
<div class="pill">📩 Message me to join · Qoşulmaq üçün yazın</div>
<p style="font-size:32px;margin-top:26px;font-weight:700">🌐 topacademy.az · 📱 +994 77 542 67 36</p>''']

def build(name,slides,st_en,st_az):
    d=f'{ROOT}/posts/2026-12-08/{name}'; os.makedirs(d,exist_ok=True); os.chdir(d); n=len(slides)
    open(f'{name}.html','w').write(HEAD+''.join(f'<section class="s">{BR}{b}{foot(i+1,n)}</section>' for i,b in enumerate(slides))+'</body></html>')
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg=b.new_page(viewport={"width":1080,"height":1350}); pg.goto(f"file://{d}/{name}.html"); pg.wait_for_timeout(700)
        for i,e in enumerate(pg.query_selector_all("section"),1): e.screenshot(path=f"{name}-{i}.png")
        pg2=b.new_page(viewport={"width":1080,"height":1920})
        pg2.set_content(f'''<html><body style="margin:0;width:1080px;height:1920px;background:#0b1b33;font-family:Inter;color:#fff;position:relative">
<div style="position:absolute;top:56px;left:96px;right:96px;display:flex;justify-content:space-between;align-items:center;font-size:26px">
<span style="display:flex;align-items:center;gap:14px;font-weight:800;letter-spacing:3px"><i style="display:inline-block;width:38px;height:38px;border-radius:9px;background:#f2b134;color:#0b1b33;font-style:normal;font-size:20px;text-align:center;line-height:38px;letter-spacing:0">TA</i>TOP ACADEMY</span>
<span style="border:2px solid #f2b134;color:#f2b134;padding:8px 20px;border-radius:30px;font-weight:700;background:#13294b">topacademy.az</span></div>
<div style="position:absolute;top:170px;width:100%;text-align:center"><div style="font-size:62px;font-weight:700">{st_en}</div>
<div style="font-size:42px;color:#8fb3d1;margin-top:18px;font-weight:500">{st_az}</div></div>
<img src="data:image/png;base64,{__import__('base64').b64encode(open(f'{d}/{name}-1.png','rb').read()).decode()}" style="position:absolute;left:100px;top:380px;width:880px;height:1100px">
<div style="position:absolute;top:1530px;width:100%;text-align:center"><div style="font-size:50px;font-weight:700;color:#f2b134">Enrolment open · Qeydiyyat açıqdır</div>
<div style="font-size:42px;margin-top:24px;font-weight:500">topacademy.az &nbsp;·&nbsp; +994 77 542 67 36</div>
<div style="font-size:30px;margin-top:40px;color:#8fb3d1"><b style="color:#fff">Anar Abbasov</b> · Lead Instructor, Top Academy</div></div></body></html>''')
        pg2.wait_for_timeout(500); pg2.screenshot(path=f"{name}-story.png")
        b.close()
    ims=[Image.open(f"{name}-{i}.png").convert("RGB") for i in range(1,n+1)]
    ims[0].save(f"{name}.pdf",save_all=True,append_images=ims[1:])
    w=Image.new('RGB',(1080*3,1350*2),'#000'); [w.paste(im,((i%3)*1080,(i//3)*1350)) for i,im in enumerate(ims)]
    st=Image.open(f"{name}-story.png").resize((759,1350)); w.paste(st,(2*1080+160,1350))
    w.resize((1620,1350)).save(f'{SCR}/{name}_check.png')
    os.remove(f'{name}.html')

build('stock-count',stock,'Year-end stock count 📦','İlin sonu inventarizasiyası: 5 məsləhət')
build('out-of-office',ooo,'Out-of-office replies ✈️','Ofisdə yoxam: aydın yazın')
