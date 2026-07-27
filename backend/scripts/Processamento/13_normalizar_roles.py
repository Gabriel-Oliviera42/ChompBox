import os
import re
import json
from collections import Counter

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'roles_normalization_log.txt')

SUFIXO_RE = re.compile(r'(\+{1,3}|-{1,3}|\*+)$')

def strip_mod(item):
    m = SUFIXO_RE.search(item)
    return (item[:m.start()], m.group(0)) if m else (item, '')

# Fusões confirmadas: typo claro ou plural/singular do mesmo termo.
MAPA_BASE = {
    'Embuscador': 'Emboscador',
    'Armada/Perigo': 'Armadilha/Perigo',
    'Armado/Perigo': 'Armadilha/Perigo',
    'Perigo': 'Armadilha/Perigo',
    'Mortos-vivos': 'Morto-vivo',
    'Familiar': 'Familiar/Mascote',
}

# 1-2 ocorrências, sem base clara -- fica pra revisão manual
REVISAR_MANUALMENTE = {
    'Ladrão', 'Assassino', 'Atacante', 'Combatente', 'Estudante', 'Assistente',
    'Observador', 'Horror', 'Curador', 'Social/Matilha', 'Simbionte', 'Presas',
    'Construto', 'Chefe',
}

def main():
    with open(BANK, encoding='utf-8') as f:
        monsters = json.load(f)

    log_unificado = Counter()
    log_revisar = []

    for m in monsters:
        roles = m.get('roles') or []
        nova = []
        for item in roles:
            base, suf = strip_mod(item)
            if base in MAPA_BASE:
                destino = MAPA_BASE[base] + suf
                log_unificado[f'{item} -> {destino}'] += 1
                item = destino
            elif base in REVISAR_MANUALMENTE:
                log_revisar.append(f"- {m['name']}: '{item}' (lista completa: {roles})")
            if item not in nova:
                nova.append(item)
        m['roles'] = nova

    with open(BANK, 'w', encoding='utf-8') as f:
        json.dump(monsters, f, ensure_ascii=False, indent=2)

    with open(LOG, 'w', encoding='utf-8') as f:
        f.write('# Normalização de roles\n\n')
        f.write(f'## Unificações aplicadas ({sum(log_unificado.values())})\n')
        for chave, qtd in log_unificado.most_common():
            f.write(f'- {chave} ({qtd}x)\n')
        f.write(f'\n## PENDENTE DE REVISÃO MANUAL — termo isolado sem base clara ({len(log_revisar)})\n')
        f.write('\n'.join(log_revisar) + '\n')

    print(f'Unificações: {sum(log_unificado.values())}')
    print(f'Pendente revisão manual: {len(log_revisar)}')
    print(f'Log: {LOG}')

if __name__ == '__main__':
    main()
