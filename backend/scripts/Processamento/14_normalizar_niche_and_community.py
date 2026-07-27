import os
import re
import json
from collections import Counter

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'niche_and_community_normalization_log.txt')

SUFIXO_RE = re.compile(r'(\+{1,3}|-{1,3}|\*+)$')

def strip_mod(item):
    m = SUFIXO_RE.search(item)
    return (item[:m.start()], m.group(0)) if m else (item, '')

MAPA_BASE = {
    'Necrófago (Come carniça)': 'Necrófago',
}

def main():
    with open(BANK, encoding='utf-8') as f:
        monsters = json.load(f)

    log_unificado = Counter()

    for m in monsters:
        vals = m.get('niche_and_community') or []
        nova = []
        for item in vals:
            base, suf = strip_mod(item)
            if base in MAPA_BASE:
                destino = MAPA_BASE[base] + suf
                log_unificado[f'{item} -> {destino}'] += 1
                item = destino
            if item not in nova:
                nova.append(item)
        m['niche_and_community'] = nova

    with open(BANK, 'w', encoding='utf-8') as f:
        json.dump(monsters, f, ensure_ascii=False, indent=2)

    with open(LOG, 'w', encoding='utf-8') as f:
        f.write('# Normalização de niche_and_community\n\n')
        f.write(f'## Unificações aplicadas ({sum(log_unificado.values())})\n')
        for chave, qtd in log_unificado.most_common():
            f.write(f'- {chave} ({qtd}x)\n')
        f.write('\nCampo já estava bem padronizado (46 bases -> poucas fusões óbvias).\n')
        f.write('Categorias de baixa frequência (Servos de Imix, Titã/Força da Natureza etc.)\n')
        f.write('foram mantidas — parecem tags de lore específicas, não sinônimos.\n')

    print(f'Unificações: {sum(log_unificado.values())}')
    print(f'Log: {LOG}')

if __name__ == '__main__':
    main()
