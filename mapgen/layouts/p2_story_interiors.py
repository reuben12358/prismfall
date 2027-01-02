#!/usr/bin/env python3
"""layouts/p2_story_interiors.py — P2 New Story Interior Maps (Grand Map v2 Standard):
  - 133 Briarwick - The Spindle        (19x17, TS 59 PF Rejuv Manor, parent: 120)
        Vaulted silk-and-timber spinning sanctuary with giant central spindle loom dais,
        silk skeins, glowing woven tapestries, depthkit wall/pillar shadows, wired <-> 120 [58, 42]!
  - 408 Cogsworth Clock-Tower          (21x17, TS 59 PF Rejuv Manor, parent: 400)
        Two-tier industrial clockwork stair climbing through brass gears & pendulum shaft to the
        minute-hand counterweight landing (Glassfall Sliver #3 + Magnus :conscience night hangout!),
        wired <-> 400 [22, 14]!
  - 931 The Caravan Well               (21x17, TS 56 PF Rejuv Shore/Desert, parent: 926)
        Dawn desert-ash oasis well between the Ashkaar and Isenmar lines (free ID 931; 927 is
        already 927_cinder_cape_warfort.yaml!), central stone well-head under the bone-carters'
        white banner, wide east/west staging lanes for Isenmar & Ashkaar riders (:exchange-ready!),
        wired <-> 926 [36, 33]!
"""
import os
import sys
import numpy as np
import yaml

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
LAY_DIR = os.path.join(HERE, 'layouts')
if LAY_DIR not in sys.path:
    sys.path.insert(0, LAY_DIR)

import rcompose as RC
import rkit as K
import passguard as PG
import depthkit as DK
import ruin_route as RR
from cavekit import FLOOR, TER
import batch6c_war_fortresses as B6C

SPEC_DIR = os.path.join(HERE, 'specs')
RAW_DIR = os.path.join(HERE, 'data', 'raw')
TID_MANOR = 59
TID_DESERT = 56
STAMPS = K.STAMPS


def P1(name):
    return B6C.P1(name)


def _write_spec(mid, Lr, spec, filename, header):
    os.makedirs(RAW_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, f'{mid}.npy'), Lr.astype(np.int16))
    spec = dict(spec)
    spec['raw'] = f'data/raw/{mid}.npy'
    out = os.path.join(SPEC_DIR, filename)
    with open(out, 'w', encoding='utf-8') as f:
        f.write(header)
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print(f'Wrote specs/{filename} and data/raw/{mid}.npy {Lr.shape}')


def _warp_strip(E, name, cells, to_map, to_x, to_y, to_dir='down', se='Door exit'):
    for i, (x, y) in enumerate(cells):
        E.append({
            'type': 'warp',
            'name': f'{name} {i + 1}' if len(cells) > 1 else name,
            'at': [x, y],
            'to': {'map': to_map, 'x': to_x, 'y': to_y, 'dir': to_dir},
            'se': se,
        })


