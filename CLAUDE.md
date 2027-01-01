# Top Academy daily social posts: instructions for Claude

This repository hosts the public media (images and videos) for Anar Abbasov's daily posts.
Buffer publishes from raw GitHub links:
`https://raw.githubusercontent.com/anarabbasov8989-cmd/topacademy-media/main/<path>`

## Who and what
- **Author:** Anar Abbasov, CIPS Programme Manager and Lead Instructor at **Top Academy**, Baku.
- **Top Academy** is a **CIPS Approved Study Centre**. It is NOT yet an exam centre, so never write "exam centre".
- **Courses (all start December 2026; enrolment open):**
  - CIPS Level 2 (only module L2M1 runs in December). Launch price 300 AZN per module (regular 500 AZN).
  - Procurement & Supply Fundamentals: a beginner course based on Anar's book "Procurement and Supply in 20 Steps". 230 AZN (regular 250 AZN).
  - English for Supply Chain: 180 AZN per month (regular 200 AZN). Groups of 5–10, online and in-centre, certificate on completion.
- **Contact:** topacademy.az · WhatsApp +994 77 542 67 36
- Never name Anar's previous employers. Mention industries only, or "real supply chain experience".
- Prices go in captions only when relevant. Never put prices on WhatsApp status images.

## Style rules
- **Bilingual:** English first, then Azerbaijani (🇦🇿 section). Azerbaijani-first is fine for comedy or local posts aimed at Azerbaijani audiences.
- **Branding on every visual:** "TA TOP ACADEMY" logo at top left, a topacademy.az badge at top right, and a footer reading "Anar Abbasov · Lead Instructor, Top Academy" plus topacademy.az.
- **Colours:** navy background #0b1b33, cards #13294b, gold accent #f2b134, teal #2bc4a0, muted blue text #8fb3d1, red #e0565b. **Font:** Inter.
- **Sizes:** feed posts 1080x1350 (4:5); stories, reels and status 1080x1920 (9:16).
- **Every video uses `assets/music.mp3`**, Anar's approved track. Fade it out over the last 2.5 s at volume 0.85.
- Tone: friendly, practical, not too official. A hook in line 1, a question to drive comments, and a soft call to action.
- Templates are in `templates/`. Render with Playwright and Chrome (`/usr/bin/google-chrome`). Videos are filmed frame by frame using `film.py`, joined with ffmpeg concat, then the music is added.
- Check frames visually before rendering: no text overlapping the footer.

## Buffer
- Organization ID: `6b0e898ef9bd726dff36c0a1`
- LinkedIn (Top Academy page) channel: `6b0e8a608541f09ecb06236e`
- Instagram (@topacademycips, business) channel: `6b0e8e3a8541f09ecb06548c`
- Instagram feed image: type `post`. Instagram video: type `reel`, shouldShareToFeed true. Story: type `story`, using the 9:16 version.
- **ONE post per day, Mon–Sat (Anar's request, 27 Dec; replaces the earlier three-per-day rule).** Rotate the course each day: CIPS → Procurement & Supply Fundamentals → English for Supply Chain. Mix formats, but **mainly reels for Instagram** (Anar, 27 Dec): most days a short 9:16 video (fun chat, cartoon or character series, or a short educational video); an educational carousel only now and then. The post promotes its course with a call to action. Times (Baku), different for each network (Anar's choice, 27 Dec):
  | Network | Time |
  |---|---|
  | LinkedIn page | 13:30 |
  | Instagram (reel or feed post + story) | 19:30 |
  Use mode `customScheduled` with a `+04:00` dueAt. Do NOT use the Buffer queue, because its default slots include night times Anar rejected. Never post at night.
