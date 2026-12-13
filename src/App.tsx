import { useEffect, useRef, useState } from 'react';
import { FramePreview } from './components/FramePreview';
import { FrameSwitcher } from './components/FrameSwitcher';
import { MeasureView } from './components/measure/MeasureView';
import { ModeTabs, type AppMode } from './components/ModeTabs';
import { SnapshotButton } from './components/SnapshotButton';
import { TryOnCanvas, type TryOnHandle, type TryOnStats, type TryOnStatus } from './components/TryOnCanvas';
import type { Catalog, CatalogItem } from './types/eyewear';

const STATUS_TEXT: Record<TryOnStatus, string> = {
  loading: 'Loading face tracking model…',
  camera: 'Waiting for camera permission…',
  running: '',
  error: '',
};

const PREVIEW_MODE = new URLSearchParams(window.location.search).has('preview');

function initialMode(): AppMode {
  return new URLSearchParams(window.location.search).get('mode') === 'measure' ? 'measure' : 'tryon';
}

export default function App() {
  const [mode, setModeState] = useState<AppMode>(initialMode);
  const setMode = (m: AppMode) => {
    setModeState(m);
    const url = new URL(window.location.href);
    if (m === 'measure') url.searchParams.set('mode', 'measure');
    else url.searchParams.delete('mode');
    window.history.replaceState(null, '', url);
  };
  const [frames, setFrames] = useState<CatalogItem[]>([]);
  const [selected, setSelected] = useState<CatalogItem | null>(null);
  const [debug, setDebug] = useState(false);
  const [status, setStatus] = useState<TryOnStatus>('loading');
  const [error, setError] = useState<string | null>(null);
  const [stats, setStats] = useState<TryOnStats | null>(null);
  const tryOn = useRef<TryOnHandle>(null);

  useEffect(() => {
    const requested = new URLSearchParams(window.location.search).get('frame');
    fetch(`${import.meta.env.BASE_URL}catalog.json`)
      .then((r) => {
        if (!r.ok) throw new Error(`catalog.json: HTTP ${r.status}`);
        return r.json() as Promise<Catalog>;
      })
      .then((catalog) => {
        setFrames(catalog.frames);
        setSelected(catalog.frames.find((f) => f.id === requested) ?? catalog.frames[0] ?? null);
      })
      .catch((err: unknown) => {
        setStatus('error');
        setError(err instanceof Error ? err.message : String(err));
      });
  }, []);

  if (PREVIEW_MODE) {
    return (
      <div className="relative h-dvh w-full select-none overflow-hidden">
        <FramePreview item={selected} />
        <div className="absolute inset-x-0 bottom-0 flex justify-center p-4 text-white">
          <FrameSwitcher frames={frames} selectedId={selected?.id ?? null} onSelect={setSelected} />
        </div>
      </div>
    );
  }

  if (mode === 'measure') {
    return <MeasureView header={<ModeTabs mode={mode} onChange={setMode} />} />;
  }

  return (
    <div className="relative h-dvh w-full select-none overflow-hidden text-white">
      <TryOnCanvas
        item={selected}
        debug={debug}
        handleRef={tryOn}
        onStats={setStats}
        onStatus={(s, message) => {
          setStatus(s);
          if (message) setError(message);
        }}
      />

      {/* Top bar */}
      <div className="pointer-events-none absolute inset-x-0 top-0 flex items-start justify-between p-4">
        <div className="pointer-events-auto rounded-xl bg-black/50 px-3 py-2 text-sm backdrop-blur">
          <div className="font-semibold">3D Try-On</div>
          {status === 'running' && stats && (
            <div className="text-xs text-white/70">{stats.fps} fps tracking</div>
          )}
          {debug && stats && (
            <div className="mt-1 font-mono text-[11px] leading-4 text-emerald-300">
              <div>cam fov {stats.cameraFovDeg}° (?fov=)</div>
              {stats.pose ? (
                <>
                  <div>depth {stats.pose.depthCm.toFixed(1)} cm</div>
                  <div>
                    yaw {stats.pose.yawDeg.toFixed(0)}° pitch {stats.pose.pitchDeg.toFixed(0)}° roll{' '}
                    {stats.pose.rollDeg.toFixed(0)}°
                  </div>
                </>
              ) : (
                <div>no face</div>
              )}
            </div>
          )}
        </div>
        <ModeTabs mode={mode} onChange={setMode} />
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
