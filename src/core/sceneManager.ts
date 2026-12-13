import * as THREE from 'three';
import type { DeviceProfile } from '../types/eyewear';

/** Vertical FOV that MediaPipe's face-geometry module assumes for its virtual camera. */
export const TRACKING_FOV_DEG = 63;

export class SceneManager {
  readonly renderer: THREE.WebGLRenderer;
  readonly scene = new THREE.Scene();
  readonly camera: THREE.PerspectiveCamera;

  constructor(canvas: HTMLCanvasElement, profile: DeviceProfile) {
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
    this.camera = new THREE.PerspectiveCamera(TRACKING_FOV_DEG, 4 / 3, 1, 1000);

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
    this.camera.updateProjectionMatrix();
  }

  render(): void {
    this.renderer.render(this.scene, this.camera);
  }

  dispose(): void {
    this.renderer.dispose();
  }
}
