# Motor Matemático - D&D 5e Encounter Calculator

# Tabela de XP Thresholds por Nível (Fácil, Médio, Difícil, Mortal)
XP_THRESHOLDS = {
    1: (25, 50, 75, 100),
    2: (50, 100, 150, 200),
    3: (75, 150, 225, 400),
    4: (125, 250, 375, 500),
    5: (250, 500, 750, 1100),
    6: (300, 600, 900, 1400),
    7: (350, 750, 1100, 1700),
    8: (450, 900, 1400, 2100),
    9: (500, 1050, 1600, 2400),
    10: (600, 1200, 1900, 2800),
    11: (800, 1600, 2400, 3600),
    12: (1000, 2000, 3000, 4500),
    13: (1100, 2200, 3400, 5100),
    14: (1250, 2500, 3800, 5700),
    15: (1400, 2800, 4300, 6400),
    16: (1600, 3200, 4800, 7200),
    17: (2000, 3900, 5900, 8800),
    18: (2100, 4200, 6300, 9500),
    19: (2400, 4900, 7300, 10900),
    20: (2800, 5700, 8500, 12700)
}

# Multiplicadores de Encontro (Quantidade de Monstros)
ENCOUNTER_MULTIPLIERS = {
    1: 1.0,
    2: 1.5,
    3: 2.0,
    4: 2.0,
    5: 2.0,
    6: 2.0,
    7: 2.5,
    8: 2.5,
    9: 2.5,
    10: 2.5,
    11: 2.5,
    12: 2.5,
    13: 2.5,
    14: 2.5,
    15: 3.0
}

def calculate_party_thresholds(party):
    """
    Calcula os limiares de XP para um grupo de jogadores.
    Args:
        party: Lista de níveis dos jogadores (ex: [3, 3, 3, 3])
    Returns:
        Dicionário com limiares: {'easy': int, 'medium': int, 'hard': int, 'deadly': int}
    """
    total_thresholds = {'easy': 0, 'medium': 0, 'hard': 0, 'deadly': 0}
    
    for level in party:
        if level in XP_THRESHOLDS:
            easy, medium, hard, deadly = XP_THRESHOLDS[level]
            total_thresholds['easy'] += easy
            total_thresholds['medium'] += medium
            total_thresholds['hard'] += hard
            total_thresholds['deadly'] += deadly
    
    return total_thresholds

def calculate_encounter_xp(monsters):
    """
    Calcula o XP ajustado de um encontro aplicando multiplicadores.
    Args:
        monsters: Lista com o XP de cada monstro (ex: [50, 50, 50])
    Returns:
        Dicionário com: {'base_xp': int, 'adjusted_xp': int, 'multiplier': float}
    """
    base_xp = sum(monsters)
    monster_count = len(monsters)
    
    # Determina o multiplicador baseado na quantidade de monstros
    if monster_count == 1:
        multiplier = ENCOUNTER_MULTIPLIERS[1]
    elif monster_count == 2:
        multiplier = ENCOUNTER_MULTIPLIERS[2]
    elif 3 <= monster_count <= 6:
        multiplier = ENCOUNTER_MULTIPLIERS[3]
    elif 7 <= monster_count <= 14:
        multiplier = ENCOUNTER_MULTIPLIERS[7]
    else:  # 15 ou mais
        multiplier = ENCOUNTER_MULTIPLIERS[15]
    
    adjusted_xp = int(base_xp * multiplier)
    
    return {
        'base_xp': base_xp,
        'adjusted_xp': adjusted_xp,
        'multiplier': multiplier,
        'monster_count': monster_count
    }

def evaluate_difficulty(party_thresholds, adjusted_xp):
    """
    Avalia a dificuldade do encontro comparando XP ajustado com limiares do grupo.
    Args:
        party_thresholds: Dicionário retornado por calculate_party_thresholds()
        adjusted_xp: XP ajustado do encontro
    Returns:
        String: 'Easy', 'Medium', 'Hard', ou 'Deadly'
    """
    if adjusted_xp >= party_thresholds['deadly']:
        return 'Deadly'
    elif adjusted_xp >= party_thresholds['hard']:
        return 'Hard'
    elif adjusted_xp >= party_thresholds['medium']:
        return 'Medium'
    else:
        return 'Easy' # Tudo abaixo de Medium é Easy no KFC
