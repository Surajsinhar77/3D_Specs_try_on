// Tests of the take-off / put-on state machine (scripts/proto/gesture-tryon/gesture.js) on
// made-up hand tracks, in Node, no browser. Run from the project folder:
//   node scripts\proto\test-gesture.mjs
// Each case states its expected result before it runs; the script prints PASS/FAIL per case
// and exits with 1 if any case fails.
import { GestureMachine, STATE } from './gesture-tryon/gesture.js';

const S = 70;
const FACE = { S, anchor: [320, 200], grabPoints: [{ name: 'hinge_r', p: [250, 190] }, { name: 'hinge_l', p: [390, 190] }] };
const OPEN = 0.6, CLOSED = 0.15;
const results = [];

// steps: [{ hand: null | { r, p }, face?: FACE | null, n?: repeat count }]
function run(steps, { glassesFollow = true } = {}) {
  const m = new GestureMachine();
  let t = 0;
  let anchor = FACE.anchor.slice();
  let freePts = null;
  const trace = [];
  for (const s of steps) {
    for (let k = 0; k < (s.n || 1); k++) {
      t += 33.3;
      const face = s.face === undefined ? FACE : s.face;
      const out = m.update({ t, face, hand: s.hand, heldAnchor: anchor, freeGrabPoints: freePts });
      if (m.state === STATE.HELD && s.hand && glassesFollow) {
        // the held glasses' centre is 70 px from the pinch point (the hinge is held)
        anchor = [s.hand.p[0] + 70, s.hand.p[1] + 10];
        freePts = [{ name: 'hinge_r', p: s.hand.p.slice() }, { name: 'hinge_l', p: [s.hand.p[0] + 140, s.hand.p[1]] }, { name: 'bridge', p: [s.hand.p[0] + 70, s.hand.p[1]] }];
      }
      if (m.state === STATE.ON_FACE) anchor = FACE.anchor.slice();
      trace.push({ t: Math.round(t), state: m.state, event: out.event });
    }
  }
  return { m, trace };
}
const states = (trace) => trace.map((x) => x.state);
const events = (trace) => trace.map((x) => x.event).filter(Boolean);
function check(name, expected, cond, detail) {
  results.push({ name, ok: !!cond });
  console.log(`${cond ? 'PASS' : 'FAIL'}  ${name}\n      expected: ${expected}\n      got: ${detail}`);
}
const near = (dx = 0, dy = 0) => [250 + dx, 190 + dy];

// 1. normal take-off and put-on
{
  const { trace } = run([
    { hand: null, n: 3 },
    { hand: { r: OPEN, p: near(-60, 30) }, n: 3 },          // coming, open, still far (60+ px)
    { hand: { r: OPEN, p: near(5, 2) }, n: 4 },             // open at the hinge
    { hand: { r: CLOSED, p: near(5, 2) }, n: 3 },           // pinch
    { hand: { r: CLOSED, p: near(-80, 40) }, n: 10 },       // pull away
    { hand: { r: CLOSED, p: near(-150, 80) }, n: 10 },
    { hand: { r: CLOSED, p: near(2, 1) }, n: 5 },           // back at the face
    { hand: { r: OPEN, p: near(2, 1) }, n: 3 },             // open
    { hand: null, n: 8 },
  ]);
  const ev = events(trace);
  check('1 normal take-off and put-on', "events in order: on-face, armed, grab, release-face, on-face; HELD for the 20 pictures away from the face; ends ON_FACE",
    JSON.stringify(ev) === JSON.stringify(['on-face', 'armed', 'grab', 'release-face', 'on-face']) && states(trace).slice(15, 35).every((s) => s === STATE.HELD) && trace.at(-1).state === STATE.ON_FACE,
    `${JSON.stringify(ev)}; last state ${trace.at(-1).state}; states 15-34: ${[...new Set(states(trace).slice(15, 35))].join(',')}`);
  const grabAt = trace.findIndex((x) => x.event === 'grab');
  check('1b grab comes 2 pictures after the pinch closes', 'grab on picture 12 (index 11): the 2nd closed picture', grabAt === 11, `grab at index ${grabAt}`);
}

// 2. touch only: the hand rests on the face at the hinge, fingers apart, for 2 s
{
  const { trace } = run([{ hand: null, n: 2 }, { hand: { r: OPEN, p: near(3, 3) }, n: 60 }, { hand: null, n: 3 }]);
  check('2 touch with fingers apart', 'no grab', !events(trace).includes('grab'), JSON.stringify(events(trace)));
}

