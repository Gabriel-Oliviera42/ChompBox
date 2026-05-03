import React, { useEffect, useState } from 'react'
import { Trash2, Calculator, Clipboard } from 'lucide-react'
import useStore from '../../store/useStore'

function EncounterPanel() {
  const { encounter, difficulty, clearEncounter, removeFromEncounter, updateEncounterQuantity, calculateEncounter, party, powerLevel } = useStore()
  const [isCopied, setIsCopied] = useState(false)

  // Recalcular encontro quando mudar
  useEffect(() => {
    calculateEncounter()
  }, [encounter])

  const getDifficultyColor = (difficulty) => {
    if (!difficulty) return 'text-gray-400'
    switch (difficulty.difficulty) {
      case 'Easy': return 'text-green-500'
      case 'Medium': return 'text-yellow-500'
      case 'Hard': return 'text-orange-500'
      case 'Deadly': return 'text-red-500'
      default: return 'text-gray-400'
    }
  }

  const getDifficultyBgColor = (difficulty) => {
    if (!difficulty) return 'bg-gray-700'
    switch (difficulty.difficulty) {
      case 'Easy': return 'bg-green-700'
      case 'Medium': return 'bg-yellow-700'
      case 'Hard': return 'bg-orange-700'
      case 'Deadly': return 'bg-red-700'
      default: return 'bg-gray-700'
    }
  }

  const totalXP = encounter.reduce((sum, monster) => sum + (monster.xp * monster.quantity), 0)

  const formatEncounterSummary = () => {
    if (encounter.length === 0) return ''
    
    const difficultyText = difficulty ? difficulty.difficulty : 'Não calculado'
    const partyLevels = party.map(member => member.level).sort((a, b) => a - b)
    const powerLevelText = {
      'standard': 'Padrão',
      'strong': 'Fortes (+1)',
      'weak': 'Apelões (+2)'
    }[powerLevel] || 'Padrão'
    
    let summary = `⚔️ Encontro: ${difficultyText} (Total: ${totalXP} XP)\n`
    summary += `👥 Grupo: ${party.length} jogadores (Níveis: ${partyLevels.join(', ')}) | Poder: ${powerLevelText}\n`
    summary += `👹 Monstros:\n`
    
    encounter.forEach(monster => {
      const xpText = monster.quantity > 1 ? `(${monster.xp} XP cada)` : `(${monster.xp} XP)`
      summary += `- ${monster.quantity}x ${monster.name} ${xpText}\n`
    })
    
    return summary.trim()
  }

  const copyToClipboard = async () => {
    const summary = formatEncounterSummary()
    if (!summary) return
    
    try {
      await navigator.clipboard.writeText(summary)
      setIsCopied(true)
      setTimeout(() => setIsCopied(false), 2000)
      console.log('Resumo copiado para a área de transferência!')
    } catch (err) {
      console.error('Erro ao copiar para área de transferência:', err)
      // Fallback para browsers antigos
      const textArea = document.createElement('textarea')
      textArea.value = summary
      document.body.appendChild(textArea)
      textArea.select()
      document.execCommand('copy')
      document.body.removeChild(textArea)
      setIsCopied(true)
      setTimeout(() => setIsCopied(false), 2000)
    }
  }

  return (
    <div className="bg-slate-900 rounded-lg p-6 border border-slate-800">
      <h2 className="text-xl font-bold mb-4 text-red-600">Encontro</h2>
      
      {/* Barra de Dificuldade */}
      {difficulty && (
        <div className="mb-6">
          <div className="flex items-center justify-between mb-2">
            <span className="text-sm font-medium">Dificuldade</span>
            <span className={`text-sm font-bold ${getDifficultyColor(difficulty)}`}>
              {difficulty.difficulty}
            </span>
          </div>
          
          <div className="w-full bg-gray-700 rounded-full h-4 overflow-hidden">
            <div
              className={`h-full transition-all duration-300 ${getDifficultyBgColor(difficulty)}`}
              style={{
                width: `${Math.min(100, (totalXP / difficulty.party_thresholds.deadly) * 100)}%`
              }}
            />
          </div>
          
          <div className="flex justify-between mt-2 text-xs text-gray-400">
            <span>0 XP</span>
            <span>{difficulty.party_thresholds.deadly} XP</span>
          </div>
        </div>
      )}

      {/* Lista de Monstros no Encontro */}
      <div className="space-y-2 mb-4 max-h-64 overflow-y-auto">
        {encounter.length === 0 ? (
          <div className="text-center py-8 text-gray-400">
            Nenhum monstro no encontro
          </div>
        ) : (
          encounter.map(monster => (
            <div
              key={monster.id}
              className="flex items-center justify-between p-3 bg-slate-800 rounded-lg"
            >
              <div className="flex-1">
                <h3 className="font-medium">{monster.name}</h3>
                <div className="text-sm text-gray-400">
                  {monster.xp} XP cada
                </div>
              </div>
              
              <div className="flex items-center gap-2">
                <button
                  onClick={() => updateEncounterQuantity(monster.id, monster.quantity - 1)}
                  className="p-1 hover:bg-slate-700 rounded transition-colors"
                >
                  <Trash2 className="w-4 h-4" />
                </button>
                
                <span className="w-8 text-center font-medium">
                  {monster.quantity}
                </span>
                
                <button
                  onClick={() => updateEncounterQuantity(monster.id, monster.quantity + 1)}
                  className="px-2 py-1 bg-red-600 hover:bg-red-700 text-white rounded transition-colors text-sm"
                >
                  +
                </button>
              </div>
            </div>
          ))
        )}
      </div>

      {/* Total e Ações */}
      <div className="border-t border-slate-700 pt-4">
        <div className="flex justify-between items-center mb-4">
          <span className="font-medium">Total XP:</span>
          <span className="font-bold text-lg">{totalXP}</span>
        </div>
        
        <div className="flex gap-2">
          <button
            onClick={clearEncounter}
            className="flex-1 bg-slate-700 hover:bg-slate-600 text-white py-2 px-4 rounded-lg font-medium transition-colors"
          >
            Limpar Encontro
          </button>
          
          <button
            onClick={copyToClipboard}
            disabled={encounter.length === 0}
            className="flex-1 bg-red-600 hover:bg-red-700 disabled:bg-slate-600 disabled:cursor-not-allowed text-white py-2 px-4 rounded-lg font-medium transition-colors flex items-center justify-center gap-2"
          >
            {isCopied ? (
              <>
                Copiado! ✅
              </>
            ) : (
              <>
                <Clipboard className="w-4 h-4" />
                Copiar Resumo
              </>
            )}
          </button>
        </div>
      </div>
    </div>
  )
}

export default EncounterPanel
