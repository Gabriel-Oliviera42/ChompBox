"""Carrega e filtra o banco de criaturas. Sem banco de dados: tudo em
memória, recarregado uma vez por cold start da function."""
from __future__ import annotations
import json
import os
import re
from functools import lru_cache

# cópia local (não backend/data/) -- a Vercel só empacota o que tá dentro de api/
_BANK_PATH = os.path.join(os.path.dirname(__file__), "monsters_bank.json")

CR_VALUE = {"0": 0, "1/8": 0.125, "1/4": 0.25, "1/2": 0.5}
for _n in range(1, 31):
    CR_VALUE[str(_n)] = float(_n)

CR_TO_XP = {
    "0": 10, "1/8": 25, "1/4": 50, "1/2": 100, "1": 200, "2": 450, "3": 700,
    "4": 1100, "5": 1800, "6": 2300, "7": 2900, "8": 3900, "9": 5000,
    "10": 5900, "11": 7200, "12": 8400, "13": 10000, "14": 11500,
    "15": 13000, "16": 15000, "17": 18000, "18": 20000, "19": 22000,
    "20": 25000, "21": 33000, "22": 41000, "23": 50000, "24": 62000,
    "25": 75000, "26": 90000, "27": 105000, "28": 120000, "29": 135000,
    "30": 155000,
}

_SUFIXO_RE = re.compile(r"(\+{1,3}|-{1,3}|\*+)$")

# camada de combate, mais forte pro mais fraco (usa no gerador)
IDENTITY_TIER = {
    "Chefe": 0, "Líder": 1, "Subchefe": 2, "Brutamontes": 3, "Lacaio": 4,
    "Montaria/Besta de Carga": 4, "Armadilha/Perigo": 4,
    "Não-combatente": 5, "Familiar/Mascote": 5, "Enxame": 4,
}


def strip_modifier(tag: str) -> str:
    m = _SUFIXO_RE.search(tag)
    return tag[: m.start()] if m else tag


def cr_to_float(cr) -> float:
    return CR_VALUE.get(str(cr), 0.0)


def cr_to_xp(cr) -> int:
    return CR_TO_XP.get(str(cr), 0)


def _parse_hp(hit_points) -> float | None:
    # tem umas raras sem HP numérico ("—" = imune a dano), essas ficam de fora do filtro
    if not hit_points or not isinstance(hit_points, list) or not hit_points[0]:
        return None
    try:
        return float(str(hit_points[0]).strip())
    except ValueError:
        return None


@lru_cache(maxsize=1)
def load_monsters() -> list[dict]:
    with open(_BANK_PATH, encoding="utf-8") as f:
        monsters = json.load(f)
    for m in monsters:
        m["_cr_value"] = cr_to_float(m.get("challenge_rating"))
        m["_xp"] = cr_to_xp(m.get("challenge_rating"))
        m["_identity_base"] = strip_modifier(m.get("identity") or "")
        m["_hp_value"] = _parse_hp(m.get("hit_points"))
    return monsters


@lru_cache(maxsize=1)
def load_tag_index() -> dict:
    """Listas canônicas por campo, na ordem de frequência (mais usado primeiro)."""
    monsters = load_monsters()
    campos_lista = [
        "size", "type_base", "roles", "biomes", "sapience",
        "niche_and_community", "identity",
    ]
    index: dict[str, list[str]] = {}
    for campo in campos_lista:
        contagem: dict[str, int] = {}
        for m in monsters:
            valores = m.get(campo) or []
            if isinstance(valores, str):
                valores = [valores]
            for v in valores:
                base = strip_modifier(v)
                contagem[base] = contagem.get(base, 0) + 1
        index[campo] = [k for k, _ in sorted(contagem.items(), key=lambda kv: -kv[1])]

    index["alignment"] = sorted({m.get("alignment") for m in monsters if m.get("alignment")})
    index["system"] = sorted({m.get("system") for m in monsters if m.get("system")})
    index["source"] = sorted({m.get("source") for m in monsters if m.get("source")})

    hp_values = [m["_hp_value"] for m in monsters if m["_hp_value"] is not None]
    index["hp_max"] = int(max(hp_values)) if hp_values else 0
    return index


