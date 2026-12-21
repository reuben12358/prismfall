#!/usr/bin/env python3
"""mapgen/tools/wave1a_pokecenters.py — Wave 1A: Fix Broken/Void PCs & Shatter the PC Clone Army (19 Maps).

Upgrades ALL 19 broken/void/cloned Pokémon Centers in-place while preserving 100% of:
  - Story NPCs, dialogue, Gale Post quests (`121` gale1/gale2/CH2_MATRIARCH_DONE), Vigil Siege actors (`771`)
  - Custom Nurse Joy text & `$player.party_count == 0` prepends (`101`, `121`)
  - Exact link IDs (`FL_PC`, `BW_PC`, `CD_PC`, `C400_PC`, `C420_PC`, `C460_PC`, `T630_PC`..`T890_PC`),
    HealingSpot, MapPosition, BGM, and sibling docs inside multi-doc YAML files (`101`, `121`)!

Targets:
  3 Broken / Void PCs:
    - 101 Ferrow's Landing PC (20x17 41% void -> 21x16 seaside_hearth, 0px void)
    - 121 Briarwick PC        (20x17 41% void -> 21x16 weavers_conservatory/briarwick, 0px void)
    - 611 Copperdune PC       (15x11 <16x12!  -> 21x16 desert_oasis, 0px void)
  3 Major-City Clone/Upgrade PCs:
    - 401 Cogsworth PC        (25x18 clockwork_foundry — breaks 100% clone w/ 261 Ironreach!)
    - 421 Underveil PC        (25x18 noir_velvet_vault — breaks 100% clone w/ 241 Cindervault!)
    - 461 Wyrmrest PC         (21x16 -> 25x18 dragon_citadel — Flagship Gym 18 Dragon Sanctuary!)
  13 Minor-Town Clone-Army PCs (each given a distinct layout/variant & hero zone!):
    - 631 Charwell            (outpost_hall / charwell)
    - 651 Scaldwater          (onsen_pavilion / scaldwater)
    - 671 Glasswake           (onsen_pavilion / glasswake)
    - 691 Lanternroot         (weavers_conservatory / lanternroot)
    - 711 Snowbriar           (outpost_hall / snowbriar)
    - 731 Anchorhold          (seaside_hearth / anchorhold)
    - 751 Verdigris           (outpost_hall / verdigris)
    - 754 Glassmere           (onsen_pavilion / glassmere)
    - 771 Vigil               (outpost_hall / vigil)
    - 831 Midstair            (outpost_hall / midstair)
    - 851 Mothwell            (weavers_conservatory / mothwell)
    - 871 Thornwatch          (outpost_hall / thornwatch)
    - 891 Pilgrim's Rest      (outpost_hall / pilgrims_rest)
"""
import copy
import glob
import os
import sys

import numpy as np
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAPGEN = os.path.join(ROOT, 'mapgen')
LAY_DIR = os.path.join(MAPGEN, 'layouts')
SPEC_DIR = os.path.join(MAPGEN, 'specs')
RAW_DIR = os.path.join(MAPGEN, 'data', 'raw')
for p in (MAPGEN, LAY_DIR):
    if p not in sys.path:
        sys.path.insert(0, p)

import pckit


def _dump_yaml(spec, header):
    clean = {k: v for k, v in spec.items() if not k.startswith('_')}
    body = yaml.safe_dump(
        clean,
        sort_keys=False,
        default_flow_style=None,
        width=160,
        allow_unicode=True,
    )
    return header + body


def _patch_multidoc_first(filename, map_id, spec, header):
    path = os.path.join(SPEC_DIR, filename)
    orig_raw = open(path, encoding='utf-8').read()
    parts = orig_raw.split('\n---\n')
    assert len(parts) >= 2, f'{filename}: expected multi-doc YAML'
    first = yaml.load(parts[0], Loader=yaml.CSafeLoader)
    assert first and first.get('id') == map_id, f'{filename}: doc 0 id mismatch'
    orig_siblings = list(parts[1:])
    new_doc0 = _dump_yaml(spec, header).rstrip('\n')
    with open(path, 'w', encoding='utf-8') as f:
        f.write('\n---\n'.join([new_doc0] + orig_siblings))
    recheck = open(path, encoding='utf-8').read().split('\n---\n')
    assert len(recheck) == len(parts) and recheck[1:] == orig_siblings


def _write_single(filename, spec, header):
    path = os.path.join(SPEC_DIR, filename)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(_dump_yaml(spec, header))


def _first_script(ev):
    pages = ev.get('pages') or []
    if not pages:
        return None
    cmds = pages[0].get('commands') or []
    for c in cmds:
        if isinstance(c, dict) and 'script' in c:
            return c['script']
    return None