// 3. touch with thumb and index already together (e.g. hand resting on the cheek)
{
  const { trace } = run([{ hand: null, n: 2 }, { hand: { r: CLOSED, p: near(-100, 60) }, n: 5 }, { hand: { r: CLOSED, p: near(4, 4) }, n: 40 }]);
  check('3 arrives already pinched', 'no grab (a grab needs open-then-close at the hinge)', !events(trace).includes('grab'), JSON.stringify(events(trace)));
}

// 4. release far from the face, then pick up again from where they lie, then put on
{
  const { trace } = run([
    { hand: { r: OPEN, p: near(0, 0) }, n: 3 }, { hand: { r: CLOSED, p: near(0, 0) }, n: 3 },
    { hand: { r: CLOSED, p: near(-180, 150) }, n: 10 },
    { hand: { r: OPEN, p: near(-180, 150) }, n: 3 },       // let go far away
    { hand: { r: OPEN, p: near(-60, 40) }, n: 5 },         // hand moves off (at least 120 px from every grab point;
                                                           // was near(-120, 100), only 51 px from the bridge point)
    { hand: { r: OPEN, p: near(-178, 151) }, n: 3 },       // comes back to the lying glasses' hinge, open
    { hand: { r: CLOSED, p: near(-178, 151) }, n: 3 },     // pinch
    { hand: { r: CLOSED, p: near(0, 0) }, n: 5 },
    { hand: { r: OPEN, p: near(0, 0) }, n: 8 },
  ]);
  check('4 put down far, pick up again, put on', 'events: on-face, armed, grab, release-free, armed, grab, release-face, on-face',
    JSON.stringify(events(trace)) === JSON.stringify(['on-face', 'armed', 'grab', 'release-free', 'armed', 'grab', 'release-face', 'on-face']), JSON.stringify(events(trace)));
}

// 5. pinch value wavering inside the hysteresis band while held
{
  const steps = [{ hand: { r: OPEN, p: near() }, n: 3 }, { hand: { r: CLOSED, p: near() }, n: 3 }];
  for (let k = 0; k < 20; k++) steps.push({ hand: { r: k % 2 ? 0.31 : 0.40, p: near(-100, 50) } });
  const { trace } = run(steps);
  check('5 pinch wavering between 0.31 and 0.40 while held', 'stays HELD (no release)', trace.at(-1).state === STATE.HELD && !events(trace).some((e) => e.startsWith('release')), `last ${trace.at(-1).state}, events ${JSON.stringify(events(trace))}`);
}

// 6. hand lost while held
{
  const base = [{ hand: { r: OPEN, p: near() }, n: 3 }, { hand: { r: CLOSED, p: near() }, n: 3 }, { hand: { r: CLOSED, p: near(-150, 100) }, n: 5 }];
  const a = run([...base, { hand: null, n: 10 }]);
  const b = run([...base, { hand: null, n: 15 }]);
  check('6 hand not seen while held', 'after 10 pictures still HELD; after 15 pictures FREE', a.trace.at(-1).state === STATE.HELD && b.trace.at(-1).state === STATE.FREE,
    `after 10: ${a.trace.at(-1).state}; after 15: ${b.trace.at(-1).state}`);
}

// 7. pinch too far from the hinge (0.8 S away)
{
  const { trace } = run([{ hand: { r: OPEN, p: near(-56, 0) }, n: 4 }, { hand: { r: CLOSED, p: near(-56, 0) }, n: 10 }]);
  check('7 pinch 56 px (0.8 S) from the hinge', 'no grab', !events(trace).includes('grab'), JSON.stringify(events(trace)));
}

// 8. a pinch that closes for one picture only
{
  const { trace } = run([{ hand: { r: OPEN, p: near() }, n: 4 }, { hand: { r: CLOSED, p: near() }, n: 1 }, { hand: { r: OPEN, p: near() }, n: 10 }]);
  check('8 closed for one picture only', 'no grab (needs 2 closed pictures)', !events(trace).includes('grab'), JSON.stringify(events(trace)));
}

