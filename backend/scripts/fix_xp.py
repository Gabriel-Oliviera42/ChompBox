# Script para corrigir XP dos monstros mapeando a partir do Challenge Rating (CR)
import json
import os

# Tabela CR para XP do D&D 5e
CR_TO_XP = {
    "0": 10,
    "1/8": 25,
    "1/4": 50,
    "1/2": 100,
    "1": 200,
    "2": 450,
    "3": 700,
    "4": 1100,
    "5": 1800,
    "6": 2300,
    "7": 2900,
    "8": 3900,
    "9": 5000,
    "10": 5900,
    "11": 7200,
    "12": 8400,
    "13": 10000,
    "14": 11500,
    "15": 13000,
    "16": 15000,
    "17": 18000,
    "18": 20000,
    "19": 22000,
    "20": 25000,
    "21": 33000,
    "22": 41000,
    "23": 50000,
    "24": 62000,
    "25": 75000,
    "26": 90000,
    "27": 105000,
    "28": 120000,
    "29": 135000,
    "30": 155000
}

def fix_monsters_xp():
    """Lê o monsters_base.json e atualiza o campo XP mapeando a partir do CR"""
    json_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'monsters_base.json')
    
    try:
        # Ler arquivo atual
        with open(json_path, 'r', encoding='utf-8') as f:
            monsters = json.load(f)
        
        print(f"📁 Lidos {len(monsters)} monstros do arquivo")
        
        # Contador de monstros corrigidos
        fixed_count = 0
        zero_count = 0
        
        # Atualizar XP de cada monstro
        for monster in monsters:
            cr = str(monster.get('challenge_rating', '0')).strip()
            
            if cr in CR_TO_XP:
                new_xp = CR_TO_XP[cr]
                if monster.get('xp', 0) != new_xp:
                    monster['xp'] = new_xp
                    fixed_count += 1
                    print(f"✅ {monster['name']}: CR {cr} → {new_xp} XP")
            else:
                # Se não tiver CR na tabela, mantém 0
                if monster.get('xp', 0) == 0:
                    zero_count += 1
                    print(f"⚠️  {monster['name']}: CR {cr} não encontrado na tabela → mantido 0 XP")
        
        # Salvar arquivo corrigido
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(monsters, f, ensure_ascii=False, indent=2)
        
        print(f"\n🎉 Concluído!")
        print(f"📊 {fixed_count} monstros corrigidos")
        print(f"⚠️  {zero_count} monstros mantidos com 0 XP")
        print(f"💾 Arquivo salvo: {json_path}")
        
    except FileNotFoundError:
        print(f"❌ Arquivo não encontrado: {json_path}")
    except Exception as e:
        print(f"❌ Erro ao processar arquivo: {e}")

if __name__ == "__main__":
    print("🔧 Corrigindo XP dos monstros...")
    fix_monsters_xp()
