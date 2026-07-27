# regra 2 do script 19 agrupou por prefixo e errou em "X of Y" onde Y varia por membro
# (ex. Cultist of Bane vs Cultist of Demogorgon -- servem deuses diferentes, não são família)
import os
import re
import json

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'relations_correcao_falsos_positivos_log.txt')

with open(BANK, encoding='utf-8') as f:
    monsters = json.load(f)

por_nome = {m['name']: m for m in monsters}

def nome_base(nome):
    return re.sub(r'\s*\(.*?\)\s*$', '', nome)

# 3ª palavra varia por membro -> alvos diferentes, não é família de verdade
PREFIXOS_FALSOS = {
    'master of', 'maw of', 'scion of', 'avatar of', 'alyxian the',
    'cultist of', 'aspect of', 'dragonborn of', 'nezznar the', 'eater of',
    'champion of', 'sphinx of', 'incarnation of', 'statue of', 'estátua de',
}

grupos = {}
for m in monsters:
    tokens = nome_base(m['name']).split()
    if len(tokens) >= 2:
        chave = ' '.join(tokens[:2]).lower()
        grupos.setdefault(chave, []).append(m)

removidos = []
for chave, membros in grupos.items():
    if chave not in PREFIXOS_FALSOS:
        continue
    membros_unicos = list({m['name']: m for m in membros}.values())
    nomes = [m['name'] for m in membros_unicos]
    for m in membros_unicos:
        antes = list(m.get('relations') or [])
        nova = [
            item for item in antes
            if not (
                (item.startswith('^ ') or item.startswith('v ') or item.startswith('<> '))
                and item.split(' ', 1)[1] in nomes
                and item.split(' ', 1)[1] != m['name']
            )
        ]
        if len(nova) != len(antes):
            removidos.append(f"{m['name']}: removido {[x for x in antes if x not in nova]}")
        m['relations'] = nova

with open(BANK, 'w', encoding='utf-8') as f:
    json.dump(monsters, f, ensure_ascii=False, indent=2)

with open(LOG, 'w', encoding='utf-8') as f:
    f.write('# Correção de falsos positivos da Regra 2 (script 19)\n\n')
    f.write(f'Grupos removidos: {sorted(PREFIXOS_FALSOS)}\n\n')
    f.write(f'Total de criaturas afetadas: {len(removidos)}\n\n')
    f.write('\n'.join(removidos) + '\n')

vazio = sum(1 for m in monsters if not m.get('relations'))
print(f'Criaturas com relations removidas: {len(removidos)}')
print(f'Criaturas que ficaram sem NENHUMA relation após a limpeza: {vazio}')
print(f'Log: {LOG}')
