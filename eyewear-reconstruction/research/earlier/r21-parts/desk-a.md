# r21 desk part A: how real frames become 3D models; frame measuring standards; glTF materials for eyewear

Writer: desk-research helper r21-A for agent r21 (only writer of this file).
Started: 2026-12-12 16:30 (clock read with Get-Date).
Status: FINISHED 16:52 (see the end of the file).

Labels used: SOURCE (page opened by me on 2026-12-12, exact words quoted, saved copy named),
SEARCH RESULT ONLY (seen only as a search snippet, page not opened), COMPANY CLAIM (what a
vendor says about itself), JUDGEMENT (mine).

Saved copies are under `work/pages/<site>/` (made by `scripts/fetch_page.py`) unless the line says
"read with WebFetch, no saved copy".

## Topic 1: how try-on companies make 3D frame models

### Fittingbox (France). Kind: eyewear try-on SPECIALIST that also sells digitization as a service

**1.1 Fittingbox sells three digitization levels: Basic (2 photos, AI), Standard (frame shipped to
its studio, scanned in its "StudioBox"), Premium (studio scan plus hand work by its 3D artists).**
- **Evidence:** "BASIC: 2 pictures of the pair of glasses are downloaded on our dedicated online
  platform and the digitization process is powered by Artificial Intelligence thanks to algorithms
  specifically developed." "STANDARD: physical frames are shipped to a Fittingbox Studio (main ones
  in Miami - USA and Toulouse - France). Fittingbox's patented StudioBox shoots the glasses and the
  3D modeling is then realized thanks to Fittingbox patented technology." "PREMIUM: ... our
  StudioLab experts take care of the 3D modeling with bespoke adjustments and luxury renderings."
- **Source:** https://fittingbox.com/en/digital-frames/3d-digitization, opened 2026-12-12 16:30;
  saved `work/pages/fittingbox.com/fittingbox-3d-digitization.txt`.
- **Label:** SOURCE; the content is a COMPANY CLAIM.

**1.2 Time and price, as Fittingbox states them: Basic under 1 minute; Standard/Premium about 3
weeks after the frames arrive; EUR 9 to 250 per frame; up to 5,000 frames a month.**
- **Evidence:** "For Basic Digitization, the 3D version of the frame is available within minutes.
  Once the 2 pictures are downloaded it actually take less 1 minute to get the frame ready." "For
  Standard or Premium Digitization, it usually requires 3 weeks after reception of the frames to
  create their digital twins. We provide a scalable production of 5.000 frames per month in
  average." "Price of digitization can vary from €9 to €250 per frame depending on the level of
  quality you wish to have." "If you subscribe to our Database, you will enjoy of free
  digitization for frames belonging to the international top selling brands."
- **Source:** same page as 1.1.
- **Label:** SOURCE; COMPANY CLAIM.
- **Note (JUDGEMENT):** Fittingbox's own 3D Studio page gives different numbers: "a scalable
  production of 4.000 frames per month in average" and "from €22 to €250 per frame" (source 1.4).
  Its pages disagree with each other; I do not know which is current.

**1.3 "3D from Photo" (the Basic level) needs two photos: one front view and one side view at 90°,
both with temples open, on a plain (preferably white) background. Fittingbox itself says it cannot
ensure quality for thin-framed, rimless or sports frames, or photos with strong reflections or
shadows. About 30 seconds per pair. No export by default.**
- **Evidence:** "For an optimal 3D rendering, upload two images on a plain background, preferably
  white: one front view with temples open / one side view at a 90° angle with temples open." "Note:
  We cannot ensure quality rendering for thin-framed or rimless glasses, sports-style frames, or
  images with strong reflections or shadows. For this type of glasses, Standard quality is
  recommended." "Each pair takes about 30 seconds." "You can only view the 3D rendering, but
  exports are not available." ".Glb or .gltf formats of 3D assets are available upon request with
  additional fees." On sunglasses lenses: "consider darkening the lens color or adjusting the
  saturation and contrast of your front-view product image" and "To obtain better 3D renderings on
  gradient lenses for example, you can upgrade for Standard Digitization".
- **Source:** https://fittingbox.com/en/digital-frames/3d-digitization/3d-from-photo, opened
  2026-12-12 16:30; saved `work/pages/fittingbox.com/fittingbox-3d-from-photo.txt`.
- **Label:** SOURCE; COMPANY CLAIM.
- **JUDGEMENT:** the page says nothing about how real size (mm) is set from two photos; a photo
  alone has no scale. Not found by me on this page.

**1.4 The Standard path: the frame is mailed in, shot "from various angles" in the StudioBox, then
modelled automatically or by 3D designers; Fittingbox calls the result "accurate size" and the
process "metric".**
- **Evidence:** "Studio 3D digitizes frames at the accurate size and provides ultra-realistic
  renderings." "Fittingbox's patented StudioBox shoots the glasses from various angles to catch all
  the details". "The 3D modeling step is either automatic or requires the intervention of our 3D
  designers for a premium level of renderings." Page description: "Our professional, scalable and
  metric 3D production process is based on 15 years of experience". Lenses: "Our latest major
  improvement features an improved rendering of lenses, especially on gradient effects, coatings,
  iridescence and mirror effects." Export: "exporting the 3D files in .gltf or .glb format".
  Database: "195,000+ frames are already available in our Database."
- **Source:** https://fittingbox.com/en/digital-frames/3d-digitization/3d-studio, opened
  2026-12-12 16:30; saved `work/pages/fittingbox.com/fittingbox-3d-studio.txt`.
- **Label:** SOURCE; COMPANY CLAIM.

**1.5 Fittingbox's one public accuracy statement found by me: "Sub-millimeter modeling".**
- **Evidence:** "Precise Geometry / Sub-millimeter modeling preserves accurate dimensions and
  proportions for a true-to-size fit." Also: "It analyzes the frame's shape, proportions, materials
  and details to recreate a precise 3D version ready for digital use."
- **Source:** https://fittingbox.com/en/about-us/our-technology, opened 2026-12-12 16:31; saved
  `work/pages/fittingbox.com/fittingbox-our-technology.txt`.
- **Label:** SOURCE; COMPANY CLAIM. No test method, no number of frames measured, no tolerance
  given. It does not say which level (Basic, Standard, Premium) this applies to.
- **Also (Fittingbox blog, "27 July 2026"):** "The best results come from true-to-life 3D assets
  with correct proportions, lens plane geometry, and material definitions." "Glasses sit at the
  center of the face. Small errors in scale or alignment are immediately visible, and they damage
  trust." Source: https://fittingbox.com/en/resources/blog/how-3d-glasses-simulators-work-the-technology-behind-virtual-try-on,
  opened 2026-12-12 16:52, saved `work/pages/fittingbox.com/fittingbox-blog-how-3d-glasses-simulators-work.txt`.
  Label: SOURCE; COMPANY CLAIM; no mm number.

**1.6 Fittingbox patent US 9,357,204 B2 ("Method for constructing images of a pair of glasses",
priority 2012-03-19) describes the scanning machine: the frame turns on a turntable in front of
cameras at different heights; backlit backgrounds give silhouettes; a visual hull and marching
cubes give the mesh; real size comes from a calibration target of metal spheres of known diameter.**
- **Evidence:** abstract: "movable fastening of the object to a support, pivoting about a vertical
  axis, placed opposite at least two vertically spaced image shooting devices, acquisition of object
  images by the image shooting devices during a rotation of the object about the vertical axis, and
  colorimetric correction of the acquired images." Calibration: "a calibration target composed of
  colored metallic spheres with a precisely known diameter". Scale: "the knowledge of real metric
  dimensions on the target is exploited to obtain a metric reconstruction. These dimensions can be,
  for example, the distance between the centers of the spheres or the diameter of the spheres."
  Geometry: "combines an approach of reconstruction by 2D silhouettes with constructive approaches
  of the transparent/reflective parts (for example: lenses and nose pads)." "the 3D surface mesh
  ... is then smoothed and simplified". Clipping: "advantageously uses a backlit neutral background
  to separate the object from the background in the images." Arms: "a smooth deformation field is
  calculated in order to deform a bow so that it fits the symmetrical shape of the other bow."
  Lenses: "the independent parametric modeling of the lenses". Machine: "can fix a variable number
  of devices (between 1 and 10 devices)". Hard case named: "very thin mesh type glasses on a
  transparent material". Google Patents status line: "Active, expires 2034-02-03". Inventors listed
  include Ariel Choukroun, Khaled Mammou, Christophe Dehais, Sylvain Le Gallou; assignee FITTINGBOX.
- **Source:** https://patents.google.com/patent/US9357204B2/en, opened 2026-12-12 16:30; saved
  `work/pages/patents.google.com/gpatents-US9357204B2.txt`.
