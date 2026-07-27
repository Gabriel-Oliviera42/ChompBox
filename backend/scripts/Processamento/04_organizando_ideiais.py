import json
import os
import re
from collections import Counter

# ==========================================
# CONFIGURAÇÕES DE CAMINHOS
# ==========================================
dir_script = os.path.dirname(os.path.abspath(__file__))
caminho_entrada = os.path.join(dir_script, '..', '..', 'data', 'monsters_step1_speed.json')
caminho_relatorio = os.path.join(dir_script, '..', '..', 'data', 'relatorio_auditoria.md')
caminho_casos_complexos = os.path.join(dir_script, '..', '..', 'data', 'casos_complexos.json')

# ==========================================
# ESTRUTURAS DE DADOS PARA ANÁLISE
# ==========================================
erros_encontrados = []
casos_complexos = []
contagem_tags = {
    "speed_keywords": Counter(),
    "names": Counter(),
    # ... outras categorias
}

# Expressões Regulares (Regex)
regex_hp = re.compile(r'^\(\d+d\d+(?:\s*[+-]\s*\d+)?\)$')
regex_speed = re.compile(r'^(?:(?P<tipo>[A-Za-zÀ-ÖØ-öø-ÿ]+)\s+)?(?P<m>\d+(?:\.\d+)?)\s*Metros\s*\((?P<ft>\d+)\s*Pés\s*/\s*(?P<sq>\d+(?:\.\d+)?)\s*Quadrados\)$')

def registrar_erro(nome_monstro, campo, mensagem):
    erros_encontrados.append(f"- **{nome_monstro}** | Campo `{campo}`: {mensagem}")

def processar_json():
    try:
        with open(caminho_entrada, 'r', encoding='utf-8') as f:
            monstros = json.load(f)
    except FileNotFoundError:
        print(f"Erro: Arquivo não encontrado em {caminho_entrada}")
        return

    for monstro in monstros:
        nome = monstro.get("name", "Monstro Desconhecido")
        contagem_tags["names"][nome] += 1

        hp = monstro.get("hit_points", [])
        if not isinstance(hp, list) or len(hp) != 2:
            registrar_erro(nome, "hit_points", "Formato incorreto.")

        # duplicata ou metamorfo
        if condicao_para_duplicata_ou_metamorfo(monstro):
            casos_complexos.append(monstro)

    with open(caminho_casos_complexos, 'w', encoding='utf-8') as f:
        json.dump(casos_complexos, f, ensure_ascii=False, indent=4)

    with open(caminho_relatorio, 'w', encoding='utf-8') as f:
        f.write("# Relatório de Auditoria de Monstros\n\n")
        f.write("## Erros Encontrados\n")
        if erros_encontrados:
            for erro in erros_encontrados:
                f.write(f"{erro}\n")
        else:
            f.write("Nenhum erro encontrado.\n")

        f.write("\n## Frequência de Tags\n")
        for categoria, contador in contagem_tags.items():
            f.write(f"### {categoria.upper().replace('_', ' ')}\n")
            for item, qtd in contador.most_common():
                f.write(f"- **{item}**: {qtd} aparições\n")
            f.write("\n")

    print(f"Processamento concluído. Relatório salvo em {caminho_relatorio}.")
    print(f"Casos complexos salvos em {caminho_casos_complexos}.")

def condicao_para_duplicata_ou_metamorfo(monstro):
    """Determina se o monstro é um caso complexo"""
    # Ajuste as condições para capturar mais casos
    nome = monstro.get("name", "").lower()
    return nome in ["demogorgon", "lobisomem", "metamorfo"]

if __name__ == "__main__":
    processar_json()