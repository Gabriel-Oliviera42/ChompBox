import { useState } from "react";
import { Target } from "lucide-react";
import DualRangeSlider from "./DualRangeSlider";

const TOLERANCES = [1, 2, 4, 8, 12, 15, 20, 30, 40, 50];

export default function HPRangeSlider({ hpMin, hpMax, bankMax, onChange }) {
  const effectiveMax = hpMax ?? bankMax;
  const [target, setTarget] = useState("");
  const targetNum = Number(target) || 0;

  function setMin(v) {
    const clamped = Math.max(0, Math.min(v, effectiveMax));
    onChange({ hp_min: clamped, hp_max: hpMax });
  }

  function setMax(v) {
    const clamped = Math.max(hpMin, Math.min(v, bankMax));
    onChange({ hp_min: hpMin, hp_max: clamped >= bankMax ? null : clamped });
  }

  // margem em torno do alvo, não % do teto do banco
  function toleranceRange(pct) {
    const delta = targetNum * (pct / 100);
    return [Math.max(0, Math.round(targetNum - delta)), Math.min(bankMax, Math.round(targetNum + delta))];
  }

  function applyTolerance(pct) {
    if (!targetNum) return;
    const [min, max] = toleranceRange(pct);
    onChange({ hp_min: min, hp_max: max >= bankMax ? null : max });
  }

  return (
    <div>
      <label className="text-xs text-slate-500 block mb-1.5">Pontos de vida</label>
      <div className="px-1">
        <DualRangeSlider
          min={0}
          max={bankMax}
          step={1}
          valueMin={hpMin}
          valueMax={effectiveMax}
          onChange={({ min, max }) => onChange({ hp_min: min, hp_max: max >= bankMax ? null : max })}
        />
      </div>
      <div className="flex items-center gap-2 mt-1">
        <input
          type="number"
          min={0}
          max={effectiveMax}
          value={hpMin}
          onChange={(e) => setMin(Number(e.target.value))}
          className="flex-1 text-sm px-2 py-1 rounded border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-900"
        />
        <span className="text-slate-400 text-xs shrink-0">≤ HP ≤</span>
        <input
          type="number"
          min={hpMin}
          max={bankMax}
          value={effectiveMax}
          onChange={(e) => setMax(Number(e.target.value))}
          className="flex-1 text-sm px-2 py-1 rounded border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-900"
        />
      </div>

      <div className="mt-1.5 rounded-lg bg-slate-50 dark:bg-slate-800/60 border border-slate-200 dark:border-slate-800 p-1.5">
        <div className="flex items-center gap-1.5 text-xs text-slate-500 mb-1.5">
          <Target size={12} />
          <span>Ou por valor alvo, com tolerância</span>
        </div>
        <input
          type="number"
          min={0}
          placeholder="ex: 100"
          value={target}
          onChange={(e) => setTarget(e.target.value)}
          className="w-full mb-1.5 text-sm px-2 py-1 rounded border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-900"
        />
        <div className="grid grid-cols-5 gap-1">
          {TOLERANCES.map((pct) => (
            <button
              key={pct}
              type="button"
              disabled={!targetNum}
              title={targetNum ? `${toleranceRange(pct)[0]} a ${toleranceRange(pct)[1]}` : ""}
              onClick={() => applyTolerance(pct)}
              className="text-xs py-1 rounded-full border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-900 hover:border-amber-500 hover:text-amber-600 dark:hover:text-amber-400 disabled:opacity-30 disabled:cursor-not-allowed transition-colors"
            >
              ±{pct}%
            </button>
          ))}
        </div>
        {targetNum > 0 && (
          <p className="text-[11px] text-slate-400 mt-1">
            Passe o mouse num botão pra ver o intervalo antes de aplicar.
          </p>
        )}
      </div>
    </div>
  );
}
