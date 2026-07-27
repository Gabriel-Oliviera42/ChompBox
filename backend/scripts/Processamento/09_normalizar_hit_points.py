import os
import re
import json

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'hit_points_normalization_log.txt')

regex_dice = re.compile(r'^\((\d+)d(\d+)\s*([+-]\s*\d+)?\)$')
UNKNOWN = 'Desconhecido'
# regra narrativa própria (escala com nível, imunidade a dano) -- não mexe nisso
CASOS_ESPECIAIS = {
    'Steel Defender', 'Mechanical Bird', 'Meeseeks',
}

def parse_dice(s):
    if not isinstance(s, str):
        return None
    norm = re.sub(r'\s+', ' ', s).strip()
    m = regex_dice.match(norm)
    if not m:
        return None
    n, x, mod = m.groups()
    n, x = int(n), int(x)
    mod_val = int(mod.replace(' ', '')) if mod else 0
    return n, x, mod_val, norm

def format_dice(n, x, mod_val):
    if mod_val > 0:
        return f'({n}d{x} + {mod_val})'
    if mod_val < 0:
        return f'({n}d{x} - {abs(mod_val)})'
    return f'({n}d{x})'

def main():
    with open(BANK, encoding='utf-8') as f:
        monsters = json.load(f)

    log_recalculado = []
    log_reformatado = []
    log_desconhecido = []
    log_especial = []

    for m in monsters:
        name = m.get('name', 'SEM NOME')
        hp = m.get('hit_points')

        if name in CASOS_ESPECIAIS:
            log_especial.append(f'- {name}: {hp} (mantido — regra narrativa própria, não normatizável)')
            continue

        if not isinstance(hp, list):
            hp = [hp]
        hp = (hp + [None, None])[:2]
        a, b = hp

        # zero HP explícito e válido ("(0)") — mantido, não é erro
        if isinstance(b, str) and re.sub(r'\s+', '', b) == '(0)':
            m['hit_points'] = [str(a) if a is not None else '0', '(0)']
            continue

        dice = parse_dice(b) if isinstance(b, str) else None

        if dice:
            n, x, mod_val, norm = dice
            avg = int(n * (x + 1) / 2 + mod_val)  # 5e arredonda a média do dado para baixo
            nova_formula = format_dice(n, x, mod_val)
            a_atual = str(a) if isinstance(a, str) and a.isdigit() else None

            if a_atual != str(avg) or norm != nova_formula:
                log_recalculado.append(
                    f'- {name}: hp {a!r} -> {avg!r} | dado {b!r} -> {nova_formula!r}'
                )
            m['hit_points'] = [str(avg), nova_formula]
        else:
            a_valido = isinstance(a, str) and a.isdigit()
            a_final = a if a_valido else UNKNOWN
            if not a_valido or b != UNKNOWN:
                log_desconhecido.append(f'- {name}: original={hp!r} -> [{a_final!r}, {UNKNOWN!r}]')
            m['hit_points'] = [a_final, UNKNOWN]

    with open(BANK, 'w', encoding='utf-8') as f:
        json.dump(monsters, f, ensure_ascii=False, indent=2)

    with open(LOG, 'w', encoding='utf-8') as f:
        f.write('# Normalização de hit_points\n\n')
        f.write(f'## Casos especiais mantidos intactos ({len(log_especial)})\n')
        f.write('\n'.join(log_especial) + '\n\n')
        f.write(f'## HP recalculado a partir da fórmula de dado ({len(log_recalculado)})\n')
        f.write('\n'.join(log_recalculado) + '\n\n')
        f.write(f'## Marcados como "{UNKNOWN}" por falta de fórmula/valor aproveitável ({len(log_desconhecido)})\n')
        f.write('\n'.join(log_desconhecido) + '\n')

    print(f'Especiais mantidos: {len(log_especial)}')
    print(f'HP recalculado (dado é fonte da verdade): {len(log_recalculado)}')
    print(f'Marcados como Desconhecido: {len(log_desconhecido)}')
    print(f'Log: {LOG}')

if __name__ == '__main__':
    main()
