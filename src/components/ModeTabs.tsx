export type AppMode = 'tryon' | 'measure';

export function ModeTabs({ mode, onChange }: { mode: AppMode; onChange: (m: AppMode) => void }) {
  const tab = (m: AppMode, label: string) => (
    <button
      type="button"
      role="tab"
      aria-selected={mode === m}
      onClick={() => onChange(m)}
      className={`rounded-lg px-3 py-1.5 text-sm font-medium transition ${
        mode === m ? 'bg-white text-black' : 'text-white/80 hover:bg-white/10'
      }`}
    >
      {label}
    </button>
  );
  return (
    <div role="tablist" className="pointer-events-auto flex gap-1 rounded-xl bg-black/50 p-1 backdrop-blur">
      {tab('tryon', 'Try-On')}
      {tab('measure', 'Measure')}
    </div>
  );
}
