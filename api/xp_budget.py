"""Orçamento de XP por personagem (regras 2024, Low/Moderate/High).

Os níveis 1/5/10/11/17/20 são confirmados, o resto é interpolado -- não
achei a tabela oficial completa em lugar nenhum.
"""

_ANCHORS_LOW = {1: 50, 10: 1600, 20: 6400}
_ANCHORS_MODERATE = {1: 75, 10: 2300, 20: 13200}
_ANCHORS_HIGH = {1: 100, 5: 1100, 10: 3100, 11: 4100, 17: 11700, 20: 22000}


def _interpolate(anchors: dict[int, int], level: int) -> int:
    niveis = sorted(anchors)
    if level <= niveis[0]:
        return anchors[niveis[0]]
    if level >= niveis[-1]:
        return anchors[niveis[-1]]
    for a, b in zip(niveis, niveis[1:]):
        if a <= level <= b:
            frac = (level - a) / (b - a)
            return round(anchors[a] + frac * (anchors[b] - anchors[a]))
    return anchors[niveis[-1]]


def xp_per_character(level: int) -> dict:
    level = max(1, min(20, level))
    return {
        "low": _interpolate(_ANCHORS_LOW, level),
        "moderate": _interpolate(_ANCHORS_MODERATE, level),
        "high": _interpolate(_ANCHORS_HIGH, level),
    }


def party_budget(levels: list[int]) -> dict:
    """Soma o limiar por personagem pra cada dificuldade."""
    low = moderate = high = 0
    for lvl in levels:
        por_personagem = xp_per_character(lvl)
        low += por_personagem["low"]
        moderate += por_personagem["moderate"]
        high += por_personagem["high"]
    # trivial não é oficial, é metade do low -- só pra dar um alvo pro gerador
    return {"trivial": round(low * 0.5), "low": low, "moderate": moderate, "high": high}


# caseiro, não é regra oficial
ITEM_QUALITY_MULT = {"escassos": 0.85, "padrao": 1.0, "abundantes": 1.15}


def scale_budget(budget: dict, item_quality: str) -> dict:
    mult = ITEM_QUALITY_MULT.get(item_quality, 1.0)
    return {k: round(v * mult) for k, v in budget.items()}


def difficulty_for_xp(total_xp: int, budget: dict) -> str:
    if total_xp <= 0:
        return "none"
    if total_xp < budget["low"]:
        return "trivial"
    if total_xp < budget["moderate"]:
        return "low"
    if total_xp < budget["high"]:
        return "moderate"
    return "high"
