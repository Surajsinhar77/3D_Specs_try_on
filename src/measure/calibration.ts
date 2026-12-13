/**
 * Scale calibration. Without calibration the scale comes from the population-average iris
 * (horizontal visible iris diameter ≈ 11.7 ± 0.5 mm in adults). With a card held flat on the forehead
 * (ISO/IEC 7810 ID-1: 85.60 mm wide) the person's own iris diameter is measured once and then used
 * for every frame.
 */
export const IRIS_PRIOR_MM = 11.7;
export const IRIS_PRIOR_SIGMA_REL = 0.5 / 11.7; // ≈ 4.3 %, the spread between people
export const CARD_WIDTH_MM = 85.6;
export const CARD_THICKNESS_MM = 0.76;
/** Relative scale uncertainty after card calibration: edge alignment, card tilt, plane offset. */
export const CARD_SIGMA_REL = 0.015;

export type ScaleSource = 'prior' | 'card';

export interface ScaleCalibration {
  source: ScaleSource;
  irisMm: number;
  sigmaRel: number;
  calibratedAt?: string;
}

export const PRIOR_CALIBRATION: ScaleCalibration = {
  source: 'prior',
  irisMm: IRIS_PRIOR_MM,
  sigmaRel: IRIS_PRIOR_SIGMA_REL,
};

const STORAGE_KEY = 'measure.irisCalibration.v1';

export function loadCalibration(): ScaleCalibration {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return PRIOR_CALIBRATION;
    const c = JSON.parse(raw) as ScaleCalibration;
    if (c.source === 'card' && c.irisMm > 9 && c.irisMm < 14) return c;
  } catch {
    /* ignore corrupt storage */
  }
  return PRIOR_CALIBRATION;
}

export function saveCalibration(c: ScaleCalibration): void {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(c));
}

export function clearCalibration(): void {
  localStorage.removeItem(STORAGE_KEY);
}

export interface CardCaptureSample {
  /** Mean horizontal iris diameter in px over the frames just before capture. */
  irisPx: number;
  /** (iris z − forehead z), normalised MediaPipe units: positive when the iris is behind the forehead. */
  irisBehindForeheadNorm: number;
  width: number;
  focalPx: number;
}

export interface CardResult {
  irisMm: number;
  distanceMm: number;
  planeOffsetMm: number;
}

/**
 * The card lies on the forehead, slightly closer to the camera than the irises, so its
 * mm-per-pixel is corrected to the iris plane: s_iris = s_card · (Z_card + Δ) / Z_card.
 */
export function irisFromCard(cardPx: number, s: CardCaptureSample): CardResult {
  const mmPerPxCard = CARD_WIDTH_MM / cardPx;
  const zCard = s.focalPx * mmPerPxCard;
  const planeOffsetMm = Math.max(0, s.irisBehindForeheadNorm * s.width * mmPerPxCard) + CARD_THICKNESS_MM / 2;
  const mmPerPxIris = (mmPerPxCard * (zCard + planeOffsetMm)) / zCard;
  return { irisMm: s.irisPx * mmPerPxIris, distanceMm: zCard + planeOffsetMm, planeOffsetMm };
}