// 9. face lost while the glasses are on the face
{
  const { trace } = run([{ hand: null, n: 3 }, { hand: null, face: null, n: 3 }, { hand: null, n: 2 }]);
  check('9 face lost and found', 'ON_FACE -> NO_FACE -> ON_FACE', JSON.stringify(events(trace)) === JSON.stringify(['on-face', 'lost', 'on-face']), JSON.stringify(events(trace)));
}

// 10. (added after case 4 failed at 12:5x, see the write-up) right after a put-on the fingers
// relax into a pinch while still at the hinge: must not take the glasses off again; after the
// hand has left and comes back, a new pinch does grab
{
  const { trace } = run([
    { hand: { r: OPEN, p: near() }, n: 3 }, { hand: { r: CLOSED, p: near() }, n: 3 },
    { hand: { r: CLOSED, p: near(-150, 100) }, n: 8 },
    { hand: { r: CLOSED, p: near(1, 1) }, n: 4 },
    { hand: { r: OPEN, p: near(1, 1) }, n: 8 },            // let go at the face: put on
    { hand: { r: CLOSED, p: near(3, 2) }, n: 8 },          // fingers close again at the hinge
    { hand: { r: OPEN, p: near(-120, 90) }, n: 5 },        // hand goes away
    { hand: { r: OPEN, p: near(0, 0) }, n: 3 }, { hand: { r: CLOSED, p: near(0, 0) }, n: 3 },  // a real new pinch
  ]);
  const ev = events(trace);
  const firstOn = ev.indexOf('release-face');
  const grabsAfterPutOn = ev.slice(firstOn).filter((e) => e === 'grab').length;
  const secondGrabIdx = trace.findIndex((x, i) => x.event === 'grab' && i > 30);
  check('10 fingers close again right after a put-on', 'no grab while the hand stays at the hinge (pictures 27-34); one grab after the hand went away and came back (picture 42 or later)',
    grabsAfterPutOn === 1 && secondGrabIdx >= 41, `events ${JSON.stringify(ev)}; second grab at index ${secondGrabIdx}`);
}

// 11. (version 2, change B) right after the grab, next to the face, the pinch is misread as open
// for 12 pictures while the hand starts to move; then read closed away from the face; back; opens
{
  const { trace } = run([
    { hand: { r: OPEN, p: near() }, n: 3 }, { hand: { r: CLOSED, p: near() }, n: 3 },
    { hand: { r: 0.55, p: near(-10, 5) }, n: 6 }, { hand: { r: 0.55, p: near(-30, 15) }, n: 6 },   // misread, still near the face
    { hand: { r: CLOSED, p: near(-150, 100) }, n: 10 },                                         // away, read closed
    { hand: { r: CLOSED, p: near(1, 1) }, n: 4 }, { hand: { r: OPEN, p: near(1, 1) }, n: 8 },
  ]);
  check('11 open misread next to the face right after the grab', "events: on-face, armed, grab, open-ignored, release-face, on-face (no release before the glasses went away)",
    JSON.stringify(events(trace)) === JSON.stringify(['on-face', 'armed', 'grab', 'open-ignored', 'release-face', 'on-face']), JSON.stringify(events(trace)));
}

// 12. (version 2, change B) grab, then the hand opens and vanishes without taking the glasses away
{
  const { trace } = run([
    { hand: { r: OPEN, p: near() }, n: 3 }, { hand: { r: CLOSED, p: near() }, n: 3 },
    { hand: { r: OPEN, p: near(-5, 3) }, n: 3 }, { hand: null, n: 20 },
  ]);
  check('12 grab, open and hand gone next to the face', 'the glasses go back on the face (release-face, on-face), not left floating',
    events(trace).includes('release-face') && trace.at(-1).state === STATE.ON_FACE, `${JSON.stringify(events(trace))}; last ${trace.at(-1).state}`);
}