- **Label:** SOURCE (patent text). The patent gives no accuracy figure in mm (I searched its text
  for "mm", "millimet", "accura", "precis": only qualitative words). JUDGEMENT: a patent describes
  what was claimed in 2012; it does not prove the studio still works this way.

**1.7 Fittingbox patent US 9,569,890 B2 ("Method and device for generating a simplified model of a
real pair of spectacles") fits a low-surface-count model (about twenty surfaces) to the frame's
silhouettes in many views shot against different screen backgrounds.**
- **Evidence:** abstract: "A set of shots of the real pair of spectacles to be modeled is produced
  with different angles-of-view and using different screen backgrounds with and without the real
  pair of spectacles. The simplified geometric model is constructed ... beginning with a non-dense
  surface mesh and using an optimization algorithm that deforms the model's mesh so that the
  projections of its silhouette in each of the views best match the silhouettes detected in the
  images." Body: "the number N of surfaces of the simplified geometric model is a value close to
  twenty."
- **Source:** https://patents.google.com/patent/US9569890B2/en, opened 2026-12-12 16:31; saved
  `work/pages/patents.google.com/gpatents-US9569890B2.txt`.
- **Label:** SOURCE (patent text).

**1.8 A Fittingbox patent for the two-photo AI method: not found by me** (one Google search; the
Justia list of Fittingbox patents refused, see the end list).
- **Label:** not found by me.

**1.9 Fittingbox's help centre shows two more order types beyond the public page: "Standard from
Photo" (the client shoots the photos to strict rules) and "Premium from CAD 2D and 3D" (the client
sends design drawings, or drawings plus 3D models).**
- **Evidence:** menu items "[For "Standard from Photo" clients] place an order" and "[For "Premium
  from CAD 2D and 3D" clients] place an order". On the CAD page: "Premium VTO from CAD 2D : Requires
  2D plans." "Premium from CAD 3D : Requires 2D plans and 3D models". Tooltip text: "Can be
  prototype designs or technical plans." "No box location is required for VTO Premium from CAD".
- **Source:** https://fittingbox.com/en/resources/help-center/eyewear-digitization (saved
  `work/pages/fittingbox.com/fittingbox-help-eyewear-digitization.txt`) and
  https://fittingbox.com/en/resources/help-center/how-to-place-an-order-for-vto-premium-from-cad-2d-and-3d
  (saved `work/pages/fittingbox.com/fittingbox-premium-from-cad.txt`), both opened 2026-12-12 16:32.
- **Label:** SOURCE; COMPANY CLAIM.
- **JUDGEMENT:** so the market leader accepts a maker's CAD drawings as an input; it does not show
  what accuracy the CAD path gives.

**1.10 For "Standard from Photo", Fittingbox asks for 3 to 5 photos (front, left temple, right
temple; top-down and 45° preferred; top-down required for wraparounds), EXIF focal length, a long
lens (at least 200 mm) far away to cut perspective distortion, and ONE caliper measurement of the
frame width to set real size.**
- **Evidence:** "1. Frontal 2.Left Temple 3. Right temple 4.Top-down* (preferred) 5.45° Angle
  (preferred)" "*Top down image Required for Wraparounds". "Ensure imagery includes EXIF data (in
  particular focal length)". "To minimize distortion, it is important for the camera to be as far
  away from the glasses as is practical. ... We recommend at least 200mm." "a focal length of 200 mm
  requires us to have the camera at least 61 inches away from the glasses". Tier 1 set-up uses "a
  riser block (75 mm tall) and riser triangles (20 mm tall or 23.1mm each side)". "Scale Information
  / A caliper measurement of the frame width is required in order to scale the 3D model to
  real-life dimensions. ... An additional photograph showing the exact location where the caliper
  measurement is taken is required for accurate scaling." On detail: "Since these assets are seen
  from faraway and not all details can be seen clearly, elements are simplified and not all details
  are included on the frame. In particular, no attention is given to the inside of the frame as it
  is not visible while on the face."
- **Source:** https://fittingbox.com/en/resources/help-center/vto-photography-requirements, opened
  2026-12-12 16:32; saved `work/pages/fittingbox.com/fittingbox-vto-photography-requirements.txt`.
- **Label:** SOURCE; COMPANY CLAIM (their requirements).

**1.11 The one width number: measured "in millimeters to two decimal places", at the top of the
front where it meets the temples, three times and averaged. Fittingbox scales all other sizes from
it.**
- **Evidence:** "We need one accurate frame width measurement to extrapolate all of the frame
  measurements. This ensures we accurately scale Virtual Eyewear for Try-On and have accurate data
  for the frame recommendation engine." "Caliper is the measurement across the width of the frontal
  frame at the point where the frontal frame meets the temple arm." "Measured in millimeters to two
  decimal places" "If the temple arms overlap the front frame, the arms should be included." "Best
  Practice: perform the measurement three times and average values to minimize measurement error."
- **Source:** https://fittingbox.com/en/resources/help-center/frame-width-measurement, opened
  2026-12-12 16:32; saved `work/pages/fittingbox.com/fittingbox-frame-width-measurement.txt`.
- **Label:** SOURCE; COMPANY CLAIM.
- **JUDGEMENT:** one scale number fixes size, but not shape errors (e.g. a wrong lens height or
  temple length from a distorted photo stays wrong). Fittingbox's own text ties distortion to
  "inaccurate shape and measurements".

### Jeeliz (France). Kind: eyewear try-on SPECIALIST (web)

**1.12 Jeeliz makes its 3D frames automatically with "generative artificial intelligence" from the
pictures already on the shop's product pages: a front picture with temples unfolded and a side or
3/4 picture, or one 3/4 picture with temples extended. No size input is named.**
- **Evidence:** "We rely on generative artificial intelligence to automatically create a detailed 3D
  model of glasses from your product page pictures." "Each product page should feature: / A
  picture of the glasses taken from the front. They should be unfolded (the temples are parallel)
  / A picture of the glasses taken from the side (A 3/4 view also works) / Or: / Only one picture
  of the glasses in 3/4 profile view with extended temples." Shopify listing: "In one click, we
  automatically digitalize your glasses or sunglasses from your product pictures." "Automatic 3D
  model generation from your existing product images".
- **Source:** https://jeeliz.com/ (saved `work/pages/jeeliz.com/jeeliz-home.txt`) and
  https://apps.shopify.com/jeeliz-live-virtual-try-on (saved
  `work/pages/apps.shopify.com/shopify-jeeliz.txt`), both opened 2026-12-12 16:32.
- **Label:** SOURCE; COMPANY CLAIM.
- **JUDGEMENT:** I searched both saved texts for "size", "dimension", "mm", "scale", "width": no
  statement on how real size is set. How Jeeliz gets real size: not found by me.

### Zakeke (Italy). Kind: GENERAL product-customizer and 3D/AR PLATFORM (eyewear is one category)

**1.13 Zakeke takes the shop's own uploaded 3D model and asks that it already have "real
dimensions"; it gives a reference model (downloadable as glb) and a scaling tool to fix a model of
the wrong size, and a fine-tune step on the face with "+ and -" size buttons. It also lets the shop
hide the back part of the temples.**
- **Evidence:** "it's paramount that the 3D model uploaded inside the VTO has real dimensions,
  avoiding model size mismatching. We provide a reference model and you can rely on that." "if you
  have a mismatched 3D model size you can rely on our Scaling and Positioning tool". "download the
  reference model in glb format for your own scaling purposes." "use the + and - buttons to adjust
  dimension of the model on your face." "Selecting the "Hidden" mode allows you to hide the final
  part of the glasses temples arms in the Virtual Try-On. This ensures a consistent appearance and
  prevents any possible issues with temples being incorrectly positioned behind the ears on
  different head shapes."
- **Source:** https://zakeke.zendesk.com/hc/en-us/articles/10423358715036, opened 2026-12-12 16:32;
  saved `work/pages/zakeke.zendesk.com/zakeke-vto-3d-models.txt`.
- **Label:** SOURCE; COMPANY CLAIM.
- **JUDGEMENT:** Zakeke does not make the frame model; the shop brings it. Hand-adjusting size on a
  face means "real size" is not guaranteed by the platform.

### Snap (Lens Studio, Camera Kit). Kind: GENERAL AR PLATFORM

