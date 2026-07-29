"""Gerador automático de encontro. Usa `identity` pra escolher os monstros
certos por template e o orçamento de XP da dificuldade pra decidir quantos
CRs cabem.

"Chefe com lacaios" escolhe um chefe e depois prioriza lacaios com relação
de verdade via `relations` (ex.: Dragão Vermelho puxa Kobolds) -- sem
relação documentada, cai pro sorteio normal."""
from __future__ import annotations
import random
import re

from data import filter_monsters, strip_modifier

TEMPLATE_TIERS = {
    "boss": ["Chefe", "Líder"],
    "boss_with_minions": ["Chefe", "Líder", "Subchefe", "Lacaio", "Enxame"],
    "duo": ["Subchefe", "Brutamontes"],
    "trio": ["Subchefe", "Brutamontes", "Lacaio"],
    "horde": ["Enxame", "Lacaio"],
    "attrition": ["Lacaio", "Enxame"],
    "flee": ["Lacaio", "Subchefe"],
}

TEMPLATE_COUNTS = {
    "boss": (1, 1),
    "boss_with_minions": (3, 6),
    "duo": (2, 2),
    "trio": (3, 3),
    "horde": (6, 12),
    "attrition": (8, 16),
    "flee": (1, 2),
}

# atrito gasta mais XP que o pedido, fuga é mais leve de propósito
TEMPLATE_XP_MULT = {
    "attrition": 1.3,
    "flee": 0.6,
}

# fuga prefere papéis de bater-e-correr, se não achar usa a camada toda
TEMPLATE_ROLE_PREFERENCE = {
    "flee": {"Explorador", "Emboscador", "Predador"},
}

# categorias de relations -> type_base, sinal mais fraco de afinidade
_TYPE_BASE_CATEGORIES = {
    "Morto-vivo": {"mortos-vivos", "outros mortos-vivos", "criaturas não mortas", "criaturas nao mortas"},
    "Celestial": {"anjos", "criaturas celestiais", "celestiais", "outros celestiais", "seres celestiais",
                  "aliados celestiais", "deuses celestiais", "protetores da luz", "guardiões da luz"},
    "Corruptor": {"demônios", "demonios", "outros demônios", "outros demonios", "fiends", "outros fiends",
                  "corruptores", "outros diabos", "criaturas do abismo", "criaturas infernais",
                  "criaturas do inferno", "infernais"},
    "Elemental": {"elementais", "criaturas elementais", "criaturas elementares", "seres elementais",
                  "outros elementais"},
    "Fada": {"fadas", "outros fey"},
    "Dragão": {"dragões", "dragoes", "outros dragões", "outros dragoes", "dragões metálicos",
               "dragões antigos", "criaturas dracônicas"},
    "Gigante": {"gigantes", "outros gigantes"},
    "Construto": {"construtos", "outros construtos"},
    "Aberração": {"aberrações", "aberracoes", "outros aberrações", "criaturas aberrantes"},
    "Planta": {"plantas"},
    "Lodo": {"outros lodos"},
}

_REL_RE = re.compile(r"^(\^|!|v|<>)\s+(.+)$")


def _extract_signed(creature: dict, sign: str) -> list[str]:
    out = []
    for r in creature.get("relations") or []:
        m = _REL_RE.match(r)
        if m and m.group(1) == sign:
            out.append(m.group(2))
    return out


def _relation_keywords(text: str) -> set[str]:
    # palavras >3 letras, com e sem plural, pra casar "Kobolds" com "Kobold Warrior"
    t = text.strip().lower()
    for prefix in ("outros ", "outras "):
        if t.startswith(prefix):
            t = t[len(prefix):]
            break
    words = {w for w in re.split(r"[\s/]+", t) if len(w) > 3}
    variants = set(words)
    for w in words:
        if w.endswith("s"):
            variants.add(w[:-1])
    return variants


def _relation_type_base(text: str) -> str | None:
    t = text.strip().lower()
    for tb, keywords in _TYPE_BASE_CATEGORIES.items():
        if t in keywords:
            return tb
    return None


