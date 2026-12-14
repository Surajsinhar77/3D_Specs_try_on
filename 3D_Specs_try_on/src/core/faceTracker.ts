import { FaceLandmarker, FilesetResolver } from '@mediapipe/tasks-vision';
import type { TrackingResult } from '../types/eyewear';

// Pinned to the installed @mediapipe/tasks-vision version. Swap these for self-hosted
// URLs (e.g. copy node_modules/@mediapipe/tasks-vision/wasm to public/) in production.
export const MEDIAPIPE_WASM_URL = 'https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@1.4.0/wasm';
export const FACE_LANDMARKER_MODEL_URL =
  'https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task';

export class FaceTracker {
  private landmarker: FaceLandmarker | null = null;
  private lastTimestamp = -1;
  delegate: 'GPU' | 'CPU' = 'GPU';

  async init(preferred: 'GPU' | 'CPU' = 'GPU'): Promise<void> {
    const fileset = await FilesetResolver.forVisionTasks(MEDIAPIPE_WASM_URL);
    const create = (delegate: 'GPU' | 'CPU') =>
      FaceLandmarker.createFromOptions(fileset, {
        baseOptions: { modelAssetPath: FACE_LANDMARKER_MODEL_URL, delegate },
        runningMode: 'VIDEO',
        numFaces: 1,
        outputFaceBlendshapes: false,
        outputFacialTransformationMatrixes: true,
      });

    try {
      this.landmarker = await create(preferred);
      this.delegate = preferred;
    } catch (err) {
      if (preferred === 'CPU') throw err;
      console.warn('[FaceTracker] GPU delegate failed, falling back to CPU', err);
      this.landmarker = await create('CPU');
      this.delegate = 'CPU';
    }
  }

  /** Runs detection on the current video frame. Returns null if no face is found or the frame was already processed. */
  detect(video: HTMLVideoElement, timestampMs: number): TrackingResult | null | undefined {
    if (!this.landmarker || video.readyState < 2) return undefined;
    // detectForVideo needs strictly increasing timestamps.
    if (timestampMs <= this.lastTimestamp) return undefined;
    this.lastTimestamp = timestampMs;

    const result = this.landmarker.detectForVideo(video, timestampMs);
    const landmarks = result.faceLandmarks[0];
    if (!landmarks) return null;
    return {
      landmarks,
      matrix: result.facialTransformationMatrixes?.[0]?.data ?? null,
    };
  }

  dispose(): void {
    this.landmarker?.close();
    this.landmarker = null;
  }
}