def _build_101():
    """101: Ferrow's Landing Pokémon Center (21x16 Seaside Hearth Lodge, 0px void!)."""
    orig = next(yaml.load_all(open(os.path.join(SPEC_DIR, '101_ferrows_landing_interiors.yaml')), Loader=yaml.CSafeLoader))
    nurse_te = [t for t in orig['take_events'] if t['name'] == 'Nurse'][0]
    trainer_ev = [e for e in orig['events'] if e.get('name') == 'Trainer at PC'][0]

    anc = pckit.pc_anchors('town', 'seaside_hearth')
    s0, s1, s2 = anc['npc_spots']
    t_copy = copy.deepcopy(trainer_ev)
    t_copy['at'] = list(s0)

    L, sp = pckit.build_grand_pc(
        101, "Ferrow's Landing Pokémon Center",
        theme='ebbmouth', size='town', layout='seaside_hearth',
        exit_to='FL_PC', parent=100,
        healing_spot=orig['metadata']['HealingSpot'],
        map_position=orig['metadata']['MapPosition'],
        has_mart=False,
        npc_specs=[],
        nurse_prepend=nurse_te.get('prepend'),
        nurse_replace_text=nurse_te.get('replace_text'),
        screen_ruby=(
            'pbMessage(_INTL("ACCORD BROADCAST — Ferrow\'s Landing Harbour: Coastal ferry schedules steady. '
            'Professor Larch\'s Tidewatch Station sits along the west headland."))'
        ),
        board_ruby=(
            'pbMessage(_INTL("WARDENS\' CIRCULAR — Ferrow\'s Landing: North road leads through Gossamer Wood to Briarwick. '
            'Heal your partner and grab Potions at the Mart before leaving town!"))'
        ),
        extra_events=[
            t_copy,
            pckit._make_npc('Harbour Deckhand', s1, 'NPC 20', 'left', [
                "Deckhand: Pull up by the timber hearth after a salty crossing — best oak floor in Elowen's south harbour.",
            ]),
        ],
        tone=orig.get('tone', [10, 4, -10, 0]),
        verify=True,
    )
    np.save(os.path.join(RAW_DIR, '101.npy'), L.astype(np.int16))
    _patch_multidoc_first(
        '101_ferrows_landing_interiors.yaml', 101, sp,
        "# Ferrow's Landing interiors (101: Wave 1A Bespoke Seaside Hearth Lodge 21x16 via pckit.py; 102-108 preserved byte-identical).\n",
    )
    return 101, sp['_verify']


def _build_121():
    """121: Briarwick Pokémon Center (21x16 Weavers' Conservatory Lodge, 0px void!)."""
    orig = next(yaml.load_all(open(os.path.join(SPEC_DIR, '121_briarwick_interiors.yaml')), Loader=yaml.CSafeLoader))
    nurse_te = [t for t in orig['take_events'] if t['name'] == 'Nurse'][0]
    by_name = {e.get('name'): copy.deepcopy(e) for e in orig['events'] if e.get('name')}

    anc = pckit.pc_anchors('town', 'weavers_conservatory', variant='briarwick')
    s0, s1, s2 = anc['npc_spots']
    t1 = by_name['Trainer']; t1['at'] = list(s0)
    t2 = by_name['Trainer 2']; t2['at'] = list(s1)
    gale = by_name['Gale Post desk']
    # Sits squarely on the solid SCHOLAR_DESK_A base at (5, 6) — reachable from (5, 7)!
    gale['at'] = [5, 6]

    L, sp = pckit.build_grand_pc(
        121, 'Briarwick Pokémon Center',
        theme='verdance', size='town', layout='weavers_conservatory', variant='briarwick',
        exit_to='BW_PC', parent=120,
        healing_spot=orig['metadata']['HealingSpot'],
        map_position=orig['metadata']['MapPosition'],
        has_mart=False,
        npc_specs=[],
        nurse_prepend=nurse_te.get('prepend'),
        nurse_replace_text=nurse_te.get('replace_text'),
        screen_ruby=(
            'pbMessage(_INTL("ACCORD BROADCAST — Briarwick Loomhouse Quarter: Silk harvest weaving underway. '
            'Warden Tamsin welcomes Accord challengers at the Loomhouse."))'
        ),
        board_ruby=(
            'pbMessage(_INTL("WARDENS\' CIRCULAR — Briarwick Post: Check the Gale Post writing desk by the west bay for dispatches from Tidewatch Station!"))'
        ),
        extra_events=[t1, t2, gale],
        tone=orig.get('tone', [8, 6, -8, 0]),
        verify=True,
    )
    np.save(os.path.join(RAW_DIR, '121.npy'), L.astype(np.int16))
    _patch_multidoc_first(
        '121_briarwick_interiors.yaml', 121, sp,
        "# Briarwick interiors (121: Wave 1A Bespoke Weavers' Conservatory Lodge 21x16 via pckit.py; 122-127 preserved byte-identical).\n",
    )
    return 121, sp['_verify']


