# r12b part: research papers and surveys (challenges, limitations, future work)

Written by the r12b papers fork. Started 2026-12-11 10:58 (read from the clock).
Block numbers: G.pN, where G is the group (1 face tracking, 2 placement and true size,
3 occlusion, 4 rendering, 5 browsers, cameras and devices, 6 performance and battery,
7 testing and measuring quality).

Finished 11:13 (read from the clock): 47 blocks from 18 pages read. Blocks are written in
reading order under each source; sort them by their group number when merging.

Main source: the MDPI review "Facial Image Preparation for Virtual Eyeglasses Try-On: A
Review" (Electronics 2026, 15(22), 5282). It screened 1952 records and kept 315 reports. It
names "twelve open challenges" (its Table S17, numbered H01 to H12). Read 2026-12-11 10:59;
saved copy `work/pages/www.mdpi.com/mdpi-2026-eyewear-vto-review.txt` (and .html).

## 1. Face tracking

**1.p1** Fast or large head turns break the try-on: the glasses slide off, and any "repair" of
the face (for example removing the shopper's own glasses) slides off with them
- **Evidence:** About Kobayashi et al.'s live glasses-replacement system: "Large or rapid head
  movements can misalign both the patch and virtual glasses, linking restoration reliability to
  geometric tracking." Their own table entry: "Requires a previous clean portrait; large or fast
  movements can misalign restored patch and glasses." Adapting to "changing skin colour,
  lighting, and shadows is proposed there as future work"
- **Source:** https://www.mdpi.com/2079-9292/15/22/5282 section 10.1 and Table 4 (read
  2026-12-11 10:59; `work/pages/www.mdpi.com/mdpi-2026-eyewear-vto-review.txt` lines 491, 516)
- **Label:** PAPER

**1.p2** Smooth is not the same as right: a try-on can look steady and still sit in the wrong
place, and a good single picture says nothing about shaking
- **Evidence:** "a visually plausible frame does not quantify jitter, while smooth output can
  retain a systematic placement error." Tracking loss and getting the face back are a separate
  test: "tracking recovery concerns reacquisition after failure"
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, section 10.1 (line 491)
- **Label:** PAPER

**1.p3** Turning the head can make an arm suddenly appear that should stay hidden (the
"which is in front" decision flips between pictures)
- **Evidence:** "A stable overlay also requires consistent visibility decisions as the head
  turns, because changes in ordering can expose a temple that should remain hidden." (temple =
  the arm of the glasses)
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, section 10.1 (line 491)
- **Label:** PAPER

**1.p4** The shopper's own glasses, hair, a turned head, a blink or a smile all hurt the face
points, and some of these can only be fixed by asking for a new picture
- **Evidence:** "Large pose and hair or eyewear occlusion can require recapture or additional
  visible views; hidden support anatomy remains inferred. Expression changes and blinks require
  compatible reference states"
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, section 4.4 (line 364)
- **Label:** PAPER

## 2. Placement and true size

**2.p1** From one ordinary camera the true size of the face cannot be seen: a small face close
to the camera and a big face far away give the same picture
- **Evidence:** "Projective ambiguity allows different physical sizes and camera distances to
  produce equivalent image evidence, so a geometrically plausible monocular reconstruction need
  not recover individual dimensions." Five ways to get the scale are compared (a known object
  such as a card, an assumed iris diameter, a depth camera, several views, a learned model);
  each has its own assumption
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, section 5.5 and Figure 7 (lines 391 to 397)
- **Label:** PAPER

**2.p2** "Looks the right width" is not "is the right size"; and where the arms rest on the ears
and nose is guessed, not seen
- **Evidence:** "visually matching image widths does not establish that the displayed product has
  its physical size." "Nasal and ear supports are regions, not a universal landmark set, and
  hidden posterior geometry remains inferred". One system "infer[s] head reference points using
  eye positions and an assumed circular head cross-section"
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, sections 3.2, 3.3 and 6.3 (lines 327, 344, 443)
- **Label:** PAPER

**2.p3** Nobody has a shared test that links a face picture to how a real frame actually fits
- **Evidence:** Abstract: "No shared benchmark linking facial inputs and preparation outputs to
  physical frame-fit ground truth was identified." Section 11.4: "no shared publicly documented
  resource jointly links these observations to physical frame-fit ground truth"
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, abstract and section 11.4 (lines 122, 548)
- **Label:** PAPER

## 3. Occlusion (arms behind ears, hair)

**3.p1** Common systems hide the arms with a generic stand-in head, not the shopper's real ears
and hair, and nobody has measured how right that is
- **Evidence:** "Yuan et al. use projected glasses vertices to suppress a temple arm under a
  frame-overlap rule, whereas Tang et al. compare triangle depths of registered glasses and a
  generic facial proxy" (Candide-3, a simple generic face model). "their mechanisms should not
  be equated with measured subject-specific hair or ear ordering"
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, section 6.2 (line 441)
- **Label:** PAPER

**3.p2** Hair crossing the frame edge is not solved: face-parsing models label regions, but the
soft see-through edge where hair crosses a rim has not been tested
- **Evidence:** A thin-frame segmentation output "should therefore not be interpreted as a
  validated hair-frame alpha matte" (alpha matte = a per-pixel see-through amount); matting's
  "suitability for hair crossing spectacle rims requires direct validation". The review adds that
  this does not establish "a field-wide absence of suitable methods"
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, section 6.4 (line 445)
- **Label:** PAPER

