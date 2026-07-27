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

# ==========================================
# ESTRUTURAS DE DADOS PARA ANÁLISE
# ==========================================
erros_encontrados = []
contagem_tags = {
    "speed_keywords": Counter(),
    "names": Counter(),
    "alignments": Counter(),
    "challenge_ratings": Counter(),
    "identities": Counter(),
    "rpg_systems": Counter(),
    "sizes": Counter(),
    "roles": Counter(),
    "biomes": Counter(),
    "type_bases": Counter(),
    "sapiences": Counter(),
    "niche_and_communities": Counter(),
    "relations": Counter()
}

# HP ex: "(10d8 + 20)"
regex_hp = re.compile(r'^\(\d+d\d+(?:\s*[+-]\s*\d+)?\)$')
# speed ex: "Voo 9 Metros (30 Pés / 6 Quadrados)"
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
            registrar_erro(nome, "hit_points", "Não é uma lista com exatamente 2 itens.")
        else:
            if not str(hp[0]).isdigit():
                registrar_erro(nome, "hit_points", f"O primeiro valor '{hp[0]}' não é numérico.")
            if not regex_hp.match(hp[1]):
                registrar_erro(nome, "hit_points", f"O formato dos dados '{hp[1]}' está incorreto (esperado (NdX + Y)).")

        speeds = monstro.get("speed", [])
        if not speeds:
            registrar_erro(nome, "speed", "A lista está vazia.")
        for s in speeds:
            match = regex_speed.match(s)
            if not match:
                registrar_erro(nome, "speed", f"Formato inválido ou fora do padrão: '{s}'")
                continue

            tipo = match.group("tipo") or "Terrestre (Padrão)"
            contagem_tags["speed_keywords"][tipo] += 1

            m = float(match.group("m"))
            ft = int(match.group("ft"))
            sq = float(match.group("sq"))

            sq_esperado = m / 1.5
            if abs(sq - sq_esperado) > 0.1:  # margem de arredondamento
                registrar_erro(nome, "speed", f"Matemática errada: {m}m deveriam ser {sq_esperado:.1f} quadrados, mas está {sq}.")

            ft_esperado = sq * 5
            if ft != ft_esperado:
                registrar_erro(nome, "speed", f"Matemática errada: {sq} quadrados deveriam ser {ft_esperado} Pés, mas está {ft}.")

        contagem_tags["alignments"][monstro.get("alignment", "VAZIO")] += 1
        contagem_tags["challenge_ratings"][str(monstro.get("challenge_rating", "VAZIO"))] += 1
        contagem_tags["identities"][monstro.get("identity", "VAZIO")] += 1

        if not isinstance(monstro.get("armor_class"), int):
            registrar_erro(nome, "armor_class", f"Não é um número inteiro válido: {monstro.get('armor_class')}")

        list_fields = [
            ("size", "sizes"), ("rpg_system", "rpg_systems"), ("roles", "roles"),
            ("biomes", "biomes"), ("type_base", "type_bases"), ("sapience", "sapiences"),
            ("niche_and_community", "niche_and_communities"), ("relations", "relations")
        ]

        for campo_json, chave_dict in list_fields:
            dados = monstro.get(campo_json)
            if dados is None:
                registrar_erro(nome, campo_json, "Campo não existe no JSON.")
            elif not isinstance(dados, list):
                registrar_erro(nome, campo_json, "Não é uma lista (array).")
            elif len(dados) == 0:
                registrar_erro(nome, campo_json, "A lista está vazia `[]`.")
            else:
                for item in dados:
                    contagem_tags[chave_dict][item] += 1

    # ==========================================
    # GERAÇÃO DO RELATÓRIO MARKDOWN
    # ==========================================
    with open(caminho_relatorio, 'w', encoding='utf-8') as f:
        f.write("# Relatório de Auditoria de Monstros\n\n")
        
        f.write("## 1. Erros Encontrados e Inconsistências\n")
        if erros_encontrados:
            for erro in erros_encontrados:
                f.write(f"{erro}\n")
        else:
            f.write("> **Parabéns!** Nenhum erro estrutural ou matemático foi encontrado no JSON.\n")
        
        f.write("\n---\n\n")
        f.write("## 2. Dicionário de Frequência e Tags\n")
        f.write("Analise essas listas para encontrar nomes duplicados, erros de digitação (ex: Voo vs Voador) e tags que precisam ser unificadas.\n\n")

        for categoria, contador in contagem_tags.items():
            f.write(f"### {categoria.upper().replace('_', ' ')}\n")
            for item, qtd in contador.most_common():
                f.write(f"- **{item}**: {qtd} aparições\n")
            f.write("\n")

    print(f"\n[SUCESSO] Relatório gerado em: {caminho_relatorio}")

if __name__ == "__main__":
    processar_json()