// ---------------- version 3 (r18): readings 'closed' / 'open' / 'unsure', GRIP, pull to take off ----------------
// steps: [{ read: 'closed'|'open'|'unsure'|null (no hand), p: [x, y], n }]
function run3(steps) {
  const m = new GestureMachine({ v3: true });
  let t = 0;
  let anchor = FACE.anchor.slice();
  let freePts = null;
  const trace = [];
  for (const s of steps) {
    for (let k = 0; k < (s.n || 1); k++) {
      t += 33.3;
      const hand = s.read ? { read: s.read, r: 0.5, p: s.p } : null;
      const out = m.update({ t, face: s.face === undefined ? FACE : s.face, hand, heldAnchor: anchor, freeGrabPoints: freePts });
      if (m.state === STATE.HELD && hand) {
        anchor = [hand.p[0] + 70, hand.p[1] + 10];
        freePts = [{ name: 'hinge_r', p: hand.p.slice() }, { name: 'hinge_l', p: [hand.p[0] + 140, hand.p[1]] }, { name: 'bridge', p: [hand.p[0] + 70, hand.p[1]] }];
      }
      if (m.state === STATE.ON_FACE || m.state === STATE.GRIP) anchor = FACE.anchor.slice();
      trace.push({ t: Math.round(t), state: m.state, event: out.event });
    }
  }
  return { m, trace };
}
const far = near(-90, 140);     // the hand coming from below, outside the grab zone