# =================================================================================================
# 1. MAP 133 — BRIARWICK - THE SPINDLE (19x17, TS 59 PF Rejuv Manor, parent: 120)
# =================================================================================================
def build_133():
    W, H = 19, 17
    cx = 9
    h = B6C.NordicKeep(W, H, seed=13301, tid=TID_MANOR)
    Rb = h.room_box

    # Sculpted vaulted silk-and-timber sanctuary (zero raw grey box — chamfered alcoves + elevated Loom Dais!)
    Rb(4, 2, 14, 7, TER, 'T', 'T')         # Elevated North Spindle Loom Dais (floor y=4..6, stair y=7..9)
    Rb(2, 8, 16, 14, FLOOR, 'T', 'T')      # Lower Weaving Nave & Silk-Skein Side Galleries (floor y=10..14)
    h.box(7, 13, 11, 15, FLOOR)            # Centered South Entry Alcove (exit warps 8..10, 15)

    # Architectural corner chamfers
    h.mass_at([(2, 8), (16, 8), (2, 14), (16, 14), (4, 2), (14, 2)])

    # Centered 3-wide grand stair ascending to the Great Spindle Loom Dais (x=8..10, y=7..9)
    h.stairs(8, 7, w=3, n=3, c='.')
    h.plan_cliffs(rows=3)

    # Value-separated warm timber & slate floors + silk sanctuary carpets
    h.hall_floor(4, 4, 14, 7, 'planks')    # Luminous timber Spindle Dais
    h.hall_floor(3, 10, 15, 14, 'walnut')  # Warm lower spinning floor
    h.hall_floor(7, 13, 11, 15, 'slate')   # Entry threshold stone
    h.rug('B', 7, 10, 11, 14, medallion=True)
    h.rug('R', 6, 4, 12, 6, medallion=False)

    # CENTERPIECE: Giant Central Spindle Loom (`pf_p_loom` 2x2) + Silk Skeins & Woven Tapestries!
    h.on('pf_p_loom', 8, 4)
    # Flanking stacked silk skeins & dyed spools (`pf_p_silk` 1x2, `pf_p_silk1` 1x1)
    for sx, sy in ((5, 4), (13, 4), (4, 11), (14, 11)):
        h.on('pf_p_silk', sx, sy)
    for sx, sy in ((6, 5), (12, 5), (5, 13), (13, 13)):
        h.late.append((1, sx, sy, P1('pf_p_silk1')))

    # Vaulted timber colonnade pillars, glowing wall sconces, tall windows, woven banners & chandelier!
    for py in (10, 13):
        h.on('nr_col', 3, py)
        h.on('nr_col', 15, py)
    for bx, by in ((6, 2), (12, 2)):
        h.on('fw_ban_i', bx, by)
    for wx in (8, 10):
        h.on('mn_window', wx, 2)
    for sx, sy in ((5, 3), (13, 3), (4, 9), (14, 9)):
        h.late.append((2, sx, sy, P1('mn_sconce')))
    h.on('mn_chandelier', 8, 10, z=2)
    h.on('mn_books2', 5, 10)
    h.on('mn_books2', 13, 10)

    h.paint()
    Lr = RC.resolve(h.L, TID_MANOR)

    # Grand Map v2 Depth Pass: Wall-base AO + Colonnade Pillar & Loom Cast Shadows!
    RR._apply_interior_wall_ao(Lr, TID_MANOR, skip_pts=[(8, 15), (9, 15), (10, 15), (8, 14), (9, 14), (10, 14)])
    boxes_133 = [(3, 10, 1, 2), (15, 10, 1, 2), (3, 13, 1, 2), (15, 13, 1, 2), (8, 4, 2, 2)]
    Lr, sh = DK.apply_cast_shadows(
        Lr, TID_MANOR,
        building_rects=boxes_133,
        avoid_pts=[(8, 15), (9, 15), (10, 15), (9, 14), (9, 9), (9, 6)],
        auto_detect=False,
        east_shadows=True,
        building_south_ao=True,
        cliff_ao=False,
        bridge_shadows=False,
        prop_shadows=False,
        water_cliff_shadows=False,
    )
    print(f'  [133 Spindle depthkit] shadows={sh["total"]}')

    E = []
    _warp_strip(E, 'Exit to Briarwick', [(8, 15), (9, 15), (10, 15)], 120, 58, 43, 'down', se='Door exit')
    E.append(B6C._npc('Master Spinner Maren', [7, 6], 'NPC 11', 'right', [
        "Master Spinner: Easy on the floor-boards, traveler. This old frame is Briarwick's original Spindle.",
        "Master Spinner: Before the Loomhouse ever took a Warden's oath, this hall clothed all of Elowen.",
        "Master Spinner: Every thread for the province's banners was spun right beneath these rafters.",
        "Master Spinner: When the Glasswood creeps in, good silk holds its tension better than iron.",
        "Master Spinner: Listen close and you can hear the whole forest humming right through the weft.",
    ]))
    E.append(B6C._npc('Spindle Apprentice', [12, 12], 'NPC 06', 'left', [
        "Apprentice: Warden Tamsin still stops in after dusk to check the tension pegs.",
        "Apprentice: She says a slack warp always makes for a sloppy battle!",
    ]))
    E.append({
        'type': 'event', 'name': 'Great Spindle Loom', 'at': [9, 5],
        'pages': [{'trigger': 'action', 'commands': [
            "THE GREAT SPINDLE: An ancient cedar-and-brass loom wound with luminous moth-silk skeins.",
            "Every skein comes straight from Gossamer Wood.",
            "Carved along the beam: 'Hold the warp steady, and even glass cannot snap the thread.'",
        ]}],
    })
    E.append(B6C._item_ball([4, 13], 'SILKSCARF', 'Item 133 SilkScarf'))

    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E])
    B6C._verify_map_strict(
        Lr, TID_MANOR, E, start=(9, 14), label='133 Briarwick - The Spindle (19x17 Grand v2)',
        check_rubric=False, outdoor=False,
        must_be_clear=[(9, 14), (9, 15), (9, 10), (9, 8), (9, 6)],
    )

    spec = {
        'id': 133,
        'name': 'Briarwick - The Spindle',
        'parent': 120,
        'bgm': 'Lappet Town',
        'map_audio': {'bgm': 'Town - Elowen', 'bgs': ''},
        'field': 'SILKWOOD',
        'tone': [4, -4, 6, 4],
        'metadata': {
            'Name': 'Briarwick - The Spindle',
            'ShowArea': True,
            'Outdoor': False,
            'MapPosition': [0, 12, 22],
        },
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }
    _write_spec(133, Lr, spec, '133_briarwick_the_spindle.yaml',
                '# GENERATED by mapgen/layouts/p2_story_interiors.py (P2 Grand v2): 133 Briarwick - The Spindle (19x17, TS 59).\n')
    return Lr


