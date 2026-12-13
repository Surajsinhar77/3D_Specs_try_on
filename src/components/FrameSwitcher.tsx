import { useEffect, useId, useRef, useState, type KeyboardEvent } from 'react';
import type { CatalogItem, FrameStyle } from '../types/eyewear';

interface Props {
  frames: CatalogItem[];
  selectedId: string | null;
  onSelect: (item: CatalogItem) => void;
}

const STYLE_LABEL: Record<FrameStyle, string> = {
  geometric: 'Geometric square',
  wayfarer: 'Wayfarer',
  aviator: 'Aviator',
  round: 'Round',
};

function Swatch({ item }: { item: CatalogItem }) {
  return (
    <span
      className="h-4 w-4 shrink-0 rounded-full ring-1 ring-white/50"
      style={{ background: item.frameColor, opacity: Math.max(item.frameOpacity ?? 1, 0.6) }}
    />
  );
}

/** Dropdown for picking a frame. It opens upward because it sits at the bottom of the screen. */
export function FrameSwitcher({ frames, selectedId, onSelect }: Props) {
  const [open, setOpen] = useState(false);
  const [active, setActive] = useState(0);
  const rootRef = useRef<HTMLDivElement>(null);
  const listId = useId();

  const selectedIndex = Math.max(
    0,
    frames.findIndex((f) => f.id === selectedId),
  );
  const selected = frames[selectedIndex];

  // Close when clicking or tapping outside.
  useEffect(() => {
    if (!open) return;
    const onDown = (e: PointerEvent) => {
      if (!rootRef.current?.contains(e.target as Node)) setOpen(false);
    };
    document.addEventListener('pointerdown', onDown);
    return () => document.removeEventListener('pointerdown', onDown);
  }, [open]);

  const openList = () => {
    setActive(selectedIndex);
    setOpen(true);
  };

  const choose = (index: number) => {
    const item = frames[index];
    if (item) onSelect(item);
    setOpen(false);
  };

  const onKeyDown = (e: KeyboardEvent) => {
    if (!frames.length) return;
    switch (e.key) {
      case 'ArrowDown':
      case 'ArrowUp': {
        e.preventDefault();
        if (!open) return openList();
        const step = e.key === 'ArrowDown' ? 1 : -1;
        setActive((i) => (i + step + frames.length) % frames.length);
        break;
      }
      case 'Enter':
      case ' ':
        e.preventDefault();
        if (open) choose(active);
        else openList();
        break;
      case 'Escape':
        setOpen(false);
        break;
      case 'Tab':
        setOpen(false);
        break;
    }
  };

  if (!selected) return null;

  return (
    <div ref={rootRef} className="relative w-72 max-w-[90vw]" onKeyDown={onKeyDown}>
      {open && (
        <ul
          id={listId}
          role="listbox"
          aria-activedescendant={`${listId}-${active}`}
          className="absolute bottom-full mb-2 max-h-72 w-full overflow-y-auto rounded-2xl bg-black/75 p-1.5 shadow-xl backdrop-blur"
        >
          {frames.map((item, i) => {
            const isSelected = item.id === selected.id;
            return (
              <li
                key={item.id}
                id={`${listId}-${i}`}
                role="option"
                aria-selected={isSelected}
                onPointerEnter={() => setActive(i)}
                onClick={() => choose(i)}
                className={`flex cursor-pointer items-center gap-3 rounded-xl px-3 py-2 ${
                  i === active ? 'bg-white/15' : ''
                }`}
              >
                <Swatch item={item} />
                <span className="flex min-w-0 flex-1 flex-col">
                  <span className="truncate text-sm font-medium text-white">{item.name}</span>
                  <span className="text-xs text-white/60">{STYLE_LABEL[item.style] ?? item.style}</span>
                </span>
                {isSelected && <span className="text-sm text-emerald-300">✓</span>}
              </li>
            );
          })}
        </ul>
      )}

      <button
        type="button"
        aria-haspopup="listbox"
        aria-expanded={open}
        aria-controls={listId}
        onClick={() => (open ? setOpen(false) : openList())}
        className="flex w-full items-center gap-3 rounded-2xl bg-black/60 px-4 py-3 text-left text-white shadow-lg backdrop-blur transition hover:bg-black/70"
      >
        <Swatch item={selected} />
        <span className="flex min-w-0 flex-1 flex-col">
          <span className="text-[10px] uppercase tracking-wider text-white/50">Frame</span>
          <span className="truncate text-sm font-medium">{selected.name}</span>
        </span>
        <svg
          viewBox="0 0 20 20"
          fill="currentColor"
          aria-hidden="true"
          className={`h-4 w-4 text-white/70 transition-transform ${open ? 'rotate-180' : ''}`}
        >
          <path d="M5.23 12.79a.75.75 0 0 0 1.06-.02L10 8.94l3.71 3.83a.75.75 0 1 0 1.08-1.04l-4.25-4.39a.75.75 0 0 0-1.08 0l-4.25 4.39a.75.75 0 0 0 .02 1.06z" />
        </svg>
      </button>
    </div>
  );
}
