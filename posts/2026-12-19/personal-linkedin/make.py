import sys; sys.path.insert(0, '/home/claude/topacademy-media/templates')
from personal_cips_card import card, pdf
D='/home/claude/topacademy-media/posts/2026-12-19/personal-linkedin/'
U='Source: cips.org (membership: upgrade, chartered status)'
S=[
dict(head='MCIPS on a business card. <em>What do those 5 letters mean?</em>', az='Vizit kartında MCIPS: bu 5 hərf nə deməkdir?', size=74,
 rows=[('🅼','M = Member','A membership grade, not a single exam'),
  ('🏛️','CIPS = Chartered Institute of Procurement &amp; Supply','The global professional body for our profession'),
  ('⭐','“MCIPS Chartered” is one step more','And it has to be renewed every year')], source=U),
dict(head='How do you get MCIPS?', az='MCIPS necə əldə olunur?', size=80,
 rows=[('🎓','Route 1: CIPS Levels 4, 5 and 6','Diploma, Advanced Diploma, Professional Diploma'),
  ('📜','Other routes','A CIPS-accredited degree, the Management Entry Route for senior professionals, or the Corporate Award'),
  ('🧭','Plus 3 years in a position of responsibility','In procurement and supply'),
  ('✉️','Plus a letter from your line manager','On company letterhead, confirming your role')], source='Source: cips.org/membership/upgrade'),
dict(head='MCIPS vs <em>MCIPS Chartered</em>', az='MCIPS və MCIPS Chartered: fərq nədir?', size=80,
 rows=[('✅','Current MCIPS (or FCIPS) membership','Chartered starts from here'),
  ('📚','30 hours of CPD in the last 12 months','Continuing professional development: courses, events, reading'),
  ('⚖️','A current CIPS Ethics Test certificate','Valid for 12 months, so you retake it every year'),
  ('🔎','Listed on the CIPS Professional Register','Anyone can check it')], source='Source: cips.org/membership/grades/chartered-status · CIPS Ethics Test page'),
dict(head='What it tells an employer', az='Bu hərflər işəgötürənə nə deyir?', size=80,
 rows=[('🧠','Knowledge up to Level 6','CIPS Level 6 is equivalent to an honours degree'),
  ('💼','Real experience','At least 3 years with responsibility, confirmed by a manager'),
  ('🤝','Ethics','Chartered members renew the Ethics Test every year'),
  ('💰','MCIPS holders earn on average 59% more','Than colleagues without MCIPS (CIPS Salary Guide 2025, with Hays)')], source='Sources: cips.org · CIPS Procurement &amp; Supply Salary Guide 2025'),
dict(head='MCIPS on a CV: 2 mistakes, 1 fix', az='CV-də MCIPS: 2 səhv və düzgün variant', size=80,
 rows=[('❌','“MCIPS (Level 4)”','Level 4 is a qualification. MCIPS comes after Levels 4–6 plus experience'),
  ('❌','“MCIPS Chartered” without current CPD','Chartered needs 30 CPD hours and a valid Ethics Test'),
  ('✅','Write it correctly','“Studying towards MCIPS: CIPS Level 4 Diploma, 2 of 8 modules passed”')],
 note='Being honest about where you are is better than a title you can’t prove.', source='Tip: the CIPS Professional Register shows Chartered members'),
dict(head='And after MCIPS? <em>FCIPS</em>', az='MCIPS-dən sonra nə var? FCIPS', size=80,
 rows=[('🏅','FCIPS = Fellow of CIPS','The highest grade, for leaders of the profession'),
  ('🧭','You must already be MCIPS','No exams: an application with evidence of strategic impact'),
  ('🎯','Your first step is simpler','Find your starting level: 2, 3 or 4')],
 note='💬 Is MCIPS on your business card, or is it your 2027 goal? Tell me in the comments.', source='CIPS Approved Study Centre · Top Academy, Baku'),
]
out=[]
for i,s in enumerate(S,1):
    f=f'{D}cips-with-anar-03-{i}.png'; card(f,3,page=f'{i}/{len(S)}'+(' · Swipe →' if i==1 else ''),**s); out.append(f)
pdf(out,D+'cips-with-anar-03.pdf')
from PIL import Image
W=Image.new('RGB',(540*3,675*2)); [W.paste(Image.open(f).resize((540,675)),((i%3)*540,(i//3)*675)) for i,f in enumerate(out)]
W.save('/tmp/claude-0/-home-claude-topacademy-media/e495f110-be3c-5a13-9584-422124fa0be9/scratchpad/p3.png')