# =================================================================================================
# 2. MAP 408 — COGSWORTH CLOCK-TOWER (21x17, TS 59 PF Rejuv Manor, parent: 400)
# =================================================================================================
def build_408():
    W, H = 21, 17
    cx = 10
    h = B6C.NordicKeep(W, H, seed=40816, tid=TID_MANOR)
    Rb = h.room_box

    # Two-tier industrial clockwork tower:
    # - Elevated North Minute-Hand Counterweight Landing (TER, x=4..16, y=2..7 -> floor y=4..6, stair y=7..9)
    Rb(4, 2, 16, 7, TER, 'T', 'T')
    # - Lower Brass Gear-Works & Pendulum Shaft Gallery (FLOOR, x=3..17, y=8..14 -> floor y=10..14)
    Rb(3, 8, 17, 14, FLOOR, 'T', 'T')
    # - Centered South Tower Door Alcove (exit warps 9..11, 15)
    h.box(8, 13, 12, 15, FLOOR)

    # Architectural corner chamfers (sculpted clock-tower shaft, zero plain rectangle)
    h.mass_at([(3, 8), (17, 8), (3, 14), (17, 14), (4, 2), (16, 2)])

    # Centered 3-wide industrial stair climbing to the counterweight landing (x=9..11, y=7..9)
    h.stairs(9, 7, w=3, n=3, c='.')
    h.plan_cliffs(rows=3)

    # Value-separated industrial slate lower works & warm oiled-timber counterweight landing
    h.hall_floor(4, 4, 16, 7, 'planks')    # Elevated Minute-Hand Counterweight Gallery
    h.hall_floor(3, 10, 17, 14, 'slate')   # Lower Gear-Shaft Floor
    h.rug('B', 9, 10, 11, 15, medallion=False)

    # Brass Escapement Pillars, Clocks, Gearboxes, Pendulum Candelabras & Counterweight Cradle!
    for px in (5, 15):
        h.on('lm_pillar', px, 10)
    for gx, gy in ((4, 11), (4, 13), (16, 11), (16, 13), (6, 4), (14, 4), (8, 4), (12, 4)):
        h.late.append((1, gx, gy, P1('lm_gearbox')))
    # Monumental Clock Faces & Minute-Hand Counterweight Cradle centered on cx=10!
    h.on('mn_clock', 7, 2)
    h.on('mn_clock', 13, 2)
    h.on('mn_window', 10, 2)
    h.on('lm_cradle_plate', 10, 4)         # Brass minute-hand counterweight housing at dead center (10, 4..5)!
    h.on('mn_candelabra', 6, 13)
    h.on('mn_candelabra', 14, 13)
    h.on('mn_candelabra', 5, 5)
    h.on('mn_candelabra', 15, 5)
    for sx, sy in ((5, 3), (15, 3), (4, 9), (16, 9)):
        h.late.append((2, sx, sy, P1('mn_sconce')))
    h.on('mn_chandelier', 9, 10, z=2)

    h.paint()
    Lr = RC.resolve(h.L, TID_MANOR)

    # Grand Map v2 Depth Pass: Interior Wall-Base AO + Brass Pillar & Gearbox Cast Shadows!
    RR._apply_interior_wall_ao(Lr, TID_MANOR, skip_pts=[(9, 15), (10, 15), (11, 15), (9, 14), (10, 14), (11, 14)])
    boxes_408 = [(5, 10, 1, 3), (15, 10, 1, 3), (10, 4, 1, 2)]
    Lr, sh = DK.apply_cast_shadows(
        Lr, TID_MANOR,
        building_rects=boxes_408,
        avoid_pts=[(9, 15), (10, 15), (11, 15), (10, 14), (10, 9), (10, 6), (13, 5)],
        auto_detect=False,
        east_shadows=True,
        building_south_ao=True,
        cliff_ao=False,
        bridge_shadows=False,
        prop_shadows=False,
        water_cliff_shadows=False,
    )
    print(f'  [408 Clock-Tower depthkit] shadows={sh["total"]}')

    E = []
    _warp_strip(E, 'Exit to Cogsworth', [(9, 15), (10, 15), (11, 15)], 400, 22, 15, 'down', se='Door exit')

    # Canon Ch16 Glassfall Sliver #3 behind the minute-hand's counterweight (story/35_SCRIPT_CH16.md L70!)
    sliver_408_rb = (
        'if $game_self_switches[[408, @event_id, "A"]]\n'
        '  pbMessage(_INTL("The brass minute-hand counterweight swings steady and true — zero variance against Strade\'s master escapement."))\n'
        'else\n'
        '  pbSEPlay("Anim/Shiny sparkle", 85, 110) rescue nil\n'
        '  pbMessage(_INTL("Wedged cleanly behind the brass minute-hand counterweight, a singing shard of Bleed-glass hums in time with the pendulum!"))\n'
        '  pfm_item(:GLASSFALL_SLIVER, 1, "Glassfall Sliver") if defined?(pfm_item)\n'
        '  pfm_add(:glassfall_slivers, 1) if defined?(pfm_add)\n'
        '  $game_self_switches[[408, @event_id, "A"]] = true\n'
        '  pbMessage(_INTL("Recovered Cogsworth Clock-Tower Glassfall Sliver (3/5)!"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Minute-Hand Counterweight', 'at': [10, 5],
        'pages': [{'trigger': 'action', 'commands': [{'script': sliver_408_rb}]}],
    })

    # Canon Ch16 Magnus :conscience Night Hangout Spot (story/35_SCRIPT_CH16.md L70/285/407!)
    magnus_408_rb = (
        'if (defined?(pf_choice) && pf_choice(:ch16_magnus) == :conscience)\n'
        '  pbMessage(_INTL("\\\\pf[MAGNUS,neutral]Magnus: Four beats per pendulum swing. Two tenths of a second slow since the Fault — nobody downstairs has noticed yet."))\n'
        '  pbMessage(_INTL("\\\\pf[MAGNUS,sad]Magnus: I built the governor on paper to hold eighteen Plates still. I have spent tonight writing a second tolerance into the margins — one that gives way before it ever takes a child."))\n'
        '  pbMessage(_INTL("\\\\pf[MAGNUS,neutral]Magnus: Walk lightly in Underveil. When the Spire calls for my numbers, the tolerances will answer to you, not Voss."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[MAGNUS,neutral]Magnus: Come to inspect the counterweight gallery? Every clock in Cogsworth keeps its pulse from this single shaft."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Magnus', 'at': [13, 5],
        'pages': [
            {'trigger': 'action', 'through': True, 'commands': []},
            {
                'cond': {'var': [137, 7]},
                'graphic': {'sprite': 'MAGNUS', 'dir': 'left'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [{'script': magnus_408_rb}],
            },
        ],
    })

    E.append(B6C._npc('Clock-Tower Horologist', [7, 12], 'trainer_ENGINEER', 'right', [
        "Horologist: Mind your sleeves near the lower escapements! Warden Magnus calibrated this shaft to zero-point-zero seconds before Strade Works even poured its first ingot.",
        "Horologist: Climb up to the counterweight gallery if you want the quietest view in Cogsworth — just watch your step behind the minute-hand weight.",
    ]))
    E.append(B6C._item_ball([14, 11], 'METALCOAT', 'Item 408 MetalCoat'))

    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E])
    B6C._verify_map_strict(
        Lr, TID_MANOR, E, start=(10, 14), label='408 Cogsworth Clock-Tower (21x17 Grand v2)',
        check_rubric=False, outdoor=False,
        must_be_clear=[(10, 14), (10, 15), (10, 10), (10, 8), (10, 6), (12, 5)],
    )

    spec = {
        'id': 408,
        'name': 'Cogsworth Clock-Tower',
        'parent': 400,
        'bgm': 'Town - Zenith',
        'map_audio': {'bgm': 'Town - Zenith', 'bgs': ''},
        'field': 'FACTORY',
        'tone': [-4, -6, 6, 8],
        'metadata': {
            'Name': 'Cogsworth Clock-Tower',
            'ShowArea': True,
            'Outdoor': False,
            'MapPosition': [0, 22, 14],
        },
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }
    _write_spec(408, Lr, spec, '408_cogsworth_clock_tower.yaml',
                '# GENERATED by mapgen/layouts/p2_story_interiors.py (P2 Grand v2): 408 Cogsworth Clock-Tower (21x17, TS 59).\n')
    return Lr


