# "Morto-vivo" foi fundido em roles no script 13, mas é type_base, não papel tático -- passou despercebido até agora
import os
import json

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'roles_morto_vivo_residual_log.txt')

with open(BANK, encoding='utf-8') as f:
    monsters = json.load(f)

REMOVER_SIMPLES = {'Frostmourn', 'Yalaga Maladwyn', 'Ogre Zombie'}
SUBSTITUIR = {
    'Skeletal Bloodfin': 'Escaramuçador',
    'Icewind Kobold Zombie': 'Enxame',
}

log = []
for m in monsters:
    nome = m['name']
    roles = m.get('roles') or []
    if nome in REMOVER_SIMPLES:
        nova = [r for r in roles if not r.startswith('Morto-vivo')]
        if nova != roles:
            log.append(f"{nome}: {roles} -> {nova}")
            m['roles'] = nova
    elif nome in SUBSTITUIR:
        nova = [SUBSTITUIR[nome] if r.startswith('Morto-vivo') else r for r in roles]
        if nova != roles:
            log.append(f"{nome}: {roles} -> {nova}")
            m['roles'] = nova

with open(BANK, 'w', encoding='utf-8') as f:
    json.dump(monsters, f, ensure_ascii=False, indent=2)

with open(LOG, 'w', encoding='utf-8') as f:
    f.write('# Limpeza residual de "Morto-vivo" em roles\n\n')
    f.write('\n'.join(log) + '\n')

print(f'Corrigidos: {len(log)}')