// v3-1 normal: approach open, open at the hinge, close (GRIP, glasses stay), pull (grab), away, back, open (put on)
{
  const { trace } = run3([
    { read: null, n: 2 }, { read: 'open', p: far, n: 3 }, { read: 'open', p: near(4, 2), n: 3 }, { read: 'closed', p: near(4, 2), n: 4 },
    { read: 'closed', p: near(-10, 8), n: 1 }, { read: 'closed', p: near(-30, 20), n: 1 }, { read: 'closed', p: near(-150, 90), n: 10 },
    { read: 'closed', p: near(2, 1), n: 4 }, { read: 'open', p: near(2, 1), n: 4 }, { read: null, n: 6 },
  ]);
  const ev = events(trace);
  const gripAt = trace.findIndex((x) => x.event === 'grip'), grabAt = trace.findIndex((x) => x.event === 'grab');
  check('v3-1 normal: grip, pull, away, back, put on', "events: on-face, armed, grip, grab, release-face, on-face; GRIP while the pinch is closed at the hinge (glasses stay); grab on the pull, at the first picture 21 px (0.3 S) or more from where the pinch closed (index 13; corrected between clock readings 14:37 and 14:41, I had first written 12)",
    JSON.stringify(ev) === JSON.stringify(['on-face', 'armed', 'grip', 'grab', 'release-face', 'on-face']) && trace[gripAt + 1].state === STATE.GRIP && grabAt === 13,
    `${JSON.stringify(ev)}; grip at ${gripAt}, grab at ${grabAt}`);
}
// v3-2 touch only: hand rests open at the hinge, 3 pictures misread closed during a 5 px rub, then leaves open
{
  const { trace } = run3([
    { read: 'open', p: far, n: 3 }, { read: 'open', p: near(2, 0), n: 10 }, { read: 'closed', p: near(5, 2), n: 3 }, { read: 'open', p: near(0, 3), n: 10 },
    { read: 'open', p: near(-40, 70), n: 3 }, { read: 'open', p: far, n: 3 },
  ]);
  check('v3-2 touch, rub misread closed, leave open', 'no grab (a grip may start, but it is cancelled without a pull)', !events(trace).includes('grab'), JSON.stringify(events(trace)));
}
// v3-3 arrives pinched, rests; ONE misread open picture in the zone
{
  const { trace } = run3([{ read: 'closed', p: far, n: 3 }, { read: 'closed', p: near(3, 3), n: 15 }, { read: 'open', p: near(3, 3), n: 1 }, { read: 'closed', p: near(3, 3), n: 15 }, { read: 'closed', p: far, n: 3 }]);
  check('v3-3 arrives pinched, one open misread', 'no grip and no grab (arming needs 2 open pictures in a row in the zone)', !events(trace).includes('grab') && !events(trace).includes('grip'), JSON.stringify(events(trace)));
}
// v3-4 KNOWN LIMIT (documented, not a design goal): arrives pinched, TWO misread open pictures in a row, then leaves pinched
{
  const { trace } = run3([{ read: 'closed', p: far, n: 3 }, { read: 'closed', p: near(3, 3), n: 10 }, { read: 'open', p: near(3, 3), n: 2 }, { read: 'closed', p: near(3, 3), n: 5 }, { read: 'closed', p: near(-40, 70), n: 3 }]);
  check('v3-4 known limit: two open misreads then a pinched hand leaving', 'a grab (the rules cannot tell this chain of misreads from a real take-off)', events(trace).includes('grab'), JSON.stringify(events(trace)));
}
// v3-5 held glasses, hand at the picture's edge: unsure readings change nothing; then open away from the face
{
  const { trace } = run3([
    { read: 'open', p: far, n: 3 }, { read: 'open', p: near(), n: 3 }, { read: 'closed', p: near(), n: 3 }, { read: 'closed', p: near(-160, 100), n: 6 },
    { read: 'unsure', p: near(-200, 120), n: 8 }, { read: 'closed', p: near(-160, 100), n: 2 }, { read: 'open', p: near(-160, 100), n: 3 },
  ]);
  const ev = events(trace);
  check('v3-5 unsure readings at the edge while held', 'stays HELD through 8 unsure pictures; then let go away from the face (release-free)',
    trace.slice(15, 23).every((x) => x.state === STATE.HELD) && ev.at(-1) === 'release-free', `${JSON.stringify(ev)}; states 15-22 ${[...new Set(trace.slice(15, 23).map((x) => x.state))]}`);
}
// v3-6 grip, then the fingers open without a pull: cancelled, glasses stay. A new open-then-close
// at the hinge grips again and a pull takes them (the approach from outside still counts).
// Rule changed after the design replay (r18 write-up, section 4): first written as "a new pinch
// without leaving does not grip"; in the design run D-turn a false grip during the approach then
// blocked the real pinch that followed.
{
  const { trace } = run3([
    { read: 'open', p: far, n: 3 }, { read: 'open', p: near(), n: 3 }, { read: 'closed', p: near(), n: 4 }, { read: 'open', p: near(), n: 4 },
    { read: 'closed', p: near(2, 2), n: 6 }, { read: 'closed', p: near(-60, 60), n: 4 },
  ]);
  const ev = events(trace);
  check('v3-6 grip then open without a pull, then a new pinch and a pull', "events: on-face, armed, grip, cancel, armed, grip, grab; the glasses stay on the face (GRIP or ON_FACE) until the pull",
    JSON.stringify(ev) === JSON.stringify(['on-face', 'armed', 'grip', 'cancel', 'armed', 'grip', 'grab']) &&
      trace.slice(0, trace.findIndex((x) => x.event === 'grab')).every((x) => x.state !== STATE.HELD), JSON.stringify(ev));
}
// v3-9 (added after the design replay of D-turnr, section 4) held glasses, the hand leaves through
// the picture's edge for 30 looks and comes back closed: still held; then put on at the face
{
  const steps = [{ read: 'open', p: far, n: 3 }, { read: 'open', p: near(), n: 3 }, { read: 'closed', p: near(), n: 3 }, { read: 'closed', p: near(-150, 90), n: 5 },
    { read: 'unsure', p: [5, 300], n: 2, edge: 5 }, { read: null, n: 30 }, { read: 'closed', p: [20, 300], n: 3, edge: 15 },
    { read: 'closed', p: near(1, 1), n: 4 }, { read: 'open', p: near(1, 1), n: 4 }];
  const m = new GestureMachine({ v3: true });
  let t = 0, anchor = FACE.anchor.slice();
  const tr = [];
  for (const s of steps) for (let k = 0; k < (s.n || 1); k++) {
    t += 33.3;
    const hand = s.read ? { read: s.read, r: 0.5, p: s.p, edgePx: s.edge ?? 100 } : null;
    const out = m.update({ t, face: FACE, hand, heldAnchor: anchor, freeGrabPoints: null });
    if (m.state === STATE.HELD && hand) anchor = [hand.p[0] + 70, hand.p[1] + 10];
    tr.push({ state: m.state, event: out.event });
  }
  const ev = tr.map((x) => x.event).filter(Boolean);
  check('v3-9 hand out of the picture for 30 looks while held', 'no release while out of view; events end with release-face, on-face',
    !ev.includes('release-free') && ev.includes('release-face'), JSON.stringify(ev));
}
// v3-7 grip, then the hand vanishes for 5 looks: cancelled, glasses stay on the face
{
  const { trace } = run3([{ read: 'open', p: far, n: 3 }, { read: 'open', p: near(), n: 3 }, { read: 'closed', p: near(), n: 3 }, { read: null, n: 6 }]);
  check('v3-7 grip, hand lost', 'cancel after 5 looks without the hand; ends ON_FACE', events(trace).includes('cancel') && trace.at(-1).state === STATE.ON_FACE, `${JSON.stringify(events(trace))}; last ${trace.at(-1).state}`);
}
// v3-8 the turned-head case: grip, then the pull is read 'unsure' near the face (the pinch stays closed): grab
{
  const { trace } = run3([
    { read: 'open', p: far, n: 3 }, { read: 'open', p: near(), n: 3 }, { read: 'closed', p: near(), n: 3 },
    { read: 'unsure', p: near(-15, 10), n: 2 }, { read: 'unsure', p: near(-40, 25), n: 3 }, { read: 'closed', p: near(-150, 90), n: 5 },
  ]);
  check('v3-8 pull read unsure next to the face', 'grab while the readings are unsure (the last sure reading was closed), at the first picture 21 px or more from the grip point (index 11; corrected between clock readings 14:37 and 14:41, I had first written 9 or earlier)', events(trace).includes('grab') && trace.findIndex((x) => x.event === 'grab') === 11, `${JSON.stringify(events(trace))}; grab at ${trace.findIndex((x) => x.event === 'grab')}`);
}

