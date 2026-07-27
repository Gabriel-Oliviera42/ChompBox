import json
import os
from collections import Counter

# ==========================================
# CONFIGURAÇÕES DE CAMINHOS
# ==========================================
dir_script = os.path.dirname(os.path.abspath(__file__))
caminho_entrada = os.path.join(dir_script, '..', '..', 'data', 'monsters_step1_speed.json')

def verificar_nomes_repetidos():
    print(f"⏳ Lendo arquivo: {caminho_entrada}")
    
    try:
        with open(caminho_entrada, 'r', encoding='utf-8') as f:
            monstros = json.load(f)
            
        nomes = [m.get("name", "SEM NOME") for m in monstros]
        total_monstros = len(nomes)

        contagem = Counter(nomes)

        repetidos = {nome: qtd for nome, qtd in contagem.items() if qtd > 1}

        print("-" * 50)
        if not repetidos:
            print("✅ Sucesso! Nenhum nome repetido foi encontrado.")
        else:
            print(f"⚠️  Foram encontrados {len(repetidos)} nomes com duplicatas:\n")
            for nome, qtd in sorted(repetidos.items(), key=lambda item: item[1], reverse=True):
                print(f"• {nome}: {qtd} vezes")
        
        print("-" * 50)
        print(f"📊 Resumo Geral:")
        print(f"   - Total de registros no JSON: {total_monstros}")
        print(f"   - Nomes únicos: {len(contagem)}")
        print(f"   - Total de nomes repetidos: {len(repetidos)}")
        print("-" * 50)

    except FileNotFoundError:
        print(f"❌ Erro: O arquivo {caminho_entrada} não foi encontrado. Certifique-se de ter rodado a conversão primeiro.")
    except Exception as e:
        print(f"❌ Erro ao processar: {e}")

if __name__ == "__main__":
    verificar_nomes_repetidos()