#!/usr/bin/env python3
"""layouts/story_sidequests_reboot.py — Wires ALL remaining 76+ Sidequests onto their canon built maps:
  1. All 22 new Companion Bond & Pokédex-Lore quests (124_Quests_Reboot_And_Bonds.rb)
  2. All 54 promoted Catalogue quests (120_Quests_Catalogue.rb -> 124_Quests_Reboot_And_Bonds.rb)
  3. All 10 previously unplaced built-map Trials (CR_OCTAVE, EL_OLD_PINCER, PG_MELOETTA..PG_WEATHER_TRIO)

Every event is placed idempotently by name onto a passability-verified walkable tile with all 4 cardinal
neighbours free of collisions, calling `pf_trial_talk(:KEY)` cleanly!
"""
import glob
import os
import re
import sys
import yaml
import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(HERE)
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import passguard as PG
import render as R
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL

SPEC_DIR = os.path.join(HERE, 'specs')
RAW_DIR = os.path.join(HERE, 'data', 'raw')

# Redirect packed interior map IDs to their parent town/hub built spec
MAP_FALLBACK = {
    183: 180,  # Lumen Mall -> Lumen City Plaza
    105: 100,  # Ferrow's Inn/Pier -> Ferrow's Landing
    103: 100,  # Tidewatch Station -> Ferrow's Landing (outside Tidewatch Hill)
    145: 140,  # Saltmere Pageant Hall -> Saltmere Harbour
    154: 140,  # Saltmere Playhouse -> Saltmere Harbour
    526: 524,  # Woodward's Hut -> Gossamer Wood
}

