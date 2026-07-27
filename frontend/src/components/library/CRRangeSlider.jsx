import DualRangeSlider from "./DualRangeSlider";

export const CR_OPTIONS = ["0", "1/8", "1/4", "1/2", ...Array.from({ length: 30 }, (_, i) => String(i + 1))];

// trabalha em índice da lista, não no valor numérico do CR (senão 1/8..1/2 ficam espremidos)
export default function CRRangeSlider({ crMin, crMax, onChange }) {
  const idxMin = CR_OPTIONS.indexOf(crMin);
  const idxMax = CR_OPTIONS.indexOf(crMax);

  function handleSliderChange({ min, max }) {
    onChange({ cr_min: CR_OPTIONS[min], cr_max: CR_OPTIONS[max] });
  }

  return (
    <div>
      <label className="text-xs text-slate-500 block mb-2">Nível de Desafio (CR)</label>
      <div className="px-1">
        <DualRangeSlider
          min={0}
          max={CR_OPTIONS.length - 1}
          step={1}
          valueMin={idxMin < 0 ? 0 : idxMin}
          valueMax={idxMax < 0 ? CR_OPTIONS.length - 1 : idxMax}
          onChange={handleSliderChange}
        />
      </div>
      <div className="flex items-center gap-2 mt-2">
        <select
          value={crMin}
          onChange={(e) => onChange({ cr_min: e.target.value, cr_max: crMax })}
          className="flex-1 text-sm px-2 py-1.5 rounded border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-900"
        >
          {CR_OPTIONS.map((cr) => (
            <option key={cr} value={cr}>{cr}</option>
          ))}
        </select>
        <span className="text-slate-400 text-xs shrink-0">≤ CR ≤</span>
        <select
          value={crMax}
          onChange={(e) => onChange({ cr_min: crMin, cr_max: e.target.value })}
          className="flex-1 text-sm px-2 py-1.5 rounded border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-900"
        >
          {CR_OPTIONS.map((cr) => (
            <option key={cr} value={cr}>{cr}</option>
          ))}
        </select>
      </div>
    </div>
  );
}
