import { X } from "lucide-react";

const SHORTCUTS = [
  ["Ctrl+K", "Focar na busca"],
  ["Ctrl+F", "Alternar painel de filtros"],
  ["Ctrl+G", "Gerar encontro"],
  ["Ctrl+S", "Salvar encontro atual"],
  ["Ctrl+Shift+\\", "Alternar tema claro/escuro"],
  ["Ctrl+/", "Mostrar esta ajuda"],
  ["Esc", "Fechar janelas abertas"],
];

export default function ShortcutsModal({ onClose }) {
  return (
    <div className="fixed inset-0 z-50 bg-black/50 flex items-center justify-center p-4" onClick={onClose}>
      <div
        className="bg-white dark:bg-slate-900 rounded-xl shadow-2xl w-full max-w-sm p-5"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="flex items-center justify-between mb-3">
          <h2 className="text-lg font-bold">Atalhos de teclado</h2>
          <button onClick={onClose} className="p-1 rounded hover:bg-slate-200 dark:hover:bg-slate-800">
            <X size={18} />
          </button>
        </div>
        <div className="space-y-2">
          {SHORTCUTS.map(([key, desc]) => (
            <div key={key} className="flex items-center justify-between text-sm">
              <span className="text-slate-500">{desc}</span>
              <kbd className="px-2 py-0.5 rounded bg-slate-200 dark:bg-slate-800 text-xs font-mono">{key}</kbd>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
