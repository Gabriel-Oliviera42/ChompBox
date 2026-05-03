# Script de teste para validar o fetch_srd.py
import sys
import os

# Adiciona o diretório dos scripts ao path
sys.path.append(os.path.dirname(__file__))

try:
    from fetch_srd import fetch_monsters
    
    print("🧪 Testando fetch_srd.py...")
    
    # Executa a função principal
    monsters = fetch_monsters()
    
    if monsters and len(monsters) > 0:
        print(f"\n✅ Teste bem-sucedido! {len(monsters)} monstros coletados.")
        
        # Mostra os 5 primeiros monstros como exemplo
        print("\n📋 Primeiros 5 monstros:")
        for i, monster in enumerate(monsters[:5]):
            print(f"{i+1}. {monster['name']} (CR {monster['challenge_rating']}) - {monster['type']}")
            
        # Verifica se o arquivo JSON foi criado
        json_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'monsters_base.json')
        if os.path.exists(json_path):
            print(f"\n✅ Arquivo JSON criado: {json_path}")
            print(f"📊 Tamanho do arquivo: {os.path.getsize(json_path)} bytes")
        else:
            print(f"\n❌ Arquivo JSON não encontrado em: {json_path}")
    else:
        print("❌ Nenhum monstro foi coletado.")
        
except ImportError as e:
    print(f"❌ Erro ao importar fetch_srd.py: {e}")
except Exception as e:
    print(f"❌ Erro durante a execução: {e}")
