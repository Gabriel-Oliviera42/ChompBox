import { create } from "zustand";
import { persist } from "zustand/middleware";

let nextGroupId = 1;
let nextEntryId = 1;

const useStore = create(
  persist(
    (set, get) => ({
      // ----- tema -----
      theme: "dark",
      toggleTheme: () =>
        set((s) => ({ theme: s.theme === "dark" ? "light" : "dark" })),

      // ----- grupo (party) -----
      partyGroups: [{ id: nextGroupId++, count: 4, level: 1, countsForXp: true, itemQuality: "padrao" }],
      addGenericGroup: () =>
        set((s) => ({
          partyGroups: [
            ...s.partyGroups,
            { id: nextGroupId++, count: 1, level: 1, countsForXp: true, itemQuality: "padrao" },
          ],
        })),
      updateGroup: (id, patch) =>
        set((s) => ({
          partyGroups: s.partyGroups.map((g) => (g.id === id ? { ...g, ...patch } : g)),
        })),
      removeGroup: (id) =>
        set((s) => ({ partyGroups: s.partyGroups.filter((g) => g.id !== id) })),
      partyLevelsFlat: () => {
        const levels = [];
        for (const g of get().partyGroups) {
          if (!g.countsForXp) continue;
          for (let i = 0; i < g.count; i++) levels.push(g.level);
        }
        return levels;
      },
      partyCharacterCount: () =>
        get().partyGroups.reduce((acc, g) => acc + g.count, 0),

      // ----- monstro selecionado (modal de detalhe) -----
      selectedMonsterName: null,
      openMonster: (name) => set({ selectedMonsterName: name }),
      closeMonster: () => set({ selectedMonsterName: null }),

      // ----- encontro atual -----
      encounter: [], // [{ entryId, monster, quantity }]
      addToEncounter: (monster) =>
        set((s) => {
          const existing = s.encounter.find((e) => e.monster.name === monster.name);
          if (existing) {
            return {
              encounter: s.encounter.map((e) =>
                e.monster.name === monster.name ? { ...e, quantity: e.quantity + 1 } : e
              ),
            };
          }
          return {
            encounter: [...s.encounter, { entryId: nextEntryId++, monster, quantity: 1 }],
          };
        }),
      setEncounterQuantity: (entryId, quantity) =>
        set((s) => ({
          encounter:
            quantity <= 0
              ? s.encounter.filter((e) => e.entryId !== entryId)
              : s.encounter.map((e) => (e.entryId === entryId ? { ...e, quantity } : e)),
        })),
      removeFromEncounter: (entryId) =>
        set((s) => ({ encounter: s.encounter.filter((e) => e.entryId !== entryId) })),
      clearEncounter: () => set({ encounter: [] }),
      setEncounter: (entries) =>
        set({
          encounter: entries.map((e) => ({ entryId: nextEntryId++, monster: e.monster, quantity: e.quantity })),
        }),

      // ----- salvos / histórico -----
      savedEncounters: [],
      history: [],
      saveCurrentEncounter: (label) =>
        set((s) => ({
          savedEncounters: [
            { id: Date.now(), label: label || `Encontro ${s.savedEncounters.length + 1}`, encounter: s.encounter, savedAt: new Date().toISOString() },
            ...s.savedEncounters,
          ],
        })),
      deleteSavedEncounter: (id) =>
        set((s) => ({ savedEncounters: s.savedEncounters.filter((e) => e.id !== id) })),
      pushHistory: (entry) =>
        set((s) => ({ history: [entry, ...s.history].slice(0, 30) })),
      clearHistory: () => set({ history: [] }),

      // ----- filtros da biblioteca -----
      filters: {
        q: "", cr_min: 0, cr_max: 30, hp_min: 0, hp_max: null,
        size: [], type_base: [], biomes: [],
        roles: [], sapience: [], niche: [], identity: [], system: [],
        source: [], alignment: [],
      },
      setFilters: (patch) => set((s) => ({ filters: { ...s.filters, ...patch } })),
      resetFilters: () =>
        set({
          filters: {
            q: "", cr_min: 0, cr_max: 30, hp_min: 0, hp_max: null,
            size: [], type_base: [], biomes: [],
            roles: [], sapience: [], niche: [], identity: [], system: [],
            source: [], alignment: [],
          },
        }),
    }),
    {
      name: "koboldplus-storage",
      partialize: (s) => ({
        theme: s.theme,
        partyGroups: s.partyGroups,
        savedEncounters: s.savedEncounters,
        history: s.history,
      }),
    }
  )
);

export default useStore;
