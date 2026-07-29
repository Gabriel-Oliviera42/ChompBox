import { useEffect, useState } from "react";
import { Dices, Filter as FilterIcon, AlertTriangle } from "lucide-react";
import useStore from "../../store/useStore";
import { generateEncounter, fetchBudget } from "../../api/client";
import { DIFFICULTY_LABEL } from "../../utils/difficulty";

const TEMPLATES = [
  { value: "random", label: "Aleatório" },
  { value: "boss", label: "Chefe único" },
  { value: "boss_with_minions", label: "Chefe com lacaios" },
  { value: "duo", label: "Dupla" },
  { value: "trio", label: "Trio" },
  { value: "horde", label: "Horda" },
  { value: "attrition", label: "Batalha de atrito" },
  { value: "flee", label: "Fuga" },
];

const TIER_RANK = { trivial: 0, low: 1, moderate: 2, high: 3 };

export default function GeneratorPanel() {
  const partyLevelsFlat = useStore((s) => s.partyLevelsFlat);
  const setEncounter = useStore((s) => s.setEncounter);
  const filters = useStore((s) => s.filters);
  const partyGroups = useStore((s) => s.partyGroups);
  const itemQuality = partyGroups[0]?.itemQuality || "padrao";
  const [difficulty, setDifficulty] = useState("moderate");
  const [template, setTemplate] = useState("random");
  const [loading, setLoading] = useState(false);
  const [useFilters, setUseFilters] = useState(true);
  const [budget, setBudget] = useState(null);
  const [warning, setWarning] = useState(null);

  useEffect(() => {
    const levels = partyLevelsFlat();
    fetchBudget(levels.length ? levels : [1], itemQuality).then(setBudget);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [partyGroups, itemQuality]);

  async function handleGenerate() {
    setLoading(true);
    setWarning(null);
    try {
      const levels = partyLevelsFlat();
      const data = await generateEncounter({
        levels: levels.length ? levels : [1, 1, 1, 1],
        difficulty,
        template,
        filters: useFilters ? filters : {},
        itemQuality,
      });
      setEncounter(data.monsters.map((m) => ({ monster: m, quantity: 1 })));

      if (data.monsters.length === 0) {
        setWarning(
          useFilters
            ? "Nenhuma criatura encontrada com os filtros atuais da busca pra esse template. Tente ampliar os filtros ou desligar \"Usar os filtros atuais\"."
            : "Nenhuma criatura no banco serve pra esse template."
        );
      } else if (TIER_RANK[data.difficulty_achieved] < TIER_RANK[data.difficulty_target]) {
        // compara com difficulty_target (o alvo de verdade, já ajustado pelo
        // template -- atrito/fuga miram um XP diferente do pedido de propósito),
        // não com `difficulty` cru, senão fuga sempre "parecia" ter falhado
        const dica = useFilters ? " Se tiver filtro de busca ativo, tente ampliar." : "";
        setWarning(
          `Não deu pra bater "${DIFFICULTY_LABEL[data.difficulty_target]}" -- o banco não tem criaturas fortes o bastante pra esse nível/template (saiu "${DIFFICULTY_LABEL[data.difficulty_achieved]}").${dica}`
        );
      }
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="space-y-2">
      {budget && (
        <div className="text-[11px] text-slate-500 px-0.5">
          Trivial &lt;{budget.trivial} · Baixa &lt;{budget.low} · Moderada &lt;{budget.moderate} · Alta ≥{budget.high}
        </div>
      )}
      <div className="flex gap-2">
        <select
          value={difficulty}
          onChange={(e) => setDifficulty(e.target.value)}
          className="flex-1 text-sm px-2 py-1.5 rounded border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-900"
        >
          <option value="trivial">Trivial</option>
          <option value="low">Baixa</option>
          <option value="moderate">Moderada</option>
          <option value="high">Alta</option>
        </select>
        <select
          value={template}
          onChange={(e) => setTemplate(e.target.value)}
          className="flex-1 text-sm px-2 py-1.5 rounded border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-900"
        >
          {TEMPLATES.map((t) => (
            <option key={t.value} value={t.value}>{t.label}</option>
          ))}
        </select>
      </div>
      <label className="flex items-center gap-1.5 text-xs text-slate-500 cursor-pointer select-none">
        <input
          type="checkbox"
          checked={useFilters}
          onChange={(e) => setUseFilters(e.target.checked)}
          className="accent-amber-500"
        />
        <FilterIcon size={12} />
        Usar os filtros atuais da busca
      </label>
      <button
        onClick={handleGenerate}
        disabled={loading}
        title="Gerar encontro (Ctrl+G)"
        className="w-full flex items-center justify-center gap-2 px-3 py-2 rounded-lg bg-amber-500 text-white font-medium hover:bg-amber-600 disabled:opacity-50"
      >
        <Dices size={16} /> {loading ? "Gerando..." : "Gerar encontro"}
      </button>
      {warning && (
        <div className="flex items-start gap-1.5 text-xs text-amber-600 dark:text-amber-400">
          <AlertTriangle size={13} className="shrink-0 mt-0.5" />
          <span>{warning}</span>
        </div>
      )}
    </div>
  );
}