# =================================================================================================
# 3. MAP 931 — THE CARAVAN WELL (21x17, TS 56 PF Rejuv Shore/Desert, parent: 926)
#    NOTE: Free ID 931 used because 927 is ALREADY occupied by 927_cinder_cape_warfort.yaml!
# =================================================================================================
def build_931():
    W, H = 21, 17
    cx = 10
    import war_craft as WC
    r, m = WC.desert(W, H, 931, kit='gdc', seal='wr_sandbags')

    # Clear sculpted dawn desert oasis basin (perimeter crags + wide east/west staging lanes for :exchange!)
    m.cls[:, :] = 'u'
    for y in (4, 5):
        for x in (6, 7):
            m.cls[y, x] = 'w'

    # Frame desert perimeter with sculpted sandstone boulders & crags (zero flat border walls, open south exit 9..11, 16!)
    crags = [
        ('sk_rock_big', 0, 0), ('sk_boulder', 3, 0), ('sk_boulder', 6, 0),
        ('sk_boulder', 13, 0), ('sk_boulder', 16, 0), ('sk_rock_big', 18, 0),
        ('sk_boulder', 0, 3), ('sk_boulder', 0, 6), ('sk_boulder', 0, 9), ('sk_boulder', 0, 12), ('sk_rock_big', 0, 14),
        ('sk_boulder', 19, 3), ('sk_boulder', 19, 6), ('sk_boulder', 19, 9), ('sk_boulder', 19, 12), ('sk_rock_big', 18, 14),
        ('sk_boulder', 3, 15), ('sk_boulder', 5, 15), ('ak_rock2', 7, 15),
        ('ak_rock2', 13, 15), ('sk_boulder', 15, 15), ('sk_boulder', 17, 15),
    ]
    for nm, sx, sy in crags:
        if sx + STAMPS[nm]['w'] <= W and sy + STAMPS[nm]['h'] <= H:
            m.stamp(nm, sx, sy)

    # Center Setpiece: Bone-Carters' Shade Tent (9, 2), Central Stone Caravan Well (9, 7), White Truce Banner (12, 6)!
    m.stamp('wr_tent_bone', 9, 2)
    m.stamp('wr_well', 9, 7)
    m.stamp('wr_ban_bone', 12, 6)

    # West Isenmar Staging Banner (3, 5) & East Ashkaar Staging Banner (17, 5) flanking the wide :exchange lanes!
    m.stamp('wr_ban_ise', 3, 5)
    m.stamp('wr_ban_ash', 17, 5)

    # Paint desert base + subtle West frost-dust & East scorched-ash ground accents + oasis water!
    r.paint()
    sand_base = WC.clean_sand_base(r)
    water_mask = (m.cls == 'w')
    ash_e = np.zeros((H, W), dtype=bool)
    ash_e[7:13, 15:19] = True
    WC.paint_patch(r, ash_e, 'L_floorpatch', sand_base, exclude=water_mask, smooth=1)
    WC.sand_dress(r, 0.25, seed=931, exclude=water_mask, bones=0.02)

    Lr = RC.resolve(m.L, TID_DESERT).astype(np.int32)

    # Grand Map v2 Depth Pass: Crisp Cast Shadows on Well, Tent, Banners & Crags!
    boxes_931 = [(9, 7, 2, 2), (9, 2, 3, 3), (12, 6, 1, 3), (3, 5, 1, 3), (17, 5, 1, 3)]
    Lr, sh = DK.apply_cast_shadows(
        Lr, TID_DESERT,
        building_rects=boxes_931,
        avoid_pts=[(9, 15), (10, 15), (11, 15), (9, 16), (10, 16), (11, 16), (10, 9), (5, 9), (15, 9)],
        auto_detect=False,
        east_shadows=True,
        building_south_ao=True,
        cliff_ao=False,
        bridge_shadows=False,
        prop_shadows=False,
        water_cliff_shadows=False,
    )
    print(f'  [931 Caravan Well depthkit] shadows={sh["total"]}')

    # Seal perimeter edges except 3-wide South Dunes Exit (9..11, 16)
    import render as _R
    ts56 = _R.tilesets()[TID_DESERT]
    blk56 = PG.blocker(ts56)
    import build as B_mod
    for x in range(W):
        for y in (0, H - 1):
            if y == H - 1 and x in (9, 10, 11):
                continue
            if B_mod.cell_passable(Lr, ts56, x, y):
                Lr[2, y, x] = blk56
    for y in range(H):
        for x in (0, W - 1):
            if B_mod.cell_passable(Lr, ts56, x, y):
                Lr[2, y, x] = blk56

    E = []
    _warp_strip(E, 'Exit to Glass Dunes', [(9, 16), (10, 16), (11, 16)], 926, 36, 34, 'down', se='Door exit')
    E.append({
        'type': 'event', 'name': 'Caravan Well-Head', 'at': [9, 8],
        'pages': [{'trigger': 'action', 'commands': [
            "THE CARAVAN WELL — Cold desert groundwater rising beneath the bone-carters' white banner.",
            "Chalked across the rim in both Isenmar runes and Ashkaar script: 'NO BLOOD AT A WELL.'",
        ]}],
    })
    E.append(B6C._npc('Bone-Carter Keeper', [11, 6], 'NPC 27', 'down', [
        "Bone-Carter: Dawn or dusk, the white banner hangs here first. Neither Ashkaar nor Isenmar draws steel within twenty paces of a caravan well.",
        "Bone-Carter: When the two armies trade prisoners or parley between the lines, they ride in from west and east and meet right at this stone rim.",
    ]))
    E.append(B6C._npc('Isenmar Truce-Rider', [5, 9], 'trainer_ISENMAR_SOLDIER_M', 'right', [
        "Isenmar Truce-Rider: My sled-team rests on the west lane while the white banner flies. Even Ashkaar's captains keep well-law.",
    ]))
    E.append(B6C._npc('Ashkaar Truce-Rider', [15, 9], 'trainer_ASHKAAR_SOLDIER_M', 'left', [
        "Ashkaar Truce-Rider: Two canteens filled and no steel drawn. The Dominar would have my hide if I broke Ossaria's well-truce.",
    ]))
    E.append(B6C._item_ball([14, 13], 'SOFTSAND', 'Item 931 SoftSand'))

    PG.guard(Lr, TID_DESERT, [tuple(e['at']) for e in E])
    B6C._verify_map_strict(
        Lr, TID_DESERT, E, start=(10, 14), label='931 The Caravan Well (21x17 Grand v2)',
        check_rubric=False, outdoor=True,
        must_be_clear=[(10, 14), (10, 16), (10, 10), (5, 10), (15, 10)],
    )

    spec = {
        'id': 931,
        'name': 'The Caravan Well',
        'parent': 926,
        'bgm': 'Route - Ossaria',
        'map_audio': {'bgm': 'Route - Ossaria', 'bgs': ''},
        'field': 'DESERT',
        'tone': [10, 2, -10, 4],
        'metadata': {
            'Name': 'The Caravan Well',
            'ShowArea': True,
            'Outdoor': True,
            'MapPosition': [0, 14, 15],
            'BattleBack': 'desert',
        },
        'biome': 'desert',
        'tileset': TID_DESERT,
        'events': E,
    }
    _write_spec(931, Lr, spec, '931_the_caravan_well.yaml',
                '# GENERATED by mapgen/layouts/p2_story_interiors.py (P2 Grand v2): 931 The Caravan Well (21x17, TS 56; free ID since 927 is Cinder Cape Warfort).\n')
    return Lr


def main():
    print('=== Building P2 Story Interiors (133, 408, 931) ===')
    build_133()
    build_408()
    build_931()
    print('=== All 3 P2 Story Interiors Built & Verified! ===')


if __name__ == '__main__':
    main()
