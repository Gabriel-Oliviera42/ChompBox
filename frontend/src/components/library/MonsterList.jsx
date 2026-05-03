import React, { useEffect, useState } from 'react'
import { Search, Plus } from 'lucide-react'
import useStore from '../../store/useStore'

function MonsterList() {
  const { monsters, loading, searchQuery, setSearchQuery, addToEncounter, selectedTag, setSelectedTag } = useStore()
  const [debouncedSearch, setDebouncedSearch] = useState('')

  // Debounce para busca
  useEffect(() => {
    const timer = setTimeout(() => {
      setDebouncedSearch(searchQuery)
    }, 300)
    
    return () => clearTimeout(timer)
  }, [searchQuery])

  // Buscar monstros quando o debounce mudar
  useEffect(() => {
    // A busca real será feita pela store quando necessário
    // Por enquanto, apenas filtramos localmente
  }, [debouncedSearch])

  const filteredMonsters = monsters.filter(monster => {
    const matchesSearch = monster.name.toLowerCase().includes(searchQuery.toLowerCase())
    const matchesTag = !selectedTag || (monster.tags && monster.tags.includes(selectedTag))
    return matchesSearch && matchesTag
  })

  const handleAddToEncounter = (monster) => {
    addToEncounter(monster)
  }

  return (
    <div className="bg-slate-900 rounded-lg p-6 border border-slate-800">
      <h2 className="text-xl font-bold mb-4 text-red-600">Biblioteca de Monstros</h2>
      
      {/* Campo de busca */}
      <div className="relative mb-4">
        <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-4 h-4" />
        <input
          type="text"
          placeholder="Buscar monstros..."
          value={searchQuery}
          onChange={(e) => setSearchQuery(e.target.value)}
          className="w-full pl-10 pr-4 py-2 bg-slate-800 border border-slate-600 rounded-lg focus:outline-none focus:ring-2 focus:ring-red-600"
        />
      </div>

      {/* Pills de Tags */}
      <div className="mb-4">
        <div className="flex flex-wrap gap-2">
          {['Minion', 'Boss', 'Brute', 'Skirmisher', 'Scary'].map(tag => (
            <button
              key={tag}
              onClick={() => setSelectedTag(selectedTag === tag ? null : tag)}
              className={`px-3 py-1 rounded-full text-sm font-medium transition-colors ${
                selectedTag === tag
                  ? 'bg-red-600 text-white'
                  : 'bg-slate-700 text-gray-300 hover:bg-slate-600'
              }`}
            >
              {tag}
            </button>
          ))}
          {selectedTag && (
            <button
              onClick={() => setSelectedTag(null)}
              className="px-3 py-1 rounded-full text-sm font-medium bg-slate-700 text-gray-300 hover:bg-slate-600 transition-colors"
            >
              Limpar
            </button>
          )}
        </div>
      </div>

      {/* Lista de monstros com overflow controlado */}
      <div className="space-y-2 max-h-96 overflow-y-auto pr-2">
        {loading ? (
          <div className="text-center py-8 text-gray-400">
            Carregando monstros...
          </div>
        ) : filteredMonsters.length === 0 ? (
          <div className="text-center py-8 text-gray-400">
            Nenhum monstro encontrado
          </div>
        ) : (
          filteredMonsters.map(monster => (
            <div
              key={monster.id}
              className="flex items-center justify-between p-3 bg-slate-800 hover:bg-slate-700 rounded-lg transition-colors"
            >
              <div className="flex-1">
                <h3 className="font-medium">{monster.name}</h3>
                <div className="text-sm text-gray-400">
                  {monster.type} • {monster.size} • CR {monster.challenge_rating} • {monster.xp} XP
                </div>
                {monster.tags && monster.tags.length > 0 && (
                  <div className="flex flex-wrap gap-1 mt-1">
                    {monster.tags.map(tag => (
                      <span key={tag} className="px-2 py-0.5 bg-slate-700 text-gray-300 rounded-full text-xs">
                        {tag}
                      </span>
                    ))}
                  </div>
                )}
              </div>
              
              <button
                onClick={() => handleAddToEncounter(monster)}
                className="ml-3 bg-red-600 hover:bg-red-700 text-white p-2 rounded-lg transition-colors"
                title="Adicionar ao encontro"
              >
                <Plus className="w-4 h-4" />
              </button>
            </div>
          ))
        )}
      </div>
    </div>
  )
}

export default MonsterList
