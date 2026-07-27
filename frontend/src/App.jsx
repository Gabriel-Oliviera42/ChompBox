import { useEffect, useRef, useState } from "react";
import useStore from "./store/useStore";
import { fetchMonster } from "./api/client";
import { decodeEncounterFromUrl } from "./utils/share";
import Header from "./components/layout/Header";
import Footer from "./components/layout/Footer";
import ShortcutsModal from "./components/layout/ShortcutsModal";
import SupportModal from "./components/layout/SupportModal";
import MonsterLibrary from "./components/library/MonsterLibrary";
import MonsterModal from "./components/monster/MonsterModal";
import PartyPanel from "./components/party/PartyPanel";
import EncounterPanel from "./components/encounter/EncounterPanel";
import useKeyboardShortcuts from "./hooks/useKeyboardShortcuts";

export default function App() {
  const theme = useStore((s) => s.theme);
  const toggleTheme = useStore((s) => s.toggleTheme);
  const setEncounter = useStore((s) => s.setEncounter);
  const updateGroup = useStore((s) => s.updateGroup);
  const partyGroups = useStore((s) => s.partyGroups);
  const closeMonster = useStore((s) => s.closeMonster);

  const [showShortcuts, setShowShortcuts] = useState(false);
  const [showSupport, setShowSupport] = useState(false);
  const [showFilters, setShowFilters] = useState(false);
  const searchInputRef = useRef(null);

  useEffect(() => {
    document.documentElement.classList.toggle("dark", theme === "dark");
  }, [theme]);

  // carrega encontro compartilhado via ?share= na URL, uma vez
  useEffect(() => {
    const shared = decodeEncounterFromUrl();
    if (!shared) return;
    Promise.all(
      shared.entries.map(([name, qty]) =>
        fetchMonster(name).then((m) => ({ monster: m, quantity: qty }))
      )
    )
      .then((entries) => setEncounter(entries.filter((e) => e.monster && !e.monster.error)))
      .catch(() => {});
    shared.groups.forEach((g, i) => {
      const existing = partyGroups[i];
      if (existing) updateGroup(existing.id, g);
    });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  useKeyboardShortcuts({
    onFocusSearch: () => searchInputRef.current?.focus(),
    onToggleFilters: () => setShowFilters((v) => !v),
    onGenerate: () => {},
    onSave: () => {},
    onToggleTheme: toggleTheme,
    onHelp: () => setShowShortcuts((v) => !v),
    onEscape: () => {
      setShowShortcuts(false);
      setShowSupport(false);
      setShowFilters(false);
      closeMonster();
    },
  });

  return (
    <div className="h-screen flex flex-col overflow-hidden">
      <Header onOpenSupport={() => setShowSupport(true)} />

      <main className="flex-1 min-h-0 max-w-[1600px] w-full mx-auto p-4 overflow-hidden">
        <div className="h-full flex flex-col lg:flex-row gap-4">
          <div className="flex-1 min-w-0 min-h-0">
            <MonsterLibrary
              searchInputRef={searchInputRef}
              showFilters={showFilters}
              onOpenFilters={() => setShowFilters(true)}
              onCloseFilters={() => setShowFilters(false)}
            />
          </div>
          <aside className="w-full lg:w-96 shrink-0 space-y-4 overflow-y-auto">
            <PartyPanel />
            <EncounterPanel />
          </aside>
        </div>
      </main>

      <Footer />

      <MonsterModal />
      {showShortcuts && <ShortcutsModal onClose={() => setShowShortcuts(false)} />}
      {showSupport && <SupportModal onClose={() => setShowSupport(false)} />}
    </div>
  );
}