def _affinity_score(boss: dict, candidate: dict) -> int:
    # 3 = nome bate, 2 = palavra-chave bate, 1 = mesma type_base; soma as duas direções
    score = 0
    boss_name_l = boss["name"].lower()
    cand_name_l = candidate["name"].lower()
    cand_type = (candidate.get("type_base") or [None])[0]
    boss_type = (boss.get("type_base") or [None])[0]

    for target in _extract_signed(boss, "v"):
        if target == candidate["name"]:
            score += 3
            continue
        if any(w in cand_name_l for w in _relation_keywords(target)):
            score += 2
            continue
        tb = _relation_type_base(target)
        if tb and tb == cand_type:
            score += 1

    for target in _extract_signed(candidate, "^"):
        if target == boss["name"]:
            score += 3
            continue
        if any(w in boss_name_l for w in _relation_keywords(target)):
            score += 2
            continue
        tb = _relation_type_base(target)
        if tb and tb == boss_type:
            score += 1

    return score


def _fill_once(pool: list[dict], target_xp: float, min_n: int, max_n: int,
                escolhidos: list[dict], xp_acumulado: float) -> tuple[list[dict], float]:
    escolhidos = list(escolhidos)
    for m in pool:
        if len(escolhidos) >= max_n:
            break
        if xp_acumulado + m["_xp"] > target_xp * 1.15 and len(escolhidos) >= min_n:
            continue
        escolhidos.append(m)
        xp_acumulado += m["_xp"]
        if xp_acumulado >= target_xp and len(escolhidos) >= min_n:
            break
    return escolhidos, xp_acumulado