**3.p3** Thin frames are hard to find in the picture: a good score for "glasses" as a whole says
nothing about thin frame edges
- **Evidence:** "a glasses-class score does not isolate thin-frame boundaries." Miura et al. had to
  hand-label frame pixels to train for thin frames
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, section 6.1 (line 436)
- **Label:** PAPER

## 4. Rendering (lenses, light, shadow)

**4.p1** Frame, shadow, lens reflection and lens bending of the view all happen at once and are
an open problem when handled together
- **Evidence:** Open challenge H05: "joint frame/shadow/reflection/refraction handling"; H06:
  "photometric consistency" (the drawn glasses taking the room's light). One video method's own
  limitations: "inherited reference reflections as a source of lighting inconsistency"
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, sections 12.2 and 10.1 (lines 661, 491)
- **Label:** PAPER

## 5. Browsers, cameras and devices

**5.p1** A browser pipeline (WebAssembly, MediaPipe, WebGL, three.js) does not by itself give a
speed guarantee; cheap phones are several times slower
- **Evidence:** "Wu et al. use WebAssembly, MediaPipe, WebGL and three.js in the browser front
  end, but this arrangement does not itself establish a latency guarantee." Welivita et al.:
  "60.3 fps on a 1.80 GHz PC with 4 GB RAM and 8.6 fps on a 1.2 GHz Android device with 1 GB RAM"
  (640x480 camera)
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, section 10.2 (lines 493 to 497)
- **Label:** PAPER

## 6. Performance and battery

**6.p1** Speed numbers in papers are for one part on one machine, often a strong one; the whole
camera-to-screen delay and long running are not measured
- **Evidence:** Table 4 (five representative systems), for the live system of Welivita et al.: "no
  independent complete capture-to-display latency measurement"; for Marelli et al.: "network/
  display delays excluded"; Kobayashi et al.'s row gives only a frame rate (18 fps on a desktop
  Core i7); the other two are "not live tracking of a moving wearer" and "Offline inference".
  Reconstruction timed on "an Intel Core i7 7700 and NVIDIA Quadro RTX 6000 after discarding the
  first execution to represent a hot start. That protocol cannot establish sustained mobile
  responsiveness". Open challenge H08: "stability, tracking recovery and sustained operating
  budgets"
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, Table 4 and sections 11.3 and 12.2 (lines 512, 546, 661)
- **Label:** PAPER

**6.p2** The cloud route adds delays that the papers leave out
- **Evidence:** Marelli et al. "place reconstruction and fitting in a cloud back end, with browser
  acquisition and display; application component times exclude unmeasured transfer and display
  delays" (reconstruction 0.62 s, size estimation 0.13 s)
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, section 10.2 and Table 4 (lines 497, 519 to 521)
- **Label:** PAPER

## 7. Testing and measuring quality

**7.p1** What must be measured in a live try-on is spelled out, and almost nobody measures it
- **Evidence:** "Deployment evaluation should measure capture-to-display latency, initialization,
  dropped frames, and sustained operation". "A deployment-oriented assessment should therefore
  record tracking loss and recovery, regional boundary stability, and illumination transitions
  alongside appearance quality. Tests should retain the motion and visibility conditions that
  trigger failure, rather than averaging them away within favourable video segments."
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, sections 10.1 and 10.2 (lines 491, 497)
- **Label:** PAPER

**7.p2** Papers cannot be compared with each other: each uses its own test, its own numbers and
its own machine
- **Evidence:** "heterogeneous protocols preclude a global ranking"; "geometry comparisons, image
  metrics, and user ratings do not establish a shared independently validated end-to-end physical
  frame-fitting benchmark"
- **Source:** MDPI review https://www.mdpi.com/2079-9292/15/22/5282, sections 13.1 and 10.4 (lines 672, 537)
- **Label:** PAPER

## Second source: Marelli, Bianco and Ciocca, "Designing an AI-Based Virtual Try-On Web
Application", Sensors 2022, 22(10), 3832

A glasses try-on in a web page, built at the University of Milano-Bicocca: one photo, a 3D face
made from it in a cloud back end, size from the iris. Not live video, but its authors list the
problems they met and what other try-ons did wrong. Read 2026-12-11 11:00; saved copy
`work/pages/www.mdpi.com/marelli-2022-sensors-glasses-tryon-web.txt` (and .html).

**1.p5** (from Marelli) Live web try-on was judged slow and laggy, and short arms cut into the face
- **Evidence:** About Jeeliz's web widget: "the tracking of the face is slow, and the glasses
  positioning has some delays; it uses only the front frame and the very first part of the
  temples, which very often penetrate the user's face." About Luxottica's Virtual Mirror: "The
  user has to stand still, in a frontal position, looking downwards, for face detection"
- **Source:** https://www.mdpi.com/1424-8220/22/10/3832 section 2.1 (read 11:00; copy lines 140,
  141)
