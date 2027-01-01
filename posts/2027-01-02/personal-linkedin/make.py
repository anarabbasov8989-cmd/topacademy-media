import sys; sys.path.insert(0, '/home/claude/topacademy-media/templates')
from personal_cips_card import card, pdf
D='/home/claude/topacademy-media/posts/2027-01-02/personal-linkedin/'
SCR='/tmp/claude-0/-home-claude-topacademy-media/307133fc-9f6d-5b29-be28-411eb912da23/scratchpad/'
C='.r{padding:13px 24px;margin-top:11px}'
S1='Source: cips.org Intelligence Hub, Contract management'
S2='Source: cips.org Intelligence Hub, How to apply the contract management cycle'
S=[
dict(head='Signed is not finished:<br><em>contract management<br>basics</em>', az='İmzalandı, amma bitmədi: müqavilənin idarə edilməsi', size=62, css=C,
 rows=[('📄','In CIPS words','“The process of creating, implementing, and reviewing contracts”'),
  ('✍️','Two stages','Pre-award (before signing) and post-award (after signing)'),
  ('🔁','Never one-off','CIPS: “Contract management is a continuous process”'),
  ('🧭','Today','After signing, the CIPS 12-step cycle, dates, an example, 3 mistakes')],
 source=S1+'; '+S2),
dict(head='After signing: <em>3 jobs</em>', az='İmzadan sonra: 3 iş', size=80, css=C,
 rows=[('🚚','Service delivery','The supplier delivers the agreed performance and quality'),
  ('🤝','Supplier relationship','Open and constructive: problems are raised early, not hidden'),
  ('🗂️','Contract administration','The formal side: dates, notices, amendments, records'),
  ('⚖️','Effort in proportion','CIPS: match the time you spend to the contract’s importance')],
 source=S1),
dict(head='The CIPS cycle: <em>12 steps, 4 phases</em>', az='CIPS dövrü: 12 addım, 4 mərhələ', size=66, css=C,
 rows=[('1️⃣','Strategy, structure and resources','Planning and scoping · stakeholders · contract administration'),
  ('2️⃣','Implementation','Relationship management · performance (SLAs, KPIs) · payment and incentives'),
  ('3️⃣','Development','Risk and resilience · contract development (changes) · supplier development'),
  ('4️⃣','Lifecycle management','SRM · exit and termination · asset management, then start again')],
 source=S2),
dict(head='Dates, changes, <em>renewals</em>', az='Tarixlər, dəyişikliklər, yenilənmə', size=74, css=C,
 rows=[('📅','Monitor dates and notices','CIPS: missing vital dates “can have a huge impact on your business”'),
  ('🔔','Set renewal reminders','Especially for evergreen contracts that renew unless someone acts'),
  ('✏️','Changes need sign-off','Scope changes are reviewed and approved, not agreed on the phone'),
  ('🚪','Plan the exit early','Agree sign-off criteria in advance: end, renew or move to phase 2')],
 source=S1+'; '+S2),
dict(head='Example: <em>a 1-year cleaning contract</em>', az='Nümunə: 1 illik təmizlik müqaviləsi', size=66, css=C,
 rows=[('📆','Start: 1 February','KPIs agreed at the start: checklist score, response time to complaints'),
  ('🗣️','Every month','15-minute review: scorecard, problems, actions, both sides'),
  ('🔔','Notice period: 60 days','Reminder set for 1 November, before the auto-renewal date'),
  ('🤔','Month 10','Decide with data: renew, renegotiate or re-tender')],
 note='Illustrative example, not a real contract', source='CIPS with Anar · built on the CIPS contract management cycle'),
dict(head='3 mistakes <em>I see often</em>', az='Ən çox gördüyüm 3 səhv', size=74, css=C,
 rows=[('🗄️','The contract lives in a drawer','Nobody who manages the supplier has read it'),
  ('⏰','The notice date is missed','The contract renews at the old terms, or the new price applies'),
  ('📞','“We agreed it on the phone”','A change with no written sign-off becomes a dispute at invoice time')],
 note='💬 Who owns your contracts after signing?', source='CIPS with Anar · based on cips.org contract management pages'),
]
out=[]
for i,s in enumerate(S,1):
    f=f'{D}cips-with-anar-17-{i}.png'; card(f,17,page=f'{i}/{len(S)}'+(' · Swipe →' if i==1 else ''),**s); out.append(f)
pdf(out,D+'cips-with-anar-17.pdf')
from PIL import Image
W=Image.new('RGB',(540*3,675*2)); [W.paste(Image.open(f).resize((540,675)),((i%3)*540,(i//3)*675)) for i,f in enumerate(out)]
W.save(SCR+'p17.png')
