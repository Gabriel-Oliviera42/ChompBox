from __future__ import annotations
import os
import sys

# a Vercel não coloca a pasta da function no sys.path, então os imports
# simples abaixo (from data import ...) quebravam em produção mesmo
# funcionando local (onde o uvicorn roda de dentro de api/)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware

from data import filter_monsters, sort_monsters, find_by_name, load_tag_index, cr_to_xp
from xp_budget import party_budget, difficulty_for_xp, scale_budget
from generator import generate_encounter, TEMPLATE_TIERS

app = FastAPI(title="Kobold+ API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


def _public(m: dict) -> dict:
    return {k: v for k, v in m.items() if not k.startswith("_")}


@app.get("/api/monsters")
def get_monsters(
    q: str = "",
    cr_min: float = 0,
    cr_max: float = 30,
    hp_min: float | None = None,
    hp_max: float | None = None,
    size: list[str] = Query(default=[]),
    type_base: list[str] = Query(default=[]),
    biomes: list[str] = Query(default=[]),
    roles: list[str] = Query(default=[]),
    sapience: list[str] = Query(default=[]),
    niche: list[str] = Query(default=[]),
    identity: list[str] = Query(default=[]),
    system: list[str] = Query(default=[]),
    source: list[str] = Query(default=[]),
    alignment: list[str] = Query(default=[]),
    sort_by: str = "name",
    sort_dir: str = "asc",
    page: int = 1,
    per_page: int = 25,
    party_levels: list[int] = Query(default=[]),
    item_quality: str = "padrao",
):
    resultado = filter_monsters(
        q=q, cr_min=cr_min, cr_max=cr_max, hp_min=hp_min, hp_max=hp_max,
        size=size, type_base=type_base,
        biomes=biomes, roles=roles, sapience=sapience, niche=niche,
        identity=identity, system=system, source=source, alignment=alignment,
        strict_size=True, strict_alignment=True,
    )
    resultado = sort_monsters(resultado, sort_by=sort_by, sort_dir=sort_dir)
    total = len(resultado)
    start = (page - 1) * per_page
    pagina = resultado[start:start + per_page]

    budget = scale_budget(party_budget(party_levels), item_quality) if party_levels else None
    itens = []
    for m in pagina:
        item = _public(m)
        if budget:
            item["_difficulty_solo"] = difficulty_for_xp(m["_xp"], budget)
        itens.append(item)

    return {"total": total, "page": page, "per_page": per_page, "items": itens}


@app.get("/api/monster")
def get_monster(name: str):
    m = find_by_name(name)
    if not m:
        return {"error": "not found"}, 404
    return _public(m)


@app.get("/api/meta")
def get_meta():
    return load_tag_index()


@app.get("/api/encounter/budget")
def get_budget(levels: list[int] = Query(default=[1, 1, 1, 1]), item_quality: str = "padrao"):
    return scale_budget(party_budget(levels), item_quality)


@app.post("/api/encounter/generate")
def post_generate(payload: dict):
    levels = payload.get("levels", [1, 1, 1, 1])
    difficulty = payload.get("difficulty", "moderate")
    template = payload.get("template", "random")
    filtros = payload.get("filters", {})
    item_quality = payload.get("item_quality", "padrao")

    budget = scale_budget(party_budget(levels), item_quality)
    target_xp = budget.get(difficulty, budget["moderate"])

    resultado = generate_encounter(target_xp, template, filtros)
    escolhidos = resultado["monsters"]
    total_xp = sum(m["_xp"] for m in escolhidos)
    return {
        "monsters": [_public(m) for m in escolhidos],
        "total_xp": total_xp,
        "budget": budget,
        "difficulty_achieved": difficulty_for_xp(total_xp, budget),
        # dificuldade que o gerador realmente mirou -- atrito/fuga ajustam
        # o alvo de propósito, então pode diferir da `difficulty` pedida
        "difficulty_target": difficulty_for_xp(resultado["target_xp"], budget),
        "template_used": resultado["template"],
        "templates_available": list(TEMPLATE_TIERS.keys()) + ["random"],
    }
