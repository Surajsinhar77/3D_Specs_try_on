# r13c: Taking glasses on and off by hand gesture in live try-on: does it help the shopper, and what the owner's NEXA project teaches

Started 2026-12-11 11:24 by the clock (Get-Date). Researcher r13c, one of four checking the
owner's idea of 11:20 the same day.

The idea, in the owner's words: "user can remove the eye glass on realtime using the hand gesture
so that he she can feel real he can remove, put just like normal we are doing when we are physical
taking the glass in the store".

Labels: NEXA = read in the owner's own project files on D: (read only, nothing changed, no code
run). PAPER = a published study. COMPANY = a company's own page. POST = a person's post or review.
JUDGEMENT = my own reading; it names the blocks it rests on.

## Part 1. Lessons from the owner's NEXA project (webcam hand gestures)

What NEXA is: a laptop webcam, Google MediaPipe hand tracking (21 points per hand), and swipe
gestures that change slides. Read 2026-12-11 between 11:24 and 11:32 (one range: no clock reading
was taken per file). Only the files named below were read; the code was not read and nothing was
run. NEXA tracks a hand in open air in front of
the body; it never tracked a hand touching or covering the face, which is what taking glasses off
needs. So these lessons carry over in kind, not in number.

**1.1** In NEXA, the light in the room was one of the two things that decided whether a gesture
worked (the other is in 1.2)
- **Evidence:** "bright + fast → 82–100% fired." "dim + fast → 0–31% fired". Brightness about 130+
  is "bright"; about 75–95 is dim. "In dim light (~75–95) the moving hand blurs, MediaPipe returns
  0 hands mid-swipe". One dim run: 17 armed, 0 fired
- **Source:** `D:\personal project\NEXA\dev\docs\SWIPE-FAILURE-PATTERN.md` (dated 2026-06-23 in
  the file)
- **Label:** NEXA

**1.2** In NEXA, when processing fell below 12 frames a second, all gestures stopped, because of a
safety rule
- **Evidence:** below 12 frames a second "the FPS guard (ADR 0006) suspends recognition entirely".
  "bright but slow → 0% fired". Inference at 48–66 ms per frame gave 13–16 frames a second and 0
  swipes; at about 22 ms it gave 29 frames a second and 21 of 21 swipes
- **Source:** same file as 1.1
- **Label:** NEXA

**1.3** In NEXA, the hand was lost when it was near the edge of the picture; and in another run,
once lost, it stayed lost for long, for a cause never proven
- **Evidence:** "PROVEN root cause: low framing (hand near the bottom frame edge), NOT
  CPU/fps/code." Working windows: bottom margin median 0.132 and "0 model-empty frames"; failing
  windows: 0.052 and "9 model-empty frames". The file also warns: "low bottom-margin RAISES the
  empty-rate, it is not a hard cliff." A different, dim run (17 armed, 0 fired): dropouts lasted a
  median of 19.5 frames, maximum 209, "only 1/26 ≤2 frames"; the hand was "near-STILL before
  loss"; "Root cause REMAINS UNPROVEN"
- **Source:** `D:\personal project\NEXA\dev\docs\FAILURE-LEDGER.md` Part B;
  `D:\personal project\NEXA\meta\memory\dropout-findings-2026-06-21.md`
- **Label:** NEXA

**1.4** In NEXA, only a slow, careful gesture worked at first; a normal-speed one failed, and the
owner's reviewer called that a product bug
- **Evidence:** run of 2026-06-21: 26 armed, 8 fired. "a little bit, very slow left-right swipe
  fires, else it doesn't". "if a normal-speed human swipe fails and only a slow careful one works,
  that is a PRODUCT BUG (V1 needs 95%+)"
- **Source:** `D:\personal project\NEXA\meta\memory\swipe-slow-vs-fast-finding.md`
- **Label:** NEXA

**1.5** In NEXA, most failed gestures were the person's timing, not the recogniser: the person
could not tell what state the system was in
- **Evidence:** "~80 % of failed interactions were timing (swiping before armed, swiping during
  the relax phase, drifting during the hold) — not recognition." "Rule: before tuning a constant,
  check whether the user could even KNOW what state the system was in."
