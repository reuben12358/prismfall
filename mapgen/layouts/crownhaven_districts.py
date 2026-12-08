#!/usr/bin/env python3
"""mapgen/layouts/crownhaven_districts.py — Act V Batch 5C-2 (Part B): Crownhaven Outdoor Districts &
Festival Grounds (5 Maps: 495, 496, 497, 498, 499).

Companion module `mapgen/layouts/crownhaven_finale.py` builds the 5 Temple-Arena, Accord Palace
Entrance Hall & Concordance Spire interiors (490, 491, 492, 493, 494).

Native Prismfall v2 Sovereign Imperial Outdoor District Architecture (TS 55 PF Rejuv City,
5-row stone & white-marble cliffs `lmw5_ch`/`rw5_ch`/`shs5_ch`, ZERO automated outdoor
`depthkit.py` cast-shadow strips, full `rubric: true` verification):
  - 495 Temple-Arena of the Blessing - Processional Plaza (50x40, TS 55, :GRAND_STAGE, rubric: true)
      * Monumental white-marble & gold grand processional terrace ascending via 5-row marble cliffs to
        the colossal Temple-Arena cathedral-colosseum (`cv_lantern` flanked by `gt_tower`, `lb_council`,
        `lb_gate`), central `lm_sun` prism-sunburst plaza, twin reflecting pools, 18 ceremonial banners
        & braziers (`pf_banner_read(1..18)`), delegation viewing stands, West Entry `(2, 20)` <-> 483
        Upper Crownhaven `(68, 12)`, South Processional Way <-> 499 Festival Grounds, North Grand Portal
        <-> 490 Hall of Eighteen Doors `(12, 17)`!
  - 496 Lower Crownhaven - Market Ring (50x36, TS 55, :GRAND_STAGE, rubric: true)
      * Bustling multi-tier crater-floor imperial market square with Gen 5 European shops (`sp_cloth`,
        `sp_books`, `sp_bake`, `sp_cafe`, `sp_masks`, `sp_chand`, `sp_pots`, `sp_inn`, `cv_mart`,
        `lb_council` Hall of Petitions, `pf_stall0..4`), central `pf_fountain` & `lm_sun` plaza,
        6 specialty endgame vendors (Evolution Stones/Gear, Competitive Held Items, Vitamins/Mints,
        Endgame TMs/Field Seeds, Incenses/Exotics, Imperial Apothecary — 100% PBS-verified!), Hall of
        Petitions Trial Board (`pf_trial_board(:CROWNHAVEN)`), Clerk-Superior Amadeus Fenwright
        (`pf_trial_keeper(:CROWNHAVEN)`), East Entry `(47, 18)` <-> 480 Lower Crownhaven `(3, 38)`!
  - 497 Lower Crownhaven - Pilgrims' Quarter (44x32, TS 55, :GRAND_STAGE, rubric: true)
      * Intimate 2-tier old-quarter neighborhood of pilgrims and Fixed families (`th_a`, `th_b`, `th_d`,
        `th_h`, `th_o`, `th_t`, `th_u`, `lb_l4a`, `lb_l5a`, `lb_l6a`, `sp_tav` Soup Kitchen & Shelter),
        lantern-lit community hearth with free hot-soup heal, quiet candlelight shrine corner, Pilgrims'
        Quarter Community Board (`pf_trial_board(:CROWNHAVEN)`), compassionate canon dialogue about the
        Fixed and the Tuning, East Entry `(41, 16)` <-> 480 Lower Crownhaven `(3, 59)`!
  - 498 Concordance Spire - Exterior (36x36, TS 55, :GRAND_STAGE, rubric: true)
      * Elevated ancient white-stone archive plaza framed by 5-row caldera cliffs around the towering
        Concordance Spire (`lb_spire` flanked by `lb_lab`, `lm_fountain`, `lm_statue`, `lm_sun`),
        Concordance Spire Scaffold Glassfall Sliver (`S631`), West Entry `(2, 18)` <-> 480 Lower
        Crownhaven `(88, 38)`, Grand Spire Portal <-> 493 Concordance Spire Lobby `(12, 17)`!
  - 499 Festival Grounds - Court of Eight Pavilions (60x44, TS 55, Ingido Plateau, :GRAND_STAGE, rubric: true)
      * Grand celebratory Festival Grounds featuring 8 distinct themed Kingdom Pavilions (Elowen, Isenmar,
        Ashkaar, Zenith, Ossaria, Antumbra, Nadir, Crownhaven Host), live Grounds Ladder Rungs #1-#10
        (`pf_ladder(...)`) + Grounds Ladder Master (`pf_ladder_run`), Warden hangouts, Street-Food Sweets
        Stall gift Alcremie "Festival" Lv 60 (`S629`), Larch's 100-Sliver Stall (`S632`), Lost-Property
        eel receipt cameo, Pavilion Line 4-inch border dispute cameo, Exhibition/Bracket kiosk, West Entry
        `(2, 22)` <-> 480 Lower Crownhaven `(88, 16)`, North Processional Way <-> 495 Processional Plaza!

Run:
    /usr/bin/python3 -I mapgen/layouts/crownhaven_districts.py
"""
import os
import sys

import numpy as np

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from rkit import P1
import rcompose as RC
import passguard as PG
import depthkit as DK

# Read-only reuse of verified helpers & constants (NEVER edit Part 1 files!)
import crownhaven_capital as CC
import crownhaven_palace as CP

TID_CITY = CC.TID_CITY  # 55 PF Rejuv City
CH_POS = CC.CH_POS
WARDENS_18 = CP.PLATE_LORE_18

# Local Batch 5C-2 switches (100% free repo-wide: 629..635!)
S_ALCREMIE_GIFT = 629
S_SLIVER_SPIRE = 631
S_LARCH_SLIVER_100 = 632

# Register 5-row cut-stone retaining cliff kit for Pilgrims' Quarter & Spire caldera accents (geometry ONLY — 0 shadows!)
_shs5 = DK.extend_cliff_rows('shs', total_rows=5, register_as='shs5_ch')
_shs5['vines'] = None


# =================================================================================================
# Shared Helpers for Vendors, Banners & Grounds Ladder Challengers
# =================================================================================================
def _vendor_event(name, at, sprite, d, greeting, items):
    items_rb = ', '.join(f':{it}' for it in items)
    sc = (
        f'pbMessage(_INTL({greeting!r}))\n'
        f'pbPokemonMart([{items_rb}])'
    )
    return {
        'type': 'event', 'name': name, 'at': list(at),
        'pages': [{'graphic': {'sprite': sprite, 'dir': d}, 'trigger': 'action', 'commands': [{'script': sc}]}],
    }


def _ladder_npc(name, at, sprite, d, key, kingdom, intro, beaten_line):
    sc = (
        f'if defined?(pf_ladder)\n'
        f'  if pf_ladder_beaten?(:{key})\n'
        f'    pbMessage(_INTL({beaten_line!r}))\n'
        f'  elsif pbConfirmMessage(_INTL({intro!r}))\n'
        f'    pf_ladder(:{key})\n'
        f'  else\n'
        f'    pbMessage(_INTL("The {kingdom} Pavilion\'s challenge flag remains raised whenever you wish to climb the Grounds Ladder."))\n'
        f'  end\n'
        f'else\n'
        f'  pbMessage(_INTL({beaten_line!r}))\n'
        f'end'
    )
    return {
        'type': 'event', 'name': name, 'at': list(at),
        'pages': [{'graphic': {'sprite': sprite, 'dir': d}, 'trigger': 'action', 'commands': [{'script': sc}]}],
    }


def _place_banner_prop(r, events, gym, bx, by, west_side=True):
    """Place a solid ceremonial banner lamp (`lm_bannerlamp_w` / `lm_bannerlamp`) and wire its base to `pf_banner_read`."""
    kind = 'lm_bannerlamp_w' if west_side else 'lm_bannerlamp'
    CC._place_prop(r, kind, bx, by, solid=True)
    num, pname, ptype, warden, kingdom, _lore = WARDENS_18[gym - 1]
    sc = (
        f'pbMessage(_INTL("CEREMONIAL BANNER {num} — {pname.upper()} ({ptype}) · Warden {warden} ({kingdom})."))\n'
        f'if defined?(pf_banner_read)\n'
        f'  pf_banner_read({num})\n'
        f'end'
    )
    events.append({
        'type': 'event', 'name': f'Arena Banner {num}', 'at': [bx, by + 2],
        'pages': [{'trigger': 'action', 'commands': [{'script': sc}]}],
    })


