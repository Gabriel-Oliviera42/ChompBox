import os
import json
from collections import Counter

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'system_source_split_log.txt')

# o resto de rpg_system (TftYP, ToA, PSA...) é código de sourcebook/aventura, não sistema -- confirmado na mão
SISTEMAS_REAIS = {
    'd&d': 'D&D 5e',
    'd&d 5e': 'D&D 5e',
    'outro/sistema próprio': 'Outro/Sistema Próprio',
    'tormenta20': 'Tormenta20',
}

def main():
    with open(BANK, encoding='utf-8') as f:
        monsters = json.load(f)

    log_por_valor = Counter()
    sem_valor = 0

    for m in monsters:
        raw = m.get('rpg_system')
        if isinstance(raw, list):
            raw = raw[0] if raw else None

        if not raw:
            m['system'] = 'D&D 5e'
            m['source'] = None
            sem_valor += 1
        else:
            chave = str(raw).strip().lower()
            if chave in SISTEMAS_REAIS:
                m['system'] = SISTEMAS_REAIS[chave]
                m['source'] = None
            else:
                # código de aventura vira source, sistema continua D&D 5e
                m['system'] = 'D&D 5e'
                m['source'] = str(raw).strip()
            log_por_valor[raw] += 1

        del m['rpg_system']

    with open(BANK, 'w', encoding='utf-8') as f:
        json.dump(monsters, f, ensure_ascii=False, indent=2)

    with open(LOG, 'w', encoding='utf-8') as f:
        f.write('# Separação rpg_system -> system + source\n\n')
        f.write(f'Sem valor original (default D&D 5e aplicado): {sem_valor}\n\n')
        f.write('## Mapeamento aplicado (valor original -> system / source)\n')
        for valor, qtd in log_por_valor.most_common():
            chave = str(valor).strip().lower()
            if chave in SISTEMAS_REAIS:
                f.write(f'- {valor} ({qtd}x) -> system={SISTEMAS_REAIS[chave]!r}, source=None\n')
            else:
                f.write(f'- {valor} ({qtd}x) -> system=\'D&D 5e\', source={valor!r}\n')

    print('Concluído. Campo rpg_system removido; system + source adicionados.')
    print(f'Log: {LOG}')

if __name__ == '__main__':
    main()
