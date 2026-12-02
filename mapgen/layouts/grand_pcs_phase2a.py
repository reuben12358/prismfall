#!/usr/bin/env python3
"""mapgen/layouts/grand_pcs_phase2a.py — Prismfall Map v2 Phase 2A Grand Regional Pokémon Centers.

Upgrades ALL 14 legacy 15x11 / 15x10 / 20x17 Pokémon Centers across Velmora to Grand Regional
Pokémon Centers (25x18 Capitals & 21x16 Towns) on Tileset 34 using mapgen/layouts/pckit.py:

  Capitals (25x18, arrival=(12,16) facing up, exits=(11..13, 17)):
    141  Saltmere Pokémon Center      (parent 140, link SM_PC,   theme lucent)
    182  Lumen Pokémon Center         (parent 180, link LC_PC,   theme cogsworth)
    201  Duneholt Pokémon Center      (parent 200, link DH_PC,   theme duneholt)
    241  Cindervault Pokémon Center   (parent 240, link CV_PC,   theme cogsworth)
    261  Ironreach Pokémon Center     (parent 260, link IR_PC,   theme cogsworth)
    281  Verdance Pokémon Center      (parent 280, link C280_PC, theme verdance)
    301  Rimeholt Pokémon Center      (parent 300, link RH_PC,   theme rimeholt)
    321  Skyreach Pokémon Center      (parent 320, link SR_PC,   theme lucent)
    341  Lucent Pokémon Center        (parent 340, link LUC_PC,  theme lucent)

  Towns (21x16, arrival=(10,14) facing up, exits=(9..11, 15)):
    161  Ebbmouth Pokémon Center      (parent 160, link EB_PC,   theme rimeholt)
    221  Mirefen Pokémon Center       (parent 220, link MF_PC,   theme underveil)
    571  Frostwick Pokémon Center     (parent 570, link FW_PC,   theme rimeholt)
    591  Brassfall Pokémon Center     (parent 590, link T590_PC, theme rimeholt)
    611  Copperdune Pokémon Center    (parent 610, link CD_PC,   theme duneholt)

Preserves 100% of existing story NPCs, multi-page Gale Post dispatches, item gifts,
quest/switch/variable triggers, broadcast screens, Wardens' circular boards, rest benches,
Nurse Joy prepends, Interlude I Lamplight autorun + WAKE (7,6) clearance, HealingSpot metadata,
and sibling docs inside multi-map YAML files (100% byte-identical sibling preservation!).
"""
import copy
import os
import sys

import numpy as np
import yaml

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
SPEC_DIR = os.path.join(HERE, 'specs')
RAW_DIR = os.path.join(HERE, 'data', 'raw')
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import build as B
import pckit
import render as R


# Progression-matched convenience / apothecary inventories (all core Essentials v21.1 symbols)
ACT1_EARLY_ITEMS = [
    'POKEBALL', 'GREATBALL',
    'POTION', 'SUPERPOTION',
    'ANTIDOTE', 'PARALYZEHEAL', 'AWAKENING', 'BURNHEAL', 'ICEHEAL',
    'REPEL', 'ESCAPEROPE',
]
ACT1_HARBOR_ITEMS = [
    'POKEBALL', 'GREATBALL', 'NETBALL',
    'POTION', 'SUPERPOTION',
    'ANTIDOTE', 'PARALYZEHEAL', 'AWAKENING', 'BURNHEAL', 'ICEHEAL',
    'REPEL', 'ESCAPEROPE',
]
ACT1_LUMEN_ITEMS = [
    'POKEBALL', 'GREATBALL',
    'POTION', 'SUPERPOTION', 'HYPERPOTION',
    'ANTIDOTE', 'PARALYZEHEAL', 'AWAKENING', 'BURNHEAL', 'ICEHEAL',
    'SUPERREPEL', 'ESCAPEROPE',
]
BRASSFALL_ITEMS = [
    'POKEBALL', 'GREATBALL', 'NETBALL',
    'SUPERPOTION', 'HYPERPOTION',
    'ANTIDOTE', 'PARALYZEHEAL', 'ICEHEAL',
    'SUPERREPEL', 'ESCAPEROPE',
]
DESERT_ITEMS = [
    'POKEBALL', 'GREATBALL', 'ULTRABALL', 'DUSKBALL',
    'SUPERPOTION', 'HYPERPOTION',
    'BURNHEAL', 'ANTIDOTE', 'FULLHEAL',
    'SUPERREPEL', 'ESCAPEROPE',
]
MIREFEN_ITEMS = [
    'POKEBALL', 'GREATBALL', 'ULTRABALL', 'DUSKBALL', 'NETBALL',
    'SUPERPOTION', 'HYPERPOTION',
    'ANTIDOTE', 'FULLHEAL',
    'SUPERREPEL', 'ESCAPEROPE',
]
CINDERVAULT_ITEMS = [
    'POKEBALL', 'GREATBALL', 'ULTRABALL',
    'SUPERPOTION', 'HYPERPOTION',
    'BURNHEAL', 'FULLHEAL',
    'SUPERREPEL', 'ESCAPEROPE',
]
IRONREACH_ITEMS = [
    'POKEBALL', 'GREATBALL', 'ULTRABALL', 'DUSKBALL', 'TIMERBALL',
    'SUPERPOTION', 'HYPERPOTION', 'MAXPOTION',
    'FULLHEAL', 'SUPERREPEL', 'ESCAPEROPE',
]
VERDANCE_ITEMS = [
    'POKEBALL', 'GREATBALL', 'ULTRABALL',
    'SUPERPOTION', 'HYPERPOTION',
    'ANTIDOTE', 'PARALYZEHEAL', 'AWAKENING', 'BURNHEAL', 'FULLHEAL',
    'SUPERREPEL', 'ESCAPEROPE',
]
RIMEHOLT_ITEMS = [
    'POKEBALL', 'GREATBALL', 'ULTRABALL', 'DIVEBALL', 'NETBALL',
    'HYPERPOTION', 'MAXPOTION',
    'ICEHEAL', 'FULLHEAL',
    'SUPERREPEL', 'ESCAPEROPE',
]
LATE_CAPITAL_ITEMS = [
    'POKEBALL', 'GREATBALL', 'ULTRABALL',
    'HYPERPOTION', 'MAXPOTION',
    'FULLHEAL', 'PARALYZEHEAL',
    'SUPERREPEL', 'ESCAPEROPE',
]


def _npc(name, at, sprite, direction, commands, move='fixed'):
    assert sprite != 'NPC 16', f'NPC {name!r} must not use Nurse Joy sprite NPC 16!'
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [{
            'graphic': {'sprite': sprite, 'dir': direction},
            'trigger': 'action',
            'move': move,
            'commands': list(commands),
        }],
    }


def _strip_private(spec):
    return {k: v for k, v in spec.items() if not k.startswith('_')}


def _dump_yaml(spec, header):
    clean = _strip_private(spec)
    body = yaml.safe_dump(
        clean,
        sort_keys=False,
        default_flow_style=None,
        width=160,
        allow_unicode=True,
    )
    return header + body


def _write_single_spec(filename, spec, header):
    path = os.path.join(SPEC_DIR, filename)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(_dump_yaml(spec, header))


