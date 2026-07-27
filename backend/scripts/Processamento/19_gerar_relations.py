# Gera relations pra todo mundo. Sinais em backend/data/relations_legend.md:
# ! inimigo | v domina | ^ serve | <> neutro
# Regra 1: "X of <Nome>" nomeado (14 casos reais, checados um a um). Regra 2: grupinhos
# desenhados juntos (prefixo em comum) viram hierarquia ou família <>. Regra 3: fallback
# categórico por type_base/alignment/sapience pra quem sobrar sem relation nenhuma.
import os
import re
import json
from collections import defaultdict, Counter

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'relations_generation_log.txt')

with open(BANK, encoding='utf-8') as f:
    monsters = json.load(f)

por_nome = {m['name']: m for m in monsters}
nomes_lower = {m['name'].lower(): m['name'] for m in monsters}

def add_relation(monstro, item):
    rel = monstro.setdefault('relations', [])
    if item not in rel:
        rel.append(item)

log_regra1 = []
log_regra2 = []
log_regra3 = Counter()

# =========================================================================
# REGRA 1: "X of <Nome>" -> serve o alvo
# =========================================================================
EXCLUDER_PREFIXOS = ('swarm of',)
EXCECOES_MANUAIS = {'silverquill professor of shadow'}

for m in monsters:
    match = re.match(r'^(.+?)\s+of\s+(the\s+)?(.+)$', m['name'], re.IGNORECASE)
    if not match:
        continue
    nome_lower = m['name'].lower()
    if nome_lower in EXCECOES_MANUAIS or nome_lower.startswith(EXCLUDER_PREFIXOS):
        continue
    alvo_texto = match.group(3).strip()
    alvo_nome = nomes_lower.get(alvo_texto.lower())
    if alvo_nome and alvo_nome != m['name']:
        add_relation(m, f'^ {alvo_nome}')
        add_relation(por_nome[alvo_nome], f'v {m["name"]}')
        log_regra1.append(f"{m['name']} (^ {alvo_nome})  <->  {alvo_nome} (v {m['name']})")

# =========================================================================
# REGRA 2: pequenos conjuntos desenhados juntos (prefixo de 2 palavras)
# =========================================================================
TIER = {
    'Chefe': 0, 'Líder': 1, 'Subchefe': 2, 'Brutamontes': 3, 'Lacaio': 4,
    'Não-combatente': 5, 'Familiar/Mascote': 5, 'Enxame': 5,
    'Armadilha/Perigo': 5, 'Montaria/Besta de Carga': 5,
}

def tier_de(monstro):
    ident = (monstro.get('identity') or '').rstrip('+-*')
    return TIER.get(ident, 6)

def cr_num(monstro):
    cr = str(monstro.get('challenge_rating', '0'))
    mapa = {'1/8': 0.125, '1/4': 0.25, '1/2': 0.5}
    try:
        return mapa.get(cr, float(cr))
    except ValueError:
        return 0

def nome_base(nome):
    return re.sub(r'\s*\(.*?\)\s*$', '', nome)

grupos = defaultdict(list)
for m in monsters:
    tokens = nome_base(m['name']).split()
    if len(tokens) >= 2:
        grupos[' '.join(tokens[:2])].append(m)

PADRAO_OF_THE = re.compile(r'^\S+\s+\S+\s+(of|the)\b', re.IGNORECASE)

