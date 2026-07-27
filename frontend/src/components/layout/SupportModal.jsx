import { useState } from "react";
import { X, Coffee, Copy, Check } from "lucide-react";
import { PIX_KEY } from "../../config";

export default function SupportModal({ onClose }) {
  const [copied, setCopied] = useState(false);

  async function copyKey() {
    await navigator.clipboard.writeText(PIX_KEY);
    setCopied(true);
    setTimeout(() => setCopied(false), 1500);
  }

  return (
    <div className="fixed inset-0 z-50 bg-black/50 flex items-center justify-center p-4" onClick={onClose}>
      <div
        className="bg-white dark:bg-slate-900 rounded-xl shadow-2xl w-full max-w-sm p-5 text-center"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="flex justify-end">
          <button onClick={onClose} className="p-1 rounded hover:bg-slate-200 dark:hover:bg-slate-800">
            <X size={18} />
          </button>
        </div>

        <Coffee className="mx-auto text-amber-500 mb-2" size={32} />
        <h2 className="text-lg font-bold mb-1">Apoiar o projeto</h2>
        <p className="text-sm text-slate-500 mb-4">
          Chompbox é gratuito e feito nas horas vagas. Se ele te ajudou a montar um encontro, um café é sempre bem-vindo.
        </p>

        {PIX_KEY ? (
          <button
            onClick={copyKey}
            className="w-full flex items-center justify-center gap-2 px-4 py-2 rounded-lg bg-amber-500 text-white font-medium hover:bg-amber-600"
          >
            {copied ? <Check size={16} /> : <Copy size={16} />}
            {copied ? "Chave copiada!" : "Copiar chave PIX"}
          </button>
        ) : (
          <p className="text-xs text-slate-400 border border-dashed border-slate-300 dark:border-slate-700 rounded-lg py-3">
            Chave PIX em breve.
          </p>
        )}
      </div>
    </div>
  );
}
