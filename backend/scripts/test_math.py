# Teste do Motor Matemático D&D 5e
import sys
import os

# Adiciona o diretório core ao path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'core'))

from engine import calculate_party_thresholds, calculate_encounter_xp, evaluate_difficulty

def test_scenario_1():
    """Cenário 1: 4 jogadores lvl 3 vs 3 Goblins (50 XP cada)"""
    print("🧪 CENÁRIO 1: 4 jogadores lvl 3 vs 3 Goblins")
    print("=" * 50)
    
    # Party: 4 jogadores nível 3
    party = [3, 3, 3, 3]
    party_thresholds = calculate_party_thresholds(party)
    
    print(f"Party: 4 jogadores nível 3")
    print(f"Limiares da Party:")
    print(f"  Fácil: {party_thresholds['easy']} XP")
    print(f"  Médio: {party_thresholds['medium']} XP")
    print(f"  Difícil: {party_thresholds['hard']} XP")
    print(f"  Mortal: {party_thresholds['deadly']} XP")
    
    # Encontro: 3 Goblins (50 XP cada)
    monsters_xp = [50, 50, 50]
    encounter_result = calculate_encounter_xp(monsters_xp)
    
    print(f"\nEncontro: 3 Goblins")
    print(f"  XP Base: {encounter_result['base_xp']} XP")
    print(f"  Multiplicador: {encounter_result['multiplier']}x")
    print(f"  XP Ajustado: {encounter_result['adjusted_xp']} XP")
    
    # Avaliar dificuldade
    difficulty = evaluate_difficulty(party_thresholds, encounter_result['adjusted_xp'])
    print(f"\n🎯 DIFICULDADE: {difficulty}")
    print()

def test_scenario_2():
    """Cenário 2: 5 jogadores lvl 5 vs 1 Ogre (450 XP)"""
    print("🧪 CENÁRIO 2: 5 jogadores lvl 5 vs 1 Ogre")
    print("=" * 50)
    
    # Party: 5 jogadores nível 5
    party = [5, 5, 5, 5, 5]
    party_thresholds = calculate_party_thresholds(party)
    
    print(f"Party: 5 jogadores nível 5")
    print(f"Limiares da Party:")
    print(f"  Fácil: {party_thresholds['easy']} XP")
    print(f"  Médio: {party_thresholds['medium']} XP")
    print(f"  Difícil: {party_thresholds['hard']} XP")
    print(f"  Mortal: {party_thresholds['deadly']} XP")
    
    # Encontro: 1 Ogre (450 XP)
    monsters_xp = [450]
    encounter_result = calculate_encounter_xp(monsters_xp)
    
    print(f"\nEncontro: 1 Ogre")
    print(f"  XP Base: {encounter_result['base_xp']} XP")
    print(f"  Multiplicador: {encounter_result['multiplier']}x")
    print(f"  XP Ajustado: {encounter_result['adjusted_xp']} XP")
    
    # Avaliar dificuldade
    difficulty = evaluate_difficulty(party_thresholds, encounter_result['adjusted_xp'])
    print(f"\n🎯 DIFICULDADE: {difficulty}")
    print()

def test_scenario_3():
    """Cenário 3: 3 jogadores lvl 8 vs 8 Hobgoblins (200 XP cada)"""
    print("🧪 CENÁRIO 3: 3 jogadores lvl 8 vs 8 Hobgoblins")
    print("=" * 50)
    
    # Party: 3 jogadores nível 8
    party = [8, 8, 8]
    party_thresholds = calculate_party_thresholds(party)
    
    print(f"Party: 3 jogadores nível 8")
    print(f"Limiares da Party:")
    print(f"  Fácil: {party_thresholds['easy']} XP")
    print(f"  Médio: {party_thresholds['medium']} XP")
    print(f"  Difícil: {party_thresholds['hard']} XP")
    print(f"  Mortal: {party_thresholds['deadly']} XP")
    
    # Encontro: 8 Hobgoblins (200 XP cada)
    monsters_xp = [200, 200, 200, 200, 200, 200, 200, 200]
    encounter_result = calculate_encounter_xp(monsters_xp)
    
    print(f"\nEncontro: 8 Hobgoblins")
    print(f"  XP Base: {encounter_result['base_xp']} XP")
    print(f"  Multiplicador: {encounter_result['multiplier']}x")
    print(f"  XP Ajustado: {encounter_result['adjusted_xp']} XP")
    
    # Avaliar dificuldade
    difficulty = evaluate_difficulty(party_thresholds, encounter_result['adjusted_xp'])
    print(f"\n🎯 DIFICULDADE: {difficulty}")
    print()

if __name__ == "__main__":
    print("🎲 TESTANDO MOTOR MATEMÁTICO D&D 5e")
    print("=" * 60)
    print()
    
    test_scenario_1()
    test_scenario_2()
    test_scenario_3()
    
    print("✅ Testes concluídos!")
