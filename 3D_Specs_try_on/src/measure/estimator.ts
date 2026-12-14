import { FEATURES, LANDMARK_SIGMA_MM, UNAVAILABLE, type FeatureDef } from './features';
import { pointDistance, type MetricFace } from './geometry';

export type Confidence = 'high' | 'medium' | 'low' | 'n/a';

export interface ReportRow {
  id: string;
  label: string;
  valueMm: number | null;
  /** Approx. 95 % range (±2σ), mm. */
  rangeMm: number | null;
  confidence: Confidence;
  samples: number;
  note?: string;
  feature?: FeatureDef;
}

export interface Report {
  rows: ReportRow[];
  distance: ReportRow;
  samples: number;
}

const WINDOW = 150; // ~5 s at 30 fps: continuous, but steady
const MIN_SAMPLES = 15;
/** Consecutive video frames are correlated; count roughly every 4th as independent. */
const CORRELATION = 4;

function median(sorted: number[]): number {
  const n = sorted.length;
  const m = n >> 1;
  return n % 2 ? sorted[m] : (sorted[m - 1] + sorted[m]) / 2;
}

function robustStats(values: number[]): { median: number; sigma: number } {
  const sorted = [...values].sort((a, b) => a - b);
  const med = median(sorted);
  const dev = sorted.map((v) => Math.abs(v - med)).sort((a, b) => a - b);
  return { median: med, sigma: 1.4826 * median(dev) };
}

function confidenceFor(rel: number): Confidence {
  if (rel <= 0.04) return 'high';
  if (rel <= 0.1) return 'medium';
  return 'low';
}

/**
 * Rolling, outlier-robust estimator. Each accepted frame adds one sample per feature; the report gives
 * the median over the last WINDOW samples with an error budget of
 *   σ² = (value·σ_scale)² + (frame-noise standard error)² + σ_landmark²
 * and reports ±2σ (≈95 %).
 */
export class MeasurementEstimator {
  private readonly buffers = new Map<string, number[]>();
  private readonly distances: number[] = [];

  constructor(
    private scaleSigmaRel: number,
    private fovSigmaRel: number,
  ) {}

  reset(scaleSigmaRel = this.scaleSigmaRel): void {
    this.scaleSigmaRel = scaleSigmaRel;
    this.buffers.clear();
    this.distances.length = 0;
  }

  add(face: MetricFace): void {
    for (const f of FEATURES) {
      let buf = this.buffers.get(f.id);
      if (!buf) this.buffers.set(f.id, (buf = []));
      buf.push(pointDistance(face.points, f.a, f.b));
      if (buf.length > WINDOW) buf.shift();
    }
    this.distances.push(face.distanceMm);
    if (this.distances.length > WINDOW) this.distances.shift();
  }

  get sampleCount(): number {
    return this.distances.length;
  }

  report(): Report {
    const rows: ReportRow[] = FEATURES.map((f) => {
      const buf = this.buffers.get(f.id) ?? [];
      if (buf.length < MIN_SAMPLES) {
        return { id: f.id, label: f.label, valueMm: null, rangeMm: null, confidence: 'n/a', samples: buf.length, note: f.note, feature: f };
      }
      const { median: v, sigma } = robustStats(buf);
      const se = sigma / Math.sqrt(buf.length / CORRELATION);
      const total = Math.hypot(v * this.scaleSigmaRel, se, LANDMARK_SIGMA_MM[f.kind]);
      return {
        id: f.id,
        label: f.label,
        valueMm: v,
        rangeMm: 2 * total,
        confidence: confidenceFor((2 * total) / v),
        samples: buf.length,
        note: f.note,
        feature: f,
      };
    });

    for (const u of UNAVAILABLE) {
      rows.push({ id: u.id, label: u.label, valueMm: null, rangeMm: null, confidence: 'n/a', samples: 0, note: u.reason });
    }

    let distance: ReportRow = {
      id: 'distance',
      label: 'Camera-to-face distance',
      valueMm: null,
      rangeMm: null,
      confidence: 'n/a',
      samples: this.distances.length,
    };
    if (this.distances.length >= MIN_SAMPLES) {
      const { median: d, sigma } = robustStats(this.distances);
      const total = Math.hypot(d * this.scaleSigmaRel, d * this.fovSigmaRel, sigma / Math.sqrt(this.distances.length / CORRELATION));
      distance = {
        ...distance,
        valueMm: d,
        rangeMm: 2 * total,
        confidence: confidenceFor((2 * total) / d),
        note: 'Depends on the assumed camera FOV (set with ?fov=) as well as the scale',
      };
    }

    return { rows, distance, samples: this.distances.length };
  }
}