- **Label:** PAPER (the authors' judgement of other products, 2022)

**2.p4** (from Marelli) Size from a card held to the face annoys people; size from the iris can
fail, and then the glasses are placed without true size
- **Evidence:** A card or other marker "requires the user to inconveniently perform additional
  acquisitions and to have the proper marker at hand. Another problem with this approach is that
  the marker must be clearly visible, forcing the user to perform actions to deal with
  acquisition errors." Iris method: "In the unfortunate event that the estimation fails for both
  eyes, the subsequent step of glasses fitting estimates the parameters to best fit the glasses on
  the user's face without using the size information; in this case, the user is notified of such
  failure." (the code has `raise Exception("Face size estimation failed!")`)
- **Source:** Marelli https://www.mdpi.com/1424-8220/22/10/3832, section 5.2 (copy lines 231,
  245, 583)
- **Label:** PAPER

**2.p5** (from Marelli) A turned head gives a bad 3D face; the fix was to ask for another photo
- **Evidence:** "If occlusions are present in the input image, the corresponding portions will be
  missing in the generated texture image." "if the detected face has a very skewed pose, the user
  is asked to take another shot in a more frontal position." Several photos from different sides
  would help but "could annoy the user since it requires many images"
- **Source:** Marelli https://www.mdpi.com/1424-8220/22/10/3832, section 5.1 (copy line 220)
- **Label:** PAPER

**3.p4** (from Marelli) Users missed hair and neck; half-made hair is worse than none
- **Evidence:** "The main concern was the lack of hair and neck in the face model." Hair
  reconstruction methods "are quite limited, and the hair is not fully reconstructed. Missing
  chunks of hair may annoy the user more than having no hair." A dedicated network for hair
  "could potentially solve the problem at the cost of adding computational complexity and time"
- **Source:** Marelli https://www.mdpi.com/1424-8220/22/10/3832, section 6 (usability study)
  (copy line 800)
- **Label:** PAPER

**4.p2** (from Marelli) Users asked for lens highlights and reflections to make it look real
- **Evidence:** "some users suggested that adding highlights and reflections on the lenses would
  make the 3D model more realistic and appealing"; future work: "the global quality of the
  rendering, which should be improved"
- **Source:** Marelli https://www.mdpi.com/1424-8220/22/10/3832, sections 6 and 7 (copy lines
  800, 805)
- **Label:** PAPER

**5.p2** (from Marelli) Low-end phones and slow internet forced small glasses files
- **Evidence:** "Since the web application must still be usable on low-end devices and slow
  internet connections, the 3D models of the glasses have been optimized to reduce the size of
  the files to be transferred, in order to keep loading times below one second in most cases."
- **Source:** Marelli https://www.mdpi.com/1424-8220/22/10/3832, section 5.4 (copy line 786)
- **Label:** PAPER

**7.p4** (from Marelli) Users wanted to move and resize the frame by hand, even with automatic fit
- **Evidence:** "some users suggested that we allow a manual resize and position of the frame"
- **Source:** Marelli https://www.mdpi.com/1424-8220/22/10/3832, section 6 (copy line 799)
- **Label:** PAPER

## Third source: Kartynnik et al. (Google), "Real-time Facial Surface Geometry from Monocular
Video on Mobile GPUs", 2019 (the paper behind MediaPipe's 468-point face mesh)

Read 2026-12-11 11:01 as the ar5iv web version of arXiv 1907.06724; saved copy
`work/pages/ar5iv.labs.arxiv.org/arxiv-1907.06724-mediapipe-face-mesh-paper.txt` (and .html).