def _matches_any(field_value, selected: set[str], strict: bool = False) -> bool:
    if not selected:
        # strict = campo que nasce tudo marcado no front (tamanho), vazio ali é
        # "desmarcou tudo" e tem que bater com nada, não "sem filtro"
        return not strict
    if field_value is None:
        return False
    valores = field_value if isinstance(field_value, list) else [field_value]
    bases = {strip_modifier(v) for v in valores}
    return bool(bases & selected)


def filter_monsters(
    q: str = "",
    cr_min: float = 0,
    cr_max: float = 30,
    hp_min: float | None = None,
    hp_max: float | None = None,
    size: list[str] | None = None,
    type_base: list[str] | None = None,
    biomes: list[str] | None = None,
    roles: list[str] | None = None,
    sapience: list[str] | None = None,
    niche: list[str] | None = None,
    identity: list[str] | None = None,
    system: list[str] | None = None,
    source: list[str] | None = None,
    alignment: list[str] | None = None,
    strict_size: bool = False,
    strict_alignment: bool = False,
) -> list[dict]:
    monsters = load_monsters()
    q_lower = q.strip().lower()
    size_s = set(size or [])
    type_s = set(type_base or [])
    biomes_s = set(biomes or [])
    roles_s = set(roles or [])
    sapience_s = set(sapience or [])
    niche_s = set(niche or [])
    identity_s = set(identity or [])
    system_s = set(system or [])
    source_s = set(source or [])
    alignment_s = set(alignment or [])

    resultado = []
    for m in monsters:
        if q_lower and q_lower not in m["name"].lower():
            continue
        if not (cr_min <= m["_cr_value"] <= cr_max):
            continue
        if m["_hp_value"] is not None:
            if hp_min is not None and m["_hp_value"] < hp_min:
                continue
            if hp_max is not None and m["_hp_value"] > hp_max:
                continue
        if not _matches_any(m.get("size"), size_s, strict=strict_size):
            continue
        if not _matches_any(m.get("type_base"), type_s):
            continue
        if not _matches_any(m.get("biomes"), biomes_s):
            continue
        if not _matches_any(m.get("roles"), roles_s):
            continue
        if not _matches_any(m.get("sapience"), sapience_s):
            continue
        if not _matches_any(m.get("niche_and_community"), niche_s):
            continue
        if not _matches_any(m.get("identity"), identity_s):
            continue
        if system_s and m.get("system") not in system_s:
            continue
        if source_s and m.get("source") not in source_s:
            continue
        # só a rota /api/monsters manda strict=True, o generator.py não usa
        if strict_alignment:
            if m.get("alignment") not in alignment_s:
                continue
        elif alignment_s and m.get("alignment") not in alignment_s:
            continue
        resultado.append(m)
    return resultado


# _cr_value já normalizado, senão "10" vem antes de "2" na ordenação
def _sort_key(campo: str):
    if campo == "cr":
        return lambda m: m["_cr_value"]
    if campo == "type_base":
        return lambda m: ((m.get("type_base") or [""])[0]).lower()
    if campo == "size":
        return lambda m: ((m.get("size") or [""])[0]).lower()
    if campo == "alignment":
        return lambda m: (m.get("alignment") or "").lower()
    return lambda m: (m.get("name") or "").lower()


def sort_monsters(monsters: list[dict], sort_by: str = "name", sort_dir: str = "asc") -> list[dict]:
    return sorted(monsters, key=_sort_key(sort_by), reverse=(sort_dir == "desc"))


def find_by_name(name: str) -> dict | None:
    for m in load_monsters():
        if m["name"] == name:
            return m
    return None
