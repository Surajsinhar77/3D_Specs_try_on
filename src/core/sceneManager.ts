import * as THREE from 'three';
import type { DeviceProfile } from '../types/eyewear';

/**
 * Vertical FOV that MediaPipe's face-geometry module assumes when it solves the facial
 * transformation matrix. Real webcams are much narrower: 63° vertical is about 96° horizontal at 16:9.
 */
export const MEDIAPIPE_VERTICAL_FOV_DEG = 63;

/**
 * Assumed FOV of the real camera, measured across the longer image side.
 * Laptop webcams are typically 60–70° and phone front cameras 65–75°.
 * Override it to calibrate with a URL parameter: `?fov=70`.
 */
export const DEFAULT_CAMERA_FOV_DEG = 62;

export function cameraFovSetting(): { deg: number; fromUrl: boolean } {
  const v = Number(new URLSearchParams(window.location.search).get('fov'));
  const ok = Number.isFinite(v) && v >= 20 && v <= 120;
  return { deg: ok ? v : DEFAULT_CAMERA_FOV_DEG, fromUrl: ok };
}

export function cameraFovFromUrl(): number {
  return cameraFovSetting().deg;
}

/** Vertical FOV (degrees) for a camera whose longer side spans `longSideFovDeg`. */
export function verticalFovDeg(longSideFovDeg: number, aspect: number): number {
  if (aspect <= 1) return longSideFovDeg; // portrait: the vertical side is the long side
  const half = THREE.MathUtils.degToRad(longSideFovDeg / 2);
  return THREE.MathUtils.radToDeg(2 * Math.atan(Math.tan(half) / aspect));
}

export class SceneManager {
  readonly renderer: THREE.WebGLRenderer;
  readonly scene = new THREE.Scene();
  readonly camera: THREE.PerspectiveCamera;
  readonly longSideFovDeg: number;

  constructor(canvas: HTMLCanvasElement, profile: DeviceProfile, longSideFovDeg = cameraFovFromUrl()) {
    this.longSideFovDeg = longSideFovDeg;
    this.renderer = new THREE.WebGLRenderer({
      canvas,
      alpha: true,
      antialias: profile.antialias,
      preserveDrawingBuffer: true, // needed to read pixels for snapshots
      powerPreference: profile.isLowEnd ? 'low-power' : 'high-performance',
    });
    this.renderer.setClearColor(0x000000, 0);
    this.renderer.setPixelRatio(profile.pixelRatio);
    this.renderer.outputColorSpace = THREE.SRGBColorSpace;

    // Camera at the origin looking down -Z, like MediaPipe's face-geometry camera (units: cm).
    // Its FOV models the real webcam, so depth-extended parts (temple arms) get realistic perspective.
    this.camera = new THREE.PerspectiveCamera(verticalFovDeg(longSideFovDeg, 4 / 3), 4 / 3, 1, 1000);

    // Simple lights: no HDRI, no multi-pass physical shaders.
    this.scene.add(new THREE.HemisphereLight(0xffffff, 0x444455, 1.6));
    const key = new THREE.DirectionalLight(0xffffff, 1.8);
    key.position.set(20, 30, 40);
    this.scene.add(key);
  }

  resize(width: number, height: number): void {
    if (width === 0 || height === 0) return;
    this.renderer.setSize(width, height, false);
    this.camera.aspect = width / height;
    this.camera.fov = verticalFovDeg(this.longSideFovDeg, this.camera.aspect);
    this.camera.updateProjectionMatrix();
  }

  render(): void {
    this.renderer.render(this.scene, this.camera);
  }

  dispose(): void {
    this.renderer.dispose();
  }
}
