import sys; sys.path.insert(0,'/home/claude/fun')
from lib import *
V={}
# V1 invoice / 3-way match
V['faktura']=[
(3.4,f'''<div class="hook"><div class="e pop">🧾</div><h1 class="up" {d(.3)}>Faktura<br><em>gəldi…</em></h1><p class="en up" {d(.8)}>The invoice has arrived…</p><p class="up" {d(1.3)} style="font-size:42px;font-weight:700;margin-top:30px">Maliyyədən zəng gəlir 😬</p></div>''',''),
(11.0,chat('Maliyyə · Finance','💼','#7fa8ff',[
 ("boss",0.5,"Bu fakturanı ödəyə bilmərik ❌","We can't pay this invoice"),
 ("me",2.1,"Niyə? 😳","Why?"),
 ("boss",3.5,"Sifarişdə 100 ədəd, fakturada 120 ədəd var.","PO says 100, invoice says 120."),
 ("boss big",5.6,"Anbar isə 80 ədəd qəbul edib! 🤯","And the warehouse received 80!"),
 ("me",8.2,"Təchizatçıya zəng edirəm… 📞🫠","Calling the supplier…")]),'chatpad'),
(3.2,f'''<div class="q"><div class="e pop">😂</div><h1 class="up" {d(.3)}>Tanış gəlir?</h1><p class="en up" style="animation-delay:.6s;font-size:48px;margin-top:20px">Sound familiar?</p></div>''',''),
(6.5,f'''<div class="h up">3 sənəd, 1 həqiqət:<br><span style="color:#f2b134">3-tərəfli uyğunlaşdırma</span><span class="en">3 documents, 1 truth: the three-way match</span></div>
<div class="pt up" {d(1.2)}><i>📄</i><div><b>Sifariş (PO)</b><small>What we ordered</small></div></div>
<div class="pt up" {d(1.8)}><i>📦</i><div><b>Qəbul aktı (GRN)</b><small>What we received</small></div></div>
<div class="pt up" {d(2.4)}><i>🧾</i><div><b>Faktura</b><small>What we're billed for</small></div></div>
<p class="up" {d(3.2)} style="font-size:40px;font-weight:700;margin-top:34px;text-align:center">Üçü uyğun gəlmirsə, ödəniş yoxdur ✋<span class="en" style="display:block;font-size:30px;margin-top:8px">No match, no payment.</span></p>''','center'),
(6.5,cta(1),'center')]
# V2 by vs until (English course)
V['until']=[
(3.4,f'''<div class="hook"><div class="e pop">💸</div><h1 class="up" {d(.3)}>Bir söz,<br><em>böyük fərq</em></h1><p class="en up" {d(.8)}>One word, big difference</p><p class="up" {d(1.3)} style="font-size:42px;font-weight:700;margin-top:30px">English for Supply Chain 🇬🇧</p></div>''',''),
(11.0,chat('Foreign Supplier','🧔','#ff8a3d',[
 ("me",0.5,"I will pay you until Friday. 👍","Cümə gününə qədər ödəyəcəm"),
 ("boss",2.2,"Great! So you'll pay me EVERY DAY until Friday? 🤑💰","Əla! Yəni cüməyə qədər hər gün ödəyəcəksiniz?"),
 ("me",4.4,"No!! I meant BY Friday! 😱","Yox! Ən gec cüməyə qədər demək istədim!"),
 ("boss big",6.6,"Too late. Invoices already sent 😎","Gec oldu, fakturalar artıq göndərilib"),
 ("me",8.8,"…I need an English course 🫠","…Mənə ingilis dili kursu lazımdır")]),'chatpad'),
(6.5,f'''<div class="h up">BY vs UNTIL<span class="en">Ən çox edilən səhvlərdən biri</span></div>
<div class="pt up" {d(1.0)}><i>⏰</i><div><b>by Friday</b><small>ən gec cümə günü (deadline)</small></div></div>
<div class="pt up" {d(1.7)} style="animation-delay:1.7s;border-left-color:#e0565b"><i>🔁</i><div><b>until Friday</b><small>cüməyə qədər davamlı (continuously)</small></div></div>
<p class="up" {d(2.6)} style="font-size:40px;font-weight:700;margin-top:34px;text-align:center">✅ We will pay <span style="color:#f2b134">by</span> Friday.<span class="en" style="display:block;font-size:30px;margin-top:8px">Ödənişi ən gec cümə günü edəcəyik.</span></p>''','center'),
(6.5,cta(2),'center')]
# V3 expectation vs reality tender (cartoon)
exp_scene=office(screen='10 təklif ✅',h=900,td=None,sweat=False,smile=True,phone=False,screen_col='#9be7c4')
real_scene=office(screen='1 təklif…',h=900,td=1.0,tn=8,sweat=True,phone=False,clock_fast=True,screen_col='#ffb3b3')
inset=f'<div class="pop" style="animation-delay:2.6s;position:absolute;right:20px;bottom:20px;width:230px;height:230px;border-radius:50%;overflow:hidden;border:8px solid #f2b134;background:#57c1ff;z-index:3"><svg width="230" height="230" viewBox="-115 -95 230 230">{person(0,0,1.1,"#ff8a3d","#1f1f1f",glasses=True,headonly=True,td=2.9,tn=10)}</svg></div>'
V['tender']=[
(3.4,f'''<div class="hook"><div class="e pop">📢</div><h1 class="up" {d(.3)}>Tender elan<br><em>etdik!</em></h1><p class="en up" {d(.8)}>We launched a tender!</p><p class="up" {d(1.3)} style="font-size:42px;font-weight:700;margin-top:30px">Gözlənti vs Reallıq 😂</p></div>''',''),
(5.0,f'''<div class="cap up">Gözlənti: 😌<span class="en">Expectation:</span></div><div class="panel pop" {d(.3)}>{exp_scene}
<div class="bub pop" style="animation-delay:1.2s;left:30px;top:30px">10 təklif! Ən yaxşısını seçəcəm 😎<small>10 bids! I'll pick the best one</small></div></div>''','stack mid'),
(6.4,f'''<div class="cap up">Reallıq: 😅<span class="en">Reality:</span></div><div class="panel pop" {d(.3)}>{real_scene}
<div class="bub r pop" style="animation-delay:.9s;left:30px;top:30px">Son gün, 23:59… cəmi 1 təklif 🫠<small>Last day, 23:59… only 1 bid</small></div>{inset}
<div class="bub y pop" style="animation-delay:3.0s;right:40px;bottom:330px">Qiymət? Telefonda deyərəm 😎<small>Price? I'll tell you on the phone</small></div></div>''','stack mid'),
(6.5,f'''<div class="h up">Yaxşı tender<br><span style="color:#f2b134">təsadüf deyil.</span><span class="en">A good tender is not luck.</span></div>
<div class="pt up" {d(1.2)}><i>🔍</i><div><b>Bazar araşdırması</b><small>Find more suppliers first</small></div></div>
<div class="pt up" {d(1.8)}><i>📋</i><div><b>Aydın spesifikasiya</b><small>Clear specification</small></div></div>
<div class="pt up" {d(2.4)}><i>⏳</i><div><b>Kifayət qədər vaxt</b><small>Enough time to bid</small></div></div>''','center'),
(6.5,cta(1),'center')]
# V4 types of buyers
def typecard(n,emoji,name,en,line,len_,shirt,hair,glasses=False,extra=''):
    face=f'<svg width="500" height="500" viewBox="-200 -130 400 400">{person(0,0,1.25,shirt,hair,glasses=glasses,td=0.9,tn=10)}</svg>'
    return (len_,f'''<div class="tag up">Satınalmaçı növləri · Types of buyers</div>
<div style="position:relative;align-self:center;margin-top:40px"><div class="pop" style="animation-delay:.2s;width:500px;height:500px;border-radius:50%;background:#13294b;border:8px solid #f2b134;overflow:hidden;display:flex;align-items:center;justify-content:center">{face}</div><div class="pop" style="animation-delay:.7s;position:absolute;right:-10px;bottom:10px;font-size:130px">{emoji}</div></div>
<div class="h up" style="animation-delay:.6s;text-align:center;margin-top:40px">#{n} {name}<span class="en">{en}</span></div>
<div class="bub pop" style="animation-delay:1.1s;position:relative;align-self:center;margin-top:36px;text-align:center">{line[0]}<small>{line[1]}</small></div>''','center')
V['types']=[
(3.4,f'''<div class="hook"><div class="e pop">🕵️</div><h1 class="up" {d(.3)}>Satınalmaçı<br><em>növləri</em></h1><p class="en up" {d(.8)}>Types of buyers</p><p class="up" {d(1.3)} style="font-size:42px;font-weight:700;margin-top:30px">Siz hansısınız? 👇</p></div>''',''),
typecard(1,'🏹','Endirim ovçusu','The discount hunter',('İlk təklifə həmişə: “Çox bahadır!” 😤','Always replies “Too expensive!” to the first offer'),4.2,'#2bc4a0','#3b2a1e'),
typecard(2,'🧙','Excel sehrbazı','The Excel wizard',('VLOOKUP olmadan nəfəs ala bilmir 📊','Can\'t breathe without VLOOKUP'),4.2,'#7fa8ff','#1f1f1f',glasses=True),
typecard(3,'🦸','Son dəqiqə qəhrəmanı','The last-minute hero',('Hər sifariş “TƏCİLİ”dir 🔥','Every order is “URGENT”'),4.2,'#e0565b','#6b4a2f'),
typecard(4,'🎯','Strateji satınalmaçı','The strategic buyer',('Planlayır, riski idarə edir, dəyər yaradır ✅','Plans, manages risk, creates value'),4.6,'#f2b134','#3b2a1e'),
(3.6,f'''<div class="q"><div class="e pop">👇</div><h1 class="up" {d(.3)} style="font-size:110px">Siz hansısınız?</h1><p class="en up" style="animation-delay:.6s;font-size:48px;margin-top:20px">Which one are you? Tell us in the comments!</p><p class="up" style="animation-delay:1.2s;font-size:42px;font-weight:700;margin-top:40px;color:#f2b134">4-cü olmağı biz öyrədirik 😉</p></div>''',''),
(6.5,cta(0),'center')]
import json
for name,sc in V.items():
    build(f'/home/claude/fun/{name}.html',sc)
