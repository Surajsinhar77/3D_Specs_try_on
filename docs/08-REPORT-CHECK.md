# Check of the R&D report (docs/07) and of r9 (frontier models), by checker v3

Started 2026-12-11 08:01 (clock). Checker v3, an AI agent that did not write either file.

What is checked: every row and every sentence of `docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md` and of
`docs/research/r9-frontier-models-vs-live-tryon.md`, as each section appears.

How: for each row, (1) does the evidence in the row support the statement at the same strength,
with its limits kept; (2) does the cited file or saved page exist and say it (opened by me, quote or
number given below); (3) is the "Checked" column true against `docs/05-CLAIM-CHECK.md` and
`docs/06-HANDS-ON-CHECK.md`; (4) are the labels right (a company's claim about itself stated as a
fact is OVERSTATED; a JUDGEMENT must name the rows it rests on); (5) any sentence with no evidence
and no JUDGEMENT label is UNSUPPORTED; (6) the file rules (no hackathon, Lenskart only as one
product tested, no employer, no keys or tokens).

Verdicts: CONFIRMED / PARTLY RIGHT / OVERSTATED / WRONG / UNSUPPORTED / NOT CHECKABLE NOW.
For every verdict other than CONFIRMED the corrected wording is given, ready to paste.

**Totals: FINAL, 08:38 (clock).** See "Final totals" at the end of this file. In short: every row
of docs/07 (sections 0 to 13) and of r9 was checked; 203 first-pass verdicts (CONFIRMED 125, PARTLY
RIGHT 68, OVERSTATED 7, WRONG 0, UNSUPPORTED 0, NOT CHECKABLE NOW 3); every correction asked is now
in docs/07 (69 of 69 present, 0 of 33 old wordings left, 08:36:57).

## Round 1, 08:01 to before 08:15:40: docs/07 sections 0, 1 and 2 (file written 08:06:43)

Clock times in this file come from Get-Date. Corrected 08:21:46: the round headers first said
"08:12" and "08:24", which were not read from the clock; the clock readings around them were
08:01:24 (start), 08:07:44, 08:15:40 and 08:21:08. The round-1 alert went out before 08:15:40,
the round-2 alert before 08:21:08 (the lead saw it at 08:20:56).

A sentence outside the tables is given an id such as "0-text-a". Section 3 did not exist when
sections 0 to 2 were read (between 08:07:44 and 08:15:40).

### docs/07 section 0 (what this is, terms, how checked, limits)

| # | Verdict | Evidence I saw | Corrected wording (paste in) |
|---|---|---|---|
| 0-text-a "Nothing of our own product is built yet" | CONFIRMED | `CLAUDE.md`: "Nothing of the product itself has been built." | |
| 0-text-b "Every test here is a test of other companies' products" | PARTLY RIGHT | r6 tested our own control pages first (`scripts/rig/web/measure/control.html`, `sim.html`; r6 line 10: "Controls 17 of 18 passed") | "Every product tested here is another company's. The only things of our own that were tested are the test rig and its measuring method (r6's own control pages; 17 of 18 passed)." |
| 0-text-c "Every page read was saved in `work/pages/<site>/`, and every request is logged in `logs/fetch-log.csv`" | OVERSTATED | docs/05 line 158-159: pages read with fetch_page.py "unless a row says 'WebFetch' or 'WebSearch'"; docs/05 line 212: MarkHub "read through WebFetch at 23:45" (not saved). Hands-on visits in Chrome are not in fetch-log | "Pages read for the desk research were saved in `work/pages/<site>/`, each request logged in `logs/fetch-log.csv`; a few were read through the assistant's own web reader and not saved (each such row in docs/05 says "WebFetch"). The hands-on tests are recorded as screenshots and data in `results/rig/`." |
| Term "Test rig": "the exact eye positions are known in every frame" | OVERSTATED | `scripts/rig/README.md` lines 119, 125-132: eye centres are "mid-point of each closed eye's two corners ... picked by eye"; "a point on the closed lid, not a pupil"; "at a 45-degree turn it lies about 5 px from the middle of the visible slit"; picking error "about 0.6 to 1.2 px" | "and the position of each eye is known in every frame to about 1 px at rest (the mid-point of the eye's two corners, picked by eye on the scan; the eyes are closed, so at a 45-degree turn the point lies about 5 px from the middle of the visible slit)" |
| Term "Test rig": "Nobody's real face was used" | PARTLY RIGHT | The same sentence says the head is "a free 3D scan of a real man's head" (README line 21: "3D Head Scan by Lee Perry-Smith", CC BY 3.0) | "No live person was filmed for the rig tests." |
| Term "Test rig": the rest (bald, eyes closed, no hair; fake camera; 35 s; still, turn 45 each way, nod, tilt, near/far, fast shake) | CONFIRMED | README lines 30-31 and 64 ("1,050 frames (35 s)"), motion table lines 85-91 | |
| Term "Checkers": "check each claim made by the research agents" | PARTLY RIGHT | docs/05 lines 662-664: "The rest of r1 (60 KB) and r2 (66 KB) was not checked line by line"; docs/06 has 5 NOT CHECKABLE | "...whose only job was to open the sources themselves and check the research agents' claims (each lists what it did not check). They did not trust the researchers." |
| Term "PD": "Shops use it to size frames and to centre the lenses" | PARTLY RIGHT (no source given) | Cureus page (`work/pages/pmc.ncbi.nlm.nih.gov/check-pmc-han-2023-pd.txt` line 113): wrong self-measured PD "may result in improper lens centering"; Fittingbox's "Size Guarantee" scales the frame from PD (row 2.3) | "Lenses are centred on it (a wrong value "may result in improper lens centering", Cureus 2023), and try-on products use it to scale the frame on the face (row 2.3)." |
| Terms "CODE", "Not found by us" | CONFIRMED | definitions only | |
| 0.1 | PARTLY RIGHT | Counts match docs/05 line 37 (213 / 1 / 17 / 2 / 14 / 15) and line 11 (00:28). But "checked claim by claim" is wider than docs/05's own scope (lines 11-15, 662-672): r1 and r2 only where carried into docs/03 and docs/04 plus spot checks; r4 "most numbers"; nothing added to docs/03 or docs/04 after its reads (both files changed again at 07:50) | "0.1 \| The desk research was checked by the first checker: docs/02 whole, docs/03 as of 23:40, docs/04 as of 00:15, every r1 and r2 claim carried into them plus spot checks, and most of r4's numbers. The rest of r1 and r2, and anything added to docs/03 and docs/04 later, was not checked by it (docs/05, "What I did not check")" (evidence column unchanged) |
| 0.2 | OVERSTATED | Counts match docs/06 lines 26-31 and "12 rounds, 02:47 to 06:06". But not every number was recomputed: docs/06 line 434 "not recomputed"; 5 NOT CHECKABLE | "...checked by the second checker against the screenshots and the raw data files; numbers were read back from the data files or recomputed with its own scripts, except where a row says "not recomputed" or "not checkable"" |
| 0.3 | CONFIRMED | GlassOn WRONG: docs/05 line 381; "Web only" PARTLY RIGHT: line 93, 353; Fielmann A/B: line 73-77, 569; three dismissals: line 78-80, 556; start-up times and "tracking" claim: docs/06 lines 35-40. Corrections present now: docs/03 line 371 (iOS kit) and lines 445-446 (GlassOn WRONG), re-read by me 08:05 | Note: docs/05 itself re-read only its docs/02 and docs/04 corrections (line 669-672); the docs/03 ones were re-read by checker v3 |
| 0-text-d Rules paragraph | CONFIRMED as a method statement | Checked row by row below | |
| Limit 1: one laptop, i7-1355U, Intel graphics, Chrome 159; no phones, no real low-end devices; most products one run | PARTLY RIGHT (small) | docs/03 line 58-61; r5 line 21 and r6 line 21 ("Chrome 159"). But Snap's tracker was tested in its Lens Studio desktop tool, not Chrome (r7 1.1b; row 5.18) | "All hands-on tests ran on one laptop (...); the web tests in Chrome 159, Snap's tracker in its Lens Studio desktop tool. No phones..." |
| Limit 2: closed eyes and no hair | CONFIRMED | docs/03 lines 59-60; README line 31 | |
| Limit 3: "About ten sites are blocked" | PARTLY RIGHT | The files list more than 20 domains failing at the secure connection: docs/03 lines 299-301 (10, incl. ray-ban.com, sunglasshut.com, perfectcorp.com), docs/05 line 651 (x.com, lenskart.sg, upraised.co, bamigos.com, cartoonmango.com), r3 line 606 (Ogletree, The Fashion Law, INVISION, EssilorLuxottica, Moodie Davitt), skipped-and-why lines 22, 28, 32 (Bunny CDN, snapchat.com, Instagram, Facebook, TikTok, Effect House). "Blocked" is an inference: docs/03 "it looks like a filter" | "More than 20 sites fail at the start of the secure connection from this PC while other sites work, which looks like a filter on this network (among them Ray-Ban, Sunglass Hut, snapchat.com, Instagram, TikTok, perfectcorp.com, x.com)." |
| Limit 4: no shopper, seller or store manager interviewed | CONFIRMED | No interview is recorded in any project file (search for "interview" in docs/: none by this project); row 2.30 says no seller was asked | |
| Limit 5: Reddit, Trustpilot and Quora "could not be read (their robots.txt files forbid automated reading)" | PARTLY RIGHT (small) | r3 lines 600-602: Reddit and Trustpilot "robots.txt disallows"; Quora "robots.txt disallows search; search engines gave no Quora page" | "Reddit and Trustpilot could not be read (their robots.txt files forbid it); Quora's robots.txt forbids its search, and search engines showed no Quora page." |
| Limit 6: LinkedIn and X need a login | CONFIRMED | r3 line 603 | |

