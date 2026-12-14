# Item 4. What the photos can show, part by part

Status: FINISHED 20:40:28 (written by the lead; desk work for item 2's capture mode)

The owner's point 4: "For each output feature ... mark it as: directly visible in the required views;
partly occluded and needing inference; or not recoverable from the specified photos ... Stop when:
every output part has an evidence label and the product has a rule for marking inferred or missing
geometry."

The capture mode is item 2's: an unworn frame standing upright with temples open, on a ChArUco board,
41 photos (corrected from 40, checker 04) from two orbits plus front, top, sides and back, clear lenses or none, first scope (full-rim,
opaque, rim at least 2 mm wide). Each label below is JUDGEMENT from geometry and from the earlier
evidence named; none is measured on real photos yet.

## 4.1 The parts

**Front outline (outer edge of the rims and bridge): VISIBLE.** Seen against the background in the
front view and the low orbit. Evidence: r21's backlit outlines got silhouette IoU 0.95 to 0.98, and r22's
card #12 check put 583 of 845 rim points within 1 mm (one real frame).

**Lens openings (inner edge of the rim): VISIBLE with no lenses; PARTLY with clear lenses.** Clear
lenses add reflections and refraction at the inner edge. r21: lit photos lost clear lenses, and r22's
opening finder leaked through shine gaps. The inner edge is seen in the front and back views.

**Rim face width (front, seen from the front): VISIBLE.** At about 0.07 mm per pixel, a 2 mm rim is
about 28 px wide (item 2).

**Rim depth (front to back) and front thickness: VISIBLE from the side views and the low orbit.**
r21's outline-only hull came out 2.4 to 2.6 mm too deep on the acetate front, because an outline cannot
see a hollow. So depth is MEASURED only where the edge is seen side-on; between those views it is
interpolated (INFERRED).

**Front curve (face form angle): VISIBLE** in the top view and the high orbit.

**Bridge: VISIBLE** from the front, top and back. Its underside (the nose side) is seen only from low
back views. PARTLY.

**Nose pads (separate pads on metal frames) or the pad area (moulded on plastic frames): PARTLY.**
They sit behind the rims and point down and inward. Only the back half of the orbit sees them, and at
20 degrees they are seen from above. r21: "nose pads never right (they sit behind the front, where 3
photos do not see them)". Pad shape: INFERRED from a standard pad model placed by its visible parts
(D10's rule). Pad position: MEASURED where at least two views see it, otherwise INFERRED.

**Hinges (outside shape): VISIBLE** from the sides and the orbits. **Hinge axis (the screw): NOT
RECOVERABLE** from photos (inside the hinge). INFERRED as the vertical axis through the hinge block's
centre, labelled.

**Temples (shape, length, bend, opening angle): VISIBLE.** Seen side-on and from above in the orbits;
their insides from the back views. r22 could not measure the temples because no photo showed a whole
temple next to a reference; the board fixes that here. Where a temple tip touches the board, its
underside is hidden (PARTLY, a few mm).

**Temple tips (ear end): VISIBLE**, except the underside where they touch the board (PARTLY).

**Lens groove (where the lens sits inside the rim): NOT RECOVERABLE with lenses in;** hidden by the
lens edge. With no lenses: PARTLY. It is a narrow channel on the rim's inside, seen only in close back
views. The printed lens width A is measured to the groove, so "A boxed" = "A visible" + 2 x the groove
depth. The groove depth is INFERRED from a standard value until a measured source exists. Item 1
reports A visible and A boxed apart for this reason.

**Lenses (shape, thickness, curve): outline VISIBLE** (it is the opening); **thickness and curve
PARTLY.** The edge is seen from the sides; the surface curve is seen only through reflections.
INFERRED as a parametric lens (Fittingbox's patent: "independent parametric modeling of the lenses",
r21 desk-a 1.6), with the edge from the opening and a standard curve and thickness, labelled.

**Inside of the hinge, springs, screws, the metal core inside plastic temples: NOT RECOVERABLE.** Not
built; no label needed, except that the output never claims them.

**Material identity (which plastic or metal): NOT RECOVERABLE as an identity** (the owner's point 4).
Only an appearance estimate (item 9) is given, labelled as such (item 8).

**Surface detail (logos, engraving, pattern colours): PARTLY.** Colour and print are visible. Raised
or engraved detail under about 0.2 mm is below what the views resolve reliably (JUDGEMENT). Out of the
first result (item 1.5).

## 4.2 The rule for marking (carried in the file, item 8)

- **MEASURED:** the surface point or dimension is seen in at least 2 photos whose camera rays meet at
  an angle of at least 10 degrees (JUDGEMENT starting value), and its U95 is inside item 1's limit.
- **INFERRED:** anything else that is built, from a part model, symmetry (a left part mirrored from the
  right) or a standard value. The file names the rule used.
- **MISSING:** a checklist part (item 1 gate 3) that could not be built. Any MISSING part makes the
  file NOT RELIABLE (item 8).
- Gate 1 dimensions (A, B, d, c, front width) that come out INFERRED make the file LOW CONFIDENCE
  at best, because they are the size the shopper relies on.
