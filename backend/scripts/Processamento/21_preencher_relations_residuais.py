import os
import json
from collections import Counter

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'relations_residuais_log.txt')

with open(BANK, encoding='utf-8') as f:
    monsters = json.load(f)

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

log = Counter()
afetados = []
for m in monsters:
    if not m.get('relations'):
        novas = gerar_categoricas(m)
        m['relations'] = novas
        afetados.append(f"{m['name']}: {novas}")
        for item in novas:
            log[item] += 1

with open(BANK, 'w', encoding='utf-8') as f:
    json.dump(monsters, f, ensure_ascii=False, indent=2)

with open(LOG, 'w', encoding='utf-8') as f:
    f.write('# Preenchimento residual pós-correção de falsos positivos\n\n')
    f.write('\n'.join(afetados) + '\n')

vazio = sum(1 for m in monsters if not m.get('relations'))
print(f'Preenchidos: {len(afetados)}')
print(f'Ainda vazios: {vazio}')
print(f'Log: {LOG}')