- **Source:** `D:\personal project\NEXA\dev\docs\lessons-learned.md` section 3
- **Label:** NEXA

**1.6** In NEXA, a hold time that "looked reasonable" fought how people really move
- **Evidence:** a 1 second palm hold "failed 22/22 holds at natural pace (one by 23 ms)"; changed
  to 800 ms. A 0.5 hand-width drift limit "tripped mid-hold at natural pace (150 drift-gate hits in
  one session)"; loosened to 0.8
- **Source:** `lessons-learned.md` section 4; `D:\personal project\NEXA\dev\docs\architecture\
  gesture-state-machine.md` (tunables list)
- **Label:** NEXA

**1.7** NEXA treated a false trigger as far worse than a missed gesture, and built everything to
do nothing when unsure
- **Evidence:** "A missed command costs the presenter one repeated gesture (~2 s). An unrequested
  action ... is catastrophic and erodes trust permanently." "Whenever the system is uncertain, it
  does nothing". Target: "<1 false trigger per 30 minutes". A presenter "talks with their hands",
  so NEXA must be armed with an open palm held, fires one command, then disarms
- **Source:** `D:\personal project\NEXA\dev\docs\architecture\decisions\0006-fail-safe-do-nothing.md`
  and `0003-auto-disarm-engagement.md`
- **Label:** NEXA

**1.8** NEXA's false triggers came from ordinary hand movements around the real gesture
- **Evidence:** first false fire: "Post-arm hand-drop arc read as a swipe" (3.22 hand-widths in
  360 ms). Second kind: "Resting an open palm after a command re-armed; bringing the hand back to
  center fired the OPPOSITE swipe"
- **Source:** `FAILURE-LEDGER.md` Part C, entries C1 and C2;
  `D:\personal project\NEXA\dev\docs\postmortems\2026-06-11-evening-reliability.md`
- **Label:** NEXA

**1.9** NEXA measured gesture size in hand-widths, not pixels, so that one rule works near and far
- **Evidence:** "Pixel-based gesture thresholds tuned close-up break at distance (hand shrinks
  ~4×)." "All gesture geometry is expressed in hand-width units (knuckle span, landmarks 5↔17)"
- **Source:** `D:\personal project\NEXA\dev\docs\architecture\decisions\0002-distance-adaptive-thresholds.md`
- **Label:** NEXA

**1.10** NEXA learned that a "success" signal must come from the real end result
- **Evidence:** "The fired cue was wired to RECOGNITION (FSM fire), not to VERIFIED DELIVERY. A beep
  could sound for an event the user never saw land". Rule: "A success signal is wired to the
  verified outcome"
- **Source:** `2026-06-11-evening-reliability.md`
- **Label:** NEXA

**1.11** NEXA's camera itself delivered frames unevenly
- **Evidence:** "the camera driver delivers frames in bursts (most reads ~16 ms, ~5% stall ~90 ms)"
  while inference was 12–17 ms
- **Source:** `dropout-findings-2026-06-21.md`
- **Label:** NEXA

**1.12** NEXA's own measuring code slowed the product and killed gestures
- **Evidence:** per-frame debug work added to the live path "slowed inference → fps hit the 12
  guard → firing suppressed even in good light"; removed, the next run fired 21 of 21
- **Source:** `SWIPE-FAILURE-PATTERN.md`, section "MY MISTAKE" (it points to ledger entry C16,
  which I did not open)
- **Label:** NEXA

**1.13** NEXA set hard targets for a gesture to count as working, and the owner ruled that the
system, not the person, is to blame until proven otherwise
- **Evidence:** "a normal-speed human swipe must move the slide; V1 = 95%+ accuracy, <1% missed".
  "If only a slow, careful, painful gesture works, that is a PRODUCT BUG even when every gate fired
  'as designed.'" "Never blame the user's end (hand, distance, lighting) without proof; default to
  finding the system cause."
- **Source:** `FAILURE-LEDGER.md` Part D, entries D4 and D8
- **Label:** NEXA