# =================================================================================================
# 6. MAP 495 — TEMPLE-ARENA OF THE BLESSING - PROCESSIONAL PLAZA (50x40, TS 55, ZERO SHADOWS!)
# =================================================================================================
def build_495():
    W, H = 50, 40
    r, m = CC._new_imperial_map(495, W, H, tid=TID_CITY, kit_rows=5)

    # ---- 1. Sculpt 2-Tier Monumental White-Marble & Gold Processional Terrace (5-Row Cliffs!) ----
    m.ht[:, :] = 4  # Outer caldera curtain walls

    # Tier 3 — Upper Temple-Arena Cathedral-Colosseum Sanctuary Platform (ht=3, cliff drop y=16..20!)
    m.ht[3:17, 5:45] = 3

    # Tier 2 — Grand Processional Terrace & Delegation Viewing Plaza (ht=2, walkable y=21..37!)
    m.ht[17:38, 5:45] = 2
    # West Ceremonial Entry Boulevard from 483 Upper Crownhaven (cliff y=13..17, wide clear lane y=18..22!)
    m.ht[14:23, 0:6] = 2
    # South Ceremonial Processional Way to 499 Festival Grounds (8-wide open avenue x=21..28!)
    m.ht[36:40, 21:29] = 2

    # Three 5-Row Imperial Marble Staircases Linking Processional Terrace <-> Temple-Arena Platform (cx=25.0!)
    m.stairs(23, 16, w=5, n=5, c='u')   # Central Grand Processional Stair (x=23..27, y=16..20, cx=25.0!)
    m.stairs(10, 16, w=4, n=5, c='u')   # West Delegation Stair
    m.stairs(36, 16, w=4, n=5, c='u')   # East Delegation Stair

    m.plan_cliffs(rows=5)

    # Twin Ceremonial Reflecting Basins flanking the Central Prism Sunburst Plaza (symmetrical around cx=25.0!)
    pool_mask = np.zeros((H, W), dtype=bool)
    pool_mask[25:30, 8:15] = True
    pool_mask[25:30, 36:43] = True

    E = []
    sign_bases = []

    # ---- 2. Colossal Temple-Arena Cathedral-Colosseum Hero Silhouette (1:2:3 Skyline!) ----
    # Centerpiece: Grand Temple-Arena Portal (`cv_lantern` 12x9 at (19, 5) -> door (25, 13) -> 490 Hall of Eighteen Doors!)
    CC._place_bldg(r, 'cv_lantern', 19, 5)
    E.append({
        'type': 'warp', 'name': 'Temple-Arena Grand Portal', 'at': [25, 13],
        'to': {'map': 490, 'x': 12, 'y': 17, 'dir': 'up'}, 'se': 'Door enter',
    })
    # Flanking Twin Bell/Light Spires (`gt_tower` 3x6)
    CC._place_prop(r, 'gt_tower', 16, 7, solid=True)
    CC._place_prop(r, 'gt_tower', 31, 7, solid=True)
    # West & East Colosseum Wing Halls (`lb_council` & `lb_gate` with crisp door plaques!)
    ev_w, _ = CC._place_bldg(
        r, 'lb_council', 5, 8,
        door_name='West Wardens Entrance',
        plaque="TEMPLE-ARENA — WEST WARDENS' GALLERY.\nReserved for the eighteen Wardens and their Plate reliquaries during Festival week.",
    )
    if ev_w:
        E.append(ev_w)
    ev_e, _ = CC._place_bldg(
        r, 'lb_gate', 35, 9,
        door_name='East Delegations Gallery',
        plaque="TEMPLE-ARENA — EAST DELEGATIONS' GALLERY.\nViewing tier for Velmora's seven crowns, the Concert envoy, and the Meridian box.",
    )
    if ev_e:
        E.append(ev_e)

    # ---- 3. 18 Ceremonial Banners & Eternal Braziers Ringing the Processional Approach ----
    # 9 along West Colonnade & Upper Platform (Gyms 1..9), 9 along East Colonnade & Upper Platform (Gyms 10..18)!
    west_banners = [(7, 13), (15, 13), (17, 13), (18, 21), (18, 25), (18, 29), (18, 33), (20, 34), (15, 34)]
    east_banners = [(32, 13), (34, 13), (42, 13), (32, 21), (32, 25), (32, 29), (32, 33), (30, 34), (35, 34)]
    for i, (bx, by) in enumerate(west_banners):
        _place_banner_prop(r, E, i + 1, bx, by, west_side=True)
    for i, (bx, by) in enumerate(east_banners):
        _place_banner_prop(r, E, 10 + i, bx, by, west_side=False)

    # Eternal Ceremonial Braziers & Winged Marble Statues framing the Grand Portal & Staircase (cx=25.0!)
    for bx, by in ((21, 14), (29, 14), (21, 22), (29, 22), (21, 32), (29, 32)):
        CC._place_prop(r, 'fw_brazier', bx, by, solid=True)
    CC._place_prop(r, 'lm_statue', 13, 22, solid=True)
    CC._place_prop(r, 'lm_statue', 36, 22, solid=True)
    CC._place_prop(r, 'lm_statue', 19, 22, solid=True)
    CC._place_prop(r, 'lm_statue', 30, 22, solid=True)

    # Delegation Viewing Stands (West & East Plaza marble seating, blossom trees & planters!)
    for bx, by in ((8, 31), (11, 31), (8, 34), (11, 34), (38, 31), (41, 31), (38, 34), (41, 34)):
        CC._place_prop(r, 'lm_bench', bx, by, solid=True)
    for px, py in ((6, 24), (6, 30), (43, 24), (43, 30), (14, 15), (35, 15)):
        CC._place_prop(r, 'pf_planter0' if (px + py) % 2 == 0 else 'pf_planter3', px, py, solid=True)
    for tx, ty in ((5, 32), (43, 32), (1, 6), (1, 28), (46, 6), (46, 28)):
        CC._place_prop(r, 'nt_blossom' if (tx + ty) % 2 == 0 else 'nt_tree_pink', tx, ty, solid=True)

    CC._place_rail_row(r, 14, 22, 16)
    CC._place_rail_row(r, 28, 35, 16)

    CC._place_signpost(
        r, E, sign_bases, 'Temple-Arena Monument Plaque', 20, 29,
        "TEMPLE-ARENA OF THE BLESSING — THE MERIDIAN PRISM ARENA.\n"
        "North Portal: Hall of Eighteen Doors & Altar Stage  |  West: Basilica Close  |  South: Court of Eight Pavilions.",
    )
    CC._place_signpost(
        r, E, sign_bases, 'West Approach Sign', 6, 18,
        "WEST: UPPER CROWNHAVEN — BASILICA CLOSE  |  EAST: GRAND PROCESSIONAL PLAZA.",
    )

    # ---- 4. Paint Value-Separated Imperial Ground, Prism Sunburst & Reflecting Pools ----
    m.paint()
    CC._paint_tier_ground(r, 4, [P1('T_f0'), P1('T_f1'), P1('T_f2')], seed=1)
    CC._paint_tier_ground(r, 3, [P1('lm_plaza0'), P1('lm_plaza1')], seed=2)
    CC._paint_tier_ground(r, 2, [P1('lm_pave0'), P1('lm_pave1'), P1('lm_pave2'), P1('lm_pave3')], seed=3)
    CC._paint_tile_rect(r, 19, 22, 31, 36, [P1('lm_plaza0'), P1('lm_plaza1')], seed=7)
    CC._paint_tile_rect(r, 0, 19, 10, 21, [P1('lm_plaza0'), P1('lm_plaza1')], seed=8)

    CC._paint_water_mask(r, pool_mask, auto_name='Ocean', cls_char='w')
    CC._frame_water_coping(r, pool_mask)

    CC._place_sun_mosaic(r, 23, 25)     # Centerpiece Prism-Sunburst Plaza Mosaic (23..27, locked dead-on cx=25.0!)
    CC._place_inlay_rect(r, 20, 23, 30, 31)
    CC._place_inlay_line_h(r, 3, 19, 20)
    CC._place_carpet_runner(r, 24, 14, 26, 15, kind='lm')
    CC._place_carpet_runner(r, 24, 31, 26, 38, kind='lm')

    # ---- 5. Bidirectional Warps -> 483 Upper Crownhaven (W) & 499 Festival Grounds (S) ----
    for idx, wy in enumerate((19, 20, 21)):
        E.append({
            'type': 'warp', 'name': f'To Basilica Close {idx + 1}', 'at': [1, wy],
            'to': {'map': 483, 'x': 68, 'y': 12, 'dir': 'left'}, 'se': 'Door enter',
        })
    for idx, wx in enumerate(range(23, 27)):
        E.append({
            'type': 'warp', 'name': f'To Festival Grounds {idx + 1}', 'at': [wx, 38],
            'to': {'map': 499, 'x': 29 + idx, 'y': 4, 'dir': 'down'}, 'se': 'Door enter',
        })

    # ---- 6. Canonical Festival NPCs, Meridian Security, Disguised Hollow Porter & Collectibles ----
    herald_rb = (
        'if $game_switches[160]\n'
        '  pbMessage(_INTL("Temple-Arena Herald: The Meridian steel under the terrace stands silent at last. Visitors still walk the Plaza just to look up at the clear sky through the dome."))\n'
        'elsif $game_switches[156]\n'
        '  pbMessage(_INTL("Temple-Arena Herald: All eighteen Plates are seated inside the Concordance Ring! Step through the Grand Portal north of here whenever you\'re ready for your next Festival match."))\n'
        'else\n'
        '  pbMessage(_INTL("Temple-Arena Herald: Welcome to the Processional Plaza of the Temple-Arena of the Blessing! Eighteen banners line the approach — and inside awaits the Hall of Eighteen Doors."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Temple-Arena Herald', 'at': [23, 23],
        'pages': [{'graphic': {'sprite': 'NPC 20', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': herald_rb}]}],
    })
    porter_rb = (
        'if (pf_cond("standing(:HOLLOW) >= 2") rescue false)\n'
        '  pbMessage(_INTL("Choir Porter: (He checks that Meridian security isn\'t looking, then winks sharply at you.) The Lantern Hollow\'s got eyes on every pylon in that dome. Walk tall."))\n'
        'else\n'
        '  pbMessage(_INTL("Choir Porter: Heavy stone, shiny glass — Meridian built this colosseum in two years flat. Funny how the steel hums under your boots."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Disguised Hollow Porter', 'at': [14, 24],
        'pages': [{'graphic': {'sprite': 'NPC 27', 'dir': 'right'}, 'trigger': 'action', 'commands': [{'script': porter_rb}]}],
    })
    E.append(CC._make_npc('Meridian Security W', (21, 15), 'trainer_MERIDIAN_AGENT_M', 'down', [
        "Meridian Security: All challengers must enter through the Grand Portal into the Hall of Eighteen Doors. Keep clear of the power conduits below the terrace.",
    ]))
    E.append(CC._make_npc('Meridian Security E', (28, 15), 'trainer_MERIDIAN_AGENT_F', 'down', [
        "Meridian Security: Eighteen-sided glass, Lattice-reinforced foundation — Director Voss spared no expense for this decade's Tuning.",
    ]))
    E.append(CC._make_npc('Festival Spectator', (10, 33), 'trainer_LADY', 'up', [
        "Spectator: I walked all the way up from Saltmere to watch the Opening Ceremony! Look at those eighteen banners shining in the caldera sun.",
    ]))
    E.append(CC._make_npc('Choir Singer', (39, 33), 'trainer_CANTOR', 'left', [
        "Choir Singer: Down south lies the Court of Eight Pavilions, where every kingdom hosts its delegation and the Grounds Ladder challengers!",
    ]))
    E.append(CC._visible_item((43, 14), 'MAXELIXIR', name='Item MaxElixir'))
    E.append(CC._hidden_item((13, 33), 'SACREDASH', name='Hidden SacredAsh'))

    # ---- 7. Dress Rubric Patina, Resolve & Strict Verify (ZERO outdoor depthkit shadows!) ----
    hid_pts = [(13, 33)]
    exc_pts = [(25, 13), (25, 14), (2, 20)] + [(1, y) for y in (19, 20, 21)] + [(x, 38) for x in range(23, 27)]
    CC._dress_imperial_rubric(r, seed=495, hidden_pts=hid_pts, exclude_pts=exc_pts)
    CC._dress_water_glints(r, seed=495)

    Lr = RC.resolve(m.L, TID_CITY)
    CC._strip_gravel_and_water_city(Lr, m, CC._stone_map(TID_CITY), clean_water=True)
    CC._fix_autotiles_single_layer(Lr)
    Lr[2, 33, 13] = 0

    CC._seal_cells(Lr, TID_CITY, r.seal_doors)
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E], 'Map 495 Temple-Arena - Processional Plaza')
    CC._verify_map_strict(
        Lr, TID_CITY, E, start=(2, 20), label='495 Temple-Arena - Processional Plaza',
        check_rubric=True, outdoor=True,
        must_be_clear=[(2, 20), (1, 20), (25, 13), (25, 14), (24, 37), (25, 37), (24, 38), (25, 38)],
        signpost_bases=sign_bases, max_cut_pct=3.0,
    )

    spec = {
        'id': 495,
        'name': 'Temple-Arena of the Blessing - Processional Plaza',
        'parent': 480,
        'bgm': 'Ingido Plateau',
        'map_audio': {'bgm': 'Town - Crownhaven', 'bgs': ''},
        'tone': [8, 6, 8, 0],
        'metadata': {
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': True,
            'MapPosition': CH_POS,
        },
        'biome': 'city',
        'tileset': TID_CITY,
        'rubric': True,
        'events': E,
    }
    CC._write_spec(
        495, Lr, spec, '495_temple_arena_processional_plaza.yaml',
        '# GENERATED by mapgen/layouts/crownhaven_districts.py (Batch 5C-2 Grand v2): 495 Temple-Arena - Processional Plaza (50x40, TS 55).\n',
    )
    return Lr