**1.14 Snap's Eyewear Try-On template resizes glasses to the user's face by default; a "True Size"
mode keeps the model's own size at "1 unit = 1 cm", but only on iPhones with Face ID. The template
also offers glasses removal, head-side masks for hair and ears, and a hand occluder. The developer
brings and places the 3D model by hand.**
- **Evidence:** "Usually, in Try-On mode, glasses automatically resize to match the user's face.
  With True Size mode enabled, the glasses will keep their original 3D model size of 1 unit = 1 cm.
  This is useful in cases where it's desirable to check fit." "True Size is only supported on
  iPhones with Face ID (iPhone X and later, not iPhone SE). It is not available on iPads, including
  iPad Pro models with Face ID, or on Android devices." "Adjust your new model transform so it is
  positioned and scaled correctly on the face occluder". "Glasses Removal: This is a machine
  learning component that detects glasses in the frame and will produce a new image without them."
  "Mask head sides: Adds a 3D mask that will improve the occlusion of the glasses especially with
  hair and ears." "Hand Occluder: Use hand segmentation to occlude the glasses when hands are in
  front of the glasses".
- **Source:** https://developers.snap.com/lens-studio/features/try-on/eyewear-try-on, opened
  2026-12-12 16:32; saved `work/pages/developers.snap.com/snap-eyewear-try-on.txt`.
- **Label:** SOURCE; COMPANY CLAIM.
- **JUDGEMENT:** Snap's unit is the centimetre, glTF's is the metre (see Topic 3): a model moved
  between them must be scaled by 100. An eyewear-specific Snap triangle or texture limit: not found
  by me. Snap's GENERAL 3D export page says: "Try to keep your models under 100,000 triangles, or
  60,000 triangles for meshes with joints/skinning for best performance." and "Meshes need to have
  a UV map and texture for use in Lens Studio." (https://developers.snap.com/lens-studio/assets-pipeline/3d/exporting-content/overview,
  opened 2026-12-12 16:52, saved `work/pages/developers.snap.com/snap-exporting-3d-content.txt`;
  SOURCE, COMPANY RULE.)

### Perfect Corp / YouCam (Taiwan). Kind: beauty-tech GENERAL PLATFORM that added eyewear in 2021

**1.15 Perfect Corp said in 2021 that its service "automatically creates 3D virtual eyewear
renderings using three product images", instead of 3D scanning and modelling.**
- **Evidence:** "Unlike traditional 3D scanning and time-consuming modeling methods, Perfect Corp.'s
  AR service automatically creates 3D virtual eyewear renderings using three product images to
  create a unique live camera preview." "The process produces highly accurate, detailed 3D eyewear
  models". "allows brands to easily add different reflections to the lenses". Dated "Monday,
  February 22, 2021".
- **Source:** Vision Monday news report,
  https://www.visionmonday.com/launchpad/systems-equipment/article/perfect-corp-debuts-augmented-reality-virtual-tryon-service-for-3d-eyewear-1/,
  opened 2026-12-12 16:33; saved `work/pages/www.visionmonday.com/visionmonday-perfectcorp-eyewear.txt`.
- **Label:** SOURCE (a trade-press report repeating the company); COMPANY CLAIM. Perfect Corp's own
  page (perfectcorp.com) could not be opened: "SSL: WRONG_VERSION_NUMBER" (both fetch_page.py and
  WebFetch). Which three views, and how real size is set: not found by me.
- **SEARCH RESULT ONLY:** a 2023 Business Wire title, "Perfect Corp. Unveils Online Service for
  Eyewear ... Easy 2D to 3D Virtual SKU Creation Tool" (page refused: HTTP 403 "Access Denied").

### Auglio (Slovakia). Kind: try-on SPECIALIST (eyewear, jewellery, fashion)

**1.16 Auglio sells "Semi 3D" made from two photos (front and side), which it says is really "a 2D
model positioned in space", and "Full 3D" (method of making not stated).**
- **Evidence:** "To create Semi 3D models, we only need two photos of the product – one from the
  front and one from the side. Based on these, we generate an almost 3D model, but in reality, it's
  a 2D model positioned in space." "Creating Semi 3D models is more affordable than creating Full 3D
  models. However, the difference is noticeable in the level of detail as well as the overall
  impression of the eyewear." "With Full 3D, every detail of the eyewear – from frame texture to
  lens curvature – is captured in three dimensions." Article dated "Nov 7, 2024".
- **Source:** https://auglio.com/es/news/article/45-semi-3d-vs-full-3d-eyewear-models, opened
  2026-12-12 16:33; saved `work/pages/auglio.com/auglio-semi-3d-vs-full-3d.txt`.
- **Label:** SOURCE; COMPANY CLAIM.
- **JUDGEMENT:** this is an honest statement that photo-made "3D" can be flat cards; it supports the
  view that two photos do not give true geometry.

### Camweara (Bengaluru, India). Kind: try-on SPECIALIST (jewellery, eyewear, more)

**1.17 Camweara asks for a front and a 90° side image (JPG/PNG, at least 500 x 500 px), and its own
team converts them "using inhouse 2D to 3D algorithm" in "a few minutes". Its image specification
asks for no frame measurement.**
- **Evidence:** "Retailers have to provide front and side (90 degree) JPG or PNG images to the
  camweara team." "Camweara team takes care of converting flat 2D images to 3D model using inhouse
  2D to 3D algorithm." "in only a few minutes, we transform the 2D digital product photographs into
  3D models". Spec PDF: "Front & 90 degree side images." "As high resolution as possible, minimum
  500 px * 500 px" "Preferably white background or single color background, but not mandatory."
- **Source:** https://camweara.com/blog/create-virtual-glasses-skus-with-only-two-product-images/
  (saved `work/pages/camweara.com/camweara-two-product-images.txt`) and the linked PDF
  https://camweara-customers.s3.ap-south-1.amazonaws.com/Pricing/Image%20Specifications%20Eyewear%20-%20Camweara.pdf
  (a document, saved with its text as
  `work/pages/camweara-customers.s3.ap-south-1.amazonaws.com/camweara-image-specifications-eyewear.txt`),
  opened 2026-12-12 16:33 to 16:34.
- **Label:** SOURCE; COMPANY CLAIM.
- **JUDGEMENT:** with no measurement input, the real size of a Camweara frame must come from a guess
  or a default; how they do it is not found by me.

### GlamAR (Fynd, India). Kind: GENERAL 3D/AR PLATFORM (beauty, fashion, eyewear)

**1.18 GlamAR says the client shares "images or CAD files" and its in-house 3D team builds the
models; it claims "true-to-scale fit".**
- **Evidence:** "Share images or CAD files, our in-house 3D team converts them into photorealistic
  models". Comparison row: "3D Asset Creation / In-house / Outsourced". "See frames on your face in
  real-time with true-to-scale fit and automatic face tracking". "GlamAR is a B2B SaaS digital
  platform that provides 3D, AR & VR solutions ... we have in-house 3D model creation".
- **Source:** https://www.glamar.io/industry/eyewear, opened 2026-12-12 16:34; saved
  `work/pages/www.glamar.io/glamar-industry-eyewear.txt`.
- **Label:** SOURCE; COMPANY CLAIM. Time per frame, accuracy in mm, price: not on this page.

### ZEISS Vision Care (Germany). Kind: lens maker; built its OWN frame scanner for its own try-on

**1.19 ZEISS built a dedicated frame scanner (start 2017; over 5,500 frames by January 2022). It
says frames are hard to scan because they are "partially transparent or highly reflective", that
uniform lighting was "the greatest challenge", that models must be "true to scale" for virtual
centration, and that the process is NOT fully automated: graphic designers retouch every model.**
- **Evidence:** "Frames are not suitable for a simple scan because the material is either partially
  transparent or highly reflective. As a result, establishing suitable lighting conditions in the
  scanner is a complex task. Uniform lighting in the scanner is absolutely essential and this
  ultimately presented the greatest challenge." "The frames need to be scanned and measured in
  great detail and true to scale particularly to ensure virtual centration (that the optical center
  of the lens is exactly in front of the eye)." "As of January 2022, ZEISS has already converted
  5,500 real frames into photorealistic 3D models." "The details are obviously a trade secret. What
  we can say, however, is that cameras with ZEISS lenses are used in the process. We perform a
  variety of measurements on the frames using these cameras and other hardware." "Is it fully
  automated? / No, it is not fully automated at the moment. Once the first near-photorealistic
  version of the 3D model has been created, the human quality check starts. Experienced graphic
  designers that form a worldwide network look at the model, improve it, retouch where necessary".
  "even the smallest changes to the mechanical setup had to be re-calibrated." Dated "7 April 2022".
- **Source:** https://www.zeiss.com/vision-care/en/newsroom/news/2022/interview-eichert-frame-scan.html,
  opened 2026-12-12 16:36; saved `work/pages/www.zeiss.com/zeiss-interview-eichert-frame-scan.txt`.
- **Label:** SOURCE; COMPANY CLAIM. No accuracy figure in mm is given.

