import { useEffect, useRef, type RefObject } from 'react';
import * as THREE from 'three';

/**
 * Small rotating point-cloud view of the metric 3D face (mm). The depth comes from MediaPipe's
 * learned face model, scaled by the iris; it is not a measured depth map.
 */
export function FaceMesh3D({ pointsRef }: { pointsRef: RefObject<Float32Array | null> }) {
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const canvas = canvasRef.current!;
    const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(30, 1, 10, 2000);
    camera.position.set(0, 0, 520);

    const count = 478;
    const positions = new Float32Array(count * 3);
    const geometry = new THREE.BufferGeometry();
    geometry.setAttribute('position', new THREE.BufferAttribute(positions, 3));
    const material = new THREE.PointsMaterial({ color: 0x34d399, size: 2.5, sizeAttenuation: false });
    const cloud = new THREE.Points(geometry, material);
    const group = new THREE.Group();
    group.add(cloud);
    scene.add(group);

    const resize = () => {
      const w = canvas.clientWidth;
      const h = canvas.clientHeight;
      renderer.setSize(w, h, false);
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
    };
    resize();
    const ro = new ResizeObserver(resize);
    ro.observe(canvas);

    let raf = 0;
    const loop = (t: number) => {
      raf = requestAnimationFrame(loop);
      const src = pointsRef.current;
      if (src && src.length >= count * 3) {
        let cx = 0, cy = 0, cz = 0;
        for (let i = 0; i < count; i++) {
          cx += src[i * 3]; cy += src[i * 3 + 1]; cz += src[i * 3 + 2];
        }
        cx /= count; cy /= count; cz /= count;
        for (let i = 0; i < count; i++) {
          // camera space (+y down, +z away) to display space (+y up, +z toward the viewer)
          positions[i * 3] = src[i * 3] - cx;
          positions[i * 3 + 1] = -(src[i * 3 + 1] - cy);
          positions[i * 3 + 2] = -(src[i * 3 + 2] - cz);
        }
        geometry.attributes.position.needsUpdate = true;
        geometry.computeBoundingSphere();
      }
      group.rotation.y = Math.sin(t / 1800) * 0.9;
      renderer.render(scene, camera);
    };
    raf = requestAnimationFrame(loop);

    return () => {
      cancelAnimationFrame(raf);
      ro.disconnect();
      geometry.dispose();
      material.dispose();
      renderer.dispose();
    };
  }, [pointsRef]);

  return <canvas ref={canvasRef} className="h-56 w-full rounded-xl bg-black/40" />;
}