**1.14** NEXA could not find the causes of failures until it recorded each frame; the early logs
only recorded the moment of loss
- **Evidence:** "wrist_xy is logged ONLY at the moment of loss ... Biases every loss-only analysis".
  "Presence/tracking confidence not logged". "No hand bounding box / border margins". The cause of
  the 0-fire run (hand near the edge) was proven only after a per-frame trace was built
- **Source:** `FAILURE-LEDGER.md` Part E (E1 to E3) and Part B
- **Label:** NEXA

**1.15** What these lessons mean for a "take the glasses off by hand" feature in try-on
- **Evidence:** from 1.1 to 1.12. A hand moving to the face and back is the same kind of motion as
  a swipe: it can blur in dim light (1.1), leave the picture at the edge (1.3), and fail at normal
  speed (1.4). Try-on shoppers are at home or in a shop with whatever light there is, on whatever
  phone or laptop they have (the owner's goal: "any user pc"), so 1.1 and 1.2 will bite more often
  than in NEXA's tests on one laptop. Unlike NEXA, a wrong guess here (glasses vanish while the
  shopper only scratched the nose or pushed hair back) is a visible glitch, not a slide change in
  front of an audience: less costly than in NEXA, but it breaks the "feels real" goal that is the
  whole point of the idea
- **Label:** JUDGEMENT (rests on 1.1 to 1.8, 1.13). Not tested: no try-on gesture has been built
  or run

## Part 2. How people try glasses in a store

**2.1** Not found by me: any study that watched or counted how shoppers take frames on and off in
an optical store (how many frames, how many times on and off, how long at the mirror)
- **Evidence:** two searches (before 11:27) found only buying-guide advice, a 2010 industry
  survey on time spent choosing, and studies of online versus store buying; none counted the
  on-off handling
- **Source:** web searches of 2026-12-11, before 11:27 (see "Not found / not checked")
- **Label:** JUDGEMENT (a search that found nothing is not proof that nothing exists)

**2.2** A shopper who needs glasses cannot see well once their own glasses are off: sellers report
it for online try-on, and one forum post (not opened) describes the same in a shop
- **Evidence:** a vendor quotes shoppers: "I can't do virtual try-on because I have to take my
  glasses off and then I can't actually see the screen properly." The same vendor: "removing them
  to try on new frames means you cannot see the screen clearly enough to evaluate what you are
  looking at." A shopper forum post (Mumsnet, seen only in a search summary, page not opened) says
  an optician "took photos of me in the three options ... and then I looked at the photos after
  putting my own glasses back on so I could actually see them"
- **Source:** https://auglio.com/en/news/article/101-the-invisible-glasses-problem-why-virtual-try-on-fails-eyewear-shoppers
  (read 2026-12-11 11:27; copy `work/pages/auglio.com/auglio-invisible-glasses-problem.txt`);
  https://www.mumsnet.com/talk/style_and_beauty/4248749-Trying-on-new-glasses-with-a-mask (could
  not be opened: SSL error both ways; the quote is from the search tool's summary only)
