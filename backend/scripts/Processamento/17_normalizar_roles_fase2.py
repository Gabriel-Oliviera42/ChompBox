import os
import re
import json
from collections import Counter

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'roles_normalization_fase2_log.txt')

SUFIXO_RE = re.compile(r'(\+{1,3}|-{1,3}|\*+)$')

def strip_mod(item):
    m = SUFIXO_RE.search(item)
    return (item[:m.start()], m.group(0)) if m else (item, '')

# decidido olhando cada criatura e o resto da lista de roles, não é chute
MAPA_BASE = {
    'Ladrão': 'Emboscador',
    'Assassino': 'Emboscador',
    'Atacante': 'Escaramuçador',
    'Combatente': 'Escaramuçador',
    'Estudante': 'Não-combatente',
    'Presas': 'Não-combatente',
    'Curador': 'Suporte',
    'Assistente': 'Suporte',
    'Observador': 'Explorador',
}

# valor de outro campo (identity/niche/type_base) que vazou pra roles -- só documenta, não mexe
CONTAMINACAO_CRUZADA = {
    'Chefe': 'identity',
    'Simbionte': 'niche_and_community',
    'Social/Matilha': 'niche_and_community',
    'Construto': 'type_base',
}

def main():
    with open(BANK, encoding='utf-8') as f:
        monsters = json.load(f)

    log_unificado = Counter()
    log_contaminacao = []
    log_outros = []

    for m in monsters:
        roles = m.get('roles') or []
        nova = []
        for item in roles:
            base, suf = strip_mod(item)
            if base in MAPA_BASE:
                destino = MAPA_BASE[base] + suf
                log_unificado[f'{item} -> {destino}'] += 1
                item = destino
            elif base in CONTAMINACAO_CRUZADA:
                campo_origem = CONTAMINACAO_CRUZADA[base]
                log_contaminacao.append(
                    f"- {m['name']}: '{item}' em roles parece ser valor de '{campo_origem}' (lista: {roles})"
                )
            elif base == 'Horror':
                log_outros.append(f"- {m['name']}: '{item}' — possível cópia acidental do nome da criatura para roles (lista: {roles})")
            if item not in nova:
                nova.append(item)
        m['roles'] = nova

    with open(BANK, 'w', encoding='utf-8') as f:
        json.dump(monsters, f, ensure_ascii=False, indent=2)

    with open(LOG, 'w', encoding='utf-8') as f:
        f.write('# Normalização de roles — fase 2\n\n')
        f.write(f'## Unificações aplicadas ({sum(log_unificado.values())})\n')
        for chave, qtd in log_unificado.most_common():
            f.write(f'- {chave} ({qtd}x)\n')
        f.write(f'\n## Contaminação cruzada entre campos — NÃO alterado ({len(log_contaminacao)})\n')
        f.write('\n'.join(log_contaminacao) + '\n')
        f.write(f'\n## Outros casos suspeitos — NÃO alterado ({len(log_outros)})\n')
        f.write('\n'.join(log_outros) + '\n')

    print(f'Unificações: {sum(log_unificado.values())}')
    print(f'Contaminação cruzada (documentada, não alterada): {len(log_contaminacao)}')
    print(f'Outros suspeitos: {len(log_outros)}')
    print(f'Log: {LOG}')

if __name__ == '__main__':
    main()