# =================================================================================================
# 7. MAP 496 — LOWER CROWNHAVEN - MARKET RING (50x36, TS 55, ZERO SHADOWS!)
# =================================================================================================
def build_496():
    W, H = 50, 36
    r, m = CC._new_imperial_map(496, W, H, tid=TID_CITY, kit_rows=5)

    # ---- 1. Sculpt 2-Tier Crater-Floor Imperial Market Square (5-Row Terrace Cliffs!) ----
    m.ht[:, :] = 4

    # Tier 3 — Upper Artisan Promenade & Hall of Petitions (ht=3, cliff drop y=13..17!)
    m.ht[3:14, 4:45] = 3

    # Tier 2 — Bustling Crater-Floor Market Ring Square (ht=2, walkable y=18..33!)
    m.ht[14:34, 4:45] = 2
    # East Entry Avenue from 480 Lower Crownhaven West Gate (cliff y=11..15, clear lane y=16..21 -> arrival (47, 18)!)
    m.ht[12:22, 44:50] = 2

    # Twin 5-Row Wide Imperial Market Staircases
    m.stairs(13, 13, w=4, n=5, c='u')
    m.stairs(33, 13, w=4, n=5, c='u')

    m.plan_cliffs(rows=5)

    E = []
    sign_bases = []

    # ---- 2. New Gen 5 European Shops, Hall of Petitions & Market Stalls (1:2:3 Skyline!) ----
    # Upper Terrace (North Row): Inn, Books, Hall of Petitions (`lb_council`), Clothier, Mart!
    upper_bldgs = [
        ('sp_inn', 5, 3, 'Caldera Crest Inn',
         "CALDERA CREST INN — 'Soft pillows, warm broth, and quiet rooms overlooking the Market Ring.'"),
        ('sp_books', 12, 3, 'Crownhaven TM Scriptorium',
         "THE IMPERIAL SCRIPTORIUM — Technical Machines, Field Seeds, and Concordance manuscripts."),
        ('lb_council', 19, 5, 'Hall of Petitions',
         "HALL OF PETITIONS — Crownhaven's civic Trial Hall. Check the Petitions Board or speak with Clerk-Superior Fenwright outside!"),
        ('sp_cloth', 32, 3, 'Gilded Loom Outfitters',
         "GILDED LOOM COMPETITIVE OUTFITTERS — Championship Battle Items & Held Gear."),
        ('cv_mart', 38, 5, 'Crownhaven Imperial Emporium',
         "CROWNHAVEN IMPERIAL EMPORIUM — Specialty Poké Balls & Endgame Field Supplies."),
    ]
    for nm, bx, by, dnm, plq in upper_bldgs:
        ev, _ = CC._place_bldg(r, nm, bx, by, door_name=dnm, plaque=plq)
        if ev:
            E.append(ev)

    # Lower Market Ring (West, South & East Shops + Central Fountain Plaza & Market Stalls!)
    lower_bldgs = [
        ('sp_bake', 5, 19, 'Sunburst Bakery',
         "SUNBURST BAKERY & APOTHECARY — Fresh honey loaves, herbal tonics, and Full Restores for Festival challengers."),
        ('sp_cafe', 5, 27, 'Accord Roastery',
         "ACCORD ROASTERY & TEA HOUSE — Spiced kelp-free blends and quiet patio tables."),
        ('sp_masks', 12, 26, 'Masque & Incense Atelier',
         "MASQUE & INCENSE ATELIER — Rare Incenses, festival masks, and exotic evolutionary curios."),
        ('sp_chand', 31, 26, 'Imperial Apothecary & Vitamins',
         "IMPERIAL VITAMIN & MINT CHANDLERY — Stat Vitamins, Nature Mints, and Ability Capsules."),
        ('sp_pots', 39, 27, 'Crownhaven Stone Lapidary',
         "CROWNHA VEN LAPIDARY — Evolution Stones and polished mineral relics from all seven kingdoms."),
    ]
    for nm, bx, by, dnm, plq in lower_bldgs:
        ev, _ = CC._place_bldg(r, nm, bx, by, door_name=dnm, plaque=plq)
        if ev:
            E.append(ev)

    # Central Fountain (`pf_fountain` 5x4 at (22, 24), cleanly south of `lm_sun` (22, 18)!) + Bustling Open Market Stalls!
    CC._place_prop(r, 'pf_fountain', 22, 24, solid=True)
    CC._place_prop(r, 'pf_stall0', 13, 19, solid=True)   # Evolution Stones Stall
    CC._place_prop(r, 'pf_stall1', 32, 19, solid=True)   # Competitive Held Items Stall
    CC._place_prop(r, 'pf_stall2', 18, 30, solid=True)   # Vitamins & Mints Stall
    CC._place_prop(r, 'pf_stall3', 27, 30, solid=True)   # TMs & Field Seeds Stall

    # Street Lamps, Benches, Planters & Blossoms framing the Market Square (zero overlap on lm_sun!)
    for lx, ly in ((11, 21), (37, 21), (18, 22), (30, 22), (17, 10), (31, 10)):
        CC._place_prop(r, 'lm_bannerlamp_w' if lx < 25 else 'lm_bannerlamp', lx, ly, solid=True)
    for bx, by in ((18, 26), (29, 26), (18, 20), (29, 20)):
        CC._place_prop(r, 'lm_bench', bx, by, solid=True)
    for px, py in ((10, 25), (38, 24), (21, 11), (28, 11)):
        CC._place_prop(r, 'pf_planter0' if px % 2 == 0 else 'pf_planter2', px, py, solid=True)
    for tx, ty in ((41, 19), (1, 10), (1, 26), (46, 26)):
        CC._place_prop(r, 'nt_blossom' if (tx + ty) % 2 == 0 else 'nt_tree_pink', tx, ty, solid=True)

    CC._place_rail_row(r, 17, 32, 13)
    CC._place_rail_row(r, 5, 12, 13)
    CC._place_rail_row(r, 37, 43, 13)

    # Hall of Petitions Trial Board (`pf_trial_board(:CROWNHAVEN)`) & Market Directory Signpost!
    CC._place_prop(r, 'pf_signpost', 23, 10, solid=True)
    sign_bases.append((23, 11))
    petitions_board_rb = (
        'if defined?(pf_trial_board)\n'
        '  pf_trial_board(:CROWNHAVEN)\n'
        'else\n'
        '  pbMessage(_INTL("HALL OF PETITIONS BOARD — Civic dispatches and petitions for Crownhaven."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Hall of Petitions Board', 'at': [23, 11],
        'pages': [{'trigger': 'action', 'commands': [{'script': petitions_board_rb}]}],
    })
    CC._place_signpost(
        r, E, sign_bases, 'Market Ring Directory', 43, 19,
        "LOWER CROWNHAVEN — MARKET RING.\n"
        "Upper Terrace: Hall of Petitions, Scriptorium & Outfitters  |  Square: Evolution Stones, Held Gear, Vitamins, TMs, Incenses & Apothecary.",
    )

    # ---- 3. Paint Value-Separated Imperial Market Paving, Central Mosaic & Inlays ----
    m.paint()
    CC._paint_tier_ground(r, 4, [P1('T_f0'), P1('T_f1'), P1('T_f2')], seed=1)
    CC._paint_tier_ground(r, 3, [P1('lm_plaza0'), P1('lm_plaza1')], seed=2)
    CC._paint_tier_ground(r, 2, [P1('lm_pave0'), P1('lm_pave1'), P1('lm_pave2'), P1('lm_pave3'), P1('lm_pave4')], seed=3)
    CC._paint_tile_rect(r, 17, 18, 31, 29, [P1('lm_plaza0'), P1('lm_plaza1')], seed=7)
    CC._paint_tile_rect(r, 38, 17, 49, 19, [P1('lm_pave5'), P1('lm_pave6')], seed=8)

    CC._place_inlay_rect(r, 17, 18, 31, 29)
    CC._place_inlay_line_h(r, 32, 47, 18)
    CC._place_sun_mosaic(r, 22, 18)     # Sunburst Plaza Medallion 100% pristine & clear of fountain!

    # ---- 4. Bidirectional East Gate Warp -> 480 Lower Crownhaven `(3, 38, 'right')` ----
    for idx, wy in enumerate((17, 18, 19)):
        E.append({
            'type': 'warp', 'name': f'To Lower Crownhaven {idx + 1}', 'at': [48, wy],
            'to': {'map': 480, 'x': 3, 'y': 38, 'dir': 'right'}, 'se': 'Door enter',
        })

    # ---- 5. 6 Specialty Endgame Vendors (100% PBS-Verified Item IDs!) + Trial Keeper ----
    # (1) Evolution Stones & Evolutionary Gear Lapidary
    E.append(_vendor_event(
        'Stone Lapidary', (14, 21), 'NPC 16', 'down',
        "Stone Lapidary: Evolution Stones and evolution relics gathered from all seven kingdoms! What are we evolving today?",
        ['FIRESTONE', 'WATERSTONE', 'THUNDERSTONE', 'LEAFSTONE', 'MOONSTONE', 'SUNSTONE',
         'SHINYSTONE', 'DUSKSTONE', 'DAWNSTONE', 'ICESTONE',
         'RAZORCLAW', 'RAZORFANG', 'ELECTIRIZER', 'MAGMARIZER', 'PROTECTOR',
         'DUBIOUSDISC', 'UPGRADE', 'REAPERCLOTH', 'PRISMSCALE', 'METALCOAT', 'KINGSROCK', 'DRAGONSCALE'],
    ))
    # (2) Competitive Held-Item Outfitter
    E.append(_vendor_event(
        'Held Item Outfitter', (33, 21), 'trainer_COOLTRAINER_M', 'down',
        "Outfitter: Championship-grade Held Items inspected for the Prism Arena! Outfit your team for victory.",
        ['CHOICEBAND', 'CHOICESPECS', 'CHOICESCARF', 'LEFTOVERS', 'FOCUSSASH',
         'ASSAULTVEST', 'HEAVYDUTYBOOTS', 'EVIOLITE', 'EXPERTBELT', 'ROCKYHELMET',
         'WEAKNESSPOLICY', 'LIGHTCLAY', 'AIRBALLOON', 'SAFETYGOGGLES', 'FLAMEORB', 'TOXICORB'],
    ))
    # (3) Vitamins, Nature Mints & Ability Training Clerk
    E.append(_vendor_event(
        'Vitamin and Mint Clerk', (19, 32), 'NPC 19', 'down',
        "Training Specialist: Vitamins, Nature Mints, PP Ups, and Ability Capsules — tune every stat before the Finals!",
        ['HPUP', 'PROTEIN', 'IRON', 'CALCIUM', 'ZINC', 'CARBOS', 'PPUP',
         'ADAMANTMINT', 'MODESTMINT', 'JOLLYMINT', 'TIMIDMINT', 'BOLDMINT',
         'CALMMINT', 'CAREFULMINT', 'IMPISHMINT', 'ABILITYCAPSULE'],
    ))
    # (4) Endgame TM & Prismfall Field Seed Archivist
    E.append(_vendor_event(
        'TM and Seed Archivist', (28, 32), 'NPC 14', 'down',
        "TM Archivist: Championship TMs and all four Prismfall Field Seeds — master every Field Effect in the Arena!",
        ['TM02', 'TM04', 'TM06', 'TM13', 'TM19', 'TM24', 'TM26', 'TM29', 'TM30', 'TM31',
         'TM35', 'TM36', 'TM42', 'TM43', 'TM52', 'TM53', 'TM71', 'TM75', 'TM80', 'TM84', 'TM89', 'TM90',
         'ELEMENTALSEED', 'MAGICALSEED', 'TELLURICSEED', 'SYNTHETICSEED'],
    ))
    # (5) Incenses & Exotic Curios Merchant
    E.append(_vendor_event(
        'Incense Merchant', (15, 33), 'trainer_AROMALADY', 'up',
        "Incense Merchant: Rare fragrant Incenses and regional evolution delicacies from across Velmora!",
        ['SEAINCENSE', 'LAXINCENSE', 'ROSEINCENSE', 'PUREINCENSE', 'ROCKINCENSE',
         'ODDINCENSE', 'LUCKINCENSE', 'FULLINCENSE', 'WAVEINCENSE',
         'SWEETAPPLE', 'TARTAPPLE', 'CRACKEDPOT', 'WHIPPEDDREAM', 'SACHET'],
    ))
    # (6) Imperial Apothecary & Poké Ball Purveyor
    E.append(_vendor_event(
        'Imperial Apothecary', (10, 26), 'NPC 03', 'right',
        "Imperial Apothecary: Full Restores, Max Revives, Max Elixirs, and specialty Poké Balls — stock up for the Festival!",
        ['FULLRESTORE', 'MAXPOTION', 'MAXREVIVE', 'REVIVE', 'FULLHEAL', 'MAXELIXIR', 'MAXREPEL',
         'ULTRABALL', 'DUSKBALL', 'TIMERBALL', 'QUICKBALL', 'REPEATBALL', 'LUXURYBALL'],
    ))

    # Clerk-Superior Amadeus Fenwright (Hall of Petitions Trial Keeper — `pf_trial_keeper(:CROWNHAVEN)`!)
    fenwright_rb = (
        'if defined?(pf_trial_keeper)\n'
        '  pf_trial_keeper(:CROWNHAVEN)\n'
        'else\n'
        '  pbMessage(_INTL("Clerk-Superior Fenwright: Every kingdom\'s petition crosses my desk before the Accord sits. Check the Petitions Board beside me!"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Clerk-Superior Fenwright', 'at': [26, 11],
        'pages': [{'graphic': {'sprite': 'NPC 20', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': fenwright_rb}]}],
    })

    # Lively Market Shoppers & Collectibles
    E.append(CC._make_npc('Market Baker', (8, 27), 'NPC 18', 'right', [
        "Market Baker: Festival week is our busiest seven days in a decade! Every delegate from Rimeholt to Duneholt wants warm honey-rye loaves before noon.",
    ]))
    E.append(CC._make_npc('Visiting Collector', (37, 25), 'trainer_GENTLEMAN', 'left', [
        "Collector: You won't find a finer spread of Held Items, Nature Mints, or Evolution Stones anywhere else in Velmora than right here in Crownhaven's Market Ring!",
    ]))
    E.append(CC._visible_item((9, 12), 'LEFTOVERS', name='Item Leftovers'))
    E.append(CC._hidden_item((24, 28), 'BIGNUGGET', name='Hidden BigNugget'))

    # ---- 6. Dress Rubric Patina, Resolve & Strict Verify (ZERO outdoor depthkit shadows!) ----
    hid_pts = [(24, 28)]
    exc_pts = [(47, 18), (48, 17), (48, 18), (48, 19)]
    CC._dress_imperial_rubric(r, seed=496, hidden_pts=hid_pts, exclude_pts=exc_pts)

    Lr = RC.resolve(m.L, TID_CITY)
    CC._strip_gravel_and_water_city(Lr, m, CC._stone_map(TID_CITY), clean_water=True)
    CC._fix_autotiles_single_layer(Lr)
    Lr[2, 28, 24] = 0

    CC._seal_cells(Lr, TID_CITY, r.seal_doors)
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E], 'Map 496 Lower Crownhaven - Market Ring')
    CC._verify_map_strict(
        Lr, TID_CITY, E, start=(47, 18), label='496 Lower Crownhaven - Market Ring',
        check_rubric=True, outdoor=True,
        must_be_clear=[(47, 18), (48, 17), (48, 18), (48, 19), (23, 12), (14, 22), (33, 22)],
        signpost_bases=sign_bases, max_cut_pct=3.0,
    )

    spec = {
        'id': 496,
        'name': 'Lower Crownhaven - Market Ring',
        'parent': 480,
        'bgm': 'Ingido Plateau',
        'map_audio': {'bgm': 'Town - Crownhaven', 'bgs': ''},
        'tone': [6, 5, 4, 0],
        'metadata': {
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': True,
            'MapPosition': CH_POS,
        },
        'biome': 'city',
        'tileset': TID_CITY,
        'rubric': True,
        'events': E,
    }
    CC._write_spec(
        496, Lr, spec, '496_lower_crownhaven_market_ring.yaml',
        '# GENERATED by mapgen/layouts/crownhaven_districts.py (Batch 5C-2 Grand v2): 496 Lower Crownhaven - Market Ring (50x36, TS 55).\n',
    )
    return Lr


