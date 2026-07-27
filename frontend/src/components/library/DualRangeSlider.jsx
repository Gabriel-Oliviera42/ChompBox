// dois <input type="range"> sobrepostos, cada thumb com pointer-events próprio (ver index.css)
export default function DualRangeSlider({ min, max, step = 1, valueMin, valueMax, onChange }) {
  const range = max - min || 1;
  const pctMin = ((valueMin - min) / range) * 100;
  const pctMax = ((valueMax - min) / range) * 100;

  function handleMinChange(e) {
    const v = Math.min(Number(e.target.value), valueMax);
    onChange({ min: v, max: valueMax });
  }

  function handleMaxChange(e) {
    const v = Math.max(Number(e.target.value), valueMin);
    onChange({ min: valueMin, max: v });
  }

  return (
    <div className="relative h-5 flex items-center">
      <div className="absolute left-0 right-0 h-1.5 rounded-full bg-slate-200 dark:bg-slate-700" />
      <div
        className="absolute h-1.5 rounded-full bg-amber-500"
        style={{ left: `${pctMin}%`, right: `${100 - pctMax}%` }}
      />
      <input
        type="range"
        min={min}
        max={max}
        step={step}
        value={valueMin}
        onChange={handleMinChange}
        className="dual-range-input absolute w-full appearance-none bg-transparent"
      />
      <input
        type="range"
        min={min}
        max={max}
        step={step}
        value={valueMax}
        onChange={handleMaxChange}
        className="dual-range-input absolute w-full appearance-none bg-transparent"
      />
    </div>
  );
}