- **Label:** COMPANY (Auglio is a seller of try-on; its "over 60% of adults" figure is "industry
  estimates", not checked) and POST (unverified, page not opened)

**2.3** Sellers already tell glasses-wearers to work around the "take off, cannot see" problem by
recording and then watching
- **Evidence:** Clearly: "take off your glasses, record yourself for 5 seconds, and then put your
  glasses back on". Eyebuydirect: "If you can't see yourself clearly, you can also record a short
  video of yourself"
- **Source:** report 07, block 2.5 (pages read 2026-12-10, checked in docs/05)
- **Label:** COMPANY

**2.4** Taking the shopper's own glasses off by software (not by hand) is already sold
- **Evidence:** Fittingbox "Frame Removal": detect the real glasses, remove them virtually, then add
  the try-on frame. Perfect Corp: "If they take their glasses off, the screen turns blurry"; its AI
  removes the real pair live. Auglio also sells "Frame Removal"
- **Source:** https://www.fittingbox.com/en/virtual-try-on/frame-removal ;
  https://www.perfectcorp.com/business/blog/general/ai-glasses-removal-virtual-try-on ;
  https://auglio.com/en/news/article/47-frame-removal-try-on-glasses-without-taking-yours-off
  (seen in search results 2026-12-11, before 11:27; pages not opened by me; Fittingbox and Perfect Corp
  removal also in report 07 block 2.5)
- **Label:** COMPANY

**2.5** Not found by me: any try-on product where the shopper takes the virtual glasses off or puts
them on with a hand gesture
- **Evidence:** a search for removal by gesture found only removal as a button or setting
  (Perfect Corp, Fittingbox, Auglio) and patents on removing real glasses by software
- **Source:** web search 2026-12-11, before 11:27
- **Label:** JUDGEMENT (one search; "not found by me", not "does not exist")

**2.6** What Part 2 means for the idea
- **Evidence:** the real-store ritual the owner wants to copy ("remove, put just like normal")
  is itself broken for people who need glasses: they take their own glasses off and then cannot
  see (2.2). So for those shoppers, copying the store is not the win; keeping their own glasses on
  and swapping them by software is (2.4). The gesture would help most the shoppers who see well
  without glasses: sunglasses buyers, people buying a first pair, people with mild sight problems
- **Label:** JUDGEMENT (rests on 2.2, 2.3, 2.4)

## Part 3. Does "feeling real" in AR try-on raise trust or buying?

**3.1** A 2023 study says "feeling real" (presence) in virtual try-on moves buying intention, but
different kinds of presence matter for different products
- **Evidence:** "they simulate a believable try-on experience by means of psychological presence,
  whereby the virtual experience feels real to the consumer." "the three dimensions of presence
  have varying effects on purchase intentions." "The findings reveal the roles of (1) spatial
  presence in the low-level body modification context, (2) self-presence in the high-level body
  modification context, and (3) social presence across different body modification contexts."
  (Lavoye, Tarkiainen, Sipilä, Mero, Journal of Business Research 169, 2023)
- **Source:** https://ideas.repec.org/a/eee/jbrese/v169y2023ics0148296323006069.html (abstract only,
  read 11:25; copy `work/pages/ideas.repec.org/lavoye-2023-presence-vto-ideas.txt`). The full text
  could not be read (SSL error on jyx.jyu.fi; the PDF fetched was a logo file), so the products
  tested, sample size and effect sizes are not checked. A search summary says eyewear (Ray-Ban) was
  one context; not confirmed by me
- **Label:** PAPER (abstract only)

**3.2** An older study with sunglasses found that AR try-on beats a normal product page through
immersion, enjoyment and usefulness
- **Evidence:** "This study evaluates the effectiveness of augmented reality (AR) as an e-commerce
  tool using two products – sunglasses and watches." "AR provides effective communication benefits
  by generating greater novelty, immersion, enjoyment, and usefulness, resulting in positive
  attitudes toward medium an[d] ..." (Yim, Chu, Sauer, Journal of Interactive Marketing 39, 2017)
- **Source:** https://econpapers.repec.org/RePEc:eee:joinma:v:39:y:2017:i:c:p:89-103 (abstract,
  read 11:27; copy `work/pages/econpapers.repec.org/yim-2017-ar-interactivity-vividness.txt`)
- **Label:** PAPER (abstract only). It compares AR to a web page; it does not test hand gestures

**3.3** One 2026 study (clothes, public screen, not glasses) found that mid-air gestures made people
feel more "in the body" and kept trust, but also made them feel more awkward in public; and that
tiredness came more from delay than from the gesture itself
- **Evidence:** "interaction fatigue is primarily driven by visuomotor latency rather than the
  physical act of gesturing" (N=20). "while high visual fidelity and gestures independently maximize
  virtual embodiment (p<.05), their combination elicits the highest social awkwardness" (N=25,
  aged 18-25, 7 male, 18 female; the task was "try on three different garments"). Gestures "act as
  a compensatory mechanism to preserve perceived try-on trust despite reduced visual realism"; the
  full text itself calls this a "marginal interaction effect". A participant: "it moved exactly
  when I moved. That instant response made me feel in control"
- **Source:** https://arxiv.org/abs/2608.23345 and https://arxiv.org/html/2608.23345v1 (Guo, Li,
  Lv, submitted 24 Aug 2026; read 11:25 and 11:29; copies
  `work/pages/arxiv.org/arxiv-2608.23345-beyond-the-mirror.txt` and `arxiv-2608.23345v1-html.txt`)
