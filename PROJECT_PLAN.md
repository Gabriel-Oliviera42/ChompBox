# D&D Encounter Curator - Project Plan

## Stack Tecnológica
- **Backend**: Python com FastAPI (deploy no Render)
- **Frontend**: React com Tailwind CSS e Zustand
- **Comunicação**: Axios ou Fetch API
- **Dados**: Apenas leitura de arquivos JSON (sem banco de dados)

## UI/UX - Dark Fantasy Industrial
- **Tema**: Dark Mode Nativo
- **Background**: slate-950
- **Cards**: slate-900
- **Bordas**: slate-800
- **Destaques/Botões**: Vermelho fechado (crimson-700 ou ruby-600)
- **Indicadores de Dificuldade**: Verde (Fácil), Amarelo (Médio), Laranja (Difícil), Vermelho Vivo (Mortal)
- **Ícones**: lucide-react (traços finos e elegantes)

---

## Roadmap de Desenvolvimento

### [x] FASE 1: O Alicerce de Dados e Setup
- [x] Criar o arquivo PROJECT_PLAN.md e a estrutura de pastas base.
- [x] Backend: Criar scripts/fetch_srd.py para consumir a API Open5e e salvar data/monsters_base.json (apenas: id, name, challenge_rating, xp, type, size).
- [x] **Fase 1: Setup Inicial**
  - [x] Criar estrutura de pastas
  - [x] Iniciar backend FastAPI
  - [x] Fetch script para monstros SRD
  - [x] Testar fetch e validação

### [x] FASE 2: Motor Matemático (Testado no Terminal)
- [x] **Fase 2: Motor Matemático**
  - [x] Implementar XP thresholds (nível 1-20)
  - [x] Implementar encounter multipliers
  - [x] Criar funções de cálculo
  - [x] Testar cenários de dificuldade

### [x] FASE 3: FastAPI e Integração Inicial
- [x] **Fase 3: Backend API**
  - [x] FastAPI com CORS
  - [x] Carregar monsters JSON
  - [x] Endpoint GET /api/monsters
  - [x] Endpoint POST /api/encounter/calculate
  - [x] Testar API completa

### [x] FASE 4: Frontend Base (Clone Kobold)
- [x] **Fase 4: Frontend Base (Clone Kobold)**
  - [x] Inicializar frontend com Vite React
  - [x] Instalar dependências (Tailwind, Zustand, Axios, Lucide)
  - [x] Configurar Tailwind com cores do projeto
  - [x] Criar Store Zustand para party e encounter
  - [x] Componentes base: App.jsx (3 colunas), PartyPanel.jsx, MonsterList.jsx, EncounterPanel.jsx
  - [x] Fornecer comandos npm install e npm run dev
- [x] Frontend: Implementar debounce na busca de monstros.
- [x] Frontend: Testar o fluxo completo de adicionar jogador e monstro e ver a barra de dificuldade mudar. Aguardar aprovação.

### [x] FASE 5: Regra do "Grupo Overpowered"
- [x] **Fase 5: A Regra do "Grupo Overpowered"**
  - [x] Adicionar seletor de "Poder do Grupo" no PartyPanel.jsx
  - [x] Implementar lógica de bônus (+1, +2 níveis)
  - [x] Atualizar cálculo de encontro com bônus aplicados
  - [x] Verificar reatividade instantânea na barra de dificuldade

- [x] **Fase 6: Sistema de Tags Táticas**
  - [x] Criar script generate_tags.py com heurísticas automáticas
  - [x] Gerar monsters_tags.json com 5 tags (Minion, Boss, Brute, Skirmisher, Scary)
  - [x] Atualizar backend para carregar e mesclar tags na API
  - [x] Implementar pills de tags clicáveis no MonsterList.jsx
  - [x] Adicionar filtro combinado (busca + tag)
  - [x] Exibir tags visuais em cada monstro

- [x] **Fase 7: Persistência (Local Storage) e Polimento de UX**
  - [x] Implementar middleware persist do Zustand
  - [x] Configurar persist para party, powerLevel, encounter
  - [x] Criar botão "Limpar Tudo" no PartyPanel.jsx
  - [x] Adicionar overflow-y-auto na lista de monstros
  - [x] Testar persistência com F5 (funcionando)

- [x] **Fase 8: Exportar Encontro**
  - [x] Criar botão "Copiar Resumo" no EncounterPanel.jsx
  - [x] Implementar função de formatação Markdown
  - [x] Adicionar ícone de clipboard do lucide-react
  - [x] Implementar cópia para área de transferência
  - [x] Adicionar feedback visual com "Copiado! ✅"
  - [x] Testar exportação completa (funcionando)

### [ ] FASE 6: 🛑 PARADA OBRIGATÓRIA (BANCO AUXILIAR) 🛑
- [ ] Ação do Windsurf: Ao terminar a Fase 5, PARE TUDO. Atualize o PROJECT_PLAN.md e avise o usuário: "Fase 5 concluída. Por favor, forneça o monsters_tags.json para iniciarmos a curadoria." NÃO crie o endpoint de tags antes disso.

### [ ] FASE 7: Curadoria Temática e Exportação
- [ ] Backend: Com o monsters_tags.json inserido pelo usuário, criar endpoint /api/recommend cruzando as tags.
- [ ] Frontend: Adicionar UI de filtro por Clima/Cenário.
- [ ] Frontend: Criar botão "Exportar Encontro" (Gera Markdown estilo Homebrewery para a área de transferência).

---

## Estrutura de Pastas
```
/
├── PROJECT_PLAN.md          # Arquivo de contexto e checklist
├── backend/                 # Python FastAPI
│   ├── main.py              
│   ├── requirements.txt
│   ├── data/
│   │   ├── monsters_base.json    # Dados puros gerados na Fase 1
│   │   └── monsters_tags.json    # Criado apenas na Fase 6
│   ├── core/
│   │   ├── engine.py        # Lógica matemática (D&D 5e)
│   │   └── curator.py       # Lógica de tags
│   ├── api/
│   │   └── routes.py        # Endpoints
│   └── scripts/
│       ├── fetch_srd.py     # Coleta dados da API Open5e
│       └── test_terminal.py # Scripts de teste isolados
└── frontend/                # React (Vite ou Next) + Zustand
    ├── src/
    │   ├── components/
    │   │   ├── layout/      
    │   │   ├── party/       
    │   │   ├── library/     
    │   │   └── encounter/   
    │   ├── store/
    │   │   └── useStore.js  # Gerenciamento de estado global
    │   ├── utils/
    │   └── App.jsx
    └── package.json
```
