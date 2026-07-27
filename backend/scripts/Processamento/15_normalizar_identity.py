import os
import re
import json
from collections import Counter

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'identity_normalization_log.txt')

SUFIXO_RE = re.compile(r'(\+{1,3}|-{1,3}|\*+)$')

def strip_mod(item):
    m = SUFIXO_RE.search(item)
    return (item[:m.start()], m.group(0)) if m else (item, '')

# Armadilha/Perigo e Montaria/Besta de Carga são legítimas (baixa freq), só faltou na 1a passada
DOMINIO_VALIDO = {
    'Lacaio', 'Chefe', 'Subchefe', 'Brutamontes', 'Não-combatente',
    'Líder', 'Enxame', 'Familiar/Mascote', 'Armadilha/Perigo',
    'Montaria/Besta de Carga',
}

MAPA_BASE = {
    'Familiar': 'Familiar/Mascote',
}

def main():
    with open(BANK, encoding='utf-8') as f:
        monsters = json.load(f)

    log_unificado = Counter()
    log_fora_dominio = []

    for m in monsters:
        val = m.get('identity')
        if not val:
            continue
        base, suf = strip_mod(val)
        if base in MAPA_BASE:
            destino = MAPA_BASE[base] + suf
            log_unificado[f'{val} -> {destino}'] += 1
            m['identity'] = destino
            base = MAPA_BASE[base]

        if base not in DOMINIO_VALIDO:
            log_fora_dominio.append(f"- {m['name']}: identity='{val}' (esperado um de {sorted(DOMINIO_VALIDO)})")

    with open(BANK, 'w', encoding='utf-8') as f:
        json.dump(monsters, f, ensure_ascii=False, indent=2)

    with open(LOG, 'w', encoding='utf-8') as f:
        f.write('# Normalização de identity\n\n')
        f.write(f'## Unificações aplicadas ({sum(log_unificado.values())})\n')
        for chave, qtd in log_unificado.most_common():
            f.write(f'- {chave} ({qtd}x)\n')
        f.write(f'\n## PENDENTE DE REVISÃO MANUAL — valor fora do domínio esperado ({len(log_fora_dominio)})\n')
        f.write('Parece contaminação cruzada: valores de roles/niche/type_base foram parar em identity.\n')
        f.write('Não alterado automaticamente porque não dá para inferir a camada de combate correta.\n\n')
        f.write('\n'.join(log_fora_dominio) + '\n')

    print(f'Unificações: {sum(log_unificado.values())}')
    print(f'Fora do domínio esperado (revisão manual): {len(log_fora_dominio)}')
    print(f'Log: {LOG}')

if __name__ == '__main__':
    main()
