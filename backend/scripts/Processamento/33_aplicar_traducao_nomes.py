# aplica o mapa do script 32 de vez: troca name e reescreve as referências em relations
# (senão os links clicáveis do modal, que buscam por nome exato, quebrariam)
import json
import os
import re

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
MAP = os.path.join(dir_script, '..', '..', 'data', 'name_translation_map_full.json')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'aplicar_traducao_nomes_log.txt')

REL_RE = re.compile(r'^(\^|!|v|<>)\s+(.+)$')


def main():
    with open(BANK, encoding='utf-8') as f:
        monsters = json.load(f)
    with open(MAP, encoding='utf-8') as f:
        name_map = json.load(f)

    nomes_trocados = 0
    relations_trocadas = 0
    relations_nao_encontradas = set()

    for m in monsters:
        old_name = m['name']
        new_name = name_map.get(old_name, old_name)
        if new_name != old_name:
            nomes_trocados += 1
        m['name'] = new_name

    for m in monsters:
        rels = m.get('relations') or []
        novas = []
        for r in rels:
            match = REL_RE.match(r)
            if not match:
                novas.append(r)
                continue
            sign, texto = match.groups()
            if texto in name_map and name_map[texto] != texto:
                novas.append(f'{sign} {name_map[texto]}')
                relations_trocadas += 1
            else:
                novas.append(r)
        m['relations'] = novas

    with open(BANK, 'w', encoding='utf-8') as f:
        json.dump(monsters, f, ensure_ascii=False, indent=2)

    with open(LOG, 'w', encoding='utf-8') as f:
        f.write('# Aplicação da tradução de nomes em monsters_bank.json\n\n')
        f.write(f'Total de criaturas: {len(monsters)}\n')
        f.write(f'Nomes trocados: {nomes_trocados}\n')
        f.write(f'Referências em relations trocadas: {relations_trocadas}\n')

    print('Criaturas:', len(monsters))
    print('Nomes trocados:', nomes_trocados)
    print('Relations trocadas:', relations_trocadas)


if __name__ == '__main__':
    main()
