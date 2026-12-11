#!/usr/bin/env python3
"""Extract display names (species, forms, moves, abilities, items, TMs, trainer types, fields) to names.json."""
import json
import os
import re
import yaml
from paths import repo, base_pbs, tmp


def parse_names(path, key='Name'):
    out = {}
    if not os.path.exists(path):
        return out
    cur = None
    for line in open(path, encoding='utf-8-sig'):
        m = re.match(r'^\[([A-Za-z0-9_]+)(?:,\d+)?\]', line)
        if m:
            cur = m.group(1)
            continue
        if cur and line.startswith(key + ' ='):
            out.setdefault(cur, line.split('=', 1)[1].strip())
    return out


def parse_forms(path):
    forms = {}
    if not os.path.exists(path):
        return forms
    cur = None
    for line in open(path, encoding='utf-8-sig'):
        m = re.match(r'^\[(\w+),(\d+)\]', line)
        if m:
            cur = '%s_%s' % (m.group(1), m.group(2))
            continue
        m = re.match(r'^FormName\s*=\s*(.+)$', line.strip())
        if m and cur:
            forms[cur] = m.group(1).strip()
    return forms


def main():
    n = {
        'species': parse_names(base_pbs('pokemon.txt')),
        'forms': parse_forms(base_pbs('pokemon_forms.txt')),
        'moves': parse_names(base_pbs('moves.txt')),
        'abilities': parse_names(base_pbs('abilities.txt')),
        'items': parse_names(base_pbs('items.txt')),
    }
    for f in ('items_fields.txt', 'items_zpower.txt', 'items_relics.txt'):
        n['items'].update(parse_names(repo('pbs', f)))
    if os.path.exists(base_pbs('items_prismfall.txt')):
        n['items'].update(parse_names(base_pbs('items_prismfall.txt')))
    n['moves'].update(parse_names(repo('pbs', 'moves_zpower.txt')))
    n['ttypes'] = parse_names(base_pbs('trainer_types.txt'))
    n['ttypes'].update(parse_names(repo('pbs', 'trainer_types.txt')))

    tm = parse_names(base_pbs('items.txt'), 'Move')
    n['tm_moves'] = {
        k: n['moves'].get(v, v)
        for k, v in tm.items()
        if k.startswith(('TM', 'HM', 'TR'))
    }

    fd = yaml.safe_load(open(repo('design', 'FIELD_DEFAULTS.yaml'), encoding='utf-8'))
    n['fields'] = {str(k): v.get('field') for k, v in fd['maps'].items()}
    n['fieldstage'] = {str(k): v.get('stage') for k, v in fd['maps'].items() if v.get('stage')}
    n['fieldwild'] = {str(k): v.get('wild') for k, v in fd['maps'].items() if v.get('wild')}

    # Map display names: design/maps.json + known extra built maps
    maps_data = json.load(open(repo('design', 'maps.json'), encoding='utf-8'))['maps']
    map_names = {str(m['id']): m['name'] for m in maps_data}
    extra_names = {
        '111': 'Accord Proving Ring',
        '126': 'Briarwick Lantern House',
        '148': 'Saltmere Lantern House',
        '168': 'The Net Loft',
        '264': 'The Reliquary',
        '265': 'Old Aurel Shafts',
        '315': 'Rimeholt Gym - The Sounding',
        '316': 'Rimeholt Gym - Under-Ice Grotto',
        '318': 'Whalebone Keep - Ice Vault Depths',
        '374': "Cragholm Gym - Bastian's Seam",
        '408': 'Cogsworth Clock Tower',
        '434': 'Underveil Gym - The Ledger',
        '931': 'The Caravan Well',
        '951': 'Meridian Service Lifts',
        '952': 'Meridian Plate Vault',
        '960': 'The Ledger Hall',
        '961': 'Glassed Orchard - Ruin',
        '962': 'Aurelia - Gilded Chain Foundry',
        '963': 'Crownhaven - Ruined Crown',
        '990': 'Test Arena',
    }
    for k, v in extra_names.items():
        map_names.setdefault(k, v)
    n['map_names'] = map_names

    # Ensure Map 111 default field is recorded as COLOSSEUM if absent
    n['fields'].setdefault('111', 'COLOSSEUM')
    n['fields'].setdefault('434', 'NEW_MOON')
    n['fields'].setdefault('374', 'CRYSTAL_CAVERN')
    n['fields'].setdefault('315', 'FROZEN_LAKE')
    n['fields'].setdefault('316', 'FROZEN_LAKE')
    n['fields'].setdefault('318', 'FROZEN_LAKE')

    out_path = tmp('names.json')
    json.dump(n, open(out_path, 'w', encoding='utf-8'))
    print('names.json:', {k: len(v) for k, v in n.items() if isinstance(v, dict)})


if __name__ == '__main__':
    main()