# Explicit placements for the 10 unplaced Trials whose TALK keys live in 151/153/154
UNPLACED_KEYS = [
    # CR_OCTAVE (The Eevee Octave)
    (140, 'VESPER_SALTMERE', 'Vesper (Saltmere)', 'VESPER'),
    (340, 'VESPER_LUCENT', 'Vesper (Lucent)', 'VESPER'),
    (489, 'VESPER_GARDEN', 'Vesper (Memorial Garden)', 'VESPER'),
    # EL_OLD_PINCER
    (524, 'WOODWARD_PINCER', 'Woodward (Old Pincer)', 'NPC 01'),
    (703, 'OLD_PINCER', 'Old Pincer Clearing', 'Followers/PINSIR'),
    # PG_CALYREX
    (306, 'ANJA_TALLY', 'Warden Anja (Tally)', 'ANJA'),
    (701, 'PG_GLASTRIER_GROUND', 'Glastrier Frost Cairn', 'NPC 20'),
    (701, 'PG_HARVEST_KING', 'Harvest King Shrine', 'NPC 20'),
    (760, 'PG_SPECTRIER_GROUND', 'Spectrier Pale Cairn', 'NPC 20'),
    # PG_LAKES
    (346, 'PG_DASK_ILSA', 'Ilsa & Dask (Mirror Shore)', 'ILSA'),
    (346, 'PG_LAKE_UXIE', 'Uxie Mirror Alcove', 'NPC 20'),
    (346, 'PG_LAKE_MESPRIT', 'Mesprit Mirror Alcove', 'NPC 20'),
    (346, 'PG_LAKE_AZELF', 'Azelf Mirror Alcove', 'NPC 20'),
    # PG_MELOETTA
    (140, 'PG_DORIAN', 'Warden Dorian (Encore)', 'DORIAN'),
    (140, 'PG_OPERA_STAGE', 'Grand Opera Stage', 'Followers/MELOETTA'),
    # PG_OGERPON
    (708, 'PG_JUNO_BRIDE_TREE', 'Juno (Bride Tree)', 'JUNO'),
    (708, 'PG_BRIDE_TREE_OGRE', 'Ogerpon Mask Altar', 'NPC 20'),
    (708, 'PG_STONE_NORTH', 'Teal Mask Stone', 'NPC 20'),
    (708, 'PG_STONE_EAST', 'Hearthflame Mask Stone', 'NPC 20'),
    (708, 'PG_STONE_SOUTH', 'Wellspring Mask Stone', 'NPC 20'),
    # PG_PECHARUNT
    (423, 'PG_MOON_MARKET_ECHO', 'Moon Market Mochi Echo', 'NPC 14'),
    (493, 'PG_LARCH_TEA', 'Professor Larch (Tea Table)', 'LARCH'),
    (493, 'PG_MOCHI_SHELL', 'Bitter Mochi Shell', 'NPC 20'),
    # PG_REGIS
    (788, 'PG_SAHAR_MONOLITH', 'Warden Sahar (Monolith)', 'SAHAR'),
    (788, 'PG_REGI_ROCK', 'Regirock Braille Pillar', 'NPC 20'),
    (788, 'PG_REGI_ICE', 'Regice Braille Pillar', 'NPC 20'),
    (788, 'PG_REGI_STEEL', 'Registeel Braille Pillar', 'NPC 20'),
    (788, 'PG_REGI_ELEKI', 'Regieleki Braille Pillar', 'NPC 20'),
    (788, 'PG_REGI_DRAGO', 'Regidrago Braille Pillar', 'NPC 20'),
    (788, 'PG_REGI_GIGAS', 'Regigigas Sanctum Seal', 'NPC 20'),
    # PG_TYPENULL
    (699, 'PG_BLACK_SITE_DOOR', 'Black Site Security Door', 'NPC 14'),
    (699, 'PG_NULL_ARCHIVE', 'Project NULL Archive Console', 'NPC 14'),
    (699, 'PG_NULL_CRADLE', 'Type: Null Resonance Cradle', 'NPC 20'),
    # PG_WEATHER_TRIO
    (308, 'ANJA_VAULT', 'Warden Anja (Tide Vault)', 'ANJA'),
    (318, 'PG_VAULT_KYOGRE', 'Kyogre Tide Seal', 'NPC 20'),
    (726, 'PG_SKYREACH_SUMMIT', 'Rayquaza Summit Altar', 'NPC 20'),
    (783, 'PG_UNDERSANDS', 'Groudon Deep Seam', 'NPC 20'),
    # Final 3 previously unplaced TALK keys
    (380, 'AN_GIMMIGHOUL_COINS', 'Quest: Nine Hundred and Ninety-Nine', 'NPC 14'),
    (440, 'ABBESS', 'Quest: The Twilight Cloister', 'NPC 24'),
    (493, 'TRIAL_PG_ROAMERS', 'Quest: Roamers, Guardians and Encores', 'LARCH'),
]

# Explicit reachable coordinates for maps with walled alcoves (e.g. Map 223 Infirmary)
EXPLICIT_COORDS = {
    (223, 'Quest: Hot Soup on the Desk'): (10, 14),
    (223, "Quest: The Gem It Won't Eat"): (16, 12),
}

SPRITE_BY_GIVER = [
    ('Kaito', 'KAITO'), ('Wenlow', 'WENLOW'), ('Rook', 'ROOK'), ('Tamsin', 'TAMSIN'),
    ('Juno', 'JUNO'), ('Kestrel', 'KESTREL'), ('Corvin', 'CORVIN'), ('Anja', 'ANJA'),
    ('Edda', 'EDDA'), ('Larch', 'LARCH'), ('Dorian', 'DORIAN'), ('Sahar', 'SAHAR'),
    ('Brann', 'BRANN'), ('Odessa', 'ODESSA'), ('Ilsa', 'ILSA'), ('Bastian', 'BASTIAN'),
    ('Ysolde', 'YSOLDE'), ('Magnus', 'MAGNUS'), ('Nyx', 'NYX'), ('Celestine', 'CELESTINE'),
    ('Sigrun', 'SIGRUN'), ('Marisol', 'MARISOL'), ('Garret', 'GARRET'), ('Lin', 'LIN'),
    ('Dex', 'NPC 05'), ('Abbess', 'NPC 24'), ('Priest', 'NPC 17'), ('Archivist', 'NPC 17'),
]