- **ONE APPROVAL PER DAY, THE EVENING BEFORE** (Anar's request, 19 Dec: he often missed morning messages). The daily task starts at about 20:37 Baku, Sunday to Friday, so that the NEXT posting day's post reaches Anar in ONE message at about 21:00 (his choice, 19 Dec). When Anar replies "approved", schedule that day's post on all channels (LinkedIn, Instagram reel/feed and story) at once and do not ask again. If he asks for changes, revise and ask again.
- Buffer free plan: at most 10 scheduled posts per channel at a time. One day is 1 LinkedIn and 2 Instagram (reel/feed + story), so schedule one day at a time.
- If approval arrives after a slot has passed: publish that channel now if it's between 08:00 and 21:00 Baku time; otherwise schedule it for the same time the next day.
- **NEVER publish or schedule anything without Anar's explicit approval** of that day's post.

## Daily workflow
0. **Research first (every day, before choosing the topic).** Use web search to check:
   - global procurement and supply chain news from the last few days (shipping and freight, tariffs and trade rules, supplier risk, AI in procurement, sustainability and ESG, commodity prices);
   - the Azerbaijan, Caspian and Middle Corridor market (logistics, public procurement rules, local business news, events in Baku);
   - CIPS news and events;
   - current LinkedIn and Instagram content formats and trends (popular hooks, reel formats, carousel styles).
   Tie the post to something current where it fits naturally, for example: "This week freight rates on X rose… here's what buyers should do". Use only facts you verified in reputable sources. Keep numbers exact and source them in the caption when you quote figures (e.g. "Source: Reuters"). Avoid politics. When you send the draft to Anar, tell him in one line which trend or news item inspired it.
   **Seasonality is mandatory (Anar's explicit request).** Every post must feel like it belongs to *this week* in procurement and supply. Before using anything from the ready lists, check it still fits; if a timelier angle exists, adapt the caption, or make new content instead. Verify dates with a search before stating them.
   Seasonal calendar to work from (extend it as the year goes on):
   - **December (now):** year-end rush and budget spend ("use it or lose it"), suppliers and carriers closing for the holidays, last order and shipping cut-off dates, the year-end stock count, closing open POs and invoices before year-end, contract renewals and price increases for January, 2027 budget and sourcing plans, annual supplier performance reviews, gifts and ethics (gifts from suppliers and conflicts of interest), the New Year peak in retail and food demand, and winter disruption to logistics (weather, Caspian ports, Middle Corridor rail).
   - **January:** new prices and contracts take effect, back-to-work backlogs, the lead-up to Chinese New Year (Asian factories close for weeks, so order early; verify the 2027 date), New Year sales targets, "new year, new skills" (enrol in CIPS or the courses).
   - **February–March:** Chinese New Year delays, preparation for Novruz in Azerbaijan (holiday demand and closures), spring tenders.
   - Plus any live news: tariffs, freight rates, port congestion, strikes, commodity prices, AI in procurement, ESG rules, Azerbaijan public procurement updates, and CIPS events or exam dates.
   Seasonal humour ideas: "Dekabrda satınalmaçı" (everyone wants everything before 31 December), "Təchizatçı: 'Bayramdan sonra' 🎄", the year-end stock count chaos, "the boss found unused budget on 28 December", "New Year's resolutions of a buyer".
1. Read `posts/LOG.md` to avoid repeating topics. **Also check what has already been shared (Anar's request, 2 Dec):** run Buffer `list_posts` with status `sent` for both channels (all pages) and compare the topics, captions and media URLs with every post you plan, including items from the ready lists and the calendar. Anar also posts some things himself, outside Buffer, so if a ready-made post may already be out, say so in the daily message. Never offer a post that has already been shared. Rotate: CIPS · Fundamentals · English for Supply Chain · practical procurement tip · Azerbaijani humour.
   **Engagement priority (Anar's explicit request):** funny, relatable short videos get the most attention. The "Satınalmaçının bir günü" chat video and the "Yük yoldadır" cartoon are the gold standard. **Every day: 1 post, rotating the course; mainly reels** (see the times table). Every humour video should still teach one small lesson and end with the course call to action. Ideas to vary the format:
   - chat with the boss, a supplier, finance, or the warehouse ("Təchizatçı: 'Yük yoldadır' 🚚 … 3 həftə sonra")
   - "Expectation vs reality" in procurement
   - "Types of suppliers" or "Types of buyers" character series
   - "When the invoice doesn't match the PO" reaction-style videos
   - English for Supply Chain comedy (funny misunderstandings in emails or calls)
   - tie-ins with current news or trends (from step 0) when they fit
   - **Animated cartoon characters** (`templates/video_9x16_cartoon.html`): SVG characters that blink, talk (mouth moves while their bubble shows), sweat, sip drinks; scenes such as the office, the beach and the warehouse. Reuse the recurring cast: the buyer (teal shirt), the supplier (orange Hawaiian shirt, sunglasses) and the boss.
   Keep them 20–35 s, vertical 9:16, with big text, emoji, pop-in animations and the shake effect on the punchline. Mainly Azerbaijani with small English subtitles, or English-first for English-course jokes. Never mock real companies or people.
2. Make the media: a feed version plus a 9:16 story version (for videos, the same 9:16 video can serve as reel and story).
3. Commit to `posts/YYYY-MM-DD/` and push to main.
4. The evening before (about 21:00 Baku), send Anar the next posting day's post (media plus full caption, labelled by course) in one message, with the exact plan (weekday, date, LinkedIn 13:30, Instagram 19:30). Ask for "approved" or changes. **If he doesn't reply, remind him TWICE more (Anar's request, 4 Dec; times changed 19 Dec):** about 1 hour after the approval message (~22:00, Anar's choice) and again the next morning at about 08:30 Baku, before the first slot. No other messages between 22:30 and 08:00, each time with a message and a phone notification saying the posts are still waiting and which slots are next. Cancel the reminders once he replies. Before making a post, check Buffer (list_posts) for anything already scheduled that day so you never double-book a slot.
5. After approval, create the Buffer posts, then confirm with the links.
6. Append a line to `posts/LOG.md`.

## Anar's personal LinkedIn: "CIPS with Anar" (Anar's request, 17 Dec: daily)
Goal: whenever his connections think of CIPS, they think of Anar (instructor) and Top Academy (the centre).
- Each posting day (Mon-Sat), add ONE extra draft to the approval message (sent the evening before), after the page post and clearly labelled "Your personal LinkedIn": an informative CIPS post in Anar's first-person voice.
- His personal profile is NOT connected to Buffer. Never schedule it on the Top Academy page: Anar posts it himself, and it needs no "approved".
- **Make it rich (Anar, 17 Dec: one card was "not quite enough"):** a 5-7 slide PDF carousel with real detail (modules, figures, exam facts, examples, myths) plus a full caption (about 1,800-2,700 characters, LinkedIn limit 3,000).
- Slides: `templates/personal_cips_card.py` (`card()` per slide, then `pdf()`; example in posts/2026-12-17/personal-linkedin/make.py; same look every day: real Top Academy logo, CIPS Approved Centre logo, his photo, "CIPS with Anar · #N"). Save to `posts/YYYY-MM-DD/personal-linkedin/` with caption.md. Increase the number each time.
- Teach first, sell last: one topic explained properly, a question for comments, then one line naming Top Academy as a CIPS Approved Study Centre. No prices. English first, short Azerbaijani part, 3-5 hashtags. Verify facts on cips.org. Do not invent personal stories or student results.
- Use a different CIPS angle from that day's page post. Done: 14 Dec video "Want to start CIPS, but...?"; #1 "What is CIPS? The complete guide" (17 Dec: levels, modules, exams, MCIPS, myths); #2 "The 5 rights of procurement" (18 Dec, worked carton example); #3 "MCIPS on a business card" (19 Dec: routes, MCIPS vs Chartered, CV tips, FCIPS); #4 "Inside CIPS Level 4: 8 modules, 8 real jobs" (21 Dec); #5 "How to prepare for a CIPS exam" (22 Dec: formats, 2027 dates, study plan); #6 "Your 2027 procurement calendar" and #7 "CIPS exams 2027: every date" (made 22 Dec at Anar's request, for reach and shares; posts/2026-12-22/personal-extra/); #8 "The CIPS Code of Conduct, in plain words" (23 Dec); #9 "Level 2, 3 or 4? Where to start CIPS" (24 Dec: modules, credits, hours, Level 2 syllabus update Nov 2027). #10 "Describe, explain, evaluate: what CIPS examiners want" (25 Dec: OR vs CR, command words); #11 "The CIPS Procurement & Supply Cycle: 13 steps" (26 Dec); #12 "Who can stop your purchase? Stakeholder mapping" (28 Dec: internal/external/connected, Mendelow); #13 "Make or buy? The decision behind every supplier" (29 Dec: CIPS 3 pillars); #14 "The Kraljic matrix" (30 Dec: 4 quadrants, food factory example); #15 "Supplier relationship management: not every supplier is a partner" (31 Dec draft: CIPS relationship spectrum, 5 steps); #16 "Supplier KPIs: measure what really matters" (1 Jan draft: OTIF, lead time, variance, SMART, CIPS 5 stages); #17 "Signed is not finished: contract management basics" (2 Jan draft: pre/post-award, CIPS 12-step cycle, dates and renewals).
- Next ideas: #18 a CIPS term explained: total cost of ownership (only after the page TCO carousel planned 5 Jan, different angle) · #18 contract terms everyone should know (Incoterms, payment terms, liability) or breach of contract

## Queue of ready-made content
**The content calendar Sheet is the source of truth for which post goes on which day and slot.** Ready-made files:
- `posts/2026-12-02/yuk-yoldadir.mp4`: ALREADY SCHEDULED in Buffer for 2 Dec (LinkedIn 18:00, Instagram reel and story 19:30). Do not schedule it again.
- `posts/2026-12-02/english-5-mistakes.mp4`: DO NOT USE. Anar says it was already shared.
- `posts/2026-12-02/holiday-emails/` (English for SC carousel, "Ask your suppliers before they close": 8 holiday email phrases): SCHEDULED 2 Dec (LinkedIn 13:30 as PDF, Instagram post + story 16:00).
- 3 Dec (APPROVED and in Buffer; do not schedule again): `posts/2026-12-03/cips-l2/` (CIPS L2 carousel + story), `posts/2026-12-03/english-10/` (English 10 phrases; slide 4 mistakes replaced because the old ones were in the 1 Dec post), `posts/2026-12-03/fun-dekabr-budget-holidays.mp4`.
- 4 Dec: `posts/2026-12-04/fun-by-vs-until.mp4` SCHEDULED 4 Dec (LinkedIn 18:00, Instagram reel + story 19:30). NOT yet posted, moved in the calendar: `posts/2026-12-04/incoterms/` (Sat 5 Dec afternoon) and `posts/2026-12-04/cips-l2m1/` (Mon 7 Dec morning). Captions in `posts/2026-12-04/captions.md`.
- 5 Dec (APPROVED and in Buffer; do not schedule again): `posts/2026-12-05/chasing-deliveries/` (English, LinkedIn 10:50 + Instagram 12:00), `posts/2026-12-04/incoterms/` (13:30 / 16:00), `posts/2026-12-05/fun-types-of-buyers.mp4` (18:00 / 19:30). Captions in `posts/2026-12-05/captions.md`.
- 8 Dec (APPROVED and in Buffer; do not schedule again): `posts/2026-12-08/stock-count/` (Fundamentals 09:30 / 12:00), `posts/2026-12-08/out-of-office/` (English 13:30 / 16:00), `posts/2026-12-08/fun-types-of-suppliers.mp4` (CIPS 18:00 / 19:30). Captions in `posts/2026-12-08/captions.md`.
- 10 Dec (APPROVED and in Buffer; do not schedule again): `posts/2026-12-10/supplier-review/` (CIPS 09:30 / 12:00), `posts/2026-12-10/price-increase/` (English 13:30 / 16:00), `posts/2026-12-10/fun-faktura-3way-match.mp4` (Fundamentals 18:00 / 19:30). Captions in `posts/2026-12-10/captions.md`.
- 19 Dec (APPROVED and in Buffer; do not schedule again): `posts/2026-12-19/new-year-peak/` (Fundamentals, published ~15:18 after late approval), "What is CIPS? The complete guide" from `posts/2026-12-17/personal-linkedin/` (CIPS 13:30 / 16:00), `posts/2026-12-19/fun-email-decoder.mp4` (English 18:00 / 19:30). Captions in `posts/2026-12-19/captions.md` EXTRA at Anar's request: "CIPS with Anar" #3 (MCIPS on a business card) shared on the pages at 16:35 (LinkedIn PDF, Instagram post + story).
- 21 Dec (APPROVED 20 Dec and in Buffer; do not schedule again): `posts/2026-12-21/january-kickoff-call/` (English 09:30 / 12:00), `posts/2026-12-21/sourcing-plan-2027/` (CIPS 13:30 / 16:00), `posts/2026-12-21/fun-last-week-todo.mp4` (Fundamentals 18:00 / 19:30). Captions in `posts/2026-12-21/captions.md`.
- 22 Dec (APPROVED 21 Dec and in Buffer; do not schedule again): `posts/2026-12-22/holiday-cover-plan/` (Fundamentals 09:30 / 12:00), `posts/2026-12-22/year-end-report/` (English 13:30 / 16:00), `posts/2026-12-22/fun-after-the-holidays.mp4` (CIPS 18:00 / 19:30). Captions in `posts/2026-12-22/captions.md`.
- 23 Dec (APPROVED 22 Dec and in Buffer; do not schedule again): Anar's own CIPS Level 2–4 ad `posts/2026-12-23/cips-levels-ad/` (10:00 LinkedIn + Instagram feed), `posts/2026-12-23/receiving-checklist/` (Fundamentals 13:30 / 16:00), `posts/2026-12-23/fun-next-year.mp4` (English 18:00 / 19:30). Captions in `posts/2026-12-23/captions.md`. (The "5 lessons for 2027" carousel moved to 24 Dec.)
- 24 Dec (APPROVED 23 Dec and in Buffer; do not schedule again): `posts/2026-12-24/contract-phrases-2027/` (English 09:30 / 12:00), `posts/2026-12-24/year-in-review-2026/` (CIPS "5 lessons for 2027", CTA "new Level 2, 3, 4 groups in January", 13:30 / 16:00), `posts/2026-12-24/fun-everything-urgent.mp4` (Fundamentals 18:00 / 19:30). Captions in `posts/2026-12-24/captions.md`.
- 25 Dec: NOT approved, NOT posted. The fun video went out 28 Dec; the first-PO and TCO carousels are still unposted (copies in posts/2026-12-28/).
- 28 Dec (APPROVED 27 Dec, first day of 1 post per day): `posts/2026-12-28/fun-on-mute.mp4` (English, LinkedIn 13:30, Instagram reel + story 19:30). NOT posted, ready for later days: `posts/2026-12-28/first-po-2027/` (Fundamentals) and `posts/2026-12-28/tco-cheapest-offer/` (CIPS TCO); captions in `posts/2026-12-28/captions.md`.
- 29 Dec (APPROVED 28 Dec ~22:00 and in Buffer; do not schedule again): `posts/2026-12-29/fun-tree-tender.mp4` (CIPS fun "Satınalmaçı yolka almağa gedir", LinkedIn 13:30, Instagram reel + story 19:30). Caption in `posts/2026-12-29/captions.md`.
- 30 Dec (APPROVED 30 Dec ~08:35 and in Buffer; do not schedule again): `posts/2026-12-30/fun-last-day-warehouse.mp4` (Fundamentals fun "İlin son iş günü. Anbar.", LinkedIn 13:30, Instagram reel + story 19:30). Caption in `posts/2026-12-30/captions.md`.
- 31 Dec (APPROVED 31 Dec ~08:30 and in Buffer; do not schedule again): `posts/2026-12-31/fun-congratulations-new-year.mp4` (English for SC fun "Congratulations with New Year!?", LinkedIn 13:30, Instagram reel + story 19:30). Caption in `posts/2026-12-31/captions.md` (Instagram uses "invoice 117" without # so it is not a hashtag). EXTRA at Anar's request: his own New Year and Solidarity Day greeting `posts/2026-12-31/new-year-greeting/`, shared now at ~15:43 (LinkedIn + Instagram feed post). Do not post again.
- 1 Jan 2027 (APPROVED 1 Jan ~10:38 and in Buffer; do not schedule again): `posts/2027-01-01/fun-types-of-cips-students.mp4` (CIPS fun "Types of CIPS students", LinkedIn 13:30, Instagram reel + story 19:30). Caption in `posts/2027-01-01/captions.md` (Instagram uses "1. 2. 3. 4." and "number 4" instead of "#1–#4" so they are not hashtags).
- 26 Dec (APPROVED 26 Dec ~09:05 and in Buffer; do not schedule again): `posts/2026-12-26/supplier-risk-2027/` (CIPS 09:30 / 12:00), `posts/2026-12-26/numbers-in-english/` (English 13:30 / 16:00), `posts/2026-12-26/fun-phone-ringing.mp4` (Fundamentals 18:00 / 19:30). Captions in `posts/2026-12-26/captions.md`.
- NOTE 22 Dec: Anar's own ad says new CIPS Level 2, 3 and 4 groups start in JANUARY, 500 → 300 AZN. Ask him to confirm the course facts (start date, levels, per-module price) before using them in new posts.
- `posts/2026-12-02/cips-path-to-mcips.mp4` (+ `-story.mp4` 9:16) (CIPS, 4:5 video, "CIPS in 30 seconds"): SCHEDULED 2 Dec (LinkedIn 09:30, Instagram reel + story 12:00).

## Ready list: fun videos (9:16, with music, rendered)
Use these for the daily FUN slot, one per day and oldest first, and still get Anar's approval in the daily message. When one is used, move the file to posts/YYYY-MM-DD/, log it, and delete its line here. Also keep making NEW fun videos (`templates/fun_lib.py` and `templates/fun_make_examples.py` contain reusable chat, cartoon and types-series builders), so this list never runs out.
- (empty: the faktura three-way-match video moved to posts/2026-12-10/ on 10 Dec. Make new fun videos with `templates/fun_lib.py`.)

## Ready list: educational carousels (4:5, 5 slides each)
Each folder has slide PNGs (1–5) plus a PDF. LinkedIn: post the PDF as a `document` asset (title = carousel title, thumbnailUrl = slide 1 raw URL). Instagram: post as a multi-image `post` with slides 1–5, plus a 9:16 story of slide 1 (make it with the story-frame method: slide centred on navy, header and contact lines). Use one per EDUCATIONAL slot when no timelier topic is better; still get approval.

## Content calendar (Sheet), keep it updated
Anar's timetable is a Claude Sheet: https://claude.ai/artifact/348kRrZMB6ed4yothka9Ms (artifact id `10a248b2-c3a6-44bc-aa69-5dd37bda6f72`, sheet "Calendar").
Columns: Date, Day, Course (CIPS / Fundamentals / English for SC), Status (Published / Scheduled / Needs approval / To be created), Topic, Format, LinkedIn, Instagram, Trend / seasonal angle, Media file, Notes.
Use the Claude Docs connector (guide topic.sheets first). Each day: plan from it; when you change a day's topic, update its row; after Anar approves and you schedule, set Status to "Scheduled"; the next day, mark yesterday's as "Published". Always keep about 10 days ahead filled in, adding new rows at the bottom (Mon–Sat, 1 row per day from 28 Dec, rotating the course). From 29 Dec the Calendar has 1 row per day (rebuilt 27 Dec at Anar's request). Ideas that dropped out are on the sheet "Backlog" (course, idea, format, season): pick from it when planning new days, and delete a backlog row once its idea is used. The 28 Dec first-PO and TCO carousels are planned for 2 Jan and 5 Jan. Never delete rows Anar edited, and never overwrite his edits; if he changed a row, follow his version.
