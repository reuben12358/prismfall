#!/usr/bin/env python3
"""mapgen/tools/place_kit_items.py — Place missing Mega Stones, WORLD.md §6 Field TMs,
Sitrus/Lum/Leppa Berry plants, and Act II/III Leftovers & Life Orb (REVIEW.md #20).

Uses idempotent tagged storylayer patches (`tag='kit_items'`) so it preserves all
existing map events, road puzzles, and story layers without disturbing Wave 3/5 raw art,
then rebuilds only the touched maps into maps_out/Data/MapNNN.rxdata.

Usage:
    python3 mapgen/tools/place_kit_items.py
"""
import copy
import glob
import os
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAPGEN = os.path.join(ROOT, 'mapgen')
LAY_DIR = os.path.join(MAPGEN, 'layouts')
SPEC_DIR = os.path.join(MAPGEN, 'specs')
OUT_DIR = os.path.join(ROOT, 'maps_out', 'Data')

sys.path.insert(0, MAPGEN)
sys.path.insert(0, LAY_DIR)

import build as B
import puzzles
import render as R
import rmarshal as M
import storylayer as SL
import trial_overlay

TAG = 'kit_items'


def spec_fname_for(mid):
    matches = sorted(glob.glob(os.path.join(SPEC_DIR, f'{mid}_*.yaml')))
    if not matches:
        raise FileNotFoundError(f'No spec found for map {mid}')
    return os.path.basename(matches[0])


def _mega_stone_ev(name, at, stone_sym, badges_req, found_text=None, hidden=False):
    """Canonical Mega Stone event matching 001_Mega_Config.rb & road_kit.rb badge detection."""
    call = (f'pf_mega_stone(:{stone_sym}, "{found_text}")'
            if found_text else f'pf_mega_stone(:{stone_sym})')
    script = (
        f'if $player.badge_count >= {badges_req}\n'
        f'  got = if defined?(pf_mega_stone)\n'
        f'    {call}\n'
        f'  else\n'
        f'    pbReceiveItem(:{stone_sym})\n'
        f'  end\n'
        f'  pbSetSelfSwitch(@event_id, "A", true) if got\n'
        f'else\n'
        f'  pbMessage(_INTL("A faint prismatic warmth lingers here, too faint to draw out yet."))\n'
        f'end'
    )
    p1 = {
        'trigger': 'action',
        'move': 'fixed',
        'commands': [{'script': script}],
    }
    if not hidden:
        p1['graphic'] = {'sprite': 'Object ball', 'dir': 'down'}
    p2 = {
        'cond': {'self': 'A'},
        'trigger': 'action',
        'move': 'fixed',
        'commands': [],
    }
    return {'type': 'event', 'name': name, 'at': [int(at[0]), int(at[1])], 'pages': [p1, p2]}


def _item_ev(name, at, item_sym, hidden=False):
    ev = {'type': 'item', 'name': name, 'at': [int(at[0]), int(at[1])], 'item': item_sym}
    if hidden:
        ev['hidden'] = True
    return ev


def _berry_ev(name, at, berry_sym, count=2):
    return {'type': 'berry', 'name': name, 'at': [int(at[0]), int(at[1])], 'berry': berry_sym, 'count': count}