for chave, membros in grupos.items():
    membros_unicos = list({m['name']: m for m in membros}.values())
    if not (2 <= len(membros_unicos) <= 10):
        continue
    # "X of Y"/"X the Y" -> normalmente variação temática, não hierarquia real
    if any(PADRAO_OF_THE.match(m['name']) for m in membros_unicos):
        continue

    ordenados = sorted(membros_unicos, key=lambda m: (tier_de(m), -cr_num(m)))
    melhor_tier = tier_de(ordenados[0])
    lideres = [m for m in ordenados if tier_de(m) == melhor_tier]

    if len(lideres) == 1 and melhor_tier < 6 and len(ordenados) > 1:
        lider = lideres[0]
        for outro in ordenados[1:]:
            add_relation(lider, f'v {outro["name"]}')
            add_relation(outro, f'^ {lider["name"]}')
        log_regra2.append(f"{chave}: líder={lider['name']} | subordinados={[o['name'] for o in ordenados[1:]]}")
    else:
        # sem líder único claro -> par <> entre todos (mesma família/espécie)
        for i, a in enumerate(ordenados):
            for b in ordenados[i + 1:]:
                add_relation(a, f'<> {b["name"]}')
                add_relation(b, f'<> {a["name"]}')
        log_regra2.append(f"{chave}: sem líder claro, {len(ordenados)} membros pareados como <>")

# =========================================================================
# REGRA 3: fallback categórico pra quem ainda não tem nenhuma relation
# =========================================================================
def gerar_categoricas(m):
    tb = set(m.get('type_base') or [])
    alinhamento = (m.get('alignment') or '')
    sap = (m.get('sapience') or [''])[0].rstrip('+-*') if m.get('sapience') else ''
    niche = set(x.rstrip('+-*') for x in (m.get('niche_and_community') or []))
    mau = 'Mau' in alinhamento
    bom = 'Bom' in alinhamento

    rel = []
    if 'Morto-vivo' in tb:
        rel += ['! Vivos', '! Aventureiros']
        if bom:
            rel.append('! Criaturas Celestiais')
    if 'Celestial' in tb:
        rel += ['! Corruptores', '! Mortos-vivos']
    if 'Corruptor' in tb:
        rel += ['! Criaturas Celestiais', '! Aventureiros']
        if mau:
            rel.append('v Cultistas')
    if 'Construto' in tb:
        rel.append('^ Criadores')
    if 'Elemental' in tb:
        rel.append('<> Elementais')
    if 'Fada' in tb:
        rel.append('<> Fadas')
    if 'Aberração' in tb:
        rel.append('! Mortais')
    if 'Dragão' in tb:
        rel.append('<> Outros Dragões')
    if 'Gigante' in tb:
        rel.append('<> Outros Gigantes')
    if 'Besta' in tb and 'Predador Ápice' in niche:
        rel.append('v Presas')
    if 'Besta' in tb and not rel:
        rel.append('<> Animais')
    if sap in ('Irracional', 'Instintivo') and not tb & {'Morto-vivo', 'Construto'}:
        rel.append('! Aventureiros')

    if not rel:
        rel.append('! Aventureiros' if mau else '<> Aventureiros')
    return rel

for m in monsters:
    if not m.get('relations'):
        novas = gerar_categoricas(m)
        for item in novas:
            add_relation(m, item)
            log_regra3[item] += 1

with open(LOG, 'w', encoding='utf-8') as f:
    f.write('# Geração de relations\n\n')
    f.write(f'## Regra 1 — vínculo nomeado via padrão "X of Y" ({len(log_regra1)})\n')
    f.write('\n'.join(log_regra1) + '\n\n')
    f.write(f'## Regra 2 — conjuntos pequenos desenhados juntos ({len(log_regra2)} grupos)\n')
    f.write('\n'.join(log_regra2) + '\n\n')
    f.write('## Regra 3 — fallback categórico (contagem por categoria usada)\n')
    for cat, qtd in log_regra3.most_common():
        f.write(f'- {cat}: {qtd}\n')

with open(BANK, 'w', encoding='utf-8') as f:
    json.dump(monsters, f, ensure_ascii=False, indent=2)

vazio_final = sum(1 for m in monsters if not m.get('relations'))
print(f'Regra 1 (vínculos nomeados X-of-Y): {len(log_regra1)}')
print(f'Regra 2 (grupos pequenos processados): {len(log_regra2)}')
print(f'Regra 3 (fallback categórico aplicado a): {sum(1 for m in monsters if m.get("relations"))} criaturas tem relations agora')
print(f'Criaturas ainda sem relations: {vazio_final}')
print(f'Log: {LOG}')
