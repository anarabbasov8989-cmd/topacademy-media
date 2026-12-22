import sys; sys.path.insert(0, '/home/claude/topacademy-media/templates')
from personal_cips_card import card, pdf
D='/home/claude/topacademy-media/posts/2026-12-23/personal-linkedin/'
SCR='/tmp/claude-0/-home-claude-topacademy-media/32bf4932-e896-5d2b-a75d-ef0f2f61aace/scratchpad'
U='Source: cips.org, CIPS Code of Conduct (approved by the CIPS Global Board of Trustees)'
S=[
dict(head='The CIPS Code of Conduct, <em>in plain words</em>', az='CIPS Davranış Kodeksi: sadə dillə', size=84,
 rows=[('📜','5 principles every CIPS member signs up to','“As a member of CIPS, I will…”'),
  ('🎁','What it says about gifts and hospitality','The question everyone asks in December'),
  ('⚖️','Conflicts of interest, confidentiality, fair competition','The everyday tests'),
  ('🚨','What happens if a member breaks it','From a written reprimand to expulsion')], source=U),
dict(head='5 principles, <em>one sentence each</em>', az='5 prinsip, hər biri bir cümlədə', size=72,
 rows=[('1','Protect the standing of the profession','No conduct, at work or outside it, that brings it into disrepute'),
  ('2','Highest integrity in every business relationship','No personal gain from your position. Accurate information. Fair competition'),
  ('3','Help end unethical practices','Know the risks of fraud, corruption and forced labour, and act on them'),
  ('4','Keep improving','Develop your own knowledge and your team’s, and use resources responsibly'),
  ('5','Follow the law','And where no law exists, apply the Code’s standards')], source=U, css='.r{padding:10px 24px;margin-top:9px}.r:first-of-type{margin-top:22px}.r b{font-size:31px}.r small{font-size:24px}'),
dict(head='Gifts and hospitality: <em>the actual rule</em>', az='Hədiyyə və qonaqlıq: əsl qayda', size=78,
 rows=[('🚫','No inducements or gifts','“…other than any declared gifts of nominal value which have been sanctioned by my employer”'),
  ('👁️','Perception counts too','Hospitality must not influence, or be seen to influence, a decision'),
  ('📋','In practice','Declare it, follow your company’s gifts policy, and if in doubt, say no politely')],
 note='Small and declared: maybe. Valuable or secret: no.', source=U),
dict(head='Conflicts of interest: <em>everyday tests</em>', az='Maraqlar toqquşması: gündəlik testlər', size=76,
 rows=[('👨‍👩‍👧','Your cousin bids for a tender you run','Declare it to your manager and step aside'),
  ('💸','A supplier offers you a personal loan','CIPS guidance: avoid lending to or borrowing from suppliers'),
  ('🤐','A supplier shares a rival’s price “by accident”','Confidential information stays confidential: don’t use it'),
  ('📝','“Pay to get on our approved list”','CIPS guidance: never ask suppliers to pay for this')], source='Situations are my examples. Rules: cips.org, Code of Conduct and guidance notes'),
dict(head='What if a member <em>breaks it?</em>', az='Kodeks pozulsa nə olur?', size=84,
 rows=[('📨','A complaint goes to the CIPS Disciplinary Committee','The member can respond'),
  ('⚖️','The committee decides if it is upheld','Members must assist any CIPS investigation'),
  ('🏷️','Sanctions','From a written reprimand to expulsion from membership'),
  ('🌐','Not only at work','Behaviour outside professional life can count, for example offensive social media posts')], source=U),
dict(head='Why it matters <em>to your career</em>', az='Karyeranız üçün niyə vacibdir?', size=84,
 rows=[('🤝','Trust is the buyer’s currency','Suppliers and managers know where you stand'),
  ('🛡️','It protects you','“My professional code does not allow it” ends many awkward conversations'),
  ('🎓','It is part of CIPS study','Ethics and responsible procurement run through the qualifications')],
 note='💬 Which rule is hardest to follow in real life? Tell me in the comments.', source='CIPS Approved Study Centre · Top Academy, Baku'),
]
out=[]
for i,s in enumerate(S,1):
    f=f'{D}cips-with-anar-08-{i}.png'; card(f,8,page=f'{i}/{len(S)}'+(' · Swipe →' if i==1 else ''),**s); out.append(f)
pdf(out,D+'cips-with-anar-08.pdf')
from PIL import Image
W=Image.new('RGB',(540*3,675*2)); [W.paste(Image.open(f).resize((540,675)),((i%3)*540,(i//3)*675)) for i,f in enumerate(out)]
W.save(SCR+'/p8.png')
