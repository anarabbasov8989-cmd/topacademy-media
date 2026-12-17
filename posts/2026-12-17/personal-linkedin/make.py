import sys; sys.path.insert(0, '/home/claude/topacademy-media/templates')
from personal_cips_card import card, pdf
D='/home/claude/topacademy-media/posts/2026-12-17/personal-linkedin/'
N=lambda x:f'<span class="n">{x}</span>'
S=[
dict(head='What is CIPS?<br><em>The complete guide.</em>', az='CIPS nədir? Tam bələdçi: səviyyələr və imtahanlar.', size=88,
 rows=[('🏛️','Chartered Institute of Procurement &amp; Supply','The professional body for procurement and supply'),
  ('🌍','60,000+ members in 150+ countries','Across all industries and sectors'),
  ('🎓','5 qualifications: Level 2 to Level 6','From complete beginner to strategic leader'),
  ('🏅','The goal: MCIPS','The globally recognised standard for the profession')], source='Source: cips.org'),
dict(head='The 5 levels', az='5 səviyyə: modullar və tövsiyə olunan müddət', size=76,
 rows=[(N(2),'Certificate','<b>5 modules</b> · up to 12 months · new to the profession'),
  (N(3),'Advanced Certificate','<b>5 modules</b> · up to 12 months · already in an operational role'),
  (N(4),'Diploma','<b>8 modules</b> · about 12 months · 2+ years in business'),
  (N(5),'Advanced Diploma','<b>8 modules</b> · 12–15 months · after Level 4'),
  (N(6),'Professional Diploma','<b>7 modules</b> · 12–15 months · senior professionals')], source='Recommended study times. Source: cips.org'),
dict(head='What will you learn?', az='Nə öyrənəcəksiniz?', size=76,
 rows=[('🧱','Levels 2–3: the foundations','Inventory, logistics, ethics, contract administration'),
  ('🤝','Level 4: the core toolkit','Contracts, negotiation, sourcing, supplier relationships'),
  ('🛡️','Level 5: managing risk and people','Teams, supply chain risk, contracts and finance'),
  ('♟️','Level 6: strategy','Leadership, commercial strategy, global supply chains')],
 note='From “How do I place an order?” to “How should we buy for the next 5 years?”', source='Based on the module lists on cips.org'),
dict(head='How do the exams work?', az='İmtahanlar necə keçirilir?', size=72,
 rows=[('💻','All exams are computer-based','One exam for each module, so you move step by step'),
  ('☑️','Objective response: 70% to pass','You choose the right answers (Levels 4–6)'),
  ('✍️','Constructed response: 50% to pass','You write essay-style answers (Levels 4–6)'),
  ('📅','Up to 6 exam series a year','January*, March, May, July, September*, November')],
 note='Plan your modules around the exam dates, not the other way round.', source='*Objective response exams only. Source: cips.org'),
dict(head='What do you get?', az='Nə qazanırsınız?', size=76,
 rows=[(N(4),'Diploma Member','Level 4 = first year of an undergraduate degree'),
  (N(5),'Associate Member','One step away from the final level'),
  (N(6),'Eligible to apply for MCIPS','Level 6 = an honours degree'),
  ('💼','An advantage when you apply for jobs','Over 52% of employers request MCIPS or study towards it')],
 note='MCIPS = Levels 4, 5 and 6 + at least 3 years in a responsible procurement role', source='Equivalent UK academic level. Sources: cips.org; CIPS Salary Guide 2025'),
dict(head='Where should you start?', az='Haradan başlamalısınız?', size=76,
 rows=[('🌱','“I’m new to procurement.”','Start at <b>Level 2</b>'),
  ('📦','“I already work in an operational role.”','Look at <b>Level 3</b>'),
  ('📈','“I have 2+ years of business experience.”','You may be ready for <b>Level 4</b>'),
  ('🎓','“I have a degree. Can I skip to Level 5?”','No. <b>Level 4</b> is the highest starting point')],
 note='Not sure? Send me your job title and years of experience. I’ll help you find your level.', source='Source: cips.org'),
dict(head='3 myths about CIPS', az='CIPS haqqında 3 mif', size=76,
 rows=[('❌','“It’s only for buyers.”','✅ Logistics, warehouse and contract teams use it too'),
  ('❌','“It’s only useful in the UK.”','✅ CIPS has members in more than 150 countries'),
  ('❌','“Procurement is just getting a discount.”','✅ It is also about quality, risk, contracts and ethics')],
 note='💬 What else would you like to know about CIPS? Ask me in the comments.<br>📩 Want to study? WhatsApp +994 77 542 67 36', source='CIPS Approved Study Centre'),
]
out=[]
for i,s in enumerate(S,1):
    f=f'{D}cips-with-anar-01-{i}.png'; card(f,1,page=f'{i}/{len(S)}'+(' · Swipe →' if i==1 else ''),**s); out.append(f)
pdf(out,D+'cips-with-anar-01.pdf')
from PIL import Image
W=Image.new('RGB',(540*4,675*2)); [W.paste(Image.open(f).resize((540,675)),((i%4)*540,(i//4)*675)) for i,f in enumerate(out)]
W.save('/tmp/claude-0/-home-claude-topacademy-media/2f6a2de5-b10f-5b03-b57c-e73abf18a7f2/scratchpad/p.png')
