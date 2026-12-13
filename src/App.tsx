import { useEffect, useRef, useState } from 'react';
import { FrameSwitcher } from './components/FrameSwitcher';
import { SnapshotButton } from './components/SnapshotButton';
import { TryOnCanvas, type TryOnHandle, type TryOnStatus } from './components/TryOnCanvas';
import type { Catalog, CatalogItem } from './types/eyewear';

const STATUS_TEXT: Record<TryOnStatus, string> = {
  loading: 'Loading face tracking model…',
  camera: 'Waiting for camera permission…',
  running: '',
  error: '',
};

export default function App() {
  const [frames, setFrames] = useState<CatalogItem[]>([]);
  const [selected, setSelected] = useState<CatalogItem | null>(null);
  const [debug, setDebug] = useState(false);
  const [status, setStatus] = useState<TryOnStatus>('loading');
  const [error, setError] = useState<string | null>(null);
  const [fps, setFps] = useState(0);
  const tryOn = useRef<TryOnHandle>(null);

  useEffect(() => {
    fetch(`${import.meta.env.BASE_URL}catalog.json`)
      .then((r) => {
        if (!r.ok) throw new Error(`catalog.json: HTTP ${r.status}`);
        return r.json() as Promise<Catalog>;
      })
      .then((catalog) => {
        setFrames(catalog.frames);
        setSelected(catalog.frames[0] ?? null);
      })
      .catch((err: unknown) => {
        setStatus('error');
        setError(err instanceof Error ? err.message : String(err));
      });
  }, []);

  return (
    <div className="relative h-dvh w-full select-none overflow-hidden text-white">
      <TryOnCanvas
        item={selected}
        debug={debug}
        handleRef={tryOn}
        onFps={setFps}
        onStatus={(s, message) => {
          setStatus(s);
          if (message) setError(message);
        }}
      />

      {/* Top bar */}
      <div className="pointer-events-none absolute inset-x-0 top-0 flex items-start justify-between p-4">
        <div className="pointer-events-auto rounded-xl bg-black/50 px-3 py-2 text-sm backdrop-blur">
          <div className="font-semibold">3D Try-On</div>
          {status === 'running' && <div className="text-xs text-white/70">{fps} fps tracking</div>}
        </div>
        <button
          type="button"
          onClick={() => setDebug((d) => !d)}
          className={`pointer-events-auto rounded-xl px-3 py-2 text-sm backdrop-blur ${
            debug ? 'bg-emerald-500 text-black' : 'bg-black/50 text-white'
          }`}
        >
          Debug {debug ? 'on' : 'off'}
        </button>
      </div>

      {/* Status / errors */}
      {status !== 'running' && (
        <div className="absolute inset-0 flex items-center justify-center p-6">
          <div className="max-w-sm rounded-2xl bg-black/70 px-5 py-4 text-center text-sm backdrop-blur">
            {status === 'error' ? <span className="text-red-300">{error}</span> : STATUS_TEXT[status]}
          </div>
        </div>
      )}

      {/* Bottom controls */}
      <div className="absolute inset-x-0 bottom-0 flex flex-col items-center gap-3 p-4 pb-[max(1rem,env(safe-area-inset-bottom))]">
        <SnapshotButton capture={() => tryOn.current?.capture() ?? null} disabled={status !== 'running'} />
        <FrameSwitcher frames={frames} selectedId={selected?.id ?? null} onSelect={setSelected} />
      </div>
    </div>
  );
}
