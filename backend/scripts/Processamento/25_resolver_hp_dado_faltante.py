# 20 criaturas já tinham HP real, só faltava a fórmula de dado -- diferente do script 22
# (que gera o HP do zero), aqui construo a fórmula pra bater exatamente com o número que já existe
import os
import re
import json

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'hp_dado_faltante_log.txt')

with open(BANK, encoding='utf-8') as f:
    monsters = json.load(f)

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

def cr_num(m):
    cr = str(m.get('challenge_rating', '0'))
    mapa = {'1/8': 0.125, '1/4': 0.25, '1/2': 0.5}
    try:
        return mapa.get(cr, float(cr))
    except ValueError:
        return 0

def gerar_formula(hp_alvo, tamanho, crn):
    die = DIE_POR_TAMANHO.get(tamanho, 8)
    avg_die = (die + 1) / 2
    mpd = mod_por_dado(crn)
    n = max(1, round(hp_alvo / (avg_die + mpd)))
    mod_total = hp_alvo - round(n * avg_die)
    if mod_total > 0:
        formula = f'({n}d{die} + {mod_total})'
    elif mod_total < 0:
        formula = f'({n}d{die} - {abs(mod_total)})'
    else:
        formula = f'({n}d{die})'
    return formula

log = []
resolvidos = 0
for m in monsters:
    hp = m.get('hit_points')
    if isinstance(hp, list) and len(hp) == 2 and str(hp[0]).isdigit() and hp[1] == 'Desconhecido':
        hp_alvo = int(hp[0])
        tamanho = (m.get('size') or ['Médio'])[0]
        crn = cr_num(m)
        formula = gerar_formula(hp_alvo, tamanho, crn)
        m['hit_points'] = [hp[0], formula]
        log.append(f"{m['name']}: CR={m.get('challenge_rating')} size={tamanho} hp={hp_alvo} -> {formula}")
        resolvidos += 1

with open(BANK, 'w', encoding='utf-8') as f:
    json.dump(monsters, f, ensure_ascii=False, indent=2)

with open(LOG, 'w', encoding='utf-8') as f:
    f.write('# Fórmula de dado gerada pra HP já conhecido\n\n')
    f.write('\n'.join(log) + '\n')

print(f'Resolvidos: {resolvidos}')
print(f'Log: {LOG}')
