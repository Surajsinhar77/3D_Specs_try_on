import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { DRACOLoader } from 'three/addons/loaders/DRACOLoader.js';
import type { CatalogItem, TrackingResult } from '../types/eyewear';
import { FRAME_WIDTH, createProceduralGlasses, disposeObject } from './procedural/glassesFactory';
import { createHeadOccluder } from './procedural/occluder';
import { TRACKING_FOV_DEG } from './sceneManager';

// Landmark indices (MediaPipe Face Mesh, 478-point topology).
export const LM = {
  NOSE_BRIDGE: 168,
  RIGHT_EYE_OUTER: 33,
  LEFT_EYE_OUTER: 263,
  RIGHT_IRIS: 468,
  LEFT_IRIS: 473,
} as const;

const HIDE_AFTER_MISSED_FRAMES = 6;

export interface ControllerOptions {
  /** 0..1, higher = snappier, lower = smoother. */
  positionAlpha: number;
  rotationAlpha: number;
  scaleAlpha: number;
}

const DEFAULTS: ControllerOptions = { positionAlpha: 0.5, rotationAlpha: 0.45, scaleAlpha: 0.3 };

/**
 * Places the eyewear on the tracked face.
 *  - anchor: landmark #168 unprojected onto the face's depth plane
 *  - rotation: quaternion from the facial transformation matrix
 *  - scale: 3D outer-eye-corner span (#33 to #263) in world units, so it holds up under head yaw
 *  - smoothing: lerp for position and scale, slerp for rotation
 */
export class EyewearController {
  /** Smoothed head anchor; children are in eye-span units. */
  readonly anchor = new THREE.Group();
  private readonly holder = new THREE.Group();
  private readonly wireframe: THREE.Mesh;
  private frame: THREE.Object3D | null = null;
  private loadToken = 0;
  private hasPose = false;
  private missed = 0;
  private readonly opts: ControllerOptions;

  private readonly gltfLoader: GLTFLoader;
  private dracoLoader: DRACOLoader | null = null;

  // scratch objects (no per-frame allocation)
  private readonly m = new THREE.Matrix4();
  private readonly tPos = new THREE.Vector3();
  private readonly tQuat = new THREE.Quaternion();
  private readonly tScl = new THREE.Vector3();
  private readonly targetPos = new THREE.Vector3();

  constructor(scene: THREE.Scene, opts: Partial<ControllerOptions> = {}) {
    this.opts = { ...DEFAULTS, ...opts };
    const { occluder, wireframe } = createHeadOccluder();
    this.wireframe = wireframe;
    this.anchor.add(occluder, wireframe, this.holder);
    this.anchor.visible = false;
    scene.add(this.anchor);

    this.gltfLoader = new GLTFLoader();
  }

  setDebug(enabled: boolean): void {
    this.wireframe.visible = enabled;
  }

  /** Swaps the active frame and frees the previous one's GPU memory. */
  async setFrame(item: CatalogItem): Promise<void> {
    const token = ++this.loadToken;
    let next: THREE.Object3D;

    if (item.modelPath) {
      try {
        next = await this.loadGlb(item.modelPath);
      } catch (err) {
        console.warn(`[Eyewear] failed to load ${item.modelPath}, using procedural frame`, err);
        next = createProceduralGlasses(item);
      }
    } else {
      next = createProceduralGlasses(item);
    }

    if (token !== this.loadToken) {
      disposeObject(next); // a newer request won the race
      return;
    }

    if (this.frame) {
      this.holder.remove(this.frame);
      disposeObject(this.frame);
    }
    this.frame = next;
    this.holder.add(next);
    this.holder.scale.setScalar(item.scaleOffset);
    this.holder.position.set(0, item.yOffset, 0);
  }

  private async loadGlb(path: string): Promise<THREE.Object3D> {
    if (!this.dracoLoader) {
      // three ships its own decoder (bundled by Vite, fetched only when a .glb is loaded).
      this.dracoLoader = new DRACOLoader();
      this.gltfLoader.setDRACOLoader(this.dracoLoader);
    }
    const gltf = await this.gltfLoader.loadAsync(path);
    const model = gltf.scene;
    // Models are authored with the pivot at the nose bridge; normalise width to FRAME_WIDTH.
    const box = new THREE.Box3().setFromObject(model);
    const width = box.max.x - box.min.x;
    if (width > 0) model.scale.multiplyScalar(FRAME_WIDTH / width);
    return model;
  }

  /**
   * @param result tracking output, or null when no face was found this frame
   * @param aspect video width / height (the canvas matches the video's aspect ratio)
   */
  update(result: TrackingResult | null, aspect: number): void {
    if (!result || !result.matrix) {
      if (++this.missed > HIDE_AFTER_MISSED_FRAMES) {
        this.anchor.visible = false;
        this.hasPose = false;
      }
      return;
    }
    this.missed = 0;

    const { landmarks, matrix } = result;
    this.m.fromArray(matrix);
    this.m.decompose(this.tPos, this.tQuat, this.tScl);

    // Depth of the face plane in cm (camera looks down -Z).
    const depth = this.tPos.z < -5 ? this.tPos.z : -50;
    const tanHalf = Math.tan(THREE.MathUtils.degToRad(TRACKING_FOV_DEG / 2));
    const worldPerUnitHeight = 2 * tanHalf * -depth; // world size of the full image height at `depth`

    // Anchor: unproject the nose bridge onto the face depth plane.
    const nb = landmarks[LM.NOSE_BRIDGE];
    this.targetPos.set(
      (nb.x * 2 - 1) * tanHalf * aspect * -depth,
      -(nb.y * 2 - 1) * tanHalf * -depth,
      depth,
    );

    // Scale: 3D eye-corner span, in image-height units, converted to world units.
    // Landmark z is roughly on the same scale as x (normalised by image width).
    const r = landmarks[LM.RIGHT_EYE_OUTER];
    const l = landmarks[LM.LEFT_EYE_OUTER];
    const dx = (l.x - r.x) * aspect;
    const dy = l.y - r.y;
    const dz = (l.z - r.z) * aspect;
    const targetScale = Math.hypot(dx, dy, dz) * worldPerUnitHeight;

    if (!this.hasPose) {
      this.anchor.position.copy(this.targetPos);
      this.anchor.quaternion.copy(this.tQuat);
      this.anchor.scale.setScalar(targetScale);
      this.hasPose = true;
    } else {
      this.anchor.position.lerp(this.targetPos, this.opts.positionAlpha);
      this.anchor.quaternion.slerp(this.tQuat, this.opts.rotationAlpha);
      const s = THREE.MathUtils.lerp(this.anchor.scale.x, targetScale, this.opts.scaleAlpha);
      this.anchor.scale.setScalar(s);
    }
    this.anchor.visible = true;
  }

  dispose(): void {
    this.loadToken++;
    if (this.frame) disposeObject(this.frame);
    this.frame = null;
    disposeObject(this.anchor);
    this.anchor.removeFromParent();
    this.dracoLoader?.dispose();
  }
}
