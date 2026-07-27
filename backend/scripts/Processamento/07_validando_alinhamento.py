import os
import json

# Variáveis Globais
dir_script = os.path.dirname(os.path.abspath(__file__))
INPUT_JSON = os.path.join(dir_script, '..', '..', 'data', 'monsters_step1_corrected.json')
OUTPUT_JSON = os.path.join(dir_script, '..', '..', 'data', 'monsters_step2_alignment_normalized.json')
LOG_FILE = os.path.join(dir_script, '..', '..', 'logs', 'log_v3.txt')

# Dicionário de Mapeamento
MAPA_ALINHAMENTO = {
    "leal e maligno": "Leal e Mau",
    "neutro absoluto": "Neutro",
    "unaligned": "Sem Alinhamento",
    "leal bom": "Leal e Bom",
    "caótico bom": "Caótico e Bom",
    "caótico mal": "Caótico e Mau",
    "leal mau": "Leal e Mau",
    "neutro e maligno": "Neutro e Mau",
    "neutro e mal": "Neutro e Mau",
    "neutro maligno": "Neutro e Mau",
    "maligno e neutro": "Neutro e Mau",
    "neutro bom": "Neutro e Bom",
    "neutro mau": "Neutro e Mau",
    "maligno e leal": "Leal e Mau",
    "bom e leal": "Leal e Bom",
    "bom e caótico": "Caótico e Bom",
    "maligno e caótico": "Caótico e Mau",
    "sem alinhamento": "Sem Alinhamento",
    "caótico neutro": "Caótico e Neutro",
    "leal e evil": "Leal e Mau",
    "caótico e evil": "Caótico e Mau",
    "leal e maligno": "Leal e Mau",
    "caótico e maligno": "Caótico e Mau",
    "neutro caótico": "Neutro e Mau",
    "neutro e caótico": "Neutro e Mau",
    "neutro e evil": "Neutro e Mau",
    "caótico e bobo": "Caótico e Bom",
    "caótico e pegajoso": "Caótico e Mau",
    "neutro e pegajoso": "Neutro e Mau",
    "leal e rabugento": "Leal e Mau",
    "neutro e elemental": "Neutro",
    "caótico": "Caótico e Neutro",
    "leal": "Leal e Neutro",
    "bom": "Neutro e Bom",
    "neutro/bom": "Neutro e Bom",
    "neutro e eterno": "Neutro",
    "caótico/bom": "Caótico e Bom",
    "maligno": "Neutro e Mau",
    "neutro e leal": "Leal e Neutro",
    "caótico, maligno": "Caótico e Mau",
    "neutro e indefinido": "Caótico e Neutro",
    "leal neutro": "Leal e Neutro",
    "caótico maligno": "Caótico e Mau",
    "caótico e elemental": "Caótico e Neutro",
    "neutro e neutro": "Neutro",
    "irracional": "Sem Alinhamento",
    "leal, neutro, caótico, neutro e maligno, maligno": "Leal e Mau",
    "caótico e eterno": "Caótico e Neutro",
    "caótica e maligna": "Caótico e Mau",
    "alinhamento do hospedeiro": "Variável",
    "neutro e eficiente": "Neutro",
    # Novos mapeamentos
    "neutro ou bom": "Neutro e Bom",
    "leal ou neutro": "Leal e Neutro",
    "neutro ou mau": "Neutro e Mau",
    "caótico e eficiente": "Caótico e Neutro",
    "leal e maléfico": "Leal e Mau",
    "caótico e maléfico": "Caótico e Mau",
    "neutro e maléfico": "Neutro e Mau",
    "-": "Sem Alinhamento",
    "?": "Sem Alinhamento",
    "desconhecido": "Sem Alinhamento",
    "n/a": "Sem Alinhamento",
    "leal ou mau": "Leal e Mau",
    "leal e neutro, caótico e maligno": "Variável",
    "": "Sem Alinhamento",
    "leal, neutro, caótico, maligno": "Variável"
}

# Domínio Oficial de Alinhamentos
DOMINIO_ALINHAMENTO_OFICIAL = [
    "Leal e Bom", "Neutro e Bom", "Caótico e Bom",
    "Leal e Neutro", "Neutro", "Caótico e Neutro",
    "Leal e Mau", "Neutro e Mau", "Caótico e Mau",
    "Sem Alinhamento", "Variável"
]

# Função Principal
def normalizar_alinhamento():
    with open(INPUT_JSON, 'r', encoding='utf-8') as file:
        monsters = json.load(file)

    log_sucesso = []
    log_revisao_manual = []

    for monster in monsters:
        name = monster.get('name', '').strip()
        alignment_original = monster.get('alignment', '').strip()

        alignment_normalizado = alignment_original.lower().strip()

        alignment_mapeado = MAPA_ALINHAMENTO.get(alignment_normalizado, alignment_original)

        if alignment_mapeado in DOMINIO_ALINHAMENTO_OFICIAL:
            if alignment_mapeado != alignment_original:
                log_sucesso.append(f"[Monstro: \"{name}\"] - Alinhamento corrigido de '{alignment_original}' para '{alignment_mapeado}'.")
            monster['alignment'] = alignment_mapeado
        else:
            log_revisao_manual.append(f"[Monstro: \"{name}\"] - ERRO de Alinhamento: Valor não reconhecido ('{alignment_original}').")

    with open(OUTPUT_JSON, 'w', encoding='utf-8') as file:
        json.dump(monsters, file, ensure_ascii=False, indent=2)

    with open(LOG_FILE, 'w', encoding='utf-8') as log_file:
        log_file.write("SEÇÃO 1: CORREÇÕES AUTOMÁTICAS (Sucesso):\n")
        log_file.write("\n".join(log_sucesso) + "\n\n")
        log_file.write("SEÇÃO 2: REVISÃO MANUAL NECESSÁRIA:\n")
        log_file.write("\n".join(log_revisao_manual) + "\n")

if __name__ == "__main__":
    normalizar_alinhamento()