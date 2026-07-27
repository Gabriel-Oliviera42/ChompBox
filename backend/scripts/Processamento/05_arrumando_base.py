import os
import json

# Variáveis Globais
dir_script = os.path.dirname(os.path.abspath(__file__))
caminho_entrada = os.path.join(dir_script, '..', '..', 'data', 'monsters_step1_corrected.json')
caminho_saida = os.path.join(dir_script, '..', '..', 'data', 'monsters_step1_validated_v3.json')
LOG_DIR = os.path.join(dir_script, '..', '..', 'logs')
LOG_FILE = os.path.join(LOG_DIR, 'validation_log_v2.txt')

# Dicionários de Mapeamento
MAPA_TAMANHO = {
    "pequenininho": "Pequeno",
    "colossal": "Imenso",
    "humanoide": "Médio",
    "fora de escala": "Médio",
    "tiny": "Miúdo",
    "minúsculo": "Miúdo",
    "tamanho": "Miúdo",
    "muito pequeno": "Miúdo"
}

# Helpers
CHALLENGE_RATINGS_VALIDOS = [
    "0", "1/8", "1/4", "1/2", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10",
    "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23",
    "24", "25", "26", "27", "28", "29", "30"
]
DOMINIO_TAMANHO_DND = [
    "Miúdo", "Pequeno", "Médio", "Grande", "Enorme", "Imenso"
]

# Função Principal
def process_monsters():
    if not os.path.exists(LOG_DIR):
        os.makedirs(LOG_DIR)

    with open(caminho_entrada, 'r', encoding='utf-8') as file:
        monsters = json.load(file)

    log_sucesso = []
    log_revisao_manual = []

    for monster in monsters:
        name = monster.get('name', '').strip()
        if not name:
            log_revisao_manual.append("[Monstro: Desconhecido] - ERRO no campo 'name': Nome em branco.")
            continue

        challenge = str(monster.get('challenge_rating', '')).strip()
        if challenge.isdigit() or '/' in challenge:
            challenge = str(eval(challenge)).strip() if challenge.isdigit() else challenge
        if challenge not in CHALLENGE_RATINGS_VALIDOS:
            log_revisao_manual.append(f"[Monstro: \"{name}\"] - ERRO no campo 'challenge_rating': Valor não reconhecido ('{challenge}').")
        else:
            monster['challenge_rating'] = challenge

        ac = monster.get('armor_class', None)
        if isinstance(ac, str) and ac.isdigit():
            monster['armor_class'] = int(ac)
            log_sucesso.append(f"[Monstro: \"{name}\"] - Campo 'armor_class' corrigido de '{ac}' para '{monster['armor_class']}'.")
        elif not isinstance(ac, int):
            log_revisao_manual.append(f"[Monstro: \"{name}\"] - ERRO no campo 'armor_class': Valor não reconhecido ('{ac}').")

        chaves_listas = ['size', 'rpg_system', 'roles', 'biomes', 'type_base', 'sapience', 'niche_and_community', 'relations']
        for chave in chaves_listas:
            valor = monster.get(chave, None)
            if isinstance(valor, str):
                monster[chave] = [valor.strip()] if valor.strip() else []
            elif valor is None:
                monster[chave] = []
            monster[chave] = [item.strip() for item in monster[chave] if item.strip()]

        size = monster.get('size', [''])[0].title()
        corrected_size = MAPA_TAMANHO.get(size.lower(), size)
        if corrected_size not in DOMINIO_TAMANHO_DND:
            log_revisao_manual.append(f"[Monstro: \"{name}\"] - ERRO no campo 'size': Valor não reconhecido ('{corrected_size}').")
        else:
            if corrected_size != size:
                log_sucesso.append(f"[Monstro: \"{name}\"] - Campo 'size' corrigido de '{size}' para '{corrected_size}'.")
            monster['size'] = [corrected_size]

    with open(caminho_saida, 'w', encoding='utf-8') as file:
        json.dump(monsters, file, ensure_ascii=False, indent=2)
    
    with open(LOG_FILE, 'w', encoding='utf-8') as log_file:
        log_file.write("SEÇÃO 1: CORREÇÕES AUTOMÁTICAS (Sucesso):\n")
        log_file.write("\n".join(log_sucesso) + "\n\n")
        log_file.write("SEÇÃO 2: REVISÃO MANUAL NECESSÁRIA (Falhas/Exceções):\n")
        log_file.write("\n".join(log_revisao_manual) + "\n")

if __name__ == "__main__":
    process_monsters()