def _build_611():
    """611: Copperdune Pokémon Center (15x11 BROKEN -> 21x16 Desert Oasis Relay!)."""
    orig = yaml.load(open(os.path.join(SPEC_DIR, '611_copperdune_pc.yaml')), Loader=yaml.CSafeLoader)
    anc = pckit.pc_anchors('town', 'desert_oasis')
    t0, t1, t2 = anc['npc_spots']
    npcs = [copy.deepcopy(e) for e in orig['events'] if e.get('type') == 'event']
    for ev, spot in zip(npcs, (t0, t1, t2)):
        ev['at'] = list(spot)

    L, sp = pckit.build_grand_pc(
        611, 'Copperdune Pokémon Center',
        theme='duneholt', size='town', layout='desert_oasis',
        exit_to='CD_PC', parent=610,
        healing_spot=orig['metadata']['HealingSpot'],
        map_position=orig['metadata']['MapPosition'],
        has_mart=False,
        npc_specs=[],
        screen_ruby=(
            'pbMessage(_INTL("ACCORD BROADCAST — Copperdune Relay: Sand-runner caravans departing north along the Rib Road at dusk. '
            'Carry Burn Heals and Escape Ropes across the Brass Dunes."))'
        ),
        board_ruby=(
            'pbMessage(_INTL("WARDENS\' CIRCULAR — Copperdune Post: Duneholt lies north along the Rib Road; '
            'Candle Down and Lumen lie south across the Brass Dunes."))'
        ),
        extra_events=npcs,
        tone=[12, 6, -8, 0],
        verify=True,
    )
    np.save(os.path.join(RAW_DIR, '611.npy'), L.astype(np.int16))
    _write_single(
        '611_copperdune_pc.yaml', sp,
        '# GENERATED by mapgen/tools/wave1a_pokecenters.py (pckit.py): Copperdune Desert Relay PC (21x16, TS 34, 0px void).\n',
    )
    return 611, sp['_verify']


def _rebuild_from_existing(mid, theme, size, layout, variant=None, tone_override=None):
    sp_path = sorted(glob.glob(os.path.join(SPEC_DIR, f'{mid}_*.yaml')))[0]
    sp_name = os.path.basename(sp_path)
    orig = yaml.load(open(sp_path), Loader=yaml.CSafeLoader)
    exits = [e for e in orig.get('events', []) if e.get('type') in ('exit', 'warp', 'door')]
    exit_link = exits[0]['link'] if exits and 'link' in exits[0] else exits[0]['to']
    non_exits = [copy.deepcopy(e) for e in orig.get('events', []) if e.get('type') not in ('exit', 'warp', 'door')]

    # Classify existing events cleanly: screen, board, rest benches, NPCs, cutscene actors (at y=0)
    screen_ev = None
    board_ev = None
    bench_evs = []
    npc_evs = []
    cutscene_evs = []

    for ev in non_exits:
        nm = ev.get('name', '')
        at = ev.get('at', [0, 0])
        pg0 = (ev.get('pages') or [{}])[0]
        has_sprite = bool((pg0.get('graphic') or {}).get('sprite'))
        if at[1] == 0:
            cutscene_evs.append(ev)
        elif has_sprite:
            npc_evs.append(ev)
        elif any(k in nm.lower() for k in ('bench', 'divan', 'sofa')):
            bench_evs.append(ev)
        elif any(k in nm.lower() for k in ('board', 'notice', 'circular')) and board_ev is None and screen_ev is not None:
            board_ev = ev
        elif any(k in nm.lower() for k in ('screen', 'monitor', 'broadcast', 'circular')) and screen_ev is None:
            screen_ev = ev
        elif board_ev is None:
            board_ev = ev
        else:
            cutscene_evs.append(ev)

    anc = pckit.pc_anchors(size, layout=layout, variant=variant)
    spots = anc['npc_spots']
    placed_extra = []
    for idx, ev in enumerate(npc_evs):
        ev['at'] = list(spots[idx % len(spots)])
        placed_extra.append(ev)
    for ev in cutscene_evs:
        placed_extra.append(ev)

    screen_name = screen_ev['name'] if screen_ev else 'Accord Broadcast Screen'
    screen_ruby = _first_script(screen_ev) if screen_ev else None
    board_name = board_ev['name'] if board_ev else 'Wardens Circular Board'
    board_ruby = _first_script(board_ev) if board_ev else None
    rest_names = (
        bench_evs[0]['name'] if len(bench_evs) >= 1 else 'Guest Rest Bench W',
        bench_evs[1]['name'] if len(bench_evs) >= 2 else 'Guest Rest Bench E',
    )
    rest_ruby = _first_script(bench_evs[0]) if bench_evs else None

    L, sp = pckit.build_grand_pc(
        mid, orig['name'],
        theme=theme, size=size, layout=layout, variant=variant,
        exit_to=exit_link,
        parent=orig.get('parent'),
        healing_spot=orig.get('metadata', {}).get('HealingSpot', True),
        map_position=orig.get('metadata', {}).get('MapPosition'),
        has_mart=False,
        npc_specs=[],
        screen_name=screen_name,
        screen_ruby=screen_ruby,
        board_name=board_name,
        board_ruby=board_ruby,
        rest_names=rest_names,
        rest_ruby=rest_ruby,
        extra_events=placed_extra,
        tone=tone_override if tone_override is not None else orig.get('tone'),
        bgm=orig.get('bgm', 'Poke Center'),
        verify=True,
    )
    np.save(os.path.join(RAW_DIR, f'{mid}.npy'), L.astype(np.int16))
    _write_single(
        sp_name, sp,
        f'# GENERATED by mapgen/tools/wave1a_pokecenters.py (pckit.py {layout}/{variant or size}): {mid} {orig["name"]}.\n',
    )
    return mid, sp['_verify']


