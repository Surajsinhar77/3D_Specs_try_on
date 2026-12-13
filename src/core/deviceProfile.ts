import type { DeviceProfile } from '../types/eyewear';

/**
 * Cheap heuristics for low-end devices (2 GB RAM / Snapdragon 7xx class).
 * Low-end devices get a 480p camera, a pixel ratio of 1 and no MSAA, to avoid OOM tab crashes.
 */
export function detectDeviceProfile(): DeviceProfile {
  const nav = navigator as Navigator & { deviceMemory?: number };
  const memory = nav.deviceMemory ?? 8;
  const cores = nav.hardwareConcurrency ?? 8;
  const isMobile = /Android|iPhone|iPad|iPod|Mobile/i.test(nav.userAgent);

  const isLowEnd = memory <= 4 || cores <= 4 || (isMobile && memory <= 6);

  return {
    isLowEnd,
    pixelRatio: isLowEnd ? 1 : Math.min(window.devicePixelRatio || 1, 2),
    camera: isLowEnd ? { width: 640, height: 480 } : { width: 1280, height: 720 },
    antialias: !isLowEnd,
    delegate: 'GPU',
  };
}
