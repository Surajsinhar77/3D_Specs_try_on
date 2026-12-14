import type { NormalizedLandmark } from '@mediapipe/tasks-vision';
import { useCallback, useEffect, useRef, useState, type ReactNode } from 'react';
import { FaceTracker } from '../../core/faceTracker';
import { cameraFovSetting } from '../../core/sceneManager';
import {
  PRIOR_CALIBRATION,
  clearCalibration,
  loadCalibration,
  saveCalibration,
  type ScaleCalibration,
} from '../../measure/calibration';
import { MeasurementEstimator, type Report } from '../../measure/estimator';
import { FEATURES } from '../../measure/features';
import {
  FOREHEAD_CENTER,
  IRIS_LEFT,
  IRIS_RIGHT,
  eyeOpenness,
  focalLengthPx,
  measureIris,
  poseFromMatrix,
  toMetric,
  type HeadPose,
  type ImageGeometry,
} from '../../measure/geometry';
import { CardCalibration, type CardCapture } from './CardCalibration';
import { FaceMesh3D } from './FaceMesh3D';
import { MeasureReport, formatMm } from './MeasureReport';

// Gating: only near-frontal, open-eyed, steady frames are used for measurements.
const MAX_YAW_DEG = 12;
const MAX_PITCH_DEG = 15;
const MIN_EYE_OPENNESS = 0.14;
const MIN_IRIS_PX = 14;
const MAX_MOTION_IRIS_PER_FRAME = 0.15; // nose-bridge movement per frame, in iris diameters
const UI_INTERVAL_MS = 250;

type Status = 'loading' | 'camera' | 'running' | 'error';

interface LiveState {
  fps: number;
  pose: HeadPose | null;
  distanceMm: number | null;
  irisPx: number | null;
  mmPerPx: number | null;
  hints: string[];
  accepted: boolean;
  resolution: string;
}

interface RecentSample {
  irisPx: number;
  zDiff: number;
  forehead: { x: number; y: number };
  t: number;
}

