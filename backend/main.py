# Backend FastAPI - D&D Encounter Curator
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import json
import os

# Importar motor matemático
from core.engine import calculate_party_thresholds, calculate_encounter_xp, evaluate_difficulty

# Inicializar FastAPI
app = FastAPI(title="D&D Encounter Curator API", version="1.0.0")

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permitir todas as origens por enquanto
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Carregar monstros na memória na inicialização
MONSTERS_DATA = []
MONSTERS_MAP = {}  # Para busca rápida por ID
MONSTERS_TAGS = {}  # Para armazenar tags dos monstros

def load_monsters():
    """Carrega os monstros do JSON para a memória"""
    global MONSTERS_DATA, MONSTERS_MAP, MONSTERS_TAGS
    try:
        json_path = os.path.join(os.path.dirname(__file__), 'data', 'monsters_base.json')
        with open(json_path, 'r', encoding='utf-8') as f:
            MONSTERS_DATA = json.load(f)
        
        # Criar mapa para busca rápida por ID
        MONSTERS_MAP = {monster['id']: monster for monster in MONSTERS_DATA}
        
        # Carregar tags
        tags_path = os.path.join(os.path.dirname(__file__), 'data', 'monsters_tags.json')
        with open(tags_path, 'r', encoding='utf-8') as f:
            MONSTERS_TAGS = json.load(f)
        
        print(f"✅ {len(MONSTERS_DATA)} monstros carregados na memória")
        print(f"✅ {len(MONSTERS_TAGS)} tags carregadas")
    except Exception as e:
        print(f"❌ Erro ao carregar monstros: {e}")
        MONSTERS_DATA = []
        MONSTERS_MAP = {}

# Carregar monstros ao iniciar
load_monsters()

# Modelos Pydantic
class EncounterRequest(BaseModel):
    party_levels: List[int]
    monsters_xp: List[int]

class EncounterResponse(BaseModel):
    party_thresholds: dict
    encounter_xp: dict
    difficulty: str

# Endpoints
@app.get("/")
async def root():
    return {"message": "D&D Encounter Curator API", "version": "1.0.0"}

@app.get("/api/monsters", response_model=List[dict])
async def get_monsters(search: Optional[str] = None):
    """Retorna lista de monstros, com busca opcional e tags"""
    monsters = MONSTERS_DATA
    
    if search:
        search_lower = search.lower()
        monsters = [
            monster for monster in monsters 
            if search_lower in monster['name'].lower() or 
               search_lower in monster.get('type', '').lower()
        ]
    
    # Adicionar tags a cada monstro
    monsters_with_tags = []
    for monster in monsters:
        monster_copy = monster.copy()
        monster_id = monster.get('id')
        tags = MONSTERS_TAGS.get(monster_id, [])
        monster_copy['tags'] = tags
        monsters_with_tags.append(monster_copy)
    
    return monsters_with_tags

@app.get("/api/monsters/{monster_id}")
async def get_monster(monster_id: str):
    """Retorna um monstro específico por ID"""
    if monster_id not in MONSTERS_MAP:
        raise HTTPException(status_code=404, detail="Monstro não encontrado")
    return MONSTERS_MAP[monster_id]

@app.post("/api/encounter/calculate", response_model=EncounterResponse)
async def calculate_encounter(request: EncounterRequest):
    """
    Calcula a dificuldade de um encontro.
    JSON de entrada: {"party_levels": [3, 3, 3, 4], "monsters_xp": [50, 50, 200]}
    """
    try:
        # Validar entrada
        if not request.party_levels:
            raise HTTPException(status_code=400, detail="party_levels não pode estar vazio")
        if not request.monsters_xp:
            raise HTTPException(status_code=400, detail="monsters_xp não pode estar vazio")
        
        # Calcular limiares da party
        party_thresholds = calculate_party_thresholds(request.party_levels)
        
        # Calcular XP do encontro
        encounter_result = calculate_encounter_xp(request.monsters_xp)
        
        # Avaliar dificuldade
        difficulty = evaluate_difficulty(party_thresholds, encounter_result['adjusted_xp'])
        
        return EncounterResponse(
            party_thresholds=party_thresholds,
            encounter_xp=encounter_result,
            difficulty=difficulty
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro no cálculo: {str(e)}")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "monsters_loaded": len(MONSTERS_DATA),
        "api_version": "1.0.0"
    }
