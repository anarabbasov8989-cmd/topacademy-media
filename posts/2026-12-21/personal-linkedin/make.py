import sys; sys.path.insert(0, '/home/claude/topacademy-media/templates')
from personal_cips_card import card, pdf
D='/home/claude/topacademy-media/posts/2026-12-21/personal-linkedin/'
U='Source: cips.org, Level 4 Diploma in Procurement and Supply'
S=[
dict(head='Inside CIPS Level 4: <em>8 modules, 8 real jobs</em>', az='CIPS 4-cü səviyyənin içində: 8 modul, 8 real iş', size=76,
 rows=[('📚','8 compulsory modules, 60 credits','You pass each module’s exam to get the Diploma'),
  ('⏳','About 12 months','CIPS recommends allowing 12 months for all eight'),
  ('🎓','Equivalent to the first year of a degree','An Ofqual-regulated qualification'),
  ('💼','For people with 2+ years of business experience','The highest level you can start CIPS at')], source=U),
dict(head='Modules 1–2: <em>the big picture and the need</em>', az='1–2-ci modullar: ümumi mənzərə və ehtiyac', size=72,
 rows=[('1️⃣','L4M1 Scope and Influence of Procurement and Supply','12 credits, start here. At work: showing your manager how buying affects cost, quality and risk'),
  ('2️⃣','L4M2 Defining Business Need','At work: turning “we need a big tree” into a clear specification with sizes, standards and KPIs')], source=U+' · L4M1 module page'),
dict(head='Modules 3–5: <em>contracts, ethics, negotiation</em>', az='3–5-ci modullar: müqavilə, etika, danışıqlar', size=72,
 rows=[('3️⃣','L4M3 Commercial Contracting','At work: checking price clauses, delivery terms and what happens when a supplier is late'),
  ('4️⃣','L4M4 Ethical and Responsible Sourcing','At work: a supplier offers you a gift in December. What do you do?'),
  ('5️⃣','L4M5 Commercial Negotiation','At work: the supplier announces +12% from 1 January. You prepare a target, a limit and an alternative')], source=U),
dict(head='Modules 6–8: <em>suppliers, assets, practice</em>', az='6–8-ci modullar: təchizatçılar, aktivlər, təcrübə', size=72,
 rows=[('6️⃣','L4M6 Supplier Relationships','At work: an annual supplier review that leads to real improvement, not only a score'),
  ('7️⃣','L4M7 Whole Life Asset Management','At work: the cheaper forklift costs more over 5 years in fuel, repairs and downtime'),
  ('8️⃣','L4M8 Procurement and Supply in Practice','12 credits, take it last. It joins modules 1–7 in one workplace context')], source=U+' · L4M8 module page'),
dict(head='How the exams work', az='İmtahanlar necə keçir?', size=84,
 rows=[('💻','All computer-based','Two formats at Level 4'),
  ('☑️','Objective response: 70% to pass','You choose the answers'),
  ('✍️','Constructed response: 50% to pass','Essay-style answers. L4M1 and L4M8: 3 hours, 4 questions'),
  ('🕒','Plan about 10 hours of study per credit','600 hours of total qualification time for the Diploma')], source=U),
dict(head='My advice: <em>one module at a time</em>', az='Məsləhətim: hər dəfə bir modul', size=80,
 rows=[('🧭','Start with L4M1, finish with L4M8','As CIPS recommends'),
  ('📝','Bring your own work into every answer','Your specifications, contracts and suppliers are your best examples'),
  ('📅','Book the exam when you book the course','A date turns a plan into progress')],
 note='💬 Which module would help you most at work right now? Tell me in the comments.', source='CIPS Approved Study Centre · Top Academy, Baku'),
]
out=[]
for i,s in enumerate(S,1):
    f=f'{D}cips-with-anar-04-{i}.png'; card(f,4,page=f'{i}/{len(S)}'+(' · Swipe →' if i==1 else ''),**s); out.append(f)
pdf(out,D+'cips-with-anar-04.pdf')
from PIL import Image
W=Image.new('RGB',(540*3,675*2)); [W.paste(Image.open(f).resize((540,675)),((i%3)*540,(i//3)*675)) for i,f in enumerate(out)]
W.save('/tmp/claude-0/-home-claude-topacademy-media/efd107ca-3262-56d5-92ee-41034ca13e8f/scratchpad/p4.png')
