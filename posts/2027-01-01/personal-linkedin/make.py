import sys; sys.path.insert(0, '/home/claude/topacademy-media/templates')
from personal_cips_card import card, pdf
D='/home/claude/topacademy-media/posts/2027-01-01/personal-linkedin/'
SCR='/tmp/claude-0/-home-claude-topacademy-media/24df4946-7bb1-5875-a543-8fbc037ad9a0/scratchpad/'
C='.r{padding:13px 24px;margin-top:11px}'
S1='Source: cips.org Intelligence Hub, Procurement KPIs'
S2='Source: cips.org Intelligence Hub, How to manage suppliers performance?'
S=[
dict(head='Supplier KPIs:<br><em>measure what<br>really matters</em>', az='Təchizatçı KPI-ları: vacib olanı ölçün', size=64, css=C,
 rows=[('📏','KPIs, in CIPS words','Metrics to “measure, analyse and monitor the performance of procurement and supply activities”'),
  ('🏭','Inside and outside','Within the function, and “across suppliers”'),
  ('📄','Start in the contract','CIPS: targets you monitor should be “initially agreed in the contract”'),
  ('🧭','Today','5 KPIs to know, SMART targets, the CIPS 5 stages, 3 mistakes')],
 source=S1+'; '+S2),
dict(head='5 supplier KPIs <em>CIPS lists</em>', az='CIPS-in sadaladığı 5 KPI', size=74, css=C,
 rows=[('✅','On-time-in-full (OTIF)','On the delivery date, no short shipments or quality defects'),
  ('⏱️','Supplier lead time','From the supplier receiving the order to shipping it'),
  ('🧾','Variance','Price paid vs price quoted; disputed invoices vs all invoices'),
  ('💰','Cost reduction and cost avoidance','Savings you see, and future costs you avoided'),
  ('🙂','Soft indicators','Ethics, professional relationships, cultural fit')],
 source=S1+'; '+S2),
dict(head='Make it <em>SMART</em>', az='KPI SMART olmalıdır', size=84, css=C,
 rows=[('🎯','Specific, measurable, achievable, relevant, time-bound','CIPS: effective KPIs “should always be SMART”'),
  ('✏️','Define what good looks like','CIPS example: “95% of lines confirmed delivered, with no defects”'),
  ('🧗','Stretch, but realistic','If the target is unrealistic, “it may never be achieved”'),
  ('🪶','Keep it simple','“Overcomplicated KPIs will be difficult to manage”')],
 source=S1),
dict(head='The 5 stages <em>CIPS lists</em>', az='CIPS-in 5 mərhələsi', size=78, css=C,
 rows=[('1️⃣','Define the KPIs','Linked to strategy, critical success factors and the contract'),
  ('2️⃣','Measure the supplier against them','Objective data: lead times, quality, pricing compliance'),
  ('3️⃣','Analyse the buyer-supplier relationship','Relationship KPIs are qualitative and “can add significant value”'),
  ('4️⃣','Identify areas for improvement','Benchmarks, targets, incentives'),
  ('5️⃣','Ongoing monitoring','Not once a year: keep watching')],
 source=S1),
dict(head='Example: <em>a packaging supplier</em>', az='Nümunə: qablaşdırma təchizatçısı', size=70, css=C,
 rows=[('📦','KPI 1: OTIF','Target: 95% of order lines on time, in full, no defects'),
  ('⏱️','KPI 2: lead time','Target: shipped within the lead time agreed in the contract'),
  ('🧾','KPI 3: invoice accuracy','Target: invoices match the PO price'),
  ('🤝','KPI 4: relationship','How fast they respond to problems; share the scorecard and agree actions')],
 note='Illustrative example, not a real supplier', source='CIPS with Anar · built on the CIPS KPI guidance'),
dict(head='3 mistakes <em>I see often</em>', az='Ən çox gördüyüm 3 səhv', size=74, css=C,
 rows=[('📊','20 KPIs for one supplier','Nobody tracks them. A few that matter beat many that nobody reads'),
  ('🤐','KPIs the supplier never saw','CIPS: suppliers benefit from access to the same information used to evaluate them'),
  ('🙈','Only your side of the story','CIPS: include the supplier’s experience of working with you; they may face obstacles')],
 note='💬 Which supplier KPI do you track most?', source='CIPS with Anar · based on cips.org KPI and supplier performance pages'),
]
out=[]
for i,s in enumerate(S,1):
    f=f'{D}cips-with-anar-16-{i}.png'; card(f,16,page=f'{i}/{len(S)}'+(' · Swipe →' if i==1 else ''),**s); out.append(f)
pdf(out,D+'cips-with-anar-16.pdf')
from PIL import Image
W=Image.new('RGB',(540*3,675*2)); [W.paste(Image.open(f).resize((540,675)),((i%3)*540,(i//3)*675)) for i,f in enumerate(out)]
W.save(SCR+'p16.png')