### docs/07 section 1 (the goal)

| # | Verdict | Evidence I saw | Corrected wording (paste in) |
|---|---|---|---|
| 1-text-a "Section 10 turns each into a number that our test rig can check" | NOT CHECKABLE NOW | Section 10 not written when read (before 08:15:40); see later rounds | |
| 1.1 | CONFIRMED | `CLAUDE.md`, both quotes word for word | |
| 1.2 | PARTLY RIGHT | His words say "any user pc", nothing about phones; "computer or phone, cheap ones included" is "Claude's reading of it" in `CLAUDE.md` | "1.2 \| It runs on any user's computer, not tied to strong hardware (CLAUDE.md reads this as any computer or phone, cheap ones included)" |
| 1.3 | CONFIRMED | `CLAUDE.md`, word for word | |
| 1.4 | PARTLY RIGHT (quote order) | In `CLAUDE.md` "we are going to learn from there mistakes" comes BEFORE "check all website test by yourself try by yourself"; the row joins them with "..." in reverse order | Quote: "we are going to learn from there mistakes. check all website test by yourself try by yourself" |

### docs/07 section 2 (the problem)

| # | Verdict | Evidence I saw | Corrected wording (paste in) |
|---|---|---|---|
| 2.1 | CONFIRMED | docs/05 lines 539-540 (review "10/21/2025"); saved `work/pages/apps.apple.com/check-appstore-zenni-reviews.txt` lines 69, 93 | |
| 2.2 | CONFIRMED | docs/05 line 541; `work/pages/www.clearly.ca/check-clearly-vto-howto.txt` line 29 | |
| 2.3 | OVERSTATED (small) | Quote right: `work/pages/fittingbox.com/check-fittingbox-luna-vto.txt` line 52; docs/05 lines 87, 404. But "the market leader" is Fittingbox's own claim: "Fittingbox has established itself as the world leader in virtual fitting" (`check-fittingbox-acquires-ditto.txt` line 40); the report itself says market size cannot be stated (6.3) | "2.3 \| COMPANY: Fittingbox (which calls itself "the world leader in virtual fitting") sizes the frame by default from an average, not from the shopper's face" |
| 2.4 | CONFIRMED | docs/05 line 416 ("Zenni runs on Fittingbox (CODE)"); saved Zenni help page line 97 | Label could read "COMPANY and CODE" |
| 2.5 | CONFIRMED | docs/05 lines 543-544; saved pages (eyebuydirect line 148, clearly line 35, financialcontent line 11) | |
| 2.6 | CONFIRMED | docs/05 lines 185-186; docs/06 line 209; `results/rig/survey/lenskart/sheet-photo.png` exists | |
| 2.7 | PARTLY RIGHT | Numbers right (docs/05 line 546: 0.511364 and 1.375 mm, 44 subjects). But not "at home": "All measurements were performed by a single trained examiner in June 2023 at Hoopes Vision in Draper, Utah" (`check-pmc-han-2023-pd.txt` line 117) | "2.7 \| PAPER: phone apps that measure pupil distance differ in accuracy \| 44 people, all measured by one trained examiner in a clinic (not by shoppers at home): two apps (Eye Measure, Warby Parker) were off by 0.51 mm on average, a third (PDCheck AR) by 1.375 mm, against a digital pupilometer" |
| 2.8 | CONFIRMED | docs/05 line 548 | |
| 2.9 | PARTLY RIGHT (limits dropped) | docs/06 line 103: Fittingbox "no shadow" is "CONFIRMED (judgement ...)"; line 175 Snap clip "no shadow"; line 299 Perfect Corp "whitish-pink lens glare". Dropped: judged by eye; Fittingbox sells shadows "only for Premium Experience licenses" (docs/05 line 362), so its demo may not show them. Rows 8.20-8.22 do not exist yet | "2.9 \| SEEN (judged by eye at screenshot size): no product we tested looked like a real photo \| No product drew a shadow of the frame on the face in the demos we ran; lens reflections were a stock picture or a whitish glare. Fittingbox sells cast shadows only "for Premium Experience licenses", so its demo may not show them" |
| 2.10 | CONFIRMED | docs/05 lines 555-559 (three dismissals; Marino Sep 2024; Clements 10 Jul 2026; "aesthetic, not medical" = Seventh Circuit; afslaw "The court disagreed"; Duane Morris 17 Dec 2025, "over one hundred thousand") | |
| 2.11 | CONFIRMED | docs/05 line 560 (7 Oct 2021, 18 Oct 2023, all three quotes); Lenskart a Ditto customer from 2016 (docs/05 line 214); Zenni by Ditto (line 388); PR Newswire copy line 442: 1-800 Contacts "the pioneer in the DTC vision space" | |
| 2.12 | CONFIRMED | docs/05 line 563 | |
| 2.13 | PARTLY RIGHT (small) | docs/05 line 412: "The real work is in building the 3D catalogue ... within a quarter". "Slow" is not in the source | "2.13 \| COMPANY: building the 3D catalogue is the main work (Fynd: "the real work"; more than 1,000 frames took a quarter)" |
| 2.14 | CONFIRMED | docs/05 lines 358, 564; docs/03 line 390 | |
| 2.15 | PARTLY RIGHT (small) | Quotes right: docs/05 lines 359-361; docs/03 lines 388-393; MouthShut not reachable (docs/05 line 644). "The leader" is Fittingbox's own claim (see 2.3) | "2.15 \| COMPANY: Fittingbox itself lists slow loading and old or weak phones as failure points" |
| 2.16 | CONFIRMED | docs/05 line 566 ("Management Science, Vol. 64, No. 4, April 2018") | |
| 2.17 | PARTLY RIGHT | Quotes right (docs/05 lines 567-569). Not in any source: "(half the visitors with try-on, half without)"; the method "sits in a download" not read. Also r3 lines 617-618: besides company claims, "one dissertation abstract (University of Maryland, 2025) whose full text I did not read" | Statement: "COMPANY: the effect of try-on on sales is reported only by the companies themselves (apart from one 2025 University of Maryland dissertation, abstract only seen)". Evidence: delete "(half the visitors with try-on, half without)" and write "One A/B test (try-on against no try-on; how visitors were split is not given), reported by the vendor: ..." |
| 2.18 | CONFIRMED | docs/05 line 575 | |
| 2.19 | CONFIRMED | docs/05 line 576; saved 10-K line 160 | |
| 2.20 | CONFIRMED | docs/05 line 577 | |
| 2.21 | CONFIRMED | docs/05 line 578 (33% is "sometimes or frequently during the last 12 months") | |
| 2.22 | CONFIRMED | docs/05 line 579 | |
| 2.23 | CONFIRMED | docs/05 line 580 ("uses nine cameras") | |
| 2.24 | CONFIRMED | docs/05 line 582 | |
| 2.25 | CONFIRMED | docs/05 line 549 | |
| 2.26 | CONFIRMED | docs/05 line 540 (263K) | |
| 2.27 | CONFIRMED as a "not found" (labelled right) | r3 lines 612-626; docs/04 lines 26-29; the saved 10-K has no "return rate" (my search: 0 hits) | |
| 2.28 | OVERSTATED (judgement) | Rows 2.10 to 2.13 show that the risks and costs exist (law-firm notes, price lists, one vendor's words); none is a seller saying it hurts, and no seller was asked (section 0 limits; row 2.30) | "**Likely for sellers, on documented risks and costs, but no seller was asked how much they hurt**: the legal risk (2.10), a vendor bought by a rival seller (2.11), paying per frame without owning the models (2.12), the 3D catalogue as the main work (2.13)." (rest unchanged) |
| 2.29 | PARTLY RIGHT (judgement) | "The leader loses the face": what was seen is the glasses missing in the shake (docs/06 line 102; row 4.15), on the rendered head, one laptop; "the leader" is a self-claim (2.3) | "...Fittingbox dropped the glasses during a fast shake (two shakes a second) on our rendered head, on one laptop (4.15)" |
| 2.30 | CONFIRMED (judgement; rows named) | Snap's wind-down: docs/05 line 562; chains buying in: row 5.4 | |

## Round 2, about 08:15 to before 08:21:08: docs/07 sections 4, 5 and 6 (as read after 08:07:44)

Rows marked "not yet checked" or "re-read by the writer" in docs/07 were checked by me in the saved
copies named below.

### docs/07 section 4 (who failed)

| # | Verdict | Evidence I saw | Corrected wording (paste in) |
|---|---|---|---|
| 4.1 | CONFIRMED | docs/05 line 562; saved `work/pages/newsroom.snap.com/check-snap-ares-review.txt` lines 10-13 hold every quote; Camera Kit kept: r7 line 186 | |
| 4.2 | PARTLY RIGHT | Purchase quote: saved `insideretail.asia/r2-insideretail-snap-vertebrae.txt` line 62 (checked by me). Not in any source: "that work then sat in the unit closed in 2023" (r2 lines 372-377 only put the two facts side by side; Snap's memo copy does not mention Vertebrae) | "4.2 \| PRESS: Snap bought Vertebrae, a company that made 3D models of products for brands, in July 2021 \| ... \| Not stated. Whether Vertebrae's work sat in the unit closed in 2023 is not shown" |
| 4.3 | PARTLY RIGHT | Meta quotes and date: saved `work/pages/spark.meta.com/r8-meta-spark-announcement.txt` lines 17 ("27 August 2024"), 23, 24, 26 (checked by me). The 2019 Instagram "Try it on" pilot rests on "search results only"; docs/05 line 160: "A search summary alone is never counted as evidence" | Delete "In 2019 Instagram had piloted "Try it on" with Ray-Ban and Warby Parker (press, search results only)", or write "NOT VERIFIED (seen only in search results): in 2019 Instagram piloted ..." |
| 4.4 | PARTLY RIGHT (small) | Both quotes and the gender point: docs/05 line 363. "The market leader" is Fittingbox's own claim (see 2.3) | "4.4 \| COMPANY: Fittingbox rolled back its automatic true-size feature in July 2025, ..." |
| 4.5 | PARTLY RIGHT (small) | Sales: docs/05 line 560; Inc42: line 216; $3 million 2012: line 496; ditto.com: line 436; 2012 selling glasses: saved `techcrunch.com/check-tc-ditto-2012.txt` line 66 ("the company's own eye wear business, which resells frames"); SmartBuyGlasses quote: saved `fittingbox.com/r2-fittingbox-case-smartbuyglasses.txt` line 90 (checked by me). But "its brand is gone" goes beyond the evidence: Lenskart's site code still says "Create New Ditto" / "My Dittos" (docs/05 line 403) | "...was sold twice, and ditto.com now belongs to an unrelated company." Checked column: the SmartBuyGlasses quote is now CONFIRMED (docs/08) |
| 4.6 | CONFIRMED | docs/05 line 433; "pulled" and director quotes: saved `techcrunch.com/check-tc-warby-vto-2019.txt` lines 66-70 (checked by me) | |
| 4.7 | CONFIRMED as labelled | docs/05 line 435 (CANNOT BE CHECKED, page consistent) | |
| 4.8 | CONFIRMED | docs/05 line 561 | |
| 4.9 | PARTLY RIGHT | F-1 figures: docs/05 line 501 (24.8 times and 94.1% are right: 1,010 / 40.8 = 24.75; 1 - 1,348,797 / 23,000,000 = 94.1%); 139 to 113 and 10 Jul 2026: line 415; quotes: saved finviz copy lines 87-88 (checked by me). Not supported: "the only listed company in this field" (no source in any file; my search found none) | "4.9 \| FILING and COMPANY: Perfect Corp, a listed try-on company, lost ground with brand customers and is being taken private" |
| 4.10 | PARTLY RIGHT | Jeeliz and glassarview: docs/05 lines 389, 437, 438. WRONG part: WebAR.rocks.face does draw frames: r1 line 647 "demos for glasses, earrings, hats ..."; r6 line 525 measured its demo: "its default glasses have strongly tinted purple lenses". r1 line 655: "Not in it: lenses, shadows, frame scale from the real face, 3D frames" | "...What is still maintained and free: Google MediaPipe finds and follows the face only; WebAR.rocks.face (MIT) also has a glasses demo, but no lenses, no shadows, no frame scale from the real face and no 3D frames of its own (r1)" |
| 4.11 | CONFIRMED (checked by me) | Saved `apps.shopify.com/r2-shopify-metadome.txt`, `r1-shopify-tryonme-virtual-try-on.txt`, `r1-shopify-geenee-glasses-vto.txt`, each line 43: "This app is not currently available on the Shopify App Store"; r1 lines 561-562 name NexusMedia and Geenee | Checked column: "CONFIRMED, docs/08" |
| 4.12 | PARTLY RIGHT (small) | Checked by me: saved `apps.shopify.com/r1-shopify-auglio-1star.txt` lines 86-99 ("November 25, 2026", "Doesnt work!", "they stop providing asset files"); `auglio.com/r1-auglio-kb-live-mode-doesnt-work.txt` lines 74-91 ("Missing Virtual Try-On", "SSL certificate is not installed", side photo). But "Doesnt work!" is about the try-on itself, so "not the picture" is too strong | "4.12 \| POST: shop owners' one-star reviews are mostly about the service around the try-on (it disappears from products, 3D files not handed over), and one says it does not work" |
| 4.13 | CONFIRMED (checked by me) | Saved `zakeke.zendesk.com/r2-zakeke-help-vto-3d.txt` line 12 "Updated November 17, 2026", line 49 the quote | Checked column: "CONFIRMED, docs/08" |
| 4.14 | CONFIRMED | docs/05 lines 361, 408, 409 | |
| 4-text-b "All on one laptop, in Chrome, with the rendered head. Most products had one run" | CONFIRMED | docs/03 line 58 | |
| 4.15 | PARTLY RIGHT (small) | Numbers: r6 table lines 506-508 (67, 77, 83%; 2.9, 3.3, 3.4 s), r6 lines 474-477; back light 6 s: r5 line 913; release note: docs/05 line 365. But docs/06 line 377: "'every light' holds for Fittingbox's own demo (front, dim, side, back); Specsavers was back light only"; Zenni "drops and flickers for about 4 s" (docs/06 line 122) | "4.15 \| MEASURED and SEEN: Fittingbox loses the glasses on a fast head shake (two shakes a second): on its own demo in all four lights, and in front light inside Zenni (drops and flickers for about 4 s) and Mister Spex" (rest unchanged) |
| 4.16 | CONFIRMED | docs/06 lines 113, 281-282 | |
| 4.17 | PARTLY RIGHT (small) | docs/06 line 124: the 640x480 refusal is "NOT CHECKABLE from the files"; line 218: flat 2D frame CONFIRMED. The statement still gives the cause as SEEN | "4.17 \| SEEN: TryOnMe (a Shopify app) showed "allow permissions" although the camera was allowed; after we lowered its camera request inside the page it worked, as a flat 2D frame with no arms. The research agent read in the page that it asks for at least 1280x720 at 24 frames a second (not saved to a file)" |
| 4.18 | CONFIRMED | docs/06 lines 107 and 201 (glasses 3.3-4.3 s after "Scan your Face") | |
| 4.19 | NOT CHECKABLE NOW | docs/06 line 375: "my frame-code reader finds no mapping in Specsavers' pictures"; the row says so and keeps "judged by eye, one run, back light only" | |
| 4.20 | CONFIRMED as labelled | docs/06 lines 105 (Camweara), 120 (Warby Parker), 257 (Mister Spex), 299 (Perfect Corp); ShopAR and Jeeliz from r5 only, as the row says | |
| 4.21 | PARTLY RIGHT | docs/06 line 219: the screenshot "shows the glasses page ... and no 'TRY ONLINE' button in view; the link target was read from the page code and not saved"; also a page error "Failed to fetch" at 02:03:10 | "4.21 \| Banuba's glasses try-on could not be tested: the research agent read in the page code that its "TRY ONLINE" link opens a lipstick demo with photo upload (not saved), and a page error ("Failed to fetch") was logged during the test" |
| 4-judgement (1) | PARTLY RIGHT | Snap kept its free kit (row 4.1 "Camera Kit stayed"; row 6.11 "completely free of charge"); Meta shut all third-party effects, not glasses try-on as such, and its stated reason is to "prioritize" other products, not cost | "(1) Snap closed its paid try-on unit for retailers, saying web try-on is complex, needs significant investment, and generative AI made it hard to stand out (4.1); it kept its free kit (6.11). Meta shut all third-party AR effects, brands' included (4.3). For Snap at least, selling try-on to shops was not worth the cost, which is a warning for us too." |
| 4-judgement (2), (6) | PARTLY RIGHT (small) | "the leader" is a self-claim (2.3); 4.15's limits dropped | "(2) Even Fittingbox has not solved true size from an ordinary camera (4.4, 2.3)." "(6) In our tests, fast head moves are where Fittingbox drops the glasses (4.15; rendered head, one laptop)." |
| 4-judgement (3) to (5) | CONFIRMED (rows named) | rows 4.5 to 4.21 as checked above | |

### docs/07 section 5 (who won)

| # | Verdict | Evidence I saw | Corrected wording (paste in) |
|---|---|---|---|
| 5.1 | CONFIRMED | docs/05 line 407 | |
| 5.2 | CONFIRMED | docs/05 lines 416, 428; docs/06 lines 257, 375 | |
| 5.3 | PARTLY RIGHT (small) | Numbers: docs/05 lines 245-246, 406; "307 Million" saved `fittingbox.com/r1-fittingbox-2025-wrapped.txt` line 41 and Amazon certificate saved `r2-fittingbox-amazon-certified.txt` lines 39-40, "June 12, 2025" (both checked by me). Its own word is "leader", not "largest": "Fittingbox, the world leader in eyewear virtual try-on" (same Amazon page, line 40) | "5.3 \| COMPANY: Fittingbox calls itself "the world leader in eyewear virtual try-on"" (evidence unchanged; Checked: all CONFIRMED, docs/05 and docs/08) |
| 5.4 | CONFIRMED | docs/05 line 495 | |
| 5.5 | CONFIRMED | GlassesUSA consent: docs/06 line 212; Tom Ford quote: saved `financialcontent.com/r2-perfectcorp-tomford-2025.txt` line 12 (checked by me) | Checked column: Tom Ford "CONFIRMED, docs/08" |
| 5.6 | CONFIRMED | Saved TechCrunch 2019 line 70; docs/05 line 567; Warby Parker runs live in docs/06 | |
| 5.7 | PARTLY RIGHT | docs/05 line 431 confirms "Virtual Mirror" with luxottica.com assets on Clearly and Glasses.com, and notes "'One script' is a reading". Dropped limits: r2 line 672 "Who wrote it (its staff or a vendor) is not shown"; line 673 "Ray-Ban using the same script: likely, NOT VERIFIED"; the report's own CODE definition says it "shows which try-on the page loads, not who wrote it". "The largest eyewear group" has no source in the row | "5.7 \| CODE: EssilorLuxottica's Clearly and Glasses.com sites load the same try-on, "Virtual Mirror", from the group's own domain (vmmv.luxottica.com/v/5.6/index.umd.js). Who wrote it is not shown; Ray-Ban's site could not be opened from this PC" |
| 5.8 | CONFIRMED | docs/05 line 432; docs/06 line 313 | |
| 5.9 | CONFIRMED (checked by me) | Saved `newsroom.snap.com/r7-snap-sps2022-arshopping.txt` line 36: both quotes | Checked column: "CONFIRMED, docs/08" |
| 5.10 | PARTLY RIGHT (small) | docs/05 lines 283, 434 (note: "2019 figure; today's share not checked"); docs/06 line 210 | "(GlamAR belongs to Fynd; Reliance agreed in 2019 to take an 87.6% stake; today's share not checked)" |
| 5.11 | CONFIRMED | docs/06 line 281 | |
| 5.12 | CONFIRMED | docs/05 line 429; docs/06 line 280 (caution kept) | |
| 5.13 | CONFIRMED (checked by me) | Saved `news.mtn.co.kr/r1-mtn-rounz-2022.txt`: line 39 "실시간 가상피팅 아이웨어 커머스 기업" (a real-time virtual-fitting eyewear commerce company); line 42 "8개월 만에 전국 430곳 이상의 안경원과 계약" (contracts with 430+ optical shops in 8 months); line 41 "라운즈앱을 통해 누적 매출 250억원을 넘어섰다" (cumulative sales through the Rounz app passed 25 billion won) | Checked column: "CONFIRMED, docs/08" |
| 5a judgement | PARTLY RIGHT | One chain (Specsavers) said it chose Fittingbox for removal (5.1); "largest 3D frame library" is Fittingbox's own count (5.3); Fielmann is both owner and client (5.4, 2.17), JINS and CNT as clients not shown; who wrote EssilorLuxottica's try-on is not shown (5.7) | "Fittingbox won at least one big chain (Specsavers) with glasses removal tested side by side (5.1); it claims 195,000 frames in 3D (5.3); and a part-owner, Fielmann, is also its client (5.4, 2.17). Warby Parker built its own (5.6), Amazon runs its own (5.8), and EssilorLuxottica loads one from its own domain (5.7). Snap's success with Zenni was advertising inside its own app (5.9)." |
| 5.14 | PARTLY RIGHT | r6 table lines 509-515 and docs/06 line 459: SIX products had less picture delay than Fittingbox at about 30 a second: ShopAR 1.22, Warby 1.01, TryLive 0.73, Auglio 1.73, WebAR.rocks 0.32, VirtualTry 1.44 frames (r6 line 523: VirtualTry's picture figures are valid) | "5.14 \| MEASURED (one run each): six products showed about 30 pictures a second with less delay than Fittingbox \| Auglio, DeepAR ShopAR, Warby Parker, Acep TryLive, WebAR.rocks and VirtualTry: picture held back 0.3 to 1.7 frames. Fittingbox: 15 a second, 2.2 to 2.4 frames. Jeeliz: 30 a second but 2.19 frames, the same as Fittingbox" |
| 5.15 | CONFIRMED | r6 table: 0% for Auglio, ShopAR, Jeeliz, Warby Parker; docs/06 line 377 | |
| 5.16 | PARTLY RIGHT (small) | Numbers: r6 lines 506-513; 70 px: r6 line 471. Dropped limit: placement could not be measured for WebAR.rocks and VirtualTry (r6 lines 520-528: "finder blind spots") | Add: "(among the products whose placement could be measured; not WebAR.rocks or VirtualTry)" |
| 5.17 | CONFIRMED | r6 table lines 510-511 (Jeeliz 2.85 s, 7.17 MB; ShopAR 6.60 MB), line 513 (TryLive 34.58 s), lines 529-530 | |
| 5.18 | CONFIRMED | docs/06 line 296: "24 of 24 captures in each of four lights" | |
| 5.19 | CONFIRMED | docs/06 round 6 (as the row says) | |
| 5b judgement | PARTLY RIGHT (small) | Limits of 5.14 and 5.15 dropped; "the leader" a self-claim | "In our tests (one laptop, rendered head, mostly one run) smaller products showed more pictures a second with less delay and kept the glasses in the fast shake (5.14, 5.15), yet Fittingbox is the one big chains chose (5.1 to 5.4). So better tracking alone has not been what buyers chose on. ..." |

### docs/07 section 6 (who makes money)

| # | Verdict | Evidence I saw | Corrected wording (paste in) |
|---|---|---|---|
| 6.1 | PARTLY RIGHT | Saved finviz copy (checked by me): line 43 $16.3 million "remaining stable"; line 68 $34.3 million (+5.9%); lines 46, 81 net income $1.3 / $3.6 million; line 52 licensing -25.3%. But line 45: "Operating loss was $0.1 million" (net income helped by "gains on financial liabilities", line 63), and line 51 lumps consumer and brand subscriptions together ($14.9 million), so "mostly from consumer phone apps" is not shown; the release never mentions glasses | "6.1 \| COMPANY (its results release): Perfect Corp's revenue is flat and its growth comes from consumer apps, not from brands \| Revenue $16.3 million (April to June 2026, "remaining stable"), $34.3 million in the first half (+5.9%); net income $1.3 million in the quarter and $3.6 million in the half, but an operating loss of $0.1 million in the quarter. Growth came from "YouCam mobile app and web subscriptions ..."; licensing revenue fell 25.3%. The release does not split out glasses try-on" |
| 6.2 | CONFIRMED | docs/05 line 272 (≈ $379, ≈ $568) | |
| 6.3 | CONFIRMED | docs/05 lines 270-271, 355, 362, 405, 610. Note: the 9.7 million euros is from a search result (r1 line 74, docs/05 line 391); it is labelled NOT VERIFIED, but under docs/05's rule a search summary is not evidence: better deleted | optional: delete "One figure, 9.7 million euros for 2022, ... NOT VERIFIED." |
| 6.4 | PARTLY RIGHT | Stakes: docs/05 line 560 and row 5.4. "Mainly" cannot be shown: no amounts are verified; $3.6M and $7.2M are "search results only, not opened" (r1 line 73); only "$2.9M over 4 rounds" was read (CB Insights). The press support is Vision Monday (r1 lines 67-70): the JINS deal let the early venture funds "sell out" | "6.4 \| COMPANY and PRESS: Fittingbox's known outside owners are eyewear chains, not venture funds \| Fielmann's 20% (2018), JINS (2021), 1-800 Contacts' parent (2023); "The co-founders will remain the largest shareholders"; in 2021 the early venture funds sold out (Vision Monday, 22 Sep 2021). What it raised is not verified: CB Insights says $2.9 million; other figures were seen only in search results" |
| 6.5 | PARTLY RIGHT (small) | Numbers: saved 10-K `www.sec.gov/r3-sec-wrby-10k-2023.txt` lines 320, 1557-1558 (checked by me). "The money is in selling glasses" is a judgement inside a FILING row | "6.5 \| FILING: Warby Parker, which built its own try-on, sells glasses with large revenue but lost money in 2023 \| ..." (and keep "the money is in selling glasses" only in the judgement below) |
| 6.6 | PARTLY RIGHT (small) | Prices: saved `camweara.com/check-camweara-pricing.txt` lines 31, 42-45, 57 (checked by me). Pupil distance is on its demo page, not the price page: `r2-camweara-demos.txt` lines 55-56 ("pupillary-distance measurement", "PD Measurement"); which plan includes it is not shown | "6.6 \| COMPANY: the cheap end is cheap: an Indian platform sells live glasses try-on from $990 a year for 300 products, and lists pupil-distance measurement on its demo page (which plan includes it is not shown)" |
| 6.7 | CONFIRMED (checked by me) | Auglio Shopify ₹4,531.54 / ₹11,005.17 / ₹34,125.27 a month (saved `check-shopify-auglio.txt` lines 90-111; ≈ $49 / $119 / $369 at the rate in docs/05 line 381); "$35/SKU" docs/05 line 418; Banuba: "Basic at $99 per month for 1,000 try-ons ... Smart at $799 for 15,000" (Banuba's own page, `www.banuba.com/check-banuba-best-eyewear-vendors.txt` line 321); Jeeliz "$299 / month, 150 active products" (`jeeliz.com/r1-jeeliz-home.txt` line 58); three apps: r1 lines 555-557 (26 Oct, 2 Dec, 7 Dec 2026; lowest paid ~$39, ~$29, ~$99) | Checked column: "CONFIRMED, docs/05 and docs/08" |
| 6.8 | CONFIRMED | docs/05 lines 285-286, 414. "Names no clients" was not checked by docs/05 (line 414); I searched the saved page `www.kiksarvr.com/check-kixr-eyewear.txt` for client names: none | |
| 6.9 | CONFIRMED (Banuba and DeepAR checked by me) | Saved `techcrunch.com/r2-techcrunch-banuba-2018.txt` line 74 "total funding to $12 million"; `retailgazette.co.uk/r2-retailgazette-zalando-deepar.txt` lines 76, 81 ("7th April 2025", "producing 3D assets at scale"); mirrAR and Ditto: docs/05 lines 496-497 | Checked column: "CONFIRMED, docs/05 and docs/08" |
| 6.10 | CONFIRMED | docs/05 lines 498-500 | |
| 6.11 | CONFIRMED (Snap checked by me) | Saved `ar.snap.com/r7-snap-guide-web-ar.txt` line 44 "completely free of charge"; approval: r7 line 189; Amazon: docs/05 line 432 | |
| 6 judgement (1), (2) | PARTLY RIGHT | What chains pay Fittingbox is not public (6.3), so "large money ... in chains paying a vendor" is not shown; "the only listed try-on company" has no source (4.9); "earns mostly from consumer apps" is not shown (6.1) | "(1) The large money we can see is in selling glasses (6.5); what chains pay their part-owned vendor is not public (6.3, 6.4, 5.4). (2) Perfect Corp, a listed try-on company, grows only through consumer apps and lost brand customers (6.1, 4.9)." |
| 6 judgement (3) to (5) | CONFIRMED (rows named) | 6.3, 6.6, 6.7, 6.11 | |

## Round 3, from 08:21:46: r9 (FINISHED 08:17), which is docs/07 section 7 (rows F1.1 etc.)

Every quote below was found by me in the saved copy named in the row, with
`scripts/checker/find_quotes.py` (`scripts/checker/q-r9.txt`) and by reading the lines; a row is
listed here only by number unless something is off. The r9 row numbers are the same as docs/07's
F-rows (r9 1.1 = F1.1).

| r9 row (= F-row) | Verdict | Evidence I saw | Corrected wording (paste in) |
|---|---|---|---|
| Intro: model names on 2026-12-11 | CONFIRMED | e.g. `ai.google.dev/r9-gemini-api-live-guide.txt` line 130 "Gemini 4 Live"; `developers.openai.com/r9-openai-image-generation-guide.txt` line 837 "gpt-image-2.6" | |
| 1.1 | CONFIRMED | 1000 / 30 = 33.3 | |
| 1.2 | CONFIRMED | docs/03 line 124; docs/06 line 42 ("about 0.1 s camera-to-glasses (holds)"); r6 table lines 509-515: picture delay 11, 24, 34, 41, 48, 58, 73 ms (seven products); lag 0.12 to 1.38 frames (VirtualTry's 5.38 marked not valid by r6) | |
| 1.3 | CONFIRMED | Quote in `ar5iv.labs.arxiv.org/check-r4-ar5iv-facemesh-2019.txt` line 19; the cited r4 copy exists | |
| 1.4 | PARTLY RIGHT (small) | `ai.google.dev/r4-mediapipe-face-detector-guide.txt` line 191: "CPU2.94msGPU7.41ms", on a Pixel 6; the statement drops the phone | "Google's face finder runs in about 3 ms on a Pixel 6 phone's CPU (7.4 ms on its GPU), Google's own figure" |
| 1.5 to 1.13 | CONFIRMED | Saved r9 copies: Gemini live guide line 240, 596; Firebase lines 488, 554; Vertex line 1177; gpt-realtime-2.1 model page modalities "Image Input only", "Video Not supported"; realtime guide line 808; GPT-Live-1.1 lines 808, 832, 836; image guide line 5760; Gemini image page line 1488; flash-lite page lines 123-125; Genie 4 blog line 204; fal.ai line 44; Decart GitHub line 133; LiveMirror copy line 103. Vendor claims are labelled as such; Decart NOT TESTED is said | |
| 1.14 | CONFIRMED | Re-done: 120,000 / 33.3 = 3,604; 2,000 / 33.3 = 60; 370 / 33.3 = 11.1; 490 / 33.3 = 14.7 | |
| 1.15 | PARTLY RIGHT (small) | "does its work on the shopper's own device in a few milliseconds per picture": the few milliseconds are Google's model timings on phones (1.3, 1.4); the products' own time per picture was not measured | "...Live try-on today runs on the shopper's own device (Google's face models take about 3 ms a picture on a phone, 1.4; the products' own time per picture was not measured) and shows glasses about 0.1 s after capture..." |
| 2.1 to 2.8 | CONFIRMED | Claude vision page lines 218, 316; Claude help article lines 23-26 ("March 16, 2026"); OpenAI guide line 3075; Gemini image page lines 128, 915, 917; Vertex try-on pages: guide line 107, model page lines 146, 147, 151 | |
| 2.9, 3.11 | CONFIRMED (judgements; rows named) | rows above; docs/03 and r6 lines 470-473 for the 10% size spread | |
| 3.1 to 3.10a | CONFIRMED | OpenAI guide lines 4546-4547, 5762, 5763, 6368; Gemini image page lines 136, 1482; DualFit line 43; ornaments lines 59, 90; OmniTry lines 237, 259, 470; LiveMirror lines 168, 178; eyeglasses paper `check-arxiv-2304.12539.txt` line 16; Decart line 265 | |
| 5.1 to 5.5a | CONFIRMED | OpenAI guide line 6424 ($0.211); OpenAI pricing lines 1020-1033 (gpt-image-2.6 "$8.00", "$30.00"); Gemini pricing lines 546, 701, 930; Vertex pricing lines 2016-2020 ("Virtual Try-On ... $0.06"); fal.ai line 11 | |
| 5.6 to 5.10 | CONFIRMED | Arithmetic re-done (1,800 x 0.006 = 10.80; x 0.0336 = 60.48; x 0.06 = 108.00; x 0.211 = 379.80; 60 x 0.02 = 1.20; 1,800 / 50 = 36); LiveMirror line 157 | |
| 5.11 | PARTLY RIGHT (small) | docs/05 line 471: Cloudflare lists "R2 without egress fees ... $0.025 per GB container egress", so $0.025 is the container price, not file serving; and the row's "its cost per shopper is mainly sending the files once" leaves out making each 3D frame (€9 to €250 a frame, docs/07 6.3), which is paid per frame, not per shopper | "...At $0.025 per GB (Cloudflare's container egress price, used as an upper reference; its R2 storage has no egress fees): 0.0149 GB x $0.025 = $0.00037 per start. Not counted: making each 3D frame (€9 to €250 a frame at Fittingbox), paid once per frame, not per shopper" |
| 5.12 | PARTLY RIGHT | Arithmetic right ($10.80 / $0.00037 = 29,189; $1.20 / $0.00037 = 3,243). Missing from the comparison: the per-frame cost of 3D models and what 3D vendors charge (Fittingbox Shopify $59 a month for up to 500 unique users, docs/05 line 270) | Add: "The 3D figure is only the cost of sending the files; a 3D try-on also needs a 3D model of each frame (€9 to €250 a frame), and today's vendors charge shops by month (for example $59 a month for up to 500 users)." |
| 6.1 to 6.5 | CONFIRMED | `r9-openai-your-data.txt` lines 850, 851, 1060; `r9-gemini-api-terms.txt` lines 146, 156; `r9-openai-usage-policies.txt` line 42; `r9-anthropic-usage-policy.txt` line 77 | |
| 6.6 to 6.9 | CONFIRMED | docs/05 lines 555-559 | |
| 6.10 | CONFIRMED | docs/06 line 313: "Your photos are stored only on your device", seen by checker v2 on `results/rig/platforms/amazon/01_uk_virtualtryon.png` (not the `02_..._faq.png` named in the row) | Source: use `01_uk_virtualtryon.png`; Checked: "CONFIRMED, docs/06" |
| 6.10a | CONFIRMED | Decart GitHub line 133 | |
| 6.11 | OVERSTATED | Row 6.8 itself: the court only refused Louis Vuitton's defence ("The court disagreed"); nothing shows a shop was found liable | "...and the shop can be sued even when a vendor runs the tool (6.6 to 6.9)" |
| 7.1 to 7.8a | CONFIRMED | Google support copy lines 17, 26; Dreamina lines 81-83; eyewire lines 37-39; arXiv 2608.20212 (r4 copy); Banuba lines 245-249; thin-frames lines 606-609; GeLaTO lines 30, 287, 291; LiveVVT abstract ("26\times lower latency"); docs/02 line 340 | |
| 7.9 | CONFIRMED (judgement) | r3 uses the A2 and B3 labels too | |
| 8.1 | CONFIRMED | `newsroom.snap.com/r3-snap-ares-strategic-review.txt` line 34: "Snap Inc. CEO Evan Spiegel sent the following note" | |
| 8.2 | PARTLY RIGHT (small) | "Free" is Dreamina's own word (page title, saved html line 2: "Free Virtual Glasses AI Try On"); whether it is free for every use was not checked | "8.2 \| Photo try-on of glasses is now offered on a frontier picture model, which its maker calls free \| ..." |
| 8.3, 8.3a, 8.4 | CONFIRMED | rows 7.5, 1.12a; judgement names its rows | |
| 4.1, 4.2 | CONFIRMED | `research.google/r4-google-blog-mediapipe-iris.txt` lines 141, 144 | |
| 4.3 | PARTLY RIGHT (small) | docs/05 line 55: "4.3% is a distance error with a known focal length"; carrying it to the frame's width is an assumption | Add: "(4.3% is the error in distance; the same share of error in the drawn size is our assumption)" |
| 4.4 | CONFIRMED | docs/05 line 409 ("True Size is only supported on Apple devices that support Face ID") | |
| 4.5 | PARTLY RIGHT (small) | Numbers: r6 lines 470-473. "Today's best web try-on" is a judgement without a row | "4.5 \| Fittingbox's web try-on did not keep one size between sessions: about 10% (three runs, one laptop)" |
| 4.6, 4.7 | CONFIRMED | Gemini image page lines 250, 640; OpenAI guide line 6345 | |
| 4.8 | PARTLY RIGHT | WRONG part: "Fittingbox's size feature scales the frame from the measured face". Fittingbox's default is "General Pupillary Distance average statistics (default option)" (docs/05 line 404), and its automatic size was rolled back in July 2025 (docs/05 line 363) | "...(Warby Parker says its try-on places frames "on your face to scale", docs/02 4.1; Fittingbox scales the frame from an average pupil distance by default, or from one the shopper types, docs/07 2.3 and 4.4)..." |
| S1 to S4, S7 | CONFIRMED (judgements; rows named) | as above | |
| S5 | PARTLY RIGHT | Same gap as 5.12 | Add after "$0.00037 for sending a 3D try-on's files once": "(not counting making a 3D model of each frame, €9 to €250 a frame, or what 3D vendors charge shops)" |
| S6 | OVERSTATED | as 6.11 | "...and the shop can be sued even when a vendor runs the tool..." |
| S8 | PARTLY RIGHT (small) | Snap closed its paid unit but still gives brands its kit "completely free of charge" (docs/07 4.1, 6.11) | "Snap closed its paid try-on business for shops (it still gives brands a free kit), partly because generative AI made try-on easy for everyone..." |
| "Not found / not checked" list; key note | CONFIRMED | No API key pattern (AIza..., sk-..., ghp_..., Bearer ...) found by me in docs/ or in the r8 and r9 saved pages | |

## Round 4, 08:21:46 to 08:26:42 (clock): docs/07 sections 3, 8, 9, 10, 11, 12 (file of 08:21)

### docs/07 section 3 (market map)

| # | Verdict | Evidence I saw | Corrected wording (paste in) |
|---|---|---|---|
| 3.1 | CONFIRMED | docs/05 line 377 | |
| 3.2 | CONFIRMED as labelled | docs/05 lines 379, 380 (GlassOn's country is Auglio's word); r1 lines 31, 151, 577; r2 line 536 (KiXR "Aug 2018 Founded", "April 2019 Launches SaaS") | |
| 3.3, 3.4 | CONFIRMED as labelled | docs/05 lines 282-284, 413; DeepAR to Zalando: saved Retail Gazette line 76 ("7th April 2025"); the rest marked "not yet checked" in the row | |
| 3.5 | PARTLY RIGHT | Same WRONG part as 4.10 before its fix: "WebAR.rocks.face (MIT) only find and follow the face". r1 line 647: "demos for glasses ..."; docs/07's own row 8.9: "WebAR.rocks 9.0 to 9.8 s; a demo only (two frames, no sizing)" | "Google's MediaPipe face model (... runs in a browser) finds and follows the face only; WebAR.rocks.face (MIT) also has a glasses demo, but no lenses, shadows, true size or 3D frames of its own. The Jeeliz widget ..." |
| 3.6 to 3.11, 3.13 to 3.16, 3.18, 3.19 | CONFIRMED | rows 5.2, 5.5, 5.6, 5.10 to 5.12; docs/05 lines 403, 407, 416, 428 to 430; docs/06 lines 212, 257, 280, 281 | |
| 3.7 | CONFIRMED as labelled | Snap and Google: docs/05 line 562, r9 F7.1; Meta: saved Meta page (round 2); TikTok, Pinterest, Apple: r7 desk findings, as the row says | |
| 3.8 | CONFIRMED | docs/05 line 273 | |
| 3.12 | CONFIRMED | SmartBuyGlasses quote in the saved Fittingbox case page, line 90 (round 2) | Checked: "CONFIRMED, docs/08" |
| 3.17 | PARTLY RIGHT (small) | Who wrote "Virtual Mirror" is not shown (r2 line 672; your CODE definition) | "EssilorLuxottica's "Virtual Mirror", loaded from the group's own domain (who wrote it is not shown)" |
| 3.20 | CONFIRMED | Amazon certificate checked in the saved page (round 2) | Checked: "CONFIRMED, docs/05 and docs/08" |
| 3.21 | CONFIRMED as a "not found" | r2 3.9, 3.15 | |
| 3 judgement | PARTLY RIGHT | "Big sellers build their own; mid-size sellers buy, mostly Fittingbox" is contradicted by the report's own rows: Specsavers (5.1) and Fielmann (2.17, 5.4) are big chains that buy Fittingbox | "Some of the biggest sellers run their own (Warby Parker, EssilorLuxottica's sites, Amazon: 3.6, 3.17 to 3.20); other large chains and online sellers buy, mostly Fittingbox (Specsavers, Zenni, Mister Spex, Fielmann: 3.9 to 3.12, 2.17); cheap platforms fill the bottom (6.6, 6.7); Snap and Meta stepped back from serving shops (3.7). A new product sells first to the sellers who buy, or must be so much better that big sellers stop building." |

### docs/07 section 8 (our own tests)

| # | Verdict | Evidence I saw | Corrected wording (paste in) |
|---|---|---|---|
| 8-text "Most products had one run; only Fittingbox was repeated (three runs)" | PARTLY RIGHT | Warby Parker had two start-up runs (row 8.36, 12.8; docs/06 lines 453-454); TryLive one by r5 and one by r6 (8.10) | "Most products had one run; Fittingbox was measured three times, and Warby Parker's start-up twice." |
| 8-text "About ten sites are blocked on this PC's network" | PARTLY RIGHT | As section 0, limit 3: more than 20 domains fail | "More than 20 sites fail at the secure connection from this PC's network (section 0)." |
| 8.1, 8.2 | CONFIRMED | docs/06 lines 102, 122, 207, 257, 258, 377; r5 line 913 | |
| 8.3 | NOT CHECKABLE NOW | docs/06 line 375 (as labelled) | |
| 8.4 to 8.11, 8.13, 8.14, 8.16, 8.18 to 8.20 | CONFIRMED | docs/06 lines 104-107, 113, 116 (GlassFace 81.6 to 70.1 mm), 196, 198, 201, 209-213, 280, 281, 296, 453-454; r5 line 757 (EyeBuyDirect "resident of either Illinois or Washington?") | |
| 8.12 | PARTLY RIGHT (small) | The cause is NOT CHECKABLE (docs/06 line 124) but the evidence column states it as fact | "Showed "allow permissions" although the camera was allowed (the research agent read that it asks for at least 1280x720; not saved); with the camera request lowered, a flat 2D frame with no arms (row 4.17)" |
| 8.15 | CONFIRMED as labelled | Times: docs/06; the legal-notice words are in r5 lines 657-658 (from r5's screenshots), not checked by docs/06 | Checked: "times CONFIRMED, docs/06; the notice's words from r5's screenshots, not checked" |
| 8.17 | CONFIRMED | docs/06 line 299 (22 of 22); r7 line 318 ("23 of 23" back light) | |
| 8.21 | CONFIRMED as labelled | docs/06 line 313 (the UK page is "Virtual Try-On Shoes"; FAQ "shoes and sunglasses"; iOS only "Android coming soon") | Optional: "Amazon (UK page): shoe and sunglasses try-on in its iPhone app only ..." |
| 8.22 | CONFIRMED (judged by eye, now said) | docs/06 lines 103, 175, 299 | |
| 8.23 | PARTLY RIGHT (Checked column) | `results/rig/measure/control/check_controls-0611.txt` line 28 "17 of 18 checks passed", line 14 "V10 CPU 4x ... FAIL main thread 5.30x slower" (read by me). That file is from 06:11, after docs/06's final round (06:06), which saw only the 04:22 file and called "judged again after every change" WRONG at that time | Checked: "17 of 18 read in check_controls-0611.txt by checker v3 (docs/08); docs/06's final round saw only the 04:22 file" |
| 8.24 to 8.29, 8.31, 8.32 | CONFIRMED | docs/06 lines 337, 405, 410 and round 9; r6 table lines 506-508, lines 466-480 | |
| 8.30 | CONFIRMED | docs/06 line 410 ("7.86 at 4x; 10.81 at 6x"); r6 line 601 | |
| 8.33 to 8.38 | CONFIRMED | r6 table lines 509-515 (every number matches) | |
| 8.39 | CONFIRMED | docs/06 line 455 | |
| 8.40 | PARTLY RIGHT (small) | "the weakest point everywhere": Jeeliz 2.9 s (8.35) and TryLive 1.1 to 2.0 s (8.10) are fast | "Start-up is slow for most products: from about 1 to 2 s (TryLive, one run) to about 39 s (Zoff, one run on a busy laptop); ..." |
| 8.41 | PARTLY RIGHT | Specsavers' drops could not be placed on the shake (docs/06 line 375); SmartBuyGlasses was not tested | "Fittingbox's clearest failure is the fast head move: on its own demo, at Zenni and at Mister Spex (Specsavers could not be placed; other sites not tested)" |
| 8.42 | CONFIRMED | six products, r6 table; add row 8.38 to "Rests on" (WebAR.rocks, VirtualTry are there) | Rests on: "8.25, 8.33 to 8.38" |
| 8.43 to 8.47 | CONFIRMED (judgements; rows named) | rows above | |

### docs/07 section 9 (whom to target)

| # | Verdict | Evidence I saw | Corrected wording (paste in) |
|---|---|---|---|
| 9-text | CONFIRMED | section 1 | |
| 9.1 | PARTLY RIGHT | "Mid-size": Specsavers (named here) is a large chain; "They choose by side-by-side test (5.1)": one seller (Specsavers) did; "6.7 to 12.4 s ... dropped the face (8.2, 8.3)": Zenni and Mister Spex only; Specsavers was about 27 s in back light and its drops could not be placed | "9.1 \| Online eyewear sellers that buy their try-on (Zenni, Mister Spex, Specsavers run Fittingbox: 5.2) \| At least one chose by a side-by-side test (5.1), so measured numbers can win. At Zenni and Mister Spex, Fittingbox took 6.7 to 12.4 s to glasses and dropped the glasses on the fast shake (8.2); at Specsavers about 27 s in back light (8.3). ..." |
| 9.2 to 9.6 | CONFIRMED | rows named; r1 table lines 553-557 (few reviews) | |
| Recommendation | PARTLY RIGHT (small) | Same two points as 9.1; and "the store is where most glasses are bought" is a US survey (2.25) | "Start with 9.1: online eyewear sellers that buy their try-on. They already pay for it; at least one chose by a side-by-side test (5.1); ... and the store is where most glasses are bought, in the US survey (2.25)." |
| "Not known" | CONFIRMED | section 12 | |

### docs/07 section 10 (how to beat them)

| # | Verdict | Evidence I saw | Corrected wording (paste in) |
|---|---|---|---|
| 10-text, 10.1 to 10.3, 10.5 to 10.7, 10.9, 10.12 to 10.15, 10.18 | CONFIRMED | rows named; docs/05 lines 55-56, 296, 306, 362, 416, 610; docs/06 rows cited | |
| 10.4 | CONFIRMED | docs/05 line 479 (ONE person, 24 trials; 11.00 and 5.62 degrees), line 410 (60, 45, 80 degrees) | |
| 10.8 | CONFIRMED | docs/05 lines 306, 362 | |
| 10.10 | PARTLY RIGHT (small) | Luna page (saved, lines 128-142) lists "Premium Hosting" with a "Discover" link among modules; that it is paid is not stated on the page. Same word "paid modules" in 6.3 | "Fittingbox offers faster hosting as an extra module, "Premium Hosting" (its price is not on the page)"; in 6.3: ""Premium Positioning" and "Premium Hosting" are extra modules" |
| 10.11 | CONFIRMED (corrected 08:29; my first verdict here, "PARTLY RIGHT (source)", was MY error: I wrote that the rig screenshot does not hold the words without opening it) | Opened by me at 08:29: `results/rig/survey/warbyparker/front/b55_t044009.jpg` shows, under the unticked box and above "I'm ready": "... and to determine your face shape and size. We do not store this data."; the owner's screenshot (docs/02 line 171) has the same words. Amazon: docs/06 line 313. These are the companies' claims about themselves, not checked for truth | Keep both sources; label Warby Parker's and Amazon's words as their claims (as the lead's editor does) |
| 10.16 | CONFIRMED | docs/05 lines 403, 463 | |
| 10.17 | PARTLY RIGHT (small) | "True size: Snap "only supported on iPhones with Face ID"" is not Snap's wording; docs/05 line 409: "True Size is only supported on Apple devices that support Face ID". Perfect Corp's "three product images" was NOT FOUND by docs/05 (line 254) | Quote: "True Size is only supported on Apple devices that support Face ID"; Checked: "... Perfect Corp's photo-to-3D NOT FOUND by docs/05 (its releases could not be opened)" |

### docs/07 section 11 (traps)

| # | Verdict | Evidence I saw | Corrected wording (paste in) |
|---|---|---|---|
| 11.1 | CONFIRMED (approval and true-depth quotes checked by me) | Saved `ar.snap.com/r7-snap-camera-kit-blog-2026.txt` line 48: "Camera Kit is available through an application and approval process"; `developers.snap.com/r7-snap-camerakit-compat.txt` line 155 "Face True Depth" in the compatibility table | Checked: "CONFIRMED, docs/05, docs/06, docs/08" |
| 11.2, 11.3, 11.5 to 11.13 | CONFIRMED | docs/05 lines 363, 404, 453, 463, 582, 610 and the r4 rows (lines 441-487); control file 06:11 line 14 (5.3 times) | |
| 11.4 | CONFIRMED (Topology checked by me) | Saved `apps.apple.com/r1-appstore-topology-3dfacescan.txt` line 33: "Please note: Device with FaceID required." | Checked: "CONFIRMED, docs/05 and docs/08" |
| 11.14 (lead's rewording) | CONFIRMED, one wording point | Numbers match F5.7 ($10.80 to $108); F6.1; F3.11; F1.12a. "their picture models take up to seconds or minutes per picture" is loose | "their picture models take one request per picture, from under 2 s (Google's target for its fastest) to up to 2 minutes (OpenAI's upper bound)" |

### docs/07 section 12 (not proven)

| # | Verdict | Evidence I saw | Corrected wording (paste in) |
|---|---|---|---|
| 12.1 to 12.8, 12.10, 12.11, 12.13 to 12.20 | CONFIRMED | rows named; control file 06:11 line 28 for 12.10 | |
| 12.9 | PARTLY RIGHT | "Only Fittingbox was repeated" (Warby Parker twice, 12.8); "differed by up to 2.2 s": that was the first, provisional analysis (r6 lines 268-270: 4.10, 6.29, 5.43 s); the final runs give 3.42 to 4.91 s (docs/06 line 410), about 1.5 s apart | "12.9 \| Most products were run once \| Fittingbox was measured three times and Warby Parker's start-up twice (12.8); Fittingbox's three start-up runs differed by about 1.5 s (3.4 to 4.9 s), so small differences between products may be noise" |
| 12.12 | PARTLY RIGHT (small) | Quora: robots.txt forbids its search, and search engines gave no Quora page (r3 line 602) | "Reddit and Trustpilot forbid automated reading in their robots.txt files; Quora forbids its search, and search engines showed no Quora page; LinkedIn and X need a login." |
| 12.21 | PARTLY RIGHT (small) | Section 7 is now merged | "Researched separately (r9) and merged as section 7" |

## Round 5, 08:26:42 to 08:27:22 (clock) and after: the lead's rewordings, and section 7.0

Read in docs/07 as it stood at 08:21 (lines named).

| Row | Verdict | What I saw | Corrected wording (paste in) |
|---|---|---|---|
| 0.1 (line 62), 0.2 (63) | CONFIRMED | Matches docs/05 lines 11-15, 662-672 and docs/06 lines 26-31, 434 | |
| 2.7 (116), 2.9 (118), 2.17 (131), 2.28 (157), 2.29 (158) | CONFIRMED | As asked in rounds 1; 2.17's "only the abstract was read" matches r3 lines 617-618 | |
| 4.2 (209) | CONFIRMED | The purchase quote is in the saved page, line 62 (round 2) | Checked: "CONFIRMED, docs/08" (it still says "not yet checked") |
| 4.3 (210), 4.5 (212), 4.9 (216), 4.10 (217), 4.15 (229), 4.17 (231), 4.21 (235) | CONFIRMED | Each now says what the evidence says, limits kept | |
| 5.3 (260), 5.7 (264), 5.14 (283), 6.1 (302) | CONFIRMED | as round 2 | |
| 6.4 (305) | CONFIRMED, source to add | "Vision Monday, 22 Sep 2021" is in the evidence but not in the Source column | Source: add "Vision Monday, 22 Sep 2021 (`docs/research/r1-...` lines 67-70)" |
| 6.6 (307) | CONFIRMED, source to add | The pupil-distance part comes from Camweara's demo page | Source: add "`work/pages/camweara.com/r2-camweara-demos.txt` lines 55-56" |
| 11.14 | CONFIRMED (one wording point, round 4) | | |
| 4 judgement (line 237) | PARTLY RIGHT (small) | (2) "the vendor with the most clients by its own count (5.3)": Fittingbox gives its own count (4,000+) but no count of others' clients is in the evidence to compare | "(2) Even Fittingbox, which says it has more than 4,000 clients (5.3), has not solved true size from an ordinary camera (4.4, 2.3)." |
| 5a judgement (line 272) | CONFIRMED | rows 2.17, 5.1 to 5.9 | |
| 5b judgement (line 290) | PARTLY RIGHT (small) | "what buyers chose Fittingbox for: glasses removal, a frame library, and a vendor they can trust": only removal is a buyer's stated reason (5.1); the library is Fittingbox's own count (5.3); "trust" has no row | "It must come with what at least one buyer chose Fittingbox for (glasses removal, 5.1) and what Fittingbox brings at scale (a large frame library by its own count, 5.3; chains as part-owners, 5.4)." |
| 6 judgement (line 314) | PARTLY RIGHT (small) | (2) "grows only through consumer apps": its release says growth was "primarily driven by" YouCam subscriptions (saved finviz copy line 69) | "(2) Perfect Corp, a listed try-on company, grows mainly through consumer apps ("primarily driven by" YouCam subscriptions) and lost brand customers (6.1, 4.9)." |
| 3 judgement (line 194) | PARTLY RIGHT | not yet changed; see round 4 | (round 4 wording) |
| 7.0 S7 (new point) | PARTLY RIGHT (small) | S1 to S8 are r9's S-rows word for word (verdicts in round 3). New: S7 "Google research at 27.68 pictures a second" drops the caution kept in row 11.8 ("measured on still face images, on hardware not named") | S7: "(... Google research reports 27.68 pictures a second, measured on still face images, hardware not named)" |
| File rules (whole docs/07) | CONFIRMED | No "hackathon", "Tango", "employer", "19 December" in docs/07 (search 08:27); Lenskart appears only as one product tested (2.6, 3.6, 3.19, 8.19, 10.16, 12.18); no key or token pattern | |

## Round 6, 08:28:21 to 08:28:44 (clock): docs/07 section 13 (sources)

| # | Verdict | Evidence I saw | Corrected wording (paste in) |
|---|---|---|---|
| 13 table rows | CONFIRMED | `scripts/checker/check_sources.py`: of 105 addresses, 101 are in `logs/fetch-log.csv` at the stated minute with HTTP 200; threekit.com is logged at 23:49, not 23:48; the three dataset pages fall inside the stated range (logged 00:03 to 00:17) | threekit: "12-10 23:49" |
| 13-text "Every web address used in this report" | PARTLY RIGHT | Section 7 (merged r9) uses many addresses (OpenAI, Google, Anthropic, arXiv, Decart, fal.ai, Dreamina, Banuba blog) that are not in section 13; they are in the F-rows themselves | "Every web address used in sections 0 to 6 and 8 to 12 ... Section 7's addresses are given in its own rows, with their saved copies." |
| 13 last line "FINISHED 08:15 (section 7 is a placeholder, to be merged by the lead)" | PARTLY RIGHT | Section 7 is merged now | "FINISHED 08:15; section 7 merged by the lead at <time>" |

## Round 7, 08:34:40 to 08:35:11 (clock): the editor's changes so far (docs/07 written 08:33:55)

Found with `scripts/checker/diff_rows.py` against the copy of 08:21:02; every changed row read.

| Row | Verdict | What I saw | Corrected wording (paste in) |
|---|---|---|---|
| Section 0 (lines 7-87): text, terms, 0.1, 0.2, limits | CONFIRMED | Every round-1 fix is in, word for word | |
| Term "Checkers: two separate AI agents" | PARTLY RIGHT (small, new) | Rows now cite a third checker ("CONFIRMED, docs/08") | "*Checkers*: three separate AI agents (`docs/05`, `docs/06`, `docs/08`) whose only job was to open the sources themselves and check the claims (each lists what it did not check)." Optionally a row 0.4 with this file's totals |
| 1-text "Section 10 turns each into a number that our test rig can check" | PARTLY RIGHT (new; section 10 now exists) | Section 10 sets rig numbers for speed, delay, steadiness, weak devices, size, consent; nothing in it can be checked on the rig for goal 1.3's "a billion users" or for "our own trained model" as such | "Section 10 turns most of them into numbers that our test rig can check; scale to a billion users cannot be checked on the rig." |
| 3.5, 3.12, 3.17, 3.20, 3 judgement, 4.2, 4.7 (23:49), 4 (2), 5b, 6.3, 6.4, 6.6, 6 (2) | CONFIRMED | as asked | |
| S1, S5, S6, S7, S8, F1.4, F1.15, F4.3, F4.8, F5.11, F5.12, F6.10, F6.11, F8.2 | CONFIRMED | as asked (F4.8 now: "Fittingbox scales the frame from an average pupil distance by default, or from one the shopper types") | |
| F4.5 | not yet changed | still "Today's best web try-on" | round-3 wording |
| 8 intro, 8.12, 8.15, 8.23, 8.40, 8.41, 8.42 | CONFIRMED | as asked | |
| 9.1, recommendation | CONFIRMED | as asked | |
| 10.10, 10.11, 10.17, 11.1, 11.4, 11.14 | CONFIRMED | 10.11 keeps the rig screenshot (correct, see round 4) and adds docs/02 4.1; Warby's words labelled "its claim" | |
| 12.9 | CONFIRMED, one source point | Text right; its source "docs/06 round 6 row 2" is about megabytes, not start-up; the start-up numbers are docs/06 line 410 (round 9, row 7: "3.84 / 3.42 / 4.91 s") | Source: "docs/06 round 9 row 7" |
| 12.12, 12.21 | CONFIRMED | 12.21's Checked still says "(merged later)" | Checked: "merged" |
| 13 (threekit 23:49; last line) | CONFIRMED | | |
| 13-text "Every web address used in this report" | not yet changed | | round-6 wording |

## Round 8 (final pass), 08:36:34 to 08:37:31 (clock): docs/07 as written at 08:36:05

The lead said at about 08:38 that nothing else is editing docs/07, so the waiter set for 09:00
was stopped at 08:36 and this pass was made on the file as it is now.

| Row | Verdict | What I saw | Corrected wording (paste in) |
|---|---|---|---|
| Term "Checkers" (three agents), section 1 intro, F4.5, 12.9 (source), 12.21, section 13 intro | CONFIRMED | `scripts/checker/diff_rows.py` against the 08:33:55 copy: each now says what round 7 asked | |
| All corrections of rounds 1 to 7 | CONFIRMED | `scripts/checker/check_fixes.py` (08:36:57): 69 of 69 corrected wordings present; 0 of 33 old wordings left (for example "the market leader", "About ten sites", "at home", "the shop is liable", "Today's best web try-on") | |
| Section 7 F-rows against r9 | CONFIRMED | `scripts/checker/compare_f_rows.py` (08:37:11): 86 r9 rows, 86 F-rows, none missing or added; 76 identical; the 10 that differ are exactly the rows corrected on my request (F1.4, F1.15, F4.3, F4.5, F4.8, F5.11, F5.12, F6.10, F6.11, F8.2) | Note: the research file r9 itself still has the old wording in those 10 rows and in its S1, S5 to S8; docs/07 is the corrected text. A line at the top of r9 could say so |

**The save race (recorded as the lead asked).** At about 08:30 the lead and the editor agent saved
docs/07 at the same moment, and each save dropped the other's change: the lead's new section 13
intro and the editor's F4.5 rewording were lost. My diff of 08:34:40 (round 7) showed both as "not
yet changed"; the lead re-applied them, and the file of 08:36:05 has both. What it cost: two
corrections missing for about six minutes, and one extra check round. What my scripts can and cannot
show: every correction asked in this file is present now (69 of 69) and no old wording I flagged is
left (0 of 33); edits made by the lead or the editor that I did not ask for (for example changes to
the "Checked" column) were read in the diffs of rounds 7 and 8 but were not compared one by one
against a list, so a loss among those would not be caught by the script.

## Final totals, 08:38 (clock)

Counted by `scripts/checker/count_v3.py` (08:37:43): 232 verdict rows in this file, one per table
row; a row may cover several docs/07 rows (for example "8.33 to 8.38").

| Part | CONFIRMED | PARTLY RIGHT | OVERSTATED | WRONG | UNSUPPORTED | NOT CHECKABLE NOW |
|---|---|---|---|---|---|---|
| First pass: docs/07 sections 0 to 6 and 8 to 13, and r9 (= section 7) | 125 | 68 | 7 | 0 | 0 | 3 |
| Re-checks of corrected rows (rounds 5, 7, 8) | 22 | 7 | 0 | 0 | 0 | 0 |
| **All rows** | **147** | **75** | **7** | **0** | **0** | **3** |

No row was WRONG as a whole; four rows had a wrong part and are counted as PARTLY RIGHT: 2.7 (the
pupil-distance study was in a clinic, "not at home"), 4.10 and 3.5 (WebAR.rocks.face does draw
glasses), r9 4.8 (Fittingbox sizes from an average, not "from the measured face"). The 7 OVERSTATED:
0-text-c (every page saved), the eye positions "exact", 0.2 (every number recomputed), 2.3 (Fittingbox
"the market leader"), 2.28 ("strong evidence" of seller pain), r9 6.11 and S6 (the shop "is liable").
The 3 NOT CHECKABLE NOW: 1-text (section 10 not yet written then; settled in round 7), 4.19 and 8.3
(Specsavers back light; checker v2 could not place it either).

State of docs/07 at the end (file written 08:36:05): every correction asked in this file is present
(69 of 69) and none of the 33 old wordings flagged is left (`scripts/checker/check_fixes.py`,
08:36:57). Section 7's 86 F-rows equal r9's 86 rows except the 10 corrected ones
(`scripts/checker/compare_f_rows.py`, 08:37:11). File rules hold: no hackathon, no employer, Lenskart
only as one product tested, no keys or tokens.

## Not yet checked at 08:38

1. Most CONFIRMED rows rest on a verdict line in docs/05 or docs/06 that I read; I did not re-open
   those pages. I opened saved copies myself for the rows docs/07 marked "not yet checked", for every
   r9 row, and for spot checks (named in the rows).
2. Screenshots: I opened one (`results/rig/survey/warbyparker/front/b55_t044009.jpg`). Every other
   SEEN row rests on checker v2's opening of the picture (docs/06), or on the research file where the
   row says so (for example ShopAR and Jeeliz without consent, 4.20; Clearly's notice words, 8.15).
3. Not checked at all: Kivisense's and Banuba's locations and Zakeke's description (3.3, 3.4);
   TikTok, Pinterest and Apple findings (3.7, 8.21); 8.43's "still, tilt and near-far are nearly
   perfect"; the photo-to-3D claims of Auglio and Camweara (10.17); the dates of the Genie 4 post
   (F1.12), the Quarles and ArentFox notes (F6.6, F6.8) and "Google authors" (F7.4); the name "Nano
   Banana 2 Lite" on Google's page (F1.11); Apple's TrueDepth page (F4.4).
4. Section 13: each address was matched to `logs/fetch-log.csv`; whether each page's copy is in
   `work/pages/` was not checked one by one.
5. The parts of docs/03 and docs/04 cited as sources that were added after docs/05's last read
   (both files changed at 07:50): I checked the numbers they carry against r6 and docs/06, not those
   files' own wording.
6. The research file r9 still has the old wording in rows 1.4, 1.15, 4.3, 4.5, 4.8, 5.11, 5.12,
   6.10, 6.11, 8.2 and in S1, S5 to S8; only docs/07 was corrected.

## My own errors in this file, corrected here

1. Round headers first gave clock times I had not read from the clock ("08:12", "08:24"); corrected
   at 08:21:46 after the lead pointed out that the round-2 message said "08:25" when the clock read
   08:20:56. From then on every time was read with Get-Date first.
2. Round 4, row 10.11: I marked the source PARTLY RIGHT, saying the rig screenshot did not hold
   Warby Parker's "We do not store this data", without opening it. The lead had opened it; I opened
   it at 08:29 and the words are there. Corrected to CONFIRMED.

Files I made: this file; `scripts/checker/find_quotes.py`, `check_sources.py`, `count_v3.py`,
`diff_rows.py`, `check_fixes.py`, `compare_f_rows.py`, `wait-change-v3.ps1` and the quote lists
`q-round1.txt`, `q-round2.txt`, `q-round3.txt`, `q-r9.txt` (all read-only on the checked files). The
two temporary copies of docs/07 in `work/checker/` were deleted at the end. The waiter was stopped
at 08:36. Nothing was changed outside the project folder; nothing on D:.

