# Item 8. What the output claims, and the hand-over to try-on

Status: FINISHED 20:10:09 (written by the lead; desk work). The part labels themselves come from item 4,
which may add parts to the "inferred" list below; the structure here does not depend on it.

The owner's point 8: "Separate measured geometry from inferred geometry. Record the photos and scale
source used, missing views, uncertainty, and any frame type the system could not reconstruct
reliably. Keep appearance estimates separate from verified material identity. Stop when: the model
and its accompanying report make those distinctions clear." Plus addition A7, the hand-over contract
with try-on (`docs/02-RESEARCH-PLAN.md`).

## 8.1 Already known (not redone)

- glTF 2.0: "glTF uses a right-handed coordinate system. glTF defines +Y as up, +Z as forward, and -X as
  right; the front of a glTF asset faces +Z." "The units for all linear distances are meters" (SOURCE,
  r21 desk-a 3.1, glTF 2.0 specification).
- r21 used the same axes for every model: +Y up, front facing +Z, arms toward -Z, +X = the wearer's
  left (r21 P.6).
- Khronos 3D Commerce: build at real-world scale; opaque and transparent parts as separate meshes and
  materials; at most 3 MB and 150,000 triangles for the mobile web (r21 desk-a 3.11).
- The try-on prototype today (MEASURED by reading `try-ON/scripts/proto/r23/page/app.js`, lines 337 to
  355) loads a frame GLB with three.js r160's glTF reader. It turns metres into its own millimetres
  (`k = 1000`) and places the frame by its bounding box: "centred left-right and up-down; its front at
  z = 0". The comment says "placement not judged". Its glasses origin on the face is "between the
  eyes, 5 mm in front of the nose bridge" (line 116).
- r21 and r22 labelled parts MEASURED, ASSUMED or "by a rule" in their reports, but not inside the
  files.

## 8.2 The hand-over contract with try-on (recommended)

Try-on needs nothing from this application except one GLB file per frame, built to this contract.

1. **Format:** glTF 2.0 binary (.glb), one file per frame, in metres, at most 3 MB and 150,000
   triangles (item 1).
2. **Axes and origin:** +Y up, the front faces +Z, the temples run toward -Z, +X is the wearer's left
   (r21's axes, which are glTF's). The ORIGIN is the frame's nose-rest point: the middle of the
   bridge, on the surface that rests on the nose. Try-on can then put the origin on the face's nose
   point instead of centring a bounding box, which is wrong for any frame with long temples or a high
   bridge (JUDGEMENT).
3. **Part names (separate meshes, so try-on and the materials can treat them apart):** `rim_L`,
   `rim_R`, `bridge`, `lens_L`, `lens_R`, `pad_L`, `pad_R` (or none, if moulded into the rim),
   `hinge_L`, `hinge_R`, `temple_L`, `temple_R`, `tip_L`, `tip_R`. Opaque and see-through parts are
   never in one mesh (Khronos).
4. **Anchor points, as empty glTF nodes, each with its label (8.3):**
   - `anchor_nose_L`, `anchor_nose_R`: where the pads or rim touch the nose;
   - `anchor_ear_L`, `anchor_ear_R`: where the temples rest on the ears (the start of the bend);
   - `hinge_axis_L`, `hinge_axis_R`: a point on each hinge axis, with the axis direction as the node's
     rotation, so try-on can fold or open a temple;
   - `optical_centre_L`, `optical_centre_R`: the boxed centres of the lens openings;
   - `front_plane`: a node whose -Z axis is the front's normal.

   MEASURED (8.5): three.js r160 reads an empty node as an `Object3D` with its name, position and
   rotation intact.
5. **Temples open** at the measured opening angle (item 1's dimension), as photographed.
6. **The metadata** sits in `asset.extras` and in each node's `extras`. MEASURED (8.5): three.js r160
   gives node extras as `userData` (together with the node's name) and keeps `asset.extras`. The same content is repeated in a side
   report, so nothing is lost if another tool drops it.

## 8.3 What the output claims (labels carried in the file and in the report)

**Per part and per anchor, one label:**
- MEASURED: seen in at least two photos with known cameras, and rebuilt from them.
- INFERRED: not seen enough. The value comes from a part model, symmetry or a rule. The extras say
  which rule.
- MISSING: not built. Try-on must not show such a frame as complete.

**Per dimension (item 1's list):** the value, its U95 (item 3.5), the label, and the reference it was
checked against if any (printed size, caliper), with the difference.

**For the whole file:**
- the photos used (file names and their SHA-256), the views that were missing against the required
  list (item 2);
- the scale source: "screen pattern <model>", "ID-1 card", "printed size", or "none: relative shape
  only";
- the camera model found (focal length, distortion) and its residual;
- the frame type found, and whether it is inside the first scope (item 1.5). Outside the scope, the
  file says "frame type not validated";
- a confidence class: RELIABLE / LOW CONFIDENCE / NOT RELIABLE, with the rule that set it. NOT
  RELIABLE whenever: a gate-1 dimension has a U95 over its limit, a part is MISSING, the scale is
  "none", or the printed-size cross-check flags a "size conflict" (item 3.5);
- the builder's version and the date and time.

**Appearance, kept apart from identity:** the material values (colour, metal-ness, roughness, how
see-through) are labelled "appearance estimate". A material NAME ("metal", "acetate") is given only as
a class with the evidence for it, never as a verified identity. The method comes from item 9.

## 8.4 The visual comparison output

- For every photo, a sheet: the photo; the model drawn with that photo's camera; the overlay (photo
  outline against model outline). The silhouette numbers from item 1 gate 4 are printed on it.
- The sheets go into the report, not into the GLB (file size).
- Held-out photos are marked as such.

## 8.5 Check of the contract in three.js r160 (MEASURED, 20:07:15)

- What was run: `scripts/08-handover/check_contract.mjs` (with `prepare.ps1`) builds a tiny GLB in
  memory: one triangle 0.030 m wide named `rim_L` with extras `{label: MEASURED}`; an empty node
  `anchor_nose_L` at (0.004, -0.006, -0.008) m, turned 90 degrees about Y, with extras
  `{label: INFERRED, rule: symmetry}`; and asset extras. It parses the GLB with the project's own copy
  of three.js r160 and its GLTFLoader (from `try-ON/scripts/frame3d/web/`), in Node 22.
- Result (`results/08-handover/check_contract.json`):
  - `three_revision` "160";
  - `rim_L` found as a mesh, width 0.03 m (metres kept), `userData` {label: MEASURED};
  - `anchor_nose_L` found, type `Object3D`, position [0.004, -0.006, -0.008], quaternion
    [0, 0.707107, 0, 0.707107], `userData` {label: INFERRED, rule: symmetry};
  - `asset.extras` {scale_source: ID-1 card, confidence: RELIABLE}.
- So all four parts of the contract that depend on the reader work. The scratch copy (`work/08-tmp`)
  was deleted.
- Not answered: whether try-on will use the anchors. That is a try-on design decision, outside this
  project; today it centres by bounding box.
