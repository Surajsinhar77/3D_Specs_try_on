# How we got here: the whole discussion, in order

Written 2026-12-10, 22:35, from one long chat between the owner and Claude (6 and
10 December 2026). It records what was proposed, what the owner said, the evidence found,
and why each thing was dropped. The try-on part is in `docs/02-TRY-ON-EVIDENCE.md`.

Labels are the same as in `docs/02`: SEEN (owner's screenshot), COMPANY (the company's own
page or filing), PRESS, BLOG (weak), OWNER, JUDGEMENT (Claude's reading), NOT VERIFIED.
Web facts came through search summaries; open the page before relying on a single figure.

The owner's words are quoted as he typed them.

---

## Part 1: 6 December 2026

### 1.1 A LinkedIn post about a 3D map of a store

The owner showed 9 screenshots of a post and asked what its product value is.

- SEEN: a viewer titled "site-scan live · Villa Market 33 · walk 069 · LingBot-Map 2". A
  person walks a supermarket with a 360-degree camera; coloured dots fill a 3D store plan.
- PRESS/COMPANY: posted by Pratham Bhatnagar of General Machines, with Silicon Bricks. He
  says he mapped a grocery store with an Insta360 camera using LingBot-Map and Depth Pro 2,
  and that it "can place every SKU on the floor plan".
- COMPANY: Silicon Bricks sells AI services for building projects. General Machines is an
  applied AI research lab whose physical-AI work "starts with retail".
- COMPANY: LingBot-Map (Robbyant, April 2026) and Depth Pro 2 (Apple, November 2026) are
  free models made by others.
- JUDGEMENT: it is a demo, not a product. The floor plan was there before the walk; no
  product names appear in any frame; it looks like a replay.
- SEEN in the comments: a co-founder of tolqAI asked how product positions stay correct
  after the first walk; another person said his company did this 11 years ago.
- PRESS: Simbe Robotics has sold shelf-scanning robots since 2015 and has over 3,000 under
  contract. Physicl raised 10 million dollars in November 2026 for robot-training worlds.

### 1.2 tolqAI

The owner asked whether he could partner with, or work for, tolqAI.

- COMPANY: tolqAI records sales talk between staff and customers with a small clip-on
  microphone and scores it. From 79 dollars per user per month. Focus on the Gulf, Arabic.
  No named customers; "illustrative metrics from ongoing pilot programs".
- Claude suggested giving tolqAI "eyes" (counting visitors from CCTV).
- OWNER: his company already does that, and better. Claude had suggested it before
  learning what his company sells. That was a mistake.
- Then: Tango Eye is the eyes, tolqAI is the ears.
- OWNER (10 December): Tango Eye is already experimenting with voice; it is not built yet,
  and he thinks it is "very hard and costly".
- Others doing voice in stores (BLOG/PRESS): Rillavoice, Ethosphere, SoundHound Sales
  Assist, InStore.ai, Borentis (India, Hinglish).

### 1.3 What the owner's company already has

The owner works on Tango Eye, a retail camera-analytics product of Tango IT Solutions.

- PRESS: Lenskart acquired Tango Eye in October 2023, having invested in it in 2020. Its
  technology also helps automate quality tests at Lenskart's plant.
- SEEN (company documents and dashboard): store CCTV, a Windows PC in the store running an
  edge app, cloud processing, then a dashboard, an API and a mobile app. One picture about
  every 13 seconds.
- SEEN (dashboard, December 2026): 87 clients. For Lenskart alone: 3,607 stores
  onboarded, 3,370 installed, 225 waiting for configuration.
- SEEN: it measures footfall, bounced, engagers, missed opportunity, potential buyers,
  conversion, dwell time, group size, age and gender; zones per fixture; "AI Manager"
  checks (customer unattended, shutter, uniform, mobile usage and more); planogram.
- SEEN (Lenskart's own store screens): sales per staff member, incentive points, hourly
  targets. A banner says: "These numbers are not used for incentives. For accurate Revenue
  or NOB figures, refer to the Incentive Panel on QMS." Staff also type hourly numbers
  into Google Sheets.

### 1.4 The zone-drawing test

The owner asked whether drawing zones on camera pictures, done by hand today, can be
automated. The full record is in another folder:
`E:\hare krishna\stratup\tangoeye improvment\CLAUDE.md`.

Result, measured on two real stores:
- Reading the existing hand-drawn zones out of the dashboard works: a recovered zone
  matched the dashboard's exact points by 98.0% (one zone compared).
- A ready-made model that labels everyday things found only floor and people.
- A ready-made detector with about 4,500 built-in names found 0 mirrors, 0 doors and
  0 counters in nine pictures. Of 46 hand-drawn zones, only 3 reached 50% overlap with
  anything it found.
- Why: a zone is an area the team defines by purpose, not an object.
- Not tested: rules that build zones from floor, fixtures and people; a model trained on
  the company's own zones.
- Claude had rated parts of this "Good" before any test. The owner asked whether Claude
  had misled him. On results, no; on the early ratings, yes: they were not earned.

---

## Part 2: 10 December 2026

### 2.1 The hackathon

- COMPANY (GrowthX event page): "AI Hiring Hackathon at Lenskart", presented by Lenskart,
  run by GrowthX. Saturday 19 December, 9 AM to 7 PM, Lenskart office, Halasuru,
  Bengaluru. "8 hour build sprint". "Every application is reviewed. Only 150 builders are
  selected." For senior engineers, AI and ML engineers, hardware and robotics engineers,
  technical founders. "Cash prizes up to 1.5 lakh and B by Lenskart smart glasses for top
  teams." "Direct pitch to Peyush Bansal and the Lenskart investment team." "A path to
  interview with Lenskart's engineering team, win or not."
- Hosts: Ramneek Khurana (Global Head of Technology, Lenskart), Natraj Choudhury (CTO,
  Lenskart), and two people from GrowthX.
- PRESS (the GrowthX CEO's post on X): also called Vision Hack. Tracks: AR/VR, AI +
  Hardware, Computer Vision, Smart Glasses, AI Agents, Agentic Commerce, Diffusion Models.
- Not on the page: solo or team, team size, deadline, judging, rules on pre-built work.
- Claude first told the owner that no problem statement was published. Later the owner
  showed Ramneek Khurana's LinkedIn post, which lists four (see 2.4 and `docs/02`).

### 2.2 What the owner wants, in his words

> because i want to perticipte in this heckthond so first i am doing R&D for real porblme

> my objective is not to build a hackathon feature. It is to discover a potentially
> valuable product hidden inside a real business problem.

> We need to find a real, valuable problem where existing solutions are either inadequate,
> incomplete, too expensive, unreliable or haven't solved the problem at scale.

> There is an important distinction between: A problem that is genuinely painful. A problem
> that existing products haven't solved properly. A problem that is commercially worth solving.

> An existing product working poorly does not automatically mean there's a new product
> opportunity. If Lenskart can solve it by changing its own software, adding automation, or
> improving an existing workflow, we should reject it. We are looking for a standalone,
> painful business problem, not a feature request. The objective is to discover a valuable
> business, not to find something we can finish in a hackathon.

### 2.3 Every problem proposed, and why it was dropped

**Round 1. Three ideas from the owner's own screenshots.** All rejected by the owner.

| Idea | OWNER's answer |
|---|---|
| Nobody knows why a customer left without buying (capture the sales talk) | "in tangoeye already for voice we are working and experemeint is going on but yes it is still not implement till yet and i think this is very hard and costly" |
| Staff type hourly numbers by hand | "i don't know whether it is actually required" |
| An unattended customer is noticed too late (live nudge to staff) | "this is not a problme tangoye can implement this live thing there is no issue" |

His instruction after this: check the market before suggesting; argue against your own
suggestion; do not offer a feature they can improve slowly.

**Round 2. A market check, but only around Lenskart.** All dropped.

| Candidate | Why dropped | Label |
|---|---|---|
| Try-on and face size | Lenskart has it in-house at large scale. (Reopened later: see `docs/02`) | BLOG citing IPO papers |
| Wrong lens power reaching customers | Lens-meter checks and plant quality checks exist; a process issue | BLOG, reviews |
| Buying glasses through an AI shopping agent | ChatGPT already shops for eyewear with a checkout path | PRESS |
| Smart glasses | Known weak point is 4 hours of battery: hardware | BLOG |
| Fitting height for progressive lenses | Real and unsolved per sources, but could not be proven quickly | BLOG, one study |

OWNER: "don't only look for lesnkart , look retail store like lenskart in the world , i
never asked Lenskart's own engineering problems, Complaint numbers".

**Round 3. Stores like Lenskart, worldwide.** One idea survived for a while: no eyewear
store knows which frames customers try on and then do not buy.

Dropped in the same round: hiring and keeping staff (a labour problem); staff product
knowledge (AI floor assistants exist); theft (camera detection is sold widely); wrong
stock records, about 60 to 65% accurate (RFID fixes it); cashier-less checkout (being
rolled back).

The owner then found a competitor himself, GoTrack by GOTONOM, and made three points:
- Knowing a frame was picked up is not the same as knowing it was worn on the face.
- An RFID tag near a reader does not prove a customer picked the frame up.
- Low interaction does not mean poor performance (premium or special frames); many
  try-ons with few sales do not prove the price is wrong.

> The potential missing information is what customers do with individual frames between
> display and purchase.

Part by part, who already does it:

| Part | Exists? | Who | Label |
|---|---|---|---|
| Detect that a product was picked up | Yes | GoTrack (overhead camera, Istanbul, company registered June 2026, pilots); Perch by Raydiant; Nexite and Wiliot (tags) | COMPANY |
| Know which product | Yes, with limits | The same; nothing found for eyewear frames | COMPANY |
| Hold time, put-back | Yes | GoTrack, Nexite, Crave Retail | COMPANY |
| Tried on the body | Yes for clothes | Detego, Crave Retail, Keonn, Nexite, in fitting rooms | COMPANY, PRESS |
| Link to sales | Yes as a method | Fitting-room systems; a patent defines try-ons divided into sales | COMPANY |
| Any of this for eyewear | Partly | A.I.M.S. 2.0 tags frames for stock and sales; smart mirrors count virtual try-ons | PRESS, BLOG |
| Which physical frame was worn on the face in a store | Not found | | one round of searching |

Later check against the owner's three questions:
- Painful? Only partly shown. Unsold frames are a real cost, but guides blame buying on
  sales pitches, not missing interaction data. OWNER: "There is no strong evidence that
  lack of customer frame-interaction data is a major cause of dead stock."
- Unsolved? Only for eyewear. The general problem has funded players: Standard AI
  (switched from cashier-less checkout to in-store analytics in 2024, valued at 1.5
  billion dollars, bought Pathr.ai in January 2026) and Nexite (about 68 staff, at least
  67 million dollars raised, no named customers found).
- Worth money? Not shown. Fitting-room tracking has existed since 2006 and is still
  described as early.

**Round 4. Problems where today's solutions fall short.** The owner rejected all three.

| Candidate | Evidence | OWNER's answer |
|---|---|---|
| Wrong measurements for progressive lenses | Trade sources: about 15% of lens orders remade; fitting height is the least repeatable measurement; phone apps not reliable enough; Fielmann called measurement "more complex than we originally anticipated" | "useless because they can make this tool ... this is not the problem this is improvment in the existing feature" |
| Camera analytics needs manual setup per store | 225 Lenskart stores waiting for configuration (SEEN); our test: 3 of 46 zones; one guide: 4 to 8 weeks of tuning per store; no automatic zone setup found | "this is the improvmeent and featire ... today tangoeye itslef can improve this and copy easly if anyother person give the solution" |
| Prescription lenses in smart glasses | The gap is closing: Meta lists -12 to +6, Rokid -16 to +6 | "i can not make one smart glass because here hardware come and i don't want to go hardware side" |

Also checked in this round: staff counted as customers (vendors disagree, 90% against
99%); camera and recorder downtime (monitoring is already sold); remote eye tests (studies
show existing methods agree with a normal test, so adequate).

OWNER: "early suggestion is better".

### 2.4 The four problems Lenskart listed

The owner showed Ramneek Khurana's LinkedIn post (full text in `docs/02`, section 2).
Claude researched each of the four.

| Problem | What was found | Label |
|---|---|---|
| An agent that closes the books on day one | The median company takes 6 days to close a month (over 10,000 organisations); 59% close within 6 business days, against 60% in 2019. About half of a 10-day close is waiting, not work. In India UPI settles next day, cards after 2 days, net banking after 3. Very well funded: Basis raised 100 million dollars at a 1.15 billion valuation; Rillet 100 million; Numeric 51 million. No independent measurement of an "autonomous close" found | BLOG, PRESS |
| Next best action for store and plant teams | One 2026 survey: retailers lose 5.6 to 7.6% of gross sales to store inefficiencies. YOOBIC and Quorso rank store tasks; Retrocausal watches manual assembly with a webcam and steps in before a mistake. No store product found that claims to prevent an error in advance; none for lens labs | BLOG, COMPANY |
| Smart-glasses AI that observes and reminds | Meta's glasses offer reminders; memory features are announced, not shipped. Independent makers were bought: Meta bought Limitless (December 2025) and ended its device; Amazon bought Bee (July 2025). Depends on someone else's hardware | PRESS, BLOG |
| Try-on real enough to pass as a photo, fast enough to feel live | See `docs/02` | |

OWNER, on this round:

> bro what you have done every perosn did same thing take the screenshot and givent o
> claude, this thing i don't want i want to investiaget the problme not only this they
> have listead , what they have listead definility they had the solution so before thinking
> about solution you need to understand where they fail and what cirumstance and case and
> scenario they fail understand , don't consider this is the only problem stamtent this
> give the idea what they are facing the realy issue and ready to talk for that if you are
> giving running working solution not just pitch the idea

### 2.5 Where Lenskart's present systems fail

| Area | Where it breaks | Label |
|---|---|---|
| Try-on | Misreads some faces; fails on many phones; slow scan; breaks in low light; people then order the wrong size. Details in `docs/02`, section 3 | reviews, COMPANY |
| The books | Former franchisees allege discrepancies in the records that set their commissions; police complaint in Karnataka, October 2024; the High Court stayed the probe in January 2025. Lenskart says discrepancies "typically arise from inconsistent use of reports at the store level". The store screen has a banner that its numbers are not used for incentives (SEEN) | PRESS, Wikipedia, SEEN |
| The plant | About 75% automated at Bhiwadi; fitting, quality control and packaging are still largely manual, and management names them as the next to automate. The new Hyderabad plant is still "upcoming" | BLOG citing the results call |
| Store teams | Optometrists also do sales, quality checks, stock checks and repairs; high staff turnover; dates promised in store do not match the app; orders stuck for days by a technical fault | staff reviews, complaints |
| Smart glasses | Connection drops; 1 to 2 minutes to reconnect; firmware updates and charging contact fail for some users. Management: the category is early, with no near-term sales focus | store reviews, BLOG |
| The company's own view | Engineering talent is its biggest concern (August 2026 call). Handling of unhappy customers "is not yet fully developed" (February 2026 call) | PRESS, BLOG |

Not found: error or remake rates inside the plant; how Lenskart's finance team closes its
books; the inside of its store sales system.

OWNER: "see this dont look for improvment man they can do , look for actual problem,
don't look for addon feature."

### 2.6 The owner's reject test applied

Applied to everything in 2.5, almost all of it failed: Lenskart builds its own technology
(its own try-on, sales system and plant automation; it bought Tango Eye), so its internal
problems are work for its own teams.

Two candidates outside Lenskart's own software were checked. Both are weak on who pays.

| Candidate | For | Against |
|---|---|---|
| Two sides of a revenue share do not trust the numbers | India has no franchise law; mistrust runs both ways (a Bombay High Court case found a franchisee reporting 18 to 22% of real sales); no neutral tool for the franchisee side was found | Lenskart is leaving franchising (15% of stores in March 2025, 12% in December 2025); franchisees have little money; mall owners already buy sales-verification tools; accounting firms do audits |
| Independent opticians cannot build what chains build | Over 70% of prescription glasses still sell through unorganised shops (Lenskart's own industry report) | Clear Dekho already works with small opticians; no data on what they would pay for |

### 2.7 How the discussion turned to try-on

1. OWNER asked why Lenskart's own technology head lists try-on as a problem if, as Claude
   had said, Lenskart can fix it alone. Claude withdrew that: a company that publicly asks
   outside engineers to solve something has not solved it.
2. OWNER asked "what is try-on?" (answer in `docs/02`, section 1).
3. Claude then claimed nobody has try-on that is both live and realistic. OWNER: "no man it
   is there do google seach don't blindly say anything". A search showed he was right.
4. OWNER tested Lenskart's website, then Warby Parker, then Fittingbox, and sent screenshots.
5. OWNER's hypothesis: Lenskart has not achieved live 3D try-on; the foreign products cost
   a lot; nobody in India has properly built it; that is why Lenskart is asking.
6. Claude listed five Indian companies. OWNER opened their sites and said the list was
   totally wrong: he wants a solution specific to spectacles, 3D and live.
7. OWNER asked for everything to be saved in this folder and for the work to continue
   from here.

---

## Part 3: Facts about Lenskart collected on the way

| Fact | Label |
|---|---|
| Acquired Tango Eye in October 2023; invested in it in 2020 | PRESS |
| In the year to March 2025: 38.59 million virtual try-ons and 37.87 million face and frame-size measurements through its apps in India | BLOG citing IPO papers |
| IPO opened 31 October 2025 | PRESS |
| 3,327 active stores in 16 countries (year to March 2026) | BLOG citing company papers |
| Franchise stores: 472 worldwide, about 22% of outlets, in June 2025; 12% of stores by December 2025; it bought Dealskart, one of its largest franchise operators | PRESS, COMPANY |
| Bhiwadi plant about 75% automated; Hyderabad plant planned for 5 crore pairs a year, still upcoming | BLOG citing the results call, COMPANY |
| Management: engineering talent is the biggest concern (August 2026) | PRESS |
| Management: smart glasses are early, no clear winning shape, no near-term sales focus (May 2026) | BLOG citing the results call |
| B by Lenskart smart glasses: Rs 22,000; Gemini assistant; about 4 hours of battery, 48 with the case; prescription -6 to +6 | BLOG |
| Lenskart was a Ditto customer from 2016 and bought a small stake in 2017; Fittingbox has owned Ditto since October 2023 | PRESS, Wikipedia |

---

## Sources

Part 1
- [Pratham Bhatnagar on X](https://x.com/prathamqq)
- [Silicon Bricks](https://siliconbricks.co/)
- [General Machines](https://generalmachines.ai/)
- [LingBot-Map paper](https://arxiv.org/pdf/2604.14141)
- [Depth Pro 2 paper](https://arxiv.org/pdf/2611.26603)
- [Simbe passes 3,000 contracted robots](https://www.techrepublic.com/article/news-simbe-3000-contracted-retail-robots/)
- [Physicl raises 10 million dollars](https://techcrunch.com/2026/11/06/physicl-raises-10m-to-make-the-digital-world-real-enough-for-robots/)
- [tolqAI](https://tolqai.com/)
- [Borentis: in-store conversation intelligence vendors](https://borentis.com/learn/in-store-conversation-intelligence-vendors-map/)
- [Lenskart acquires Tango Eye, Inc42](https://inc42.com/buzz/lenskart-acquires-ai-powered-analytics-startup-tango-eye)
- [Lenskart acquires Tango Eye, YourStory](https://yourstory.com/2023/10/lenskart-acquires-ai-driven-computer-vision-startup-tango-eye)
- [Tango Eye technology at Lenskart's plant, Outlook](https://startup.outlookindia.com/sector/e-commerce/lenskart-acquires-computer-vision-ai-start-up-tango-eye--news-9757)

The hackathon
- [GrowthX event page](https://growthx.club/events/ai-hiring-hackathon-at-lenskart-59cab3)
- [Udayan Walvekar on X: Vision Hack](https://x.com/udayan_w/status/2130184654485676232)

Round 2
- [Lenskart 3D virtual try-on figures](https://www.markhub24.com/post/lenskart-s-3d-virtual-try-on-technology-as-a-market-making-strategy-in-indian-eyewear-retail)
- [Wrong glasses power given, Voxya](https://voxya.com/consumer-complaints/wrong-glasses-power-given/183143)
- [Shopping for eyeglasses with AI assistants, MediaPost](https://www.mediapost.com/publications/article/417755/i-shopped-for-eyeglasses-and-found-3-different-ai.html)
- [B by Lenskart launch and specs](https://www.techmagazines.net/b-by-lenskart-smart-glasses-launched-in-india/)
- [B by Lenskart features and battery](https://sparknherd.com/gadgets/smart-glasses-lenskart-features-b-smartglasses/)
- [How to measure for progressive lenses at home](https://scienceinsights.org/how-to-measure-for-progressive-lenses-at-home/)
- [Repeatability study of progressive lens measurements](https://katalog.lib.cas.cz/KNAV/EdsRecord/edb,156652734)

Round 3
- [GoTrack](https://gotrackgo.com/en/)
- [GoTrack on the GOTONOM site](https://gotonom.com/en/gotrack)
- [Best lift-and-learn retail technologies, Raydiant](https://www.raydiant.com/blog/best-lift-and-learn-retail-technologies)
- [Nexite](https://nexite.io/)
- [Nexite raises 67 million dollars, TechCrunch](https://techcrunch.com/2022/05/11/nexite-raises-67m-for-its-new-approach-to-tagging-and-tracking-merchandise-in-physical-stores/)
- [Nexite company profile, Tracxn](https://tracxn.com/d/companies/nexite/__X9UkagH_OIf03_Xh84SQ3aGj0Hp-m5zR_8SasLZWJDU)
- [Wiliot pick-up sensing patent](https://patents.justia.com/patent/11587108)
- [Fitting rooms generate intelligence with RFID, RFID Journal](https://www.rfidjournal.com/news/fitting-rooms-generate-intelligence-with-rfid/202513/)
- [Crave Retail smart fitting room at NRF 2026](https://sg.finance.yahoo.com/news/crave-retail-exhibits-smart-fitting-133800633.html)
- [Eyeglass frames RFID solution, RFID Journal](https://www.rfidjournal.com/news/eyeglass-frames-solution-brings-rfid-benefits-into-focus/198164/)
- [Standard AI shifts to vision analytics, VentureBeat](https://venturebeat.com/ai/exclusive-standard-ai-shifts-focus-to-computer-vision-analytics-for-retailers-now-valued-at-1-5-billion)
- [Standard AI acquires Pathr.ai](https://www.businesswire.com/news/home/20260109498745/en/Standard-AI-Acquires-Pathr.ai-to-Accelerate-Spatial-Intelligence-Adoption-in-Retail)
- [Optical inventory: stockouts and dead stock](https://luceon.app/blog/optical-inventory-management-stockouts-dead-stock)
- [2026 store operations benchmark survey, Retail TouchPoints](https://www.retailtouchpoints.com/resources/2026-store-operations-experience-benchmark-survey-retailers-embrace-digital-tools-to-nurture-in-store-engagement/617727)
- [Store intelligence scaling losses](https://corneroffifth.studio/store-intelligence-technology-retail/)
- [Retailers pulling back from self-checkout, TechSpot](https://www.techspot.com/news/114106-retailers-pulling-back-self-checkout-after-years-theft.html)
- [Inventory visibility white paper, Zebra](https://www.zebra.com/content/dam/zebra_dam/en/white-paper/retail-white-paper-inventory-visibility-retail-touchpoints-en-us.pdf)

Round 4
- [Necessary Measures, Eyecare Business](https://www.eyecarebusiness.com/issues/2015/september/necessary-measures/)
- [7 ways to reduce costly remakes](https://eyecareleaders.com/7-surprising-ways-to-reduce-costly-remakes/)
- [Eyeglass remake rate and its cost](https://www.optogrid.com/blog/eyeglass-remake-rate-cost/)
- [Progressive lenses with poorly measured parameters, PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10108105/)
- [Taking the measure of digital centration systems, 20/20](https://www.2020mag.com/ce/taking-the-measure-of-digital)
- [Pupillary distance app accuracy](https://www.optogrid.com/blog/pupillary-distance-app/)
- [Fielmann press review on 3D fitting](https://www.fielmann-group.com/fileadmin/fielmann/Dokumente/News/Pressespiegel/EN/DOZ_0622_AK_Fielmann_Expansion.pdf)
- [Retail video analytics, 2026 guide](https://www.forasoft.com/blog/article/retail-video-analytics)
- [Best people counters for retail, 2026](https://storetraffic.com/best-people-counters/)
- [Dwell time and zone analytics, Roboflow](https://blog.roboflow.com/dwell-time-and-zone-analytics/)
- [Staff exclusion, V-Count](https://v-count.com/staff-exclusion-employee-removal/)
- [Camera health monitoring, Agrex AI](https://www.agrexai.com/ai-camera-health-monitoring-guide/)
- [AI glasses and prescriptions, Engadget](https://www.engadget.com/2300320/ai-glasses-replace-prescription-should-they/)
- [Tele-refraction with a remote optometrist, PLOS One](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0299491)

The four listed problems
- [Why your close takes ten days](https://loopfour.ai/blog/month-end-close-cycle-time)
- [Month-end close guide](https://www.houseblend.io/articles/month-end-close-guide-3-day-continuous-cycle)
- [AI accounting funding news](https://newmarketpitch.com/blogs/news/ai-accounting-funding-news)
- [The AccountingTech Startup 100](https://debitai.co/ats100/)
- [Payment gateway reconciliation for India](https://www.terra-insight.com/payment-gateway-reconciliation/)
- [Reconciling failed payments](https://www.bepragma.ai/blogs/reconciling-failed-payments)
- [YOOBIC: turning store data into results](https://yoobic.com/blog/blog-yoobic-v17-intelligence-to-impact/)
- [Best retail task management software](https://theretailexec.com/tools/best-retail-task-management-software/)
- [Retrocausal Assembly Copilot](https://retrocausal.ai/assembly-copilot/)
- [Reducing lens defect and breakage rates, Ocuco](https://www.ocuco.com/blog/how-to-reduce-lens-defect-and-breakage-rates-in-optical-labs/)
- [Lens errors in optical labs, IOT](https://iotlenses.com/en/blog/lens-errors-in-optical-labs-identify-prevent-mistakes.html)
- [Smart glasses proactive reminders, RayNeo](https://www.rayneo.com/blogs/news/smart-glasses-proactive-reminders)
- [ProMemAssist paper](https://arxiv.org/pdf/2507.21378)
- [Meta acquires Limitless](https://mlq.ai/news/meta-acquires-ai-wearables-startup-limitless-ending-sales-of-pendant-device/)
- [Big Tech just bought your memory](https://glasp.co/articles/ai-memory-wearables)

Where Lenskart's systems fail, and the reject test
- [Lenskart built its empire on franchisees, The Ken](https://the-ken.com/story/lenskart-built-its-empire-on-franchisees-now-its-battling-them-in-courts/)
- [Lenskart, Wikipedia](https://en.wikipedia.org/wiki/Lenskart)
- [Lenskart IPO: strengths and risks, Business Standard](https://www.business-standard.com/amp/markets/ipo/lenskart-ipo-opens-october-31-know-key-strengths-risks-before-you-invest-125102900401_1.html)
- [Lenskart margin path through ownership and automation](https://www.multibagg.ai/market-pulse/articles/lenskart-margin-ownership-automation-concall-cmwast40a004w2qo6m0k9xi9s)
- [Lenskart Hyderabad plant press release](https://static1.lenskart.com/media/desktop/img/July25/18july/Press%20Release%20_%20Lenskart's%20Hyderabad%20Plant%20Groundbreaking%20vF.docx.pdf)
- [Lenskart employee reviews, Indeed](https://in.indeed.com/cmp/Lenskart.com/reviews)
- [Lenskart complaints and reviews](https://www.consumercomplaints.in/lenskart-b103645)
- [Lenskart results call, August 2026, BSE filing](https://www.bseindia.com/xml-data/corpfiling/AttachHis/f91c38df-9f28-4652-9be6-05b0f2a46b78.pdf)
- [Lenskart results call summary, May 2026](https://gloom.sh/stocks/lenskart:nse/transcripts/q4-2026)
- [Lenskart results call summary, February 2026](https://gloom.sh/stocks/lenskart:nse/transcripts/q3-2026)
- [B by Lenskart app, App Store](https://apps.apple.com/in/app/b-by-lenskart/id6749894437)
- [Lenskart shareholder letter, February 2026](https://assets.lenskart.com/documents/2026/02/11/Reg30-ShareholderLetter.pdf)
- [The Lenskart IPO explained, Finshots](https://finshots.in/archive/the-lenskart-solutions-ipo-explained/)
- [Bombay High Court franchise ruling, Raw Law](https://rawlaw.in/bombay-high-court-franchise-dispute-ruling/)
- [Franchise law in India: bridging legal gaps](https://law.asia/franchise-law-india-legal-framework-policy-reform/)
- [POS sales integration for malls, KSI](https://www.ksivision.com/en/pos-sales-integration)
- [Industry report on the eyewear market, published by Lenskart](https://static1.lenskart.com/media/desktop/img/July25/11Aug/Industry%20Report%20(1).pdf)
- [Lenskart business model, GrowthX](https://growthx.club/blog/lenskart-business-model)