- **Label:** PAPER (a preprint, not yet checked by other scientists; small groups of young people;
  clothing on a big public screen, so it carries over to glasses only in part)

**3.4** Not found by me: any study that tests whether taking a virtual product off and on by hand
(not by button) raises trust or buying, for glasses or anything else
- **Label:** JUDGEMENT (three searches between 11:24 and 11:28)

**3.5** What Part 3 means for the idea
- **Evidence:** the papers say "feeling real" matters (3.1, 3.2) and that a fast, in-step response
  is what makes a gesture feel good (3.3). None shows that a take-off gesture adds to buying. The
  owner's own words "at the end real and fast is matter" match 3.3: the speed of the response
  matters more than the gesture. So the likely order of value is: first, the frame looks real and
  follows the face with no lag; second, an easy way to compare "with" and "without"; a hand gesture
  is one way to do the second, not proven better than a button
- **Label:** JUDGEMENT (rests on 3.1 to 3.4)

## Part 4. Known problems of mid-air hand gestures for ordinary users

**4.1** Ordinary movements set off gesture systems very often; touching oneself (like scratching)
was one of five common causes
- **Evidence:** a living-room study ran a recogniser over natural, unprompted activity and "found
  73,729 false positives ... In total, this is one false positive every 5.1 seconds per-participant."
  The five causes: "reaching or manipulating objects, gesticulating, touching, repositioning, and
  stretching." "When participants touched themselves, such as scratching, a wave gesture was often
  recognized." Redesigned gestures gave far fewer (for one, "15.2 times less")
- **Source:** https://ar5iv.labs.arxiv.org/html/1509.06109 ("A Dataset of Naturally Occurring,
  Whole-Body Background Activity to Reduce Gesture Conflicts"; the authors listed include Daniel
  Vogel and Daniel Wigdor, affiliation shown: University of Toronto; living room, Kinect body
  tracking, not a webcam, whole body, not hands at the face; read 11:28; copy
  `work/pages/ar5iv.labs.arxiv.org/ar5iv-1509.06109-background-activity.txt`)
- **Label:** PAPER

**4.2** People touch their face often during a try-on: pushing hair back, adjusting, touching the
nose. A "hand to the temples" take-off gesture sits right among those movements
- **Evidence:** 4.1 (touching oneself triggers gestures); NEXA 1.8 (NEXA's false fires came from
  natural hand movements next to the real gesture); report 07 block 2.6 (Lenskart asks shoppers to
  "TUCK YOUR HAIR BEHIND YOUR EARS")
- **Label:** JUDGEMENT (rests on 4.1, 1.8). How often shoppers touch the face during try-on was
  not measured by anyone I found

**4.3** Holding the arms up in the air tires people ("gorilla arm"), but this weighs little for a
short take-off gesture
- **Evidence:** Purdue: "arm fatigue – the so-called 'gorilla arm syndrome' – is known to
  negatively impact user experience and hamper prolonged use of mid-air interfaces." 3.3: tiredness
  came mainly from delay, not from gesturing
- **Source:** https://www.purdue.edu/newsroom/releases/2017/Q2/study-researches-gorilla-arm-fatigue-in-mid-air-computer-usage.html
  (read 11:25; copy `work/pages/www.purdue.edu/purdue-gorilla-arm-2017.txt`); 3.3
- **Label:** PAPER (Purdue is about "prolonged use"); JUDGEMENT that a take-off move of about a
  second, done a few times, is not prolonged use

**4.4** New users of hand gestures struggle most to find out what to do, not with recognition
- **Evidence:** a search summary of an IMWUT 2023 paper on first-time use of AR gestures (Khurana
  and others, Simon Fraser University): "few errors result from system recognition issues", most
  happened when users were "trying to locate and apply instructions"; "discoverability issues are
  significant hurdles for nearly all newcomers to AR gestural interfaces". NEXA found the same on
  its own: ~80 % of failures were the person's timing, not the recogniser (1.5)