### Warby Parker (USA). Kind: eyewear RETAILER with its own in-house try-on (iOS app)

**1.20 Warby Parker's frame models were made photorealistic by "3D artists" with "lots of
revisions ... on each pair of frames" (2019). Placement uses the iPhone TrueDepth face scan and
collision detection between the 3D frame model and the face.**
- **Evidence:** Erin Collins: "making sure the frame images looked as photorealistic as possible,
  which meant getting 3D artists to digital render them and lots of revisions to get it pixel
  perfect on each pair of frames." (TechCrunch, February 4, 2019.) David Goldberg (Warby Parker),
  "Apr 2, 2019": "we wrote software that combines the scanned facial data of our test subjects, 3D
  models of our frames, and the placement algorithms" "At the core of the physical placement
  algorithm is a collision detection operation". "in the case of acetate glasses, we know wearers
  push the frames up until they rest against the bridge of their nose ... In the case of metal and
  mixed-material glasses, it's often collisions between the wearer's nose and the glasses' nose pads
  that determine the placement."
- **Source:** https://techcrunch.com/2019/02/04/warby-parker-dips-into-ar-with-the-launch-of-virtual-try-on
  (saved `work/pages/techcrunch.com/techcrunch-warby-parker-vto-2019.txt`) and
  https://medium.com/@davidhgoldberg/putting-virtual-glasses-on-a-real-face-warby-parkers-virtual-try-on-placement-algorithm-beb1e81c1d62
  (saved `work/pages/medium.com/medium-warby-parker-placement.txt`), both opened 2026-12-12 16:35.
- **Label:** SOURCE; COMPANY CLAIM. How the frame geometry itself was captured (CAD, scan):
  not found by me. JUDGEMENT: Warby Parker designs its own frames, so CAD may exist, but I found
  no page that says so.

### Bespoke Inc (assignee; patent on fitting stock frames). Kind: patent text, not a product page

**1.21 A Bespoke Inc patent gives the only numeric accuracy targets for a scanned frame that I
found: about ±0.5 mm overall and ±0.25 mm on nose-pad surfaces for accurate fitting; for rendering
only, "as poor as +/−1 mm or more". It says frame models come from "3D scanning each frame" and/or
"importing 3D CAD files".**
- **Evidence:** "Overall, an estimation of the dimensional accuracy requirement of a 3D scanned frame
  may be +/−0.5 mm, and points on the nosepad surface be +/−0.25 mm, if the use case is for accurate
  fitting. However, the dimensional accuracy required for rendering may be as poor as +/−1 mm or
  more, but it would be operationally simpler if the 3D model used for rendering were physically
  accurate, as the physical measurements could be taken from the rendering model." "a frame
  inventory may be produced by 3D scanning each frame in a frame inventory and/or importing 3D CAD
  files of frames." "A 3D model of eyewear may be created from a variety of methods such as 3D
  capture via scanning or photogrammetry, or through 3D computer aided drafting (CAD) or 3D
  modeling." "Image Based Rendering Techniques (IMBR) may yield a virtual try-on that appears
  acceptable, but may not be dimensionally accurate." "the rendering may need to only render
  acceptably on a face, and so interior-facing surfaces ... need not be of high-fidelity".
  Google Patents: "Current Assignee ... Bespoke Inc", "Priority date ... 2019-09-24".
- **Source:** https://patents.google.com/patent/US11366343B2/en, opened 2026-12-12 16:36; saved
  `work/pages/patents.google.com/gpatents-US11366343B2.txt`.
- **Label:** SOURCE (patent text). These are the patent writer's ESTIMATES ("may be"), not measured
  results, and not a standard. JUDGEMENT: they are a usable first target for "real size" (±0.5 mm).

### Vertebrae (USA; bought by Snap in 2021). Kind: GENERAL 3D/AR commerce PLATFORM

**1.22 Vertebrae delivered MOSCOT's web try-on "at accurate size and scale" (2021); how the frames
were digitized is not stated.**
- **Evidence:** "MOSCOT now offers 3D and AR enabled visualisations at accurate size and scale for
  several popular styles of glasses."
- **Source:** https://retailtechinnovationhub.com/home/2021/5/18/moscot-taps-vertebrae-3d-and-ar-tech-for-virtual-try-on-service,
  opened 2026-12-12 16:35; saved `work/pages/retailtechinnovationhub.com/rtih-moscot-vertebrae-2021.txt`.
- **Label:** SOURCE (trade news); COMPANY CLAIM.
- **SEARCH RESULT ONLY:** Snap acquired Vertebrae in July 2021 (many news results, e.g.
  retailtouchpoints.com "Snap Acquires Vertebrae to Enhance AR Capabilities"); not opened by me.

### Others checked briefly

**1.23 Cappasity's eyewear work found by me was a FACE scanner for PQ Eyewear (2016), not frame
digitization.**
- **Evidence:** "Visitors of PQ Eyewear booth in New York on October 13-14, had a chance to get
  scanned during 16 seconds to see their 3D model in a few moments ... and try glasses on right on
  spot."
- **Source:** https://cappasity.com/?p=2388, opened 2026-12-12 16:35; saved
  `work/pages/cappasity.com/cappasity-pq-eyewear.txt`.
- **Label:** SOURCE; COMPANY CLAIM.

**1.24 Amazon: its 2023 "Getting Started With 3D Content" guide mentions eyewear try-on but gives
no eyewear scale, triangle or texture rule.** The guide's text has "(available for shoes and
eyewear)" and no line with "scale", "meter", "triangle" or "texture".
- **Source:** https://m.media-amazon.com/images/G/01/imaging/3D/Getting%5FStarted%5FWith%5F3D%5FContent%5Fon%5FAmazon%5F-%5FSpring%5F2023%5FUS.pdf
  (a document, saved with its text in `work/pages/m.media-amazon.com/`), opened 2026-12-12 16:35.
- **Label:** SOURCE. Amazon's own eyewear technical requirements page (Seller Central): not
  opened (needs a seller login; I did not log in). SEARCH RESULT ONLY: a third-party glossary
  (amalytix.com) says eyewear models must face the Z direction and be centred on the bridge;
  not opened, not checked.

**1.25 Threedium, Avataar, Hapticmedia, Ditto, Meta: how they make eyewear 3D models: not found by
me.** One search each (Threedium, Avataar, Hapticmedia: no eyewear page found; Ditto: only a
Wikipedia summary and patents of other firms; Meta: not searched further, because search results
say Meta announced on August 27, 2024 that third-party Meta Spark tools would shut "effective
Tuesday, January 14, 2025" (SEARCH RESULT ONLY, spark.meta.com/blog/meta-spark-announcement/, not
opened)).
- **Label:** not found by me.

