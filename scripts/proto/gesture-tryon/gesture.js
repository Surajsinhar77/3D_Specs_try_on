// The take-off / put-on gesture as a state machine (r17, 2026-12-11). Pure: no DOM, no
// three.js, so it runs in Node for tests (scripts/proto/test-gesture.mjs).
//
// Rules (from the owner's NEXA hand-gesture project: "do nothing when unsure", hysteresis):
//   ON_FACE   glasses on the face. A pinch that OPENS near a grab point arms it (ARMED).
//   ARMED     the hand is open (thumb and index apart) within reach of a grab point.
//   CLOSING   from ARMED the pinch closed near the grab point; it must stay closed for
//             closeFrames pictures in a row, else back to ON_FACE / FREE (no grab).
//   HELD      the glasses follow the pinch point every picture. Released when the pinch is
//             open for openFrames pictures in a row:
//               near the face (within returnRadiusS eye distances of where the glasses sit on
//               the face) -> RETURNING; else -> FREE (they stay where they were let go).
//             Hand not seen: the glasses wait where they are; after handLostFrames pictures
//             without the hand they become FREE.
//   RETURNING the glasses slide onto the face pose in returnMs, then ON_FACE.
//   FREE      the glasses stay where they were let go; a pinch that opens and closes near a
//             grab point of the free glasses picks them up again (same ARMED/CLOSING rule).
// A pinch that was already closed when it reached the grab point never grabs (touching the
// face, or a hand passing by, must not take the glasses off).
//
// The pinch measure is r = (distance thumb tip to index tip) / (palm length), both in 3D,
// so it does not depend on how far the hand is from the camera.

// Version 3 (r18, 2026-12-11, option v3: true; the page's default from version 3):
//   * the hand input may carry a reading per picture, hand.read = 'closed' | 'open' | 'unsure'
//     (pinch.js: three cues vote; a hand partly out of the picture is 'unsure'). An 'unsure'
//     picture changes nothing: the pinch state and the runs of closed / open pictures stay as
//     they were ("do nothing when unsure").
//   * a take-off needs, in order: the hand coming from outside the grab zone (seen farther than
//     leaveRadiusS from every grab point, or newly appeared after newHandLooks looks without a
//     hand), then open for armOpenFrames pictures in a row inside the grab zone (ARMED), then
//     closed for closeFrames pictures in a row there: GRIP. In GRIP the glasses stay where they
//     are (on the face), as a real frame does until it is pulled. Only when the pinch point has
//     moved moveS eye distances from where it closed, with the pinch still closed, do the glasses
//     leave with the hand (HELD; event 'grab'). GRIP ends without a take-off when the pinch is
//     open for gripCancelOpenFrames pictures in a row, or the hand is lost for gripLostFrames.
export const STATE = Object.freeze({
  NO_FACE: 'NO_FACE', ON_FACE: 'ON_FACE', ARMED: 'ARMED', CLOSING: 'CLOSING', GRIP: 'GRIP',
  HELD: 'HELD', RETURNING: 'RETURNING', FREE: 'FREE',
});

export const DEFAULTS = Object.freeze({
  pinchCloseRatio: 0.28,   // r below this = closed
  pinchOpenRatio: 0.42,    // r above this = open; between the two = no change (hysteresis)
  closeFrames: 2,          // closed this many pictures in a row -> grab (about 67 ms at 30/s)
  openFrames: 2,           // open this many pictures in a row -> release
  grabRadiusS: 0.55,       // pinch point within this many eye distances of a grab point
  leaveRadiusS: 0.8,       // after a release the hand must go this far from the grab points
  armedMemoryFrames: 20,   // ARMED lasts this many pictures after the hand was last open near
  returnRadiusS: 1.1,      // released this close to the face position -> back on the face
  returnMs: 130,           // slide onto the face
  handLostFrames: 15,      // HELD without a hand for this many pictures -> FREE
  // Version 2 (change B, written 13:42 to 13:44, after the turned-head run R1): next to the face the hand tracker
  // can read a closed pinch as open. So after a grab an "open" is not trusted until the glasses
  // have been seen away from the face (outside returnRadiusS) with the pinch read closed. Before
  // that: open readings are ignored, and a hand that vanishes puts the glasses back on the face.
  holdUntilAway: true,
  // version 3 (see the top of this file)
  v3: false,
  armOpenFrames: 2,
  moveS: 0.3,
  gripCancelOpenFrames: 3,
  gripLostFrames: 5,
  newHandLooks: 5,
  edgeLostPx: 40,          // held glasses: a hand last seen this near the picture's edge went OUT of the picture,
  handLostEdgeFrames: 60,  // ... so the glasses wait for it this many looks (about 2 s) instead of handLostFrames
  // version 3.1 (r18, after V3-J20 failed: a pull toward the camera barely moves the hand in the
  // picture, it makes it larger). hand.size = the hand's size in the picture (palm triangle, px).
  depthPull: true,         // a change of the hand's size counts as a pull / as "away from the face"
  moveZ: 0.2,              // |ln(size / size at the GRIP)| at or above this (22%) = pulled / away
});

