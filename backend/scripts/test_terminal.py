# Scripts de teste isolados para validação no terminal
import json
import os

def test_monsters_json():
    """Testa se o monsters_base.json foi criado corretamente"""
    json_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'monsters_base.json')
    
    print("🧪 Testando monsters_base.json...")
    
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            monsters = json.load(f)
        
        if not monsters:
            print("❌ O arquivo JSON está vazio!")
            return False
            
        print(f"✅ Arquivo JSON carregado com sucesso!")
        print(f"📊 Total de monstros: {len(monsters)}")
        
        print("\n📋 Primeiros 5 monstros:")
        for i, monster in enumerate(monsters[:5]):
            print(f"{i+1}. {monster['name']} (CR {monster['challenge_rating']}) - {monster['type']} - {monster['xp']} XP")
        
        # Verifica estrutura dos campos
        required_fields = ['id', 'name', 'challenge_rating', 'xp', 'type', 'size']
        print("\n🔍 Verificando estrutura dos dados...")
        
        for monster in monsters[:3]:
            missing_fields = [field for field in required_fields if field not in monster]
            if missing_fields:
                print(f"❌ Monstro '{monster['name']}' está faltando campos: {missing_fields}")
                return False
        
        print("✅ Estrutura dos dados está correta!")
        return True
        
    except FileNotFoundError:
        print(f"❌ Arquivo não encontrado: {json_path}")
        return False
    except json.JSONDecodeError as e:
        print(f"❌ Erro no JSON: {e}")
        return False
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        return False

if __name__ == "__main__":
    success = test_monsters_json()
    if success:
        print("\n🎉 Teste concluído com sucesso! O monsters_base.json está pronto para uso.")
    else:
        print("\n❌ Teste falhou. Verifique o erro acima.")