**1.26 Freelance 3D modellers (Fiverr, Dribbble) sell eyewear modelling with GLB/GLTF delivery.**
- **Label:** SEARCH RESULT ONLY (listing titles such as "I will do 3d product model ar product
  model glb try on model sunglasses product model"); not opened. No public accuracy claim seen.

**1.27 Summary of Topic 1 (JUDGEMENT).** Three ways exist in the market: (a) photos only (Jeeliz,
Camweara, Perfect Corp, Auglio "Semi 3D", Fittingbox Basic): seconds to minutes, cheap, no stated
mm accuracy, and Fittingbox itself excludes thin, rimless and sports frames; (b) a physical scanner
with calibrated cameras (Fittingbox StudioBox, ZEISS): weeks, EUR 22 to 250 per frame at
Fittingbox, plus human retouching; real size from a calibration target of known size; (c) the
maker's CAD files (Fittingbox Premium from CAD, GlamAR, Bespoke patent). The only mm numbers
found: Fittingbox "Sub-millimeter" (COMPANY CLAIM, no test shown) and Bespoke's patent estimate of
±0.5 mm (±0.25 mm on nose pads) needed for fitting. No public, independent test of a commercial
frame model's accuracy was found by me.

## Topic 2: eyewear measuring standards (boxing system, 52□18-140, ISO 8624, ISO 12870)

Sources here are the free preview ("sample") PDFs of the standards that iTeh Standards publishes,
which hold the real first pages of each standard. I saved each PDF and its extracted text under
`work/pages/cdn.standards.iteh.ai/`. Text extraction can garble symbols; where it did, I say so.

**2.1 ISO 8624:2020 (4th edition, current per its own foreword replacing the 2011 edition) defines
the "boxed lens system": each lens shape sits in a rectangle; the top tangent is common to both
lenses and taken as horizontal. Its footnote names the three key frame dimensions and says their
tolerances are in ISO 12870.**
- **Evidence:** "3.1.1 boxed lens system / system of measurement and definitions of spectacle frames
  based on rectangular boxes that circumscribe the lens shapes and that are used for the
  determination of the dimensions of the spectacle front and in which the upper tangent is both
  common to the right and left lens shapes and regarded as being horizontal". Footnote: "This
  clause contains the three most important dimensions for spectacle frames, horizontal boxed lens
  size, distance between lenses and overall length of side. Tolerances on these are specified in
  ISO 12870." Scope: "It is applicable to spectacle frames with fronts that are intended to be
  symmetrical." Foreword: "This fourth edition cancels and replaces the third edition (ISO
  8624:2011)" and adds "an informative annex (Annex A) ... to discuss measurement of 3-dimensional
  spectacle frames."
- **Source:** ISO 8624:2020 sample, https://cdn.standards.iteh.ai/samples/75385/59e6265d21874ffda836e446a9834774/ISO-8624-2020.pdf,
  opened 2026-12-12 16:37; saved `work/pages/cdn.standards.iteh.ai/iteh-ISO-8624-2020-sample.txt`.
- **Label:** SOURCE (standard text).

**2.2 ISO 8624:2020 definitions of the measures (exact words):**
- **a, horizontal boxed lens size:** "distance between the two vertical sides of the rectangular box
  that circumscribes the lens shape". Note: "For spectacle frames having a significant face form
  angle, the horizontal boxed lens size shall be measured in the respective plane of the lens
  shape."
- **b, vertical boxed lens size:** "distance between the two horizontal sides of the rectangular box
  that circumscribes the lens shape".
- **C, boxed centre:** "intersection of the horizontal centreline (3.2.1) and vertical centreline
  (3.2.2) of the rectangular box that circumscribes the lens shape".
- **c, boxed centre distance:** "horizontal distance between the boxed centres". Note: with a
  significant face form angle it "shall be measured between the vertical centrelines passing
  through the groove of the frame aperture."
- **d, distance between lenses:** "horizontal distance between the nasal vertical sides of the
  rectangular boxes that circumscribe the right and left lens shapes". (The 2011 edition adds:
  "Former users of the obsolete datum system should note that this is the datum measurement
  "minimum between lenses".")
- **l, overall length of side (the temple length):** "length from the intersection of the dowel
  screw's axis with the median plane of the joint to the end of the side and parallel to the
  centreline of it, the drop having been straightened". Note 2 (sides without a joint): "the side
  should be held open at (90 +0/−5)° to the front ... and the length measurement is from the end of
  the side to the back surface of the lug less 10 mm." (The angle's +0/−5 is my reading of
  garbled extracted text "( 90 5 0 − )°".) Figure 2 key: "l overall length of side (l = dimensions
  4 + 5)", where 4 is "length to bend" and 5 is "length of drop".
- **Horizontal centreline, rimless frames:** "For rimless and semi-rimless frames, the centre of the
  edge of an afocal lens mounted in the frame is to be regarded as equivalent."
- **Source:** same ISO 8624:2020 sample (2.1).
- **Label:** SOURCE (standard text).

**2.3 Bridge width is a different measure from "distance between lenses": in ISO 8624 it is taken
on a line 5 mm below the horizontal centreline.**
- **Evidence:** ISO 8624:2011 Annex A: "bridge width line / reference line for bridge measurements
  positioned 5 mm below the horizontal centreline". "bridge width / minimum distance between the
  rims measured along the bridge width line". "For spectacle frames with adjustable pads, bridge
  width applies to the rims, not the pads". "length to bend / length from the intersection of the
  dowel axis with the median plane of the joint to the intersection point of the axis of the tip
  and side, measured along the axis of the side". (The 2020 sample's Figure 5 still has "4 bridge
  width line", "5 bridge width", "6 bridge height"; its definition text is past the sample pages.)
- **Source:** ISO 8624:2011 sample, https://cdn.standards.iteh.ai/samples/52490/225524f7c26a4c3590e059954db2f356/ISO-8624-2011.pdf,
  opened 2026-12-12 16:37; saved `work/pages/cdn.standards.iteh.ai/iteh-ISO-8624-2011-sample.txt`.
- **Label:** SOURCE (standard text, 2011 edition).

**2.4 THE TOLERANCES. ISO 12870:2016 (4th edition), clause 4.4: horizontal boxed lens size ±0,5 mm;
distance between lenses ±0,5 mm; overall length of side ±2,0 mm; measured with a device accurate
to at least 0,1 mm, on the marked sizes of the unglazed frame.**
- **Evidence (exact words):** "4.4 Dimensional tolerances on nominal size / When measured with a
  linear measuring device that is accurate to at least 0,1 mm, the following tolerances shall apply
  to the marked dimensions of the unglazed spectacle frame using the boxed lens measurement method
  described in ISO 8624: / a) horizontal boxed lens size: ±0,5 mm; / b) distance between lenses:
  ±0,5 mm; / c) overall length of side: ±2,0 mm." How to measure the side: "it is recommended that
  the drop be physically straightened. Sinuosity in the intended vertical plane, or pronounced
  curvature in the intended horizontal plane in the part of the side before the earbend, should be
  ignored. The overall length of side should be taken as the length of the straight line between
  the dowel screw and the end of the side. Gentle bowing of the side to go round the width of the
  head should be straightened." And: "To simplify the edging of lenses for any single frame model,
  tighter tolerances in the lens aperture size from one frame to another of the same nominal size
  may be a matter of agreement between supplier and purchaser."
- **Source:** ISO 12870:2016 sample, https://cdn.standards.iteh.ai/samples/68526/05c23f79848e40bbb18b716fd2e38367/ISO-12870-2016.pdf,
  opened 2026-12-12 16:38; saved `work/pages/cdn.standards.iteh.ai/iteh-ISO-12870-2016-sample.txt`.
- **Label:** SOURCE (standard text).
- **Same numbers in the first edition, ISO 12870:1997, clause 4.4** ("a) horizontal boxed lens size:
  ± 0,5 mm; b) distance between lenses: ± 0,5 mm; c) bridge width: ± 0,5 mm; d) overall length of
  side: ± 2,0 mm."), measured "with a linear measuring device having an accuracy of better than 0,1
  mm". Source: https://cdn.standards.iteh.ai/samples/2368/4655dc8765fd49e09a78949c9c4891d2/ISO-12870-1997.pdf,
  saved `work/pages/cdn.standards.iteh.ai/iteh-ISO-12870-1997-sample.txt`. Label: SOURCE. Note: the
  1997 edition also had bridge width ±0,5 mm; the 2016 text has no bridge-width line.

**2.5 The current edition is ISO 12870:2024 (5th edition). I could NOT read its tolerance numbers.
Its draft keeps a clause "4.8 Dimensional tolerances on nominal size", and its list of main changes
does not name a change to the tolerance values; so the 2016 numbers probably still hold, but this
is not confirmed.**
- **Evidence:** ISO's page for the 2016 edition: "Withdrawn" "New version available: ISO
  12870:2024" (https://www.iso.org/standard/68526.html, saved
  `work/pages/www.iso.org/iso-12870-2016-page.txt`). The final draft (ISO/FDIS 12870, "Voting
  begins on: 2024-08-21", "Voting terminates on: 2024-10-16") lists "4.8 Dimensional tolerances on
  nominal size" and says "This fifth edition cancels and replaces the fourth edition (ISO
  12870:2016), which has been technically revised." Its "main changes" list names scope (clip-ons,
  prescription inserts, "frames made by additive manufacture"), terms, 4.2, "4.8.3 and 8.5", and
  "minor changes to 4.2.1, 6.1, 8.5.2.3, 8.6, 8.7 ..., Clause 9 and 10.3"; it does not mention the
  tolerance values. Table 1 footnote: "Horizontal boxed lens size is optional for rimless mounts."
  The sample stops before the text of 4.8.
- **Source:** https://cdn.standards.iteh.ai/samples/75916/a485fd107e914f769649f23352f2b72d/ISO-FDIS-12870.pdf,
  opened 2026-12-12 16:39; saved `work/pages/cdn.standards.iteh.ai/iteh-ISO-FDIS-12870-2024-sample.txt`.
- **Label:** SOURCE for the quoted words; "probably still hold" is JUDGEMENT. The ANSI preview of
  ISO 12870:2024 refused (Cloudflare "Just a moment...", saved as
  `work/pages/webstore.ansi.org/ansi-preview-ISO-12870-2024-REFUSED.html`).
- **Odd point (JUDGEMENT):** the change list mentions "4.8.3 ... the apparatus prevents rotational
  movements of the "fixed" side", which sounds like a test clause, not a tolerance clause; draft
  numbering may differ. Not resolved.

