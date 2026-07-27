# investiguei os 808 "Outro/Sistema Próprio" + 5 "Tormenta20" -- é tudo D&D 5e, exceto
# um bolsão real de crossover com Magic: The Gathering e outro com Stranger Things
import os
import re
import json

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'system_revisao_log.txt')

with open(BANK, encoding='utf-8') as f:
    monsters = json.load(f)

STRANGER_THINGS = {'Demogorgon (Stranger Things', '"The Demogorgon"', 'Demodog'}

MTG_SOURCES = {'PSA', 'PSI', 'PSK', 'PSX', 'SCC'}
MTG_NOME_PADRAO = re.compile(
    r'zendikar|ravnica|innistrad|kaladesh|ixalan|theros|amonkhet|eldraine|kamigawa|'
    r'strixhaven|dominaria|kavu|simic|boros|golgari|azorius|dimir|gruul|izzet|orzhov|'
    r'rakdos|selesnya|eldrazi|phyrexian|planeswalker|ulamog|emrakul|kozilek',
    re.IGNORECASE)

log = {'stranger_things': [], 'magic': [], 'tormenta_para_dnd': [], 'outro_para_dnd': 0}

for m in monsters:
    nome = m['name']
    if nome in STRANGER_THINGS:
        m['system'] = 'Stranger Things'
        if nome == 'Demogorgon (Stranger Things':
            m['name'] = 'Demogorgon (Stranger Things)'
        elif nome == '"The Demogorgon"':
            m['name'] = 'The Demogorgon'
        log['stranger_things'].append(f'{nome} -> {m["name"]}')
        continue
    if m.get('source') in MTG_SOURCES or MTG_NOME_PADRAO.search(nome):
        m['system'] = 'Magic: The Gathering'
        log['magic'].append(nome)
        continue
    if m.get('system') == 'Tormenta20':
        m['system'] = 'D&D 5e'
        log['tormenta_para_dnd'].append(nome)
        continue
    if m.get('system') == 'Outro/Sistema Próprio':
        m['system'] = 'D&D 5e'
        log['outro_para_dnd'] += 1

with open(BANK, 'w', encoding='utf-8') as f:
    json.dump(monsters, f, ensure_ascii=False, indent=2)

with open(LOG, 'w', encoding='utf-8') as f:
    f.write('# Revisão do campo system\n\n')
    f.write(f'## Stranger Things ({len(log["stranger_things"])})\n')
    f.write('\n'.join(log['stranger_things']) + '\n\n')
    f.write(f'## Magic: The Gathering ({len(log["magic"])})\n')
    f.write('\n'.join(log['magic']) + '\n\n')
    f.write(f'## Tormenta20 -> D&D 5e ({len(log["tormenta_para_dnd"])})\n')
    f.write('\n'.join(log['tormenta_para_dnd']) + '\n\n')
    f.write(f"## Outro/Sistema Próprio -> D&D 5e ({log['outro_para_dnd']})\n")

print('Stranger Things:', len(log['stranger_things']))
print('Magic: The Gathering:', len(log['magic']))
print('Tormenta20 -> D&D 5e:', len(log['tormenta_para_dnd']))
print("Outro/Sistema Próprio -> D&D 5e:", log['outro_para_dnd'])
