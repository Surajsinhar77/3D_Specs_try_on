import type { CatalogItem } from '../types/eyewear';

interface Props {
  frames: CatalogItem[];
  selectedId: string | null;
  onSelect: (item: CatalogItem) => void;
}

export function FrameSwitcher({ frames, selectedId, onSelect }: Props) {
  return (
    <div className="flex gap-2 overflow-x-auto rounded-2xl bg-black/50 p-2 backdrop-blur">
      {frames.map((item) => {
        const active = item.id === selectedId;
        return (
          <button
            key={item.id}
            type="button"
            onClick={() => onSelect(item)}
            className={`flex items-center gap-2 whitespace-nowrap rounded-xl px-4 py-2 text-sm font-medium transition ${
              active ? 'bg-white text-black' : 'bg-white/10 text-white hover:bg-white/20'
            }`}
          >
            <span className="h-3 w-3 rounded-full ring-1 ring-white/40" style={{ background: item.frameColor }} />
            {item.name}
          </button>
        );
      })}
    </div>
  );
}