export function MeasureView({ header }: { header: ReactNode }) {
  const videoRef = useRef<HTMLVideoElement>(null);
  const overlayRef = useRef<HTMLCanvasElement>(null);
  const stageRef = useRef<HTMLDivElement>(null);

  const [status, setStatus] = useState<Status>('loading');
  const [error, setError] = useState<string | null>(null);
  const [aspect, setAspect] = useState(16 / 9);
  const [calibration, setCalibration] = useState<ScaleCalibration>(loadCalibration);
  const [report, setReport] = useState<Report | null>(null);
  const [live, setLive] = useState<LiveState | null>(null);
  const [selectedId, setSelectedId] = useState<string | null>(null);
  const [showMesh, setShowMesh] = useState(true);
  const [calibrating, setCalibrating] = useState(false);

  const fov = useRef(cameraFovSetting()).current;
  const calibrationRef = useRef(calibration);
  const selectedRef = useRef(selectedId);
  const showMeshRef = useRef(showMesh);
  const reportRef = useRef<Report | null>(null);
  const estimatorRef = useRef(new MeasurementEstimator(calibration.sigmaRel, fov.fromUrl ? 0.03 : 0.12));
  const pointsRef = useRef<Float32Array | null>(null);
  const recentRef = useRef<RecentSample[]>([]);
  const geomRef = useRef<ImageGeometry | null>(null);

  selectedRef.current = selectedId;
  showMeshRef.current = showMesh;

  const applyCalibration = useCallback((c: ScaleCalibration) => {
    calibrationRef.current = c;
    setCalibration(c);
    estimatorRef.current.reset(c.sigmaRel);
    reportRef.current = null;
    setReport(null);
  }, []);

  useEffect(() => {
    const video = videoRef.current!;
    const tracker = new FaceTracker();
    let cancelled = false;
    let raf = 0;
    let stream: MediaStream | null = null;

    const start = async () => {
      try {
        setStatus('loading');
        await tracker.init('GPU');
        if (cancelled) return;
        setStatus('camera');
        if (!navigator.mediaDevices?.getUserMedia) {
          throw new Error('Camera API unavailable. Open the app over HTTPS or on localhost.');
        }
        // Measurement favours resolution: more pixels across the iris = less scale noise.
        stream = await navigator.mediaDevices.getUserMedia({
          audio: false,
          video: { facingMode: 'user', width: { ideal: 1920 }, height: { ideal: 1080 } },
        });
        if (cancelled) return;
        video.srcObject = stream;
        await video.play();
        if (cancelled) return;
        setAspect(video.videoWidth / video.videoHeight || 16 / 9);
        setStatus('running');

        let lastVideoTime = -1;
        let lastUi = 0;
        let frames = 0;
        let fpsStart = performance.now();
        let fps = 0;
        let prevNose: { x: number; y: number } | null = null;
        let lastLive: Omit<LiveState, 'fps' | 'resolution'> = {
          pose: null,
          distanceMm: null,
          irisPx: null,
          mmPerPx: null,
          hints: ['No face detected'],
          accepted: false,
        };

        const loop = () => {
          if (cancelled) return;
          raf = requestAnimationFrame(loop);
          const now = performance.now();
          if (video.currentTime === lastVideoTime) return;
          lastVideoTime = video.currentTime;

          const result = tracker.detect(video, now);
          if (result === undefined) return;
          frames++;

          const g: ImageGeometry = {
            width: video.videoWidth,
            height: video.videoHeight,
            focalPx: focalLengthPx(video.videoWidth, video.videoHeight, fov.deg),
          };
          geomRef.current = g;

          if (!result) {
            prevNose = null;
            lastLive = { ...lastLive, hints: ['No face detected'], accepted: false };
            drawOverlay(null, null, g);
          } else {
            const lms = result.landmarks;
            const pose = poseFromMatrix(result.matrix);
            const face = toMetric(lms, g, calibrationRef.current.irisMm);
            const iris = measureIris(lms, g);
            const openness = eyeOpenness(lms, g);
            const nose = { x: lms[168].x * g.width, y: lms[168].y * g.height };
            const motion =
              prevNose && iris ? Math.hypot(nose.x - prevNose.x, nose.y - prevNose.y) / iris.diameterPx : 0;
            prevNose = nose;

            const hints: string[] = [];
            const frontal = !!pose && Math.abs(pose.yawDeg) <= MAX_YAW_DEG && Math.abs(pose.pitchDeg) <= MAX_PITCH_DEG;
            const open = openness >= MIN_EYE_OPENNESS;
            const still = motion <= MAX_MOTION_IRIS_PER_FRAME;
            if (!frontal) hints.push('Face the camera straight on');
            if (!open) hints.push('Keep your eyes open');
            if (!still) hints.push('Hold still');
            if (face && face.irisPx < MIN_IRIS_PX) hints.push('Move closer (40–60 cm works best)');
            if (face && face.distanceMm < 280) hints.push('Move back a little');
            if (!face) hints.push('Eyes not visible');
            const accepted = hints.length === 0 && !!face;

            if (accepted && face) {
              estimatorRef.current.add(face);
              pointsRef.current = face.points;
            }
            // Samples for card calibration don't need the distance checks (the card can change tracking slightly).
            if (frontal && open && still && iris) {
              recentRef.current.push({
                irisPx: iris.diameterPx,
                zDiff: iris.zNorm - lms[FOREHEAD_CENTER].z,
                forehead: { x: lms[FOREHEAD_CENTER].x * g.width, y: lms[FOREHEAD_CENTER].y * g.height },
                t: now,
              });
              if (recentRef.current.length > 30) recentRef.current.shift();
            }

            lastLive = {
              pose,
              distanceMm: face?.distanceMm ?? null,
              irisPx: face?.irisPx ?? null,
              mmPerPx: face?.mmPerPx ?? null,
              hints,
              accepted,
            };
            drawOverlay(lms, face?.irisPx ?? null, g);
          }

          if (now - fpsStart >= 1000) {
            fps = Math.round((frames * 1000) / (now - fpsStart));
            frames = 0;
            fpsStart = now;
          }
          if (now - lastUi >= UI_INTERVAL_MS) {
            lastUi = now;
            const r = estimatorRef.current.report();
            reportRef.current = r;
            setReport(r);
            setLive({ ...lastLive, fps, resolution: `${g.width}×${g.height}` });
          }
        };
        loop();
      } catch (err) {
        if (cancelled) return;
        console.error(err);
        setError(
          err instanceof DOMException && err.name === 'NotAllowedError'
            ? 'Camera permission denied. Allow camera access and reload.'
            : err instanceof Error
              ? err.message
              : String(err),
        );
        setStatus('error');
      }
    };

    const drawOverlay = (lms: NormalizedLandmark[] | null, irisPx: number | null, g: ImageGeometry) => {
      const canvas = overlayRef.current;
      const stage = stageRef.current;
      if (!canvas || !stage) return;
      const w = stage.clientWidth;
      const h = stage.clientHeight;
      const dpr = window.devicePixelRatio || 1;
      if (canvas.width !== Math.round(w * dpr) || canvas.height !== Math.round(h * dpr)) {
        canvas.width = Math.round(w * dpr);
        canvas.height = Math.round(h * dpr);
      }
      const ctx = canvas.getContext('2d')!;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.clearRect(0, 0, w, h);
      if (!lms) return;

      // Mirror x so the overlay matches the selfie view while text stays readable.
      const X = (lm: NormalizedLandmark) => (1 - lm.x) * w;
      const Y = (lm: NormalizedLandmark) => lm.y * h;

      if (showMeshRef.current) {
        ctx.fillStyle = 'rgba(52, 211, 153, 0.45)';
        for (const p of lms) ctx.fillRect(X(p) - 0.75, Y(p) - 0.75, 1.5, 1.5);
      }

      // Iris circles: the scale reference.
      if (irisPx) {
        const r = (irisPx / 2) * (w / g.width);
        ctx.strokeStyle = 'rgba(56, 189, 248, 0.9)';
        ctx.lineWidth = 1.5;
        for (const c of [IRIS_RIGHT.center, IRIS_LEFT.center]) {
          ctx.beginPath();
          ctx.arc(X(lms[c]), Y(lms[c]), r, 0, Math.PI * 2);
          ctx.stroke();
        }
      }

      const sel = selectedRef.current;
      for (const f of FEATURES) {
        const a = lms[f.a];
        const b = lms[f.b];
        if (!a || !b) continue;
        const active = f.id === sel;
        if (!active && sel) continue; // when a row is selected, show only that measurement
        ctx.strokeStyle = active ? '#fbbf24' : 'rgba(255, 255, 255, 0.35)';
        ctx.lineWidth = active ? 2.5 : 1;
        ctx.beginPath();
        ctx.moveTo(X(a), Y(a));
        ctx.lineTo(X(b), Y(b));
        ctx.stroke();
        for (const p of [a, b]) {
          ctx.beginPath();
          ctx.arc(X(p), Y(p), active ? 3.5 : 2, 0, Math.PI * 2);
          ctx.fillStyle = active ? '#fbbf24' : 'rgba(255,255,255,0.6)';
          ctx.fill();
        }
        if (active) {
          const row = reportRef.current?.rows.find((r) => r.id === f.id);
          const text = row?.valueMm != null ? `${f.label}: ${formatMm(row.valueMm)} ± ${row.rangeMm!.toFixed(1)} mm` : f.label;
          const mx = (X(a) + X(b)) / 2;
          const my = (Y(a) + Y(b)) / 2;
          ctx.font = '600 13px ui-sans-serif, system-ui';
          const tw = ctx.measureText(text).width;
          ctx.fillStyle = 'rgba(0,0,0,0.75)';
          ctx.fillRect(mx - tw / 2 - 6, my - 26, tw + 12, 20);
          ctx.fillStyle = '#fbbf24';
          ctx.fillText(text, mx - tw / 2, my - 11);
        }
      }
    };

    void start();
    return () => {
      cancelled = true;
      cancelAnimationFrame(raf);
      stream?.getTracks().forEach((t) => t.stop());
      video.srcObject = null;
      tracker.dispose();
    };
  }, [fov]);

  const getCapture = useCallback((): CardCapture | null => {
    const g = geomRef.current;
    const now = performance.now();
    const recent = recentRef.current.filter((s) => now - s.t < 1500);
    if (!g || recent.length < 5) return null;
    const mean = (f: (s: RecentSample) => number) => recent.reduce((acc, s) => acc + f(s), 0) / recent.length;
    return {
      irisPx: mean((s) => s.irisPx),
      irisBehindForeheadNorm: mean((s) => s.zDiff),
      width: g.width,
      focalPx: g.focalPx,
      foreheadPx: { x: mean((s) => s.forehead.x), y: mean((s) => s.forehead.y) },
    };
  }, []);

  const exportReport = (format: 'csv' | 'json') => {
    const r = reportRef.current;
    if (!r) return;
    const meta = {
      generatedAt: new Date().toISOString(),
      scaleSource: calibration.source === 'card' ? 'card-calibrated iris' : 'population-average iris',
      irisDiameterMm: Number(calibration.irisMm.toFixed(2)),
      scaleSigmaPercent: Number((calibration.sigmaRel * 100).toFixed(1)),
      cameraFovDeg: fov.deg,
      cameraFovSource: fov.fromUrl ? 'url' : 'default guess',
      resolution: live?.resolution,
      samples: r.samples,
      disclaimer: 'Estimates from a single RGB camera. Error ranges are model-based (±2σ) and not yet validated against physical measurements.',
    };
    const rows = [...r.rows, r.distance].map((row) => ({
      feature: row.label,
      valueMm: row.valueMm !== null ? Number(row.valueMm.toFixed(1)) : null,
      plusMinusMm: row.rangeMm !== null ? Number(row.rangeMm.toFixed(1)) : null,
      confidence: row.samples === 0 && row.valueMm === null && row.id !== 'distance' ? 'not measurable' : row.confidence,
      samples: row.samples,
      note: row.note ?? '',
    }));
    let blob: Blob;
    if (format === 'json') {
      blob = new Blob([JSON.stringify({ meta, measurements: rows }, null, 2)], { type: 'application/json' });
    } else {
      const esc = (v: unknown) => `"${String(v ?? '').replace(/"/g, '""')}"`;
      const lines = [
        ...Object.entries(meta).map(([k, v]) => `# ${k}: ${v}`),
        'Facial feature,Measurement (mm),± 95% (mm),Confidence,Samples,Note',
        ...rows.map((x) => [x.feature, x.valueMm, x.plusMinusMm, x.confidence, x.samples, x.note].map(esc).join(',')),
      ];
      blob = new Blob([lines.join('\n')], { type: 'text/csv' });
    }
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = `face-measurements-${new Date().toISOString().replace(/[:.]/g, '-')}.${format}`;
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
  };

  const progress = Math.min(1, (report?.samples ?? 0) / 150);

  return (
    <div className="flex h-dvh w-full flex-col bg-neutral-950 text-white lg:flex-row">
      {/* Camera stage */}
      <div className="relative min-h-0 flex-1" style={{ containerType: 'size' }}>
        <div className="absolute inset-0 flex items-center justify-center">
          <div
            ref={stageRef}
            className="relative"
            style={{ aspectRatio: `${aspect}`, width: `min(100cqw, calc(100cqh * ${aspect}))` }}
          >
            <video ref={videoRef} playsInline muted className="absolute inset-0 h-full w-full -scale-x-100 object-cover" />
            <canvas ref={overlayRef} className="pointer-events-none absolute inset-0 h-full w-full" />
          </div>
        </div>

        {status === 'running' && live && (
          <div className="pointer-events-none absolute inset-x-0 top-3 flex justify-center px-3">
            <div
              className={`rounded-xl px-3 py-1.5 text-sm font-medium backdrop-blur ${
                live.accepted ? 'bg-emerald-500/80 text-black' : 'bg-black/70 text-amber-300'
              }`}
            >
              {live.accepted ? 'Measuring: hold this position' : live.hints[0]}
            </div>
          </div>
        )}

        {status !== 'running' && (
          <div className="absolute inset-0 flex items-center justify-center p-6">
            <div className="max-w-sm rounded-2xl bg-black/70 px-5 py-4 text-center text-sm">
              {status === 'error' ? (
                <span className="text-red-300">{error}</span>
              ) : status === 'loading' ? (
                'Loading face tracking model…'
              ) : (
                'Waiting for camera permission…'
              )}
            </div>
          </div>
        )}
      </div>

      {/* Report panel */}
      <aside className="flex max-h-[55dvh] w-full shrink-0 flex-col gap-3 overflow-y-auto border-t border-white/10 bg-neutral-900 p-3 lg:max-h-none lg:w-[460px] lg:border-l lg:border-t-0">
        <div className="flex items-center justify-between">
          <div className="text-base font-semibold">Face measurement</div>
          {header}
        </div>

        {/* Scale source */}
        <div className="rounded-xl bg-white/5 p-3 text-sm">
          <div className="flex items-start justify-between gap-2">
            <div>
              <div className="text-[11px] uppercase tracking-wider text-white/40">Scale reference</div>
              {calibration.source === 'card' ? (
                <div>
                  Card-calibrated iris <b>{calibration.irisMm.toFixed(2)} mm</b>
                  <span className="text-white/50"> · scale ±{(calibration.sigmaRel * 100).toFixed(1)}%</span>
                </div>
              ) : (
                <div>
                  Average adult iris <b>11.7 mm</b>
                  <span className="text-amber-300"> · scale ±{(calibration.sigmaRel * 100).toFixed(1)}%</span>
                </div>
              )}
            </div>
            <div className="flex shrink-0 gap-1">
              <button
                type="button"
                disabled={status !== 'running'}
                onClick={() => setCalibrating(true)}
                className="rounded-lg bg-white px-2.5 py-1.5 text-xs font-medium text-black disabled:opacity-40"
              >
                {calibration.source === 'card' ? 'Recalibrate' : 'Calibrate with card'}
              </button>
              {calibration.source === 'card' && (
                <button
                  type="button"
                  onClick={() => {
                    clearCalibration();
                    applyCalibration(PRIOR_CALIBRATION);
                  }}
                  className="rounded-lg bg-white/10 px-2.5 py-1.5 text-xs"
                >
                  Reset
                </button>
              )}
            </div>
          </div>
        </div>

        {/* Live status */}
        {live && (
          <div className="grid grid-cols-3 gap-2 text-center text-xs">
            <div className="rounded-xl bg-white/5 p-2">
              <div className="text-white/40">Distance</div>
              <div className="font-mono text-sm">
                {live.distanceMm ? `${(live.distanceMm / 10).toFixed(0)} cm` : '–'}
              </div>
            </div>
            <div className="rounded-xl bg-white/5 p-2">
              <div className="text-white/40">Head pose</div>
              <div className="font-mono text-sm">
                {live.pose ? `${live.pose.yawDeg.toFixed(0)}° / ${live.pose.pitchDeg.toFixed(0)}°` : '–'}
              </div>
            </div>
            <div className="rounded-xl bg-white/5 p-2">
              <div className="text-white/40">Iris · res</div>
              <div className="font-mono text-sm">{live.irisPx ? `${live.irisPx.toFixed(0)} px` : '–'}</div>
              <div className="text-[10px] text-white/40">
                {live.resolution} · {live.fps} fps
              </div>
            </div>
          </div>
        )}

        <div>
          <div className="mb-1 flex items-center justify-between text-xs text-white/50">
            <span>Samples in window: {report?.samples ?? 0} / 150</span>
            <label className="flex cursor-pointer items-center gap-1.5">
              <input type="checkbox" checked={showMesh} onChange={(e) => setShowMesh(e.target.checked)} />
              Show landmarks
            </label>
          </div>
          <div className="h-1.5 overflow-hidden rounded-full bg-white/10">
            <div className="h-full bg-emerald-400 transition-all" style={{ width: `${progress * 100}%` }} />
          </div>
        </div>

        <div className="rounded-xl bg-white/5 py-1">
          <MeasureReport report={report} selectedId={selectedId} onSelect={setSelectedId} />
        </div>

        <div>
          <div className="mb-1 text-[11px] uppercase tracking-wider text-white/40">3D facial geometry (mm)</div>
          <FaceMesh3D pointsRef={pointsRef} />
        </div>

        <div className="flex gap-2">
          <button
            type="button"
            onClick={() => exportReport('csv')}
            disabled={!report?.samples}
            className="flex-1 rounded-xl bg-white/10 py-2 text-sm hover:bg-white/15 disabled:opacity-40"
          >
            Export CSV
          </button>
          <button
            type="button"
            onClick={() => exportReport('json')}
            disabled={!report?.samples}
            className="flex-1 rounded-xl bg-white/10 py-2 text-sm hover:bg-white/15 disabled:opacity-40"
          >
            Export JSON
          </button>
          <button
            type="button"
            onClick={() => applyCalibration(calibrationRef.current)}
            className="flex-1 rounded-xl bg-white/10 py-2 text-sm hover:bg-white/15"
          >
            Reset samples
          </button>
        </div>

        <p className="text-[11px] leading-4 text-white/40">
          Estimates from a single RGB camera, processed entirely on this device; no images leave the browser. The ±
          ranges are model-based (≈95%) and not yet validated against physical measurements. Camera FOV assumed{' '}
          {fov.deg}°{fov.fromUrl ? ' (from URL)' : ' (default; set it with ?fov=)'}; this mainly affects the distance.
        </p>
      </aside>

      {calibrating && videoRef.current && (
        <CardCalibration
          video={videoRef.current}
          getCapture={getCapture}
          onCancel={() => setCalibrating(false)}
          onSave={(c) => {
            saveCalibration(c);
            applyCalibration(c);
            setCalibrating(false);
          }}
        />
      )}
    </div>
  );
}