function dist(a, b) { return Math.hypot(a[0] - b[0], a[1] - b[1]); }

// The grab point nearest to p, from a list [{ name, p: [x, y] }]; null if the list is empty.
export function nearest(points, p) {
  let best = null;
  for (const g of points || []) {
    const d = dist(g.p, p);
    if (!best || d < best.d) best = { name: g.name, p: g.p, d };
  }
  return best;
}

export class GestureMachine {
  constructor(options = {}) {
    this.o = { ...DEFAULTS, ...options };
    this.state = STATE.NO_FACE;
    this.pinch = 'unknown';        // 'open' | 'closed' | 'unknown' (with hysteresis)
    this.closedRun = 0;            // pictures in a row with the pinch closed
    this.openRun = 0;              // pictures in a row with the pinch open
    this.armedAt = -1e9;           // picture number when the hand was last open near a grab point
    this.armedName = null;         // which grab point
    this.frame = 0;
    this.handMissing = 0;
    this.returnStart = 0;
    this.grabbed = null;           // name of the grab point held
    this.home = STATE.ON_FACE;     // where ARMED/CLOSING fall back to: ON_FACE or FREE
    this.mustLeave = false;        // after a release: the hand must leave the grab zone (or
                                   // vanish) before it can arm again, so that fingers relaxing
                                   // right after a put-on do not take the glasses off again
  }