// ---------------- version 3.1 (r18): a pull toward the camera (the hand grows, its place hardly moves) ----------------
// steps: [{ read, p, size, n }]; size = the hand's size in the picture (px)
function run31(steps) {
  const m = new GestureMachine({ v3: true });
  let t = 0, anchor = FACE.anchor.slice();
  const trace = [];
  for (const s of steps) for (let k = 0; k < (s.n || 1); k++) {
    t += 33.3;
    const hand = s.read ? { read: s.read, r: 0.5, p: s.p, size: s.size, edgePx: 100 } : null;
    const out = m.update({ t, face: FACE, hand, heldAnchor: anchor, freeGrabPoints: null });
    if (m.state === STATE.HELD && hand) anchor = [hand.p[0] + 30, hand.p[1] + 5];   // toward the camera: the glasses' place moves little
    if (m.state === STATE.ON_FACE || m.state === STATE.GRIP) anchor = FACE.anchor.slice();
    trace.push({ state: m.state, event: out.event });
  }
  return trace;
}
// v3.1-1 grip, then the hand comes 30% nearer the camera with its pinch point moving only 6 px: take-off;
// back to the face's depth, open: put back on
{
  const tr = run31([
    { read: 'open', p: far, size: 100, n: 3 }, { read: 'open', p: near(), size: 100, n: 3 }, { read: 'closed', p: near(), size: 100, n: 3 },
    { read: 'closed', p: near(-3, 2), size: 112, n: 2 }, { read: 'closed', p: near(-6, 3), size: 130, n: 8 },
    { read: 'closed', p: near(-2, 1), size: 101, n: 4 }, { read: 'open', p: near(-2, 1), size: 100, n: 4 }, { read: null, n: 6 },   // (the 6 pictures without a hand added after the first run: the 130 ms slide onto the face needs them)
  ]);
  const ev = tr.map((x) => x.event).filter(Boolean);
  check('v3.1-1 pull toward the camera', "events: on-face, armed, grip, grab, release-face, on-face (the take-off comes from the hand's growth, not its place)",
    JSON.stringify(ev) === JSON.stringify(['on-face', 'armed', 'grip', 'grab', 'release-face', 'on-face']), JSON.stringify(ev));
}
// v3.1-2 touch: the resting hand's size wobbles by up to 12% (resting hands in the design run: up to 15%, ln 0.142),
// with three misread closed pictures: no take-off
{
  const steps = [{ read: 'open', p: far, size: 100, n: 3 }, { read: 'open', p: near(), size: 100, n: 3 }];
  for (let k = 0; k < 30; k++) steps.push({ read: k >= 10 && k < 13 ? 'closed' : 'open', p: near(k % 3, 0), size: 100 * (1 + 0.12 * Math.sin(k)) });
  steps.push({ read: 'open', p: far, size: 100, n: 3 });
  const tr = run31(steps);
  check('v3.1-2 resting hand whose size wobbles 12%', 'no grab', !tr.some((x) => x.event === 'grab'), JSON.stringify(tr.map((x) => x.event).filter(Boolean)));
}

const failed = results.filter((r) => !r.ok).length;
console.log(`\n${results.length - failed} of ${results.length} cases passed`);
process.exit(failed ? 1 : 0);
