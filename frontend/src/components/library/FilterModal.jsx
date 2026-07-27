import { X } from "lucide-react";
import FilterPanel, { MULTI_FILTERS } from "./FilterPanel";
import { defaultAlignments } from "./AlignmentGrid";
import useStore from "../../store/useStore";

// chips ficam aqui no cabeçalho fixo, não dentro do FilterPanel (senão empurra a grade)
export default function FilterModal({ meta, onClose }) {
  const filters = useStore((s) => s.filters);
  const setFilters = useStore((s) => s.setFilters);
  const resetFilters = useStore((s) => s.resetFilters);

  function handleReset() {
    resetFilters();
    setFilters({ alignment: defaultAlignments(meta?.alignment), size: [...(meta?.size || [])] });
  }

  function removeChip(filterKey, value) {
    setFilters({ [filterKey]: filters[filterKey].filter((v) => v !== value) });
  }

  const chips = meta
    ? MULTI_FILTERS.flatMap(([, , filterKey]) => (filters[filterKey] || []).map((value) => ({ filterKey, value })))
    : [];

  return (
    <div className="fixed inset-0 z-50 bg-black/50 flex items-center justify-center p-4" onClick={onClose}>
      <div
        className="bg-white dark:bg-slate-900 rounded-xl shadow-2xl w-full max-w-3xl max-h-[96vh] flex flex-col"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="px-5 pt-2.5 pb-1.5 shrink-0 border-b border-slate-200 dark:border-slate-800">
          <div className="flex items-center justify-between">
            <h2 className="text-lg font-bold">Filtrar criaturas</h2>
            <div className="flex items-center gap-4">
              <button onClick={handleReset} className="text-xs text-amber-600 dark:text-amber-400 hover:underline">
                Limpar filtros
              </button>
              <button onClick={onClose} className="p-1 rounded hover:bg-slate-200 dark:hover:bg-slate-800">
                <X size={18} />
              </button>
            </div>
          </div>

          {chips.length > 0 && (
            <div className="flex flex-wrap gap-1 mt-3">
              {chips.map(({ filterKey, value }) => (
                <button
                  key={`${filterKey}-${value}`}
                  onClick={() => removeChip(filterKey, value)}
                  className="flex items-center gap-1 text-xs px-2 py-0.5 rounded-full bg-amber-100 dark:bg-amber-900/40 text-amber-800 dark:text-amber-300"
                >
                  {value} <X size={10} />
                </button>
              ))}
            </div>
          )}
        </div>
        <div className="px-5 py-4 overflow-y-auto">
          <FilterPanel meta={meta} />
        </div>
      </div>
    </div>
  );
}
