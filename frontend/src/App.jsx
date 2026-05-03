import React, { useEffect } from 'react'
import PartyPanel from './components/party/PartyPanel'
import MonsterList from './components/library/MonsterList'
import EncounterPanel from './components/encounter/EncounterPanel'
import useStore from './store/useStore'

function App() {
  const { fetchMonsters, calculateEncounter } = useStore()

  useEffect(() => {
    // Carregar monstros ao iniciar
    fetchMonsters()
  }, [])

  useEffect(() => {
    // Recalcular encontro quando mudar
    calculateEncounter()
  }, [])

  return (
    <div className="min-h-screen bg-slate-950 text-white">
      <div className="container mx-auto px-4 py-6">
        <h1 className="text-3xl font-bold text-center mb-8 text-red-600">
          D&D Encounter Curator
        </h1>
        
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Esquerda: Party/Filtros */}
          <div className="lg:col-span-1">
            <PartyPanel />
          </div>
          
          {/* Centro: Lista de Monstros */}
          <div className="lg:col-span-1">
            <MonsterList />
          </div>
          
          {/* Direita: Carrinho do Encontro */}
          <div className="lg:col-span-1">
            <EncounterPanel />
          </div>
        </div>
      </div>
    </div>
  )
}

export default App