# =================================================================================================
# 8. MAP 497 — LOWER CROWNHAVEN - PILGRIMS' QUARTER (44x32, TS 55, ZERO SHADOWS!)
# =================================================================================================
def build_497():
    W, H = 44, 32
    r, m = CC._new_imperial_map(497, W, H, tid=TID_CITY, kit_rows=5)
    # Use warm weathered Crownhaven carved masonry `rw5_ch` across all cliffs (0 stray grass edges, 0 corner seams!)
    m.kit = {1: 'rw5_ch', 2: 'rw5_ch', 3: 'rw5_ch', 4: 'rw5_ch', 'default': 'rw5_ch'}

    # ---- 1. Sculpt Intimate 2-Tier Old-Quarter Pilgrims' Neighborhood (5-Row Stone Cliffs!) ----
    m.ht[:, :] = 4  # Southern caldera cliff walls

    # Tier 2 — Upper Pilgrims' Terrace & Lantern-Lit Soup Kitchen (ht=2, cliff drop y=12..16!)
    m.ht[3:13, 4:38] = 2

    # Tier 1 — Lower Old-Quarter Lanes & Quiet Shrine Corner (ht=1, walkable y=17..29!)
    m.ht[13:30, 4:39] = 1
    # East Entry Gate from 480 Lower Crownhaven SW Gate (cliff y=10..14, clear lane y=15..19 -> arrival (41, 16)!)
    m.ht[11:20, 38:44] = 1

    # Twin 5-Row Carved Stone Staircases
    m.stairs(12, 12, w=4, n=5, c='u')
    m.stairs(27, 12, w=4, n=5, c='u')

    m.plan_cliffs(rows=5)

    E = []
    sign_bases = []

    # ---- 2. Cozy Gen 5 Old-Quarter Townhouses, Soup Kitchen Hearth & Quiet Shrine ----
    # Upper Terrace Row
    upper_homes = [
        ('th_a', 5, 3, 'Pilgrim Boarding House',
         "OLD STONE BOARDING HOUSE — Families from Ebbmouth and Mirefen share warm rooms here during Festival week."),
        ('th_b', 10, 2, 'Lantern-Mender Flat',
         "LANTERN-MENDER'S FLAT — 'Paper lanterns repaired free for anyone keeping vigil for a Fixed relative.'"),
        ('sp_tav', 16, 3, 'Pilgrim Shelter and Soup Kitchen',
         "THE HEARTH OF SMALL MERCIES — Lantern-lit soup kitchen & pilgrim shelter. Speak with the Hearth Keeper outside for hot broth and rest!"),
        ('th_d', 23, 4, 'Masons Quarters',
         "OLD MASONS' ROW — Built from leftover caldera blocks when Crownhaven's curtain wall was raised."),
        ('th_h', 28, 4, 'Weaver Lodging',
         "WEAVER'S LODGING — Ribbons and patched cloaks dry on lines along the sill."),
        ('lb_l5a', 32, 4, 'Pilgrim Aid House',
         "PILGRIM AID HOUSE — Volunteers distribute blankets and clean water to travellers coming off the Sovereign's Ascent."),
    ]
    for nm, bx, by, dnm, plq in upper_homes:
        ev, _ = CC._place_bldg(r, nm, bx, by, door_name=dnm, plaque=plq)
        if ev:
            E.append(ev)

    # Lower Old-Quarter Lanes
    lower_homes = [
        ('th_o', 5, 17, 'Fixed Family Home W',
         "A neat stone townhouse. A single paper star hangs in the window for someone still waiting in Mirefen's Quiet Ward."),
        ('th_t', 9, 17, 'Cobbler Cottage',
         "OLD QUARTER COBBLER — 'Walking boots resoled half-price for pilgrims off the Ascent.'"),
        ('th_u', 32, 17, 'Pilgrim Hostel E',
         "EAST ARCH HOSTEL — Clean bunks and warm kettle water for travellers arriving from Lower Crownhaven."),
        ('lb_l4a', 16, 23, 'Vigil Cottage',
         "A quiet stone cottage smelling of rosemary and warm bread."),
        ('lb_l6a', 22, 23, 'Quarter Washhouse',
         "COMMUNITY WASHHOUSE & DRYING YARD — Neighbours share tubs, firewood, and news from every kingdom."),
        ('lb_l5a', 30, 24, 'Lantern Hall Annex',
         "SHELTER ANNEX — Extra cots set out whenever the mountain wind turns sharp."),
    ]
    for nm, bx, by, dnm, plq in lower_homes:
        ev, _ = CC._place_bldg(r, nm, bx, by, door_name=dnm, plaque=plq)
        if ev:
            E.append(ev)

    # Community Courtyard: Hearth Brazier, Stone Well, Washlines, Benches, Lanterns & SW Quiet Shrine!
    CC._place_prop(r, 'fw_brazier', 15, 9, solid=True)   # Soup Kitchen Outdoor Hearth
    CC._place_prop(r, 'fw_brazier', 22, 9, solid=True)
    CC._place_prop(r, 'pf_well', 21, 18, solid=True)     # Community Stone Well
    CC._place_prop(r, 'lm_washline', 15, 18, solid=True) # Neighbourhood Washline
    CC._place_prop(r, 'lm_washline', 25, 18, solid=True)
    CC._place_prop(r, 'pf_shrine', 6, 26, solid=True)    # SW Quiet Candlelight Shrine Corner!
    CC._place_prop(r, 'nt_blossom', 9, 25, solid=True)
    CC._place_prop(r, 'pf_lantern', 5, 27, solid=True)
    CC._place_prop(r, 'pf_lantern', 12, 27, solid=True)
    CC._place_prop(r, 'pf_lantern', 19, 17, solid=True)
    CC._place_prop(r, 'pf_lantern', 29, 17, solid=True)
    CC._place_prop(r, 'pf_wlamp', 36, 17, solid=True)
    CC._place_prop(r, 'pf_logbench', 20, 10, solid=True)
    CC._place_prop(r, 'pf_logbench', 20, 21, solid=True)
    CC._place_prop(r, 'pf_planter0', 13, 25, solid=True)
    CC._place_prop(r, 'pf_planter1', 35, 15, solid=True)
    for tx, ty in ((1, 8), (1, 22), (40, 22)):
        CC._place_prop(r, 'nt_tree_pink' if ty % 2 == 0 else 'nt_blossom', tx, ty, solid=True)

    CC._place_rail_row(r, 16, 26, 12)
    CC._place_rail_row(r, 5, 11, 12)
    CC._place_rail_row(r, 31, 37, 12)

    # Pilgrims' Quarter Community Trial Board (`pf_trial_board(:CROWNHAVEN)`) & Quiet Shrine Plaque!
    CC._place_prop(r, 'pf_signpost', 36, 18, solid=True)
    sign_bases.append((36, 19))
    pq_board_rb = (
        'if defined?(pf_trial_board)\n'
        '  pf_trial_board(:CROWNHAVEN)\n'
        'else\n'
        '  pbMessage(_INTL("PILGRIMS\' QUARTER BOARD — Community notices, lost-loved-one vigils, and Crownhaven petitions."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Pilgrims Quarter Board', 'at': [36, 19],
        'pages': [{'trigger': 'action', 'commands': [{'script': pq_board_rb}]}],
    })
    shrine_rb = (
        'if $game_switches[160]\n'
        '  pbMessage(_INTL("THE SMALL CANDLE SHRINE — Every folded paper star now bears a fresh ribbon of thanks. Families who kept vigil for ten years finally went home with full hands."))\n'
        'else\n'
        '  pbMessage(_INTL("THE SMALL CANDLE SHRINE — Dozens of hand-folded paper stars rest around warm wax candles, each bearing the name of someone turned to glass."))\n'
        '  pbMessage(_INTL("Chalk inscription: \\"They can still hear us. Speak softly and tell them the morning news.\\""))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Quiet Pilgrim Shrine', 'at': [6, 28],
        'pages': [{'trigger': 'action', 'commands': [{'script': shrine_rb}]}],
    })

    # ---- 3. Paint Atmospheric Value-Separated Old-Quarter Cobbles & Warm Hearth Apron ----
    m.paint()
    CC._paint_tier_ground(r, 4, [P1('T_f0'), P1('T_f1'), P1('T_f2')], seed=1)
    CC._paint_tier_ground(r, 2, [P1('lm_pave0'), P1('lm_pave1'), P1('lm_pave2'), P1('lm_pave3')], seed=2)
    CC._paint_tier_ground(r, 1, [P1('lm_low0'), P1('lm_low1'), P1('lm_low2'), P1('lm_low3')], seed=3)
    CC._paint_tile_rect(r, 15, 10, 22, 11, [P1('lm_plaza0'), P1('lm_plaza1')], seed=7)
    CC._paint_tile_rect(r, 5, 26, 11, 29, [P1('lm_pave0'), P1('lm_pave1')], seed=8)
    CC._paint_tile_rect(r, 35, 15, 43, 17, [P1('lm_road0'), P1('lm_road1')], seed=9)

    # ---- 4. Bidirectional East Gate Warp -> 480 Lower Crownhaven `(3, 59, 'right')` ----
    for idx, wy in enumerate((15, 16, 17)):
        E.append({
            'type': 'warp', 'name': f'To Lower Crownhaven SW {idx + 1}', 'at': [42, wy],
            'to': {'map': 480, 'x': 3, 'y': 59, 'dir': 'right'}, 'se': 'Door enter',
        })

    # ---- 5. Shelter Hearth Keeper (Free Soup Full Heal!), Compassionate Canon NPCs & Items ----
    hearth_rb = (
        'if $game_switches[160]\n'
        '  pbMessage(_INTL("Hearth Keeper: The kettle\'s still boiling — only today we\'re pouring celebration stew! Half the families on this street heard their loved ones speak again this morning!"))\n'
        'else\n'
        '  pbMessage(_INTL("Hearth Keeper: Come out of the mountain chill, dear. Our cauldron\'s open to every pilgrim, every Fixed family, and every weary challenger."))\n'
        'end\n'
        'if pbConfirmMessage(_INTL("Share a warm bowl of hearth soup and rest your Pokémon?"))\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMEPlay("Pkmn healing") rescue nil\n'
        '  pbMessage(_INTL("Warmth settles right down to your boots. Your whole party feels renewed!"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Shelter Hearth Keeper', 'at': [19, 10],
        'pages': [{'graphic': {'sprite': 'NPC 18', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': hearth_rb}]}],
    })

    grandma_rb = (
        'if $game_switches[160]\n'
        '  pbMessage(_INTL("Pilgrim Grandmother: (Wiping happy tears beside the candles.) My granddaughter squeezed my hand at dawn. Ten years of glass — and she remembered every lullaby I sang to her."))\n'
        'else\n'
        '  pbMessage(_INTL("Pilgrim Grandmother: My granddaughter was caught at the edge of the Glassfall ten years ago. The Accord tells us the Tuning keeps the rest safe, so we fold paper stars and wait."))\n'
        '  pbMessage(_INTL("Pilgrim Grandmother: Doctor Corvin wrote to us once — said the Fixed still dream. So we tell them good stories every night, just in case they\'re listening."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Pilgrim Grandmother', 'at': [8, 28],
        'pages': [{'graphic': {'sprite': 'NPC 22', 'dir': 'left'}, 'trigger': 'action', 'commands': [{'script': grandma_rb}]}],
    })

    E.append(CC._make_npc('Retired Mason', (24, 21), 'NPC 16', 'left', [
        "Retired Mason: Up on Basilica Close it's all white marble and trumpet fanfare. Down here in the Pilgrims' Quarter we remember what ten years of the Tuning actually cost ordinary folk.",
        "Retired Mason: Look out for one another — that's the only law that never cracked in three hundred years.",
    ]))
    E.append(CC._make_npc('Pilgrim Child', (15, 22), 'NPC 06', 'right', [
        "Pilgrim Child: I folded eighteen paper stars for the shrine! One for every light in the sky, and one extra for whoever walks home first.",
    ]))
    E.append(CC._make_npc('Hollow Soup Volunteer', (29, 11), 'NPC 27', 'left', [
        "Volunteer: Nobody checks faction badges at a soup cauldron. Folks from Nadir, Elowen, Isenmar, and Ashkaar all chop carrots at the same table down here.",
    ]))

    # Collectibles
    E.append(CC._visible_item((13, 28), 'SOOTHEBELL', name='Item SootheBell'))
    E.append(CC._visible_item((37, 26), 'MAXREVIVE', name='Item MaxRevive'))
    E.append(CC._hidden_item((18, 21), 'STARPIECE', name='Hidden StarPiece'))

    # ---- 6. Dress Rubric Patina, Resolve & Strict Verify (ZERO outdoor depthkit shadows!) ----
    hid_pts = [(18, 21)]
    exc_pts = [(41, 16), (42, 15), (42, 16), (42, 17)]
    CC._dress_imperial_rubric(r, seed=497, hidden_pts=hid_pts, exclude_pts=exc_pts)

    Lr = RC.resolve(m.L, TID_CITY)
    CC._strip_gravel_and_water_city(Lr, m, CC._stone_map(TID_CITY), clean_water=True)
    CC._fix_autotiles_single_layer(Lr)
    Lr[2, 21, 18] = 0

    CC._seal_cells(Lr, TID_CITY, r.seal_doors)
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E], "Map 497 Lower Crownhaven - Pilgrims' Quarter")
    CC._verify_map_strict(
        Lr, TID_CITY, E, start=(41, 16), label="497 Lower Crownhaven - Pilgrims' Quarter",
        check_rubric=True, outdoor=True,
        must_be_clear=[(41, 16), (42, 15), (42, 16), (42, 17), (19, 11), (8, 27), (36, 20)],
        signpost_bases=sign_bases, max_cut_pct=3.0,
    )

    spec = {
        'id': 497,
        'name': "Lower Crownhaven - Pilgrims' Quarter",
        'parent': 480,
        'bgm': 'Ingido Plateau',
        'map_audio': {'bgm': 'Town - Crownhaven', 'bgs': ''},
        'tone': [-4, -4, 4, 8],
        'metadata': {
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': True,
            'MapPosition': CH_POS,
        },
        'biome': 'city',
        'tileset': TID_CITY,
        'rubric': True,
        'events': E,
    }
    CC._write_spec(
        497, Lr, spec, '497_lower_crownhaven_pilgrims_quarter.yaml',
        "# GENERATED by mapgen/layouts/crownhaven_districts.py (Batch 5C-2 Grand v2): 497 Lower Crownhaven - Pilgrims' Quarter (44x32, TS 55).\n",
    )
    return Lr


