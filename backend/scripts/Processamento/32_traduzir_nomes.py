# tradução mecânica de nomes em massa via glossário + mapa de exceções já decidido na mão.
# nome próprio inventado (Aboleth, Aerisi Kalinoth) não tem o que traduzir, fica como está
import json
import os
import re
from collections import Counter

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
GLOSSARY = os.path.join(dir_script, '..', '..', 'data', 'names_glossary.json')
OVERRIDES = os.path.join(dir_script, '..', '..', 'data', 'name_translation_map.json')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'traducao_nomes_log.txt')

# fora do glossário genérico porque a construção muda por palavra ("de X" vs adjetivo direto)
DRAGON_MODIFIERS = {
    'Amethyst': 'de Ametista', 'Crystal': 'de Cristal', 'Emerald': 'de Esmeralda',
    'Sapphire': 'de Safira', 'Topaz': 'de Topázio', 'Moonstone': 'de Pedra da Lua',
    'Deep': 'Profundo', 'Shadow': 'das Sombras', 'Time': 'do Tempo',
    'Spirit': 'Espírito', 'Solar': 'Solar', 'Lunar': 'Lunar',
    'Dracolich': 'Draconólico',
}
DRAGON_AGES = {'Wyrmling': 'Filhote', 'Young': 'Jovem', 'Juvenile': 'Juvenil',
               'Adult': 'Adulto', 'Ancient': 'Ancião'}
DRAGON_METALS = {'Brass': 'de Latão', 'Bronze': 'de Bronze', 'Copper': 'de Cobre',
                  'Gold': 'de Ouro', 'Silver': 'de Prata'}
DRAGON_COLORS = {'Black': 'Negro', 'Blue': 'Azul', 'Green': 'Verde',
                  'Red': 'Vermelho', 'White': 'Branco'}

# tem que ser reconhecido como bloco antes da tradução palavra-por-palavra, senão a ordem quebra
MULTI_WORD = {
    ('Mind', 'Flayer'): 'Devorador de Mentes',
    ('Dragon', 'Turtle'): 'Tartaruga-Dragão',
    ('Wolf', 'Spider'): 'Aranha-lobo',
    ('Displacer', 'Beast'): 'Fera Deslocadora',
    ('Rust', 'Monster'): 'Monstro da Ferrugem',
    ('Carrion', 'Crawler'): 'Rastejante Necrófago',
    ('Otherworldly', 'Being'): 'Ser de Outro Mundo',
}

WORD_RE = re.compile(r"[A-Za-zÀ-ÿ']+|[^A-Za-zÀ-ÿ'\s]+")


def collapse_of_the(tokens, flat):
    # "of the X" -> "do"/"da" X; sem isso sobrava um "the" cru no meio do nome

    out = []
    i = 0
    while i < len(tokens):
        if tokens[i] == 'of' and i + 1 < len(tokens) and tokens[i + 1] == 'the':
            nxt = flat.get(tokens[i + 2], tokens[i + 2]) if i + 2 < len(tokens) else ''
            artigo = 'da' if nxt.endswith('a') else 'do'
            out.append('{' + artigo + '}')
            i += 2
            continue
        out.append(tokens[i])
        i += 1
    return out


def apply_multi_word(tokens):
    # troca blocos conhecidos de MULTI_WORD por um token já em português (entre chaves, não traduz de novo)
    out = []
    i = 0
    while i < len(tokens):
        matched = False
        for size in (3, 2):
            if i + size <= len(tokens):
                chunk = tuple(tokens[i:i + size])
                if chunk in MULTI_WORD:
                    out.append('{' + MULTI_WORD[chunk] + '}')
                    i += size
                    matched = True
                    break
        if not matched:
            out.append(tokens[i])
            i += 1
    return out


def load_flat_glossary():
    with open(GLOSSARY, encoding='utf-8') as f:
        gloss = json.load(f)
    flat = {}
    for section, d in gloss.items():
        if section == '_readme' or not isinstance(d, dict):
            continue
        for k, v in d.items():
            if k.startswith('_'):
                continue
            flat[k] = v
    return flat


