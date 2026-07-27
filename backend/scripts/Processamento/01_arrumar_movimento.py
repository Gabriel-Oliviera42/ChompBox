import json
import os
import re

# ==========================================
# CONFIGURAÇÕES
# ==========================================
dir_script = os.path.dirname(os.path.abspath(__file__))
caminho_entrada = os.path.join(dir_script, '..', '..', 'data', 'database-criaturas.json')
caminho_saida = os.path.join(dir_script, '..', '..', 'data', 'monsters_step1_speed.json')

TIPOS_VALIDOS = ["Voo", "Natação", "Escalada", "Escavação", "Alternativo"]

# tradução pra limpar invenção da IA
TRADUCOES = {
    "nado": "Natação",
    "nadar": "Natação",
    "escavar": "Escavação",
    "escalar": "Escalada"
}

# a IA usa essas pra movimento base, mas queremos limpar
IGNORAR_PALAVRAS = ["andar", "caminhar", "caminhada"]

def arrumar_movimento_preciso():
    print("⏳ Carregando banco de dados original...")
    with open(caminho_entrada, 'r', encoding='utf-8') as f:
        monstros = json.load(f)

    monstros_processados = []
    print("🛠️ Refinando a conversão de movimentos para o formato exato...\n")

    for monstro in monstros:
        if not isinstance(monstro, dict):
            continue
        
        movimentos_originais = monstro.get("speed", [])
        if not movimentos_originais or movimentos_originais == [""]:
            monstro["speed"] = []
            monstros_processados.append(monstro)
            continue
            
        if isinstance(movimentos_originais, str):
            movimentos_originais = [movimentos_originais]

        movimentos_brutos_separados = []

        # separa itens grudados (vírgula/parênteses)
        for mov in movimentos_originais:
            mov_limpo = str(mov).lower().replace("(", ",").replace(")", ",").replace(" e ", ",")
            partes = [p.strip() for p in mov_limpo.split(",") if p.strip()]
            movimentos_brutos_separados.extend(partes)

        movimentos_corrigidos = []

        for mov in movimentos_brutos_separados:
            match_num = re.search(r'(\d+(?:[.,]\d+)?)', mov)
            if not match_num:
                continue

            numero_bruto = float(match_num.group(1).replace(',', '.'))

            tipo_encontrado = ""

            for errado, certo in TRADUCOES.items():
                if errado in mov:
                    tipo_encontrado = certo + " "
                    break
            else:
                for tipo in TIPOS_VALIDOS:
                    if tipo.lower() in mov:
                        tipo_encontrado = tipo + " "
                        break

            # >=20 assume que é Pés (IA copiou errado), <20 assume que já tá em Metros
            if numero_bruto >= 20:
                pes = int(numero_bruto)
                quadrados = pes // 5
                metros = quadrados * 1.5
            else:
                metros = numero_bruto
                quadrados = metros / 1.5
                pes = int(quadrados * 5)
            
            metros_str = f"{metros:g}"  # :g tira o .0 se for inteiro
            quadrados_str = f"{quadrados:g}"

            string_final = f"{tipo_encontrado}{metros_str} Metros ({pes} Pés / {quadrados_str} Quadrados)"

            if string_final not in movimentos_corrigidos:
                movimentos_corrigidos.append(string_final)

        monstro["speed"] = movimentos_corrigidos
        monstros_processados.append(monstro)

    with open(caminho_saida, 'w', encoding='utf-8') as f:
        json.dump(monstros_processados, f, indent=2, ensure_ascii=False)

    print("✅ PROCESSAMENTO DE MOVIMENTO CONCLUÍDO!\n")
    print("O formato foi convertido exatamente para: [\"6 Metros (20 Pés / 4 Quadrados)\", \"Escalada 6 Metros (20 Pés / 4 Quadrados)\"]")
    print(f"📁 Arquivo salvo em: data/monsters_step1_speed.json")

if __name__ == "__main__":
    arrumar_movimento_preciso()