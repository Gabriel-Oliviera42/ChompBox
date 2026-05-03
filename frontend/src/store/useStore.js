import { create } from "zustand";
import { persist } from "zustand/middleware";
import axios from "axios";

const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

const useStore = create(
  persist(
    (set, get) => ({
      // Estado da Party
      party: [
        { id: 1, level: 3 },
        { id: 2, level: 3 },
        { id: 3, level: 3 },
        { id: 4, level: 3 },
      ],

      // Estado do Encontro
      encounter: [],

      // Estado da UI
      searchQuery: "",
      monsters: [],
      loading: false,
      difficulty: null,

      // Estado do Poder do Grupo
      powerLevel: "standard", // 'standard', 'strong', 'weak'

      // Estado de Filtros
      selectedTag: null, // 'Minion', 'Boss', 'Brute', 'Skirmisher', 'Scary', null

      // Ações da Party
      addPartyMember: () => {
        const newId = Math.max(...get().party.map((p) => p.id), 0) + 1;
        set((state) => ({
          party: [...state.party, { id: newId, level: 1 }],
        }));
      },

      removePartyMember: (id) => {
        set((state) => ({
          party: state.party.filter((member) => member.id !== id),
        }));
      },

      updatePartyLevel: (id, level) => {
        set((state) => ({
          party: state.party.map((member) =>
            member.id === id ? { ...member, level } : member,
          ),
        }));
      },

      setPowerLevel: (level) => {
        set({ powerLevel: level });
      },

      setSelectedTag: (tag) => {
        set({ selectedTag: tag });
      },

      resetParty: () => {
        set({
          party: [
            { id: 1, level: 3 },
            { id: 2, level: 3 },
            { id: 3, level: 3 },
            { id: 4, level: 3 },
          ],
          powerLevel: "standard",
        });
      },

      // Ações do Encontro
      addToEncounter: (monster) => {
        set((state) => {
          const existing = state.encounter.find((m) => m.id === monster.id);
          if (existing) {
            return {
              encounter: state.encounter.map((m) =>
                m.id === monster.id ? { ...m, quantity: m.quantity + 1 } : m,
              ),
            };
          } else {
            return {
              encounter: [...state.encounter, { ...monster, quantity: 1 }],
            };
          }
        });
      },

      removeFromEncounter: (id) => {
        set((state) => ({
          encounter: state.encounter.filter((monster) => monster.id !== id),
        }));
      },

      updateEncounterQuantity: (id, quantity) => {
        if (quantity <= 0) {
          get().removeFromEncounter(id);
          return;
        }

        set((state) => ({
          encounter: state.encounter.map((monster) =>
            monster.id === id ? { ...monster, quantity } : monster,
          ),
        }));
      },

      clearEncounter: () => {
        set({ encounter: [] });
      },

      // Ações da UI
      setSearchQuery: (query) => {
        set({ searchQuery: query });
      },

      fetchMonsters: async () => {
        try {
          const response = await axios.get(`${API_URL}/api/monsters`);
          set({ monsters: response.data, loading: false });
        } catch (error) {
          console.error("Erro ao buscar monstros:", error);
          set({ loading: false });
        }
      },

      calculateEncounter: async () => {
        const { party, encounter, powerLevel } = get();

        if (party.length === 0 || encounter.length === 0) {
          set({ difficulty: null });
          return;
        }

        // Aplicar bônus do Poder do Grupo
        let adjustedPartyLevels = party.map((member) => {
          let adjustedLevel = member.level;

          if (powerLevel === "strong") {
            adjustedLevel = member.level + 1;
          } else if (powerLevel === "weak") {
            adjustedLevel = member.level + 2;
          }
          // 'standard' mantém o nível original

          return adjustedLevel;
        });

        const monstersXp = encounter.flatMap((monster) =>
          Array(monster.quantity).fill(monster.xp || 0),
        );

        try {
          const response = await axios.post(`${API_URL}/api/calculate`, {
            party_levels: adjustedPartyLevels,
            monsters_xp: monstersXp,
          });

          set({ difficulty: response.data });
        } catch (error) {
          console.error("Erro ao calcular encontro:", error);
        }
      },
    }),
    {
      name: "dd-encounter-curator-storage", // nome do storage
      partialize: (state) => ({
        // Apenas estes campos serão persistidos
        party: state.party,
        powerLevel: state.powerLevel,
        encounter: state.encounter,
      }),
    },
  ),
);

export default useStore;