# =================================================================================================
# 9. MAP 498 — CONCORDANCE SPIRE - EXTERIOR (36x36, TS 55, ZERO SHADOWS!)
# =================================================================================================
def build_498():
    W, H = 36, 36
    r, m = CC._new_imperial_map(498, W, H, tid=TID_CITY, kit_rows=5)

    # ---- 1. Sculpt Elevated Ancient White-Stone Archive Plaza Framed by 5-Row Caldera Cliffs! ----
    m.ht[:, :] = 4  # Outer eastern caldera rim cliffs

    # Tier 3 — Upper Concordance Spire Summit Sanctuary (ht=3, north cliff behind Spire drops y=9..13; south cliff drops y=17..21 -> open apron y=15..16!)
    m.ht[10:18, 7:31] = 3

    # Tier 2 — Lower Archive Forecourt & West Approach Plaza (ht=2, walkable y=22..33!)
    m.ht[18:34, 6:32] = 2
    # West Entry Boulevard from 480 Lower Crownhaven East Gate (cliff y=11..15, clear lane y=16..23 -> arrival (2, 18)!)
    m.ht[12:25, 0:9] = 2

    # Grand 5-Row Imperial Marble Staircase ascending straight to the Concordance Spire Portal!
    m.stairs(16, 17, w=5, n=5, c='u')   # x=16..20, y=17..21

    m.plan_cliffs(rows=5)

    E = []
    sign_bases = []

    # ---- 2. Monumental Concordance Spire (`lb_spire` 16x13) & Archive Annex ----
    # Centerpiece: `lb_spire` (16x13) at (10, 2) -> door (18, 14) -> 493 Concordance Spire - Lobby (12, 17, 'up')!
    CC._place_bldg(r, 'lb_spire', 10, 2)
    E.append({
        'type': 'warp', 'name': 'Concordance Spire Grand Door', 'at': [18, 14],
        'to': {'map': 493, 'x': 12, 'y': 17, 'dir': 'up'}, 'se': 'Door enter',
    })

    # Archive Annex (`lb_lab` 7x6 at (7, 25)) & Forecourt Monument Fountain (`lm_fountain` 6x5 at (24, 24))
    ev_lab, _ = CC._place_bldg(
        r, 'lb_lab', 7, 25,
        door_name='Spire Archive Annex',
        plaque="CONCORDANCE ARCHIVE ANNEX — Preserving three centuries of Tuning ledgers and Professor Larch's field-survey notes.",
    )
    if ev_lab:
        E.append(ev_lab)
    CC._place_prop(r, 'lm_fountain', 24, 24, solid=True)

    # Flanking Scholar Statues, Portal Braziers, Mason Scaffolding (holding S631 Glassfall Sliver!), Benches & Blossoms
    CC._place_prop(r, 'lm_statue', 13, 22, solid=True)
    CC._place_prop(r, 'lm_statue', 22, 22, solid=True)
    CC._place_prop(r, 'pf_barricade', 28, 15, solid=True)   # East Spire Scaffold (holds S631 Glassfall Sliver!)
    CC._place_prop(r, 'lm_bannerlamp_w', 11, 22, solid=True)
    CC._place_prop(r, 'lm_bannerlamp', 25, 22, solid=True)
    CC._place_prop(r, 'fw_brazier', 15, 14, solid=True)
    CC._place_prop(r, 'fw_brazier', 21, 14, solid=True)
    CC._place_prop(r, 'lm_arclamp', 29, 22, solid=True)
    CC._place_prop(r, 'lm_bench', 15, 31, solid=True)
    CC._place_prop(r, 'lm_bench', 20, 31, solid=True)
    CC._place_prop(r, 'pf_planter0', 11, 15, solid=True)
    CC._place_prop(r, 'pf_planter3', 25, 15, solid=True)
    for tx, ty in ((1, 6), (1, 27), (32, 6), (32, 26), (7, 5), (27, 5)):
        CC._place_prop(r, 'nt_blossom' if (tx + ty) % 2 == 0 else 'nt_tree_pink', tx, ty, solid=True)

    CC._place_rail_row(r, 9, 15, 17)
    CC._place_rail_row(r, 21, 29, 17)

    CC._place_signpost(
        r, E, sign_bases, 'Concordance Spire Plaque', 14, 24,
        "THE CONCORDANCE SPIRE — ANCIENT ARCHIVE & BATTLE TOWER.\n"
        "Inside: Challenge Reception Desk, Warden's Gauntlet, Spire Arena & Professor Larch's Postgame Registry.",
    )

    # ---- 3. Paint Value-Separated Ancient White-Stone Plaza & Golden Inlays ----
    m.paint()
    CC._paint_tier_ground(r, 4, [P1('T_f0'), P1('T_f1'), P1('T_f2')], seed=1)
    CC._paint_tier_ground(r, 3, [P1('lm_plaza0'), P1('lm_plaza1')], seed=2)
    CC._paint_tier_ground(r, 2, [P1('lm_pave0'), P1('lm_pave1'), P1('lm_pave2'), P1('lm_pave3')], seed=3)
    CC._paint_tile_rect(r, 14, 23, 22, 30, [P1('lm_plaza0'), P1('lm_plaza1')], seed=7)
    CC._paint_tile_rect(r, 0, 17, 10, 19, [P1('lm_plaza0'), P1('lm_plaza1')], seed=8)

    CC._place_sun_mosaic(r, 16, 25)     # Forecourt Archive Sunburst Medallion (16..20, 25..29)!
    CC._place_inlay_rect(r, 15, 24, 21, 30)
    CC._place_inlay_line_h(r, 3, 14, 18)
    CC._place_carpet_runner(r, 17, 15, 19, 16, kind='lm')

    # ---- 4. Bidirectional West Gate Warp -> 480 Lower Crownhaven `(88, 38, 'left')` ----
    for idx, wy in enumerate((17, 18, 19)):
        E.append({
            'type': 'warp', 'name': f'To Lower Crownhaven E {idx + 1}', 'at': [1, wy],
            'to': {'map': 480, 'x': 88, 'y': 38, 'dir': 'left'}, 'se': 'Door enter',
        })

    # ---- 5. Canonical Spire Scaffold Glassfall Sliver (`S631`), Spire Mason & Archive NPCs ----
    sliver_spire_rb = (
        'if $game_switches[631]\n'
        '  pbMessage(_INTL("The mason\'s cedar scaffold beside the Concordance Spire sits neatly swept where the Glassfall Sliver glinted."))\n'
        'else\n'
        '  pbMessage(_INTL("Wedged in the white-stone cornice beside the Spire\'s eastern scaffold: a singing Glassfall Sliver!"))\n'
        '  pbReceiveItem(:STARPIECE)\n'
        '  $game_switches[631] = true\n'
        '  pbMessage(_INTL("You carefully secure the Concordance Spire Scaffold Glassfall Sliver."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Spire Scaffold Sliver', 'at': [28, 15],
        'pages': [{'trigger': 'action', 'commands': [{'script': sliver_spire_rb}]}],
    })

    mason_rb = (
        'if $game_switches[160]\n'
        '  pbMessage(_INTL("Spire Mason: Scaffolding\'s all down and the marble\'s gleaming! Professor Larch opened the Registry inside the lobby, and the Warden\'s Gauntlet is live on the upper floor!"))\n'
        'else\n'
        '  pbMessage(_INTL("Spire Mason: We\'re finishing the upper arena glass before Fallmorn! Step right inside the Lobby to preview the Challenge Desk and see Larch\'s new Registry easel."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Spire Mason', 'at': [22, 15],
        'pages': [{'graphic': {'sprite': 'NPC 16', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': mason_rb}]}],
    })
    E.append(CC._make_npc('Spire Archivist', (15, 29), 'NPC 14', 'up', [
        "Spire Archivist: Before Meridian poured a single girder of the new Prism Arena, this ancient white Spire stood as Crownhaven's heart of memory.",
    ]))
    E.append(CC._make_npc('Battle Challenger', (22, 29), 'trainer_COOLTRAINER_F', 'left', [
        "Challenger: Rumour says all eighteen Wardens plan to hold a pure, no-field Lv. 100 Gauntlet at the top of the Spire once the Festival ends!",
    ]))
    E.append(CC._visible_item((10, 32), 'UPGRADE', name='Item UpGrade'))
    E.append(CC._hidden_item((26, 30), 'COMETSHARD', name='Hidden CometShard'))

    # ---- 6. Dress Rubric Patina, Resolve & Strict Verify (ZERO outdoor depthkit shadows!) ----
    hid_pts = [(26, 30)]
    exc_pts = [(2, 18), (18, 14), (18, 15)] + [(1, y) for y in (17, 18, 19)]
    CC._dress_imperial_rubric(r, seed=498, hidden_pts=hid_pts, exclude_pts=exc_pts)

    Lr = RC.resolve(m.L, TID_CITY)
    CC._strip_gravel_and_water_city(Lr, m, CC._stone_map(TID_CITY), clean_water=True)
    CC._fix_autotiles_single_layer(Lr)
    Lr[2, 30, 26] = 0

    CC._seal_cells(Lr, TID_CITY, r.seal_doors)
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E], 'Map 498 Concordance Spire - Exterior')
    CC._verify_map_strict(
        Lr, TID_CITY, E, start=(2, 18), label='498 Concordance Spire - Exterior',
        check_rubric=True, outdoor=True,
        must_be_clear=[(2, 18), (1, 17), (1, 18), (1, 19), (18, 14), (18, 15), (18, 22), (28, 16)],
        signpost_bases=sign_bases, max_cut_pct=3.0,
    )

    spec = {
        'id': 498,
        'name': 'Concordance Spire - Exterior',
        'parent': 480,
        'bgm': 'Ingido Plateau',
        'map_audio': {'bgm': 'Town - Crownhaven', 'bgs': ''},
        'tone': [4, 6, 8, 0],
        'metadata': {
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': True,
            'MapPosition': CH_POS,
        },
        'biome': 'city',
        'tileset': TID_CITY,
        'rubric': True,
        'events': E,
    }
    CC._write_spec(
        498, Lr, spec, '498_concordance_spire_exterior.yaml',
        '# GENERATED by mapgen/layouts/crownhaven_districts.py (Batch 5C-2 Grand v2): 498 Concordance Spire - Exterior (36x36, TS 55).\n',
    )
    return Lr


