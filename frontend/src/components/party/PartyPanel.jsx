import { Users } from "lucide-react";
import useStore from "../../store/useStore";

const ITEM_QUALITY_OPTIONS = [
  { value: "escassos", label: "Escassos" },
  { value: "padrao", label: "Padrão" },
  { value: "abundantes", label: "Abundantes" },
];

export default function PartyPanel() {
  const partyGroups = useStore((s) => s.partyGroups);
  const updateGroup = useStore((s) => s.updateGroup);
  const group = partyGroups[0];

  return (
    <div className="rounded-xl border border-slate-300 dark:border-slate-800 p-4 space-y-3">
      <div className="flex items-center gap-2">
        <Users size={16} className="text-amber-500" />
        <h3 className="font-semibold text-sm uppercase tracking-wide text-slate-500">Grupo</h3>
      </div>

      <div className="flex items-center gap-2 text-sm">
        <label className="flex items-center gap-1 flex-1">
          <span className="text-slate-500 text-xs">Jogadores</span>
          <input
            type="number"
            min={0}
            value={group.count}
            onChange={(e) => updateGroup(group.id, { count: Math.max(0, Number(e.target.value)) })}
            className="w-14 px-2 py-1 rounded border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-900"
          />
        </label>
        <label className="flex items-center gap-1 flex-1">
          <span className="text-slate-500 text-xs">Nível</span>
          <input
            type="number"
            min={1}
            max={20}
            value={group.level}
            onChange={(e) => updateGroup(group.id, { level: Math.min(20, Math.max(1, Number(e.target.value))) })}
            className="w-14 px-2 py-1 rounded border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-900"
          />
        </label>
      </div>

      <label className="block text-sm">
        <span className="text-slate-500 text-xs">Qualidade de itens mágicos</span>
        <select
          value={group.itemQuality || "padrao"}
          onChange={(e) => updateGroup(group.id, { itemQuality: e.target.value })}
          className="mt-1 w-full px-2 py-1.5 rounded border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-900"
        >
          {ITEM_QUALITY_OPTIONS.map((o) => (
            <option key={o.value} value={o.value}>{o.label}</option>
          ))}
        </select>
      </label>
    </div>
  );
}
