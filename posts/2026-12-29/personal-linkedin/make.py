import sys; sys.path.insert(0, '/home/claude/topacademy-media/templates')
from personal_cips_card import card, pdf
D='/home/claude/topacademy-media/posts/2026-12-29/personal-linkedin/'
SCR='/tmp/claude-0/-home-claude-topacademy-media/679db386-64dc-512f-a4e4-811c00cb5720/scratchpad/'
C='.r{padding:13px 24px;margin-top:11px}'
SRC='Source: cips.org Intelligence Hub, Make or buy, you decide'
S=[
dict(head='Make or buy?<br><em>The decision behind<br>every supplier</em>', az='Özümüz edək, yoxsa alaq?', size=62, css=C,
 rows=[('🏭','Make: produce it or do it in house','Your people, your equipment, your control'),
  ('🛒','Buy: procure it from an external supplier','Their capacity, their expertise, a contract'),
  ('⚖️','CIPS weighs it on 3 pillars','Business strategy · risks · economic factors'),
  ('💡','Cost is the main reason to buy, but not the only one','A cheap “buy” can still be the wrong choice')],
 source=SRC),
dict(head='Pillar 1: <em>business strategy</em>', az='1-ci sütun: biznes strategiyası', size=74, css=C,
 rows=[('⭐','How strategically important is it?','Critical to your performance → a reason to make'),
  ('🧠','Is it one of your core competencies?','If not, a specialist may do it better → buy'),
  ('🏁','The competitive environment','Today, and how it may change in the future')],
 note='Ask first: is this what our company is known for?', source=SRC),
dict(head='Pillar 2: <em>risks</em>', az='2-ci sütun: risklər', size=80, css=C,
 rows=[('🚚','Supplier reliability','Can they deliver on time, every time, also in a crisis?'),
  ('✅','Quality assurance','Who checks quality, and how, when you no longer make it?'),
  ('🌍','Political or environmental instability','Routes, borders, weather, sanctions, disasters')],
 note='In house you hold more control; with a supplier you share it.', source=SRC),
dict(head='Pillar 3: <em>economic factors</em>', az='3-cü sütun: iqtisadi amillər', size=74, css=C,
 rows=[('🔢','Make: production cost per unit + capacity','Equipment and people may cost more than a third party'),
  ('🧾','Buy: purchase price + total cost','Shipping and handling, more stock, admin, quality control'),
  ('🏦','Impact on capital','Money tied up in machines is money not spent elsewhere'),
  ('📉','Achievable savings','Real numbers, not the hope of a lower price')],
 source=SRC),
dict(head='Example: <em>company canteen</em>', az='Nümunə: şirkət yeməkxanası', size=78, css=C,
 rows=[('⭐','Strategy','Cooking is not a core competence of a logistics company → leans to buy'),
  ('🚚','Risk','One caterer for 300 lunches a day: what is plan B if they fail?'),
  ('🔢','Economics','Own kitchen: equipment, cooks, food stock vs a price per meal + checks'),
  ('🤝','Decision','Buy, with a clear specification, KPIs and a back-up supplier')],
 note='Same questions, different company, different answer.', source='Illustrative example, using the CIPS 3 pillars'),
dict(head='3 mistakes <em>I see often</em>', az='Ən çox gördüyüm 3 səhv', size=74, css=C,
 rows=[('💸','Comparing only the price','Add freight, stock, admin and quality checks: the total cost'),
  ('🔒','Outsourcing what makes you special','Never give away a core competence just to save money'),
  ('🗓️','Deciding once, forever','Review it when volumes, prices or risks change')],
 note='💬 Make or buy: which decision would you change in your company? Tell me in the comments.', source='CIPS with Anar · based on cips.org Make or buy, you decide'),
]
out=[]
for i,s in enumerate(S,1):
    f=f'{D}cips-with-anar-13-{i}.png'; card(f,13,page=f'{i}/{len(S)}'+(' · Swipe →' if i==1 else ''),**s); out.append(f)
pdf(out,D+'cips-with-anar-13.pdf')
from PIL import Image
W=Image.new('RGB',(540*3,675*2)); [W.paste(Image.open(f).resize((540,675)),((i%3)*540,(i//3)*675)) for i,f in enumerate(out)]
W.save(SCR+'p13.png')