# =================================================================================================
# 10. MAP 499 — FESTIVAL GROUNDS - COURT OF EIGHT PAVILIONS (60x44, TS 55, ZERO SHADOWS!)
#     All 8 Themed Kingdom Pavilions, Grounds Ladder Rungs #1-#10 + Ladder Master (`pf_ladder_run`),
#     Warden Hangouts, Alcremie "Festival" Gift (`S629`), Larch's 100-Sliver Stall (`S632`),
#     Lost-Property Eel Receipt Cameo, Pavilion Line 4-Inch Border Dispute, & Processional Way -> 495!
# =================================================================================================
def build_499():
    W, H = 60, 44
    r, m = CC._new_imperial_map(499, W, H, tid=TID_CITY, kit_rows=5)

    # ---- 1. Sculpt 2-Tier Celebratory Court of Eight Pavilions (5-Row White-Marble Cliffs!) ----
    m.ht[:, :] = 4  # Outer caldera curtain walls

    # Tier 3 — North Crownhaven Host Esplanade & Grand Processional Way -> 495 Temple-Arena Plaza!
    m.ht[2:12, 6:54] = 3
    m.ht[0:12, 26:35] = 3       # Open North Processional Way -> 495 (clear lane x=27..33, y=2..10!)

    # Tier 2 — Grand Court of Eight Pavilions (ht=2, walkable y=16..41!)
    m.ht[12:42, 5:55] = 2
    # West Entry Boulevard from 480 Lower Crownhaven NE Gate (cliff y=15..19, clear lane y=20..25 -> arrival (2, 22)!)
    m.ht[16:26, 0:6] = 2

    # Three 5-Row Imperial Marble Staircases Linking Pavilion Court <-> Crownhaven Host Esplanade (cx=29.0!)
    m.stairs(27, 11, w=5, n=5, c='u')   # Central Grand Stair (x=27..31, y=11..15, cx=29.0!)
    m.stairs(12, 11, w=4, n=5, c='u')   # West Esplanade Stair
    m.stairs(44, 11, w=4, n=5, c='u')   # East Esplanade Stair

    m.plan_cliffs(rows=5)

    # Twin Celebratory Fountain Pools flanking the Central Festival Plaza (symmetrical around cx=29.0!)
    pool_mask = np.zeros((H, W), dtype=bool)
    pool_mask[24:28, 21:25] = True
    pool_mask[24:28, 34:38] = True

    E = []
    sign_bases = []

    # ---- 2. EIGHT DISTINCT THEMED KINGDOM PAVILIONS! ----
    # (1) ELOWEN PAVILION (NW Tier 2: silk & blossom timber pavilion `sp_cafe` 5x6 at (7, 16) — ZERO cliff overlap!)
    ev, _ = CC._place_bldg(
        r, 'sp_cafe', 7, 16,
        door_name='Elowen Pavilion',
        plaque="PAVILION I — KINGDOM OF ELOWEN (Saltmere · Briarwick · Verdance · Gloaming).\nBanner: Silkwood Blossom & Emerald Leaf.",
    )
    if ev:
        E.append(ev)
    CC._place_prop(r, 'nt_blossom', 13, 17, solid=True)

    # (2) ISENMAR PAVILION (West-Mid Tier 2: northern timber hall `wh_b` + harbour anchor!)
    ev, _ = CC._place_bldg(
        r, 'wh_b', 6, 24,
        door_name='Isenmar Pavilion',
        plaque="PAVILION II — KINGDOM OF ISENMAR (Rimeholt · Ebbmouth).\nBanner: Glacier Crest & Twin Tidal Harpoons.",
    )
    if ev:
        E.append(ev)
    CC._place_prop(r, 'pf_anchor', 14, 26, solid=True)

    # (3) ASHKAAR PAVILION (SW Tier 2: hearth-timber hall `wh_d` + twin flame braziers — directly south of Isenmar!)
    ev, _ = CC._place_bldg(
        r, 'wh_d', 7, 32,
        door_name='Ashkaar Pavilion',
        plaque="PAVILION III — KINGDOM OF ASHKAAR (Cindervault · Wyrmrest).\nBanner: White-Fire Anvil & Winged Wyrm.",
    )
    if ev:
        E.append(ev)
    CC._place_prop(r, 'fw_brazier', 15, 37, solid=True)
    CC._place_prop(r, 'fw_brazier', 6, 37, solid=True)

    # (4) ZENITH PAVILION (NE Tier 2: sleek glass-steel pavilion `lb_t6a` 6x6 at (47, 16) — ZERO cliff overlap!)
    ev, _ = CC._place_bldg(
        r, 'lb_t6a', 47, 16,
        door_name='Zenith Pavilion',
        plaque="PAVILION IV — REPUBLIC OF ZENITH (Lumen City · Skyreach · Cogsworth).\nBanner: Neon Lattice & Gale Post Wing.",
    )
    if ev:
        E.append(ev)
    CC._place_prop(r, 'lm_arclamp', 45, 19, solid=True)
    CC._place_prop(r, 'lm_arclamp', 53, 19, solid=True)

    # (5) OSSARIA PAVILION (East-Mid Tier 2: terracotta sandstone bazaar pavilion `sp_pots` + statue!)
    ev, _ = CC._place_bldg(
        r, 'sp_pots', 48, 24,
        door_name='Ossaria Pavilion',
        plaque="PAVILION V — ELECTORATE OF OSSARIA (Duneholt · Cragholm).\nBanner: Sunburst Well & Crystal Seam.",
    )
    if ev:
        E.append(ev)
    CC._place_prop(r, 'lm_statue', 45, 26, solid=True)

    # (6) ANTUMBRA PAVILION (SE Tier 2: gothic ivory-indigo pavilion `sp_books` + lantern bellpost!)
    ev, _ = CC._place_bldg(
        r, 'sp_books', 48, 32,
        door_name='Antumbra Pavilion',
        plaque="PAVILION VI — REALM OF ANTUMBRA (Lucent · Gravenmoor).\nBanner: Speculum Mirror & Hollow Lantern.",
    )
    if ev:
        E.append(ev)
    CC._place_prop(r, 'pf_bellpost', 46, 36, solid=True)
    CC._place_prop(r, 'pf_lantern', 52, 36, solid=True)

    # (7) NADIR PAVILION (South-Center Tier 2: shadowed lantern pavilion `sp_masks` + warm lanterns!)
    ev, _ = CC._place_bldg(
        r, 'sp_masks', 28, 33,
        door_name='Nadir Pavilion',
        plaque="PAVILION VII — FREE COMMONWEALTH OF NADIR (Mirefen · Ironreach · Underveil).\nBanner: Crescent Lantern & Unbroken Chain.",
    )
    if ev:
        E.append(ev)
    CC._place_prop(r, 'pf_lantern', 26, 37, solid=True)
    CC._place_prop(r, 'pf_lantern', 33, 37, solid=True)

    # (8) CROWNHAVEN HOST PAVILION (Tier 3 North Esplanade flanking the Processional Way: twin `lb_gate` host halls!)
    ev, _ = CC._place_bldg(
        r, 'lb_gate', 15, 4,
        door_name='Crownhaven Host Pavilion W',
        plaque="PAVILION VIII — GRAND CAPITAL OF CROWNHAVEN (ACCORD HOST).\nWest Reception Hall: Grounds Ladder Registry & Sovereign's Hospitality.",
    )
    if ev:
        E.append(ev)
    ev, _ = CC._place_bldg(
        r, 'lb_gate', 37, 4,
        door_name='Crownhaven Host Pavilion E',
        plaque="PAVILION VIII — GRAND CAPITAL OF CROWNHAVEN (ACCORD HOST).\nEast Rehearsal Cloister: Festival Choir & Pageant Stagecraft.",
    )
    if ev:
        E.append(ev)

    # ---- 3. Central Celebratory Festival Plaza: Fountain, Stalls, Lost Property & Larch's Sliver Booth! ----
    CC._place_prop(r, 'pf_fountain', 27, 23, solid=True)  # Centerpiece Plaza Fountain (27..31, 23..26)
    CC._place_prop(r, 'pf_stall0', 20, 18, solid=True)     # Street-Food Sweets Stall (Alcremie "Festival"!)
    CC._place_prop(r, 'pf_stall1', 37, 18, solid=True)     # Larch's 100-Sliver Exchange Stall!
    CC._place_prop(r, 'pf_stall2', 20, 31, solid=True)     # Festival Lost-Property Tent!
    CC._place_prop(r, 'pf_stall3', 37, 31, solid=True)     # Festival Exhibition & Bracket Kiosk!

    # Banners, Benches, Planters & Blossoms framing the Court of Eight Pavilions
    for lx, ly in ((25, 16), (34, 16), (25, 29), (34, 29), (24, 5), (35, 5), (10, 6), (48, 6)):
        CC._place_prop(r, 'lm_bannerlamp_w' if lx < 30 else 'lm_bannerlamp', lx, ly, solid=True)
    for bx, by in ((24, 21), (34, 21), (24, 28), (34, 28)):
        CC._place_prop(r, 'lm_bench', bx, by, solid=True)
    for px, py in ((16, 21), (42, 21), (19, 36), (39, 36)):
        CC._place_prop(r, 'pf_planter0' if px % 2 == 0 else 'pf_planter3', px, py, solid=True)
    for tx, ty in ((1, 8), (1, 32), (56, 8), (56, 32), (8, 5), (50, 5), (19, 37), (38, 37)):
        CC._place_prop(r, 'nt_blossom' if (tx + ty) % 2 == 0 else 'nt_tree_pink', tx, ty, solid=True)

    CC._place_rail_row(r, 16, 26, 11)
    CC._place_rail_row(r, 32, 43, 11)

    CC._place_signpost(
        r, E, sign_bases, 'Court of Eight Pavilions Directory', 26, 22,
        "FESTIVAL GROUNDS — COURT OF EIGHT PAVILIONS.\n"
        "North: Temple-Arena Processional Plaza  |  West: Lower Crownhaven  |  Challenge all 12 rungs of the Grounds Ladder across Crownhaven!",
    )

    # ---- 4. Paint Value-Separated Imperial Festival Grounds, Sunburst & Twin Pools ----
    m.paint()
    CC._paint_tier_ground(r, 4, [P1('T_f0'), P1('T_f1'), P1('T_f2')], seed=1)
    CC._paint_tier_ground(r, 3, [P1('lm_plaza0'), P1('lm_plaza1')], seed=2)
    CC._paint_tier_ground(r, 2, [P1('lm_pave0'), P1('lm_pave1'), P1('lm_pave2'), P1('lm_pave3')], seed=3)
    CC._paint_tile_rect(r, 19, 17, 39, 32, [P1('lm_plaza0'), P1('lm_plaza1')], seed=7)
    CC._paint_tile_rect(r, 0, 21, 12, 23, [P1('lm_plaza0'), P1('lm_plaza1')], seed=8)

    CC._paint_water_mask(r, pool_mask, auto_name='Ocean', cls_char='w')
    CC._frame_water_coping(r, pool_mask)

    CC._place_sun_mosaic(r, 27, 17)     # Grand North Plaza Sunburst Medallion (27..31, locked dead-on cx=29.0!)
    CC._place_inlay_rect(r, 19, 17, 39, 32)
    CC._place_inlay_line_h(r, 3, 18, 22)
    CC._place_carpet_runner(r, 28, 3, 30, 10, kind='lm')

    # ---- 5. Bidirectional Warps -> 480 Lower Crownhaven (W) & 495 Temple-Arena Plaza (N) ----
    for idx, wy in enumerate((21, 22, 23)):
        E.append({
            'type': 'warp', 'name': f'To Lower Crownhaven NE {idx + 1}', 'at': [1, wy],
            'to': {'map': 480, 'x': 88, 'y': 16, 'dir': 'left'}, 'se': 'Door enter',
        })
    for idx, wx in enumerate(range(28, 32)):
        E.append({
            'type': 'warp', 'name': f'To Temple-Arena Plaza {idx + 1}', 'at': [wx, 3],
            'to': {'map': 495, 'x': 23 + idx, 'y': 37, 'dir': 'up'}, 'se': 'Door enter',
        })

    # ---- 6. LIVE GROUNDS LADDER RUNGS #1-#10 + LADDER MASTER (`pf_ladder` / `pf_ladder_run`)! ----
    # (Rung #11 Wardguard Aldous is in 486 Accord Palace; Rung #12 Cantor Anselm is in 484 Basilica!)
    E.append(_ladder_npc(
        'Weaver Maud', (10, 22), 'trainer_WEAVER', 'right', 'WEAVER', 'Elowen',
        "Weaver Maud (Grounds Ladder #1 — Elowen, :SILKWOOD): Fresh off Briarwick's looms! Ready to test your threads?",
        "Weaver Maud: Clean pattern, not a single dropped stitch! Elowen's pavilion salutes you.",
    ))
    E.append(_ladder_npc(
        'Harpooner Sten', (14, 29), 'trainer_HARPOONER', 'right', 'HARPOONER', 'Isenmar',
        "Harpooner Sten (Grounds Ladder #2 — Isenmar, :FROZEN_LAKE): Rimeholt steel against Crownhaven's brightest! Step onto the ice?",
        "Harpooner Sten: Steady footing even on black ice — well fought!",
    ))
    E.append(_ladder_npc(
        'Streamer Kiri', (46, 22), 'trainer_STREAMER', 'left', 'STREAMER', 'Zenith',
        "Streamer Kiri (Grounds Ladder #3 — Zenith, :NEON_GRID): Chat's watching live from Lumen City! Give 'em a show?",
        "Streamer Kiri: Clip that! Ten thousand viewers just cheered your finish!",
    ))
    E.append(_ladder_npc(
        'Foreman Dunmore', (52, 22), 'trainer_FOREMAN', 'left', 'FOREMAN', 'Zenith',
        "Foreman Dunmore (Grounds Ladder #4 — Zenith, :FACTORY): Cogsworth iron doesn't bend easy. Care to test your torque?",
        "Foreman Dunmore: Solid tolerances — Magnus himself would nod at that match.",
    ))
    E.append(_ladder_npc(
        'Moon Broker Silas', (30, 40), 'trainer_MOON_BROKER', 'up', 'BROKER', 'Nadir',
        "Moon Broker Silas (Grounds Ladder #5 — Nadir, :NEW_MOON): Every bout in the Moon Market has odds — care to beat mine?",
        "Moon Broker Silas: Sharp play! You just cleared Nadir's pavilion with zero margin wasted.",
    ))
    E.append(_ladder_npc(
        'Wyrm Rider Tova', (15, 39), 'trainer_WYRM_RIDER', 'right', 'RIDER', 'Ashkaar',
        "Wyrm Rider Tova (Grounds Ladder #6 — Ashkaar, :DRAGONS_DEN): Wyrmrest wings don't fold for anyone. Shall we spar?",
        "Wyrm Rider Tova: Fierce as white fire! Ashkaar's pavilion lowers its challenge flag.",
    ))
    E.append(_ladder_npc(
        'Lamp-Runner Tansy', (46, 30), 'trainer_LAMP_RUNNER', 'left', 'LAMPRUNNER', 'Ossaria',
        "Lamp-Runner Tansy (Grounds Ladder #7 — Ossaria, :CRYSTAL_CAVERN): Pip's told half Cragholm about you! Let's see if you can outrun my lamp!",
        "Lamp-Runner Tansy: Okay, fine — Pip wasn't exaggerating! Great match!",
    ))
    E.append(_ladder_npc(
        'Well-Keeper Nasim', (52, 30), 'trainer_WELL_KEEPER', 'left', 'WELLKEEPER', 'Ossaria',
        "Well-Keeper Nasim (Grounds Ladder #8 — Ossaria, :DESERT): Duneholt's deep wells reward patience. Ready for the desert heat?",
        "Well-Keeper Nasim: Deep roots and cool heads prevail. Ossaria honours you.",
    ))
    E.append(_ladder_npc(
        'Lantern Acolyte Osric', (45, 39), 'trainer_LANTERN_ACOLYTE', 'left', 'PRIEST', 'Antumbra',
        "Lantern Acolyte Osric (Grounds Ladder #9 — Antumbra, :HOLLOW_CATHEDRAL): By Gravenmoor's quiet flames, shall we test your spirit?",
        "Lantern Acolyte Osric: Your lantern burns steady and clear. Walk in peace.",
    ))
    E.append(_ladder_npc(
        'Embalmer Thessaly', (52, 39), 'trainer_EMBALMER', 'left', 'EMBALMER', 'Antumbra',
        "Embalmer Thessaly (Grounds Ladder #10 — Antumbra, :HOLLOW_CATHEDRAL): Vigil remembers every challenger's tempo. Step inside my Trick Room?",
        "Embalmer Thessaly: You broke our rhythm cleanly. Antumbra salutes a worthy champion.",
    ))

    # Crownhaven Host Pavilion — Grounds Ladder Master (`pf_ladder_run`!)
    ladder_master_rb = (
        'if defined?(pf_ladder_count)\n'
        '  cnt = pf_ladder_count\n'
        '  pbMessage(_INTL("Grounds Ladder Master: Welcome to the Court of Eight Pavilions! You have cleared {1}/12 Grounds Ladder rungs (Rungs 1-10 stand in the pavilions below, #11 in Accord Palace, #12 in the Basilica).", cnt))\n'
        '  if pbConfirmMessage(_INTL("Run consecutive Grounds Ladder matches directly from your next unbeaten rung?"))\n'
        '    pf_ladder_run(heal_between: true)\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("Grounds Ladder Master: Challenge every kingdom\'s pavilion champion beneath the Festival banners!"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Grounds Ladder Master', 'at': [20, 10],
        'pages': [{'graphic': {'sprite': 'trainer_WARDGUARD', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': ladder_master_rb}]}],
    })

    # ---- 7. WARDEN HANGOUTS ACROSS THE PAVILIONS + DORIAN & CELESTINE REHEARSAL! ----
    E.append(CC._make_npc('Juno Pavilion', (12, 20), 'JUNO', 'down', [
        "\\pf[JUNO,happy]Juno: Look at Elowen's pavilion — blossom lanterns all the way up the eaves! No matter what the bracket draws, we came a long way from Ferrow's dock.",
    ]))
    E.append(CC._make_npc('Anja Pavilion', (13, 27), 'ANJA', 'down', [
        "\\pf[ANJA,neutral]Anja: Isenmar's pavilion smells of salt cod and cedar smoke. Remind Ashkaar's lot south of here that our chalk border hasn't moved an inch.",
    ]))
    E.append(CC._make_npc('Brann Pavilion', (13, 36), 'BRANN', 'up', [
        "\\pf[BRANN,happy]Brann: Ashkaar's braziers burn warmer than any fancy Meridian heater, lad! And don't listen to Isenmar — four inches of canvas overhang is standard forge tolerance!",
    ]))
    E.append(CC._make_npc('Rook Pavilion', (49, 22), 'ROOK', 'down', [
        "\\pf[ROOK,smug]Rook: Zenith's pavilion has the best lighting on the whole caldera. Ask the Exhibition Kiosk about the Pageant Bout — Dorian and I cooked up a double battle for the cameras!",
    ]))
    E.append(CC._make_npc('Sahar Pavilion', (50, 31), 'SAHAR', 'down', [
        "\\pf[SAHAR,neutral]Sahar: Ossaria's awnings were woven from Duneholt canvas and Cragholm crystal thread. Even up above the clouds, we keep the desert's honesty.",
    ]))
    E.append(CC._make_npc('Ysolde Pavilion', (49, 40), 'YSOLDE', 'up', [
        "\\pf[YSOLDE,neutral]Ysolde: Antumbra's lanterns burn quietly in the southeast corner. If midnight finds you inside the Basilica's east chapel, someone there may wish to greet you.",
    ]))
    E.append(CC._make_npc('Nyx Pavilion', (27, 40), 'NYX', 'up', [
        "\\pf[NYX,smug]Nyx: First Festival in three centuries with Nadir flying its own pavilion banner instead of sitting in Zenith's shadow. Doesn't mean a thing — and I'm loving every second of it.",
    ]))
    # Canonical Ch20 Overhead Line: Dorian rehearsing in secret with Celestine on Crownhaven Host Esplanade!
    E.append(CC._make_npc('Dorian Rehearsal', (40, 10), 'DORIAN', 'right', [
        "\\pf[DORIAN,happy]Dorian: No, darling, you can't *lie*, so *phrase* it like a threat! Wait — audience! Act natural, Celestine!",
    ]))
    E.append(CC._make_npc('Celestine Rehearsal', (41, 10), 'CELESTINE', 'left', [
        "\\pf[CELESTINE,neutral]Celestine: I cannot act natural when I am rehearsing a banned play about the First Sovereign, Dorian.",
    ]))

    # ---- 8. CANON CH20 STALLS: ALCREMIE "FESTIVAL" GIFT, LARCH 100-SLIVER STALL, LOST PROPERTY & EXHIBITIONS! ----
    # (a) Street-Food Sweets Stall — Gift: Alcremie "Festival" (Lv 60, Sweet Veil, S629)!
    alcremie_rb = (
        'if $game_switches[629]\n'
        '  pbMessage(_INTL("Sweets Baker: Look at Festival twirling beside you! Best pastry partner in all eight kingdoms."))\n'
        'else\n'
        '  pbMessage(_INTL("Sweets Baker: Fresh candied berries, Rimeholt snow-cream, and Briarwick honey puffs! Wait — you\'re the challenger everyone\'s cheering for!"))\n'
        '  pbMessage(_INTL("Sweets Baker: Here — a thank-you for not being glass, and for reminding Crownhaven how to smile during Festival week. Would you adopt my little Alcremie, \\"Festival\\"?"))\n'
        '  if pbConfirmMessage(_INTL("Accept Alcremie \\"Festival\\" (Lv. 60, Sweet Veil) into your care?"))\n'
        '    pk = Pokemon.new(:ALCREMIE, 60)\n'
        '    pk.name = "Festival"\n'
        '    pk.ability = :SWEETVEIL\n'
        '    pk.calc_stats\n'
        '    if pbAddPokemon(pk)\n'
        '      $game_switches[629] = true\n'
        '      pbMessage(_INTL("Sweets Baker: Sweet dreams and sweet victories to you both!"))\n'
        '    end\n'
        '  else\n'
        '    pbMessage(_INTL("Sweets Baker: She\'ll be right here frosting berry tarts whenever you want to take her along!"))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Festival Sweets Baker', 'at': [21, 20],
        'pages': [{'graphic': {'sprite': 'NPC 18', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': alcremie_rb}]}],
    })
    E.append({
        'type': 'event', 'name': 'Alcremie Festival', 'at': [22, 20],
        'pages': [
            {'graphic': {'sprite': 'Followers/ALCREMIE_1', 'dir': 'down'}, 'trigger': 'action', 'step_anime': True,
             'commands': ['Festival spins joyfully in a swirl of sweet berry cream!']},
            {'cond': {'switch': S_ALCREMIE_GIFT}, 'commands': []},
        ],
    })

    # (b) Larch's Glassfall Sliver Exchange Stall (Final Tier 100 — S632!)
    sliver_stall_rb = (
        'if $game_switches[632]\n'
        '  pbMessage(_INTL("Larch\'s Assistant: Every Glassfall Sliver logged and catalogued! Professor Larch says your fieldwork saved Velmora a decade of guesswork."))\n'
        'else\n'
        '  slivers = [622, 623, 624, 630, 631].count { |sw| $game_switches[sw] }\n'
        '  pbMessage(_INTL("Larch\'s Research Stall: Final Glassfall Sliver Exchange! Crownhaven Slivers logged here: {1}/5 (Basilica Bell, Memorial Garden, Sanctum Window, Arena Stands, Spire Scaffold).", slivers))\n'
        '  if slivers >= 3 || $game_switches[160]\n'
        '    pbMessage(_INTL("Larch\'s Assistant: Remarkable resonance data! Professor Larch left this Master-tier prize kit for the challenger who gathered Crownhaven\'s Slivers!"))\n'
        '    if pbReceiveItem(:ABILITYPATCH)\n'
        '      pbReceiveItem(:PPMAX)\n'
        '      $game_switches[632] = true\n'
        '    end\n'
        '  else\n'
        '    pbMessage(_INTL("Larch\'s Assistant: Gather at least 3 of Crownhaven\'s hidden Glassfall Slivers (or return after the Finale) to claim Larch\'s final-tier research kit!"))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Larch Sliver Stall', 'at': [38, 20],
        'pages': [{'graphic': {'sprite': 'trainer_SCIENTIST', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': sliver_stall_rb}]}],
    })

    # (c) Canon Cameo: Festival Lost-Property Tent (CR_LOST_PROPERTY — Kestrel's Ebbmouth eel receipt!)
    E.append(CC._make_npc('Lost Property Clerk', (21, 33), 'NPC 14', 'down', [
        "Lost-Property Clerk: Seven days of forty thousand visitors, and somehow our Lost-Property Tent has only ever received ONE item.",
        "Lost-Property Clerk: A crumpled Ebbmouth wharf receipt from months ago: 'THE BOY (4 EELS, DAILY)'. A silver-haired delegate came by three times pretending it wasn't his before finally tucking it inside his coat.",
    ]))

    # (d) Canon Cameo: The Pavilion Line 4-Inch Border Dispute (CR_DELEGATION_DISPUTE between Isenmar & Ashkaar!)
    E.append(CC._make_npc('Pavilion Surveyor', (10, 31), 'NPC 20', 'down', [
        "Accord Surveyor: Ashkaar's tent peg is four inches across the chalk line into Isenmar's plot! Neither delegation will speak to the other, so they both dictate increasingly rude notes through me.",
        "Accord Surveyor: I'm strongly tempted to grab a wet sponge and redraw the chalk line four inches north — don't tell Clerk-Superior Fenwright!",
    ]))

    # (e) Festival Exhibition & Bracket Kiosk (`Prismfall::Festival.exhibition_menu` + `show_bracket`)!
    exh_kiosk_rb = (
        'if !defined?(Prismfall::Festival)\n'
        '  pbMessage(_INTL("Exhibition Kiosk: Step north up the Grand Processional Way to reach the Temple-Arena of the Blessing!"))\n'
        'else\n'
        '  cmds = [_INTL("Enter Exhibition Match"), _INTL("View Live Festival Bracket"), _INTL("Cancel")]\n'
        '  ch = pbMessage(_INTL("Exhibition Kiosk: Official Festival Grounds schedule — Pageant Bout, Garden Match & more!"), cmds, cmds.length)\n'
        '  if ch == 0\n'
        '    res = (Prismfall::Festival.exhibition_menu rescue nil)\n'
        '    if res.nil?\n'
        '      pbMessage(_INTL("Exhibition Kiosk: Exhibitions open from Day 3 onward (or right after challengers finish their bracket rounds)!"))\n'
        '    end\n'
        '  elsif ch == 1\n'
        '    Prismfall::Festival.show_bracket rescue pbMessage(_INTL("The bracket will post once the Festival Draw begins."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Exhibition Kiosk Clerk', 'at': [38, 33],
        'pages': [{'graphic': {'sprite': 'NPC 19', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': exh_kiosk_rb}]}],
    })

    # Collectibles
    E.append(CC._visible_item((53, 10), 'RARECANDY', name='Item RareCandy'))
    E.append(CC._visible_item((8, 10), 'CHOICEBAND', name='Item ChoiceBand'))
    E.append(CC._hidden_item((30, 28), 'PPMAX', name='Hidden PPMax'))

    # ---- 9. Dress Rubric Patina, Resolve & Strict Verify (ZERO outdoor depthkit shadows!) ----
    hid_pts = [(30, 28)]
    exc_pts = (
        [(2, 22), (1, 21), (1, 22), (1, 23)]
        + [(x, 3) for x in range(28, 32)]
        + [(x, 4) for x in range(28, 32)]
    )
    CC._dress_imperial_rubric(r, seed=499, hidden_pts=hid_pts, exclude_pts=exc_pts)
    CC._dress_water_glints(r, seed=499)

    Lr = RC.resolve(m.L, TID_CITY)
    CC._strip_gravel_and_water_city(Lr, m, CC._stone_map(TID_CITY), clean_water=True)
    CC._fix_autotiles_single_layer(Lr)
    Lr[2, 28, 30] = 0

    CC._seal_cells(Lr, TID_CITY, r.seal_doors)
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E], 'Map 499 Festival Grounds - Court of Eight Pavilions')
    CC._verify_map_strict(
        Lr, TID_CITY, E, start=(2, 22), label='499 Festival Grounds - Court of Eight Pavilions',
        check_rubric=True, outdoor=True,
        must_be_clear=[(2, 22), (1, 21), (1, 22), (1, 23), (29, 3), (30, 3), (29, 4), (30, 4), (29, 15)],
        signpost_bases=sign_bases, max_cut_pct=3.0,
    )

    spec = {
        'id': 499,
        'name': 'Festival Grounds - Court of Eight Pavilions',
        'parent': 480,
        'bgm': 'Ingido Plateau',
        'map_audio': {'bgm': 'Town - Crownhaven', 'bgs': ''},
        'tone': [8, 6, 4, 0],
        'metadata': {
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': True,
            'MapPosition': CH_POS,
        },
        'biome': 'city',
        'tileset': TID_CITY,
        'rubric': True,
        'events': E,
    }
    CC._write_spec(
        499, Lr, spec, '499_festival_grounds_court_of_eight_pavilions.yaml',
        '# GENERATED by mapgen/layouts/crownhaven_districts.py (Batch 5C-2 Grand v2): 499 Festival Grounds - Court of Eight Pavilions (60x44, TS 55).\n',
    )
    return Lr


def main():
    print('=== Building Batch 5C-2 (Part B): Crownhaven Outdoor Districts & Festival Grounds (495, 496, 497, 498, 499) ===')
    build_495()
    build_496()
    build_497()
    build_498()
    build_499()
    print('=== Batch 5C-2 Part B Complete (5/5 strict verified!) ===')


if __name__ == '__main__':
    main()
