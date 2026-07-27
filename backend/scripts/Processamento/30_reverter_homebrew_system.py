# reverte parte da fusão do script 27: cruza com o jsonl bruto pra recuperar a distinção
# D&D oficial vs Homebrew/Terceiros em `system` (o conteúdo continua sendo D&D 5e por baixo,
# só a origem volta). ~40 nomes duplicados (oficial + homebrew) não dá pra distinguir só
# pelo nome, às vezes nem CR+type_base+alignment resolve -- esses casos ficam arbitrários, mas logados
import json
import os
from collections import defaultdict

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
RAW = os.path.join(dir_script, '..', '..', 'data', 'database-criaturas.jsonl')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'reverter_homebrew_system_log.txt')


def bucket(raw_value: str) -> str:
    return 'homebrew' if raw_value == 'Outro/Sistema Próprio' else 'dnd'


def match_score(bank_row: dict, raw_row: dict) -> int:
    score = 0
    if str(bank_row.get('challenge_rating')) == str(raw_row.get('challenge_rating')):
        score += 1
    if sorted(bank_row.get('type_base') or []) == sorted(raw_row.get('type_base') or []):
        score += 1
    if (bank_row.get('alignment') or '') == (raw_row.get('alignment') or ''):
        score += 1
    return score


def main():
    raw_records = defaultdict(list)
    with open(RAW, encoding='utf-8') as f:
        for line in f:
            d = json.loads(line)
            rs = d.get('rpg_system')
            rs = rs[0] if isinstance(rs, list) and rs else rs
            if rs:
                raw_records[d['name']].append({**d, '_bucket': bucket(rs)})

    with open(BANK, encoding='utf-8') as f:
        monsters = json.load(f)

    stranger_things_renomeado = 0
    convertidos_trivial = []
    convertidos_desempate = []
    arbitrarios = []
    nao_encontrados = []

    by_name_bank = defaultdict(list)
    for m in monsters:
        by_name_bank[m['name']].append(m)

    for name, bank_rows in by_name_bank.items():
        for m in bank_rows:
            if m.get('system') == 'Stranger Things':
                m['system'] = 'Cultura Pop (Cinema/TV)'
                stranger_things_renomeado += 1

        if all(m.get('system') in ('Cultura Pop (Cinema/TV)', 'Magic: The Gathering') for m in bank_rows):
            continue

        raws = list(raw_records.get(name, []))
        if not raws:
            nao_encontrados.extend(m['name'] for m in bank_rows if m.get('system') not in
                                    ('Cultura Pop (Cinema/TV)', 'Magic: The Gathering'))
            continue

        buckets_presentes = {r['_bucket'] for r in raws}
        pendentes = [m for m in bank_rows if m.get('system') not in ('Cultura Pop (Cinema/TV)', 'Magic: The Gathering')]

        if buckets_presentes == {'dnd'}:
            continue  # já é D&D 5e, nada a fazer
        if buckets_presentes == {'homebrew'}:
            for m in pendentes:
                m['system'] = 'Homebrew/Terceiros'
                convertidos_trivial.append(m['name'])
            continue

        # dnd + homebrew misturados pro mesmo nome -- casamento guloso por score
        disponiveis = list(raws)
        for m in pendentes:
            if not disponiveis:
                break
            scored = sorted(disponiveis, key=lambda r: match_score(m, r), reverse=True)
            melhor = scored[0]
            empatados = [r for r in scored if match_score(m, r) == match_score(m, melhor)]
            disponiveis.remove(melhor)
            if melhor['_bucket'] == 'homebrew':
                m['system'] = 'Homebrew/Terceiros'
            if len(empatados) > 1:
                arbitrarios.append(f"{m['name']} | CR {m.get('challenge_rating')} | "
                                    f"{m.get('type_base')} | {m.get('alignment')} -> {melhor['_bucket']} (empate, escolha arbitrária)")
            else:
                convertidos_desempate.append(f"{m['name']} -> {melhor['_bucket']}")

    with open(BANK, 'w', encoding='utf-8') as f:
        json.dump(monsters, f, ensure_ascii=False, indent=2)

    with open(LOG, 'w', encoding='utf-8') as f:
        f.write('# Reversão parcial: Homebrew/Terceiros de volta como valor próprio de system\n\n')
        f.write(f'Stranger Things -> Cultura Pop (Cinema/TV) (renomeado): {stranger_things_renomeado}\n')
        f.write(f'Convertidos p/ Homebrew/Terceiros (nome não-ambíguo): {len(convertidos_trivial)}\n')
        f.write(f'Resolvidos por casamento de registro (nome ambíguo, campos distinguem): {len(convertidos_desempate)}\n')
        f.write(f'Resolvidos por escolha arbitrária (registros indistinguíveis pós-normalização): {len(arbitrarios)}\n')
        f.write(f'Não encontrados no bruto: {len(nao_encontrados)}\n\n')
        f.write('## Resolvidos por casamento de registro\n')
        f.write('\n'.join(convertidos_desempate) + '\n\n')
        f.write('## Escolhas arbitrárias (revisar se algum dia importar)\n')
        f.write('\n'.join(arbitrarios) + '\n\n')
        f.write('## Não encontrados no bruto\n')
        f.write('\n'.join(nao_encontrados) + '\n')

    print('Stranger Things renomeado:', stranger_things_renomeado)
    print('Convertidos (não-ambíguo):', len(convertidos_trivial))
    print('Resolvidos por casamento:', len(convertidos_desempate))
    print('Escolhas arbitrárias:', len(arbitrarios))
    print('Não encontrados:', len(nao_encontrados))


if __name__ == '__main__':
    main()