**1.p6** (from Google's face mesh paper) The free face mesh looks at each picture alone, so the
points shake; the cure (a smoothing filter) trades shaking against lag
- **Evidence:** "Since our model is operating on a single-frame level, the only information that
  gets passed between frames is the rotated facial bounding rectangle". Changes in view, head
  pose, light and camera noise lead "to human-noticeable fluctuations, or temporal jitter, in the
  trajectories of individual landmarks". Their fix is the "1 Euro filter": "in the trade-off
  between noise reduction and phase lag elimination, humans prefer the former (i.e.
  stabilization) when the parameters are virtually not changing and the latter (i.e. avoiding
  the lag) when the rate of change is high"
- **Source:** https://ar5iv.labs.arxiv.org/html/1907.06724 section 5 (copy lines 59, 60)
- **Label:** PAPER

**1.p7** (from Google's face mesh paper) Its error is close to the disagreement between human
labellers, and a cheaper model for phones without a usable graphics chip is less exact
- **Evidence:** Error measured as mean distance divided by the distance between the eyes: full
  model (256x256 input) 3.96%, 2.5 ms on iPhone XS, 7.4 ms on Pixel 3; lightest model (128x128,
  "tailored for CPU") 5.29%. Eleven trained human labellers differed from each other by 2.56%.
  Lighter versions exist "to address CPU inference on the mobile devices lacking proper GPU
  support"
- **Source:** Google face mesh paper https://ar5iv.labs.arxiv.org/html/1907.06724, sections 1
  and 6, Table 1 (copy lines 26, 61 to 83)
- **Label:** PAPER

## Fourth source: Kobayashi, Sugiura, Saito and Uema, "Real-Time Eyeglasses Replacement Method
for 3D Virtual Try-on", Journal of the Institute of Image Electronics Engineers of Japan, vol.
49 no. 2 (2020)

Read 2026-12-11 11:03 (abstract page only; the full text was not opened); saved copy
`work/pages/www.jstage.jst.go.jp/iieej-2020-realtime-3d-tryon-lens-distortion.txt` (and .html).
The MDPI review (1.p1) reports this system's failure on fast or large head moves.

**1.p8** People who need glasses cannot see their own face clearly without them, yet try-ons ask
them to take their glasses off; the paper says no system had handled own glasses
- **Evidence:** "for people who need to wear eyeglasses for correcting problems with eyesight, it
  is impossible for them to clearly observe their face in the mirror without wearing eyeglasses.
  This makes fitting them for new eyeglasses difficult. Many studies on virtual glasses try-on
  have been conducted, and some eyewear brands have already put the system into practical use,
  but none of these mixed reality systems considered processing in case users wear their own
  glasses."
- **Source:** https://www.jstage.jst.go.jp/article/iieej/49/2/49_119/_article/-char/en
  (abstract; copy line 119)
- **Label:** PAPER (the "none" is the authors' claim as of 2020)

**4.p3** (from Kobayashi) Real lenses change how the eyes look (smaller for short sight, larger
for long sight); a believable lens must draw that bending of light, plus reflections
- **Evidence:** Kobayashi: "taking into account the change due to distortion of the correction
  lens and the refraction and reflection of light, t is possible to generate more realistic
  glasses by drawing a virtual lens." IEEE Computer Society's summary of Zhang et al. ("A
  Virtual Try-On System for Prescription Eyeglasses", IEEE Computer Graphics and Applications,
  2017): "eyeglasses on the display are equipped with demo lenses that have zero corrective
  power, and thus refraction does not deform the eyes"; "The eyes of a person wearing corrective
  lenses for nearsightedness ... will appear smaller ... whereas the eyes of a person wearing
  lenses for farsightedness ... will appear larger."
- **Source:** Kobayashi abstract (above, copy line 119);
  https://www.computer.org/publications/tech-news/research/optical-computer-graphics-virtual-tryon-for-eyeglasses-lenses
  (dated October 16, 2017; read 2026-12-11 11:02; copy
  `work/pages/www.computer.org/ieee-cga-2017-prescription-eyeglasses-tryon-news.txt` lines 29, 30)
- **Label:** PAPER (the second through a news summary by the IEEE Computer Society, which r4
  section 5.3 already lists as PRESS; the full paper is a PDF and was not opened)

## Fifth source: Li et al., "MEGANE: Morphable Eyeglass and Avatar Network", CVPR 2023
(Meta Reality Labs with university authors; a research model of faces with glasses, not a
live try-on product)

Read 2026-12-11 11:03 as the ar5iv web version of arXiv 2302.04868; saved copy
`work/pages/ar5iv.labs.arxiv.org/arxiv-2302.04868-megane-eyeglass-avatar.txt` (and .html).

**4.p4** (from MEGANE) Real-time graphics engines fake the contact between glasses and face with
simple rules, and earlier 3D try-ons could not draw see-through plastic frames well
- **Evidence:** "the interaction between the face and other objects is by necessity approximated
  with overly simplified physically-inspired constraints or heuristics (e.g., 'no
  interpenetrations'). Thus, they do not faithfully reconstruct all geometric and photometric
  interactions present in the real world." About earlier 3D try-on systems: "these approaches
  rely on predefined 3D glass models, and cannot represent novel glasses. In addition, supported
  frames are limited to non-transparent reflective materials and the fidelity is limited by
  real-time graphics engines." Also: "the shapes of eyeglasses and faces cannot be determined
  independently" (glasses press and shift the face; the face bends the arms)
- **Source:** https://ar5iv.labs.arxiv.org/html/2302.04868 sections 1 and 2 (copy lines 41, 45,
  96)
- **Label:** PAPER

**4.p5** (from MEGANE) Lighting the glasses like the real room is too heavy for real time in the
best research model; even its makers removed the lenses to make the problem learnable
- **Evidence:** "running the relighting network for each point light source is too expensive for
  real-time use"; a cheaper "student model should be possible for real-time use cases" (not done
  in the paper). "To decouple learning frame style from lens effects (which vary across
  prescriptions), we remove the lenses from the eyeglasses for all datasets." Capture needed "a
  multi-view light-stage capture system" (a dome of cameras and lights), 25 people, 43 frames
- **Source:** MEGANE https://ar5iv.labs.arxiv.org/html/2302.04868, Appendix G "Limitations",
  section 4 (copy lines 863, 173, 65)
- **Label:** PAPER

**4.p6** (from MEGANE) Generated (AI-painted) glasses look real in one picture but shake and
change between pictures and views
- **Evidence:** 2D generative approaches "can produce photorealistic images, animation results
  typically suffer from view and temporal inconsistencies due to the lack of 3D information." A
  video editing method "fails to maintain color and view consistency. Moreover, the approach
  cannot choose a specific type of glasses."
- **Source:** MEGANE https://ar5iv.labs.arxiv.org/html/2302.04868, sections 1 and 5 (copy lines
  46, 289)
- **Label:** PAPER

**1.p9** (from the MDPI review) Thick frames on the shopper's face made an older face tracker lose
the head far more often
- **Evidence:** Jha et al. tested face trackers in real driving videos. "For IntraFace, the
  reported failure proportions are 67.7% with thick frames and 15.4% without glasses". The review
  warns the groups "comprise different drivers", so this "is not a paired causal estimate of the
  effect of putting glasses on the same person." And: "an accurate conditional estimate cannot
  compensate for frequent loss of the target" (accuracy counted only on pictures where the face
  was found hides the pictures where it was lost)
