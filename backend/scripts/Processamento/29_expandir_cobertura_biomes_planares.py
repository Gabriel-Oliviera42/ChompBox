# biomas planares raros não são categoria ruim, é cobertura incompleta -- elementais/gênios/demônios
# só tinham o "onde encontrar no mundo material", faltava o plano de origem. Adiciono sem remover nada.
import os
import json

dir_script = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(dir_script, '..', '..', 'data', 'monsters_bank.json')
LOG = os.path.join(dir_script, '..', '..', 'logs', 'biomes_planares_expandido_log.txt')

with open(BANK, encoding='utf-8') as f:
    monsters = json.load(f)

def tem_bioma(m, base):
    return any(b.rstrip('+-*') == base for b in (m.get('biomes') or []))

def adicionar_bioma(m, base, log):
    if not tem_bioma(m, base):
        m.setdefault('biomes', []).append(f'{base}-')
        log.append(f"{m['name']}: + {base}-")

# checado nome a nome, não é regra cega por type_base inteiro
PLANO_AR = {'Air Elemental', 'Air Elemental Myrmidon', 'Air Totem Elemental', 'Djinni', 'Elder Tempest'}
PLANO_TERRA = {'Earth Elemental', 'Earth Elemental Myrmidon', 'Earth Totem Elemental', 'Dao',
               'Galeb Duhr', 'Xorn', 'Ogrémoch'}
PLANO_FOGO = {'Fire Elemental', 'Fire Elemental Myrmidon', 'Salamander', 'Salamander Fire Snake',
              'Salamander Inferno Master', 'Azer', 'Azer Pyromancer', 'Azer Sentinel', 'Efreeti',
              'Magmin', 'Magma Mephit', 'Imix', 'Firenewt Warlock of Imix', 'Firenewt Warrior'}
PLANO_AGUA = {'Water Elemental', 'Water Elemental Myrmidon', 'Water Weird', 'Marid',
              'Elemental da Água', 'Weird da Água', 'Olhydra'}

log = []
for m in monsters:
    nome = m['name']
    if nome in PLANO_AR:
        adicionar_bioma(m, 'Plano Elemental do Ar', log)
    if nome in PLANO_TERRA:
        adicionar_bioma(m, 'Plano Elemental da Terra', log)
    if nome in PLANO_FOGO:
        adicionar_bioma(m, 'Plano Elemental do Fogo', log)
    if nome in PLANO_AGUA:
        adicionar_bioma(m, 'Plano Elemental da Água', log)

    # convenção D&D: demônio (caótico) = Abismo, diabo (leal) = Inferno
    if 'Corruptor' in (m.get('type_base') or []):
        if m.get('alignment') == 'Caótico e Mau':
            adicionar_bioma(m, 'Abismo', log)
        elif m.get('alignment') == 'Leal e Mau':
            adicionar_bioma(m, 'Inferno', log)

with open(BANK, 'w', encoding='utf-8') as f:
    json.dump(monsters, f, ensure_ascii=False, indent=2)

with open(LOG, 'w', encoding='utf-8') as f:
    f.write('# Expansão de cobertura de biomas planares\n\n')
    f.write(f'Total de adições: {len(log)}\n\n')
    f.write('\n'.join(log) + '\n')

print(f'Total de adições: {len(log)}')
print(f'Log: {LOG}')
