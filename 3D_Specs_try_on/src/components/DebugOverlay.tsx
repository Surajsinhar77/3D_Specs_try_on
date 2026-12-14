import type { NormalizedLandmark } from '@mediapipe/tasks-vision';
import type { Ref } from 'react';
import { LM } from '../core/eyewearController';

const KEY_POINTS: Array<[number, string]> = [
  [LM.NOSE_BRIDGE, '#ff3b6b'],
  [LM.RIGHT_EYE_OUTER, '#ffd23b'],
  [LM.LEFT_EYE_OUTER, '#ffd23b'],
  [LM.RIGHT_IRIS, '#3bc8ff'],
  [LM.LEFT_IRIS, '#3bc8ff'],
];

/** 2D canvas over the video that draws landmark dots. Mirrored with the video. */
export function DebugOverlay({ canvasRef, visible }: { canvasRef: Ref<HTMLCanvasElement>; visible: boolean }) {
  return (
    <canvas
      ref={canvasRef}
      className="pointer-events-none absolute inset-0 h-full w-full -scale-x-100"
      style={{ display: visible ? 'block' : 'none' }}
    />
  );
}

export function drawLandmarks(canvas: HTMLCanvasElement, landmarks: NormalizedLandmark[] | null): void {
  const w = canvas.clientWidth;
  const h = canvas.clientHeight;
  if (canvas.width !== w || canvas.height !== h) {
    canvas.width = w;
    canvas.height = h;
  }
  const ctx = canvas.getContext('2d');
  if (!ctx) return;
  ctx.clearRect(0, 0, w, h);
  if (!landmarks) return;

  ctx.fillStyle = 'rgba(0, 255, 136, 0.55)';
  for (const p of landmarks) {
    ctx.fillRect(p.x * w - 1, p.y * h - 1, 2, 2);
  }
  for (const [index, color] of KEY_POINTS) {
    const p = landmarks[index];
    if (!p) continue;
    ctx.beginPath();
    ctx.arc(p.x * w, p.y * h, 4, 0, Math.PI * 2);
    ctx.fillStyle = color;
    ctx.fill();
  }
}