def _patch_multidoc_first(filename, map_id, spec, header):
    """Replace ONLY doc 0 (id == map_id) inside a multi-map YAML; preserve sibling docs 100% byte-identical!"""
    path = os.path.join(SPEC_DIR, filename)
    orig_raw = open(path, encoding='utf-8').read()
    parts = orig_raw.split('\n---\n')
    assert len(parts) >= 2, f'{filename}: expected multi-doc YAML, got {len(parts)} doc(s)'
    first = yaml.safe_load(parts[0])
    assert first and first.get('id') == map_id, f'{filename}: doc 0 id={first.get("id") if first else None} != {map_id}'
    orig_siblings = list(parts[1:])

    new_doc0 = _dump_yaml(spec, header).rstrip('\n')
    new_raw = '\n---\n'.join([new_doc0] + orig_siblings)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_raw)

    # Assert 100% byte-identical preservation of every sibling document!
    recheck = open(path, encoding='utf-8').read().split('\n---\n')
    assert len(recheck) == len(parts), f'{filename}: doc count changed!'
    assert recheck[1:] == orig_siblings, f'{filename}: sibling docs altered!'


def build_all_14():
    results = []

    # -------------------------------------------------------------------------
    # 1. Map 141 — Saltmere Pokémon Center (Capital 25x18, lucent, SM_PC)
    # -------------------------------------------------------------------------
    anc_cap = pckit.pc_anchors('capital')
    s0, s1, s2 = anc_cap['npc_spots']
    L, sp = pckit.build_grand_pc(
        141, 'Saltmere Pokémon Center',
        theme='lucent', size='capital',
        exit_to='SM_PC', parent=140,
        healing_spot=[140, 54, 25], map_position=[0, 6, 18],
        has_mart=True,
        mart_items=ACT1_EARLY_ITEMS,
        mart_greeting="Supply Clerk: Welcome to Saltmere's Grand Center! Need spare Poké Balls or tonics before catching a show at Pageant Hall?",
        npc_specs=[],
        screen_ruby=(
            'pbMessage(_INTL("ACCORD BROADCAST — Saltmere Harbour: Breakwater tide lanterns are lit. '
            'Tonight at Pageant Hall: Warden Dorian Pell\'s repertory company takes the stage!"))'
        ),
        board_ruby=(
            'pbMessage(_INTL("WARDENS\' CIRCULAR — Saltmere Post: Sea-routes south to Ferrow\'s Landing and north to Ebbmouth are clear. '
            'Remember to stock Paralyze Heals and Antidotes before crossing the salt marshes."))'
        ),
        extra_events=[
            _npc('Harbour Sailor', s0, 'NPC 20', 'right', [
                "Harbour Sailor: Saltmere's Grand Center sits right off the marble promenade — dry boots, warm lamps, and sea-breeze clerestories.",
                "Harbour Sailor: Rest up on that cushioned bench if the harbour squalls soaked your team.",
            ]),
            _npc('Actor', s1, 'NPC 08', 'left', [
                "Healing between matinées. Dorian's troupe battles harder than it acts. Mostly.",
            ]),
            _npc('Playbill Usher', s2, 'NPC 14', 'up', [
                "Playbill Usher: Pageant Hall's matinee starts on the bell! Glad this Center keeps a League travel counter indoors for visiting challengers.",
            ]),
        ],
        tone=[6, 4, 6, 0],
        verify=True,
    )
    np.save(os.path.join(RAW_DIR, '141.npy'), L.astype(np.int16))
    _patch_multidoc_first(
        '141_saltmere_interiors.yaml', 141, sp,
        '# Saltmere Pokémon Center (141: Grand Capital 25x18 via pckit.py, Phase 2A) & Saltmere Mart (142 preserved).\n',
    )
    results.append((141, 'Saltmere Pokémon Center', 'capital', 'lucent', 'SM_PC', 140, (54, 24), sp['_anchors']['arrive'], sp['_verify']))

    # -------------------------------------------------------------------------
    # 2. Map 161 — Ebbmouth Pokémon Center (Town 21x16, rimeholt, EB_PC)
    # -------------------------------------------------------------------------
    anc_twn = pckit.pc_anchors('town')
    t0, t1, t2 = anc_twn['npc_spots']
    L, sp = pckit.build_grand_pc(
        161, 'Ebbmouth Pokémon Center',
        theme='rimeholt', size='town',
        exit_to='EB_PC', parent=160,
        healing_spot=[160, 7, 21], map_position=[0, 3, 7],
        has_mart=True,
        mart_items=ACT1_HARBOR_ITEMS,
        mart_greeting="Supply Clerk: Welcome in out of the rain! Grab Potions or Net Balls here before heading down to Tidelock Gym.",
        npc_specs=[],
        screen_ruby=(
            'pbMessage(_INTL("ACCORD BROADCAST — Ebbmouth Lock Authority: Tide gauges reporting irregular interval stutters along the river mouth. '
            'Small craft advised to moor before dusk."))'
        ),
        board_ruby=(
            'pbMessage(_INTL("WARDENS\' CIRCULAR — Ebbmouth Harbour: Warden Marisol Reyes\'s Tidelock Gym stands east by the sluiceway. '
            'Respect the Water Surface field!"))'
        ),
        extra_events=[
            _npc('Tidelock Angler', t0, 'NPC 20', 'right', [
                "Angler: Nothing beats cedar walls and a cast-iron stove when the Ebbmouth drizzle won't quit.",
            ]),
            {
                'type': 'event',
                'name': 'Professor Larch',
                'at': list(t1),
                'pages': [{
                    'graphic': {'sprite': 'trainer_PROFESSOR', 'dir': 'left'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [{
                        'if': 'pfm_gym_won?(:LEADER_MARISOL)',
                        'then': [
                            "Professor Larch: Came by Gale Post with the tide data. Look. The stutters line up exactly with the Lattice draw peaks.",
                            "Professor Larch: It's not the Hollow stopping the river. It's us. It's MY design.",
                        ],
                        'else': [
                            "Professor Larch: Not now, child. I'm counting tides.",
                        ],
                    }],
                }],
            },
            _npc('Mill Quay Deckhand', t2, 'NPC 17', 'up', [
                "Deckhand: Net Balls from this supply counter are a lifesaver out on Mill Quay — half the tide-pools are teeming with Water- and Bug-types.",
            ]),
        ],
        tone=[4, 2, -2, 0],
        verify=True,
    )
    np.save(os.path.join(RAW_DIR, '161.npy'), L.astype(np.int16))
    _patch_multidoc_first(
        '161_ebbmouth_interiors.yaml', 161, sp,
        '# Ebbmouth interiors (161: Grand Town 21x16 via pckit.py, Phase 2A; 162-165 preserved byte-identical).\n',
    )
    results.append((161, 'Ebbmouth Pokémon Center', 'town', 'rimeholt', 'EB_PC', 160, (7, 20), sp['_anchors']['arrive'], sp['_verify']))

    # -------------------------------------------------------------------------
    # 3. Map 182 — Lumen Pokémon Center (Capital 25x18, cogsworth, LC_PC)
    #    CRITICAL: Preserve Interlude I `Lamplight` autorun, `News screen` (CH5_MANDATE),
    #    `Gale Post desk` (:KELPTEA gift), AND keep WAKE (7, 6) + 4 neighbors 100% clear!
    # -------------------------------------------------------------------------
    lumen_news_screen = {
        'type': 'event',
        'name': 'News screen',
        'at': list(anc_cap['screen']),
        'pages': [
            {
                'trigger': 'action',
                'commands': [
                    'The news screen: TEN YEARS OF LIGHT. Highlights of the anniversary parade, on a loop.',
                ],
            },
            {
                'cond': {'switch': 'CH5_MANDATE'},
                'trigger': 'action',
                'commands': [
                    'The news screen: the Sovereign, gravely: "Meridian is granted the Mandate wherever a Lattice stands. Velmora endures."',
                ],
            },
        ],
    }
    lumen_gale_post = {
        'type': 'event',
        'name': 'Gale Post desk',
        'at': list(s0),
        'pages': [
            {
                'graphic': {'sprite': 'NPC 14', 'dir': 'right'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    'GALE POST DESK: "I\'ve been invited to the Spire\'s gala. I am not going. There is nothing in that building I want to see again. — I.L."',
                    {'script': 'pfm_item(:KELPTEA, 1, "KELP TEA BAG") rescue nil'},
                    "Four. She's not even pretending these are a joke any more.",
                    {'selfswitch': ['A', True]},
                ],
            },
            {
                'cond': {'self': 'A'},
                'graphic': {'sprite': 'NPC 14', 'dir': 'right'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    "Gale Post: Nothing else for you today. Lumen's mail is all gala invitations this week.",
                ],
            },
        ],
    }
    lumen_lamplight = {
        'type': 'event',
        'name': 'Lamplight',
        'at': [0, 0],
        'story': 'interlude1',
        'pages': [
            {'commands': [], 'trigger': 'action', 'move': 'fixed'},
            {
                'commands': [
                    {'script': 'pfm_fade_out(0)'},
                    {'wait': 16},
                    {
                        'if': 'pfm_il1_start',
                        'then': [
                            {'script': 'pfm_card(:PF_IL1_CARD, "The same night. Ferrow\'s Landing.")'},
                            {'transfer': {'map': 106, 'x': 2, 'y': 5, 'dir': 'up'}},
                        ],
                        'else': [
                            {'var': ['CH5_STEP', 13]},
                            {'var': ['STORY_ACT', 2]},
                            {'var': ['STORY_CHAPTER', 6]},
                            {'switch': ['EDDA_SMUGGLER', True]},
                            {'script': 'pfm_fade_in(30)'},
                        ],
                    },
                ],
                'trigger': 'autorun',
                'move': 'fixed',
                'cond': {'var': ['CH5_STEP', 12]},
            },
            {
                'commands': [],
                'trigger': 'action',
                'move': 'fixed',
                'cond': {'var': ['CH5_STEP', 13]},
            },
        ],
    }
    L, sp = pckit.build_grand_pc(
        182, 'Lumen Pokémon Center',
        theme='cogsworth', size='capital',
        exit_to='LC_PC', parent=180,
        healing_spot=[180, 25, 46], map_position=[0, 16, 16],
        has_mart=True,
        mart_items=ACT1_LUMEN_ITEMS,
        mart_greeting="Supply Clerk: Welcome to Lumen Concourse's Grand Center! We stock travel essentials here — and Lumen Arcade next door carries TMs, stones, and vitamins!",
        npc_specs=[],
        screen_event=lumen_news_screen,
        board_ruby=(
            'pbMessage(_INTL("WARDENS\' CIRCULAR — Lumen Concourse: TEN YEARS OF LIGHT gala banners line the Spire District. '
            'Circuit Gym remains open for Accord challengers."))'
        ),
        accent_coords=((8, 9), (16, 9)),   # Keep Interlude I WAKE (7, 6) + all 4 neighbors 100% open & unobstructed!
        extra_events=[
            lumen_gale_post,
            _npc('Concourse Commuter', s1, 'NPC 20', 'left', [
                "Commuter: Even the healing pods here tap Meridian's clean Concourse mains — quietest brass-deco hall in the whole capital.",
                "Commuter: Heading to Circuit Gym? Watch the Electric Terrain switches in the Switchroom!",
            ]),
            _npc('Skyport Courier', s2, 'NPC 17', 'up', [
                "Courier: Airship shuttles up on Skyport Terrace run like clockwork when the Spire isn't hogging the berth.",
            ]),
            lumen_lamplight,
        ],
        tone=[2, 4, 8, 0],
        verify=True,
    )
    # Explicit assertion for Interlude I WAKE (7, 6) clearance (Map 106 & Map 952 transfer here!)
    ts34 = R.tilesets()[34]
    for wx, wy in ((7, 6), (7, 5), (7, 7), (6, 6), (8, 6)):
        assert B.cell_passable(L, ts34, wx, wy), f'Map 182 WAKE zone ({wx},{wy}) NOT passable!'
    assert int(L[1, 6, 7]) == 0 and int(L[2, 6, 7]) == 0, f'Map 182 WAKE (7,6) has upper-layer tile!'

    np.save(os.path.join(RAW_DIR, '182.npy'), L.astype(np.int16))
    _patch_multidoc_first(
        '182_lumen_pc_arcade.yaml', 182, sp,
        '# Map 182: Grand Capital 25x18 Lumen Pokémon Center (pckit.py, Phase 2A; data/raw/182.npy).\n'
        '# Map 183 below is preserved 100% byte-identical.\n',
    )
    results.append((182, 'Lumen Pokémon Center', 'capital', 'cogsworth', 'LC_PC', 180, (25, 45), sp['_anchors']['arrive'], sp['_verify']))

    # -------------------------------------------------------------------------
    # 4. Map 201 — Duneholt Pokémon Center (Capital 25x18, duneholt, DH_PC)
    # -------------------------------------------------------------------------
    L, sp = pckit.build_grand_pc(
        201, 'Duneholt Pokémon Center',
        theme='duneholt', size='capital',
        exit_to='DH_PC', parent=200,
        healing_spot=[200, 9, 22], map_position=[0, 17, 3],
        has_mart=True,
        mart_items=DESERT_ITEMS,
        mart_greeting="Supply Clerk: Welcome to Duneholt's Oasis Center! Stock up on Dusk Balls and Burn Heals before crossing the terraces.",
        npc_specs=[],
        screen_ruby=(
            'pbMessage(_INTL("ACCORD BROADCAST — Duneholt Terrace Bazaar: Midday heat advisory across the red flats. '
            'Aquifer Quarter cisterns operating on normal draw."))'
        ),
        board_ruby=(
            'pbMessage(_INTL("WARDENS\' CIRCULAR — Ossaria Dispatch: Warden Sahar\'s Dig Lab sits on the northwest terrace; '
            'Duneholt Gym lies open for challengers braving the Desert field."))'
        ),
        extra_events=[
            {
                'type': 'event',
                'name': 'Gale Post Clerk',
                'at': list(s0),
                'pages': [
                    {
                        'graphic': {'sprite': 'NPC 14', 'dir': 'right'},
                        'trigger': 'action',
                        'move': 'fixed',
                        'commands': [
                            'Gale Post Clerk: Gale Post — Duneholt Branch! You have a letter from Tidewatch Station, sealed with grey wax.',
                            '"Duneholt: drink water. Not their water. Bottled. Lecture Six is being written in the dark because the Mandate has rationed my lamp-oil. — I.L."',
                            {'script': 'pfm_item(:KELPTEABAG, 1, "Kelp Tea Bag") rescue nil'},
                            'Five.',
                            {'selfswitch': ['A', True]},
                        ],
                    },
                    {
                        'cond': {'self': 'A'},
                        'graphic': {'sprite': 'NPC 14', 'dir': 'right'},
                        'trigger': 'action',
                        'move': 'fixed',
                        'commands': [
                            'Gale Post Clerk: No fresh dispatches from Elowen or Lumen yet. Keep hydrated out on the terraces — bottled water only!',
                        ],
                    },
                ],
            },
            _npc('Caravan Traveler', s1, 'NPC 20', 'left', [
                "Traveler: If you're bound for the Necropolis of the Electors up on the northeast terrace, pack Dusk Balls and Escape Ropes from the Mart.",
                "Traveler: And stop by Sahar's Dig Lab on the northwest terrace — she knows every bone under Ossaria.",
            ]),
            _npc('Desert Scout', s2, 'NPC 18', 'up', [
                "Scout: The Center's water cistern is filtered through three feet of canyon limestone. Best cup in Duneholt, and it doesn't cost a bone.",
            ]),
        ],
        tone=[12, 6, -8, 0],
        verify=True,
    )
    np.save(os.path.join(RAW_DIR, '201.npy'), L.astype(np.int16))
    _write_single_spec(
        '201_duneholt_pc.yaml', sp,
        '# GENERATED by mapgen/layouts/grand_pcs_phase2a.py (pckit.py Phase 2A): Duneholt Pokémon Center (25x18, TS 34).\n',
    )
    results.append((201, 'Duneholt Pokémon Center', 'capital', 'duneholt', 'DH_PC', 200, (9, 21), sp['_anchors']['arrive'], sp['_verify']))

    # -------------------------------------------------------------------------
    # 5. Map 221 — Mirefen Pokémon Center (Town 21x16, underveil, MF_PC)
    # -------------------------------------------------------------------------
    L, sp = pckit.build_grand_pc(
        221, 'Mirefen Pokémon Center',
        theme='underveil', size='town',
        exit_to='MF_PC', parent=220,
        healing_spot=[220, 8, 16], map_position=[0, 20, 13],
        has_mart=True,
        mart_items=MIREFEN_ITEMS,
        mart_greeting="Supply Clerk: Welcome to Mirefen's Sump Center! Keep Antidotes and Full Heals handy before braving the stilt-walks.",
        npc_specs=[],
        screen_ruby=(
            'pbMessage(_INTL("ACCORD BROADCAST — Mirefen Sump Station: Sulfur mist rising over the lower boardwalks. '
            'Gutterfall lift service running on half-hour intervals."))'
        ),
        board_ruby=(
            'pbMessage(_INTL("WARDENS\' CIRCULAR — Nadir Sump Branch: Corvin Mott\'s Infirmary and Mirefen Gym sit along the upper piers. '
            'Carry Antidotes!"))'
        ),
        extra_events=[
            _npc('Sump Ferryhand', t0, 'NPC 20', 'up', [
                "Ferryhand: Best cup of wormwood tea in Nadir's right on this stove. Keeps the copper taste out of your lungs.",
            ]),
            _npc('Marsh Botanist', t1, 'NPC 18', 'left', [
                "Botanist: Corvin's Corrosive Mire field makes Poison moves sting even Steel-types — and Fairies wilt fast down there.",
                "Botanist: Bring Ground or Psychic moves, or clear the gas with a strong Fire attack if you want to turn the Mire into dry Wasteland!",
            ]),
            {
                'type': 'event',
                'name': 'Gale Post Clerk',
                'at': list(t2),
                'pages': [
                    {
                        'graphic': {'sprite': 'NPC 14', 'dir': 'up'},
                        'trigger': 'action',
                        'move': 'fixed',
                        'commands': [
                            'Gale Post Clerk: Gale Post — Mirefen Sump Branch! Waterproof satchels only down here.',
                            'Gale Post Clerk: A sealed note just came down the Gutterfall lift from Professor Larch at Tidewatch:',
                            '"Mirefen: trust Corvin Mott\'s medicine, ignore his bedside manner, and do NOT touch the pastel peaches on the lower walkway. — I.L."',
                            {'selfswitch': ['A', True]},
                        ],
                    },
                    {
                        'cond': {'self': 'A'},
                        'graphic': {'sprite': 'NPC 14', 'dir': 'up'},
                        'trigger': 'action',
                        'move': 'fixed',
                        'commands': [
                            "Gale Post Clerk: Dispatches for Ashkaar go east over Leechman's Walk once the sulfur fog lifts. Safe travels!",
                        ],
                    },
                ],
            },
        ],
        tone=[-10, -8, 4, 2],
        verify=True,
    )
    np.save(os.path.join(RAW_DIR, '221.npy'), L.astype(np.int16))
    _write_single_spec(
        '221_mirefen_pc.yaml', sp,
        '# GENERATED by mapgen/layouts/grand_pcs_phase2a.py (pckit.py Phase 2A): Mirefen Pokémon Center (21x16, TS 34).\n',
    )
    results.append((221, 'Mirefen Pokémon Center', 'town', 'underveil', 'MF_PC', 220, (8, 15), sp['_anchors']['arrive'], sp['_verify']))

    # -------------------------------------------------------------------------
    # 6. Map 241 — Cindervault Pokémon Center (Capital 25x18, cogsworth, CV_PC)
    # -------------------------------------------------------------------------
    L, sp = pckit.build_grand_pc(
        241, 'Cindervault Pokémon Center',
        theme='cogsworth', size='capital',
        exit_to='CV_PC', parent=240,
        healing_spot=[240, 7, 21], map_position=[0, 24, 8],
        has_mart=True,
        mart_items=CINDERVAULT_ITEMS,
        mart_greeting="Supply Clerk: Welcome to Cindervault's Forge Center! Grab Burn Heals and Hyper Potions before stepping into The Foundry.",
        npc_specs=[],
        screen_ruby=(
            'pbMessage(_INTL("ACCORD BROADCAST — Cindervault Forge Terraces: Caldera draft pressure steady. '
            'Hearthguild bellows shifts rotate on the sixth bell."))'
        ),
        board_ruby=(
            'pbMessage(_INTL("WARDENS\' CIRCULAR — Ashkaar Dispatch: Warden Brann\'s Foundry Gym runs on the Volcanic field. '
            'Cool your team and stock Burn Heals before the climb to Pyre Keep!"))'
        ),
        extra_events=[
            _npc('Ashkaar Traveler', s0, 'NPC 20', 'up', [
                "Ashkaar Traveler: Best kettle in Cindervault—you don't even have to light the grate under it when the caldera runs hot.",
                "Ashkaar Traveler: If you're heading into The Foundry, heal up first. Brann's Volcanic field makes Fire moves hit like a falling anvil.",
            ]),
            _npc('Gale Post Clerk', s1, 'NPC 14', 'left', [
                "Gale Post Clerk: Gale Post — Cindervault Branch. Mail from the eastern passes has been thin since the Dominar's envoys rode in.",
                "Gale Post Clerk: Still sorting dispatches for the Hearthguild, though. Iron-sealed envelopes don't melt in the updrafts.",
            ]),
            _npc('Hearthguild Apprentice', s2, 'NPC 18', 'up', [
                "Apprentice: Red-brick arches keep the ash outside while the brass lamps burn clean all night. Best hall on the Forge Terraces!",
            ]),
        ],
        tone=[12, 4, -8, 0],
        verify=True,
    )
    np.save(os.path.join(RAW_DIR, '241.npy'), L.astype(np.int16))
    _write_single_spec(
        '241_cindervault_pc.yaml', sp,
        '# GENERATED by mapgen/layouts/grand_pcs_phase2a.py (pckit.py Phase 2A): Cindervault Pokémon Center (25x18, TS 34).\n',
    )
    results.append((241, 'Cindervault Pokémon Center', 'capital', 'cogsworth', 'CV_PC', 240, (7, 20), sp['_anchors']['arrive'], sp['_verify']))

    # -------------------------------------------------------------------------
    # 7. Map 261 — Ironreach Pokémon Center (Capital 25x18, cogsworth, IR_PC)
    # -------------------------------------------------------------------------
    L, sp = pckit.build_grand_pc(
        261, 'Ironreach Pokémon Center',
        theme='cogsworth', size='capital',
        exit_to='IR_PC', parent=260,
        healing_spot=[260, 8, 14], map_position=[0, 16, 13],
        has_mart=True,
        mart_items=IRONREACH_ITEMS,
        mart_greeting="Supply Clerk: Welcome to Ironreach's Grand Center! Stock up on Hyper Potions and Full Heals before stepping into the Iron Pit!",
        npc_specs=[],
        screen_ruby=(
            'pbMessage(_INTL("ACCORD BROADCAST — Ironreach Pit Quarter: The Conclave of the Accord convenes in the Iron Pit east of the plaza. '
            'Long Drop cage lift on priority schedule."))'
        ),
        board_ruby=(
            'pbMessage(_INTL("WARDENS\' CIRCULAR — Ironreach Shaft Branch: Warden Kaito Ren\'s Gym sits south of the plaza. '
            'The Ironreach Open brackets are posted outside the Pit rails."))'
        ),
        extra_events=[
            _npc('Off-Duty Miner', s0, 'NPC 20', 'up', [
                "Off-Duty Miner: Best iron kettle in Nadir sits right on this stove. Keeps the coal dust down after a twelve-hour shift.",
            ]),
            {
                'type': 'event',
                'name': 'Gale Post Clerk',
                'at': list(s1),
                'pages': [
                    {
                        'graphic': {'sprite': 'NPC 14', 'dir': 'right'},
                        'trigger': 'action',
                        'move': 'fixed',
                        'commands': [
                            'Gale Post Clerk: Gale Post — Ironreach Shaft Branch! Mail sacks come down on the same winch as the ore.',
                            'Gale Post Clerk: Professor Larch dropped a sealed dispatch for you on her way off the Ashmarch:',
                            '"Ironreach: Kaito Ren keeps a straight house. If anything in the Conclave starts humming, walk away. Lecture Eleven stands. — I.L."',
                            {'selfswitch': ['A', True]},
                        ],
                    },
                    {
                        'cond': {'self': 'A'},
                        'graphic': {'sprite': 'NPC 14', 'dir': 'right'},
                        'trigger': 'action',
                        'move': 'fixed',
                        'commands': [
                            'Gale Post Clerk: Odessa herself slid down a courier rope into the Iron Pit earlier — refused to queue forty minutes for the cage lift!',
                        ],
                    },
                ],
            },
            _npc('Pit Veteran', s2, 'trainer_BLACKBELT', 'left', [
                "Pit Veteran: Every knockout in the Iron Pit or Kaito's Colosseum rouses the crowd — and a loud crowd makes Fighting moves hit even harder!",
                "Pit Veteran: Psychic and Flying moves cut straight over their guard, and Fairy-types don't flinch at the roar.",
            ]),
        ],
        tone=[4, 2, -2, 4],
        verify=True,
    )
    np.save(os.path.join(RAW_DIR, '261.npy'), L.astype(np.int16))
    _write_single_spec(
        '261_ironreach_pc.yaml', sp,
        '# GENERATED by mapgen/layouts/grand_pcs_phase2a.py (pckit.py Phase 2A): Ironreach Pokémon Center (25x18, TS 34).\n',
    )
    results.append((261, 'Ironreach Pokémon Center', 'capital', 'cogsworth', 'IR_PC', 260, (8, 13), sp['_anchors']['arrive'], sp['_verify']))

    # -------------------------------------------------------------------------
    # 8. Map 281 — Verdance Pokémon Center (Capital 25x18, verdance, C280_PC)
    # -------------------------------------------------------------------------
    L, sp = pckit.build_grand_pc(
        281, 'Verdance Pokémon Center',
        theme='verdance', size='capital',
        exit_to='C280_PC', parent=280,
        healing_spot=[280, 50, 66], map_position=[0, 9, 10],
        has_mart=True,
        mart_items=VERDANCE_ITEMS,
        mart_greeting="Apothecary Clerk: Welcome to Verdance's Conservatory Center! Fresh League tonics, Antidotes, and Poké Balls right here.",
        npc_specs=[],
        screen_ruby=(
            'pbMessage(_INTL("ACCORD BROADCAST — Verdance Market Terraces: Glasshouse Ward shutters opened for morning sun. '
            'Pilgrims bound for the Cathedral of the Evergreen please use the east terrace stair."))'
        ),
        board_ruby=(
            'pbMessage(_INTL("WARDENS\' CIRCULAR — Elowen Conservatory: Briar Hall and the Cathedral stand above the Market Terraces. '
            'Keep status cures ready before entering the Heartgarden."))'
        ),
        extra_events=[
            _npc('Conservatory Botanist', s0, 'NPC 20', 'right', [
                "Botanist: Glasshouse tile keeps the air humid enough for our indoor ficus and bonsai specimens all year.",
            ]),
            _npc('Pilgrim', s1, 'NPC 11', 'left', [
                "Pilgrim: Eighteen windows in the cathedral, and they left one clear. [TODO story]",
            ]),
            _npc('Herbalist Apprentice', s2, 'NPC 14', 'up', [
                "Apprentice: The east apothecary desk carries Antidotes, Paralyze Heals, and fresh League tonics!",
            ]),
        ],
        tone=[-2, 8, -4, 0],
        verify=True,
    )
    np.save(os.path.join(RAW_DIR, '281.npy'), L.astype(np.int16))
    _patch_multidoc_first(
        '281_verdance_interiors.yaml', 281, sp,
        '# Verdance Botanical Interiors (281: Grand Capital 25x18 via pckit.py, Phase 2A; 282 Verdance Mart preserved byte-identical).\n',
    )
    results.append((281, 'Verdance Pokémon Center', 'capital', 'verdance', 'C280_PC', 280, (50, 65), sp['_anchors']['arrive'], sp['_verify']))

    # -------------------------------------------------------------------------
    # 9. Map 301 — Rimeholt Pokémon Center (Capital 25x18, rimeholt, RH_PC)
    # -------------------------------------------------------------------------
    L, sp = pckit.build_grand_pc(
        301, 'Rimeholt Pokémon Center',
        theme='rimeholt', size='capital',
        exit_to='RH_PC', parent=300,
        healing_spot=[300, 10, 15], map_position=[0, 3, 2],
        has_mart=True,
        mart_items=RIMEHOLT_ITEMS,
        mart_greeting="Supply Clerk: Welcome to Rimeholt's Timber Hall! Stock up on Ice Heals, Dive Balls, and Hyper Potions before braving the harbour winds.",
        npc_specs=[],
        screen_ruby=(
            'pbMessage(_INTL("ACCORD BROADCAST — Rimeholt Thane\'s Harbour: Sled Market open under lantern-light. '
            'Pack warm gear before crossing the Mast Glacier toward Anchorhold."))'
        ),
        board_ruby=(
            'pbMessage(_INTL("WARDENS\' CIRCULAR — Isenmar Harbour Dispatch: Warden Anja Sorrel\'s Frozen Lake Gym lies north of the docks. '
            'Whalebone Keep bells ring on the hour."))'
        ),
        extra_events=[
            _npc('Sled-Driver', s0, 'NPC 20', 'up', [
                "Sled-Driver: Nothing beats a cast-iron kettle after crossing the Whalebone Road. Even the towers can't match real birchwood heat.",
            ]),
            {
                'type': 'event',
                'name': 'Gale Post Clerk',
                'at': list(s1),
                'pages': [
                    {
                        'graphic': {'sprite': 'NPC 14', 'dir': 'right'},
                        'trigger': 'action',
                        'move': 'fixed',
                        'commands': [
                            "Gale Post Clerk: Gale Post — Rimeholt Harbour Relay! Here's the latest Wardens' Circular off the line:",
                            "\"EBB GUILD VOTES TO STRIKE IF THE THANE'S LEVY COMES DOWN THE ROAD. If you're a Warden and you've got sleds, don't lend them to a war. — Marisol Reyes\"",
                            '"Rotom says hi. — Rook"',
                            {'selfswitch': ['A', True]},
                        ],
                    },
                    {
                        'cond': {'self': 'A'},
                        'graphic': {'sprite': 'NPC 14', 'dir': 'right'},
                        'trigger': 'action',
                        'move': 'fixed',
                        'commands': [
                            'Gale Post Clerk: Airship mail from Skyreach meets our sled-relays out at Anchorhold on the Mast Glacier. Stay warm out there!',
                        ],
                    },
                ],
            },
            _npc('Harbour Skald', s2, 'NPC 22', 'left', [
                "Harbour Skald: Warden Anja fights on the Frozen Lake field — Ice moves strike half again as hard, and skaters pick up speed.",
                "Harbour Skald: Heavy Fire or Earthquake blows crack the lake into open Water Surface — though watch out for her Mega Glalie sealing those cracks shut!",
            ]),
        ],
        tone=[12, 4, -10, 0],
        verify=True,
    )
    np.save(os.path.join(RAW_DIR, '301.npy'), L.astype(np.int16))
    _write_single_spec(
        '301_rimeholt_pc.yaml', sp,
        '# GENERATED by mapgen/layouts/grand_pcs_phase2a.py (pckit.py Phase 2A): Rimeholt Pokémon Center (25x18, TS 34).\n',
    )
    results.append((301, 'Rimeholt Pokémon Center', 'capital', 'rimeholt', 'RH_PC', 300, (10, 14), sp['_anchors']['arrive'], sp['_verify']))

    # -------------------------------------------------------------------------
    # 10. Map 321 — Skyreach Pokémon Center (Capital 25x18, lucent, SR_PC)
    #     Preserves Mandate Arch Screen ($game_variables[133]), Wardens Circular Board
    #     (pf_choice(:ch11_anja)), and places STOVE_KETTLE beside Grounded Porter!
    # -------------------------------------------------------------------------
    skyreach_screen_ruby = (
        'if $game_variables[133].to_i >= 7\n'
        '  pbMessage(_INTL("MANDATE ARCH SCREEN: ◆ FELLOWSHIP STATUS: SUSPENDED ◆ Please present yourself to a Directorate officer."))\n'
        'else\n'
        '  pbMessage(_INTL("MANDATE ARCH SCREEN: ◆ PRIORITY GUEST ◆ Welcome to Skyreach, {1}. Curfew begins at 21:00.", $player ? $player.name : "Traveller"))\n'
        'end'
    )
    skyreach_board_ruby = (
        'pbMessage(_INTL("WARDENS\' CIRCULAR — Posted from the Elowen border:"))\n'
        'pbMessage(_INTL("\\"THORNGUARD COUNTED FOUR THOUSAND AND TWELVE. THEY COUNTED THE BABIES TWICE. I MADE THEM. — J.H., WARDEN OF VERDANCE.\\""))\n'
        'pbMessage(_INTL("Margin reply (Dorian Pell): *(Applause.)*"))\n'
        'if (pf_choice(:ch11_anja) == :let_confess rescue false)\n'
        '  pbMessage(_INTL("Margin reply (Anja Sorrel): \\"Twice is right. They\\\'re heavy.\\""))\n'
        'end'
    )
    L, sp = pckit.build_grand_pc(
        321, 'Skyreach Pokémon Center',
        theme='lucent', size='capital',
        exit_to='SR_PC', parent=320,
        healing_spot=[320, 8, 19], map_position=[0, 19, 14],
        has_mart=True,
        mart_items=LATE_CAPITAL_ITEMS,
        mart_greeting="Supply Clerk: Welcome to Skyreach's Mast Ward Center! Grab Max Potions or Full Heals before crossing the skybridges.",
        npc_specs=[],
        screen_name='Mandate Arch Screen',
        screen_ruby=skyreach_screen_ruby,
        board_ruby=skyreach_board_ruby,
        hearth_override=pckit.STOVE_KETTLE,   # Matches Grounded Porter's warm-tea-by-stove dialogue!
        extra_events=[
            _npc('Grounded Porter', s0, 'NPC 20', 'up', [
                "Porter: My legs still shake from climbing the Cloudstair with sixty pounds of Rimeholt dispatches. Warm tea by this stove is worth a badge of its own.",
            ]),
            _npc('Airship Navigator', s1, 'trainer_COOLTRAINER_M', 'left', [
                "Navigator: Heading into Odessa's Gale Post Gym? Respect the Stormfront field!",
                "Navigator: Flying and Electric moves pack an extra wallop, Hurricane and Thunder never miss, and Tailwind holds for six whole turns — bring Rock, Ice, or Electric answers!",
            ]),
            _npc('Gale Post Desk Clerk', s2, 'NPC 14', 'up', [
                "Gale Post Clerk: Welcome to Skyreach's Mast Ward branch! Every parcel bound for Crownhaven or the frozen north passes right over our roofs.",
                "Gale Post Clerk: Step across the plaza east to Gale Post Hall if you're looking for Postmaster Halloran or Warden Odessa!",
            ]),
        ],
        tone=[2, 2, 10, 0],
        verify=True,
    )
    np.save(os.path.join(RAW_DIR, '321.npy'), L.astype(np.int16))
    _write_single_spec(
        '321_skyreach_pc.yaml', sp,
        '# GENERATED by mapgen/layouts/grand_pcs_phase2a.py (pckit.py Phase 2A): Skyreach Pokémon Center (25x18, TS 34).\n',
    )
    results.append((321, 'Skyreach Pokémon Center', 'capital', 'lucent', 'SR_PC', 320, (8, 18), sp['_anchors']['arrive'], sp['_verify']))

    # -------------------------------------------------------------------------
    # 11. Map 341 — Lucent Pokémon Center (Capital 25x18, lucent, LUC_PC)
    #     Preserves Accord Broadcast Screen (S137 / V134), Wardens Circular Board (S137),
    #     Scholar Rest Bench (V134==7 + pfm_set(:lucent_woke_tribunal_day)), and all NPCs!
    # -------------------------------------------------------------------------
    lucent_screen_ruby = (
        'if $game_switches[137]\n'
        '  pbMessage(_INTL("ACCORD BROADCAST: ◆ SEISMIC ALERT ◆ Tremors recorded on all eighteen Imprints. Coastal recession reported off Zenith."))\n'
        'elsif $game_variables[134].to_i >= 8\n'
        '  pbMessage(_INTL("\\\\pf[VOSS,sad]Director Voss (Screen): \'If any Meridian contractor acted outside the law, they acted alone. I am appalled. I\'ve ordered a full inquiry.\'"))\n'
        '  pbMessage(_INTL("TICKER: ◆ MERIDIAN APPROVAL +4 · \'DIRECTOR\'S CANDOUR PRAISED\' ◆"))\n'
        'else\n'
        '  pbMessage(_INTL("ACCORD BROADCAST: Lucent Athenaeum Tribunal convenes in the Glass Court (Tribunal Ward, east). Keep noise below hall threshold."))\n'
        'end'
    )
    lucent_board_ruby = (
        'pbMessage(_INTL("WARDENS\' CIRCULAR — Lucent Athenaeum Dispatch:"))\n'
        'pbMessage(_INTL("Juno: \\"LUCENT BY THE MERE. TRIBUNAL IN FIVE DAYS. I\'VE WRITTEN THE SPEECH ELEVEN TIMES.\\""))\n'
        'pbMessage(_INTL("Margin reply (Kaito): \\"Stop at ten.\\""))\n'
        'if $game_switches[137]\n'
        '  pbMessage(_INTL("Fresh ink below, hurried (Ilsa Marr): \\"All eighteen needles broke at once. The Speculum is cracked. God help us.\\""))\n'
        'end'
    )
    lucent_rest_ruby = (
        'if $game_variables[134].to_i == 7\n'
        '  if pbConfirmMessage(_INTL("A quiet scholar\'s rest bench beside the warm hearth. The Tribunal convenes in the morning — rest until dawn?"))\n'
        '    pbFadeOutIn do\n'
        '      $player.heal_party if $player\n'
        '      pfm_set(:lucent_woke_tribunal_day) if defined?(pfm_set)\n'
        '    end\n'
        '    pbSEPlay("Mining reveal", 75, 110)\n'
        '    pbMessage(_INTL("(Morning breaks white through the high panes. Across the Tribunal Ward to the east, the Glass Court\'s bells begin to toll.)"))\n'
        '    pbMessage(_INTL("(Your Pokémon are fully rested. The Accord\'s tribunal is gathering east in the Tribunal Ward.)"))\n'
        '  end\n'
        'else\n'
        '  if pbConfirmMessage(_INTL("A quiet cushioned alcove for visiting scholars. Take a short breather here?"))\n'
        '    pbFadeOutIn { $player.heal_party if $player }\n'
        '    pbMessage(_INTL("You and your Pokémon feel refreshed and calm."))\n'
        '  end\n'
        'end'
    )
    L, sp = pckit.build_grand_pc(
        341, 'Lucent Pokémon Center',
        theme='lucent', size='capital',
        exit_to='LUC_PC', parent=340,
        healing_spot=[340, 10, 22], map_position=[0, 28, 16],
        has_mart=True,
        mart_items=LATE_CAPITAL_ITEMS,
        mart_greeting="Supply Clerk: Welcome to Lucent Athenaeum's Grand Center! Need Max Potions or Full Heals before the Tribunal session?",
        npc_specs=[],
        screen_name='Accord Broadcast Screen',
        screen_ruby=lucent_screen_ruby,
        board_ruby=lucent_board_ruby,
        rest_names=('Scholar Rest Bench', 'Scholar Rest Bench East'),
        rest_ruby=lucent_rest_ruby,
        extra_events=[
            _npc('Athenaeum Novice', s0, 'trainer_PSYCHIC_F', 'right', [
                "Athenaeum Novice: Down here in Lucent, battles unfold on a Mindscape Field — Psychic moves hit harder, and calm minds see right through tricks.",
                "Athenaeum Novice: Step through the Mirror-Arch up to The Speculum, though, and everything flips into an Inverse Field. Bring answers that normally get resisted!",
            ]),
            _npc('Accord Coachman', s1, 'NPC 20', 'left', [
                "Coachman: Drove the Wardens' delegation straight up from the Crown Road. The Tribunal Ward east of here is packed wall-to-wall with lawyers and press.",
                "Coachman: If you need a quiet hour before tomorrow's session, that cushioned alcove by the west hearth is open to guests.",
            ]),
            _npc('Archive Clerk', s2, 'NPC 14', 'up', [
                "Archive Clerk: Having a League supply counter right inside the Grand Center saves half an hour before every Tribunal session.",
            ]),
        ],
        tone=[4, 4, 12, 0],
        verify=True,
    )
    np.save(os.path.join(RAW_DIR, '341.npy'), L.astype(np.int16))
    _write_single_spec(
        '341_lucent_pc.yaml', sp,
        '# GENERATED by mapgen/layouts/grand_pcs_phase2a.py (pckit.py Phase 2A): Lucent Pokémon Center (25x18, TS 34).\n',
    )
    results.append((341, 'Lucent Pokémon Center', 'capital', 'lucent', 'LUC_PC', 340, (10, 21), sp['_anchors']['arrive'], sp['_verify']))

    # -------------------------------------------------------------------------
    # 12. Map 571 — Frostwick Pokémon Center (Town 21x16, rimeholt, FW_PC)
    #     Preserves Nurse Joy's exact `$player.party_count == 0` prepend!
    # -------------------------------------------------------------------------
    frostwick_nurse_prepend = [{
        'if': '$player.party_count == 0',
        'then': [
            "\\rOh, you don't have one yet! Come back when you do. I'll act surprised.",
            {'exit': True},
        ],
    }]
    L, sp = pckit.build_grand_pc(
        571, 'Frostwick Pokémon Center',
        theme='rimeholt', size='town',
        exit_to='FW_PC', parent=570,
        healing_spot=[570, 6, 35], map_position=[0, 6, 12],
        has_mart=True,
        mart_items=ACT1_EARLY_ITEMS,
        mart_greeting="Supply Clerk: Welcome to Frostwick's timber Center! Grab Ice Heals or Potions here before heading into the northern pines.",
        npc_specs=[],
        nurse_prepend=frostwick_nurse_prepend,
        screen_ruby=(
            'pbMessage(_INTL("ACCORD BROADCAST — Frostwick Border Post: Snowfall light along the Rimewood trail. '
            'The Exchange and Two Hearths remain open through the evening."))'
        ),
        board_ruby=(
            'pbMessage(_INTL("WARDENS\' CIRCULAR — Frostwick Notice: Border roads between Elowen and Isenmar are plowed through dusk. '
            'Carry Ice Heals on the northern pass!"))'
        ),
        extra_events=[
            _npc('Border Woodsman', t0, 'NPC 20', 'right', [
                "Woodsman: Pull up by the cast-iron stove, friend. Cedar beams and a hot kettle keep the Rimewood chill right out the door.",
            ]),
            _npc('Local', t1, 'NPC 08', 'down', [
                "Two kingdoms, one nurse. She's the only person in town nobody argues with.",
            ]),
            _npc('Frostwick Skier', t2, 'NPC 14', 'up', [
                "Skier: Best oak floorboards on the northern border! Warm your boots on the rug before heading back up the pass.",
            ]),
        ],
        tone=[10, 4, -8, 0],
        verify=True,
    )
    np.save(os.path.join(RAW_DIR, '571.npy'), L.astype(np.int16))
    _patch_multidoc_first(
        '571_frostwick_interiors.yaml', 571, sp,
        '# Frostwick alpine interiors (571: Grand Town 21x16 via pckit.py, Phase 2A; 572-576 preserved byte-identical).\n',
    )
    results.append((571, 'Frostwick Pokémon Center', 'town', 'rimeholt', 'FW_PC', 570, (6, 34), sp['_anchors']['arrive'], sp['_verify']))

    # -------------------------------------------------------------------------
    # 13. Map 591 — Brassfall Pokémon Center (Town 21x16, rimeholt, T590_PC)
    #     Preserves Center Supply Clerk EXACT greeting + items AND Gale Post Clerk
    #     Juno's CH5_STEP=1 + pfm_quest(:ch5_eighteen_roads) trigger!
    # -------------------------------------------------------------------------
    L, sp = pckit.build_grand_pc(
        591, 'Brassfall Pokémon Center',
        theme='rimeholt', size='town',
        exit_to='T590_PC', parent=590,
        healing_spot=[590, 11, 22], map_position=[0, 7, 7],
        has_mart=True,
        mart_name='Center Supply Clerk',
        mart_sprite='NPC 19',
        mart_greeting="Supply Clerk: Meridian's company store outside only takes scrip, so the League Center keeps real coin supplies right here. What do you need?",
        mart_items=BRASSFALL_ITEMS,
        npc_specs=[],
        screen_ruby=(
            'pbMessage(_INTL("ACCORD BROADCAST — Brassfall Lock Station: Icefall Locks lift operating on auxiliary charge. '
            'Travellers bound east for the Crown Road check lock clearance outside."))'
        ),
        board_ruby=(
            'pbMessage(_INTL("WARDENS\' CIRCULAR — Brassfall Lock Post: The Four Ways inn stands east past Coppice Ride. '
            'Stock coin supplies inside before ascending the locks!"))'
        ),
        extra_events=[
            _npc('Lock Road Traveler', t0, 'NPC 20', 'up', [
                "Traveler: Climbing the Icefall Locks on foot is a haul, friend. If you've got an Electric-type — or a spare Cell Battery from the old Sluiceworks — the lift-boy outside can wake the frozen Ice Elevator!",
                "Traveler: And keep warm by the stove. Isenmar frost doesn't let go till you crest the top lock into Elowen.",
            ]),
            {
                'type': 'event',
                'name': 'Gale Post Clerk',
                'at': list(t1),
                'pages': [
                    {
                        'graphic': {'sprite': 'NPC 14', 'dir': 'right'},
                        'trigger': 'action',
                        'move': 'fixed',
                        'commands': [
                            'Gale Post Clerk: Gale Post Express! A letter arrived from Elowen with your name on it — green ink, and three exclamation marks on the envelope.',
                            '"\\PN!!! Uncle Rowan was invited to Meridian\'s gala in Lumen (the TENTH YEAR OF LIGHT, with AIRSHIPS) and he\'s got Warden business, again, so he gave me his invitation and said, \'Go and eat their little cakes for me, Juno. All of them.\'"',
                            '"He\'s never once missed a chance to tell Meridian what he thinks of them. I think he\'s being nice to me. He\'s been very nice to me lately. It\'s a bit worrying."',
                            '"I\'m coming down the Prism Falls road. Meet me at the Four Ways on the Crown Road? It\'s the inn with the signpost that points at four kingdoms. You can\'t miss it. FOUR KINGDOMS. — Juno"',
                            '"P.S. The Spewpa evolved. It\'s a Vivillon now, and it\'s still rude."',
                            {
                                'if': '$game_variables[125] < 1',
                                'then': [
                                    {'var': ['CH5_STEP', 1]},
                                    {'script': 'pfm_quest(:ch5_eighteen_roads, "Eighteen Roads", "Meet Juno at the Four Ways on Wallshadow Row, then go on to Lumen.")'},
                                ],
                                'else': [],
                            },
                            {'selfswitch': ['A', True]},
                        ],
                    },
                    {
                        'cond': {'self': 'A'},
                        'graphic': {'sprite': 'NPC 14', 'dir': 'right'},
                        'trigger': 'action',
                        'move': 'fixed',
                        'commands': [
                            'Gale Post Clerk: No fresh mail from Elowen yet. The Four Ways inn is east over the Icefall Locks and along Coppice Ride!',
                        ],
                    },
                ],
            },
            _npc("Lockmaster's Mate", t2, 'NPC 17', 'up', [
                "Lockmaster's Mate: Meridian pays the lock crews in scrip, so half the town relies on this Center's real-coin supply desk when winter hits.",
            ]),
        ],
        tone=[8, 3, -8, 0],
        verify=True,
    )
    np.save(os.path.join(RAW_DIR, '591.npy'), L.astype(np.int16))
    _write_single_spec(
        '591_brassfall_pc.yaml', sp,
        '# GENERATED by mapgen/layouts/grand_pcs_phase2a.py (pckit.py Phase 2A): Brassfall Pokémon Center (21x16, TS 34).\n',
    )
    results.append((591, 'Brassfall Pokémon Center', 'town', 'rimeholt', 'T590_PC', 590, (11, 21), sp['_anchors']['arrive'], sp['_verify']))

    # -------------------------------------------------------------------------
    # 14. Map 611 — Copperdune Pokémon Center (Town 21x16, duneholt, CD_PC)
    # -------------------------------------------------------------------------
    L, sp = pckit.build_grand_pc(
        611, 'Copperdune Pokémon Center',
        theme='duneholt', size='town',
        exit_to='CD_PC', parent=610,
        healing_spot=[610, 29, 12], map_position=[0, 15, 5],
        has_mart=True,
        mart_items=DESERT_ITEMS,
        mart_greeting="Supply Clerk: Welcome to Copperdune Relay! Stock up on Desert supplies before taking the Rib Road north to Duneholt.",
        npc_specs=[],
        screen_ruby=(
            'pbMessage(_INTL("ACCORD BROADCAST — Copperdune Relay: Sand-runner caravans departing north along the Rib Road at dusk. '
            'Carry Burn Heals and Escape Ropes across the Brass Dunes."))'
        ),
        board_ruby=(
            'pbMessage(_INTL("WARDENS\' CIRCULAR — Copperdune Post: Duneholt lies north along the Rib Road; '
            'Candle Down and Lumen lie south across the Brass Dunes."))'
        ),
        extra_events=[
            _npc('Gale Post Clerk', t0, 'NPC 14', 'right', [
                "Gale Post Clerk: Gale Post — Copperdune Relay! Our couriers swap from rail-speeders to sand-runners right outside this door.",
                "Gale Post Clerk: Mail bound for Duneholt rides north along the Rib Road; everything south heads back across the Brass Dunes toward Lumen.",
            ]),
            _npc('Off-Duty Rail Ganger', t1, 'NPC 18', 'left', [
                "Rail Ganger: Three times Meridian laid brass track across the dunes, and three times the sand swallowed it whole.",
                "Rail Ganger: At least the Pokémon Center's cistern never goes dry — best rest stop between Candle Down and Duneholt!",
            ]),
            _npc('Caravan Scout', t2, 'NPC 20', 'up', [
                "Caravan Scout: Heading north to challenge Warden Sahar at Duneholt's Dig? Remember — Ground-types rule the Desert field, so pack Water, Grass, or Ice!",
            ]),
        ],
        tone=[12, 6, -8, 0],
        verify=True,
    )
    np.save(os.path.join(RAW_DIR, '611.npy'), L.astype(np.int16))
    _write_single_spec(
        '611_copperdune_pc.yaml', sp,
        '# GENERATED by mapgen/layouts/grand_pcs_phase2a.py (pckit.py Phase 2A): Copperdune Pokémon Center (21x16, TS 34).\n',
    )
    results.append((611, 'Copperdune Pokémon Center', 'town', 'duneholt', 'CD_PC', 610, (29, 11), sp['_anchors']['arrive'], sp['_verify']))

    print('\n=== PHASE 2A: ALL 14 GRAND REGIONAL POKÉMON CENTERS GENERATED & VERIFIED ===')
    for mid, nm, sz, th, lk, par, door, arr, st in results:
        print(
            f'  PASS Map {mid:3d} {nm:28s} | {sz:7s} {st["size"][0]}x{st["size"][1]} '
            f'| theme={th:9s} | link={lk:7s} <-> Map {par} door={door} -> arrive={arr} '
            f'| BFS={st["bfs_cells"]:3d} c80={st["counters_verified"]:2d} pg={st["passguard_hits"]} ot={st["over_triggers"]} void={st["viewport_void_px"]}'
        )
    print(f'Total upgraded & verified: {len(results)}/14')
    return results


if __name__ == '__main__':
    build_all_14()
