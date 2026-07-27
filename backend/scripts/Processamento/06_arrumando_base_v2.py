import os
import json

# Variáveis Globais
dir_script = os.path.dirname(os.path.abspath(__file__))
caminho_entrada = os.path.join(dir_script, '..', '..', 'data', 'monsters_step1_validated_v2.json')
caminho_saida = os.path.join(dir_script, '..', '..', 'data', 'monsters_step1_corrected.json')

# Dicionários de Correções Manuais
CORRECOES_ARMOR_CLASS = {
    "Strahd's Animated Armor": 18,
    "Szoldar Szoldarovich": 13,
    "The Abbot": 15,
    "The Mad Mage of Mount Baratok": 17,
    "Thornboldt \"Thorn\" Durst": 13,
    "Four-Armed Troll": 15,
    "Frulam Mondath": 15,
    "Golden Stag": 17,
    "Guard Drake": 14,
    "Jamna Gleamsilver": 14,
    "Elder Tempest": 19,
    "Enchanter Wizard": 12,
    "Evoker Wizard": 12,
    "Female Steeder": 14,
    "Fire Elemental Myrmidon": 18,
    "Steel Predator": 21,
    "Stone Cursed": 17,
    "Stone Defender": 18,
    "Summer Eladrin": 15,
    "Sword Wraith Commander": 17,
    "Tomb Guardian": 16,
    "Tyrannosaurus Zombie": 11,
    "Valindra Shadowmantle": 17,
    "Star Angler": 16,
    "Deathpact Angel": 18,
    "Mind Drinker Vampire": 16,
    "Verbeeg Longstrider": 14,
    "Vellynne Harpell": 15,
    "Tri-flower Frond": 10,
    "Volothamp \"Volo\" Geddarm": 14,
    "Strahd, Master of Death House": 17,
    "Tasha the Witch": 16,
    "Teremini Nightsedge": 15,
    "Umberto Noblin": 13,
    "Lawmage": 16,
    "Lazav": 19,
    "Master of Cruelties": 18,
    "Telepathic Pentacle": 14,
    "Tomb Tapper": 20,
    "Tribal Warrior Spore Servant": 11
}

CORRECOES_CHALLENGE_RATING = {
    "Golden Stag": "2",
    "Mev Flintknapper": "1/4",
    "Vizeran DeVir": "14",
    "Xazax the Eyemonger": "13",
    "Psionic Shambling Mound": "6",
    "Obmi": "5",
    "Ogre Skeleton": "2",
    "Y": "5",
    "Rhundorth": "4"
}

CORRECOES_TAMANHO = {
    "Phaerimm Elder": "Grande",
    "Daemogoth": "Enorme"
}

# Função Principal
def corrigir_monstros():
    with open(caminho_entrada, 'r', encoding='utf-8') as file:
        monsters = json.load(file)

    for monster in monsters:
        name = monster.get('name', '').strip()

        if name in CORRECOES_ARMOR_CLASS:
            monster['armor_class'] = CORRECOES_ARMOR_CLASS[name]

        if name in CORRECOES_CHALLENGE_RATING:
            monster['challenge_rating'] = CORRECOES_CHALLENGE_RATING[name]

        if name in CORRECOES_TAMANHO:
            monster['size'] = [CORRECOES_TAMANHO[name]]

    with open(caminho_saida, 'w', encoding='utf-8') as file:
        json.dump(monsters, file, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    corrigir_monstros()