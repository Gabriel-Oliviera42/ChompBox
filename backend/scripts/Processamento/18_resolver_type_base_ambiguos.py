import os
import json

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'type_base_ambiguos_log.txt')

# Insetoide (12 casos) são bichos/enxames gigantes mundanos -- tipo oficial 5e é Besta
INSETOIDE_PARA_BESTA = 'Besta'

# Reptiliano: Elder Dinosaur é deus-dinossauro único (Ixalan) -> Monstruosidade, resto é Besta comum
REPTILIANO_ELDER_DINOSAUR = 'Monstruosidade'
REPTILIANO_PADRAO = 'Besta'

def main():
    with open(BANK, encoding='utf-8') as f:
        monsters = json.load(f)

    log = []

    for m in monsters:
        tb = m.get('type_base') or []
        if 'Insetoide' not in tb and 'Reptiliano' not in tb:
            continue

        nova = []
        for item in tb:
            if item == 'Insetoide':
                log.append(f"- {m['name']}: 'Insetoide' -> '{INSETOIDE_PARA_BESTA}'")
                item = INSETOIDE_PARA_BESTA
            elif item == 'Reptiliano':
                destino = REPTILIANO_ELDER_DINOSAUR if m['name'].startswith('Elder Dinosaur') else REPTILIANO_PADRAO
                log.append(f"- {m['name']}: 'Reptiliano' -> '{destino}'")
                item = destino
            if item not in nova:
                nova.append(item)
        m['type_base'] = nova

    with open(BANK, 'w', encoding='utf-8') as f:
        json.dump(monsters, f, ensure_ascii=False, indent=2)

    with open(LOG, 'w', encoding='utf-8') as f:
        f.write('# Resolução dos type_base ambíguos (Insetoide / Reptiliano)\n\n')
        f.write('Decisão editorial documentada aqui — verificável contra stat block\n')
        f.write('oficial depois, se quiser confirmar caso a caso.\n\n')
        f.write('\n'.join(log) + '\n')

    print(f'Alterações: {len(log)}')
    print(f'Log: {LOG}')

if __name__ == '__main__':
    main()
