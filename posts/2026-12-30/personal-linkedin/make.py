import sys; sys.path.insert(0, '/home/claude/topacademy-media/templates')
from personal_cips_card import card, pdf
D='/home/claude/topacademy-media/posts/2026-12-30/personal-linkedin/'
SCR='/tmp/claude-0/-home-claude-topacademy-media/b75c4ebb-8e47-52b9-8ac0-3400efb06548/scratchpad/'
C='.r{padding:13px 24px;margin-top:11px}'
SRC='Source: cips.org Intelligence Hub, Kraljic Matrix (model adapted from Kraljic, 1983)'
S=[
dict(head='The Kraljic matrix:<br><em>not every supplier<br>deserves the same effort</em>', az='Hər təchizatçıya eyni vaxtı sərf etməyin', size=62, css=C,
 rows=[('📊','One simple 2 x 2 grid','From Peter Kraljic (1983), explained today in the CIPS Intelligence Hub'),
  ('↕️','Axis 1: supply risk','How hard is it to source? How exposed are we?'),
  ('↔️','Axis 2: profit (cost) impact','How much does it contribute to cost and profit?'),
  ('🧩','4 boxes, 4 different strategies','Strategic · Leverage · Bottleneck · Routine')],
 source=SRC),
dict(head='Plot each <em>category</em>', az='Hər kateqoriyanı xəritəyə qoyun', size=78, css=C,
 rows=[('↕️','High supply risk?','Few suppliers, long lead times, scarce material, hard to switch'),
  ('↔️','High profit impact?','Big share of spend, affects product quality or margin'),
  ('🗂️','Map categories, not single orders','“Packaging”, “IT services”, “flavours”, not PO 2026-0451'),
  ('👥','Do it with stakeholders','Finance, production, quality: risk looks different from each desk')],
 source=SRC),
dict(head='High impact: <em>strategic<br>and leverage</em>', az='Strateji və leverec kateqoriyalar', size=70, css=C,
 rows=[('🤝','Strategic (critical): high risk, high impact','Few suppliers, high dependence. CIPS: balance power, performance-based partnerships'),
  ('🔧','CIPS examples','Assemblies, engines, optics'),
  ('💪','Leverage: low risk, high impact','Buyer-dominated, competitive bidding. Use your full purchasing power'),
  ('🎯','How','Tendering, target pricing, product substitution · example: steel plate')],
 source=SRC),
dict(head='Low impact: <em>bottleneck<br>and routine</em>', az='Darboğaz və adi kateqoriyalar', size=70, css=C,
 rows=[('🚧','Bottleneck: high risk, low impact','Small spend, but few alternatives and sudden price rises'),
  ('🛡️','How','Secure supply (short and long term), look for alternative suppliers · e.g. natural flavours, vitamins, pigments'),
  ('📎','Routine (non-critical): low risk, low impact','Many suppliers, large variety'),
  ('⚙️','How','Systems contracts, e-procurement, standardise, cut processing time · e.g. office supplies, MRO')],
 source=SRC),
dict(head='Example: <em>a food factory in Baku</em>', az='Nümunə: Bakıda qida fabriki', size=62, css=C,
 rows=[('🤝','Strategic','Main raw ingredient, 2 approved farms → partnership, joint planning'),
  ('💪','Leverage','Cartons and stretch film, many suppliers → annual tender, target price'),
  ('🚧','Bottleneck','A special flavouring, one importer → safety stock, test a 2nd source'),
  ('📎','Routine','Gloves, paper, cleaning items → one catalogue contract, online ordering')],
 note='Same factory, 4 categories, 4 ways to spend your time.', source='Illustrative example, using the CIPS Kraljic quadrants'),
dict(head='3 mistakes <em>I see often</em>', az='Ən çox gördüyüm 3 səhv', size=74, css=C,
 rows=[('🙈','Ignoring bottlenecks because they are cheap','A 2% item can stop 100% of production'),
  ('🗓️','Mapping once and forgetting it','Markets move: re-check when suppliers, prices or risks change'),
  ('🔨','Treating a strategic supplier like a leverage one','Squeezing price where you need partnership backfires')],
 note='💬 Which of your categories is a hidden bottleneck? Tell me in the comments.', source='CIPS with Anar · based on cips.org Kraljic Matrix'),
]
out=[]
for i,s in enumerate(S,1):
    f=f'{D}cips-with-anar-14-{i}.png'; card(f,14,page=f'{i}/{len(S)}'+(' · Swipe →' if i==1 else ''),**s); out.append(f)
pdf(out,D+'cips-with-anar-14.pdf')
from PIL import Image
W=Image.new('RGB',(540*3,675*2)); [W.paste(Image.open(f).resize((540,675)),((i%3)*540,(i//3)*675)) for i,f in enumerate(out)]
W.save(SCR+'p14.png')
