import { useState } from "react";
import { X, Trash2 } from "lucide-react";
import useStore from "../../store/useStore";

export default function HistoryModal({ onClose }) {
  const [tab, setTab] = useState("saved");
  const savedEncounters = useStore((s) => s.savedEncounters);
  const deleteSavedEncounter = useStore((s) => s.deleteSavedEncounter);
  const history = useStore((s) => s.history);
  const clearHistory = useStore((s) => s.clearHistory);
  const setEncounter = useStore((s) => s.setEncounter);

  function loadEncounter(entries) {
    setEncounter(entries.map((e) => ({ monster: e.monster, quantity: e.quantity })));
    onClose();
  }

  return (
    <div className="fixed inset-0 z-50 bg-black/50 flex items-center justify-center p-4" onClick={onClose}>
      <div
        className="bg-white dark:bg-slate-900 rounded-xl shadow-2xl w-full max-w-lg max-h-[80vh] overflow-y-auto p-5"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="flex items-center justify-between mb-3">
          <div className="flex gap-2">
            <button
              onClick={() => setTab("saved")}
              className={`px-3 py-1.5 rounded-lg text-sm ${tab === "saved" ? "bg-amber-500 text-white" : "bg-slate-200 dark:bg-slate-800"}`}
            >
              Salvos
            </button>
            <button
              onClick={() => setTab("history")}
              className={`px-3 py-1.5 rounded-lg text-sm ${tab === "history" ? "bg-amber-500 text-white" : "bg-slate-200 dark:bg-slate-800"}`}
            >
              Histórico
            </button>
          </div>
          <button onClick={onClose} className="p-1 rounded hover:bg-slate-200 dark:hover:bg-slate-800">
            <X size={18} />
          </button>
        </div>

        {tab === "saved" && (
          <div className="space-y-2">
            {savedEncounters.length === 0 && <p className="text-sm text-slate-500">Nenhum encontro salvo.</p>}
            {savedEncounters.map((s) => (
              <div key={s.id} className="flex items-center justify-between text-sm border border-slate-200 dark:border-slate-800 rounded-lg px-3 py-2">
                <button onClick={() => loadEncounter(s.encounter)} className="text-left flex-1 hover:underline">
                  <span className="font-medium">{s.label}</span>
                  <span className="block text-xs text-slate-500">{s.encounter.length} tipo(s) de criatura</span>
                </button>
                <button onClick={() => deleteSavedEncounter(s.id)} className="p-1 text-slate-400 hover:text-red-500">
                  <Trash2 size={14} />
                </button>
              </div>
            ))}
          </div>
        )}

        {tab === "history" && (
          <div className="space-y-2">
            <div className="flex justify-end">
              <button onClick={clearHistory} className="text-xs text-red-500 hover:underline">Limpar histórico</button>
            </div>
            {history.length === 0 && <p className="text-sm text-slate-500">Sem histórico ainda.</p>}
            {history.map((h, i) => (
              <button
                key={i}
                onClick={() => loadEncounter(h.encounter)}
                className="w-full text-left text-sm border border-slate-200 dark:border-slate-800 rounded-lg px-3 py-2 hover:bg-slate-100 dark:hover:bg-slate-800"
              >
                <span className="block text-xs text-slate-500">{new Date(h.at).toLocaleString("pt-BR")}</span>
                {h.encounter.length} tipo(s) · {h.totalXp} XP
              </button>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