def _best_of(pool_factory, target_xp: float, min_n: int, max_n: int,
             escolhidos: list[dict] | None = None, xp_acumulado: float = 0,
             tentativas: int = 40) -> list[dict]:
    """Roda várias tentativas (`pool_factory()` embaralha de novo a cada
    uma) e escolhe entre as melhores -- em vez de ficar sempre com "a
    tentativa mais parecida com o alvo" (o que convergia sempre pra
    mesma criatura/combinação E, pior, "parecida" inclui parecida por
    BAIXO, e como a dificuldade é um corte de limiar (`< threshold`),
    ficar 1 XP abaixo do alvo já derruba pra dificuldade de menos --
    "moderada" saía "trivial" com frequência).

    Por isso: quem bateu o mínimo de criaturas E chegou a pelo menos o
    alvo de XP sempre vence quem ficou abaixo, não importa a distância --
    sorteia entre a metade mais próxima desses pra variar sem exagerar no
    excesso. Só aceita ficar abaixo do alvo se em `tentativas` tentativas
    NENHUMA conseguiu chegar lá (banco/filtro fraco demais pro orçamento
    pedido) -- nesse caso fica com o mais próximo por baixo mesmo, e quem
    chama decide se avisa o usuário comparando a dificuldade batida com a
    pedida."""
    base_escolhidos = list(escolhidos or [])
    bateu_alvo = []      # min_n ok e xp >= target
    abaixo_do_alvo = []  # min_n ok mas xp < target
    abaixo_do_minimo = []  # nem o min_n bateu

    for _ in range(tentativas):
        tentativa, xp_tentativa = _fill_once(pool_factory(), target_xp, min_n, max_n, base_escolhidos, xp_acumulado)
        if len(tentativa) < min_n:
            abaixo_do_minimo.append((tentativa, xp_tentativa))
        elif xp_tentativa >= target_xp:
            bateu_alvo.append((tentativa, xp_tentativa))
        else:
            abaixo_do_alvo.append((tentativa, xp_tentativa))

    if bateu_alvo:
        bateu_alvo.sort(key=lambda t: t[1])
        metade_mais_perto = bateu_alvo[: max(1, len(bateu_alvo) // 2)]
        return random.choice(metade_mais_perto)[0]
    if abaixo_do_alvo:
        return max(abaixo_do_alvo, key=lambda t: t[1])[0]
    if abaixo_do_minimo:
        return max(abaixo_do_minimo, key=lambda t: len(t[0]))[0]
    return base_escolhidos


def _pick_boss_with_minions(filtros: dict, target_xp: float) -> list[dict]:
    boss_filtros = dict(filtros)
    boss_filtros["identity"] = ["Chefe", "Líder"]
    boss_candidates = filter_monsters(**boss_filtros)
    if not boss_candidates:
        boss_filtros.pop("identity", None)
        boss_candidates = filter_monsters(**boss_filtros)
    if not boss_candidates:
        return []

    # chefe ocupa ~60% do orçamento -- sorteia entre os candidatos mais
    # próximos disso (não sempre o mais próximo) pra variar entre gerações
    proximos = sorted(boss_candidates, key=lambda m: abs(m["_xp"] - target_xp * 0.6))[:5]
    boss = random.choice(proximos)

    minion_filtros = dict(filtros)
    minion_filtros["identity"] = ["Lacaio", "Enxame", "Subchefe"]
    minion_candidates = [m for m in filter_monsters(**minion_filtros) if m["name"] != boss["name"]]

    min_n, max_n = TEMPLATE_COUNTS["boss_with_minions"]
    if minion_candidates:
        scored = [(m, _affinity_score(boss, m)) for m in minion_candidates]
        related = [m for m, s in scored if s > 0]
        unrelated = [m for m, s in scored if s == 0]

        def pool_factory():
            # relacionados sempre embaralhados na frente dos não-relacionados
            return random.sample(related, len(related)) + random.sample(unrelated, len(unrelated))
    else:
        def pool_factory():
            return []

    return _best_of(pool_factory, target_xp, min_n, max_n, escolhidos=[boss], xp_acumulado=boss["_xp"])


def _pick_generic(filtros: dict, target_xp: float, template: str) -> list[dict]:
    tiers = TEMPLATE_TIERS.get(template, list(TEMPLATE_TIERS["boss_with_minions"]))
    min_n, max_n = TEMPLATE_COUNTS.get(template, (1, 4))
    xp_mult = TEMPLATE_XP_MULT.get(template, 1.0)
    role_pref = TEMPLATE_ROLE_PREFERENCE.get(template)

    base_filtros = dict(filtros)
    base_filtros["identity"] = tiers
    candidatos = filter_monsters(**base_filtros)

    if role_pref and candidatos:
        preferidos = [m for m in candidatos
                      if any(strip_modifier(r) in role_pref for r in (m.get("roles") or []))]
        if preferidos:
            candidatos = preferidos

    if not candidatos:
        base_filtros.pop("identity", None)
        candidatos = filter_monsters(**base_filtros)
    if not candidatos:
        return []

    escolhidos = _best_of(lambda: random.sample(candidatos, len(candidatos)), target_xp * xp_mult, min_n, max_n)
    if not escolhidos:
        escolhidos = [min(candidatos, key=lambda m: m["_xp"])]
    return escolhidos


def generate_encounter(
    target_xp: int,
    template: str = "random",
    filtros: dict | None = None,
) -> dict:
    """Devolve não só as criaturas, mas também qual template acabou
    sendo usado (importante quando o pedido foi "random") e qual foi o
    alvo de XP DE VERDADE perseguido -- atrito/fuga mexem no alvo de
    propósito (`TEMPLATE_XP_MULT`), então quem chama não pode comparar o
    resultado contra a dificuldade pedida crua, senão "fuga" sempre
    parece ter "falhado" em bater "moderada" quando na verdade nem
    tentou isso, mirou 60% por design."""
    filtros = dict(filtros or {})
    if template == "random":
        template = random.choice(list(TEMPLATE_TIERS))

    if template == "boss_with_minions":
        escolhidos = _pick_boss_with_minions(filtros, target_xp)
        alvo_efetivo = target_xp
    else:
        escolhidos = _pick_generic(filtros, target_xp, template)
        alvo_efetivo = target_xp * TEMPLATE_XP_MULT.get(template, 1.0)

    return {"monsters": escolhidos, "template": template, "target_xp": alvo_efetivo}