- **Source:** https://www.mdpi.com/2079-9292/15/22/5282 section 5.3 (copy line 378)
- **Label:** PAPER (IntraFace is an older tracker, not MediaPipe)

## Sixth source: Wang et al., "Text-guided Eyeglasses Manipulation with Spatial Constraints",
arXiv 2304.12539 (2023)

Read 2026-12-11 11:04 as the ar5iv web version; saved copy
`work/pages/ar5iv.labs.arxiv.org/arxiv-2304.12539-text-guided-eyeglasses.txt` (and .html).

**4.p7** Every new frame style needs its own 3D model, which is slow to make at catalogue scale;
AI-painted glasses avoid that but mostly give black plastic frames or sunglasses
- **Evidence:** "While there are many real-time eyeglasses virtual try-on systems based on 3D
  models, each change of eyeglasses style requires a new 3D eyeglasses model, which can be
  difficult to collect and scale." About image-generating methods: "the variations of generated
  eyeglasses in these methods are limited, e.g., only black plastic eyeglasses or sunglasses can
  be added in most cases." And size words are unreliable: "'big glasses' may produce different
  editing results with eyeglasses of varying sizes"
- **Source:** https://ar5iv.labs.arxiv.org/html/2304.12539 sections 1 and 2 (copy lines 36, 37,
  47, 85, 89)
- **Label:** PAPER

## Seventh source: "Anatomizing Deep Learning Inference in Web Browsers", arXiv 2402.05981
(2024; a measurement study of 9 models in the browsers of 50 PCs and 20 phones, with
TensorFlow.js and ONNX Runtime Web; not MediaPipe, and WebGPU left out)

Read 2026-12-11 11:05 as the arXiv HTML version; saved copy
`work/pages/arxiv.org/arxiv-2402.05981-dl-inference-in-web-browsers.txt` (and .html).

**5.p3** A model running inside a web page is many times slower than the same model in an app
- **Evidence:** "in-browser inference exhibits a substantial latency gap, averaging 16.9 times
  slower on CPU and 4.9 times slower on GPU compared to native inference on PC devices. The gap on
  mobile CPU and mobile GPU is 15.8 times and 7.8 times, respectively." (Note: the paper's own
  introduction gives "30.6x on GPU" for PCs, not 4.9x; the two numbers disagree inside the
  paper.) Causes named: "underutilized hardware instruction sets, inherent overhead in the
  runtime environment, resource contention within the browser, and inefficiencies in software
  libraries and GPU abstractions"
- **Source:** https://arxiv.org/html/2402.05981 abstract and section 1 (copy lines 88, 89, 109)
- **Label:** PAPER

**5.p4** Running the face model on the graphics chip fights with drawing the page on the same chip:
faster model, jerkier page
- **Evidence:** "while WebGL-based inference generally boasts faster execution time compared to
  Wasm, it also results in significant degradation of up to 62.7% in smoothness due to resource
  conflicts arising from the competition between inference and the web application's reliance
  on GPU resources." "in-browser inference leads to a significant 67.2% increase in the time it
  takes for GUI components to render". Advice to web developers: use the CPU (WebAssembly) path
  for a smoother page, "albeit with a slight increase in inference latency"
- **Source:** browser inference study https://arxiv.org/html/2402.05981, abstract and section 1
  (copy lines 91, 112, 115)
- **Label:** PAPER (for a try-on, which must both run a face model and draw 3D glasses every
  picture, this conflict applies directly: JUDGEMENT)

**5.p5** The first run is slow, and how slow differs hugely between devices; the graphics-chip
path is slowest to start because its programs are compiled at start
- **Evidence:** "In-browser inference exhibits severe warmup latency in WebGL because the shader is
  compiled in this stage" (shader = a small program for the graphics chip). On GPU "the setup and
  warmup latency is higher, being 1.2x and 14.1x higher compared to CPU". "the variance in warmup
  latency reached 25.3x on the Wasm backend and 14.4x on the WebGL backend" across devices
- **Source:** browser inference study https://arxiv.org/html/2402.05981, sections 4.1 (copy
  lines 199, 746, 757)
- **Label:** PAPER

**6.p3** A model in a web page can take far more memory than its file size
- **Evidence:** "in-browser inference imposes significant memory demands, at times exceeding 334.6
  times the size of the DL models themselves, partly attributable to suboptimal memory
  management."
- **Source:** browser inference study https://arxiv.org/html/2402.05981, abstract (copy line 90)
- **Label:** PAPER

## Eighth source: Tkachenka et al. (Google), "Real-time Hair Segmentation and Recoloring on
Mobile GPUs", arXiv 1907.06740 (2019)

Read 2026-12-11 11:06 as the ar5iv web version; saved copy
`work/pages/ar5iv.labs.arxiv.org/arxiv-1907.06740-realtime-hair-segmentation-mobile.txt` (and
.html). Relevant because hair in front of the arms needs a hair mask in every picture.