**2.6 The marking "52□18-140": 52 = horizontal lens size (eye size, A), 18 = bridge / distance
between lenses (DBL), 140 = temple (side) length, all in mm. The small square is a separator
used instead of a dash. The marking rules themselves are in ISO 12870 clause 9 (earlier ISO 9456),
which I could not read.**
- **Evidence:** All About Vision: "Eyeglass frame size is indicated by three numbers stamped on the
  inside of your glasses." "For example, let's say you see these three numbers on the inside of
  your frames: 54-20-140." "The first number – the eye size – is the horizontal width of the lens."
  "The second number – the bridge size – is the distance between the lenses." "Eyeglass temple size
  is measured from the hinge of the frame to the end tip of the temple." "Often, a small square
  (rather than a dash) will separate the eye size and the bridge size on the frame." "All three
  eyeglass and sunglass frame measurements are specified in millimeters (mm)." Lens.com: "52?18 140
  typically represents lens width 52 mm, bridge 18 mm, and temple length 140 mm" (the "?" is how
  the saved page shows a lost symbol).
- **Source:** https://www.allaboutvision.com/eyewear/eyeglasses/styles/glasses-frame-size/ (saved
  `work/pages/www.allaboutvision.com/allaboutvision-glasses-frame-size.txt`) and
  https://www.lens.com/what-is/the-boxing-system-frame-measurement/ (saved
  `work/pages/www.lens.com/lenscom-boxing-system.txt`), opened 2026-12-12 16:40.
- **Label:** SOURCE (consumer/optician education pages, not the standard). ISO 9456:1991 sample
  (https://cdn.standards.iteh.ai/samples/7474/6036684fc2c0485c8d4db5e9f8257cfa/SIST-EN-ISO-9456-2000.pdf,
  saved) shows only "Spectacle frames shall be marked with at least the information given in table
  1 and at the locations indicated"; table 1 is past the sample. ISO 12870 lists "9 Marking" in its
  contents (2016 and 2024 drafts) but the text is past the sample pages. So what the standard says
  about the "□" symbol: not read by me.

**2.7 Optician teaching terms: GCD / frame PD = distance between the geometric centres; "in theory"
A + DBL, but the real measure can differ. Overall temple length (OTL) runs from the middle of the
hinge screw hole to the temple end.**
- **Evidence:** "Distance Between Centers (DBC) - The horizontal distance between the geometric
  centers of the lenses. DBC is also know as the Geometric Center Distance (GCD), but more commonly
  referred to as the frame PD. In theory the DBC can be calculated by adding the "A" Measurement to
  the DBL as marked on the frame, however in practice the calculation may differ from the actual
  measurement." "Temple Length (OTL) - The running distance between the middle of the center barrel
  screw hole and the end of the temple." "Length to Bend (LTB) - The distance between the center of
  the barrel and the middle of the temple bend." "In 1962 the Optical Manufacturers Association
  adopted the boxing system". "Effective Diameter (ED) - Twice the distance from the geometric
  center of the lens furthest edge of the lens shape."
- **Source:** Laramy-K Optical Lab, "Boxing System of Eyeglass Frame Measurement" (Nov 29, 2023),
  https://www.laramyk.com/resources/education/dispensing/boxing-system/, opened 2026-12-12 16:40;
  saved `work/pages/www.laramyk.com/laramyk-boxing-system.txt`.
- **Label:** SOURCE (optical lab teaching page). Note: in ISO 8624 terms GCD is the "boxed centre
  distance c", and for a flat front c = a + d by the box geometry (JUDGEMENT; the standard's note on
  face form angle shows it is measured differently on wrapped fronts).

**2.8 ANSI Z80.5 (US frame standard) tolerances: not read by me.** Its text is sold; one teaching
article (eyecarebusiness.com, 2007) refused with HTTP 403 Cloudflare. SEARCH RESULT ONLY: the
ANSI store lists ANSI Z80.5 editions 2004 ("Historical") and 2010.

**2.9 What this means for a 3D frame model (JUDGEMENT).** A model built to "real size" can be
checked against the frame's own marking with the ISO meaning of each number: horizontal boxed lens
size a (box width of the lens shape, at the groove apex, in the plane of the lens shape), distance
between lenses d (between nasal box sides), and overall side length l (hinge-screw axis to tip,
drop straightened). But the marking itself is only good to ±0,5 mm (a, d) and ±2,0 mm (l) under
ISO 12870:2016, so a real frame may differ from its printed numbers by that much; a model checked
only against the marking cannot be shown better than these tolerances. A caliper measure of the
real frame (as Fittingbox asks, 1.11) is the stronger check.

## Topic 3: glTF 2.0 materials and units for eyewear

The extension texts were read from Khronos's own glTF repository through
raw.githubusercontent.com (github.com itself was not tried, per the known network quirk). Each is
saved as `work/pages/raw.githubusercontent.com/gltf-<EXTENSION>.txt`, opened 2026-12-12 16:42 to
16:48. Every one of the nine says "Status: Complete, Ratified by the Khronos Group".

**3.1 glTF's unit rule: metres. A glTF frame must be about 0.14 m wide, not 140.**
- **Evidence:** "3.4. Coordinate System and Units / glTF uses a right-handed coordinate system. glTF
  defines +Y as up, +Z as forward, and -X as right; the front of a glTF asset faces +Z." "The units
  for all linear distances are meters." "All angles are in radians." Also: "After applying the
  node's global transform, mesh vertex position values are meters."
- **Source:** glTF 2.0 Specification, https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html,
  opened 2026-12-12 16:47; saved `work/pages/registry.khronos.org/khronos-gltf-2.0-spec.txt`.
- **Label:** SOURCE (specification).
- **JUDGEMENT:** so a 52□18-140 frame is a = 0.052, d = 0.018, l = 0.140 in glTF units; ISO's ±0,5 mm
  is ±0.0005. Snap's Lens Studio uses 1 unit = 1 cm (1.14), so a model moved there is scaled ×100.

**3.2 KHR_materials_transmission: light passing through a THIN surface (no thickness, no bending
of the view behind it). The core glTF "alpha" is coverage (is the surface there or not), not glass.**
- **Evidence:** "transmissionFactor | number | The base percentage of light that is transmitted
  through the surface. | No, Default: 0.0". "transmissionTexture ... stored in the R channel. This
  will be multiplied by transmissionFactor." "This extension aims to address the simplest and most
  common use cases for optical transparency: infinitely-thin materials with no refraction,
  scattering, or dispersion." "Even a completely transparent, infinitely thin, glass material is
  still visible due to its reflection of light. However, a material using purely alpha as coverage
  is not visible at all when alpha = 0". Tint: "since this extension deals exclusively with
  infinitely thin surfaces, this absorption is constant and equal to 1.0 - baseColor." "Tinting is
  very useful for real-world materials like stained glass and tinted plastics." Blur: "the
  roughness of the surface directly causes the transmitted light to become blurred." Blend: "If
  alpha-as-coverage is not being used, the blend mode of the material should be set to "OPAQUE"
  even though it is transparent." "Recall that the default IOR from the base spec is 1.5."
- **Source:** `gltf-KHR_materials_transmission.txt` (raw.githubusercontent.com/KhronosGroup/glTF/main/extensions/2.0/Khronos/KHR_materials_transmission/README.md).
- **Label:** SOURCE (specification).

**3.3 KHR_materials_volume: makes the transmissive surface the boundary of a solid with thickness
(needed for thick acetate and real lens refraction); colour builds up with distance travelled.**
- **Evidence:** "A non-zero thickness switches from thin-walled to volumetric behavior. This requires
  a manifold/closed mesh. The properties of the medium are not texturable, it is assumed to be
  homogeneous." "thicknessFactor | number | The thickness of the volume beneath the surface. The
  value is given in the coordinate space of the mesh. If the value is 0 the material is
  thin-walled. Otherwise the material is a volume boundary. ... Range is [0, +inf). | No, default:
  0." "thicknessTexture | ... stored in the G channel. This will be multiplied by thicknessFactor.
  Range is [0, 1]." "attenuationDistance | number | Density of the medium given as the average
  distance that light travels in the medium before interacting with a particle. The value is given
  in world space. Range is (0, +inf). | No, default: +Infinity". "attenuationColor | number[3] |
  The color that white light turns into due to absorption when reaching the attenuation distance.
  | No, default: [1, 1, 1]". Example values in the spec: "thicknessFactor": 1.0,
  "attenuationDistance": 0.006, "attenuationColor": [0.5, 0.5, 0.5]. "Ray-tracers should ignore the
  thickness texture and use the actual, ray-traced distance instead. For this reason it is
  important that thickness factor and texture represent the actual thickness as accurate as
  possible." "If KHR_materials_ior is not available, the IOR is 1.5." "Absorption occurs while the
  light is traveling through the volume. Depending on the distance the light travels, more or less
  of it is absorbed, making the overall color of the object dependent on its shape."