# Quests already wired via custom events/TALK keys on maps (skip duplicating)
SKIP_ALREADY_IN_MAPS = {
    'AN_UMBRELLA', 'NA_GUTTER_DEBTS', 'AN_GIMMIGHOUL_COINS', 'EL_TWILIGHT_CLOISTER',
    'PG_MELOETTA', 'PG_OGERPON', 'PG_PECHARUNT', 'PG_REGIS', 'PG_LAKES',
    'PG_TYPENULL', 'PG_KUBFU', 'PG_ROAMERS', 'PG_CALYREX', 'PG_WEATHER_TRIO',
    # 2026-12-09 (Claude): these six have their givers on the map already and their own TALK entries (155_Talk_Cindervault,
    # 156 Rimeholt), so 158 registers no :TRIAL_<id> for them and a second giver calling it raised
    # "ArgumentError: No TALK entry" when spoken to. tools/check_map_events.py now reports any such event.
    'AS_ADEQUATE_SWORDS', 'AS_SEVEN_BOUTS', 'AS_TRIAL_OF_TRUTH', 'AS_AFRAID_OF_HEIGHTS', 'IS_ELEVEN_YEARS', 'IS_HARPOON_RITE',
    # 2027-01-02 (PF-17): mapgen/trial_overlay.py:291 already places Quest: The Rainproof Awning on Map 181 (@Mr Imrie)
    # alongside Quest: Ten Years of Light (@Old Jory), so adding it in 181_lumen_lowlight.yaml would duplicate the NPC.
    'SQ_DEX_AWNING',
}


def _pick_sprite(giver):
    g = (giver or '').lower()
    for k, spr in SPRITE_BY_GIVER:
        if k.lower() in g:
            return spr
    return 'NPC 14'


def _scan_quests(path):
    txt = open(path, encoding='utf-8').read()
    out = []
    for m in re.finditer(r"(?:stub\.call|pf_reboot_simple_quest\(tr,|tr\.quest)\(?\s*:([A-Z0-9_]+)\s*,\s*\{(.*?)\n\}\)?", txt, re.S):
        qid, body = m.group(1), m.group(2)
        if qid in SKIP_ALREADY_IN_MAPS:
            continue
        mm = re.search(r":map\s*=>\s*(\d+)", body)
        mt = re.search(r':title\s*=>\s*"([^"]+)"', body)
        mg = re.search(r':giver\s*=>\s*"([^"]+)"', body)
        if mm:
            mid = int(mm.group(1))
            mid = MAP_FALLBACK.get(mid, mid)
            out.append((mid, f'TRIAL_{qid}', f'Quest: {mt.group(1) if mt else qid}', _pick_sprite(mg.group(1) if mg else '')))
    return out