  // input: {
  //   t: time in ms,
  //   face: null | { S: eye distance in px, anchor: [x, y] where the glasses sit on the face,
  //                  grabPoints: [{ name, p }] of the glasses on the face },
  //   freeGrabPoints: [{ name, p }] of the glasses where they are now (used in FREE),
  //   heldAnchor: [x, y] where the held glasses' centre is now (used at release),
  //   hand: null | { r: pinch ratio, p: [x, y] pinch point in px }
  // }
  // Returns { state, event, grabbed } ; event is one of null, 'armed', 'grab', 'release-face',
  // 'release-free', 'on-face', 'cancel', 'lost'.
  update(input) {
    const o = this.o;
    this.frame += 1;
    const { face, hand } = input;
    let event = null;

    // pinch with hysteresis: only a clear value changes it
    if (hand && o.v3) {
      // version 3: a reading per picture; 'unsure' changes nothing
      const read = hand.read || (hand.r < o.pinchCloseRatio ? 'closed' : hand.r > o.pinchOpenRatio ? 'open' : 'unsure');
      this.newHand = this.handMissing >= o.newHandLooks;
      this.handMissing = 0;
      if (read === 'closed') { this.pinch = 'closed'; this.closedRun += 1; this.openRun = 0; }
      else if (read === 'open') { this.pinch = 'open'; this.openRun += 1; this.closedRun = 0; }
    } else if (hand) {
      this.handMissing = 0;
      if (hand.r < o.pinchCloseRatio) this.pinch = 'closed';
      else if (hand.r > o.pinchOpenRatio) this.pinch = 'open';
      this.closedRun = this.pinch === 'closed' ? this.closedRun + 1 : 0;
      this.openRun = this.pinch === 'open' ? this.openRun + 1 : 0;
    } else {
      this.handMissing += 1;
      this.closedRun = 0; this.openRun = 0;
      this.pinch = 'unknown';
    }

    // the scale for distances: eye distance on the face, or the last one seen
    if (face) this.lastS = face.S;
    const S = face ? face.S : (this.lastS || 60);
    if (o.v3) return this.updateV3(input, S);

    const s = this.state;
    if (s === STATE.NO_FACE) {
      if (face) { this.state = STATE.ON_FACE; this.home = STATE.ON_FACE; event = 'on-face'; }
    } else if (s === STATE.ON_FACE || s === STATE.FREE || s === STATE.ARMED || s === STATE.CLOSING) {
      const onFace = this.home === STATE.ON_FACE;
      if (onFace && !face && s !== STATE.CLOSING) {
        this.state = STATE.NO_FACE; event = 'lost';
      } else {
        const points = onFace ? (face ? face.grabPoints : null) : input.freeGrabPoints;
        const near = hand && points ? nearest(points, hand.p) : null;
        const within = near && near.d <= o.grabRadiusS * S;
        if (this.mustLeave && (!hand || !near || near.d > o.leaveRadiusS * S)) this.mustLeave = false;
        if (within && this.pinch === 'open' && !this.mustLeave) { this.armedAt = this.frame; this.armedName = near.name; }
        const armed = within && this.frame - this.armedAt <= o.armedMemoryFrames;
        if (s === STATE.CLOSING) {
          if (this.pinch === 'closed' && within) {
            if (this.closedRun >= o.closeFrames) {
              this.state = STATE.HELD; this.grabbed = near.name; event = 'grab'; this.beenAway = false;
            }
          } else if (this.pinch !== 'closed' || !within) {
            // (version 1 rule, unchanged)
            // opened again or moved away before the grab was sure: no grab
            this.state = armed && this.pinch === 'open' ? STATE.ARMED : this.home; event = 'cancel';
          }
        } else if (armed && this.pinch === 'closed' && this.closedRun >= 1) {
          // the pinch closed near the grab point, coming from open: start counting
          this.state = this.closedRun >= o.closeFrames ? STATE.HELD : STATE.CLOSING;
          if (this.state === STATE.HELD) { this.grabbed = near.name; event = 'grab'; this.beenAway = false; }
        } else if (armed && this.pinch === 'open') {
          if (s !== STATE.ARMED) event = 'armed';
          this.state = STATE.ARMED;
        } else if (s === STATE.ARMED) {
          this.state = this.home;
        }
      }
    } else if (s === STATE.HELD) {
      const nearFace = face && input.heldAnchor && dist(input.heldAnchor, face.anchor) <= o.returnRadiusS * S;
      if (hand && !nearFace && this.pinch === 'closed') this.beenAway = true;
      const trustOpen = !o.holdUntilAway || this.beenAway;
      if (!hand) {
        if (this.handMissing >= o.handLostFrames) {
          if (!trustOpen && nearFace) {      // never taken away: back on the face
            this.state = STATE.RETURNING; this.returnStart = input.t; event = 'release-face';
          } else {
            this.state = STATE.FREE; this.home = STATE.FREE; event = 'release-free';
          }
          this.grabbed = null;
          if (event === 'release-face') this.mustLeave = true;
        }
      } else if (this.pinch === 'open' && this.openRun >= o.openFrames && !trustOpen) {
        event = this.openRun === o.openFrames ? 'open-ignored' : null;   // unsure: do nothing
      } else if (this.pinch === 'open' && this.openRun >= o.openFrames) {
        if (nearFace) {
          this.state = STATE.RETURNING; this.returnStart = input.t; event = 'release-face';
        } else {
          this.state = STATE.FREE; this.home = STATE.FREE; event = 'release-free';
        }
        this.grabbed = null;
        this.armedAt = -1e9;       // a new grab needs a new open-then-close
        this.mustLeave = true;     // ... after the hand has left the grab zone once
      }
    } else if (s === STATE.RETURNING) {
      if (!face) { this.state = STATE.FREE; this.home = STATE.FREE; event = 'release-free'; }
      else if (input.t - this.returnStart >= o.returnMs) {
        this.state = STATE.ON_FACE; this.home = STATE.ON_FACE; event = 'on-face';
      }
    }
    return { state: this.state, event, grabbed: this.grabbed, pinch: this.pinch };
  }

