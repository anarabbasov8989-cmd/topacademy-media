import sys; sys.path.insert(0, '/home/claude/topacademy-media/templates')
from personal_cips_card import card, pdf
D='/home/claude/topacademy-media/posts/2026-12-28/personal-linkedin/'
SCR='/tmp/claude-0/-home-claude-topacademy-media/2b321ba9-708a-55a8-a008-1cbd10ee39c2/scratchpad/'
C='.r{padding:13px 24px;margin-top:11px}'
S=[
dict(head='Who can stop<br>your purchase?<br><em>Stakeholder mapping</em>', az='Satınalmanı kim dayandıra bilər?', size=60, css=C,
 rows=[('👥','Anyone who affects, or is affected by, the purchase','Users, finance, the boss, suppliers, the community'),
  ('🏢','CIPS groups them in 3: internal, external, connected','Inside the company · outside it · linked by a contract'),
  ('🗺️','The classic tool: Mendelow’s power–interest matrix','2 questions, 4 boxes, 4 different actions'),
  ('🎓','In the CIPS syllabus from Level 2','L2M3 Stakeholder Relationships')],
 source='Sources: cips.org Intelligence Hub, Managing stakeholders; Mendelow (1991)'),
dict(head='3 groups, <em>in CIPS words</em>', az='3 qrup: daxili, xarici, bağlı', size=80, css=C,
 rows=[('🏢','Internal','Employees, managers, directors, the board, owners'),
  ('🌍','External','“Not linked or contractually obligated to your organisation”: government, media, local communities, competitors'),
  ('🔗','Connected','“A relationship in a contractual capacity”: suppliers, customers, distributors, banks')],
 note='A buyer’s job: know all three before the specification is written.', source='Source: cips.org Intelligence Hub, Managing stakeholders'),
dict(head='Mendelow’s matrix: <em>2 questions</em>', az='Mendelow matrisi: 2 sual', size=76, css=C,
 rows=[('⚡','Power','Can this person approve, block or change the purchase?'),
  ('👀','Interest','How much do they care about the result, day to day?'),
  ('🔲','Low/high on each axis = 4 boxes','Each box gets a different amount of your time')],
 note='Not a ranking of people. A plan for your time and your messages.', source='Source: Mendelow (1991), power–interest matrix'),
dict(head='4 boxes, <em>4 actions</em>', az='4 qutu, 4 hərəkət', size=80, css=C,
 rows=[('🎯','High power, high interest: manage closely','Key players. Involve them early, agree the decision together'),
  ('🤝','High power, low interest: keep satisfied','Short updates, no surprises, ask before big changes'),
  ('📣','Low power, high interest: keep informed','Regular news; they often spot the problems first'),
  ('🔎','Low power, low interest: monitor','Minimal effort, but watch: interest can grow')],
 source='Source: Mendelow (1991), power–interest matrix'),
dict(head='Example: <em>a new forklift</em>', az='Nümunə: anbar üçün yeni forklift', size=80, css=C,
 rows=[('🎯','Manage closely','Warehouse manager: approves the budget and uses it every day'),
  ('🤝','Keep satisfied','Finance director: signs the payment, rarely asks about forklifts'),
  ('📣','Keep informed','Forklift drivers: no vote, but they know what breaks'),
  ('🔎','Monitor','Building security: needs the delivery date, little else')],
 note='Skip the drivers and you buy a machine nobody wants to use.', source='Illustrative example'),
dict(head='3 mistakes I see <em>most often</em>', az='Ən çox gördüyüm 3 səhv', size=74, css=C,
 rows=[('🙈','Mapping after the decision','Map at the start, when the specification is still open'),
  ('📧','The same email to everyone','A director needs 3 lines; a user needs the details'),
  ('🧊','A map made once and forgotten','People move between boxes: update it at each stage')],
 note='💬 Who is the stakeholder people forget most in your company? Tell me in the comments.', source='CIPS with Anar · based on cips.org Managing stakeholders and Mendelow (1991)'),
]
out=[]
for i,s in enumerate(S,1):
    f=f'{D}cips-with-anar-12-{i}.png'; card(f,12,page=f'{i}/{len(S)}'+(' · Swipe →' if i==1 else ''),**s); out.append(f)
pdf(out,D+'cips-with-anar-12.pdf')
from PIL import Image
W=Image.new('RGB',(540*3,675*2)); [W.paste(Image.open(f).resize((540,675)),((i%3)*540,(i//3)*675)) for i,f in enumerate(out)]
W.save(SCR+'p12.png')
