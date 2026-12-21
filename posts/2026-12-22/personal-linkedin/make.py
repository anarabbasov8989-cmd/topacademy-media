import sys; sys.path.insert(0, '/home/claude/topacademy-media/templates')
from personal_cips_card import card, pdf
D='/home/claude/topacademy-media/posts/2026-12-22/personal-linkedin/'
SCR='/tmp/claude-0/-home-claude-topacademy-media/be60040a-7c47-5372-b628-8d40bc133ec2/scratchpad'
U='Source: cips.org, Exam Success and Level 4 Diploma pages'
X='Source: cips.org, Exam Schedules (checked December 2026). Confirm in MyCIPS before you book.'
S=[
dict(head='How to prepare for a <em>CIPS exam</em>', az='CIPS imtahanına necə hazırlaşmalı?', size=88,
 rows=[('🎯','Know which type of exam you have','Two formats, two ways to study'),
  ('📅','Choose your date first','The March 2027 booking window opens on 19 January'),
  ('🧮','Turn credits into weekly hours','A simple calculation most people skip'),
  ('✍️','Practise under exam conditions','Reading the book twice is not practice')], source=U),
dict(head='Two formats, <em>two ways to study</em>', az='İki format, iki fərqli hazırlıq', size=78,
 rows=[('☑️','Objective response (OR): 70% to pass','You choose from a list of answers. Used at every CIPS level'),
  ('🔍','How to study for OR','Cover the whole syllabus. Learn the exact difference between similar terms'),
  ('✍️','Constructed response (CR): 50% to pass','You write essay or case-study answers. Levels 4, 5 and 6 only. 60% is a Merit, 75% a Distinction'),
  ('🧠','How to study for CR','Practise full written answers with workplace examples')], source=U),
dict(head='CIPS exam dates: <em>first half of 2027</em>', az='CIPS imtahan tarixləri: 2027, birinci yarım', size=74,
 rows=[('🔒','January · 12–14 January (OR only)','Booking closed on 8 December'),
  ('🌱','March · OR 8–12 March, CR 16–17 March','Book from 19 January to 9 February'),
  ('🌷','May · OR 10–14 May, CR 18–19 May','Book from 23 March to 13 April'),
  ('☀️','July · OR 12–16 July, CR 20–21 July','Book from 25 May to 15 June')], source=X),
dict(head='From today to March: <em>a realistic plan</em>', az='Bu gündən marta qədər: real plan', size=74,
 rows=[('🧮','6-credit module: about 60 hours','CIPS guide: about 10 study hours per credit. 11 weeks to 8 March = 5–6 hours a week'),
  ('📖','Weeks 1–6: learn','One topic at a time. Write your own notes, do not copy the book'),
  ('❓','Weeks 7–9: practise','Questions every week. Keep a list of what you got wrong, and why'),
  ('⏱️','Weeks 10–11: rehearse','Sample papers, timed, no phone, no notes')], source='Study weeks are my suggestion. Hours: cips.org, Level 4 Diploma'),
dict(head='One question, <em>two answers</em>', az='Bir sual, iki cavab', size=84,
 rows=[('❓','“Explain one benefit of a second supplier.”','A practice question I wrote for this post'),
  ('😐','Weak: “It reduces risk.”','True, but it explains nothing'),
  ('💪','Strong: point + reason + example','“It reduces supply risk, because one supplier’s delay does not stop us. For example, if our packaging supplier closes for the holidays, the second one can still deliver.”')],
 note='Point → because → for example. Use it in every written answer.', source='Illustrative example, not an official CIPS question'),
dict(head='5 mistakes <em>to avoid</em>', az='Qaçmalı olduğunuz 5 səhv', size=88,
 rows=[('📚','Reading only, no questions','Practice shows you what you do not know'),
  ('🌙','Cramming in the last week','CIPS itself advises against it'),
  ('🗓️','Missing the booking window','March closes on 9 February'),
  ('🧩','Skipping the “small” topics','Any part of the syllabus can come up')],
 note='5. Studying alone. Explain a topic to a colleague: if they understand it, you know it.<br>💬 What is hardest for you: time, English or motivation?', source='CIPS Approved Study Centre · Top Academy, Baku'),
]
out=[]
for i,s in enumerate(S,1):
    f=f'{D}cips-with-anar-05-{i}.png'; card(f,5,page=f'{i}/{len(S)}'+(' · Swipe →' if i==1 else ''),**s); out.append(f)
pdf(out,D+'cips-with-anar-05.pdf')
from PIL import Image
W=Image.new('RGB',(540*3,675*2)); [W.paste(Image.open(f).resize((540,675)),((i%3)*540,(i//3)*675)) for i,f in enumerate(out)]
W.save(SCR+'/p5.png')
