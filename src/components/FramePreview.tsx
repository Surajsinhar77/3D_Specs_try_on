import { useEffect, useRef } from 'react';
import * as THREE from 'three';
import { detectDeviceProfile } from '../core/deviceProfile';
import { createProceduralGlasses, disposeObject } from '../core/procedural/glassesFactory';
import type { CatalogItem } from '../types/eyewear';

/**
 * Camera-free 360° turntable of the selected frame (open with `?preview`).
 * Useful to inspect procedural frames without face tracking. Add `&angle=<deg>` to freeze the rotation.
 */
export function FramePreview({ item }: { item: CatalogItem | null }) {
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas || !item) return;
    const profile = detectDeviceProfile();
    const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
    renderer.setPixelRatio(profile.pixelRatio);
    renderer.setClearColor(0xf4f4f6, 1);

    const scene = new THREE.Scene();
    scene.add(new THREE.HemisphereLight(0xffffff, 0x9999aa, 1.8));
    const key = new THREE.DirectionalLight(0xffffff, 2);
    key.position.set(2, 3, 4);
    scene.add(key);

    const camera = new THREE.PerspectiveCamera(30, 1, 0.1, 100);
    camera.position.set(0, 0.45, 3.6);
    camera.lookAt(0, -0.15, -0.5);

    const pivot = new THREE.Group();
    pivot.position.z = -0.5; // spin around the middle of the frame, not the nose bridge
    const glasses = createProceduralGlasses(item);
    glasses.position.z = 0.5;
    pivot.add(glasses);
    scene.add(pivot);

    const fixedAngle = new URLSearchParams(window.location.search).get('angle');
    const resize = () => {
      const { clientWidth: w, clientHeight: h } = canvas;
      renderer.setSize(w, h, false);
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
    };
    resize();
    window.addEventListener('resize', resize);

    let raf = 0;
    const loop = (t: number) => {
      raf = requestAnimationFrame(loop);
      pivot.rotation.y =
        fixedAngle !== null ? THREE.MathUtils.degToRad(Number(fixedAngle) || 0) : Math.sin(t / 2500) * 1.2;
      renderer.render(scene, camera);
    };
    raf = requestAnimationFrame(loop);

    return () => {
      cancelAnimationFrame(raf);
      window.removeEventListener('resize', resize);
      disposeObject(glasses);
      renderer.dispose();
    };
  }, [item]);

  return <canvas ref={canvasRef} className="h-full w-full" />;
}
