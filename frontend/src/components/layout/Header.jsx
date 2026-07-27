import { Moon, Sun, Coffee } from "lucide-react";
import useStore from "../../store/useStore";
import ChompboxLogo from "./ChompboxLogo";
import { SITE_TAGLINE } from "../../config";

export default function Header({ onOpenSupport }) {
  const theme = useStore((s) => s.theme);
  const toggleTheme = useStore((s) => s.toggleTheme);

  return (
    <header className="shrink-0 flex items-center justify-between border-b border-slate-300 dark:border-slate-800 px-4 py-2.5 bg-white/70 dark:bg-slate-900/70 backdrop-blur sticky top-0 z-30">
      <div className="flex items-center gap-3">
        <ChompboxLogo />
        <span className="text-xs text-slate-500 hidden sm:inline">{SITE_TAGLINE}</span>
      </div>
      <div className="flex items-center gap-1">
        <button
          onClick={onOpenSupport}
          title="Apoiar o projeto"
          className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-sm font-medium bg-amber-500/10 text-amber-600 dark:text-amber-400 hover:bg-amber-500/20"
        >
          <Coffee size={16} />
          <span className="hidden sm:inline">Apoiar</span>
        </button>
        <button
          onClick={toggleTheme}
          title="Alternar tema (Ctrl+Shift+\)"
          className="p-2 rounded-lg hover:bg-slate-200 dark:hover:bg-slate-800"
        >
          {theme === "dark" ? <Sun size={18} /> : <Moon size={18} />}
        </button>
      </div>
    </header>
  );
}
