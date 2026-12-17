// BUILDER + FACTORY (research/23-glb.md 8). FrameModelBuilder assembles one model in physical order
// (front -> lenses -> hinges -> temples; hinge before temple, mistake 39). PartFactory maps a part to its strategy.
// Sizes come ONLY from the ledger record (final-29.json); what the ledger lacks comes from render-choices.json and is
// labelled RENDER CHOICE. Every mesh carries its labels in userData (exported as glTF "extras").
import { adaptGeometry, uvToMm } from './ledger_adapter.mjs';
import { planFold } from './fold_planner.mjs';
import { frontExtrude, lensPlate, hingeBlock, templeSweep, templeSweepProfile, pointAt, armBox, dotMark, starMark, padEllipsoid, printPanel } from './part_strategies.mjs';

export const PartFactory = { front: frontExtrude, lens: lensPlate, hinge: hingeBlock, temple: templeSweep, templeProfile: templeSweepProfile,
  housing: armBox, dot: dotMark, star: starMark, pad: padEllipsoid, print: printPanel };

// Word rules on the ledger's own words (counted by show_fields.py before writing them; mistake 45 n)
const HOUSING = [[/long metal (hinge )?housing/i, 'long'], [/hinge barrel|hinge plate|hinge piece|^(gold|silver) hinge/i, 'short']];
const MARK = /^(\d+)\s+.*?\b(dot|star)s?\b/i;

const lab = (name, v) => ({ size: name, value: v?.value ?? v, label: v?.source ?? 'RENDER CHOICE (render-choices.json)' });

export class FrameModelBuilder {
  constructor(THREE, record, choices) {
    this.THREE = THREE; this.r = record; this.p = record.parts; this.c = choices;
    this.group = new THREE.Group(); this.group.name = `frame_${record.identity.product_id}`;
    this.report = { identity: record.identity, parts: {}, render_choices_used: [] };
    this.mats = this.#materials();
  }

