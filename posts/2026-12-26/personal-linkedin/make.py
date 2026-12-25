import sys; sys.path.insert(0, '/home/claude/topacademy-media/templates')
from personal_cips_card import card, pdf
D='/home/claude/topacademy-media/posts/2026-12-26/personal-linkedin/'
SCR='/tmp/claude-0/-home-claude-topacademy-media/5cddc6ed-599e-589e-80aa-46534b35db2f/scratchpad/'
C='.r{padding:13px 24px;margin-top:11px}'
S=[
dict(head='The CIPS Procurement<br>&amp; Supply Cycle:<br><em>13 steps, one map</em>', az='CIPS satınalma və təchizat dövrü: 13 addım', size=70, css=C,
 rows=[('🗺️','“The procurement and supply cycle is made up of 13 clear steps.”','From the business need to the end of the asset’s life'),
  ('🔁','It is a cycle, not a line','After step 13, “it will begin again”'),
  ('🚦','A gateway review after every step','Stop, think, check before you move on'),
  ('🧩','My way to remember it: 4 blocks','Plan (1–3) · Source (4–8) · Contract &amp; deliver (9–10) · Manage (11–13)')],
 source='Source: cips.org Intelligence Hub, Procurement and supply cycle; The thirteen steps of the procurement process'),
dict(head='Plan: <em>steps 1–3</em>', az='Planlaşdırma: 1–3-cü addımlar', size=80, css=C,
 rows=[('1️⃣','Specification','Define the business need and the risks you can foresee, with stakeholders from other functions'),
  ('2️⃣','Analysis','Study the market, then the make-or-buy decision'),
  ('3️⃣','Strategy','Develop the strategy and plan, including ESG goals and the external environment')],
 note='Most problems later in the cycle start here: a weak specification.', source='Source: cips.org, Procurement and supply cycle'),
dict(head='Source: <em>steps 4–8</em>', az='Mənbə seçimi: 4–8-ci addımlar', size=80, css=C,
 rows=[('4️⃣','Market test and engagement','Talk to the market and choose the route to market'),
  ('5️⃣','Documentation','Pre-qualification questions, detailed specification, volumes, SLA, terms'),
  ('6️⃣','Supplier selection','Who may take part in the tender: RFI and due diligence'),
  ('7️⃣','Tender','Issue the ITT or RFQ, with the specification and timescales'),
  ('8️⃣','Evaluation','Evaluate and validate bids against award criteria set in advance')],
 source='Source: cips.org, Procurement and supply cycle'),
dict(head='Contract and manage:<br><em style="white-space:nowrap">steps 9–13</em>', az='Müqavilə və idarəetmə: 9–13-cü addımlar', size=58, css=C,
 rows=[('9️⃣','Contract award and implementation','Clear obligations and success measures'),
  ('🔟','Warehouse, logistics and receipt','Receiving, storage, delivery frequency'),
  ('1️⃣1️⃣','Contract performance and improvement','Measure against agreed KPIs, then improve'),
  ('1️⃣2️⃣','Supplier relationship management','Decide how much effort each relationship deserves'),
  ('1️⃣3️⃣','Asset management','Still the right deal? Plan the end of life. Back to step 1')],
 source='Source: cips.org, Procurement and supply cycle; The thirteen steps of the procurement process'),
dict(head='Example: <em>a new forklift</em>', az='Nümunə: anbar üçün yeni forklift', size=80, css=C,
 rows=[('📝','Plan','Need: 1.5-tonne pallets to 4 m racks. Buy or lease?'),
  ('🔎','Source','4 dealers, 3 shortlisted, RFQ; compare total cost and service'),
  ('🤝','Contract &amp; deliver','Delivery, operator training and service visits in the contract'),
  ('📈','Manage','Track uptime and service response; at year 5 decide: keep, sell or replace')],
 note='Same 13 steps for a forklift or for IT software. Only the depth changes.', source='Illustrative example'),
dict(head='4 mistakes I see <em>most often</em>', az='Ən çox gördüyüm 4 səhv', size=74, css=C,
 rows=[('🏃','Jumping straight to step 7','An RFQ without a clear specification brings offers you cannot compare'),
  ('🏁','Stopping at step 9','Signing the contract is the middle of the cycle, not the end'),
  ('⚖️','The same effort for every supplier','Step 12 asks you to choose where your time matters most'),
  ('🙈','No gateway reviews','A 2-minute check now saves a 2-month problem later')],
 note='💬 Which step is weakest in your organisation? Tell me in the comments.', source='CIPS with Anar · based on cips.org, Procurement and supply cycle'),
]
out=[]
for i,s in enumerate(S,1):
    f=f'{D}cips-with-anar-11-{i}.png'; card(f,11,page=f'{i}/{len(S)}'+(' · Swipe →' if i==1 else ''),**s); out.append(f)
pdf(out,D+'cips-with-anar-11.pdf')
from PIL import Image
W=Image.new('RGB',(540*3,675*2)); [W.paste(Image.open(f).resize((540,675)),((i%3)*540,(i//3)*675)) for i,f in enumerate(out)]
W.save(SCR+'p11.png')
