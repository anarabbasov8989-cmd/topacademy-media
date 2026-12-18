import sys; sys.path.insert(0, '/home/claude/topacademy-media/templates')
from personal_cips_card import card, pdf
D='/home/claude/topacademy-media/posts/2026-12-18/personal-linkedin/'
N=lambda x:f'<span class="n">{x}</span>'
S=[
dict(head='The 5 rights <em>of procurement.</em>', az='Satınalmanın 5 “düzgün”ü: sadə nümunə ilə', size=76,
 rows=[('💰','Right price / total cost','Not the lowest price: the best total cost'),
  ('✅','Right quality','Fit for purpose, as written in the specification'),
  ('⏰','Right time','When it is needed, not too early, not too late'),
  ('📦','Right quantity','Enough, without tying up cash in extra stock'),
  ('📍','Right place','Delivered where it is needed, with clear terms')], source='Source: CIPS Global Standard for Procurement and Supply (globalstandard.cips.org)'),
dict(head='One example,<br>all 5 rights', az='Bir nümunə: yanvar üçün 2,000 karton qutu', size=80,
 rows=[('🧃','A juice producer needs 2,000 cartons','For deliveries in the second week of January'),
  ('🎄','The New Year peak is over, stock is low','And the supplier closes for the holidays'),
  ('🤔','Two offers are on the table','Offer A: 0.40 AZN per carton · Offer B: 0.36 AZN')],
 note='Most people stop here and choose B. Let’s check all 5 rights first.', source='An illustrative example'),
dict(head='Quality and quantity', az='Keyfiyyət və miqdar', size=80,
 rows=[('✅','Quality: what does “good” mean?','Holds 12 × 1 L bottles, survives a 3-layer pallet'),
  ('📝','Write it in the specification','If it isn’t written, you can’t reject a bad batch'),
  ('📦','Quantity: forecast − stock + safety stock','Not “as many as the budget allows”'),
  ('⚖️','Check the minimum order quantity','A cheap MOQ of 10,000 can cost you more')], source='Illustrative example'),
dict(head='Time and place', az='Vaxt və yer', size=80,
 rows=[('⏰','Time: plan backwards from the need date','Include the supplier’s holiday closure'),
  ('🗓️','Get the delivery date in writing','“Early January” is not a date'),
  ('📍','Place: which warehouse, which gate?','And who unloads the truck'),
  ('📄','Agree who pays for transport','And where the risk passes, e.g. with Incoterms® rules')], source='Illustrative example'),
dict(head='Price: look at<br><em>total cost</em>', az='Qiymət: ümumi xərcə baxın', size=80,
 rows=[('🅰️','Offer A: 0.40 AZN, delivered','2,000 × 0.40 = <b>800 AZN</b>'),
  ('🅱️','Offer B: 0.36 AZN + 120 AZN transport','2,000 × 0.36 + 120 = <b>840 AZN</b>'),
  ('⚠️','And B has no damage guarantee','Every broken pallet adds to the bill')],
 note='The “cheaper” offer costs 40 AZN more. Right price ≠ lowest price.', source='CIPS lists this right as “price/total cost”. Source: globalstandard.cips.org'),
dict(head='The 5 rights pull against each other', az='5 “düzgün” bir-birinə təsir edir', size=66,
 rows=[('🚀','Faster usually costs more','Time vs price'),
  ('📦','Bigger orders lower the unit price','Quantity vs cash tied up in stock'),
  ('💎','Higher quality costs more','Quality vs price: buy what is fit for purpose'),
  ('🎯','A good buyer balances all five','That is the skill CIPS develops')],
 note='💬 Which right is broken most often in your company? Tell me in the comments.', source='CIPS Approved Study Centre · Top Academy, Baku'),
]
out=[]
for i,s in enumerate(S,1):
    f=f'{D}cips-with-anar-02-{i}.png'; card(f,2,page=f'{i}/{len(S)}'+(' · Swipe →' if i==1 else ''),**s); out.append(f)
pdf(out,D+'cips-with-anar-02.pdf')
from PIL import Image
W=Image.new('RGB',(540*3,675*2)); [W.paste(Image.open(f).resize((540,675)),((i%3)*540,(i//3)*675)) for i,f in enumerate(out)]
W.save('/tmp/claude-0/-home-claude-topacademy-media/f76bb0c5-764e-5a3e-bace-2c142a270c6b/scratchpad/p2.png')
