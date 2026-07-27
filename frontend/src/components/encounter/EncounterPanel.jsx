import { useEffect, useState } from "react";
import { Swords, Minus, Plus, Trash2, Save, Link as LinkIcon } from "lucide-react";
import useStore from "../../store/useStore";
import { fetchBudget } from "../../api/client";
import { crToXp, difficultyForXp, DIFFICULTY_LABEL, DIFFICULTY_COLOR } from "../../utils/difficulty";
import { encodeEncounterToUrl } from "../../utils/share";
import GeneratorPanel from "./GeneratorPanel";
import ChompboxMark from "../layout/Logo";

export default function EncounterPanel() {
  const encounter = useStore((s) => s.encounter);
  const setEncounterQuantity = useStore((s) => s.setEncounterQuantity);
  const removeFromEncounter = useStore((s) => s.removeFromEncounter);
  const clearEncounter = useStore((s) => s.clearEncounter);
  const saveCurrentEncounter = useStore((s) => s.saveCurrentEncounter);
  const pushHistory = useStore((s) => s.pushHistory);
  const partyLevelsFlat = useStore((s) => s.partyLevelsFlat);
  const partyGroups = useStore((s) => s.partyGroups);
  const openMonster = useStore((s) => s.openMonster);
  const itemQuality = partyGroups[0]?.itemQuality || "padrao";

  const [budget, setBudget] = useState(null);
  const [copied, setCopied] = useState(false);

  useEffect(() => {
    const levels = partyLevelsFlat();
    fetchBudget(levels.length ? levels : [1], itemQuality).then(setBudget);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [partyGroups]);

  const totalXp = encounter.reduce(
    (acc, e) => acc + crToXp(e.monster.challenge_rating) * e.quantity,
    0
  );
  const difficulty = difficultyForXp(totalXp, budget);

  function handleSave() {
    saveCurrentEncounter();
    pushHistory({ at: new Date().toISOString(), encounter, totalXp, difficulty });
  }

  async function handleShare() {
    const url = encodeEncounterToUrl(encounter, partyGroups);
    await navigator.clipboard.writeText(url);
    setCopied(true);
    setTimeout(() => setCopied(false), 1500);
  }

  return (
    <div className="rounded-xl border border-slate-300 dark:border-slate-800 p-4 space-y-3">
      <div className="flex items-center gap-2">
        <Swords size={16} className="text-amber-500" />
        <h3 className="font-semibold text-sm uppercase tracking-wide text-slate-500">Encontro</h3>
      </div>

      <GeneratorPanel />

      <div className="space-y-1 max-h-64 overflow-y-auto">
        {encounter.length === 0 && (
          <div className="flex flex-col items-center gap-2 py-4 text-center">
            <ChompboxMark size={170} interactive hoverBite autoBite className="opacity-80" />
            <p className="text-sm text-slate-500">Nenhuma criatura adicionada ainda.</p>
          </div>
        )}
        {encounter.map((e) => (
          <div key={e.entryId} className="flex items-center gap-2 text-sm">
            <button
              onClick={() => openMonster(e.monster.name)}
              className="flex-1 text-left truncate hover:underline"
            >
              {e.monster.name}
            </button>
            <span className="text-xs text-slate-500">CR {e.monster.challenge_rating}</span>
            <button
              onClick={() => setEncounterQuantity(e.entryId, e.quantity - 1)}
              className="p-0.5 rounded border border-slate-300 dark:border-slate-700"
            >
              <Minus size={12} />
            </button>
            <span className="w-5 text-center">{e.quantity}</span>
            <button
              onClick={() => setEncounterQuantity(e.entryId, e.quantity + 1)}
              className="p-0.5 rounded border border-slate-300 dark:border-slate-700"
            >
              <Plus size={12} />
            </button>
            <button onClick={() => removeFromEncounter(e.entryId)} className="p-0.5 text-slate-400 hover:text-red-500">
              <Trash2 size={12} />
            </button>
          </div>
        ))}
      </div>

      <div className="border-t border-slate-200 dark:border-slate-800 pt-3 space-y-2">
        <div className="flex items-center justify-between text-sm">
          <span className="text-slate-500">XP total</span>
          <span className="font-medium">{totalXp}</span>
        </div>
        <div className="flex items-center justify-between text-sm">
          <span className="text-slate-500">Dificuldade</span>
          <span className={`font-bold ${DIFFICULTY_COLOR[difficulty]}`}>{DIFFICULTY_LABEL[difficulty]}</span>
        </div>
        {budget && (
          <div className="text-xs text-slate-500">
            Baixa &lt; {budget.low} · Moderada &lt; {budget.moderate} · Alta ≥ {budget.high}
          </div>
        )}

        <div className="flex gap-2 pt-1">
          <button
            onClick={handleSave}
            disabled={encounter.length === 0}
            title="Salvar encontro (Ctrl+S)"
            className="flex-1 flex items-center justify-center gap-1 text-xs px-2 py-1.5 rounded border border-slate-300 dark:border-slate-700 disabled:opacity-40"
          >
            <Save size={12} /> Salvar
          </button>
          <button
            onClick={handleShare}
            disabled={encounter.length === 0}
            className="flex-1 flex items-center justify-center gap-1 text-xs px-2 py-1.5 rounded border border-slate-300 dark:border-slate-700 disabled:opacity-40"
          >
            <LinkIcon size={12} /> {copied ? "Copiado!" : "Compartilhar"}
          </button>
          <button
            onClick={clearEncounter}
            disabled={encounter.length === 0}
            className="text-xs px-2 py-1.5 rounded border border-slate-300 dark:border-slate-700 text-red-500 disabled:opacity-40"
          >
            Limpar
          </button>
        </div>
      </div>
    </div>
  );
}
