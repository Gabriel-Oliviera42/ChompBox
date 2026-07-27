# olhei toda categoria de niche_and_community com 1-3 usos junto das criaturas -- maioria é
# flavor legítimo, mas achei 7 problemas reais (contaminação de campo, grafia inconsistente, sinônimo)
import os
import json

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'niche_revisao_log.txt')

with open(BANK, encoding='utf-8') as f:
    monsters = json.load(f)

log = []

def substituir(nome, de, para):
    for m in monsters:
        if m['name'] != nome:
            continue
        niche = m.get('niche_and_community') or []
        if de in niche:
            nova = [para if x == de else x for x in niche]
            log.append(f"{nome}: {niche} -> {nova}")
            m['niche_and_community'] = nova

def remover(nome, valor):
    for m in monsters:
        if m['name'] != nome:
            continue
        niche = m.get('niche_and_community') or []
        if valor in niche:
            nova = [x for x in niche if x != valor]
            log.append(f"{nome}: {niche} -> {nova}")
            m['niche_and_community'] = nova

# "Elemental" aqui só duplica type_base, não descreve nicho nenhum
remover('Fire Elemental', 'Elemental')

# padroniza "serve vampiro" no formato de "Servos de Imix"
substituir('Vampire Spawn', 'Servos++', 'Servos de Vampiros++')
# tem duas criaturas "Vampire Spawn", a 2ª usa outro texto
for m in monsters:
    if m['name'] == 'Vampire Spawn' and 'Serviço para Vampiros' in (m.get('niche_and_community') or []):
        antes = list(m['niche_and_community'])
        m['niche_and_community'] = ['Servos de Vampiros' if x == 'Serviço para Vampiros' else x for x in antes]
        log.append(f"Vampire Spawn: {antes} -> {m['niche_and_community']}")
substituir('Vampire Familiar', 'Serviço para Vampiros', 'Servos de Vampiros')

# Inventor/Artífice são o mesmo conceito, termo canônico é Artífice
substituir('Kobold Inventor', 'Inventor', 'Artífice')

# inconsistente com as ~15 outras criaturas chamadas de Cultista
substituir('Aberrant Cultist', 'Culto', 'Cultista')

# sinônimos, unifica no mais usado
substituir('Drake Companion', 'Companheiro', 'Acompanhante')

# alinha com o termo composto já usado em identity/roles
substituir('Otherworldly Steed', 'Montaria', 'Montaria/Besta de Carga')

with open(BANK, 'w', encoding='utf-8') as f:
    json.dump(monsters, f, ensure_ascii=False, indent=2)

with open(LOG, 'w', encoding='utf-8') as f:
    f.write('# Revisão niche_and_community\n\n')
    f.write('\n'.join(log) + '\n')

print(f'Ajustes: {len(log)}')
for line in log:
    print(' ', line)
