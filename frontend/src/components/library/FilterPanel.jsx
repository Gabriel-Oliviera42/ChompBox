import { useState } from "react";
import MultiSelectFilter from "./MultiSelectFilter";
import CRRangeSlider from "./CRRangeSlider";
import HPRangeSlider from "./HPRangeSlider";
import AlignmentGrid from "./AlignmentGrid";
import SizeScale from "./SizeScale";
import useStore from "../../store/useStore";

// usado aqui e em FilterModal.jsx (resumo de chips)
export const MULTI_FILTERS = [
  ["type_base", "Tipo", "type_base"],
  ["biomes", "Bioma", "biomes"],
  ["roles", "Papel tático", "roles"],
  ["identity", "Camada de combate", "identity"],
  ["sapience", "Senciência", "sapience"],
  ["niche_and_community", "Nicho / comunidade", "niche"],
  ["system", "Sistema", "system"],
  ["source", "Fonte", "source"],
];

export default function FilterPanel({ meta }) {
  const filters = useStore((s) => s.filters);
  const setFilters = useStore((s) => s.setFilters);
  const [openFilter, setOpenFilter] = useState(null);

  if (!meta) return null;

  return (
    <div>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
        <div className="space-y-3">
          <SizeScale
            options={meta.size}
            selected={filters.size}
            onChange={(v) => setFilters({ size: v })}
          />

          {meta.hp_max > 0 && (
            <HPRangeSlider
              hpMin={filters.hp_min}
              hpMax={filters.hp_max}
              bankMax={meta.hp_max}
              onChange={(v) => setFilters(v)}
            />
          )}
        </div>

        <div className="space-y-4">
          <CRRangeSlider
            crMin={filters.cr_min}
            crMax={filters.cr_max}
            onChange={(v) => setFilters(v)}
          />

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
            {MULTI_FILTERS.map(([metaKey, label, filterKey]) => (
              <MultiSelectFilter
                key={metaKey}
                label={label}
                options={meta[metaKey]}
                selected={filters[filterKey]}
                onChange={(v) => setFilters({ [filterKey]: v })}
                isOpen={openFilter === metaKey}
                onToggle={() => setOpenFilter((cur) => (cur === metaKey ? null : metaKey))}
              />
            ))}
          </div>

          <AlignmentGrid options={meta.alignment} selected={filters.alignment} onChange={(v) => setFilters({ alignment: v })} />
        </div>
      </div>
    </div>
  );
}
