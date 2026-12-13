interface Props {
  capture: () => string | null;
  disabled?: boolean;
}

export function SnapshotButton({ capture, disabled }: Props) {
  const onClick = () => {
    const url = capture();
    if (!url) return;
    const a = document.createElement('a');
    a.href = url;
    a.download = `tryon-${new Date().toISOString().replace(/[:.]/g, '-')}.png`;
    a.click();
  };

  return (
    <button
      type="button"
      onClick={onClick}
      disabled={disabled}
      aria-label="Take snapshot"
      className="h-14 w-14 rounded-full border-4 border-white bg-white/30 shadow-lg transition hover:bg-white/60 disabled:opacity-40"
    />
  );
}