- **Source:** `gltf-KHR_materials_volume.txt`.
- **Label:** SOURCE (specification).
- **JUDGEMENT:** thickness and attenuationDistance are in real units (mesh space / metres), so a
  correctly scaled frame is needed for tinted acetate to look right; a frame built at the wrong
  scale gets the wrong colour depth.

**3.4 KHR_materials_ior: one number, index of refraction, default 1.5.**
- **Evidence:** "ior | number | The index of refraction. | No, default: 1.5". "The dielectric BRDF
  of the metallic-roughness material in glTF uses a fixed value of 1.5 for the index of
  refraction. This is a good fit for many plastics and glass". "Typical values for the index of
  refraction range from 1 to 2." Table: "Water | 1.33", "Eyes | 1.38", "Window Glass | 1.52",
  "Sapphire | 1.76", "Diamond | 2.42". "dielectric_f0 = ((ior - 1)/(ior + 1))^2" and "for the
  default index of refraction ior = 1.5 this term evaluates to dielectric_f0 = 0.04." "If
  KHR_materials_volume is used in combination with KHR_materials_ior, the ior affects the
  refraction effect."
- **Source:** `gltf-KHR_materials_ior.txt`.
- **Label:** SOURCE (specification). Lens-material IORs (e.g. CR-39, polycarbonate) are not in this
  table; not looked up here.

**3.5 KHR_materials_clearcoat: a clear protective layer over the base material (e.g. lacquered or
varnished frame surfaces).**
- **Evidence:** "This extension defines a clear coating that can be layered on top of an existing
  glTF material definition. A clear coat is a common technique used in Physically-Based Rendering to
  represent a protective layer applied to a base material." "clearcoatFactor | number | The
  clearcoat layer intensity. | No, default: 0.0" "clearcoatRoughnessFactor | number | The clearcoat
  layer roughness. | No, default: 0.0" "clearcoatNormalTexture | ... The clearcoat normal map
  texture." "If clearcoatFactor (in the extension) is zero, the whole clearcoat layer is disabled."
- **Source:** `gltf-KHR_materials_clearcoat.txt`.
- **Label:** SOURCE (specification). "lacquered frame" is my example (JUDGEMENT).

**3.6 KHR_materials_iridescence: thin-film colours (like anti-reflective coatings or mirrored
sunglass lenses), set by film thickness in nanometres and film IOR.**
- **Evidence:** "Iridescence describes an effect where hue varies depending on the viewing angle and
  illumination angle: A thin-film of a semi-transparent layer results in inter-reflections and due
  to thin-film interference, certain wavelengths get absorbed or amplified." "iridescenceFactor |
  number | The iridescence intensity factor. | No, default: 0.0" "iridescenceIor | number | The
  index of refraction of the dielectric thin-film layer. | No, default: 1.3" "iridescenceThicknessMinimum
  | number | The minimum thickness of the thin-film layer given in nanometers. | No, default: 100.0"
  "iridescenceThicknessMaximum | ... | No, default: 400.0" "If the thickness texture is not present,
  it is implicitly sampled as 1.0 so the thin-film thickness is uniformly set to the
  iridescenceThicknessMaximum value." "With a thin-film thickness near half the wavelength of
  visible light (380 nm - 750 nm), the effect is most visible."
- **Source:** `gltf-KHR_materials_iridescence.txt`.
- **Label:** SOURCE (specification). "anti-reflective coating / mirrored lens" is my example
  (JUDGEMENT); Fittingbox names "coatings, iridescence and mirror effects" as lens effects it
  renders (1.4).

**3.7 KHR_materials_specular: strength and colour (F0) of the non-metal reflection.**
- **Evidence:** "specular allows users to configure the strength of the specular reflection in the
  dielectric BRDF. A value of zero disables the specular reflection, resulting in a pure diffuse
  material. The metal BRDF is not affected by the parameter." "specularColor changes the F0 color of
  the specular reflection in the dielectric BRDF". "specularFactor | number | The strength of the
  specular reflection. | No, default: 1.0" "specularColorFactor | number[3] | The F0 color of the
  specular reflection (linear RGB). | No, default: [1.0, 1.0, 1.0]" "specularTexture ... stored in
  the alpha (A) channel".
- **Source:** `gltf-KHR_materials_specular.txt`.
- **Label:** SOURCE (specification).

**3.8 KHR_materials_dispersion: colour splitting (chromatic aberration) through a clear volume;
needs KHR_materials_volume; stored as 20 / Abbe number. The spec's own table gives polycarbonate
(a common lens material) as Abbe 32, value 0.625.**
- **Evidence:** "Dependencies ... The KHR_materials_volume extension as this builds upon its
  volumetric effect." "dispersion enables configuring the strength of the angular separation of
  colors (chromatic aberration) transmitting through a relatively clear volume." "dispersion |
  number | The strength of the dispersion effect, specified as 20/Abbe number. | No, default: 0"
  "we store 20/V_d so that a value of 1.0 is equivalent to V_d=20, which is about the lowest Abbe
  number for normal materials." Table rows: "Rutile | 9.8 | 2.04", "Polycarbonate | 32 | 0.625",
  "Diamond | 55 | 0.36", "Water | 55 | 0.36", "Crown Glass | 59 | 0.33".
- **Source:** `gltf-KHR_materials_dispersion.txt`.
- **Label:** SOURCE (specification).

**3.9 KHR_materials_sheen: a velvet / cloth back-scatter layer. JUDGEMENT: little use for frames
(maybe flocked or fabric-covered parts).**
- **Evidence:** "A sheen layer is a common technique used in Physically-Based Rendering to represent
  cloth and fabric materials". "sheenColorFactor | array | The sheen color in linear space | No,
  default: [0.0, 0.0, 0.0]" "sheenRoughnessFactor | number | The sheen roughness. | No, default:
  0.0". "The sheen BRDF simulates the back-scattering of velvet-like materials."
- **Source:** `gltf-KHR_materials_sheen.txt`.
- **Label:** SOURCE (specification) + JUDGEMENT on use.

**3.10 KHR_texture_transform: offset, rotation and scale of texture coordinates (texture atlases,
tiling a pattern such as tortoiseshell).**
- **Evidence:** "this extension adds offset, rotation, and scale properties to textureInfo
  structures." "offset | array[2] | [0.0, 0.0] | The offset of the UV coordinate origin as a factor
  of the texture dimensions." "rotation | number | 0.0 | Rotate the UVs by this many radians
  counter-clockwise around the origin." "scale | array[2] | [1.0, 1.0] | The scale factor applied
  to the components of the UV coordinates." "texCoord | integer | | Overrides the textureInfo
  texCoord value if supplied". "This is equivalent to ... Three.js's Texture#offset and
  Texture#repeat."
- **Source:** `gltf-KHR_texture_transform.txt`.
- **Label:** SOURCE (specification); "tortoiseshell tiling" is my example (JUDGEMENT).

**3.11 Khronos 3D Commerce "Real-time Asset Creation Guidelines" v1.0.0 (October 20, 2020): build to
real-world scale; keep opaque and transparent parts as separate meshes and materials; web/AR
budget for one item: 3 MB file, 150,000 triangles (mobile) or 250,000 (desktop), 2K textures.**
- **Evidence:** "Make sure models are built to real world scale, so they can be used immediately
  without having any scaling issues." "Smaller objects like clothing or hand-held electronics can
  still be built in centimeters or inches to get the precision desired ... and only get converted
  to meter scale upon export. ... it is highly advisable to do tests with conversions". "A model
  should sit on the origin point (0,0,0) with real world sizing" "The opaque and transparent
  components need to be on separate meshes and have a separate material". "There is artifacting
  that can occur when a model has transparent components and is combined into one object." Table
  "3D Commerce Publishing Guidelines v1.0" ("These specifications are likely to change rapidly as
  new hardware is adopted more widely."): "Single-Item Mobile AR or 3D Web Catalogue View 3MB
  150,000 <20 (500) 2K"; "Single-Item Desktop 3D Web View 3MB 250,000 <100 (800) 2K"; "Banner Ad View
  500KB 30,000 <5 (100) 512" (columns: max file size, max triangle count, target (max) draw calls,
  max bitmap resolution). Reason: "Ideally, assets for e-commerce should be loaded and displayed to
  the user in less than 3 seconds. ... around 10Mb/s (1.25MB/s), which would mean that, to load
  within 3 seconds, an asset should not be larger than 3.75MB."
- **Source:** https://registry.khronos.org/3DCommerce/AssetCreation (registry page, saved
  `work/pages/registry.khronos.org/khronos-3dc-assetcreation-registry.txt`) and its PDF
  https://registry.khronos.org/3DCommerce/AssetCreation/specs/1.0/AssetCreationGuidelines.pdf
  (saved with its text as `work/pages/registry.khronos.org/khronos-3dc-AssetCreationGuidelines-1.0.txt`),
  opened 2026-12-12 16:47.
