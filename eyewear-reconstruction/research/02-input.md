# Item 2. The input

Status: FINISHED 20:40:28 (written by the lead; decision from items 1, 3, 6 and the earlier work)

The owner's point 2: "Decide whether the product accepts: unworn glasses photographed on a surface;
unworn glasses supported upright; glasses worn by a person; or more than one ... For the initial
version, pick one. Record required views, framing, background, focus, and whether a scale reference
or one physical measurement is allowed. Stop when: one capture mode and its required photos are
specified." Plus addition A5: where the camera positions come from.

## 2.1 What decides it (evidence)

- **Who takes the photos.** The product's photos are of catalogue frames, taken before any try-on
  (D10: the builder is not live). They are not taken by shoppers wearing glasses. So the input is a
  frame in someone's hand or on a table, not a face (JUDGEMENT).
- **Open data (item 6):**
  - no open real data of worn frames with frame sizes;
  - the face datasets with glasses are non-commercial or academic only, with no sizes (06 N18);
  - no open real unworn multi-view set with scale (06 key question 2).

  So no mode can be judged on open real data. Computer-made pictures of the about 215 CC BY Objaverse
  eyewear models and of the real OmniObject3D scan can be made for ANY mode (06 D1, D2). The data
  does not pick the mode; the physics does.
- **Worn glasses:** the face and hair hide the temples, the pads and the nose side. The only
  sub-millimetre study used worn glasses but measured only the 2D lens contour, with a fixed 4-camera
  rig (01 A1). It cannot give a full 3D frame. Not chosen.
- **Unworn, lying flat:** the temples are folded or pressed on the surface. Their opening angle and
  their shape as worn cannot be seen, and the pantoscopic angle is lost (JUDGEMENT). Not chosen.
- **Unworn, standing upright:** temples open, the frame standing on its temple tips and the bottom of
  the rims, as on a face. The front, the bridge, the open temples, their opening angle and the
  pantoscopic angle are all in view from an orbit around it (JUDGEMENT). This is the pose of the
  turntable studios in Fittingbox's patent (r21 desk-a 1.6) and of r21's turntable test.
- **Camera positions (A5):** the frame has almost no texture (r21: feature points on 3 to 10% of a
  frame). r22's pose tool locked onto wrong places in 16 of 19 real photos. MEGANE put the frame on an
  "AR-checker board" and got the cameras from it (r21 desk-b C5). OpenCV 4.12 ChArUco on this PC found
  24 of 24 corners in item 6's self-test on a computer-made image (06 C).

## 2.2 Recommended capture mode: one mode for version 1

**Unworn frame, standing upright with temples open, on a flat ChArUco pattern, photographed by
hand-held camera (a phone) moving around it.** Worn and flat modes are left out of version 1
(postponed, not dropped).

**What the photos must show:**
- **Pattern:** a ChArUco board filling at least the area under and around the frame. Its real size
  comes from item 3's scale rule: a flat screen with a datasheet pixel pitch, or an ID-1 card lying
  flat on the board. The board's corners give each photo's camera (focal length, distortion,
  position). No separate calibration step.
- **Views (starting values, JUDGEMENT; the number is measured in development, not tuned on test
  frames):**
  - an orbit of 24 photos all round at about 20 degrees above the table;
  - an orbit of 12 photos at about 45 degrees;
  - 1 straight front view, 1 straight top view, 1 view from each side, 1 from behind;
    - 41 photos in all (24 + 12 + 1 + 1 + 2 + 1; first written "40", corrected after checker 04). MEGANE used about 70 (r21 desk-b C5); r21's turntable used 49.
- **Tilt:** in every photo the board is seen at least 20 degrees from face-on. In r22 the cards at 7 to
  10 degrees could not fix the focal length.
- **Framing:** the whole frame in the picture, filling at least half its width, and at least 25 board
  corners visible. With a 4,000 px wide phone photo and a 140 mm frame across half the picture, that
  is about 0.07 mm per pixel; a 2 mm rim is then about 28 pixels wide (arithmetic).
- **Background behind the frame:** plain, light and even, not the same colour as the frame.
- **Light:** soft room light, no sharp lamp reflections on the rims (r22: shine broke the dark line of
  the rims).
- **Focus:** the frame sharp in every photo. Blurred photos are dropped by a sharpness check.
- **Lenses:** clear demo lenses or none (item 1 scope).
- **Optional typed input:** the printed size (for example 52-18-140), used only as the cross-check of
  item 3. One physical measurement (for example a caliper front width) is allowed as an extra check,
  never required.

## 2.3 How this will be tested without the owner

- Computer-made captures in exactly this mode, from Objaverse CC BY eyewear and the OmniObject3D real
  scan, with a ChArUco board, camera noise, blur, light changes and lens distortion added. r21's own
  three.js renderer (`try-ON/scripts/frame3d/`) can draw them. These are computer-made pictures only:
  not proof for real photos (owner's rule).
- Real photos in this mode exist only when someone photographs a physical frame (item 7, the gap).
  The owner's 165 photos are of a different mode (hand-held frame, card, no board): usable only as a
  hard real case for segmentation.

## 2.4 Not answered here

- Whether 40 photos is too many for a shop to take: not measured (JUDGEMENT: a few minutes per frame
  with a phone; a turntable would make it faster, but it is hardware and not bought).
- Whether a frame stands steadily on a screen or a board: NOT TRIED.
