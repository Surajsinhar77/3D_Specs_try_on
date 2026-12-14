import type { Confidence, Report, ReportRow } from '../../measure/estimator';

const CONF_STYLE: Record<Confidence, string> = {
  high: 'bg-emerald-500/20 text-emerald-300',
  medium: 'bg-amber-500/20 text-amber-300',
  low: 'bg-red-500/20 text-red-300',
  'n/a': 'bg-white/10 text-white/50',
};

export function formatMm(v: number): string {
  return v < 20 ? v.toFixed(1) : v.toFixed(0);
}

function Row({ row, selected, onSelect }: { row: ReportRow; selected: boolean; onSelect?: () => void }) {
  const unavailable = row.samples === 0 && row.valueMm === null && row.id !== 'distance';
  return (
    <tr
      onClick={onSelect}
      title={row.note}
      className={`cursor-pointer border-t border-white/5 ${selected ? 'bg-amber-400/15' : 'hover:bg-white/5'}`}
    >
      <td className="py-1.5 pl-3 pr-2">
        <div className="text-sm">{row.label}</div>
        {row.note && <div className="text-[11px] leading-4 text-white/40">{row.note}</div>}
      </td>
      <td className="whitespace-nowrap px-2 text-right font-mono text-sm tabular-nums">
        {row.valueMm !== null ? `${formatMm(row.valueMm)} mm` : unavailable ? 'n/a' : '…'}
      </td>
      <td className="whitespace-nowrap px-2 text-right font-mono text-xs tabular-nums text-white/60">
        {row.rangeMm !== null ? `± ${row.rangeMm < 10 ? row.rangeMm.toFixed(1) : row.rangeMm.toFixed(0)}` : ''}
      </td>
      <td className="pr-3 text-right">
        <span className={`rounded-md px-1.5 py-0.5 text-[10px] font-semibold uppercase ${CONF_STYLE[row.confidence]}`}>
          {unavailable ? 'not measurable' : row.confidence}
        </span>
      </td>
    </tr>
  );
}

interface Props {
  report: Report | null;
  selectedId: string | null;
  onSelect: (id: string | null) => void;
}

export function MeasureReport({ report, selectedId, onSelect }: Props) {
  if (!report) return <div className="px-3 py-6 text-center text-sm text-white/50">Waiting for measurements…</div>;
  const rows = [...report.rows.filter((r) => r.feature), report.distance, ...report.rows.filter((r) => !r.feature)];
  return (
    <table className="w-full text-left">
      <thead>
        <tr className="text-[11px] uppercase tracking-wider text-white/40">
          <th className="py-1.5 pl-3 font-medium">Facial feature</th>
          <th className="px-2 text-right font-medium">Measurement</th>
          <th className="px-2 text-right font-medium">±95%</th>
          <th className="pr-3 text-right font-medium">Confidence</th>
        </tr>
      </thead>
      <tbody>
        {rows.map((row) => (
          <Row
            key={row.id}
            row={row}
            selected={row.id === selectedId}
            onSelect={row.feature ? () => onSelect(row.id === selectedId ? null : row.id) : undefined}
          />
        ))}
      </tbody>
    </table>
  );
}
