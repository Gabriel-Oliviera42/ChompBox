# resolve na mão os 49 casos de identity e 10 de roles fora do domínio (olhando CR/type_base de cada um)
import os
import re
import json

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'identity_roles_contaminados_resolvido_log.txt')

with open(BANK, encoding='utf-8') as f:
    monsters = json.load(f)

SUFIXO_RE = re.compile(r'(\+{1,3}|-{1,3}|\*+)$')
def base(s):
    m = SUFIXO_RE.search(s)
    return s[:m.start()] if m else s

DOMINIO_IDENTITY = {
    'Lacaio', 'Chefe', 'Subchefe', 'Brutamontes', 'Não-combatente',
    'Líder', 'Enxame', 'Familiar/Mascote', 'Armadilha/Perigo',
    'Montaria/Besta de Carga',
}

# nome -> nova identity (decidido olhando CR/roles/niche de cada uma)
NOVA_IDENTITY = {
    'Sapphire Sentinel': 'Brutamontes',
    'Hrigg Roundrook': 'Lacaio',
    'Shadow-Marked Agent': 'Subchefe',
    'Sivis Scribe': 'Lacaio',
    'Horizonback Tortoise': 'Montaria/Besta de Carga',
    'Mossback Steward': 'Lacaio',
    'Flying Horror': 'Lacaio',
    'Frontline Medic': 'Lacaio',
    'Hybrid Flier': 'Lacaio',
    'Hybrid Poisoner': 'Lacaio',
    'Fox': 'Não-combatente',
    "Living Bigby's Hand": 'Armadilha/Perigo',
    'Living Blade of Disaster': 'Armadilha/Perigo',
    'Living Demiplane': 'Não-combatente',
    'Brain in Iron': 'Brutamontes',
    'Loading Rig': 'Não-combatente',
    'Hunter Shark': 'Lacaio',
    'Killer Whale': 'Lacaio',
    'Mammoth': 'Montaria/Besta de Carga',
    'Deinonychus': 'Lacaio',
    'Ogre Bolt Launcher': 'Lacaio',
    "Mind's Eye Matter Smith": 'Lacaio',
    'Dybbuk': 'Lacaio',
    'Shadow Dancer': 'Subchefe',
    'Yantha Coaxrock': 'Lacaio',
    'Construct (Shield Guardian)': 'Brutamontes',
    'Shoal Serpent': 'Lacaio',
    'Guardian of Gorm': 'Lacaio',
    'Half-Green Dragon Assassin': 'Subchefe',
    'Clockwork Mule': 'Montaria/Besta de Carga',
    'Elister': 'Lacaio',
    'Spiked Tomb Guardian': 'Brutamontes',
    'Ophelia': 'Lacaio',
    'Parvaz': 'Lacaio',
    'Witchlight Hand (Medium)': 'Lacaio',
    'Witchlight Hand (Small)': 'Lacaio',
    'Mechanical Bird': 'Armadilha/Perigo',
    'Keresta Delvingstone': 'Lacaio',
    'Corrupted Rat': 'Enxame',
    'Clay Golem': 'Brutamontes',
    'Flying Snake': 'Lacaio',
    'Knight': 'Subchefe',
    'Warhorse Skeleton': 'Montaria/Besta de Carga',
    'Giant Hyena': 'Lacaio',
    'Giant Lizard': 'Montaria/Besta de Carga',
    'Giant Octopus': 'Lacaio',
    'Wolf': 'Lacaio',
}

log_identity = []
for m in monsters:
    ident = m.get('identity') or ''
    if base(ident) in DOMINIO_IDENTITY:
        continue
    nova = NOVA_IDENTITY.get(m['name'])
    if nova:
        log_identity.append(f"{m['name']}: '{ident}' -> '{nova}'")
        m['identity'] = nova

# roles: nome -> (remover_estes_da_lista, adicionar_estes)
ROLES_FIX = {
    'Asmodeus': (['Chefe*'], ['Líder']),
    'Avatar of Baalzebul': (['Chefe*'], ['Líder']),
    'Planar Incarnate': (['Chefe+'], ['Líder']),
    'Lorry Wanwillow': (['Simbionte+'], ['Utilitário']),
    'Vulture': (['Simbionte-'], []),
    'Goblin Commoner': (['Social/Matilha+'], []),
    'X01': (['Construto'], ['Utilitário']),
    'Elise': (['Construto+'], []),
    'Halaster Horror': (['Horror'], []),
    'Halaster Puppet': (['Construto'], []),
}

log_roles = []
for m in monsters:
    if m['name'] not in ROLES_FIX:
        continue
    remover, adicionar = ROLES_FIX[m['name']]
    antes = list(m.get('roles') or [])
    nova = [r for r in antes if r not in remover]
    for item in adicionar:
        if item not in nova:
            nova.append(item)
    if nova != antes:
        log_roles.append(f"{m['name']}: {antes} -> {nova}")
        m['roles'] = nova

with open(BANK, 'w', encoding='utf-8') as f:
    json.dump(monsters, f, ensure_ascii=False, indent=2)

with open(LOG, 'w', encoding='utf-8') as f:
    f.write('# Resolução individual de identity e roles contaminados\n\n')
    f.write(f'## identity ({len(log_identity)})\n')
    f.write('\n'.join(log_identity) + '\n\n')
    f.write(f'## roles ({len(log_roles)})\n')
    f.write('\n'.join(log_roles) + '\n')

print(f'identity resolvidos: {len(log_identity)}')
print(f'roles resolvidos: {len(log_roles)}')
print(f'Log: {LOG}')
