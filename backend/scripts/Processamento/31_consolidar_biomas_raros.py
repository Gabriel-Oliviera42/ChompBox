# consolida biomas com menos de ~25 criaturas (pedido do usuário: todo valor tem que ser filtro
# útil de verdade). 43 dos 71 valores de biomes estavam abaixo disso, fundidos por proximidade temática
import json
import os
import re
from collections import Counter

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'biomas_consolidacao_log.txt')

SUFIXO_RE = re.compile(r'(\+{1,3}|-{1,3}|\*+)$')


def strip_mod(tag: str) -> str:
    m = SUFIXO_RE.search(tag)
    return tag[:m.start()] if m else tag


def suffix_of(tag: str) -> str:
    m = SUFIXO_RE.search(tag)
    return tag[m.start():] if m else ''


# base_antiga -> base_nova, cada fusão por proximidade temática real, não só pra bater número
MERGES = {
    'Charco': 'Pântano',
    'Plano Elemental do Fogo': 'Plano Elemental',
    'Plano Elemental da Terra': 'Plano Elemental',
    'Plano Elemental da Água': 'Plano Elemental',
    'Plano Elemental do Ar': 'Plano Elemental',
    'Plano Elemental da Luz': 'Plano Elemental',
    'Navio/Náutico': 'Mar Profundo',
    'Água': 'Subaquático',
    'Rios': 'Subaquático',
    'Lagos': 'Subaquático',
    'Recife de Coral': 'Subaquático',
    'Espaço/Espaço Selvagem': 'Outros Planos',
    'Plano Astral': 'Outros Planos',
    'Anomalia Planar': 'Outros Planos',
    'Faéria/Agrestia das Fadas': 'Outros Planos',
    'Horror Cósmico': 'Outros Planos',
    'Conto de Fadas': 'Outros Planos',
    'Submundo/Criminal': 'Urbano',
    'Frio': 'Ártico',
    'Tundra': 'Ártico',
    'Tecnológico': 'Urbano',
    'Floresta de Cogumelos': 'Subterrâneo',
    'Fazenda': 'Planície',
    'Rural': 'Planície',
    'Campo': 'Planície',
    'Horror Gótico': 'Cemitério/Tumba',
    'Pendor das Sombras': 'Cemitério/Tumba',
    'Mundano/Natural': 'Qualquer',
    'Arena': 'Urbano',
    'Escola': 'Urbano',
    'Tempestade': 'Nuvens/Céu',
    'Biblioteca': 'Urbano',
    'Ilhas Flutuantes': 'Nuvens/Céu',
    'Suburbano': 'Urbano',
    'Familiar': 'Urbano',
    'Celestial': 'Terras Exteriores',
    'Construído': 'Urbano',
    'Monte Celestia': 'Terras Exteriores',
    'Hades': 'Terras Exteriores',
    'Labirinto': 'Masmorra',
    'Campo de Batalha': 'Terras Ermas',
    'Jardins': 'Urbano',
    'Elísio': 'Terras Exteriores',
}


def main():
    with open(BANK, encoding='utf-8') as f:
        monsters = json.load(f)

    antes = Counter()
    depois = Counter()
    trocas = 0

    for m in monsters:
        biomas = m.get('biomes') or []
        novos = []
        vistos = set()
        for tag in biomas:
            base = strip_mod(tag)
            suf = suffix_of(tag)
            antes[base] += 1
            nova_base = MERGES.get(base, base)
            if nova_base != base:
                trocas += 1
            novo_tag = nova_base + suf
            depois[nova_base] += 1
            # fusão pode gerar duplicata (ex. "Subaquático" + "Água" viram o mesmo) -- mantém só a 1ª
            if nova_base in vistos:
                continue
            vistos.add(nova_base)
            novos.append(novo_tag)
        m['biomes'] = novos

    with open(BANK, 'w', encoding='utf-8') as f:
        json.dump(monsters, f, ensure_ascii=False, indent=2)

    with open(LOG, 'w', encoding='utf-8') as f:
        f.write('# Consolidação de biomas raros (< ~25 usos)\n\n')
        f.write(f'Tags trocadas: {trocas}\n\n')
        f.write('## Contagem antes -> depois (só valores tocados)\n')
        tocados = sorted(set(MERGES.keys()) | set(MERGES.values()))
        for base in tocados:
            f.write(f'- {base}: {antes.get(base, 0)} -> {depois.get(base, 0)}\n')
        f.write('\n## Distribuição final completa\n')
        for k, v in depois.most_common():
            f.write(f'{v} {k}\n')
        f.write(f'\nTotal de valores distintos: {len(depois)} (antes: {len(antes)})\n')

    print('Tags trocadas:', trocas)
    print('Valores distintos antes:', len(antes), '-> depois:', len(depois))


if __name__ == '__main__':
    main()
