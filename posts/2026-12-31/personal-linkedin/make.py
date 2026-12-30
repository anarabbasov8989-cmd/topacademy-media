import sys; sys.path.insert(0, '/home/claude/topacademy-media/templates')
from personal_cips_card import card, pdf
D='/home/claude/topacademy-media/posts/2026-12-31/personal-linkedin/'
SCR='/tmp/claude-0/-home-claude-topacademy-media/47b5964d-adf5-5d7d-9578-b4b8f089ae8b/scratchpad/'
C='.r{padding:13px 24px;margin-top:11px}'
SRC='Source: cips.org Intelligence Hub, Supplier relationship management'
SRC2='Source: CIPS Knowledge, Supplier Relationship Management (cips.org)'
S=[
dict(head='Supplier relationship<br>management: <em>not every<br>supplier is a partner</em>', az='Hər təchizatçı tərəfdaş deyil', size=60, css=C,
 rows=[('🤝','SRM, in CIPS words','“The management and maintenance of the relationship between a buyer and supplier”'),
  ('⚖️','How close?','It “depends on the criticality of the goods or services” bought'),
  ('📄','Contract management is part of it','CIPS: “one essential aspect of SRM is efficient and fair contract management”'),
  ('🧭','Today','The spectrum, who deserves a close relationship, 5 steps, 3 mistakes')],
 source=SRC),
dict(head='The CIPS <em>relationship<br>spectrum</em>', az='Münasibətlər spektri', size=74, css=C,
 rows=[('⬅️','Low commitment','Adversarial · arm’s-length · transactional: price-focused'),
  ('↔️','In the middle','Moderate · bespoke · single source · outsourced'),
  ('➡️','High commitment','Strategic · collaborative · partnership · co-destiny'),
  ('📈','The rule','Closer relationships where goods or services carry higher value or risk')],
 source=SRC),
dict(head='Who gets a <em>close<br>relationship?</em>', az='Kimə yaxın münasibət lazımdır?', size=74, css=C,
 rows=[('🎯','Only a few','CIPS: deep relationships “only” with strategic suppliers or suppliers of critical high-risk/high-value goods or services'),
  ('⏳','Why so few?','Because of “the amount of time and resources required”'),
  ('🧩','Link to Kraljic (#14)','Strategic quadrant → partnership. Routine → keep it simple and efficient'),
  ('📦','Manage per product or service','CIPS: at the product/service level, not at company level')],
 source=SRC+'; CIPS Knowledge paper'),
dict(head='5 steps CIPS <em>lists</em>', az='CIPS-in 5 addımı', size=78, css=C,
 rows=[('🔍','1. Assess the supplier’s potential','Can they meet your needs now and later?'),
  ('📏','2. Help them set and reach standards','Quality, quantity, delivery, price, service, flexibility'),
  ('✂️','3. Rationalise the supplier base','Fewer suppliers, more spend per supplier'),
  ('🔗','4. Align systems and communication','Make sure your systems and contacts fit'),
  ('🔁','5. Maintain the relationship','Track, review and update goals, again and again')],
 source=SRC2),
dict(head='What you <em>get back</em>', az='Nə qazanırsınız?', size=78, css=C,
 rows=[('💰','Price reductions and cost information exchange','Open books instead of guessing'),
  ('💡','Technology and innovation exchange','Incl. early supplier involvement (ESI) in new products'),
  ('🚀','Improved or priority service levels','Who gets the truck first when capacity is short?'),
  ('🧱','Built on','Trust, transparency and information sharing, risk management, communication')],
 source=SRC+'; CIPS Knowledge paper'),
dict(head='3 mistakes <em>I see often</em>', az='Ən çox gördüyüm 3 səhv', size=74, css=C,
 rows=[('🤗','Calling every supplier a “partner”','A partnership with 200 suppliers is a partnership with none'),
  ('📊','Measuring only the supplier','On-time delivery alone; CIPS warns about missing joint measures of success'),
  ('🗓️','Kick-off, then silence','CIPS: SRM “is a high-maintenance task”; goals must be tracked and updated')],
 note='💬 Which supplier would you call a real partner, and why?', source='CIPS with Anar · based on cips.org SRM pages'),
]
out=[]
for i,s in enumerate(S,1):
    f=f'{D}cips-with-anar-15-{i}.png'; card(f,15,page=f'{i}/{len(S)}'+(' · Swipe →' if i==1 else ''),**s); out.append(f)
pdf(out,D+'cips-with-anar-15.pdf')
from PIL import Image
W=Image.new('RGB',(540*3,675*2)); [W.paste(Image.open(f).resize((540,675)),((i%3)*540,(i//3)*675)) for i,f in enumerate(out)]
W.save(SCR+'p15.png')
