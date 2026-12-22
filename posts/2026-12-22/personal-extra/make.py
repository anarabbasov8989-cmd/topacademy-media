# Extra personal LinkedIn posts (Anar's request 22 Dec): #6 2027 procurement calendar, #7 CIPS exam schedule 2027
import sys; sys.path.insert(0, '/home/claude/topacademy-media/templates')
from personal_cips_card import card, pdf
from PIL import Image
D='/home/claude/topacademy-media/posts/2026-12-22/personal-extra/'
SCR='/tmp/claude-0/-home-claude-topacademy-media/be60040a-7c47-5372-b628-8d40bc133ec2/scratchpad'
H='Holidays: officeholidays.com 2027 list; not yet officially announced, Islamic dates may shift'
CAL=[
dict(head='Your <em>2027 procurement calendar</em>', az='2027 satınalma təqvimi: vacib tarixlər', size=80,
 rows=[('❄️','January–February','New prices, Chinese New Year, CIPS booking'),
  ('🌱','March–April','Bayram and Novruz holidays, spring tenders'),
  ('☀️','May–August','Many short weeks, mid-year supplier review'),
  ('🍂','September–December','2028 budget, contract notices, year-end')],
 note='📌 Save it and share it with your team.', source='Dates for Azerbaijan and CIPS; check official announcements before you plan'),
dict(head='January–February: <em>start early</em>', az='Yanvar–fevral: tez başlayın', size=80,
 rows=[('📄','1 January: new prices and contracts start','Check the renewal and price clauses you signed'),
  ('🏢','5 January: first working day after the break','New Year break 31 Dec – 4 Jan (APA, 30 Nov 2026)'),
  ('🏮','6 February: Chinese New Year','Asian factories close for weeks around it. Place Asian orders in January'),
  ('🎓','19 Jan – 9 Feb: book CIPS March exams','The window is only three weeks long')], source='Sources: APA; CIPS exam schedules (cips.org)'),
dict(head='March–April: <em>count the short weeks</em>', az='Mart–aprel: qısa həftələri sayın', size=80,
 rows=[('🌙','Ramazan Bayramı: expected 9–10 March','Islamic dates may shift by a day'),
  ('🔥','Novruz: expected 21–24 March','Order stock and confirm deliveries in early March'),
  ('✍️','8–17 March: CIPS March exams','OR 8–12 March, CR 16–17 March'),
  ('📊','End of March: Q1 review','Spend, savings, supplier performance vs plan')], source=H),
dict(head='May–August: <em>plan around holidays</em>', az='May–avqust: bayramlara görə planlayın', size=80,
 rows=[('🌙','Gurban Bayramı: expected 16–17 May','Plus 9–10 May and 28 May: three short weeks in May'),
  ('🇦🇿','15 June and 26–27 June','More days off: check delivery dates'),
  ('🤝','July: mid-year supplier review','Fix problems now, not at renewal time'),
  ('🎓','CIPS May and July series','Book 23 Mar – 13 Apr (May) and 25 May – 15 Jun (July)')], source=H+' · cips.org'),
dict(head='September–December: <em>next year starts now</em>', az='Sentyabr–dekabr: gələn il indi başlayır', size=76,
 rows=[('💰','September: 2028 budget and sourcing plan','Use your spend data from January to August'),
  ('⏰','Early October: contract notice periods','A 90-day notice for 1 January ends around 3 October'),
  ('🇦🇿','8–9 November: two days off','Plan deliveries around them'),
  ('📦','December: cut-off dates and stock count','Ask suppliers for their holiday closures in November')], source=H+' · notice-period date is an example'),
dict(head='2027 <em>on one page</em>', az='2027: bir səhifədə', size=84,
 css='.r{padding:10px 24px;margin-top:9px}.r:first-of-type{margin-top:22px}.r b{font-size:30px}.r small{font-size:24px}.r i{font-size:38px}',
 rows=[('1','Jan–Feb','1 Jan new prices · 6 Feb Chinese New Year · book CIPS March by 9 Feb'),
  ('2','Mar–Apr','Ramazan ~9–10 Mar · Novruz ~21–24 Mar · Q1 review'),
  ('3','May–Jun','9–10, ~16–17 and 28 May · 15 and 26–27 June · CIPS May exams'),
  ('4','Jul–Aug','Mid-year supplier review · CIPS July exams'),
  ('5','Sep–Oct','2028 budget · contract notices by early October'),
  ('6','Nov–Dec','8–9 Nov · holiday cut-offs · stock count · CIPS November exams')],
 note='💬 Which date does your team always miss?', source='Holiday dates are expected, not yet officially announced'),
]
CX='Source: cips.org, Exam Schedules (checked December 2026). Confirm in MyCIPS before you book.'
EX=[
dict(head='CIPS exams 2027: <em>every date</em>', az='CIPS imtahanları 2027: bütün tarixlər', size=84,
 rows=[('📅','6 exam series','January, March, May, July, September, November'),
  ('⏳','Short booking windows','Some are open for only one week'),
  ('✍️','Written (CR) exams in 4 series only','Not in January or September. Results dates included')],
 note='📌 Save it and send it to a colleague who plans to start CIPS.', source=CX),
dict(head='January and <em>March</em>', az='Yanvar və mart seriyaları', size=80, css='.r{padding:10px 24px;margin-top:9px}.r:first-of-type{margin-top:20px}.r b{font-size:31px}.r small{font-size:24px}.r i{font-size:38px}',
 rows=[('❄️', 'January · Booking: closed on 8 December', 'Too late for January: aim for March'), ('☑️', 'January · OR exams: 12–14 January', 'Results 29 January'), ('✍️', 'January · CR exams: none', 'No CR exams in January'), ('🌱', 'March · Booking: 19 Jan – 9 Feb', 'Book and pay inside this window'), ('☑️', 'March · OR exams: 8–12 March', 'Results 26 March'), ('✍️', 'March · CR exams: 16–17 March', 'Results 30 April')], source=CX),
dict(head='May and <em>July</em>', az='May və iyul seriyaları', size=80, css='.r{padding:10px 24px;margin-top:9px}.r:first-of-type{margin-top:20px}.r b{font-size:31px}.r small{font-size:24px}.r i{font-size:38px}',
 rows=[('🌷', 'May · Booking: 23 Mar – 13 Apr', 'Book and pay inside this window'), ('☑️', 'May · OR exams: 10–14 May', 'Results 28 May'), ('✍️', 'May · CR exams: 18–19 May', 'Results 2 July'), ('☀️', 'July · Booking: 25 May – 15 Jun', 'Book and pay inside this window'), ('☑️', 'July · OR exams: 12–16 July', 'Results 30 July'), ('✍️', 'July · CR exams: 20–21 July', 'Results 3 September')], source=CX),
dict(head='September and <em>November</em>', az='Sentyabr və noyabr seriyaları', size=72, css='.r{padding:10px 24px;margin-top:9px}.r:first-of-type{margin-top:20px}.r b{font-size:31px}.r small{font-size:24px}.r i{font-size:38px}',
 rows=[('🍂', 'September · Booking: 10–17 August', 'Only one week!'), ('☑️', 'September · OR exams: 13–17 September', 'Results 1 October'), ('✍️', 'September · CR exams: none', 'No CR exams in September'), ('🍁', 'November · Booking: 21 Sep – 12 Oct', 'Book and pay inside this window'), ('☑️', 'November · OR exams: 8–12 November', 'Results 26 November'), ('✍️', 'November · CR exams: 16–17 November', 'Results 14 January 2028')], source=CX),
dict(head='3 rules <em>people miss</em>', az='Çoxlarının bilmədiyi 3 qayda', size=88,
 rows=[('🔒','You can cancel only while the window is open','After it closes, the booking stays'),
  ('✍️','Planning a CR module?','Choose March, May, July or November: no CR in January or September'),
  ('📬','OR results: about 2 weeks. CR results: 5–9 weeks','Plan your next module around them')], source=CX),
dict(head='Which series <em>is yours?</em>', az='Sizin seriyanız hansıdır?', size=88,
 rows=[('🧮','Count the hours','CIPS suggests about 10 study hours per credit: a 6-credit module is about 60 hours'),
  ('📆','Divide by your weeks','Start in January with 5 hours a week → ready for May'),
  ('🎯','Book on the first day of the window','Then the date is real, not a wish')],
 note='💬 Which series are you aiming for in 2027? Tell me in the comments.', source='CIPS Approved Study Centre · Top Academy, Baku'),
]
for n,name,S in [(6,'2027-procurement-calendar',CAL),(7,'cips-exam-dates-2027',EX)]:
    out=[]
    for i,s in enumerate(S,1):
        f=f'{D}{name}-{i}.png'; card(f,n,page=f'{i}/{len(S)}'+(' · Swipe →' if i==1 else ''),**s); out.append(f)
    pdf(out,f'{D}{name}.pdf')
    W=Image.new('RGB',(540*3,675*2)); [W.paste(Image.open(f).resize((540,675)),((i%3)*540,(i//3)*675)) for i,f in enumerate(out)]
    W.save(f'{SCR}/{name}.png')
