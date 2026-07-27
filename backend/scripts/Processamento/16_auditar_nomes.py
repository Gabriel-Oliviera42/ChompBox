# Não traduz nada. Só classifica os 4405 nomes em baldes para decidir por onde
# começar a tradução depois, sem precisar olhar criatura por criatura agora.
import os
import re
import json
import unicodedata

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'names_audit_log.txt')

# Palavras função / marcas fortes de português já presente no nome.
MARCAS_PT = re.compile(
    r'\b(de|do|da|dos|das|e)\b', re.IGNORECASE
)
TEM_ACENTO = re.compile(r'[áàâãéêíóôõúüçÁÀÂÃÉÊÍÓÔÕÚÜÇ]')

# vocabulário de stat block com tradução 1-pra-1 óbvia -- se o nome só usa essas palavras, traduz fácil
GLOSSARIO_SIMPLES = {
    'the', 'of', 'a', 'an', 'and',
    'young', 'adult', 'ancient', 'juvenile', 'wyrmling', 'elder', 'greater', 'lesser',
    'giant', 'huge', 'large', 'small', 'tiny', 'medium',
    'red', 'black', 'blue', 'green', 'white', 'gold', 'golden', 'silver', 'bronze',
    'brass', 'copper', 'shadow', 'fire', 'frost', 'ice', 'stone', 'earth', 'storm',
    'dragon', 'wyrm', 'wyvern', 'drake',
    'zombie', 'skeleton', 'ghoul', 'ghast', 'wraith', 'ghost', 'specter', 'spectre',
    'lich', 'mummy', 'vampire', 'wight', 'zombified',
    'wolf', 'wolves', 'spider', 'rat', 'bat', 'snake', 'serpent', 'toad', 'frog',
    'bear', 'boar', 'eagle', 'hawk', 'owl', 'lion', 'tiger', 'ape', 'crocodile',
    'ogre', 'troll', 'orc', 'goblin', 'hobgoblin', 'bugbear', 'kobold', 'gnoll',
    'elemental', 'golem', 'construct', 'swarm', 'cultist', 'guard', 'bandit',
    'knight', 'soldier', 'archer', 'mage', 'wizard', 'priest', 'acolyte', 'noble',
    'commoner', 'thug', 'spy', 'assassin', 'scout', 'warrior', 'berserker',
}

def strip_accents(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')

def classificar(nome):
    if TEM_ACENTO.search(nome) or MARCAS_PT.search(nome):
        return 'provavelmente_pt'

    palavras = re.findall(r"[A-Za-zÀ-ÿ'\-]+", nome)
    if not palavras:
        return 'indefinido'

    todas_simples = all(p.lower() in GLOSSARIO_SIMPLES for p in palavras)
    if todas_simples:
        return 'ingles_vocabulario_simples'

    # "the" no meio geralmente é NPC/nome próprio, precisa de contexto pra traduzir
    if re.search(r'\bthe\b', nome, re.IGNORECASE):
        return 'ingles_nome_proprio_dificil'

    return 'ingles_outro_revisar'

def main():
    with open(BANK, encoding='utf-8') as f:
        monsters = json.load(f)

    baldes = {}
    for m in monsters:
        nome = m.get('name', '')
        cat = classificar(nome)
        baldes.setdefault(cat, []).append(nome)

    with open(LOG, 'w', encoding='utf-8') as f:
        f.write('# Auditoria de nomes — monsters_bank.json\n\n')
        f.write(f'Total: {len(monsters)}\n\n')
        for cat, nomes in sorted(baldes.items(), key=lambda kv: -len(kv[1])):
            f.write(f'## {cat} — {len(nomes)} casos\n')
            for n in sorted(nomes):
                f.write(f'- {n}\n')
            f.write('\n')

    print('Resumo:')
    for cat, nomes in sorted(baldes.items(), key=lambda kv: -len(kv[1])):
        print(f'  {cat}: {len(nomes)}')
    print(f'Log completo: {LOG}')

if __name__ == '__main__':
    main()
