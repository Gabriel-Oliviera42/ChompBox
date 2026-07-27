import os
import re
import json
from collections import Counter

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'biomes_normalization_log.txt')

SUFIXO_RE = re.compile(r'(\+{1,3}|-{1,3}|\*+)$')

def strip_mod(item):
    m = SUFIXO_RE.search(item)
    if m:
        return item[:m.start()], m.group(0)
    return item, ''

# fusão confirmada olhando as criaturas -- mesmo bioma, grafia/idioma/plural diferente
MAPA_BASE = {
    'Cemitério': 'Cemitério/Tumba',
    'Costas': 'Costa',
    'Savanna': 'Savana',
    'Savannah': 'Savana',
    'Savanas': 'Savana',
    'Caverna': 'Cavernas',
    'Masmorras': 'Masmorra',
    'Infernal': 'Inferno',
    'O Abismo': 'Abismo',
    'Céu': 'Nuvens/Céu',
    'Faéria': 'Faéria/Agrestia das Fadas',
    'Submundo': 'Submundo/Criminal',
    'Gelo': 'Frio',
    'Água Doce': 'Água',
    'Tempestuoso': 'Tempestade',
}

def main():
    with open(BANK, encoding='utf-8') as f:
        monsters = json.load(f)

    log_unificado = Counter()

    for m in monsters:
        biomes = m.get('biomes') or []
        nova = []
        for item in biomes:
            base, suf = strip_mod(item)
            if base in MAPA_BASE:
                destino = MAPA_BASE[base] + suf
                log_unificado[f'{item} -> {destino}'] += 1
                item = destino
            if item not in nova:
                nova.append(item)
        m['biomes'] = nova

    with open(BANK, 'w', encoding='utf-8') as f:
        json.dump(monsters, f, ensure_ascii=False, indent=2)

    with open(LOG, 'w', encoding='utf-8') as f:
        f.write('# Normalização de biomes (unificação de sinônimos de base, modificador preservado)\n\n')
        for chave, qtd in log_unificado.most_common():
            f.write(f'- {chave} ({qtd}x)\n')

    print(f'Total de substituições: {sum(log_unificado.values())}')
    print(f'Log: {LOG}')

if __name__ == '__main__':
    main()
