import requests
import json
import os

def fetch_monsters():
    # Buscando apenas monstros do SRD básico para não poluir
    url = "https://api.open5e.com/v1/monsters/?document__slug=wotc-srd&limit=100"
    monsters = []
    
    print("Buscando monstros da API Open5e (Isso pode levar alguns segundos)...")
    
    while url:
        try:
            response = requests.get(url)
            if response.status_code != 200:
                print(f"❌ Erro {response.status_code} na URL: {url}")
                break
                
            data = response.json()
            
            for item in data.get('results', []):
                # Tentando converter CR para string padronizada e XP para inteiro
                cr = str(item.get("challenge_rating", "0"))
                try:
                    # Remove vírgulas caso o XP venha como string "1,200"
                    xp = int(str(item.get("xp", "0")).replace(",", ""))
                except ValueError:
                    xp = 0

                monster = {
                    "id": item.get("slug", ""),
                    "name": item.get("name", ""),
                    "challenge_rating": cr,
                    "xp": xp,
                    "type": item.get("type", ""),
                    "size": item.get("size", "")
                }
                monsters.append(monster)
                
            # Pega a próxima página, se houver
            url = data.get('next')
            print(f"Página processada! Total parcial: {len(monsters)} monstros.")
            
        except Exception as e:
            print(f"❌ Erro na requisição: {e}")
            break

    # Salvando o arquivo
    data_dir = os.path.join(os.path.dirname(__file__), '..', 'data')
    os.makedirs(data_dir, exist_ok=True)
    file_path = os.path.join(data_dir, 'monsters_base.json')
    
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(monsters, f, ensure_ascii=False, indent=2)
        
    print(f"✅ Concluído! {len(monsters)} monstros salvos em: {file_path}")

if __name__ == "__main__":
    fetch_monsters()
