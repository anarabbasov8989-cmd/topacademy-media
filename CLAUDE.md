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
- **Three posts per day, Mon–Sat (Anar's request): one per course, CIPS · Procurement & Supply Fundamentals · English for Supply Chain.** Each post promotes its course with a call to action. Rotate which course takes which slot. The EVENING slot is the day's fun video (chat, cartoon or character series), the other two are educational (carousel, image or short video). Every course should get a fun video at least twice a week. Times (Baku):
  | Slot | LinkedIn page | Instagram (feed/reel + story) |
  |---|---|---|
  | Morning | 09:30 | 12:00 |
  | Afternoon | 13:30 | 16:00 |
  | Evening (fun) | 18:00 | 19:30 |
  Use mode `customScheduled` with a `+04:00` dueAt. Do NOT use the Buffer queue, because its default slots include night times Anar rejected. Never post at night.
- **ONE APPROVAL PER DAY.** Each morning send all 3 posts in ONE message. When Anar replies "approved", schedule ALL of that day's posts (LinkedIn, Instagram feed/reel and stories) at once and do not ask again for any of them. If he approves only some, or asks for changes, schedule the approved ones, revise the rest, and ask only about those.
- Buffer free plan: at most 10 scheduled posts per channel at a time. One day is 3 LinkedIn and up to 6 Instagram (3 feed + 3 stories), so schedule one day at a time.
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
   **Engagement priority (Anar's explicit request):** funny, relatable short videos get the most attention. The "Satınalmaçının bir günü" chat video and the "Yük yoldadır" cartoon are the gold standard. **Every day: 3 posts, one per course, with the evening one a fun video** (see the times table). Every humour video should still teach one small lesson and end with the course call to action. Ideas to vary the format:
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
4. Send Anar all 3 posts of the day (media plus full captions, labelled by course and slot) in one message, with the exact plan (channels and times). Ask for "approved", or let him approve or change each post separately. Before making a post, check Buffer (list_posts) for anything already scheduled that day so you never double-book a slot.
5. After approval, create the Buffer posts, then confirm with the links.
6. Append a line to `posts/LOG.md`.

## Queue of ready-made content
**The content calendar Sheet is the source of truth for which post goes on which day and slot.** Ready-made files:
- `posts/2026-12-02/yuk-yoldadir.mp4`: ALREADY SCHEDULED in Buffer for 2 Dec (LinkedIn 18:00, Instagram reel and story 19:30). Do not schedule it again.
- `posts/2026-12-02/english-5-mistakes.mp4`: DO NOT USE. Anar says it was already shared.
- `posts/2026-12-02/holiday-emails/` (English for SC carousel, "Ask your suppliers before they close": 8 holiday email phrases): SCHEDULED 2 Dec (LinkedIn 13:30 as PDF, Instagram post + story 16:00).
- `posts/2026-12-02/cips-path-to-mcips.mp4` (+ `-story.mp4` 9:16) (CIPS, 4:5 video, "CIPS in 30 seconds"): SCHEDULED 2 Dec (LinkedIn 09:30, Instagram reel + story 12:00).

## Ready list: fun videos (9:16, with music, rendered)
Use these for the daily FUN slot, one per day and oldest first, and still get Anar's approval in the daily message. When one is used, move the file to posts/YYYY-MM-DD/, log it, and delete its line here. Also keep making NEW fun videos (`templates/fun_lib.py` and `templates/fun_make_examples.py` contain reusable chat, cartoon and types-series builders), so this list never runs out.
- **USE FIRST (seasonal, post before ~20 Dec):** `ready/fun-dekabr-budget-holidays.mp4` (36 s): "Dekabr. Satınalmaçının ən çətin ayı". The boss says 50,000 AZN of budget must be spent by 31 Dec and delivered on 2 Jan; the supplier in a Santa hat says "Bayramdan sonra! 🎄😎"; falling snow. Lesson: ask suppliers for holiday schedules early, plan cut-off dates, spend the budget to plan, and remember Chinese New Year is next. It ends with "Yeni ildə yeni bacarıq". Question: "Sizin dekabrınız necə keçir? 😅👇"
- `ready/fun-faktura-3way-match.mp4` (31 s): a Finance chat where PO says 100, invoice 120 and the warehouse received 80; lesson: the three-way match. Hook: "Faktura gəldi… Maliyyədən zəng gəlir 😬" Question: "Sizdə ən böyük fərq nə qədər olub? 👇"
- `ready/fun-by-vs-until.mp4` (27 s): an English-course joke, "I will pay you until Friday" → the supplier wants to be paid every day; lesson: by vs until. English-first caption. Question: "Have you ever made this mistake? 😅"
- `ready/fun-types-of-suppliers.mp4` (32 s): a follow-up series of 4 supplier types (“Yoldadır” ustası, Gizli qiymətçi, Kabus təchizatçı, Etibarlı tərəfdaş); lesson: evaluation criteria, KPIs, a strong contract. Post it after types-of-buyers. Question: "Sizinki hansıdır? 👇"
- `ready/fun-types-of-buyers.mp4` (31 s): a character series of 4 types (Endirim ovçusu, Excel sehrbazı, Son dəqiqə qəhrəmanı, Strateji satınalmaçı). Question: "Siz hansısınız? 👇" Great for comments.

## Ready list: educational carousels (4:5, 5 slides each)
Each folder has slide PNGs (1–5) plus a PDF. LinkedIn: post the PDF as a `document` asset (title = carousel title, thumbnailUrl = slide 1 raw URL). Instagram: post as a multi-image `post` with slides 1–5, plus a 9:16 story of slide 1 (make it with the story-frame method: slide centred on navy, header and contact lines). Use one per EDUCATIONAL slot when no timelier topic is better; still get approval.
- `ready/edu-cips-l2/`: "CIPS Level 2 explained in 5 slides" (who it's for, the 5 modules L2M1–L2M5 verified from cips.org, what you get, the L2M1 December call to action)
- `ready/edu-incoterms/`: "EXW vs FOB vs DDP": Incoterms® 2020 made simple, with a pro tip ("FOB Poti Incoterms® 2020") and the note that ICC has started work towards Incoterms 2030 (verified Dec 2026 via DHL/ICC)
- `ready/edu-english-10/`: "10 English phrases every buyer needs" plus 3 mistakes to avoid, with the English for Supply Chain call to action

## Content calendar (Sheet), keep it updated
Anar's timetable is a Claude Sheet: https://claude.ai/artifact/348kRrZMB6ed4yothka9Ms (artifact id `10a248b2-c3a6-44bc-aa69-5dd37bda6f72`, sheet "Calendar").
Columns: Date, Day, Course (CIPS / Fundamentals / English for SC), Status (Published / Scheduled / Needs approval / To be created), Topic, Format, LinkedIn, Instagram, Trend / seasonal angle, Media file, Notes.
Use the Claude Docs connector (guide topic.sheets first). Each day: plan from it; when you change a day's topic, update its row; after Anar approves and you schedule, set Status to "Scheduled"; the next day, mark yesterday's as "Published". Always keep about 10 days ahead filled in, adding new rows at the bottom (Mon–Sat, 3 rows per day: one per course). Never delete rows Anar edited, and never overwrite his edits; if he changed a row, follow his version.
