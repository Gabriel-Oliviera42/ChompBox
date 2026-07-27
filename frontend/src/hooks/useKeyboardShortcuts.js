import { useEffect } from "react";

export default function useKeyboardShortcuts({
  onFocusSearch,
  onToggleFilters,
  onGenerate,
  onSave,
  onToggleTheme,
  onHelp,
  onEscape,
}) {
  useEffect(() => {
    function handler(e) {
      const ctrl = e.ctrlKey || e.metaKey;
      if (e.key === "Escape") {
        onEscape?.();
        return;
      }
      if (!ctrl) return;

      if (e.key.toLowerCase() === "k") {
        e.preventDefault();
        onFocusSearch?.();
      } else if (e.key.toLowerCase() === "f") {
        e.preventDefault();
        onToggleFilters?.();
      } else if (e.key.toLowerCase() === "g") {
        e.preventDefault();
        onGenerate?.();
      } else if (e.key.toLowerCase() === "s") {
        e.preventDefault();
        onSave?.();
      } else if (e.key === "/") {
        e.preventDefault();
        onHelp?.();
      } else if (e.shiftKey && e.key === "\\") {
        e.preventDefault();
        onToggleTheme?.();
      }
    }
    window.addEventListener("keydown", handler);
    return () => window.removeEventListener("keydown", handler);
  }, [onFocusSearch, onToggleFilters, onGenerate, onSave, onToggleTheme, onHelp, onEscape]);
}
