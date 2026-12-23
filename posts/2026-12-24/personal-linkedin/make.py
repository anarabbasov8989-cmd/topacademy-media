import sys; sys.path.insert(0, '/home/claude/topacademy-media/templates')
from personal_cips_card import card, pdf
D='/home/claude/topacademy-media/posts/2026-12-24/personal-linkedin/'
N=lambda x:f'<span class="n">{x}</span>'
S=[
dict(head='Level 2, 3 or 4?<br><em>Where to start CIPS?</em>', az='2, 3, yoxsa 4-cü səviyyə? Haradan başlamalı?', size=76,
 rows=[(N(2),'Certificate','<b>5 modules</b> · 18 credits · about 180 hours'),
  (N(3),'Advanced Certificate','<b>5 modules</b> (4 core + 1 elective) · 30 credits · about 300 hours'),
  (N(4),'Diploma','<b>8 modules</b> · 60 credits · about 600 hours'),
  ('🧭','The rule','Start where your experience is today, not where you want to be')], source='Total qualification time. Source: cips.org'),
dict(head='Level 2: <em>the foundations</em>', az='2-ci səviyyə: əsaslar', size=70, css='.r{padding:14px 24px;margin-top:12px}',
 rows=[('1️⃣','L2M1 Introducing Procurement &amp; Supply','6 credits: what buyers do and why it matters'),
  ('2️⃣','L2M2 Procurement and Supply Operations','Types of organisations, contracting basics, pricing methods'),
  ('3️⃣','L2M3 Stakeholder Relationships','Working with users, finance, the warehouse and suppliers'),
  ('4️⃣','L2M4 Systems Technology','The systems behind orders, stock and payments'),
  ('5️⃣','L2M5 Inventory, Logistics and Expediting','Stock, transport and chasing deliveries')],
 source='For people new to procurement · up to 12 months recommended · cips.org'),
dict(head='Level 3: <em>running operations</em>', az='3-cü səviyyə: əməliyyatları idarə etmək', size=70, css='.r{padding:14px 24px;margin-top:12px}',
 rows=[('1️⃣','L3M1 Procurement and Supply Environments','Public, private and not-for-profit; the rules around you'),
  ('2️⃣','L3M2 Ethical Procurement and Supply','Doing the right thing when nobody checks'),
  ('3️⃣','L3M3 Contract Administration','Keeping a contract working after it is signed'),
  ('4️⃣','L3M4 Team Dynamics and Change','Working in and leading small teams'),
  ('➕','Choose 1 elective','L3M5 Socially Responsible Procurement, or L3M6 Socially Responsible Warehousing and Distribution')],
 source='All modules 6 credits · up to 12 months recommended · cips.org'),
dict(head='Level 4: <em>the professional toolkit</em>', az='4-cü səviyyə: peşəkar alətlər', size=76,
 rows=[('📚','8 compulsory modules, 60 credits','From L4M1 Scope and Influence to L4M8 Procurement and Supply in Practice'),
  ('🤝','Contracts, negotiation, sourcing, suppliers','The core skills of a buyer’s daily work'),
  ('🎓','Equivalent to the first year of a degree','And the first step towards MCIPS'),
  ('💼','For people with 2+ years of business experience','The highest level you can start CIPS at')],
 source='About 12 months recommended · cips.org'),
dict(head='Which one is <em>yours?</em>', az='Sizə hansı uyğundur?', size=76, css='.r{padding:12px 24px;margin-top:10px}',
 rows=[('🌱','“I’m new, or I want to move into procurement.”','→ <b>Level 2</b>'),
  ('📦','“I already place orders, chase deliveries, run stock.”','→ <b>Level 3</b>'),
  ('📈','“I have 2+ years and I handle suppliers or contracts.”','→ <b>Level 4</b>'),
  ('🎓','“I have a degree. Can I skip to Level 5?”','→ No. <b>Level 4</b> is the highest starting point')],
 note='Not sure? Send me your job title and years of experience. I’ll suggest a level.', source='Starting points: cips.org'),
dict(head='Planning for 2027?<br><em>3 facts to know</em>', az='2027-ni planlayırsınız? 3 fakt', size=80,
 rows=[('📅','6 exam opportunities a year','So you can take one module at a time'),
  ('⏱️','About 10 hours of study per credit','A 6-credit module ≈ 60 hours. Plan your evenings honestly'),
  ('🔄','Level 2 syllabus update in 2027','Current syllabus: last exam series September 2027. Updated syllabus from November 2027')],
 note='💬 Which level are you at, or which one are you aiming for? Tell me in the comments.', source='Source: cips.org (Level 2 and Level 3 qualification pages)'),
]
out=[]
for i,s in enumerate(S,1):
    f=f'{D}cips-with-anar-09-{i}.png'; card(f,9,page=f'{i}/{len(S)}'+(' · Swipe →' if i==1 else ''),**s); out.append(f)
pdf(out,D+'cips-with-anar-09.pdf')
from PIL import Image
W=Image.new('RGB',(540*3,675*2)); [W.paste(Image.open(f).resize((540,675)),((i%3)*540,(i//3)*675)) for i,f in enumerate(out)]
W.save('/tmp/claude-0/-home-claude-topacademy-media/e49b4c93-bfa3-5d46-aab1-74a0f0f17692/scratchpad/p9.png')