  #material(spec, kind) {
    const T = this.THREE;
    if (kind === 'lens') {
      return new T.MeshPhysicalMaterial({ color: new T.Color().setRGB(...spec.base_colour), transmission: spec.transmission,
        roughness: spec.roughness, ior: spec.ior, metalness: 0, transparent: true, name: 'lens' });
    }
    return new T.MeshStandardMaterial({ color: new T.Color().setRGB(...spec.base_colour), metalness: spec.metallic,
      roughness: spec.roughness, name: kind });
  }

  #materials() {
    const rnd = this.p.look.render;
    const hingeMetal = (rnd.metal_parts || []).find((m) => /hinge/i.test(m.part));   // data keyword, not a name list
    return { front: this.#material(rnd.front, 'front'), temple: this.#material(rnd.temples, 'temple'),
             hinge: hingeMetal ? this.#material(hingeMetal, 'hinge_metal') : this.#material(rnd.front, 'hinge_as_front'),
             lens: this.#material(rnd.lens, 'lens'), hingeSource: hingeMetal ? hingeMetal.part : 'no hinge metal observed: front material' };
  }

  #add(name, geo, mat, labels) {
    const mesh = new this.THREE.Mesh(adaptGeometry(geo), mat);
    mesh.name = name; mesh.userData = { labels, look: this.p.look.render.label };
    this.group.add(mesh); this.report.parts[name] = labels;
    return mesh;
  }

  #openings() {
    const f = this.p.front, l = this.p.lens;
    const A = l.lens_width.value, B = l.lens_height.value;
    const ih = f.checks['12_groove_inset_horizontal'].value_mm_per_side, iv = f.checks['12b_groove_inset_vertical'].value_mm_per_side;
    return { A, B, ih, iv, w: A - 2 * ih, h: B - 2 * iv };
  }

  addFront() {
    const f = this.p.front, l = this.p.lens, o = this.#openings();
    const holes = ['right', 'left'].map((s) => uvToMm(l.lens_shape[`${s}_lens_outline_uv`].value, f.lens_centres_mm[s], o.w, o.h));
    this.openingsMm = holes;
    const geo = PartFactory.front(this.THREE, f.outer_outline_mm.value, holes, f.depth.value);
    this.#add('front', geo, this.mats.front, [lab('outer outline', f.outer_outline_mm), lab('front depth', f.depth),
      lab('front curve and tilt', f.front_curve_and_tilt),
      { size: 'lens openings', value: [+o.w.toFixed(2), +o.h.toFixed(2)], label: 'LENS ANCHOR: lens outline uv x (A - 2 x inset, B - 2 x inset), front checks 12 / 12b' }]);
    return this;
  }

  addLenses() {
    const f = this.p.front, l = this.p.lens, o = this.#openings();
    const t = l.lens_glass.thickness; this.report.render_choices_used.push('lens_position');
    for (const s of ['right', 'left']) {
      const pts = uvToMm(l.lens_shape[`${s}_lens_outline_uv`].value, f.lens_centres_mm[s], o.A, o.B);
      this.#add(`lens_${s}`, PartFactory.lens(this.THREE, pts, t.value, f.depth.value / 2), this.mats.lens,
        [lab('lens width', l.lens_width), lab('lens height', l.lens_height), lab('lens thickness', t),
         { size: 'lens depth position', value: 'middle of the front depth', label: 'RENDER CHOICE (render-choices.json)' },
         { size: 'lens look', value: 'clear', label: this.p.look.render.lens.label }]);
    }
    return this;
  }

  addHinges() {
    const h = this.p.hinge, size = this.c.hinge_block_mm; this.report.render_choices_used.push('hinge_block_mm');
    for (const s of ['right', 'left']) {
      const piv = [h[s].pivot_x.value, h[s].pivot_y.value, h[s].pivot_z.value];
      this.#add(`hinge_${s}`, PartFactory.hinge(this.THREE, piv, size), this.mats.hinge,
        [lab('pivot x', h[s].pivot_x), lab('pivot y', h[s].pivot_y), lab('pivot z', h[s].pivot_z),
         { size: 'hinge block', value: [size.width_x, size.height_y, size.depth_z], label: 'RENDER CHOICE (render-choices.json)' },
         { size: 'hinge material', value: this.mats.hingeSource, label: 'look part (BY EYE metal parts)' }]);
    }
    return this;
  }

  addTemples(profiles, fits) {
    const t = this.p.temple, tip = this.p.tip;
    const height = tip.single_arm_height;
    const thick = typeof tip.right.side_to_side_thickness.value === 'number'
      ? tip.right.side_to_side_thickness
      : { value: this.c.temple_thickness_when_not_measurable_mm.value, source: 'RENDER CHOICE (render-choices.json; tip part: NOT MEASURABLE)' };
    if (typeof tip.right.side_to_side_thickness.value !== 'number') this.report.render_choices_used.push('temple_thickness_when_not_measurable_mm');
    // side profile from the side photo (arm_profile.py), 2026-12-17: used only when the trace was accepted
    const prof = (profiles || {})[this.r.identity.product_id];
    const useProf = prof && prof.status === 'traced';
    this.prof = prof;                                        // read by #skeleton for every later arm reader
    this.fit = (fits || {})[this.r.identity.product_id];    // folded-photo fit (fold-photo-fit.json), 2026-12-17
    this.report.arm_profile = useProf ? `side photo shape (${prof.picture})` : `straight (no accepted side trace: ${prof ? prof.status : 'not run'})`;
    if (!useProf) this.report.render_choices_used.push('temple_end_cap');
    for (const s of ['right', 'left']) {
      const sk = this.#skeleton(s);
      (this.report.arm_skeleton ||= {})[s] = { l1_mm: +sk.l1.toFixed(2), drop_deg: +sk.drop.toFixed(2), from_photo: sk.from_photo, label: sk.label, line: sk.line };
      const geo = useProf ? this.#profiledArm(s, prof, height.value, thick.value)
                          : PartFactory.temple(this.THREE, sk.line, height.value, thick.value);
      const labels = [{ size: 'centre line (root -> bend -> tip end)', value: sk.line, label: sk.label },
        { size: 'length to bend, drop angle', value: [+sk.l1.toFixed(2), +sk.drop.toFixed(2)], label: sk.label },
        lab('temple length', t.temple_length_L), lab('arm height (single arm)', height),
        lab('arm thickness', thick), lab('spread', t[s].spread_outward), lab('side tilt', t[s].side_tilt)];
      labels.push(useProf
        ? { size: 'arm side shape (top / bottom edge along the arm, tip rounding)', value: `${prof.stations.length} stations`,
            label: `${prof.label}; ${prof.picture}; ${s === 'right' ? 'ASSUMED same as the near arm (mirror)' : 'near arm'}` }
        : { size: 'end cap', value: 'flat', label: 'RENDER CHOICE (render-choices.json; tip end shape NOT MEASURABLE)' });
      this.#add(`temple_${s}`, geo, this.mats.temple, labels);
    }
    return this;
  }

  /** profiled arm: the photo's ratios placed on the model's own arm line (front face -> bend -> tip end, part 4) and
   *  scaled by the model's arm height (part 5); segment by segment, so the photo's bend sits on the model's bend */
  #profiledArm(s, prof, H, thick) {
    const T = this.THREE, sk = this.#skeleton(s);
    const R = new T.Vector3(...sk.root), B = new T.Vector3(...sk.bend), E = new T.Vector3(...sk.end);
    const F = new T.Vector3(R.x, R.y, 0);                             // front face at the root's x, y
    const seg = [[F, B, prof.stations.filter((q) => q.segment === 0)], [B, E, prof.stations.filter((q) => q.segment === 1)]];
    const fRoot = R.distanceTo(F) / F.distanceTo(B);
    const interp = (st, f, key) => {                                  // linear in the fraction
      for (let i = 1; i < st.length; i++) if (f <= st[i].fraction) {
        const a = st[i - 1], b = st[i], w = (f - a.fraction) / (b.fraction - a.fraction || 1); return a[key] + w * (b[key] - a[key]);
      }
      return st[st.length - 1][key];
    };
    const pts = [], ups = [], downs = [], floor = 0.05 * H;
    seg.forEach(([A0, A1, st], k) => {
      const fs = k === 0 ? [fRoot, ...st.map((q) => q.fraction).filter((f) => f > fRoot)] : st.map((q) => q.fraction).filter((f) => f > 0);
      for (const f of fs) {
        const p = A0.clone().lerp(A1, f); pts.push([p.x, p.y, p.z]);
        ups.push(Math.max(floor, interp(st, f, 'up') * H)); downs.push(Math.max(floor, interp(st, f, 'down') * H));
      }
    });
    // written to the build report: the test B09 compares these with the GLB's own corner points and with the profile
    (this.report.arm_profile_mm ||= {})[s] = { arm_height_H: H, stations: pts.length,
      heights: ups.map((u, i) => +(u + downs[i]).toFixed(4)), fractions_seg0_from: +fRoot.toFixed(4) };
    return PartFactory.templeProfile(T, pts, ups, downs, thick);
  }

  /** the arm SKELETON (root -> bend -> tip end, ledger mm) read by EVERY arm reader: the arm itself, the hinge housing,
   *  the marks, the print, the logo (2026-12-17, owner's "yes do it" after 23-glb.md 16). Part 4's record by default;
   *  from the frame's own side-photo trace (arm_profile.py "skeleton") when that trace was accepted: bend at the photo's
   *  share of the front-face -> tip path (front face at z 0, so the path is root z + seller L), drop at the photo's
   *  angle; same root and same seller length L. */
  #skeleton(s) {
    const ts = this.p.temple[s], sk = this.prof && this.prof.status === 'traced' ? this.prof.skeleton : null;
    if (!sk) return { root: ts.root.value, bend: ts.bend_point.value, end: ts.end_point.value, line: ts.centre_line.value,
                      l1: ts.length_to_bend_l1.value, drop: ts.tip_angle.value, from_photo: false, label: ts.centre_line.source };
    const [x, y, z] = ts.root.value, L = this.p.temple.temple_length_L.value;
    // l1: FITTED on the folded photo when fold-photo-fit.json has it (flat view), else the side-photo estimate
    const fit = this.fit && this.fit.arm_length_to_bend_l1_mm;
    const l1 = typeof fit === 'number' ? fit : sk.bend_fraction_of_path * (z + L) - z, l2 = L - l1, a = sk.drop_deg * Math.PI / 180;
    const B = [x, y, z + l1], E = [x, y - l2 * Math.sin(a), z + l1 + l2 * Math.cos(a)], line = [];
    for (let d = 0; d < l1; d += 5) line.push([x, y, z + d]);
    line.push(B);
    for (let d = 5; d < l2; d += 5) line.push([x, y - d * Math.sin(a), z + l1 + d * Math.cos(a)]);
    line.push(E);
    return { root: ts.root.value, bend: B, end: E, line, l1, drop: sk.drop_deg, from_photo: true,
             label: `${typeof fit === 'number' ? `length to bend FITTED on the folded photo (fold-photo-fit.json; regression-guarded by the look check, not validated by it); drop angle ${sk.label}` : sk.label}; root and seller length L from parts 3 / 4; replaces part 4's population GUESS (l1 ${ts.length_to_bend_l1.value}, ${ts.tip_angle.value} deg) in the model only` };
  }

  /** arm geometry of one side: pivot x, thickness, which way the inner / outer faces look */
  #arm(s) {
    const t = this.p.tip.right.side_to_side_thickness;
    const thick = typeof t.value === 'number' ? t.value : this.c.temple_thickness_when_not_measurable_mm.value;
    const px = this.p.hinge[s].pivot_x.value, inward = px < 0 ? 1 : -1;      // inner face looks toward x = 0
    return { line: this.#skeleton(s).line, thick, px, inward,
             innerX: px + inward * thick / 2, outerX: px - inward * thick / 2 };
  }

  #metal(word) {
    const m = (this.presets || {})[/gold/i.test(word) ? 'gold' : 'silver'];
    return new this.THREE.MeshStandardMaterial({ color: new this.THREE.Color().setRGB(...m.base_colour), metalness: 1, roughness: m.roughness, name: `metal_${/gold/i.test(word) ? 'gold' : 'silver'}` });
  }

  addHingeHousings() {
    const hw = this.p.details.hinge_hardware_seen.value, C = this.c.hinge_housing_mm;
    const kind = (HOUSING.find(([re]) => re.test(hw)) || [null, null])[1];
    this.report.hinge_housing = kind ? `${kind} (part 9 words: ${hw})` : `not drawn (part 9 words: ${hw})`;
    if (!kind) return this;
    this.report.render_choices_used.push('hinge_housing_mm');
    const [dx, dy, dz] = C[kind];
    for (const s of ['right', 'left']) {
      const a = this.#arm(s), m = pointAt(this.THREE, a.line, C.start_behind_pivot + dz / 2);
      const c = new this.THREE.Vector3(a.innerX + a.inward * dx / 2, m.p.y, m.p.z);
      this.#add(`hinge_housing_${s}`, PartFactory.housing(this.THREE, c, [dx, dy, dz]), this.mats.hinge,
        [{ size: 'hinge housing (inner side)', value: kind, label: `BY EYE (part 9 hinge words: '${hw}')` },
         { size: 'housing size', value: [dx, dy, dz], label: 'RENDER CHOICE (render-choices.json)' }]);
    }
    return this;
  }

  addArmMarks(presets) {
    this.presets = presets;
    const v = this.p.details.arm_outer_decoration.value, C = this.c.arm_marks_mm, m = MARK.exec(v);
    this.report.arm_marks = m ? `drawn: ${v}` : (/^inspected, none seen|^not inspected/.test(v) ? 'none' : `NOT DRAWN (pending): ${v}`);
    if (!m) return this;
    this.report.render_choices_used.push('arm_marks_mm');
    const n = Number(m[1]), shape = m[2].toLowerCase(), mat = this.#metal(v);
    for (const s of ['right', 'left']) {
      const a = this.#arm(s);
      for (let k = 0; k < n; k++) {
        const q = pointAt(this.THREE, a.line, C.first_behind_arm_start + k * C.spacing);
        const c = new this.THREE.Vector3(a.outerX, q.p.y, q.p.z);
        const geo = shape === 'star' ? PartFactory.star(this.THREE, c, C.star_diameter, C.relief, -a.inward)
                                     : PartFactory.dot(this.THREE, c, C.dot_diameter, C.relief, -a.inward);
        this.#add(`arm_mark_${s}_${k + 1}`, geo, mat,
          [{ size: 'arm mark', value: v, label: `BY EYE (part 9 arm_outer_decoration; ${this.p.details.arm_outer_decoration.source})` },
           { size: 'mark position and size', value: [C.first_behind_arm_start + k * C.spacing, shape === 'star' ? C.star_diameter : C.dot_diameter], label: 'RENDER CHOICE (render-choices.json)' },
           { size: 'other arm', value: 'mirrored', label: 'ASSUMED symmetric (seen on the near arm only)' }]);
      }
    }
    return this;
  }

  addNosePads() {
    const type = this.p.nose.pad_type.value, C = this.c.nose_pads_mm;
    this.report.nose_pads = /moulded/i.test(type) ? 'drawn (moulded)' : `not drawn (pad type: ${type})`;
    if (!/moulded/i.test(type)) return this;
    this.report.render_choices_used.push('nose_pads_mm');
    // moulded = one piece with the front: the front's own material (2026-12-17, owner's second review; part 6 record)
    const T = this.THREE, mat = this.mats.front;
    const [ax, ay, az] = C.half_axes, depth = this.p.front.depth.value;
    this.openingsMm.forEach((o, i) => {
      const s = i === 0 ? 'right' : 'left', ys = o.map((q) => q[1]);
      const yt = Math.min(...ys) + C.at_opening_height_fraction * (Math.max(...ys) - Math.min(...ys));
      const near = o.filter((q) => Math.abs(q[1] - yt) < 4);
      const edge = near.reduce((b, q) => ((s === 'right' ? q[0] > b[0] : q[0] < b[0]) ? q : b), near[0]);
      const c = new T.Vector3(edge[0], yt, depth + C.behind_front_face);
      this.#add(`nose_pad_${s}`, PartFactory.pad(T, c, [ax, ay, az]), mat,
        [{ size: 'pad type', value: type, label: this.p.nose.pad_type.source },
         { size: 'pad material', value: 'front material', label: 'part 6 pad type (moulded = one piece with the front)' },
         { size: 'pad place and size', value: [C.at_opening_height_fraction, C.half_axes, C.behind_front_face], label: 'RENDER CHOICE (render-choices.json; part 6: size, angle, setback NOT MEASURABLE)' }]);
    });
    return this;
  }

  addPrint(prints) {
    const pr = (prints || {})[this.r.identity.product_id], C = this.c.temple_print;
    this.report.print = pr ? `panel for '${pr.text}' (image embedded after the build)` : 'none (no readable print)';
    if (!pr) return this;
    this.report.render_choices_used.push('temple_print');
    const side = C.arm;                                 // render choice with its reason (render-choices.json)
    const a = this.#arm(side), h = C.cap_height_mm * pr.height_px / (0.72 * 64), w = h * pr.width_px / pr.height_px;
    const q = pointAt(this.THREE, a.line, C.start_behind_arm_start + w / 2);
    const c = new this.THREE.Vector3(a.innerX + a.inward * 0.05, q.p.y, q.p.z);
    const mat = new this.THREE.MeshStandardMaterial({ color: 0xffffff, transparent: true, roughness: 0.6, name: 'print' });
    this.#add(`print_${side}`, PartFactory.print(this.THREE, c, w, h, a.inward), mat,
      [{ size: 'print text', value: pr.text, label: this.p.details.temple_print.source },
       { size: 'print size and place', value: [+w.toFixed(1), +h.toFixed(1), C.start_behind_arm_start], label: 'RENDER CHOICE (render-choices.json)' },
       { size: 'print arm', value: `${side} inner side`, label: 'RENDER CHOICE with reason (render-choices.json temple_print note: side photo not mirrored; folded-arm front-top view)' }]);
    return this;
  }

  /** brand word on the inner arm (2026-12-17, owner's closed-arm comparison: "EYEBUYDIRECT CE" was missing). Only where
   *  part 9 recorded plain words (make_prints.py writes logos.json); side from the data; same cap height and same start
   *  behind the arm start as the model print (shop photo pl5143_3: both prints start about 20 mm from their hinge). */
  addLogo(logos) {
    const lg = (logos || {})[this.r.identity.product_id], C = this.c.temple_print;
    this.report.logo = lg ? `panel for '${lg.text}' on the ${lg.side} inner arm (image embedded after the build)` : 'none (no brand recorded as plain words)';
    if (!lg) return this;
    const a = this.#arm(lg.side), h = C.cap_height_mm * lg.height_px / (0.72 * 64), w = h * lg.width_px / lg.height_px;
    const q = pointAt(this.THREE, a.line, C.start_behind_arm_start + w / 2);
    const c = new this.THREE.Vector3(a.innerX + a.inward * 0.05, q.p.y, q.p.z);
    const mat = new this.THREE.MeshStandardMaterial({ color: 0xffffff, transparent: true, roughness: 0.6, name: 'logo' });
    this.#add(`logo_${lg.side}`, PartFactory.print(this.THREE, c, w, h, a.inward), mat,
      [{ size: 'brand word and marks', value: lg.text, label: `BY EYE (${lg.source})` },
       { size: 'size and place', value: [+w.toFixed(1), +h.toFixed(1), C.start_behind_arm_start], label: 'RENDER CHOICE (render-choices.json temple_print: same cap height and start as the model print)' },
       { size: 'font', value: 'Pillow default', label: 'RENDER CHOICE (the shop font is not known; the text is as recorded)' }]);
    return this;
  }

  /** closed (folded) arms, 2026-12-17 (owner: "add one more thing to close the specs"): the angle of each arm is planned
   *  so that nothing passes through anything (fold_planner.mjs); the model file stays OPEN, the plan is stored in the
   *  frame's extras and the viewer turns the listed parts about the axis. */
  addFold() {
    const C = this.c.fold, T = this.THREE, depth = this.p.front.depth.value;
    this.report.render_choices_used.push('fold');
    const mm = (name) => {                                   // vertex list (model mm) of one mesh
      const m = this.group.children.find((o) => o.name === name); if (!m) return [];
      const p = m.geometry.attributes.position, out = [];
      for (let i = 0; i < p.count; i++) out.push([p.getX(i) * 1000, p.getY(i) * 1000, p.getZ(i) * 1000]);
      return out;
    };
    const box = (pts) => ({ lo: [0, 1, 2].map((k) => Math.min(...pts.map((q) => q[k]))), hi: [0, 1, 2].map((k) => Math.max(...pts.map((q) => q[k]))) });
    const arms = {}, parts = {};
    for (const s of ['right', 'left']) {
      const t = mm(`temple_${s}`), corners = [];
      for (let i = 0; i < t.length; i += 4) corners.push(t.slice(i, i + 4));
      const names = this.group.children.map((o) => o.name).filter((n) => n === `temple_${s}` || n === `hinge_housing_${s}` || n === `print_${s}` || n === `logo_${s}` || n.startsWith(`arm_mark_${s}_`));
      parts[s] = names;
      arms[s] = { corners, housing: mm(`hinge_housing_${s}`),
        attached: names.filter((n) => n.startsWith('arm_mark_') || n.startsWith('print_') || n.startsWith('logo_')).flatMap(mm),
        axis: [this.#arm(s).innerX, -this.p.hinge[s].pivot_z.value], sign: s === 'right' ? -1 : 1 };
    }
    const pads = ['right', 'left'].map((s) => mm(`nose_pad_${s}`)).filter((q) => q.length).map((q) => {
      const b = box(q); return { c: b.lo.map((v, k) => (v + b.hi[k]) / 2), h: b.lo.map((v, k) => (b.hi[k] - v) / 2) };
    });
    const plan = planFold(arms, { frontBackZ: -depth, pads, blocks: { right: box(mm('hinge_right')), left: box(mm('hinge_left')) } },
      { order: C.order, minDeg: C.min_angle_deg, stepDeg: C.step_deg });
    if (!plan.ok) throw new Error(`fold plan failed on the ${plan.failed_side} arm (last blocker: ${plan.last_blocker})`);
    for (const s of ['right', 'left']) {
      plan.sides[s].axis_point_m = plan.sides[s].axis_point_mm.map((v) => v / 1000); plan.sides[s].parts = parts[s];
    }
    this.fold = { label: 'RENDER CHOICE (render-choices.json fold): a viewing state, not a measured hinge; hinge axis = arm inner face at the front back face (hinge GUESS values)',
      axis: [0, 1, 0], order: C.order, sides: plan.sides };
    this.report.fold = { right_deg: plan.sides.right.angle_deg, left_deg: plan.sides.left.angle_deg, order: C.order,
      right_blocked_above_by: plan.sides.right.blocked_above_by, left_blocked_above_by: plan.sides.left.blocked_above_by };
    return this;
  }

  build() {
    this.group.userData = { schema: 'glb-v1', identity: this.r.identity, part_status: this.r.part_status,
      note: 'drawn from results/22-final-check/final-29.json; GUESS and RENDER CHOICE labels are per part (extras)',
      ...(this.fold ? { fold: this.fold } : {}) };
    this.report.render_choices_used = [...new Set(this.report.render_choices_used)];
    return { group: this.group, report: this.report, openingsMm: this.openingsMm };
  }
}
