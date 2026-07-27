# Gera HP pras 203 criaturas "Desconhecido" + 4 casos especiais na mão.
# Não importei HP oficial de fora (muito bicho aqui é reskin/homebrew, nome não garante
# que é o monstro oficial) -- calibrei mediana de HP e mod/dado por CR usando os 4199
# registros que já tinham HP válido. Conferi contra Bearded Devil: bateu certinho (8d8+16).
import os
import re
import json

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'hp_desconhecido_resolvido_log.txt')

with open(BANK, encoding='utf-8') as f:
    monsters = json.load(f)

MEDIANA_HP_POR_CR = {
    0: 5, 0.125: 8, 0.25: 12, 0.5: 16, 1: 22, 2: 39, 3: 52, 4: 66, 5: 84,
    6: 94, 7: 110, 8: 123, 9: 138, 10: 147, 11: 162, 12: 169, 13: 180,
    14: 190, 15: 190, 16: 212, 17: 225, 18: 241, 19: 255, 20: 297, 21: 300,
    22: 337, 23: 346, 24: 444, 25: 420, 26: 507, 27: 533, 28: 565, 30: 676,
}

DIE_POR_TAMANHO = {
    'Miúdo': 4, 'Pequeno': 6, 'Médio': 8, 'Grande': 10, 'Enorme': 12, 'Imenso': 20,
}

def mod_por_dado(cr):
    if cr <= 2:
        return 1
    if cr <= 7:
        return 2
    if cr <= 12:
        return 3
    if cr <= 17:
        return 5
    return 7

MULT_IDENTIDADE = {
    'Chefe': 1.3, 'Líder': 1.3, 'Subchefe': 1.15, 'Brutamontes': 1.15,
    'Lacaio': 1.0, 'Não-combatente': 0.5, 'Familiar/Mascote': 0.4,
    'Enxame': 0.7, 'Armadilha/Perigo': 0.6, 'Montaria/Besta de Carga': 1.1,
}

def cr_num(m):
    cr = str(m.get('challenge_rating', '0'))
    mapa = {'1/8': 0.125, '1/4': 0.25, '1/2': 0.5}
    try:
        return mapa.get(cr, float(cr))
    except ValueError:
        return 0

def gerar_formula(m):
    crn = cr_num(m)
    alvo = MEDIANA_HP_POR_CR.get(crn)
    if alvo is None:
        # interpola linearmente entre os CR calibrados mais próximos
        chaves = sorted(MEDIANA_HP_POR_CR)
        abaixo = max([k for k in chaves if k <= crn], default=chaves[0])
        acima = min([k for k in chaves if k >= crn], default=chaves[-1])
        if abaixo == acima:
            alvo = MEDIANA_HP_POR_CR[abaixo]
        else:
            frac = (crn - abaixo) / (acima - abaixo)
            alvo = MEDIANA_HP_POR_CR[abaixo] + frac * (MEDIANA_HP_POR_CR[acima] - MEDIANA_HP_POR_CR[abaixo])

    ident = (m.get('identity') or 'Lacaio').rstrip('+-*')
    alvo *= MULT_IDENTIDADE.get(ident, 1.0)
    alvo = max(1, alvo)

    tamanho = (m.get('size') or ['Médio'])[0]
    die = DIE_POR_TAMANHO.get(tamanho, 8)
    avg_die = (die + 1) / 2
    mpd = mod_por_dado(crn)

    n = max(1, round(alvo / (avg_die + mpd)))
    mod_total = n * mpd
    hp_final = round(n * avg_die) + mod_total
    hp_final = max(1, hp_final)

    if mod_total > 0:
        formula = f'({n}d{die} + {mod_total})'
    elif mod_total < 0:
        formula = f'({n}d{die} - {abs(mod_total)})'
    else:
        formula = f'({n}d{die})'
    return str(hp_final), formula

# =========================================================================
# Casos especiais (decisão individual, não em lote)
# =========================================================================
# Steel Defender e Meeseeks ficam intocados (regra própria/escala oficial). Mechanical
# Bird não tinha regra de verdade por trás do "Especial", resolvido igual Homunculus Servant.
CASOS_INDIVIDUAIS = {
    'Mechanical Bird': ('2', '(1d4)'),
}

log = []
resolvidos = 0
for m in monsters:
    nome = m['name']
    if nome in CASOS_INDIVIDUAIS:
        m['hit_points'] = list(CASOS_INDIVIDUAIS[nome])
        log.append(f"{nome}: caso individual -> {m['hit_points']}")
        resolvidos += 1
        continue
    if m.get('hit_points') == ['Desconhecido', 'Desconhecido']:
        hp0, hp1 = gerar_formula(m)
        m['hit_points'] = [hp0, hp1]
        log.append(f"{nome}: CR={m.get('challenge_rating')} size={m.get('size')} identity={m.get('identity')} -> {[hp0, hp1]}")
        resolvidos += 1

with open(BANK, 'w', encoding='utf-8') as f:
    json.dump(monsters, f, ensure_ascii=False, indent=2)

with open(LOG, 'w', encoding='utf-8') as f:
    f.write('# HP resolvido (calibrado nos dados reais do próprio banco)\n\n')
    f.write(f'Total resolvido: {resolvidos}\n\n')
    f.write('\n'.join(log) + '\n')

print(f'Resolvidos: {resolvidos}')
print(f'Log: {LOG}')
