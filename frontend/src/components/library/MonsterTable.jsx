import { useMemo } from "react";
import { Plus, ArrowUp, ArrowDown } from "lucide-react";
import useStore from "../../store/useStore";
import { DIFFICULTY_LABEL, DIFFICULTY_COLOR } from "../../utils/difficulty";
import ChompboxMark from "../layout/Logo";
import { randomMimicMessage } from "../../data/mimicMessages";

// "P/ grupo" fica de fora, é calculado na hora pro grupo atual, não um campo fixo
const SORTABLE = [
  ["name", "Nome"],
  ["type_base", "Tipo"],
  ["size", "Tamanho"],
  ["cr", "CR"],
  ["alignment", "Alinhamento"],
];

export default function MonsterTable({ monsters, loading, sortBy, sortDir, onSort }) {
  const openMonster = useStore((s) => s.openMonster);
  const addToEncounter = useStore((s) => s.addToEncounter);
  const isEmpty = monsters.length === 0;
  const message = useMemo(() => randomMimicMessage(), [isEmpty]);

  if (loading) {
    return <p className="text-center text-slate-500 py-10">Carregando...</p>;
  }

  if (isEmpty) {
    return (
      <div className="flex flex-col items-center gap-3 py-14 text-center">
        <ChompboxMark size={190} interactive autoBite />
        <div className="space-y-1.5">
          <p className="text-slate-500">Nenhuma criatura encontrada com esses filtros.</p>
          <p className="text-xs text-slate-400 dark:text-slate-500 max-w-sm mx-auto">{message}</p>
        </div>
      </div>
    );
  }

  return (
    <div className="overflow-x-auto">
      <table className="w-full text-sm">
        <thead className="bg-slate-200 dark:bg-slate-800 text-left sticky top-0 z-10">
          <tr>
            <th className="w-10 px-2 py-2"></th>
            {SORTABLE.map(([key, label]) => (
              <th key={key} className="px-3 py-2">
                <button
                  onClick={() => onSort(key)}
                  className="flex items-center gap-1 hover:text-amber-600 dark:hover:text-amber-400"
                >
                  {label}
                  {sortBy === key &&
                    (sortDir === "asc" ? <ArrowUp size={12} /> : <ArrowDown size={12} />)}
                </button>
              </th>
            ))}
            {monsters[0]?._difficulty_solo !== undefined && <th className="px-3 py-2">P/ grupo</th>}
          </tr>
        </thead>
        <tbody>
          {monsters.map((m, i) => (
            <tr
              key={`${m.name}-${m.source || i}-${i}`}
              className="border-t border-slate-200 dark:border-slate-800 hover:bg-slate-100 dark:hover:bg-slate-900 cursor-pointer"
              onClick={() => openMonster(m.name)}
            >
              <td className="px-2 py-2">
                <button
                  onClick={(e) => {
                    e.stopPropagation();
                    addToEncounter(m);
                  }}
                  title="Adicionar ao encontro"
                  className="p-1 rounded bg-amber-500/10 text-amber-600 dark:text-amber-400 hover:bg-amber-500/20"
                >
                  <Plus size={14} />
                </button>
              </td>
              <td className="px-3 py-2 font-medium">{m.name}</td>
              <td className="px-3 py-2 text-slate-500">{(m.type_base || []).join(", ")}</td>
              <td className="px-3 py-2 text-slate-500">{(m.size || []).join(", ")}</td>
              <td className="px-3 py-2">{m.challenge_rating}</td>
              <td className="px-3 py-2 text-slate-500">{m.alignment}</td>
              {m._difficulty_solo !== undefined && (
                <td className={`px-3 py-2 font-medium ${DIFFICULTY_COLOR[m._difficulty_solo]}`}>
                  {DIFFICULTY_LABEL[m._difficulty_solo]}
                </td>
              )}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