- **Label:** SOURCE (Khronos guideline; not eyewear-specific).
- **JUDGEMENT:** for a try-on that must start fast on cheap devices (project rule), 3 MB and
  150,000 triangles are upper limits, not targets; Khronos's own sunglasses (3.12) are 13,396
  triangles and 63 KB compressed.

**3.12 Khronos's "SunglassesKhronos" sample asset shows a reference eyewear glTF: real size (about
15 cm across), lenses with transmission + volume + ior + iridescence, hinge pivots for the temples,
one 1024 x 128 texture, 13,396 triangles, 371,212 bytes, 63,146 bytes after Draco + WebP.**
- **Evidence:** "Extensions Used / KHR_materials_transmission / KHR_materials_volume /
  KHR_materials_ior / KHR_materials_iridescence". "The asset was created to demonstrate a high
  quality asset for e-commerce use, and to provide instructions on how to create similar assets".
  "The official glTF Specification indicates models are to use a scale of 1 unit = 1 meter. The
  real sunglasses measure 14.5 cm across, so the glTF asset was createdat a similar size, about 15
  cm across." "the pivots of the metal temples have been set to the same location and orientation
  as the cylindrical hinges." Lens rules found by its author: "1. Transmission is disabled if a
  surface is metallic. 2. Transmission is disabled if the baseColorFactor is black." Lens values
  used: "baseColorFactor: 0.1", "metallicFactor: 0.0", "ior: 1.0", "iridescenceFactor: 1.0",
  "iridescenceIor: 2.0", "iridescenceThicknessMaximum: 300", "transmissionFactor: 1.0" ("ior ...
  setting it to 1.0 creates a stronger iridescence but also disables refraction, which is OK since
  the glass is very thin"). "This asset uses only one texture ... The image is 1024 x 128 pixels".
  "no decimation was required since the model uses only 13,396 triangles." "This compressed the
  glTF from 371,212 bytes down to 63,146 bytes, a 83% reduction in size." Made in "Autodesk 3ds
  Max" and "Chaos V-Ray", converted with "RapidPipeline". Its frame was modelled by hand
  ("subdivision surface modeling", "face-weighted normals") from "a pair of inexpensive sunglasses
  in the author's possession", with "key design elements ... altered". Licence: "© 2024, Darmstadt
  Graphics Group GmbH. Creative Commons Attribution 4.0 International".
- **Source:** https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/SunglassesKhronos/README.md,
  opened 2026-12-12 16:48; saved `work/pages/raw.githubusercontent.com/gltf-sample-SunglassesKhronos-readme.txt`.
- **Label:** SOURCE. JUDGEMENT: it is a hand-modelled reference, not a measured digital twin; its
  "about 15 cm" vs "14.5 cm" shows its size was not held to the mm.

**3.13 three.js r160 GLTFLoader reads transmission, volume, ior, clearcoat, iridescence, specular,
sheen and texture_transform, but NOT KHR_materials_dispersion. (Its docs page lists fewer than its
code does.)**
- **Evidence (code, r160):** the extension table in GLTFLoader.js has "KHR_MATERIALS_CLEARCOAT:
  'KHR_materials_clearcoat'", "KHR_MATERIALS_IOR", "KHR_MATERIALS_SHEEN", "KHR_MATERIALS_SPECULAR",
  "KHR_MATERIALS_TRANSMISSION", "KHR_MATERIALS_IRIDESCENCE", "KHR_MATERIALS_ANISOTROPY",
  "KHR_MATERIALS_UNLIT", "KHR_MATERIALS_VOLUME", "KHR_TEXTURE_BASISU", "KHR_TEXTURE_TRANSFORM",
  "KHR_MESH_QUANTIZATION", "KHR_MATERIALS_EMISSIVE_STRENGTH", "EXT_MATERIALS_BUMP",
  "EXT_TEXTURE_WEBP"; registered plugins include GLTFMaterialsSheenExtension,
  GLTFMaterialsVolumeExtension, GLTFMaterialsTransmissionExtension, GLTFMaterialsIridescenceExtension
  and others. The word "dispersion" appears 0 times in the r160 file. **Evidence (docs, r160):**
  "GLTFLoader supports the following glTF 2.0 extensions: KHR_draco_mesh_compression,
  KHR_materials_clearcoat, KHR_materials_ior, KHR_materials_specular, KHR_materials_transmission,
  KHR_materials_iridescence, KHR_materials_unlit, KHR_materials_volume, KHR_mesh_quantization,
  KHR_lights_punctual, KHR_texture_basisu, KHR_texture_transform, EXT_texture_webp,
  EXT_meshopt_compression, EXT_mesh_gpu_instancing" (sheen not listed in the docs, though the code
  has it).
- **Source:** https://raw.githubusercontent.com/mrdoob/three.js/r160/examples/jsm/loaders/GLTFLoader.js
  (saved `work/pages/raw.githubusercontent.com/threejs-r160-GLTFLoader-js.txt`) and
  https://raw.githubusercontent.com/mrdoob/three.js/r160/docs/examples/en/loaders/GLTFLoader.html
  (saved `work/pages/raw.githubusercontent.com/threejs-r160-GLTFLoader-docs.txt`), opened
  2026-12-12 16:49 to 16:50.
- **Label:** SOURCE (code and docs at tag r160). JUDGEMENT: "reads" means the loader maps the values
  onto three.js materials; how well three.js renders transmission/volume on a weak GPU is not
  shown here. Which later three.js release added dispersion: not checked by me.

## Not found / not read, and why

- **Justia list of Fittingbox patents** (https://patents.justia.com/assignee/fittingbox): HTTP 403,
  Cloudflare page "Just a moment..." (saved `work/pages/patents.justia.com/justia-fittingbox-patents.html`).
  Not retried. A Fittingbox patent on the two-photo AI method: not found by me.
- **Perfect Corp's own pages** (https://www.perfectcorp.com/business/news/online-service-eyewear):
  "SSL: WRONG_VERSION_NUMBER" with fetch_page.py and with WebFetch. Used a Vision Monday report
  instead (1.15). Which three photos, and real-size method: not found.
- **Business Wire** (Perfect Corp 2021 release): HTTP 403 "Access Denied". **Retail Dive** (same
  news): HTTP 403, no text.
- **ANSI webstore previews of ISO 12870:2024 and :2012**: Cloudflare "Just a moment..." page instead
  of the PDF (saved as `work/pages/webstore.ansi.org/*-REFUSED.html`).
- **ISO 12870:2024 (current) clause 4.8 tolerance numbers and clause 9 Marking text**: not in any
  free preview I could open; the standard is sold. The 2016 numbers are given instead (2.4), with
  the reason why they probably still apply (2.5, JUDGEMENT).
- **ISO 9456 table 1 (what must be marked on a frame)**: past the free sample pages.
- **ISO 8624:2020 Annex A (measuring 3D frames) and the 2020 bridge-width definition**: past the
  free sample pages (2011 bridge-width definition used, 2.3).
- **ANSI Z80.5 tolerances**: standard is sold; teaching article eyecarebusiness.com (2007) gave
  HTTP 403 Cloudflare.
- **Indian Standards (BIS) drafts** found by search (services.bis.gov.in/tmp/...pdf): HTTP 404.
- **opticianworks.com boxing-system lesson**: HTTP 404 (Laramy-K's copy of the same teaching used).
- **allaboutvision.com/eyeglasses/faq/eyeglass-frame-measurements.htm**: HTTP 404 (another
  All About Vision page used).
- **Amazon eyewear 3D technical requirements**: in Seller Central behind a login; not opened.
- **Snap eyewear-specific triangle/texture limits**: not found by me (general 100,000-triangle
  guidance found, 1.14).
- **Threedium, Avataar, Hapticmedia, Ditto, Hexa, Meta**: how they make eyewear 3D models: not found
  by me (one search each; Hexa: search results only say it lists eyewear and "1-7 days", not opened).
- **Warby Parker**: how its frame geometry is captured (CAD or scan): not found by me.
- **Any independent (non-vendor) test of a commercial digitized frame's accuracy in mm**: not found
  by me. Only Fittingbox's "Sub-millimeter" claim and Bespoke's patent estimate (±0.5 mm) exist in
  what I read.
- **Which three.js release after r160 added KHR_materials_dispersion**: not checked.
- **Lens material IOR values (CR-39, polycarbonate, high-index)**: not looked up (only the spec's
  own table: polycarbonate Abbe 32).

Status: FINISHED 16:52