**3.p5** A hair mask made picture by picture flickers; the usual cure was too heavy for phones, and
even people drawing hair by hand agree only 88%
- **Evidence:** "For AR applications, achieving temporal consistency of the computed masks across
  frames is key. Current methods utilize LSTMs [2] to realize this but are too computationally
  expensive for real-time applications on mobile phones." Their fix: feed in the previous
  picture's mask. "Hair is one of the most difficult classes to mark up due to its thin structure.
  ... The cross-validation across their hair markup was measured at 88% Intersection-Over-Union"
  (overlap between two people's hand drawings of the same hair). The training data took "tens of
  thousands of images" labelled to the pixel (hair, glasses, neck, skin, lips)
- **Source:** https://ar5iv.labs.arxiv.org/html/1907.06740 sections 2 and 3 (copy lines 40, 44)
- **Label:** PAPER

## Ninth and tenth sources: phones get hot and slow down when a model runs on every camera
picture

- Lee et al. (Google), "On-Device Neural Net Inference with Mobile GPUs", arXiv 1907.01989 (2019;
  the paper behind TensorFlow Lite's GPU engine). Read 2026-12-11 11:06 as ar5iv; saved copy
  `work/pages/ar5iv.labs.arxiv.org/arxiv-1907.01989-tflite-gpu-mobile-inference.txt` (and .html)
- Kouris et al., "OODIn: An Optimised On-Device Inference Framework for Heterogeneous Mobile
  Devices", arXiv 2106.04723 (2021). Read 11:06 as ar5iv; saved copy
  `work/pages/ar5iv.labs.arxiv.org/arxiv-2106.04723-oodin-ondevice-inference.txt` (and .html)

**6.p4** A model run on every camera picture heats the phone, and the phone then slows itself down;
a short test hides this
- **Evidence:** Google: "an increase in the phone's thermal profile causes throttling resulting in
  slower computation"; "Figure 8 shows how inference performance degrades over a sustained period
  of time due thermal throttling of the device." "For ongoing run-time inference, e.g. video
  segmentation, the right half illustrates the potential impact of thermal throttling due to
  sustained performance." OODIn, on a Samsung A71 (a mid-price phone) processing "a continuous
  stream of images from the camera": "After the 85th processed image, the NNAPI's performance
  rapidly deteriorates due to frequency reduction as dictated by the DVFS governor" (the phone
  lowers its chip speed); "After several inferences, GPU throttling is launched" too
- **Source:** https://ar5iv.labs.arxiv.org/html/1907.01989 sections 1 and 5 (copy lines 72, 73,
  554 to 561); https://ar5iv.labs.arxiv.org/html/2106.04723 section V (copy lines 339, 341)
- **Label:** PAPER (OODIn used a larger image model, InceptionV3, not a face model)

**5.p6** There is no typical phone: chips, graphics drivers and supported graphics standards differ,
so one setting does not suit all
- **Evidence:** OODIn: "there is no 'typical' smartphone or SoC and this makes it unusually
  difficult to apply optimisations that generalise across diverse devices" (SoC = the phone's main
  chip). Google: other engines use OpenCL, which "is not a part of the standard Android
  distribution", so those apps "may not be able to guarantee their inference performance e.g. on
  Google Pixel devices. Also note that SNPE does not run on devices with Arm Mali GPUs." Graphics
  chip start-up: "GPU backends require initialization involving shader compilation and
  optimization by the driver before inference. The cost of this process depends on network size
  and may take from few milliseconds to seconds"
- **Source:** https://ar5iv.labs.arxiv.org/html/2106.04723 section I (copy line 46);
  https://ar5iv.labs.arxiv.org/html/1907.01989 sections 3 and 5 (copy lines 200 to 202, 549 to
  553)
- **Label:** PAPER

## Eleventh source: Frajtag, Svaco and Suligoj (University of Zagreb), "Evaluation of facial
landmark localization performance in a surgical setting", arXiv 2507.18248 (2025)

A test of MediaPipe's face mesh on a fixed dummy head, turned by a robot arm, in a mock operating
room. Read 2026-12-11 11:07 as the arXiv HTML version; saved copy
`work/pages/arxiv.org/arxiv-2507.18248-mediapipe-landmarks-surgical-light.txt` (and .html).

**1.p10** MediaPipe's face mesh loses the face at large head turns, and much sooner in poor light;
near the limit the points on the far side of the face scatter
- **Evidence:** Under a very bright surgical light (160,000 lux): "the algorithm stopped detection
  at 73° and 40°" (side turn and up-down tilt); "The repeatability of facial landmark detection at
  73° was 40% out of 10 attempts." With the camera's own infrared front light: "the maximum angle
  for face detection is significantly reduced. The test revealed that the algorithm detected the
  face at 30° in only 30% of the cases. However, at 24°, the facial landmark predictions were 100%
  successful." "At maximal rotation angles (70° in yaw and 40° in pitch), the landmarks on the
  rotated side of the face remain more accurately localized, while those on the opposite side
  became increasingly scattered". Their related work: "lighting conditions and head pose angles
  were identified as key challenges that affect the accuracy of facial landmark detection"
- **Source:** https://arxiv.org/html/2507.18248v1 sections 2 and 4 (copy lines 41, 56, 63)
- **Label:** PAPER (a dummy head, not people; an operating-room light and an infrared light, not
  a shop or a home)

## Twelfth source: "Are Face Detection Models Biased?", arXiv 2211.03588 (accepted in FG 2023)

Read 2026-12-11 11:07 (abstract page only); saved copy
`work/pages/arxiv.org/arxiv-abs-2211.03588-face-detection-bias.txt` (and .html).

**1.p11** Face finders work less well for some skin tones and genders
- **Evidence:** Four pre-trained face detectors tested on a hand-labelled set: "We observe (i) a
  high disparity in detection accuracies across gender and skin-tone, and (ii) interplay of
  confounding factors beyond demography."