- **Source:** https://hci.cs.sfu.ca/KhuranaIMWUT23.pdf (NOT read: the web reader could not reach
  the site; the page script fetched the PDF at 11:28 but saved it as unreadable bytes, which were
  deleted; quotes are from the search tool's summary only, not checked); NEXA 1.5
- **Label:** PAPER (unverified, from search summary) and NEXA

**4.5** Using gestures in public makes people feel awkward
- **Evidence:** 3.3: gestures with a realistic body "elicits the highest social awkwardness" on a
  public screen
- **Label:** PAPER (one preprint). JUDGEMENT: this matters for a store kiosk or mirror, less for a
  shopper alone at home

**4.6** Accessibility: not checked in depth by me. JUDGEMENT only: a gesture-only control shuts
out people who cannot raise a hand easily (injury, age, holding a child or a bag); any gesture must
also have a button
- **Label:** JUDGEMENT (rests on 4.3; no source read on this)

## Part 5. The phone case: one hand holds the phone

**5.1** Most eyewear shopping online happens on phones (a seller's figure)
- **Evidence:** "over 71% of eyewear shopping happens on smartphones in 2025." Same page:
  "Conversions drop by 20% for each extra second of mobile load time."
- **Source:** https://fittingbox.com/en/resources/blog/how-to-boost-eyewear-mobile-conversions-with-seamless-ux
  (dated 15 July 2025; read 2026-12-11 11:30; copy
  `work/pages/fittingbox.com/fittingbox-mobile-conversions-blog.txt`)
- **Label:** COMPANY (Fittingbox sells try-on; no source for the 71% is given on the page). A search
  summary gave other figures (68%, 70%); they do not agree with each other

**5.2** About half of people use a phone with one hand; the other half use two hands on it
- **Evidence:** 1,333 observations in public places, 780 of them touching the screen: "one
  handed—49%", "cradled—36%", "two handed—15%". The author's own warning: "there is no demographic
  data about the users, and I did not try to identify their devices"
- **Source:** https://uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php
  (Steven Hoober, 18 Feb 2013; read 11:30; copy
  `work/pages/uxmatters.com/hoober-2013-how-users-hold-phones.txt`)
- **Label:** POST (a researcher's magazine column with his own field counts, not peer reviewed;
  old: 2013 phones; general phone use, not try-on)

**5.3** In phone AR, the user must hold the phone and keep the moving hand in the camera's view
at the same time, which researchers name as a known difficulty
- **Evidence:** "single-camera smartphone AR, where users typically have to hold the phone while
  keeping their manipulating hand in-view, thus occluding parts of their arm."
- **Source:** https://arxiv.org/html/2504.20035v5 ("Cam-2-Cam: Exploring the Design Space of
  Dual-Camera Interactions for Smartphone-based Augmented Reality"; read 11:30; copy
  `work/pages/arxiv.org/arxiv-2504.20035v5-cam-2-cam.txt`)
- **Label:** PAPER (a design-space study; the sentence is the authors' summary of earlier work, not
  a measured number)

**5.4** The biggest selfie-AR platform reads only a few simple fixed hand shapes, not a motion
like taking glasses off
- **Evidence:** Snap Lens Studio: "We can recognize five hand gestures, and their code names are:
  victory, open, index_finger, horns, close, thumb" (the page lists six names under "five")
- **Source:** https://developers.snap.com/lens-studio/features/ar-tracking/hand/hand-tracking-templates/hand-gestures
  (read 11:31; copy `work/pages/developers.snap.com/snap-lens-studio-hand-gestures.txt`)
- **Label:** COMPANY

**5.5** What Part 5 means for the idea
- **Evidence:** on a phone (5.1), the shopper has at most one free hand (5.2), and must bring it into
  a selfie view that is filled mostly by the face. A hand going to the temple, where glasses are
  held, sits at the side edge of that view: exactly where NEXA lost hands for many frames (1.3).
  The 51% who hold the phone with two hands (cradled 36%, two-handed 15%) must let go with one
  first. On a laptop both hands are free, the hand is further from the camera and more of it is in
  view, so the gesture is easier there. Also, with one hand on the phone, a two-handed take-off,
  the way many people take real glasses off, is not possible at all
- **Label:** JUDGEMENT (rests on 1.3, 5.2, 5.3). Not tested on any phone

