# Script para gerar tags táticas automáticas para monstros
import json
import os
import re

def normalize_string(s):
    """Normaliza string para usar como chave (slug)"""
    # Converte para minúsculas, remove caracteres especiais, substitui espaços por hífens
    s = s.lower()
    s = re.sub(r'[^\w\s-]', '', s)  # Remove caracteres especiais exceto espaços e hífens
    s = re.sub(r'[-\s]+', '-', s)    # Substitui espaços e múltiplos hífens por um único hífen
    return s.strip('-')

def get_cr_value(cr_string):
    """Converte CR para valor numérico para comparação"""
    cr_map = {
        "0": 0,
        "1/8": 0.125,
        "1/4": 0.25,
        "1/2": 0.5
    }
    
    return cr_map.get(str(cr_string), float(cr_string) if cr_string.replace('.', '').isdigit() else 0)

def generate_tags():
    """Gera tags automáticas baseadas em heurísticas"""
    json_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'monsters_base.json')
    tags_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'monsters_tags.json')
    
    try:
        # Ler arquivo de monstros
        with open(json_path, 'r', encoding='utf-8') as f:
            monsters = json.load(f)
        
        print(f"📁 Lidos {len(monsters)} monstros do arquivo")
        
        # Gerar dicionário de tags
        tags_dict = {}
        tag_stats = {
            "Minion": 0,
            "Boss": 0,
            "Brute": 0,
            "Skirmisher": 0,
            "Scary": 0
        }
        
        for monster in monsters:
            monster_id = monster.get('id', normalize_string(monster['name']))
            tags = []
            
            # Heurísticas de tags
            cr_value = get_cr_value(monster.get('challenge_rating', '0'))
            monster_type = str(monster.get('type', '')).lower()
            
            # Tag Minion: CR <= 0.5
            if cr_value <= 0.5:
                tags.append("Minion")
                tag_stats["Minion"] += 1
            
            # Tag Boss: CR >= 10
            if cr_value >= 10:
                tags.append("Boss")
                tag_stats["Boss"] += 1
            
            # Tag Brute: type == "beast" ou "monstrosity"
            if monster_type in ["beast", "monstrosity"]:
                tags.append("Brute")
                tag_stats["Brute"] += 1
            
            # Tag Skirmisher: type == "humanoid"
            if monster_type == "humanoid":
                tags.append("Skirmisher")
                tag_stats["Skirmisher"] += 1
            
            # Tag Scary: type == "undead" ou "fiend"
            if monster_type in ["undead", "fiend"]:
                tags.append("Scary")
                tag_stats["Scary"] += 1
            
            # Adicionar ao dicionário
            tags_dict[monster_id] = tags
            
            if tags:
                print(f"✅ {monster['name']}: {', '.join(tags)}")
        
        # Salvar arquivo de tags
        with open(tags_path, 'w', encoding='utf-8') as f:
            json.dump(tags_dict, f, ensure_ascii=False, indent=2)
        
        print(f"\n🎉 Geração de tags concluída!")
        print(f"📊 Estatísticas de tags:")
        for tag, count in tag_stats.items():
            print(f"  • {tag}: {count} monstros")
        print(f"💾 Arquivo salvo: {tags_path}")
        print(f"📝 Total de monstros com tags: {len([k for k, v in tags_dict.items() if v])}")
        
    except FileNotFoundError:
        print(f"❌ Arquivo não encontrado: {json_path}")
    except Exception as e:
        print(f"❌ Erro ao processar arquivo: {e}")

if __name__ == "__main__":
    print("🏷️  Gerando tags táticas automáticas...")
    generate_tags()