- **Source:** https://arxiv.org/abs/2211.03588 abstract (copy line 16)
- **Label:** PAPER (whether MediaPipe's face finder was among the four was not checked: the full
  text was not opened)

## Thirteenth source: UG2+ Track 2 benchmark (CVPR 2019 challenge), "A Collective Benchmark
Effort for Evaluating and Advancing Image Understanding in Poor Visibility Environments", arXiv
1904.04474 (last revised 31 Mar 2020)

Read 2026-12-11 11:08 (abstract page only); saved copy
`work/pages/arxiv.org/arxiv-abs-1904.04474-poor-visibility-dark-face.txt` (and .html).

**1.p12** Low light is hard for face finding, and simply brightening the picture first does not
reliably help
- **Evidence:** The track covers "face detection in poor visibility ... caused by bad weathers
  (haze, rain) and low light conditions. While existing enhancement methods are empirically
  expected to help the high-level end task, that is observed to not always be the case in
  practice." Baseline results show "the highly challenging nature of our new data as well as the
  large room for further technical innovations."
- **Source:** https://arxiv.org/abs/1904.04474 abstract (copy line 16)
- **Label:** PAPER (no numbers in the abstract; the full text was not opened)

## Fourteenth source: Nabiyouni, Scerbo, Bowman and Hollerer, "Relative Effects of Real-world
and Virtual-World Latency on an Augmented Reality Training Task: An AR Simulation Experiment",
Frontiers in ICT (2017)

Read 2026-12-11 11:08; saved copy
`work/pages/www.frontiersin.org/frontiers-2017-nabiyouni-real-vs-virtual-latency.txt` (and
.html). A military training task simulated in VR, not a try-on; the finding is about delay.

**6.p5** In a camera-based view it is better to hold the camera picture back so the drawn object
arrives with it, than to show the picture fast and the object late
- **Evidence:** "users are able to perform significantly better when virtual and real-world
  latencies are matched (as in the case of simulated video see-through AR with perfect
  augmentation-to-real-world registration). Unequal levels of latency led to reduction in
  performance, even when overall latency levels were lower compared to the matched case."
  Delays make the virtual object "lag behind their real-world counterparts, resulting in
  'swimming' and misregistration". "One potential advantage of VST over OST is the option of
  delaying the video of the real scene so that it matches the virtual elements. The resulting AR
  display will be free from spatial misalignments, but at the cost of higher lag in the
  presentation of the real-world backdrop." (VST = video see-through, the camera picture shown on
  a screen, which is what a try-on is)
- **Source:** https://www.frontiersin.org/journals/ict/articles/10.3389/fict.2016.00034/full
  abstract, introduction, related work (copy lines 196, 199, 213)
- **Label:** PAPER. JUDGEMENT: this is the design our measurement found in Fittingbox (docs/07
  row 8.25: picture held back 2.2 to 2.4 frames, glasses lag 0 frames)

## Fifteenth source: Shalev-Arkushin et al., "V-LASIK: Consistent Glasses-Removal from Videos
Using Synthetic Data", arXiv 2406.14510 (2024, revised April 2025)

Read 2026-12-11 11:09 (abstract page only); saved copy
`work/pages/arxiv.org/arxiv-abs-2406.14510-v-lasik-glasses-removal-video.txt` (and .html).

**3.p6** Removing the shopper's own glasses from video is still a research problem, done offline
with heavy AI models, not live
- **Evidence:** "local video editing, particularly removal of small attributes like glasses,
  remains a challenge. Existing methods either alter the videos excessively, generate unrealistic
  artifacts, or fail to perform the requested edit consistently throughout the video." "Due to
  the lack of paired data, we adopt a weakly supervised approach and generate synthetic imperfect
  data, using an adjusted pretrained diffusion model" (diffusion model = a large image-generating
  AI, far too slow for live video on a phone: JUDGEMENT; the paper's speed was not read). The MDPI
  review says "existing-eyewear detection and removal accounts for 113" of its systematically
  selected reports (by main topic), and that "eyewear removal infers rather than observes hidden
  anatomy"
- **Source:** https://arxiv.org/abs/2406.14510 abstract (copy line 16);
  https://www.mdpi.com/2079-9292/15/22/5282 abstract and section 2.4 (copy lines 122, 317)
- **Label:** PAPER

## Sixteenth source: Gruen, Ofek, Steed, Gal, Sinclair and Gonzalez-Franco (Microsoft Research),
"Measuring System Visual Latency through Cognitive Latency on Video See-Through AR devices",
IEEE VR, March 2020

Read 2026-12-11 11:09 (Microsoft's publication page, abstract only); saved copy
`work/pages/www.microsoft.com/msr-2020-measuring-visual-latency-video-see-through-ar.txt` (and
.html).

**7.p5** Measuring the true delay of a camera-based AR view is itself hard; researchers built
special methods and hardware clocks for it
- **Evidence:** "Measuring Visual Latency in VR and AR devices has become increasingly complicated
  as many of the components will influence others in multiple loops and ultimately affect the
  human cognitive and sensory perception." They measure it through people's performance on a fast
  movement task and check it against "hardware instrumentation measurements"; the page links a
  "Microsecond Arduino Latency Clock"
- **Source:** https://www.microsoft.com/en-us/research/publication/measuring-system-visual-latency-through-cognitive-latency-on-video-see-through-ar-devices/
  (copy lines 95, 96)
- **Label:** PAPER (a headset study; our own camera-to-screen method is in docs/research/r6)

## Seventeenth source: Zhang et al., "Mesh Deformation-Based Single-View 3D Reconstruction of
Thin Eyeglasses Frames with Differentiable Rendering", arXiv 2408.05402 (August 2024; per the
search result also in Graphical Models vol. 135, not confirmed on a page I opened)