def main():
    results = []
    results.append(_build_101())
    results.append(_build_121())
    results.append(_build_611())

    # Major cities (25x18) — break 401<->261, 421<->241, promote 461 Wyrmrest to Flagship 25x18!
    city_plan = [
        (401, 'cogsworth', 'capital', 'clockwork_foundry', None, [4, 2, -4, 4]),
        (421, 'underveil', 'capital', 'noir_velvet_vault', None, [-12, -10, 6, 4]),
        (461, 'cindervault', 'capital', 'dragon_citadel', None, [10, 2, -8, 0]),
    ]
    # 13 minor-town PCs (21x16) — shatter the clone army with unique layouts & hero zones!
    town_plan = [
        (631, 'cindervault', 'town', 'outpost_hall', 'charwell', [10, 4, -8, 0]),
        (651, 'saltmere', 'town', 'onsen_pavilion', 'scaldwater', [6, 4, 2, 0]),
        (671, 'zenith', 'town', 'onsen_pavilion', 'glasswake', [2, 4, 8, 0]),
        (691, 'verdance', 'town', 'weavers_conservatory', 'lanternroot', [-4, 6, -4, 0]),
        (711, 'rimeholt', 'town', 'outpost_hall', 'snowbriar', [10, 4, -10, 0]),
        (731, 'ebbmouth', 'town', 'seaside_hearth', 'anchorhold', [4, 2, -2, 0]),
        (751, 'verdance', 'town', 'outpost_hall', 'verdigris', [-2, 6, 2, 0]),
        (754, 'skyreach', 'town', 'onsen_pavilion', 'glassmere', [2, 2, 10, 0]),
        (771, 'cogsworth', 'town', 'outpost_hall', 'vigil', [2, 0, -4, 4]),
        (831, 'frontier', 'town', 'outpost_hall', 'midstair', [8, 4, -6, 0]),
        (851, 'underveil', 'town', 'weavers_conservatory', 'mothwell', [-6, -4, 4, 2]),
        (871, 'frontier', 'town', 'outpost_hall', 'thornwatch', [8, 4, -8, 0]),
        (891, 'lucent', 'town', 'outpost_hall', 'pilgrims_rest', [6, 4, 8, 0]),
    ]
    for mid, theme, size, layout, variant, tone in city_plan + town_plan:
        results.append(_rebuild_from_existing(mid, theme, size, layout, variant, tone))

    print(f'\n=== WAVE 1A POKÉMON CENTERS REBUILT & VERIFIED ({len(results)}/19) ===')
    for mid, st in results:
        print(f'  PASS Map {mid:3d} | {st["size"][0]}x{st["size"][1]} | BFS={st["bfs_cells"]:3d} | c80={st["counters_verified"]:2d} | void={st["viewport_void_px"]}px')
    print('MAP_IDS:', ' '.join(str(m) for m, _ in results))


if __name__ == '__main__':
    main()
