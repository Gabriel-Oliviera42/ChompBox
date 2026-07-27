import { useEffect, useState } from "react";
import { X, Plus } from "lucide-react";
import useStore from "../../store/useStore";
import { fetchMonster } from "../../api/client";

const SIGN_META = {
  "!": { label: "Inimigo", color: "bg-red-100 text-red-700 dark:bg-red-900/40 dark:text-red-300" },
  v: { label: "Domina", color: "bg-violet-100 text-violet-700 dark:bg-violet-900/40 dark:text-violet-300" },
  "^": { label: "Serve", color: "bg-sky-100 text-sky-700 dark:bg-sky-900/40 dark:text-sky-300" },
  "<>": { label: "Neutro", color: "bg-slate-200 text-slate-700 dark:bg-slate-800 dark:text-slate-300" },
};

function TagRow({ label, values }) {
  if (!values || values.length === 0) return null;
  return (
    <div>
      <p className="text-xs uppercase tracking-wide text-slate-500 mb-1">{label}</p>
      <div className="flex flex-wrap gap-1">
        {values.map((v) => (
          <span key={v} className="text-xs px-2 py-0.5 rounded-full bg-slate-200 dark:bg-slate-800">
            {v}
          </span>
        ))}
      </div>
    </div>
  );
}

export default function MonsterModal() {
  const selectedMonsterName = useStore((s) => s.selectedMonsterName);
  const openMonster = useStore((s) => s.openMonster);
  const closeMonster = useStore((s) => s.closeMonster);
  const addToEncounter = useStore((s) => s.addToEncounter);

  const [monster, setMonster] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    if (!selectedMonsterName) return;
    setMonster(null);
    setError(null);
    fetchMonster(selectedMonsterName)
      .then(setMonster)
      .catch(() => setError("Essa relação é uma categoria, não uma criatura cadastrada."));
  }, [selectedMonsterName]);

  if (!selectedMonsterName) return null;

  return (
    <div
      className="fixed inset-0 z-50 bg-black/50 flex items-center justify-center p-4"
      onClick={closeMonster}
    >
      <div
        className="bg-white dark:bg-slate-900 rounded-xl shadow-2xl w-full max-w-2xl max-h-[85vh] overflow-y-auto p-5"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="flex items-start justify-between mb-3">
          <h2 className="text-xl font-bold">{selectedMonsterName}</h2>
          <button onClick={closeMonster} className="p-1 rounded hover:bg-slate-200 dark:hover:bg-slate-800">
            <X size={18} />
          </button>
        </div>

        {error && <p className="text-sm text-slate-500">{error}</p>}

        {monster && (
          <div className="space-y-4">
            <div className="grid grid-cols-2 sm:grid-cols-3 gap-2 text-sm">
              <div><span className="text-slate-500">HP: </span>{monster.hit_points?.[0]} {monster.hit_points?.[1]}</div>
              <div><span className="text-slate-500">CA: </span>{monster.armor_class}</div>
              <div><span className="text-slate-500">CR: </span>{monster.challenge_rating}</div>
              <div><span className="text-slate-500">Tamanho: </span>{(monster.size || []).join(", ")}</div>
              <div><span className="text-slate-500">Alinhamento: </span>{monster.alignment}</div>
              <div><span className="text-slate-500">Deslocamento: </span>{(monster.speed || []).join(", ") || "—"}</div>
              <div><span className="text-slate-500">Sistema: </span>{monster.system}{monster.source ? ` (${monster.source})` : ""}</div>
              <div><span className="text-slate-500">Identidade: </span>{monster.identity}</div>
            </div>

            <TagRow label="Tipo" values={monster.type_base} />
            <TagRow label="Papéis táticos" values={monster.roles} />
            <TagRow label="Biomas" values={monster.biomes} />
            <TagRow label="Senciência" values={monster.sapience} />
            <TagRow label="Nicho / comunidade" values={monster.niche_and_community} />

            {monster.relations?.length > 0 && (
              <div>
                <p className="text-xs uppercase tracking-wide text-slate-500 mb-1">Relações</p>
                <div className="flex flex-wrap gap-1">
                  {monster.relations.map((rel, i) => {
                    const sign = rel.match(/^(\^|!|v|<>)\s+(.+)$/);
                    if (!sign) return null;
                    const [, s, text] = sign;
                    const meta = SIGN_META[s] || SIGN_META["<>"];
                    return (
                      <button
                        key={i}
                        onClick={() => openMonster(text)}
                        title={meta.label}
                        className={`text-xs px-2 py-0.5 rounded-full hover:opacity-80 ${meta.color}`}
                      >
                        {s} {text}
                      </button>
                    );
                  })}
                </div>
              </div>
            )}

            <button
              onClick={() => addToEncounter(monster)}
              className="flex items-center gap-2 px-4 py-2 rounded-lg bg-amber-500 text-white font-medium hover:bg-amber-600"
            >
              <Plus size={16} /> Adicionar ao encontro
            </button>
          </div>
        )}
      </div>
    </div>
  );
}
