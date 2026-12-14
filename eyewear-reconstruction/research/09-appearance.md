# Item 9. Appearance: materials, colours, textures

Status: FINISHED 20:40:28 (written by the lead; one search, the rest from earlier evidence)

Added item (A8 in `docs/02-RESEARCH-PLAN.md`). Reason: the goal asks for "material properties such as
metal, plastic, transparency and reflectivity", "textures, colours and surface details" and a
"realistic visual appearance"; r21 found estimating them was the weakest part; D10 sets materials by
hand for try-on version 1.

## 9.1 Already known (not redone)

- glTF 2.0 has what frames need, and three.js r160 draws all of these (r21 S.4, desk-a 3.2 to 3.13):
  - metallic and roughness for metal and plastic;
  - transmission + volume + ior for lenses and clear plastic;
  - clearcoat for lacquered acetate;
  - iridescence for coated lenses.
- r21, computer-made pictures only (MEASURED):
  - colour taken from photos was close for black acetate and silver metal, and wrong for dark
    gun-metal (0.85 against 0.42);
  - lens tint came out too light from lit photos and closer from backlit ones;
  - clear lenses got a false grey tint;
  - no method rebuilt logos, patterns or iridescence;
  - "realistic" was not reached. The file format is not the limit; estimating the values is.
- r22 used hand-set materials (dark metal, clear lens, amber pads), drawn correctly in three.js.

## 9.2 Open methods for materials from photos (searched 2026-12-13 between the clock reads 20:35:47 and 20:39:25)

- The methods found by one search (Deschaintre 2019, Gao 2019, MaterialGAN, SurfaceNet, MatFusion)
  estimate a material's maps from photos of a near-planar sample. MaterialGAN states that it works
  "from one or a small number of photographs of a near-planar material sample" lit "by a single point
  source, collocated with the camera" (SEARCH RESULT ONLY, https://arxiv.org/pdf/2010.00114).
- JUDGEMENT: a frame is a thin, curved 3D object, not a flat sample, so these do not fit. Their
  licences and CPU support were not read (not needed after that).
- Item 6 did not search this (06 section F and the agent's hand-back). Not found by me: an open, CPU, company-licensed
  method made for thin 3D objects.

## 9.3 Recommended first representation and route

- **A few material classes, each a glTF material preset with fixed metallic and roughness ranges:**
  metal (polished or matte), opaque plastic (glossy acetate or matte), clear plastic, lens (clear demo
  lens). The class is chosen per part.
- **Class choice:**
  - Inside the first scope (opaque fronts), the only classes are metal and opaque plastic for the
    frame, and clear lens.
  - The choice uses the photos (JUDGEMENT, to be tested): a metal part shows sharp highlights that
    move between neighbouring views and keep the light's colour; a plastic part shows its own colour
    in the highlight.
  - Where the rule is unsure, the class is labelled INFERRED and LOW CONFIDENCE (item 8), so a person
    can set it by hand, as D10 already does.
- **Colour:** the median colour of each part's pixels over the views where it is seen, white-balanced
  with the white and black squares of the ChArUco board in the same photo. The board is a known white
  and black reference in every picture (JUDGEMENT; NOT TRIED). Highlights and shadows are left out by
  the brightness spread.
- **Textures (tortoiseshell, prints):** out of the first result. Later: a texture projected from the
  views onto the model's parts.
- **Labels:** every material value is an "appearance estimate"; a class name is never a verified
  material identity (owner's point 8; item 8).

## 9.4 How appearance is checked

- On held-out real photos of tier 2 (and on tier 1 renders for development):
  - the model is drawn with the photo's camera and the board's white balance;
  - per part, the colour difference CIEDE2000 between the drawn part and the photo's part pixels
    (highlights left out) is computed;
  - starting limit: at most 5 for 90% of parts. JUDGEMENT: a difference of a few units is about the
    smallest one a person sees easily; the exact number is NOT from a source read here.
- SSIM is never used alone (r21 lesson).
- **The owner's eye decides the look** (D9 target 9, D10): the real frame and the model side by side on
  the owner's camera. The number above only screens out clear failures before that.

## 9.5 Not answered here

- Whether the metal/plastic rule works: NOT TRIED.
- Whether board-based white balance is good enough: NOT TRIED.
- The CIEDE2000 limit's source: not read (JUDGEMENT value).
