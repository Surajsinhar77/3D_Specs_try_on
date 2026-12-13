import type { NormalizedLandmark } from '@mediapipe/tasks-vision';

export type FrameStyle = 'wayfarer' | 'aviator' | 'round';

/** One SKU entry from public/catalog.json. */
export interface CatalogItem {
  id: string;
  name: string;
  style: FrameStyle;
  /** Optional Draco-compressed .glb (pivot at nose bridge). Falls back to the procedural frame. */
  modelPath?: string;
  frameColor: string;
  lensColor: string;
  lensOpacity: number;
  metalness: number;
  roughness: number;
  /** Multiplier on the default frame width (1 = standard fit). */
  scaleOffset: number;
  /** Vertical nudge in eye-span units (+ = up). */
  yOffset: number;
}

export interface Catalog {
  version: number;
  frames: CatalogItem[];
}

/** Per-frame tracking output handed from the tracker to the eyewear controller. */
export interface TrackingResult {
  landmarks: NormalizedLandmark[];
  /** Column-major 4x4 facial transformation matrix (cm, camera space). */
  matrix: number[] | null;
}

export interface DeviceProfile {
  isLowEnd: boolean;
  pixelRatio: number;
  camera: { width: number; height: number };
  antialias: boolean;
  delegate: 'GPU' | 'CPU';
}
