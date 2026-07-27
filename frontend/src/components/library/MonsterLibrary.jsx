import { useEffect, useState, useRef } from "react";
import { Search, Filter as FilterIcon, ChevronLeft, ChevronRight } from "lucide-react";
import useStore from "../../store/useStore";
import { fetchMonsters, fetchMeta } from "../../api/client";
import FilterModal from "./FilterModal";
import MonsterTable from "./MonsterTable";
import { defaultAlignments } from "./AlignmentGrid";

const ARRAY_FILTER_KEYS = [
  "type_base", "biomes", "roles", "sapience", "niche",
  "identity", "system", "source",
];

function sameSet(a, b) {
  if ((a || []).length !== (b || []).length) return false;
  const bSet = new Set(b || []);
  return (a || []).every((v) => bSet.has(v));
}

// tamanho/alinhamento nascem tudo marcado, então "ativo" é diferir do default
function countActiveFilters(filters, meta) {
  let count = 0;
  if (filters.cr_min !== 0 || filters.cr_max !== 30) count++;
  if (filters.hp_min !== 0 || filters.hp_max !== null) count++;
  for (const key of ARRAY_FILTER_KEYS) {
    if (filters[key]?.length > 0) count++;
  }
  if (meta && !sameSet(filters.size, meta.size)) count++;
  if (meta && !sameSet(filters.alignment, defaultAlignments(meta.alignment))) count++;
  return count;
}

export default function MonsterLibrary({ searchInputRef, showFilters, onOpenFilters, onCloseFilters }) {
  const filters = useStore((s) => s.filters);
  const setFilters = useStore((s) => s.setFilters);
  const partyLevelsFlat = useStore((s) => s.partyLevelsFlat);
  const partyGroups = useStore((s) => s.partyGroups);

  const [meta, setMeta] = useState(null);
  const [monsters, setMonsters] = useState([]);
  const [total, setTotal] = useState(0);
  const [page, setPage] = useState(1);
  const [perPage, setPerPage] = useState(25);
  const [loading, setLoading] = useState(true);
  const [sortBy, setSortBy] = useState("name");
  const [sortDir, setSortDir] = useState("asc");
  const debounceRef = useRef(null);
  // marca size/alignment default assim que o meta chega, senão a tabela
  // roda vazia até o modal de filtros abrir pela primeira vez
  const defaultsInit = useRef(false);

  function handleSort(column) {
    setSortDir((dir) => (sortBy === column ? (dir === "asc" ? "desc" : "asc") : "asc"));
    setSortBy(column);
    setPage(1);
  }

  useEffect(() => {
    fetchMeta().then(setMeta).catch(() => {});
  }, []);

  useEffect(() => {
    if (!meta || defaultsInit.current) return;
    defaultsInit.current = true;
    setFilters({ alignment: defaultAlignments(meta.alignment), size: [...(meta.size || [])] });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [meta]);

  useEffect(() => {
    setPage(1);
  }, [filters]);

  useEffect(() => {
    if (!meta) return; // espera meta + defaults de size/alignment antes de buscar
    setLoading(true);
    clearTimeout(debounceRef.current);
    debounceRef.current = setTimeout(() => {
      fetchMonsters(filters, page, perPage, partyLevelsFlat(), sortBy, sortDir, partyGroups[0]?.itemQuality || "padrao")
        .then((data) => {
          setMonsters(data.items);
          setTotal(data.total);
        })
        .finally(() => setLoading(false));
    }, 200);
    return () => clearTimeout(debounceRef.current);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [meta, filters, page, perPage, partyGroups, sortBy, sortDir]);

  const totalPages = Math.max(1, Math.ceil(total / perPage));
  const activeCount = countActiveFilters(filters, meta);

  return (
    <div className="h-full min-h-0 flex flex-col gap-3">
      <div className="shrink-0 flex items-center gap-2">
        <div className="relative flex-1">
          <Search size={16} className="absolute left-3 top-1/2 -translate-y-1/2 text-slate-400" />
          <input
            ref={searchInputRef}
            value={filters.q}
            onChange={(e) => setFilters({ q: e.target.value })}
            placeholder="Buscar criatura... (Ctrl+K)"
            className="w-full pl-9 pr-3 py-2 rounded-lg border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-900"
          />
        </div>
        <button
          onClick={onOpenFilters}
          title="Filtros (Ctrl+F)"
          className="flex items-center gap-1.5 px-3 py-2 rounded-lg border border-slate-300 dark:border-slate-700 hover:border-amber-500 text-sm"
        >
          <FilterIcon size={16} />
          Filtros
          {activeCount > 0 && (
            <span className="flex items-center justify-center min-w-[18px] h-[18px] px-1 rounded-full bg-amber-500 text-white text-[10px] font-bold">
              {activeCount}
            </span>
          )}
        </button>
        <select
          value={perPage}
          onChange={(e) => setPerPage(Number(e.target.value))}
          className="text-sm px-2 py-2 rounded-lg border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-900"
        >
          {[10, 25, 50, 100].map((n) => (
            <option key={n} value={n}>{n} por página</option>
          ))}
        </select>
      </div>

      <div className="flex-1 min-h-0 overflow-y-auto rounded-lg border border-slate-300 dark:border-slate-800">
        <MonsterTable monsters={monsters} loading={loading} sortBy={sortBy} sortDir={sortDir} onSort={handleSort} />
      </div>

      <div className="shrink-0 flex items-center justify-between text-sm text-slate-500">
        <span>{total} criaturas encontradas</span>
        <div className="flex items-center gap-2">
          <button
            disabled={page <= 1}
            onClick={() => setPage((p) => p - 1)}
            className="p-1.5 rounded border border-slate-300 dark:border-slate-700 disabled:opacity-30"
          >
            <ChevronLeft size={14} />
          </button>
          <span>{page} / {totalPages}</span>
          <button
            disabled={page >= totalPages}
            onClick={() => setPage((p) => p + 1)}
            className="p-1.5 rounded border border-slate-300 dark:border-slate-700 disabled:opacity-30"
          >
            <ChevronRight size={14} />
          </button>
        </div>
      </div>

      {showFilters && <FilterModal meta={meta} onClose={onCloseFilters} />}
    </div>
  );
}