Read 2026-12-11 11:10 as the arXiv HTML version; saved copy
`work/pages/arxiv.org/arxiv-2408.05402-thin-eyeglasses-frames-3d-reconstruction.txt` (and
.html).

**4.p8** Making a 3D model of a real frame by scanning or from photos is very hard: thin parts, no
texture, one colour, shine; depth cameras miss them, and template methods break on unusual frames
- **Evidence:** "the width of the thickest part of the frame is usually less than 5 mm. These thin
  elements have insufficient surface detail and few textures to extract features. What was worse,
  some kinds of eyeglasses frames may be uniform in color." "due to the low resolution of most
  depth cameras, they may fail to capture eyeglasses frames primarily consisting of thin or
  filamentary structures." Their own limits: "it can only reconstruct surfaces with fixed
  topology"; "our method cannot recover the structure of the bridge well" for a bridge unlike the
  template; "not good at the reconstruction of structures with abrupt changes in thickness or
  hollows"; "we recommend using common full-frame eyeglasses"
- **Source:** https://arxiv.org/html/2408.05402v1 sections 1 and 4.6 (copy lines 89 to 95, 606
  to 611)
- **Label:** PAPER

**7.p3** The MDPI review's twelve open challenges, in one list (named in its section 12.2; its
Table S17 with the details is in a supplementary file that was not opened)
- **Evidence:** H01 capture quality fitted to the task; H02 true scale and face measurements with
  known error; H03 nose and ear support shape; H04 thin structures and which-is-in-front; H05
  frame, shadow, reflection and refraction together; H06 matching the light; H07 keeping the
  person and the product true in generated images; H08 stability, tracking recovery and sustained
  running budget; H09 personalisation and testing on different groups of people; H10 a linked
  test from face picture to real fit; H11 reproducible methods and complete pipeline timing; H12
  privacy and responsible reuse of face data (my plain-English wording of the review's own words)
- **Source:** https://www.mdpi.com/2079-9292/15/22/5282 section 12.2 (copy
  `work/pages/www.mdpi.com/mdpi-2026-eyewear-vto-review.txt` line 661)
- **Label:** PAPER

## Not found by me / not checked (papers part)

- A paper that measures MediaPipe's face mesh across skin tones, in low light, or by head-turn
  angle on real people: not found by me (two searches; the nearest are 1.p10, a dummy head, and
  1.p11, face finders in general). Glasses wearers and beards were not searched separately; the
  nearest found is 1.p9 (an older tracker, thick frames).
- A paper giving a jitter number in millimetres, or a whole camera-to-screen delay, for a web or
  phone glasses try-on: not found by me; in the MDPI review's Table 4 none of its five
  representative systems has a complete camera-to-screen delay measurement (6.p1).
- A dedicated survey of live eyewear try-on other than the MDPI 2026 review: not found by me (two
  searches). General virtual try-on surveys found were about clothes (Islam et al., IEEE Access
  2024; a Springer 2022 review) and were not opened.
- Full texts not opened: Zhang et al. 2017 (prescription lenses, IEEE CG&A), Kobayashi et al. 2020
  (only the abstract), V-LASIK, UG2+, "Are Face Detection Models Biased?" (abstracts only).

## Skipped (papers part), with the reason

- https://pmc.ncbi.nlm.nih.gov/articles/PMC9502716/ (Sensors 2022, head pose methods compared
  for clinics, MediaPipe included): at 11:07 the site answered with a "Checking your browser -
  reCAPTCHA" page (132 letters of text). Not retried. The empty copy was deleted.
- https://ar5iv.labs.arxiv.org/html/1805.10483 (WFLW face landmark set, with large-pose and
  occlusion subsets) and https://ar5iv.labs.arxiv.org/html/1805.05563 (face landmark survey):
  ar5iv answered with an empty "Untitled Document" (126 letters) at 11:04. Copies deleted. The
  abstract page of 1805.05563 was read but held nothing specific; its copy was deleted.
- https://publications.computer.org/cga/2017/10/16/optical-computer-graphics-virtual-tryon-for-eyeglasses-lenses/
  : the site name did not resolve at 11:01 (DNS error); the same article was read from
  www.computer.org instead.
- PDF-only papers, because `scripts/fetch_page.py` reads web pages, not PDFs: Rak et al. (neural
  glasses try-on, Eurographics CGVC 2024, diglib.eg.org); TU Dortmund 2016 (delay in a full-body
  virtual mirror); the IEEE VR 2020 latency PDF; an InJET 2025 conference paper on a three.js and
  MediaPipe glasses try-on (nepjol.info). Not opened.
- Intermittent DNS failures ("getaddrinfo failed": the site's name could not be looked up) at
  10:59, 11:01, 11:03, 11:04 and 11:09 on this PC. The MDPI, ar5iv, arXiv and Microsoft pages were
  each tried once more and then read; publications.computer.org was not retried.

