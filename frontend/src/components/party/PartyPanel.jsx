import React from 'react'
import { Plus, Minus, Trash2 } from 'lucide-react'
import useStore from '../../store/useStore'

function PartyPanel() {
  const { party, addPartyMember, removePartyMember, updatePartyLevel, powerLevel, setPowerLevel, resetParty } = useStore()

  return (
    <div className="bg-slate-900 rounded-lg p-6 border border-slate-800">
      <div className="flex justify-between items-center mb-4">
        <h2 className="text-xl font-bold text-red-600">Party</h2>
        <button
          onClick={resetParty}
          className="px-3 py-1 bg-slate-700 hover:bg-slate-600 text-white text-sm rounded-lg transition-colors"
        >
          Limpar Tudo
        </button>
      </div>
      
      {/* Seletor de Poder do Grupo */}
      <div className="mb-4">
        <label className="block text-sm font-medium mb-2">Poder do Grupo</label>
        <select
          value={powerLevel}
          onChange={(e) => setPowerLevel(e.target.value)}
          className="w-full px-3 py-2 bg-slate-800 border border-slate-600 rounded-lg focus:outline-none focus:ring-2 focus:ring-red-600"
        >
          <option value="standard">Padrão</option>
          <option value="strong">Fortes (+1 nível)</option>
          <option value="weak">Apelões (+2 níveis)</option>
        </select>
      </div>
      
      <div className="space-y-3">
        {party.map(member => (
          <div key={member.id} className="flex items-center gap-3 bg-slate-800 p-3 rounded">
            <span className="text-sm font-medium w-16">Jogador {member.id}</span>
            
            <div className="flex items-center gap-2 flex-1">
              <button
                onClick={() => updatePartyLevel(member.id, Math.max(1, member.level - 1))}
                className="p-1 hover:bg-slate-700 rounded transition-colors"
              >
                <Minus className="w-4 h-4" />
              </button>
              
              <input
                type="number"
                min="1"
                max="20"
                value={member.level}
                onChange={(e) => updatePartyLevel(member.id, parseInt(e.target.value) || 1)}
                className="w-16 px-2 py-1 bg-slate-700 border border-slate-600 rounded text-center focus:outline-none focus:ring-2 focus:ring-red-600"
              />
              
              <button
                onClick={() => updatePartyLevel(member.id, Math.min(20, member.level + 1))}
                className="p-1 hover:bg-slate-700 rounded transition-colors"
              >
                <Plus className="w-4 h-4" />
              </button>
            </div>
            
            <span className="text-sm text-gray-400">
              Nível {member.level}
              {powerLevel === 'strong' && ` (efetivo: ${member.level + 1})`}
              {powerLevel === 'weak' && ` (efetivo: ${member.level + 2})`}
            </span>
            
            <button
              onClick={() => removePartyMember(member.id)}
              className="p-1 hover:bg-red-700 rounded transition-colors"
            >
              <Trash2 className="w-4 h-4" />
            </button>
          </div>
        ))}
        
        <button
          onClick={addPartyMember}
          className="w-full mt-4 bg-red-600 hover:bg-red-700 text-white py-2 px-4 rounded-lg font-medium transition-colors flex items-center justify-center gap-2"
        >
          <Plus className="w-4 h-4" />
          Adicionar Jogador
        </button>
      </div>
    </div>
  )
}

export default PartyPanel
