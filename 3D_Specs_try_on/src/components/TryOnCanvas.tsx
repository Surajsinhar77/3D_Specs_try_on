import { useEffect, useImperativeHandle, useRef, useState, type Ref } from 'react';
import { detectDeviceProfile } from '../core/deviceProfile';
import { EyewearController, type PoseStats } from '../core/eyewearController';
import { FaceTracker } from '../core/faceTracker';
import { SceneManager } from '../core/sceneManager';
import type { CatalogItem } from '../types/eyewear';
import { DebugOverlay, drawLandmarks } from './DebugOverlay';

export interface TryOnHandle {
  /** Video + eyewear composited into a PNG data URL (mirrored like the preview). */
  capture: () => string | null;
}

export type TryOnStatus = 'loading' | 'camera' | 'running' | 'error';

export interface TryOnStats {
  fps: number;
  pose: PoseStats | null;
  cameraFovDeg: number;
}

interface Props {
  item: CatalogItem | null;
  debug: boolean;
  handleRef?: Ref<TryOnHandle>;
  onStatus?: (status: TryOnStatus, message?: string) => void;
  onStats?: (stats: TryOnStats) => void;
}

export function TryOnCanvas({ item, debug, handleRef, onStatus, onStats }: Props) {
  const videoRef = useRef<HTMLVideoElement>(null);
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const overlayRef = useRef<HTMLCanvasElement>(null);
  const stageRef = useRef<HTMLDivElement>(null);
  const controllerRef = useRef<EyewearController | null>(null);
  const debugRef = useRef(debug);
  const itemRef = useRef(item);
  const statusCb = useRef(onStatus);
  const statsCb = useRef(onStats);
  const [aspect, setAspect] = useState(4 / 3);

  debugRef.current = debug;
  itemRef.current = item;
  statusCb.current = onStatus;
  statsCb.current = onStats;

  useImperativeHandle(handleRef, () => ({
    capture: () => {
      const video = videoRef.current;
      const gl = canvasRef.current;
      if (!video || !gl || !video.videoWidth) return null;
      const out = document.createElement('canvas');
      out.width = video.videoWidth;
      out.height = video.videoHeight;
      const ctx = out.getContext('2d');
      if (!ctx) return null;
      ctx.translate(out.width, 0);
      ctx.scale(-1, 1);
      ctx.drawImage(video, 0, 0, out.width, out.height);
      ctx.drawImage(gl, 0, 0, out.width, out.height);
      return out.toDataURL('image/png');
    },
  }));

  // Camera, tracker, scene and render loop: set up once per mount.
  useEffect(() => {
    const video = videoRef.current!;
    const canvas = canvasRef.current!;
    const stage = stageRef.current!;
    const profile = detectDeviceProfile();
    let cancelled = false;
    let raf = 0;
    let stream: MediaStream | null = null;

    const sceneManager = new SceneManager(canvas, profile);
    const controller = new EyewearController(sceneManager.scene, sceneManager.camera);
    controller.setDebug(debugRef.current);
    controllerRef.current = controller;
    if (itemRef.current) void controller.setFrame(itemRef.current);
    const tracker = new FaceTracker();

    const resize = () => sceneManager.resize(stage.clientWidth, stage.clientHeight);
    const ro = new ResizeObserver(resize);
    ro.observe(stage);

    const start = async () => {
      try {
        statusCb.current?.('loading');
        await tracker.init(profile.delegate);
        if (cancelled) return;

        statusCb.current?.('camera');
        if (!navigator.mediaDevices?.getUserMedia) {
          throw new Error('Camera API unavailable. Open the app over HTTPS or on localhost.');
        }
        stream = await navigator.mediaDevices.getUserMedia({
          audio: false,
          video: {
            facingMode: 'user',
            width: { ideal: profile.camera.width },
            height: { ideal: profile.camera.height },
          },
        });
        if (cancelled) return;
        video.srcObject = stream;
        await video.play();
        if (cancelled) return;
        setAspect(video.videoWidth / video.videoHeight || 4 / 3);
        statusCb.current?.('running');

        let lastVideoTime = -1;
        let frames = 0;
        let fpsWindowStart = performance.now();

        const loop = () => {
          if (cancelled) return;
          raf = requestAnimationFrame(loop);
          const now = performance.now();

          if (video.currentTime !== lastVideoTime) {
            lastVideoTime = video.currentTime;
            const result = tracker.detect(video, now);
            if (result !== undefined) {
              const videoAspect = video.videoWidth / video.videoHeight;
              controller.update(result, videoAspect);
              if (debugRef.current && overlayRef.current) {
                drawLandmarks(overlayRef.current, result?.landmarks ?? null);
              }
              frames++;
            }
          }
          sceneManager.render();

          if (now - fpsWindowStart >= 1000) {
            statsCb.current?.({
              fps: Math.round((frames * 1000) / (now - fpsWindowStart)),
              pose: controller.getPoseStats(),
              cameraFovDeg: sceneManager.longSideFovDeg,
            });
            frames = 0;
            fpsWindowStart = now;
          }
        };
        loop();
      } catch (err) {
        if (cancelled) return;
        console.error(err);
        const message =
          err instanceof DOMException && err.name === 'NotAllowedError'
            ? 'Camera permission denied. Allow camera access and reload.'
            : err instanceof Error
              ? err.message
              : String(err);
        statusCb.current?.('error', message);
      }
    };
    void start();

    return () => {
      cancelled = true;
      cancelAnimationFrame(raf);
      ro.disconnect();
      stream?.getTracks().forEach((t) => t.stop());
      video.srcObject = null;
      controller.dispose();
      controllerRef.current = null;
      tracker.dispose();
      sceneManager.dispose();
    };
  }, []);

  useEffect(() => {
    if (item && controllerRef.current) void controllerRef.current.setFrame(item);
  }, [item]);

  useEffect(() => {
    controllerRef.current?.setDebug(debug);
    if (!debug && overlayRef.current) drawLandmarks(overlayRef.current, null);
  }, [debug]);

  return (
    <div className="flex h-full w-full items-center justify-center overflow-hidden bg-black">
      <div
        ref={stageRef}
        className="relative"
        style={{
          aspectRatio: `${aspect}`,
          width: `min(100vw, calc(100dvh * ${aspect}))`,
        }}
      >
        <video ref={videoRef} playsInline muted className="absolute inset-0 h-full w-full -scale-x-100 object-cover" />
        <canvas ref={canvasRef} className="absolute inset-0 h-full w-full -scale-x-100" />
        <DebugOverlay canvasRef={overlayRef} visible={debug} />
      </div>
    </div>
  );
}
