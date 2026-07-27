# 4 criaturas "Desconhecido": Lorthuun/Mev são NPC nomeado -> Humanoide, Rivibiddel/Shalfi são
# bicho de estimação (Miúdo + Irracional + Urbano) -> Besta
import os
import json

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'type_base_desconhecido_log.txt')

with open(BANK, encoding='utf-8') as f:
    monsters = json.load(f)

FIXES = {
    'Lorthuun': {'type_base': ['Humanoide'], 'sapience': ['Senciente'], 'niche_and_community': ['Solitário']},
    'Mev Flintknapper': {'type_base': ['Humanoide'], 'sapience': ['Senciente'], 'niche_and_community': ['Urbano/Doméstico']},
    'Rivibiddel': {'type_base': ['Besta']},
    'Shalfi Lewin': {'type_base': ['Besta']},
}

log = []
for m in monsters:
    if m['name'] in FIXES:
        antes = {k: m.get(k) for k in FIXES[m['name']]}
        m.update(FIXES[m['name']])
        log.append(f"{m['name']}: {antes} -> {FIXES[m['name']]}")

with open(BANK, 'w', encoding='utf-8') as f:
    json.dump(monsters, f, ensure_ascii=False, indent=2)

with open(LOG, 'w', encoding='utf-8') as f:
    f.write('\n'.join(log) + '\n')

print(f'Resolvidos: {len(log)}')
