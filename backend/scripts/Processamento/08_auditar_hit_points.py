import os
import re
import json
from collections import Counter, defaultdict

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'hit_points_audit.txt')

regex_num = re.compile(r'^\d+$')
regex_dice = re.compile(r'^\((\d+)d(\d+)\s*([+-]\s*\d+)?\)$')

def classify(hp):
    if not isinstance(hp, list):
        return 'nao_e_lista', hp
    if len(hp) == 0:
        return 'lista_vazia', hp
    if len(hp) == 1:
        return 'lista_com_1_item', hp
    if len(hp) > 2:
        return 'lista_com_mais_de_2', hp

    a, b = hp[0], hp[1]
    a_ok = isinstance(a, str) and regex_num.match(a)
    b_ok = isinstance(b, str) and regex_dice.match(b.replace(' ', '').replace('+', ' + ').replace('-', ' - ') if False else b)
    # normaliza espaço antes de casar com o regex de dado
    b_norm = re.sub(r'\s+', ' ', b).strip() if isinstance(b, str) else b
    b_ok = isinstance(b, str) and regex_dice.match(b_norm)

    if a_ok and b_ok:
        return 'ok', hp
    if a in ('-', '', 'N/A', 'n/a') or b in ('-', '', 'N/A', 'n/a'):
        return 'placeholder_dash_ou_na', hp
    if not a_ok and b_ok:
        return 'primeiro_valor_invalido', hp
    if a_ok and not b_ok:
        return 'segundo_valor_invalido', hp
    return 'ambos_invalidos', hp

def main():
    with open(BANK, encoding='utf-8') as f:
        monsters = json.load(f)

    buckets = defaultdict(list)
    dice_avg_mismatch = []

    for m in monsters:
        name = m.get('name', 'SEM NOME')
        hp = m.get('hit_points')
        cat, val = classify(hp)
        buckets[cat].append((name, val))

        if cat == 'ok':
            hp_val = int(hp[0])
            b_norm = re.sub(r'\s+', ' ', hp[1]).strip()
            match = regex_dice.match(b_norm)
            n, x, mod = match.groups()
            n, x = int(n), int(x)
            mod_val = 0
            if mod:
                mod_val = int(mod.replace(' ', ''))
            avg = n * (x + 1) / 2 + mod_val
            if abs(avg - hp_val) > max(2, hp_val * 0.05):
                dice_avg_mismatch.append((name, hp[0], hp[1], round(avg, 1)))

    with open(LOG, 'w', encoding='utf-8') as f:
        f.write('# Auditoria hit_points — monsters_bank.json\n\n')
        f.write(f'Total de criaturas: {len(monsters)}\n\n')
        for cat, items in sorted(buckets.items(), key=lambda kv: -len(kv[1])):
            f.write(f'## {cat} — {len(items)} casos\n')
            for name, val in items:
                f.write(f'- {name}: {val}\n')
            f.write('\n')

        f.write(f'## hp_media_dado_nao_bate — {len(dice_avg_mismatch)} casos (fora de tolerancia)\n')
        for name, hp0, hp1, avg in dice_avg_mismatch:
            f.write(f'- {name}: hp={hp0} dado={hp1} media_esperada={avg}\n')

    print('Resumo:')
    for cat, items in sorted(buckets.items(), key=lambda kv: -len(kv[1])):
        print(f'  {cat}: {len(items)}')
    print(f'  hp_media_dado_nao_bate: {len(dice_avg_mismatch)}')
    print(f'Log completo em: {LOG}')

if __name__ == '__main__':
    main()