  // Version 3 states and moves (r18). The pinch reading and S were set by update().
  updateV3(input, S) {
    const o = this.o;
    const { face, hand } = input;
    let event = null;
    const s = this.state;
    const toHome = () => { this.state = this.home; };
    if (s === STATE.NO_FACE) {
      if (face) { this.state = STATE.ON_FACE; this.home = STATE.ON_FACE; event = 'on-face'; }
    } else if (s === STATE.ON_FACE || s === STATE.FREE || s === STATE.ARMED || s === STATE.CLOSING || s === STATE.GRIP) {
      const onFace = this.home === STATE.ON_FACE;
      if (onFace && !face) {
        this.state = STATE.NO_FACE; event = 'lost'; this.grabbed = null;
      } else {
        const points = onFace ? (face ? face.grabPoints : null) : input.freeGrabPoints;
        const near = hand && points ? nearest(points, hand.p) : null;
        const within = near && near.d <= o.grabRadiusS * S;
        // an approach: the hand seen outside the grab zone, or newly appeared
        if (hand && (!near || near.d > o.leaveRadiusS * S || this.newHand)) this.approachOk = true;
        if (this.mustLeave && (!hand || !near || near.d > o.leaveRadiusS * S)) this.mustLeave = false;
        if (within && this.pinch === 'open' && this.openRun >= o.armOpenFrames && this.approachOk && !this.mustLeave) {
          this.armedAt = this.frame; this.armedName = near.name;
        }
        const armed = within && this.frame - this.armedAt <= o.armedMemoryFrames;
        if (s === STATE.GRIP) {
          if (!hand) {
            if (this.handMissing >= o.gripLostFrames) { toHome(); event = 'cancel'; this.grabbed = null; }
          } else if (this.pinch === 'closed' && (Math.hypot(hand.p[0] - this.gripP[0], hand.p[1] - this.gripP[1]) >= o.moveS * S || this.depthMoved(hand))) {
            this.state = STATE.HELD; event = 'grab'; this.beenAway = false; this.approachOk = false;   // pulled: the glasses leave with the hand (a new take-off needs a new approach)
          } else if (this.pinch === 'open' && this.openRun >= o.gripCancelOpenFrames) {
            toHome(); event = 'cancel'; this.grabbed = null;
          }
        } else if (s === STATE.CLOSING) {
          if (this.pinch === 'closed' && within) {
            if (this.closedRun >= o.closeFrames) { this.state = STATE.GRIP; this.grabbed = near.name; this.gripP = hand.p.slice(); this.gripSize = hand.size || null; event = 'grip'; this.armedAt = -1e9; }
          } else if (hand && (this.pinch === 'open' || !within)) {
            this.state = armed && this.pinch === 'open' ? STATE.ARMED : this.home; event = 'cancel';
          } else if (!hand && this.handMissing >= o.gripLostFrames) { toHome(); event = 'cancel'; }
        } else if (armed && this.pinch === 'closed' && this.closedRun >= 1) {
          if (this.closedRun >= o.closeFrames) { this.state = STATE.GRIP; this.grabbed = near.name; this.gripP = hand.p.slice(); this.gripSize = hand.size || null; event = 'grip'; this.armedAt = -1e9; }
          else this.state = STATE.CLOSING;
        } else if (armed && this.pinch === 'open') {
          if (s !== STATE.ARMED) event = 'armed';
          this.state = STATE.ARMED;
        } else if (s === STATE.ARMED) {
          toHome();
        }
      }
    } else if (s === STATE.HELD) {
      // version 3.1: away from the face in depth (hand size) also counts as away
      const nearFace = face && input.heldAnchor && dist(input.heldAnchor, face.anchor) <= o.returnRadiusS * S && !(hand && this.depthMoved(hand));
      if (hand && !nearFace && this.pinch === 'closed') this.beenAway = true;
      const trustOpen = !o.holdUntilAway || this.beenAway;
      if (hand && hand.edgePx != null) this.lastEdgePx = hand.edgePx;
      // a hand that left through the picture's edge is out of view, not letting go: wait longer
      const lostLimit = this.lastEdgePx != null && this.lastEdgePx < o.edgeLostPx ? o.handLostEdgeFrames : o.handLostFrames;
      if (!hand) {
        if (this.handMissing >= lostLimit) {
          if (!trustOpen && nearFace) { this.state = STATE.RETURNING; this.returnStart = input.t; event = 'release-face'; }
          else { this.state = STATE.FREE; this.home = STATE.FREE; event = 'release-free'; }
          this.grabbed = null;
          if (event === 'release-face') this.mustLeave = true;
        }
      } else if (this.pinch === 'open' && this.openRun >= o.openFrames && !trustOpen) {
        event = this.openRun === o.openFrames ? 'open-ignored' : null;
      } else if (this.pinch === 'open' && this.openRun >= o.openFrames) {
        if (nearFace) { this.state = STATE.RETURNING; this.returnStart = input.t; event = 'release-face'; }
        else { this.state = STATE.FREE; this.home = STATE.FREE; event = 'release-free'; }
        this.grabbed = null;
        this.armedAt = -1e9;
        this.mustLeave = true;
      }
    } else if (s === STATE.RETURNING) {
      if (!face) { this.state = STATE.FREE; this.home = STATE.FREE; event = 'release-free'; }
      else if (input.t - this.returnStart >= o.returnMs) { this.state = STATE.ON_FACE; this.home = STATE.ON_FACE; event = 'on-face'; }
    }
    return { state: this.state, event, grabbed: this.grabbed, pinch: this.pinch };
  }

  // version 3.1: has the hand come nearer to or gone farther from the camera since the GRIP?
  depthMoved(hand) {
    return !!(this.o.v3 && this.o.depthPull && hand && hand.size > 0 && this.gripSize > 0 &&
      Math.abs(Math.log(hand.size / this.gripSize)) >= this.o.moveZ);
  }

  // 0..1 progress of the slide back onto the face (RETURNING only)
  returnProgress(t) {
    if (this.state !== STATE.RETURNING) return 1;
    return Math.min(1, Math.max(0, (t - this.returnStart) / this.o.returnMs));
  }
}