## Answer in short

**Does it help shoppers?** Not shown, either way. No study I found tests a take-off/put-on gesture
for virtual glasses, and no product I found offers one (2.5, 3.4). What the evidence does show:
"feeling real" matters for buying (3.1, 3.2), and a gesture feels good mainly when the response is
instant (3.3). So the owner's own line, "real and fast is matter", is better supported than the
gesture itself.

**Which shoppers it could help:** people who see well without glasses (sunglasses buyers, first
pair, mild sight problems), on a laptop or a store mirror screen, for comparing "with and without"
the frame in a natural way (2.6, 5.5). It helps least: people who need their glasses to see (they
cannot take their own off and still see; software removal is the answer they need, 2.2, 2.4), and
phone shoppers with one hand on the phone (5.2, 5.5). It may make people feel awkward in a busy
shop (4.5).

**The NEXA lessons that matter most for this feature:**
- Light and computer speed decide whether a hand gesture works at all: 82–100% in bright light with
  fast processing, 0–31% in dim light, 0% on a slow machine (1.1, 1.2). The owner's goal of "any
  user pc" makes this the first risk.
- A hand near the edge of the picture is lost more often (1.3, proven in NEXA); in one dim run, a
  lost hand stayed lost for a median of 19.5 frames (cause not proven). On a phone, the temples
  are at the edge.
- A gesture that works only when done slowly and carefully is a product bug (1.4).
- Most failures were the person not knowing what state the system was in, not the recogniser
  (1.5); outside research says the same for new AR gesture users (4.4, unverified).
- False triggers come from normal movements next to the gesture (1.8, 4.1). Touching the face,
  pushing hair, adjusting are all near a take-off move.
- Times and limits that "look reasonable" fight real people; set them from recordings (1.6).
- When unsure, do nothing (1.7), and any success signal must come from the real end result (1.10).

**My reading (JUDGEMENT):** treat the gesture as an extra on top of a button, not as the way in.
Build and measure it only after the frame itself looks real and follows with no lag, because that is
where the evidence points. If it is built, test first on recordings in dim light, on a cheap phone,
with the hand at the edge, and with normal face-touching, before anyone tunes a number.

## Not found / not checked

- Not found by me: any study counting how shoppers take frames on and off in a store (2.1); any
  product with a take-off gesture (2.5); any study on a take-off gesture and buying (3.4); any study
  on how often shoppers touch their face during try-on (4.2); a try-on-only figure for phone versus
  laptop use (5.1 is all eyewear shopping, from a seller).
- Not checked: whether face tracking (MediaPipe face mesh) keeps the frame on the face while a hand
  covers part of the face. One search (before 11:28) found nothing direct; this is a technical
  question for the researchers on feasibility, and it may be the hardest part of the idea
  (JUDGEMENT).
- Not checked: "the way many people take real glasses off" with two hands (5.5) is my own
  judgement; no source read.
- Not read in full: Lavoye 2023 (abstract only; SSL error on the university site; the PDF the web
  reader fetched was a logo file); the IMWUT 2023 onboarding paper (the PDF came back as unreadable
  bytes, 63 MB, deleted); Schein et al. 2025 on sunglasses try-on and "augmentation quality"
  (Springer asks for a login); the Mumsnet post (SSL error both ways). Quotes from these, where
  used, are marked as taken from a search summary.
- NEXA: only the files listed in the task were read. Of `FAILURE-LEDGER.md`, Parts A, B, C up to
  entry C5, D and E were read; entries C6 to C18d (code, camera recovery and shutdown bugs) were
  not. `gesture-state-machine.md` was searched for its tunables, not read whole. `roadmap.md` and
  the `postmortems` copies of the two `meta\memory` notes were not opened.
  No NEXA code was read or run. NEXA's numbers come from one laptop and the owner's own hands; they
  are not a measure of other people or other cameras.
- Accessibility of mid-air gestures was not searched (4.6 is judgement only).
- The web reader saved one PDF by itself under `D:\claude-config\...\tool-results\` (a logo file).
  I did not create it and did not delete it, because rule 24 says change nothing on D:.

FINISHED 11:34 by the clock (2026-12-11).
