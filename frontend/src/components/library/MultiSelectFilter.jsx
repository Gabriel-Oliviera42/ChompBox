import { useState, useMemo, useRef, useLayoutEffect } from "react";
import { createPortal } from "react-dom";
import { ChevronDown } from "lucide-react";

// isOpen/onToggle vêm do pai, que guarda só um dropdown aberto por vez.
// Portal em document.body pra não contar como overflow do modal e gerar scroll fantasma.
export default function MultiSelectFilter({ label, options, selected, onChange, isOpen, onToggle }) {
  const [search, setSearch] = useState("");
  const buttonRef = useRef(null);
  const [rect, setRect] = useState(null);

  useLayoutEffect(() => {
    if (!isOpen || !buttonRef.current) return;
    function updateRect() {
      setRect(buttonRef.current.getBoundingClientRect());
    }
    updateRect();
    window.addEventListener("resize", updateRect);
    window.addEventListener("scroll", updateRect, true);
    return () => {
      window.removeEventListener("resize", updateRect);
      window.removeEventListener("scroll", updateRect, true);
    };
  }, [isOpen]);

  const filteredOptions = useMemo(() => {
    if (!search.trim()) return options;
    const s = search.toLowerCase();
    return options.filter((o) => o.toLowerCase().includes(s));
  }, [options, search]);

  function toggle(option) {
    if (selected.includes(option)) {
      onChange(selected.filter((v) => v !== option));
    } else {
      onChange([...selected, option]);
    }
  }

  return (
    <div className="relative">
      <button
        ref={buttonRef}
        onClick={onToggle}
        className="w-full flex items-center justify-between text-sm px-3 py-2 rounded-lg border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-900 hover:border-amber-500"
      >
        <span className="truncate">
          {label}
          {selected.length > 0 && (
            <span className="ml-1 text-amber-600 dark:text-amber-400">({selected.length})</span>
          )}
        </span>
        <ChevronDown size={14} className={isOpen ? "rotate-180" : ""} />
      </button>

      {isOpen && rect &&
        createPortal(
          <div
            className="fixed z-50 w-64 max-h-72 overflow-auto rounded-lg border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-900 shadow-xl p-2"
            style={{ top: rect.bottom + 4, left: Math.min(rect.left, window.innerWidth - 256 - 8) }}
          >
            {options.length > 8 && (
              <input
                autoFocus
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder="Filtrar..."
                className="w-full mb-2 px-2 py-1 text-sm rounded border border-slate-300 dark:border-slate-700 bg-transparent"
              />
            )}
            {filteredOptions.map((o) => (
              <label
                key={o}
                className="flex items-center gap-2 text-sm px-1 py-1 rounded hover:bg-slate-100 dark:hover:bg-slate-800 cursor-pointer"
              >
                <input
                  type="checkbox"
                  checked={selected.includes(o)}
                  onChange={() => toggle(o)}
                  className="accent-amber-500"
                />
                <span className="truncate">{o}</span>
              </label>
            ))}
            {filteredOptions.length === 0 && (
              <p className="text-xs text-slate-500 px-1">Nada encontrado.</p>
            )}
          </div>,
          document.body
        )}
    </div>
  );
}
