import json
import os

# ==========================================
# CONFIGURAÇÕES DE CAMINHOS
# ==========================================
dir_script = os.path.dirname(os.path.abspath(__file__))
caminho_entrada = os.path.join(dir_script, '..', '..', 'data', 'database-criaturas.jsonl')
caminho_saida = os.path.join(dir_script, '..', '..', 'data', 'database-criaturas.json')

def converter_formato():
    dados_convertidos = []
    
    print(f"⏳ Lendo arquivo JSONL em: {caminho_entrada}")
    
    try:
        with open(caminho_entrada, 'r', encoding='utf-8') as f:
            for linha in f:
                linha = linha.strip()
                if linha:
                    objeto = json.loads(linha)
                    dados_convertidos.append(objeto)
                    
        print(f"✅ {len(dados_convertidos)} monstros carregados com sucesso.")
        
        print(f"💾 Salvando como JSON normal em: {caminho_saida}")
        with open(caminho_saida, 'w', encoding='utf-8') as f_out:
            json.dump(dados_convertidos, f_out, indent=2, ensure_ascii=False)
            
        print("✨ Conversão finalizada!")

    except FileNotFoundError:
        print(f"❌ Erro: O arquivo {caminho_entrada} não foi encontrado.")
    except Exception as e:
        print(f"❌ Ocorreu um erro durante a conversão: {e}")

if __name__ == "__main__":
    converter_formato()