def try_dragon_pattern(tokens):
    # reconhece [Idade?] [Modificador] Dragon, retorna None se não bater
    if not tokens or tokens[-1] != 'Dragon':
        return None
    rest = tokens[:-1]
    age = None
    if rest and rest[0] in DRAGON_AGES:
        age = DRAGON_AGES[rest[0]]
        rest = rest[1:]
    if len(rest) != 1:
        return None
    mod = rest[0]
    if mod in DRAGON_COLORS:
        phrase = f"Dragão {DRAGON_COLORS[mod]}"
    elif mod in DRAGON_METALS:
        phrase = f"Dragão {DRAGON_METALS[mod]}"
    elif mod in DRAGON_MODIFIERS:
        phrase = f"Dragão {DRAGON_MODIFIERS[mod]}"
    else:
        return None
    if age:
        phrase += f" {age}"
    return phrase


def translate_tokens(tokens, flat, base_nouns):
    # só reordena no caso simples de 2 tokens ("Giant Spider" -> "Aranha Gigante");
    # com 3+ mantém a ordem original, senão "of the" aninhado vira bagunça
    def tr(t):
        if t.startswith('{') and t.endswith('}'):
            return t[1:-1]
        return flat.get(t, t)

    translated = [tr(t) for t in tokens]
    last_is_base = tokens[-1] in base_nouns or (tokens[-1].startswith('{') and tokens[-1].endswith('}'))
    if last_is_base and len(tokens) == 2:
        base = translated[-1]
        mods = translated[:-1]
        return ' '.join([base] + mods) if mods else base
    return ' '.join(translated)


def translate_name(name, flat, overrides, base_nouns):
    if name in overrides:
        return overrides[name]

    # separa sufixo entre parênteses, ex.: "Foo (Large)"
    m = re.match(r'^(.*?)\s*\(([^)]+)\)\s*$', name)
    suffix = None
    core = name
    if m:
        core, inner = m.group(1), m.group(2)
        suffix = flat.get(inner, inner)

    core_tokens = collapse_of_the(core.split(' '), flat)
    core_tokens = apply_multi_word(core_tokens)

    dragon = try_dragon_pattern(core_tokens) if len(core_tokens) == len(core.split(' ')) else None
    if dragon:
        result = dragon
    else:
        result = translate_tokens(core_tokens, flat, base_nouns)

    if suffix is not None:
        result = f"{result} ({suffix})"
    return result


def main():
    with open(BANK, encoding='utf-8') as f:
        monsters = json.load(f)
    with open(OVERRIDES, encoding='utf-8') as f:
        overrides = json.load(f)
    overrides.pop('_readme', None)

    flat = load_flat_glossary()
    # substantivo-base = núcleo do nome, resto vira modificador em português
    base_nouns = set(flat.keys()) - set(DRAGON_AGES.keys()) - {
        'Adult', 'Ancient', 'Young', 'Wyrmling', 'Juvenile',
        'Awakened', 'Animated', 'Elder', 'Skeletal', 'Living', 'Fiendish',
        'Flying', 'High', 'Gray', 'Ashen', 'Deep', 'Iron', 'Crystal',
        'Emerald', 'Sapphire', 'Jade',
        # Fire/Earth/Water/Air valem como frase inteira ("da Terra"), não como substantivo sozinho
        'Fire', 'Earth', 'Water', 'Air',
        # rank/variante que vem depois do substantivo real, não é a cabeça do nome
        'Neonate', 'Spawn',
    }

    old_to_new = {}
    stats = Counter()
    for m in monsters:
        old = m['name']
        if old in old_to_new:
            continue
        new = translate_name(old, flat, overrides, base_nouns)
        old_to_new[old] = new
        if new == old:
            stats['sem_mudanca'] += 1
        elif re.search(r'[A-Za-z]{3,}', new) and not re.search(r'[À-ÿ]', new):
            # ainda tem sequência de letras em inglês (heurística grosseira)
            pass

    with open(os.path.join(dir_script, '..', '..', 'data', 'name_translation_map_full.json'),
              'w', encoding='utf-8') as f:
        json.dump(old_to_new, f, ensure_ascii=False, indent=2, sort_keys=True)

    mudou = sum(1 for k, v in old_to_new.items() if k != v)
    print('Total únicos:', len(old_to_new))
    print('Mudaram:', mudou)
    print('Sem mudança (prováveis nomes próprios):', len(old_to_new) - mudou)


if __name__ == '__main__':
    main()
