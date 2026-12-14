import { useEffect, useRef, useState, type PointerEvent as ReactPointerEvent } from 'react';
import {
  CARD_SIGMA_REL,
  CARD_WIDTH_MM,
  IRIS_PRIOR_MM,
  irisFromCard,
  type CardCaptureSample,
  type ScaleCalibration,
} from '../../measure/calibration';

export interface CardCapture extends CardCaptureSample {
  /** Forehead centre in source px, used to frame the zoomed view. */
  foreheadPx: { x: number; y: number };
}

interface Props {
  video: HTMLVideoElement;
  /** Averaged geometry over the last good frames, or null if the face isn't steady/frontal. */
  getCapture: () => CardCapture | null;
  onSave: (c: ScaleCalibration) => void;
  onCancel: () => void;
}

type Step = 'instructions' | 'countdown' | 'align';

interface Snapshot {
  canvas: HTMLCanvasElement; // cropped source pixels
  cropW: number;
  cropH: number;
  sample: CardCapture;
}

const FINE_STEP_PX = 0.25;

export function CardCalibration({ video, getCapture, onSave, onCancel }: Props) {
  const [step, setStep] = useState<Step>('instructions');
  const [count, setCount] = useState(3);
  const [error, setError] = useState<string | null>(null);
  const [snap, setSnap] = useState<Snapshot | null>(null);
  // Line positions in crop-space source pixels.
  const [lines, setLines] = useState<[number, number]>([0, 0]);
  const [displayW, setDisplayW] = useState(640);
  const displayRef = useRef<HTMLCanvasElement>(null);
  const boxRef = useRef<HTMLDivElement>(null);
  const dragRef = useRef<number | null>(null);

  // Countdown, then capture.
  useEffect(() => {
    if (step !== 'countdown') return;
    if (count === 0) {
      const sample = getCapture();
      if (!sample) {
        setError('Could not get a steady, frontal view. Face the camera, keep your eyes open and hold still.');
        setStep('instructions');
        return;
      }
      const estCardPx = (CARD_WIDTH_MM * sample.irisPx) / IRIS_PRIOR_MM;
      const cropW = Math.min(video.videoWidth, Math.round(estCardPx * 1.9));
      const cropH = Math.min(video.videoHeight, Math.round(cropW * 0.62));
      const x0 = Math.round(Math.min(Math.max(sample.foreheadPx.x - cropW / 2, 0), video.videoWidth - cropW));
      const y0 = Math.round(Math.min(Math.max(sample.foreheadPx.y - cropH * 0.55, 0), video.videoHeight - cropH));
      const canvas = document.createElement('canvas');
      canvas.width = cropW;
      canvas.height = cropH;
      canvas.getContext('2d')!.drawImage(video, x0, y0, cropW, cropH, 0, 0, cropW, cropH);
      const cx = sample.foreheadPx.x - x0;
      setLines([cx - estCardPx / 2, cx + estCardPx / 2]);
      setSnap({ canvas, cropW, cropH, sample });
      setStep('align');
      return;
    }
    const t = setTimeout(() => setCount((c) => c - 1), 1000);
    return () => clearTimeout(t);
  }, [step, count, getCapture, video]);

  // Fit the zoomed view to the dialog width.
  useEffect(() => {
    if (step !== 'align' || !boxRef.current) return;
    const ro = new ResizeObserver(() => setDisplayW(boxRef.current?.clientWidth ?? 640));
    ro.observe(boxRef.current);
    return () => ro.disconnect();
  }, [step]);

  const scale = snap ? displayW / snap.cropW : 1;

  // Draw the snapshot mirrored, to match the live selfie view.
  useEffect(() => {
    const c = displayRef.current;
    if (!c || !snap) return;
    const dpr = window.devicePixelRatio || 1;
    c.width = Math.round(displayW * dpr);
    c.height = Math.round(snap.cropH * scale * dpr);
    const ctx = c.getContext('2d')!;
    ctx.setTransform(-dpr * scale, 0, 0, dpr * scale, c.width, 0);
    ctx.imageSmoothingQuality = 'high';
    ctx.drawImage(snap.canvas, 0, 0);
  }, [snap, displayW, scale]);

  // crop-space source x to display x (mirrored), and back
  const toDisplay = (xs: number) => (snap ? (snap.cropW - xs) * scale : 0);
  const toSource = (xd: number) => (snap ? snap.cropW - xd / scale : 0);

  const onPointerDown = (i: number) => (e: ReactPointerEvent) => {
    dragRef.current = i;
    (e.target as HTMLElement).setPointerCapture(e.pointerId);
  };
  const onPointerMove = (e: ReactPointerEvent) => {
    if (dragRef.current === null || !boxRef.current || !snap) return;
    const rect = boxRef.current.getBoundingClientRect();
    const xs = Math.min(Math.max(toSource(e.clientX - rect.left), 0), snap.cropW);
    setLines((l) => {
      const next: [number, number] = [...l];
      next[dragRef.current!] = xs;
      return next;
    });
  };
  const nudge = (i: number, dir: number) =>
    setLines((l) => {
      const next: [number, number] = [...l];
      next[i] += dir * FINE_STEP_PX;
      return next;
    });

  const cardPx = Math.abs(lines[1] - lines[0]);
  const result = snap && cardPx > 10 ? irisFromCard(cardPx, snap.sample) : null;
  const plausible = result ? result.irisMm >= 10 && result.irisMm <= 13.5 : false;

  const save = () => {
    if (!result) return;
    onSave({
      source: 'card',
      irisMm: result.irisMm,
      sigmaRel: CARD_SIGMA_REL,
      calibratedAt: new Date().toISOString(),
    });
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/70 p-4 backdrop-blur-sm">
      <div className="max-h-full w-full max-w-3xl overflow-y-auto rounded-2xl bg-neutral-900 p-5 text-white shadow-2xl">
        <div className="mb-3 flex items-center justify-between">
          <h2 className="text-lg font-semibold">Calibrate scale with a card</h2>
          <button type="button" onClick={onCancel} className="rounded-lg px-2 py-1 text-white/60 hover:bg-white/10">
            ✕
          </button>
        </div>

        {step === 'instructions' && (
          <div className="space-y-3 text-sm text-white/80">
            <ol className="list-decimal space-y-1.5 pl-5">
              <li>
                Take any standard-size card: a bank, ID or loyalty card ({CARD_WIDTH_MM} × 53.98 mm, ISO ID-1).
              </li>
              <li>Hold it <b>flat against your forehead</b>, long edge horizontal, centred above your eyes.</li>
              <li>Keep both eyes visible and open, and look straight at the camera.</li>
              <li>Press Capture and hold still for 3 seconds.</li>
            </ol>
            <p className="text-white/50">
              Your iris size is measured once from the card and saved on this device. After that, measurements no
              longer rely on the population average (±4.3%), and the scale error drops to about ±1.5%.
            </p>
            {error && <p className="rounded-lg bg-red-500/15 px-3 py-2 text-red-300">{error}</p>}
            <div className="flex justify-end gap-2 pt-2">
              <button type="button" onClick={onCancel} className="rounded-xl px-4 py-2 hover:bg-white/10">
                Cancel
              </button>
              <button
                type="button"
                onClick={() => {
                  setError(null);
                  setCount(3);
                  setStep('countdown');
                }}
                className="rounded-xl bg-white px-4 py-2 font-medium text-black"
              >
                Capture
              </button>
            </div>
          </div>
        )}

        {step === 'countdown' && (
          <div className="py-10 text-center">
            <div className="text-6xl font-bold tabular-nums">{count}</div>
            <div className="mt-2 text-sm text-white/60">Hold the card flat on your forehead and keep still…</div>
          </div>
        )}

        {step === 'align' && snap && (
          <div className="space-y-3 text-sm">
            <p className="text-white/70">
              Drag the two lines onto the <b>left and right edges of the card</b>. Use the arrows for fine
              adjustment.
            </p>
            <div
              ref={boxRef}
              className="relative w-full touch-none select-none overflow-hidden rounded-xl bg-black"
              onPointerMove={onPointerMove}
              onPointerUp={() => (dragRef.current = null)}
              onPointerCancel={() => (dragRef.current = null)}
            >
              <canvas ref={displayRef} className="block w-full" style={{ height: snap.cropH * scale }} />
              {lines.map((xs, i) => (
                <div
                  key={i}
                  onPointerDown={onPointerDown(i)}
                  className="absolute inset-y-0 -ml-3 w-6 cursor-ew-resize"
                  style={{ left: toDisplay(xs) }}
                >
                  <div className="mx-auto h-full w-px bg-amber-400 shadow-[0_0_0_1px_rgba(0,0,0,0.6)]" />
                  <div className="absolute left-1/2 top-1/2 h-6 w-6 -translate-x-1/2 -translate-y-1/2 rounded-full border-2 border-amber-400 bg-black/40" />
                </div>
              ))}
            </div>

            <div className="flex flex-wrap items-center justify-between gap-2">
              {[0, 1].map((i) => (
                <div key={i} className="flex items-center gap-1">
                  <span className="text-white/50">Line {i + 1}</span>
                  <button type="button" onClick={() => nudge(i, 1)} className="rounded-md bg-white/10 px-2 py-1">
                    ◀
                  </button>
                  <button type="button" onClick={() => nudge(i, -1)} className="rounded-md bg-white/10 px-2 py-1">
                    ▶
                  </button>
                </div>
              ))}
            </div>

            <div className="rounded-xl bg-white/5 px-3 py-2 font-mono text-xs leading-5 text-white/80">
              <div>card width: {cardPx.toFixed(1)} px → {(CARD_WIDTH_MM / cardPx).toFixed(3)} mm/px</div>
              {result && (
                <>
                  <div>
                    your iris diameter: <b className="text-emerald-300">{result.irisMm.toFixed(2)} mm</b> (average adult
                    11.7 ± 0.5)
                  </div>
                  <div>
                    distance ≈ {result.distanceMm.toFixed(0)} mm · card-to-iris plane offset{' '}
                    {result.planeOffsetMm.toFixed(1)} mm
                  </div>
                </>
              )}
            </div>
            {result && !plausible && (
              <p className="rounded-lg bg-amber-500/15 px-3 py-2 text-amber-300">
                That iris size is outside the normal adult range (10–13.5 mm). Check that the lines sit exactly on the
                card edges and that the card was flat, or retake.
              </p>
            )}

            <div className="flex justify-end gap-2 pt-1">
              <button
                type="button"
                onClick={() => {
                  setSnap(null);
                  setStep('instructions');
                }}
                className="rounded-xl px-4 py-2 hover:bg-white/10"
              >
                Retake
              </button>
              <button
                type="button"
                disabled={!result || !plausible}
                onClick={save}
                className="rounded-xl bg-emerald-500 px-4 py-2 font-medium text-black disabled:opacity-40"
              >
                Save calibration
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
