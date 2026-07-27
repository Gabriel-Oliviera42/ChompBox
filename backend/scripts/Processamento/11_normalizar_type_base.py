import os
import json
from collections import Counter

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'type_base_normalization_log.txt')

# sinônimos/typos/subtipo usado no lugar do tipo-base certo -- confirmado olhando cada monstro
MAPA_UNIFICACAO = {
    'Fiend': 'Corruptor',
    'Diabo': 'Corruptor',
    'Demônio': 'Corruptor',
    'Fey': 'Fada',
    'Ooze': 'Lodo',
    'Monstrosidade': 'Monstruosidade',
    'Mortos-vivos': 'Morto-vivo',
    'Anfíbio': 'Besta',
}

# nome de raça/adjetivo redundante junto de um tipo-base já correto -- só remove
TAGS_REDUNDANTES = {'Humano', 'Tabaxi', 'Titã'}

# não são tipo-base padrão de D&D, mas mantidos de propósito
CATEGORIAS_PROPRIAS_MANTIDAS = {'Entidade Abstrata', 'Desconhecido'}

# precisa olhar o stat block pra decidir, fica pendente
CATEGORIAS_AMBIGUAS_PARA_REVISAR = {'Reptiliano', 'Insetoide'}

def main():
    with open(BANK, encoding='utf-8') as f:
        monsters = json.load(f)

    log_unificado = []
    log_removido = []
    ambiguos = {cat: [] for cat in CATEGORIAS_AMBIGUAS_PARA_REVISAR}

    for m in monsters:
        tb = m.get('type_base') or []
        nova = []
        for item in tb:
            if item in CATEGORIAS_AMBIGUAS_PARA_REVISAR:
                ambiguos[item].append(m['name'])
                nova.append(item)  # mantido intacto até decisão manual
                continue
            if item in TAGS_REDUNDANTES:
                log_removido.append(f"- {m['name']}: removida tag redundante '{item}' (lista: {tb})")
                continue
            if item in MAPA_UNIFICACAO:
                destino = MAPA_UNIFICACAO[item]
                log_unificado.append(f"- {m['name']}: '{item}' -> '{destino}'")
                item = destino
            if item not in nova:
                nova.append(item)
        m['type_base'] = nova

    with open(BANK, 'w', encoding='utf-8') as f:
        json.dump(monsters, f, ensure_ascii=False, indent=2)

    with open(LOG, 'w', encoding='utf-8') as f:
        f.write('# Normalização de type_base\n\n')
        f.write(f'## Unificações aplicadas ({len(log_unificado)})\n')
        f.write('\n'.join(log_unificado) + '\n\n')
        f.write(f'## Tags redundantes removidas ({len(log_removido)})\n')
        f.write('\n'.join(log_removido) + '\n\n')
        f.write('## Categorias mantidas por decisão própria (não são tipo D&D padrão, mas usadas de forma consistente)\n')
        f.write(f'{sorted(CATEGORIAS_PROPRIAS_MANTIDAS)}\n\n')
        f.write('## PENDENTE DE REVISÃO MANUAL (não normatizado automaticamente)\n')
        for cat, nomes in ambiguos.items():
            f.write(f'### {cat} ({len(nomes)} criaturas)\n')
            for n in nomes:
                f.write(f'- {n}\n')
            f.write('\n')

    print(f'Unificações: {len(log_unificado)}')
    print(f'Tags redundantes removidas: {len(log_removido)}')
    for cat, nomes in ambiguos.items():
        print(f'Pendente revisão manual - {cat}: {len(nomes)}')
    print(f'Log: {LOG}')

if __name__ == '__main__':
    main()
