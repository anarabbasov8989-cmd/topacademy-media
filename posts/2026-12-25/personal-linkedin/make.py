import sys; sys.path.insert(0, '/home/claude/topacademy-media/templates')
from personal_cips_card import card, pdf
D='/home/claude/topacademy-media/posts/2026-12-25/personal-linkedin/'
SCR='/tmp/claude-0/-home-claude-topacademy-media/3012189a-1a4f-51b4-9ca8-1b54d64afc32/scratchpad/'
S=[
dict(head='Describe, explain, evaluate:<br><em>what CIPS examiners want</em>', az='CIPS imtahanında suallara necə cavab vermək lazımdır?', size=64, css='.r{padding:14px 24px;margin-top:12px}',
 rows=[('☑️','Objective response (OR)','You <b>choose</b> from a list of answers · pass mark 70% · every level'),
  ('✍️','Constructed response (CR)','You <b>write</b> essay or case-study answers · Pass 50%, Merit 60%, Distinction 75% · Levels 4–6'),
  ('🔑','The secret is in one word','The command word tells you the level of thinking the examiner expects'),
  ('💻','Both are computer-based','At an exam centre or remotely')], source='Source: cips.org (Exams; Exam success)'),
dict(head='OR exams: <em>choose well</em>', az='Test imtahanı: düzgün seçin', size=72, css='.r{padding:14px 24px;margin-top:12px}',
 rows=[('📚','Cover the whole syllabus','“All exam questions are based on the syllabus.” No topic is too small'),
  ('🔍','Learn the exact difference between similar terms','Purchasing vs procurement, PO vs contract, lead time vs delivery date'),
  ('🐢','Read the whole question, then every option','Watch for NOT, BEST and MOST. One word changes the answer'),
  ('🕒','Book the slot that suits you','Any of the three timeslots, any day in the OR exam week')], source='Source: cips.org (Exam success; Choose, plan &amp; book your exams)'),
dict(head='Level 4 command words:<br><em>4 different jobs</em>', az='4-cü səviyyə: 4 fərqli tapşırıq', size=70, css='.r{padding:14px 24px;margin-top:12px}',
 rows=[('📝','Identify','Itemise separately, typically as a list'),
  ('📄','Outline','Briefly give the main features, without minor details'),
  ('🖼️','Describe','Give the key characteristics of a topic and its potential impacts'),
  ('💡','Explain','Give <b>reasons</b>, so it is clear in this situation. A list is not enough')],
 source='Source: CIPS Command words guide (Levels 4, 5 and 6)'),
dict(head='Levels 5 and 6:<br><em>now you must judge</em>', az='5 və 6-cı səviyyə: qiymətləndirmə', size=74, css='.r{padding:14px 24px;margin-top:12px}',
 rows=[('⚖️','Compare','Show the similarities AND the differences'),
  ('🎯','Evaluate','Strengths and weaknesses, then an informed judgement based on evidence'),
  ('🛡️','Justify','Give good reasons for your decision or conclusion'),
  ('🔬','Analyse','Look at a topic closely, with your own thoughts and judgements')],
 source='Source: CIPS Command words guide (Levels 4, 5 and 6)'),
dict(head='CR exams: <em>plan before you type</em>', az='Yazılı imtahan: yazmazdan əvvəl planlayın', size=68, css='.r{padding:14px 24px;margin-top:12px}',
 rows=[('👀','5 minutes: read the questions twice','Count how many points or examples they ask for'),
  ('🗒️','Note every relevant point, then group them','Each group becomes a paragraph'),
  ('⏱️','Divide your time evenly','CIPS says the last question is often answered least well'),
  ('🏢','Case study? Apply your answer to it','No case study? Use your own workplace examples')],
 note='“Treat it like a job interview and showcase your knowledge.” CIPS', source='Source: CIPS Preparing for CR exams; Computer-based exam guide'),
dict(head='4 ways to <em>lose marks</em>', az='CIPS-in xəbərdar etdiyi 4 səhv', size=72, css='.r{padding:14px 24px;margin-top:12px}',
 rows=[('❓','Answering the question you expected','Misreading the question is one of the most common reasons'),
  ('➕','Giving 7 points when 5 are asked','Only the first 5 will be marked'),
  ('📋','Describing when they asked “explain”','A basic outline is likely to fail'),
  ('🚫','No examples in an “explain, with examples” question','That can cost up to half of the marks')],
 note='💬 Which command word is hardest for you? Tell me in the comments.', source='Source: CIPS Preparing for CR exams; Computer-based exam guide'),
]
out=[]
for i,s in enumerate(S,1):
    f=f'{D}cips-with-anar-10-{i}.png'; card(f,10,page=f'{i}/{len(S)}'+(' · Swipe →' if i==1 else ''),**s); out.append(f)
pdf(out,D+'cips-with-anar-10.pdf')
from PIL import Image
W=Image.new('RGB',(540*3,675*2)); [W.paste(Image.open(f).resize((540,675)),((i%3)*540,(i//3)*675)) for i,f in enumerate(out)]
W.save(SCR+'p10.png')