# Every item placement verified on open walkable tiles with >=2 free neighbors & 0 collisions:
KIT_PLACEMENTS = {
    # 4 Missing Mega Stones (plugins/Prismfall Mega/001_Mega_Config.rb)
    524: [
        _mega_stone_ev(
            'Mega Stone: HERACRONITE', (80, 83), 'HERACRONITE', 16,
            found_text='A blue stone is grown into the bark, where two horns once locked.',
            hidden=True,
        ),
    ],
    870: [
        _mega_stone_ev(
            'Mega Stone: BLAZIKENITE', (43, 18), 'BLAZIKENITE', 17,
            found_text='Warm beneath the cold soot of the gate brazier, a fiery Mega Stone glows.',
            hidden=True,
        ),
    ],
    905: [
        _mega_stone_ev('Mega Stone: LATIASITE', (21, 8), 'LATIASITE', 18, hidden=False),
        _mega_stone_ev('Mega Stone: LATIOSITE', (27, 9), 'LATIOSITE', 18, hidden=False),
    ],

    # 5 Missing WORLD.md §6 Field TMs + Act II Leftovers + Act III Life Orb
    608: [
        _item_ev('Field TM24 Thunderbolt', (46, 22), 'TM24'),
        _item_ev('Item Lowlight Leftovers', (14, 26), 'LEFTOVERS'),
    ],
    768: [
        _item_ev('Field TM04 Calm Mind', (32, 16), 'TM04'),
        _item_ev('Item Dreaming Quarter Life Orb', (14, 36), 'LIFEORB'),
    ],
    808: [
        _item_ev('Field TM61 Will-O-Wisp', (34, 21), 'TM61'),
    ],
    864: [
        _item_ev('Field TM02 Dragon Claw', (24, 11), 'TM02'),
    ],
    483: [
        _item_ev('Field TM15 Hyper Beam', (53, 36), 'TM15'),
    ],

    # Missing Sitrus / Lum / Leppa Berry Plants on Act I & II Roads (REVIEW.md #20 item 1)
    527: [
        _berry_ev('Kit Berry Plant: Sitrus (Lacecliff)', (110, 26), 'SITRUSBERRY', 2),
    ],
    528: [
        _berry_ev('Kit Berry Plant: Leppa (Marram)', (70, 34), 'LEPPABERRY', 2),
    ],
    540: [
        _berry_ev('Kit Berry Plant: Sitrus (Thistledown)', (64, 34), 'SITRUSBERRY', 2),
    ],
    552: [
        _berry_ev('Kit Berry Plant: Lum (Dyers Ford)', (44, 45), 'LUMBERRY', 2),
    ],
    566: [
        _berry_ev('Kit Berry Plant: Lum (Spinners Rise)', (44, 60), 'LUMBERRY', 2),
    ],
    633: [
        _berry_ev('Kit Berry Plant: Leppa (Gutterfall)', (29, 40), 'LEPPABERRY', 2),
    ],
}


def main():
    for mid, evs in sorted(KIT_PLACEMENTS.items()):
        fname = spec_fname_for(mid)
        total = SL.patch(fname, mid, evs, tag=TAG)
        print(f'Patched {fname} (Map {mid}): +{len(evs)} kit item(s) -> {total} events total')

    print('Rebuilding all 14 kit-item maps...')
    tsets = R.tilesets()
    targets = set(KIT_PLACEMENTS.keys())
    specs = []
    for f in sorted(glob.glob(os.path.join(SPEC_DIR, '*.yaml'))):
        for s in yaml.load_all(open(f, encoding='utf-8'), Loader=yaml.CSafeLoader):
            if s:
                s['_file'] = os.path.basename(f)
                specs.append(s)
    for mod in puzzles.modules():
        for mid, evs in getattr(mod, 'EVENTS', {}).items():
            for s in specs:
                if s['id'] == mid:
                    s.setdefault('events', [])
                    s['events'] = list(s['events']) + copy.deepcopy(evs)
    trial_overlay.apply(specs, B.cell_passable, tsets)
    ctx = B.Ctx()
    for s in specs:
        B.prepare(s, ctx)
    for s in specs:
        if s['id'] not in targets:
            continue
        m = B.build_map(s, ctx)
        out = os.path.join(OUT_DIR, 'Map%03d.rxdata' % s['id'])
        M.dump_file(m, out)
        m2 = M.load_file(out)
        assert m2.width == m.width and len(m2.events) == len(m.events)
        print(f'built {s["id"]:3d} {s["name"]:<34} {m.width}x{m.height} events={len(m.events)}')


if __name__ == '__main__':
    main()