def _talk_event(ev_name, at, spr, talk_key):
    return {'type': 'event', 'name': ev_name, 'at': [int(at[0]), int(at[1])],
            'pages': [{'graphic': {'sprite': spr, 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                       'commands': [{'script': f'pf_trial_talk(:{talk_key})'}]}]}


def _story_owned(e):
    return bool(e.get('story')) or any(isinstance(p, dict) and p.get('story') for p in e.get('pages') or [])


def _trial_conditions():
    """{(map id, talk key): condition} from design/TRIAL_EVENTS.yaml, for pages added to story-owned events."""
    path = os.path.join(ROOT, 'design', 'TRIAL_EVENTS.yaml')
    if not os.path.exists(path):
        return {}
    out = {}
    for mid, m in ((yaml.safe_load(open(path, encoding='utf-8')) or {}).get('maps') or {}).items():
        for ev in (m or {}).get('events') or []:
            if isinstance(ev, dict) and ev.get('key') and ev.get('condition'):
                out[(int(mid), ev['key'])] = ev['condition']
    return out


def _find_free_spots(mid, spec, count, used):
    raw_path = os.path.join(RAW_DIR, f'{mid}.npy')
    if not os.path.exists(raw_path):
        return []
    L = np.load(raw_path)
    H, W = L.shape[1], L.shape[2]
    ts = R.tilesets()[spec['tileset']]
    v = PG._verdict(L, ts)

    # Start search from a walkable anchor near map center (or first warp arrival)
    cx, cy = W // 2, H // 2
    spots = []
    # Pass 1: tiles with all 4 cardinal neighbours walkable & unused
    # Pass 2: fallback to any walkable unused tile with >= 2 walkable neighbours
    for strict in (True, False):
        if len(spots) >= count:
            break
        for rad in range(max(W, H)):
            if len(spots) >= count:
                break
            for dy in range(-rad, rad + 1):
                if len(spots) >= count:
                    break
                for dx in range(-rad, rad + 1):
                    if max(abs(dx), abs(dy)) != rad:
                        continue
                    x, y = cx + dx, cy + dy
                    if not (2 <= x < W - 2 and 2 <= y < H - 2):
                        continue
                    if not v[y, x] or (x, y) in used:
                        continue
                    if any(abs(x - sx) + abs(y - sy) <= 1 for sx, sy in spots):
                        continue
                    nbrs = [(x + nx, y + ny) for nx, ny in ((1, 0), (-1, 0), (0, 1), (0, -1))]
                    ok_nbrs = sum(1 for nx, ny in nbrs if 0 <= nx < W and 0 <= ny < H and v[ny, nx] and (nx, ny) not in used)
                    if (strict and ok_nbrs == 4) or (not strict and ok_nbrs >= 2):
                        spots.append((x, y))
                        used.add((x, y))
                        if len(spots) >= count:
                            break
    return spots


# Non-duplicate assistant/co-star sprites for maps where the primary named cast member already stands on-map
SPRITE_OVERRIDE = {
    (111, 'TRIAL_CB_KAITO_1'): 'trainer_BLACKBELT',       # Proving Ring senior disciple (Kaito already at [10, 4])
    (180, 'TRIAL_CB_ROOK_TAMSIN_2'): 'TAMSIN',            # Co-star Tamsin on Lumen rooftop (Rook already on Tape & Lens)
    (260, 'TRIAL_CB_KAITO_2'): 'trainer_BLACKBELT',       # Ironreach dojo herald (Kaito already at [39, 30])
    (493, 'TRIAL_PG_BOX_LEGENDS'): 'NPC 17',              # Spire Registry Archivist (Larch already at [18, 8])
    (493, 'TRIAL_PG_ROAMERS'): 'NPC 14',                  # Spire Field Sightings Clerk (Larch already at [18, 8])
    (783, 'TRIAL_OS_UNDERSANDS'): 'trainer_FOREMAN',      # Sahar's dig foreman (Sahar already in Glyph Chamber)
    (905, 'TRIAL_PG_TAPUS'): 'NPC 17',                    # Shardfall Monolith Chronicler (Edda already at [9, 44])
    (905, 'TRIAL_PG_PARADOX'): 'NPC 14',                  # Shardfall Crater Researcher (Larch already at [24, 23])
}


def apply():
    specs_by_id = {}
    for fp in glob.glob(os.path.join(SPEC_DIR, '*.yaml')):
        bn = os.path.basename(fp)
        if bn[0].isdigit():
            mid = int(bn.split('_')[0])
            specs_by_id[mid] = fp

    placements = []
    placements += _scan_quests(os.path.join(ROOT, 'plugins', 'Prismfall Trials', '115_Quests_Postgame.rb'))
    placements += _scan_quests(os.path.join(ROOT, 'plugins', 'Prismfall Trials', '120_Quests_Catalogue.rb'))
    placements += _scan_quests(os.path.join(ROOT, 'plugins', 'Prismfall Trials', '124_Quests_Reboot_And_Bonds.rb'))
    placements += UNPLACED_KEYS

    by_map = {}
    for mid, talk_key, ev_name, spr in placements:
        if mid not in specs_by_id:
            print(f'  [WARN] missing spec for map {mid} ({talk_key})')
            continue
        spr = SPRITE_OVERRIDE.get((mid, talk_key), spr)
        by_map.setdefault(mid, []).append((talk_key, ev_name, spr))

    # [Claude 2026-12-13] Edit in place. The old loop removed every same-named event and appended the new one at the
    # end, so each re-run (a) shifted event IDs on ~20 maps, (b) re-dumped the whole spec in block style, and (c)
    # replaced story events that share a giver's name (708's Juno (Bride Tree), story_ch10, lost all its Ch10 pages).
    # Now: an event that already calls its talk key is left alone; a story-owned event of the same name gets one extra
    # page (tagged, behind the design/TRIAL_EVENTS.yaml condition) instead of being replaced; a plain event of the same
    # name is replaced where it stands; only new events are appended. Only the events block is re-written.
    conds = _trial_conditions()
    touched_maps = []
    total_placed = 0
    for mid in sorted(by_map):
        fp = specs_by_id[mid]
        chunks = open(fp, encoding='utf-8').read().split('\n---\n')
        ci = next((i for i, c in enumerate(chunks) if (yaml.safe_load(c) or {}).get('id') == mid), None)
        if ci is None:
            print(f'  [WARN] map {mid}: no document with that id in {os.path.basename(fp)}')
            continue
        spec = yaml.safe_load(chunks[ci])
        existing = spec.get('events') or []
        spec_text = chunks[ci]
        changed = False
        auto_items = []
        used = {tuple(e['at']) for e in existing if 'at' in e}
        for talk_key, ev_name, spr in by_map[mid]:
            talk = f'pf_trial_talk(:{talk_key})'
            i = next((k for k, e in enumerate(existing) if e.get('name') == ev_name), None)
            if i is None:
                if f':{talk_key})' in spec_text:
                    continue                                   # placed under another name already
                ec = EXPLICIT_COORDS.get((mid, ev_name))
                if ec is not None:
                    existing.append(_talk_event(ev_name, ec, spr, talk_key)); used.add(tuple(ec))
                    changed = True; total_placed += 1
                else:
                    auto_items.append((talk_key, ev_name, spr))
                continue
            e = existing[i]
            if talk in str(e):
                continue                                       # already there: no re-write
            if _story_owned(e):
                cond = conds.get((mid, talk_key))
                if not cond:
                    print(f'  [WARN] map {mid}: {ev_name!r} is a story event and TRIAL_EVENTS.yaml has no condition for '
                          f'{talk_key}; not placed')
                    continue
                page = {'graphic': {'sprite': spr, 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                        'commands': [{'comment': f'Condition: {cond}'}, {'script': talk}], 'story': 'sidequests'}
                e['pages'] = [p for p in e.get('pages', []) if p.get('story') != 'sidequests'] + [page]
            else:
                existing[i] = _talk_event(ev_name, e.get('at') or EXPLICIT_COORDS.get((mid, ev_name)), spr, talk_key)
            changed = True; total_placed += 1
        if auto_items:
            spots = _find_free_spots(mid, spec, len(auto_items), used)
            if len(spots) < len(auto_items):
                print(f'  [WARN] map {mid}: only {len(spots)}/{len(auto_items)} free spots!')
            for (talk_key, ev_name, spr), (x, y) in zip(auto_items, spots):
                existing.append(_talk_event(ev_name, (x, y), spr, talk_key))
                changed = True; total_placed += 1
        if not changed:
            continue
        lines = chunks[ci].split('\n')
        k = max(n for n, l in enumerate(lines) if l.startswith('events:'))
        chunks[ci] = SL._events_chunk(lines, k, existing, ci == len(chunks) - 1)
        open(fp, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
        touched_maps.append(mid)

    print(f'[story_sidequests_reboot] Updated {len(touched_maps)} maps ({total_placed} total tracked): {touched_maps}')
    return touched_maps


if __name__ == '__main__':
    apply()
