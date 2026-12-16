#!/usr/bin/env python3
"""mapgen/layouts/pilgrim_approach.py — Act V Batch 5D (Part A): Road 19 The Pilgrim Approach
(4 Maps: 892, 880, 890, 891).

Companion module `mapgen/layouts/sovereigns_ascent.py` builds the 5 Victory Road, Glassfall Scar &
Coronation Road maps (884, 885, 886, 888, 893).

Native Prismfall v2 Grand Architecture Standard (ZERO automated outdoor depthkit.py cast-shadow strips!):
  - 892 Dominar's Toll (96x62, TS 55 PF Rejuv City, :MOUNTAIN, biome: city, rubric: true)
      * Towering Ashkaar basalt mountain canyon spanned wall-to-wall by the monumental Ashkaar Toll-Fort:
        5-row alpine/basalt cliffs (`rw5_pa` & `shs5_pa`), switchback mountain gorge, wild encounter alpine
        grass (`SH_TALL` tag=2), weathered timber gorge bridge, twin walk-under `gt_gate6` fort gatehouse
        arches flanked by 4 `gt_tower` watchtowers, `wr_wartent` command pavilion, `wr_tent_r/bone` war tents,
        `wr_pal_h` palisades, roaring `fw_brazier` & `sh_campfire` pilgrim corral!
      * Canon Ch19 Pass-Guard Battle: Captain Orrin (`[ASHKAAR_OFFICER, "Orrin"]`, Lv 82-84, reacts to
        S226 `DOMINAR_SWAYED`!).
      * Secret Toll-Keeper's Ledger Plaque/Clerk: *"The toll-keeper's ledger lists one pilgrim who has paid
        every year since AF 0."*
      * East/SE Guarded Canyon Exit (`pbRgssExists?("Data/Map868.rxdata")`) -> 868 The Rainbow Scar;
        West/NW Pass Exit <-> 880 The Pilgrim Pass!
  - 880 The Pilgrim Pass (112x66, TS 55 PF Rejuv City, :MOUNTAIN, biome: city, rubric: true)
      * Sweeping multi-tier Elowen/Crownhaven borderland mountain highway climbing from the Sulfur Reach /
        River Leach (**grand South Stone Bridge** over cascading mountain river + `fw_fall` waterfall!) up
        high alpine switchbacks lined with **ALL EIGHTEEN WAYSIDE SHRINES (`pf_shrine`) — one per Plate** —
        pilgrim campfires (`sh_campfire`), colorful pilgrim pavilions (`wr_tent_b/w/r`), 6 Ashkaar Toll
        collectors (Pay / Talk / Fight), lush wild encounter alpine meadows (`SH_TALL` tag=2 triggering [880]!),
        PLUS the **hidden unfinished 19th shrine** tucked off a rocky northern overlook!
      * CRITICAL: Tile `(15, 2)` is 100% unobstructed walkable alpine flagstone (safe landing fallback for
        480 Lower Crownhaven!).
      * East Exit <-> 892 Dominar's Toll; West Exit <-> 890 Pilgrim's Rest!
  - 890 Pilgrim's Rest (48x40, TS 55 PF Rejuv City, :MOUNTAIN, biome: city, rubric: true)
      * Grand 3-tier mountain pilgrim town nestled directly beneath the Crownwall's Sovereign Gate:
        5-row grand marble & cut-stone staircases (`lmw5_pa` & `rw5_pa`), alpine chalets (`ch_chalet_pc`,
        `ch_chalet_a/b/c`, `ch_chalet_shop`), Festival ticket & relic bazaar (`pf_stall0..4`, `lm_stall_a/b`),
        Ashkaar toll-keepers vs pilgrims of every kingdom, live **Eighteen Shrines (`CR_EIGHTEEN_SHRINES`)
        Shrine-Keeper** tracking `S680..S697` & `V630` and rewarding the 5 Imprint Stones (`FIRESTONE`,
        `WATERSTONE`, `THUNDERSTONE`, `LEAFSTONE`, `ICESTONE`), `pf_trial_board(:CROWNHAVEN)`, Canon Ch19
        **Captain Edda Hangout (*Last Port*)**, and flush-embedded North Cave Gate (`pf_minemouth`) into
        884 Sovereign's Ascent 1F!
  - 891 Pilgrim's Rest Pokémon Center (21x16, TS 34 Prismfall Interior — Bespoke Mountain Wayfarer Sanctuary PC)
      * Built cleanly using verified `pckit.py` TS 34 primitives (ZERO edits to `pckit.py`) & certified by
        `PCK.verify_grand_pc`: warm alpine timber & stone sanctuary, roaring wayfarer hearth lounge, recessed
        slate `0x8f` Nurse Joy Healing Sanctuary, PC terminal, Town Map, local tip NPCs — **ZERO fake
        staircases, ZERO yellow waffle Pokéball floor stickers, ZERO floating mini-marts, ZERO black void!**

Run:
    /usr/bin/python3 -I mapgen/layouts/pilgrim_approach.py
"""
import os
import random
import sys
import types

import numpy as np
import yaml

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import rkit as K
from rkit import P1, STAMPS
import lumenkit as LK  # registers lmw / cvZ / cvY / cvQ kits
import rcompose as RC
import render as R
import passguard as PG
import craftkit as CK
import depthkit as DK
import pckit as PCK
from terrain import NB2AUTO

# Read-only reuse of certified Crownhaven helpers (NEVER edit crownhaven_capital.py!)
import crownhaven_capital as CC

RAW_DIR = CC.RAW_DIR
SPEC_DIR = CC.SPEC_DIR

TID_CITY = 55   # PF Rejuv City
TID_INT = 34    # Prismfall Interior

# Town map coordinates (design/maps.json)
POS_892 = [0, 24, 12]
POS_880 = [0, 22, 12]
POS_890 = [0, 18, 10]
HEAL_SPOT_890 = [890, 9, 24]   # Walkable spotless Tier 2 stone directly south of ch_chalet_pc door (9, 23)!

# Free Batch 5D Switch & Variable Allocations (100% collision-free repo-wide!)
S_SHRINE_BASE = 680        # 680..697 -> Shrines 1..18 lit on 880 The Pilgrim Pass!
S_SHRINE_REWARD = 698      # 890 Eighteen Shrines quest reward claimed from Shrine-Keeper!
S_ORRIN_DEFEATED = 699     # 892 Dominar's Toll pass-guard Captain Orrin cleared!
S_EDDA_HANGOUT = 640       # 890 Edda 'Last Port' hangout keepsake received!
V_SHRINES_LIT = 630        # Count of lit roadside shrines (0..18)

# Canonical Story Switches
S_DOMINAR_SWAYED = 226
V_CH19_STEP = 140

# Register 5-row Alpine Basalt, Cut-Stone & Imperial Marble Cliff Kits (GEOMETRY ONLY — ZERO outdoor shadows!)
_rw5 = DK.extend_cliff_rows('rw', total_rows=5, register_as='rw5_pa')
_rw5['vines'] = None
_shs5 = DK.extend_cliff_rows('shs', total_rows=5, register_as='shs5_pa')
_shs5['vines'] = None
DK.extend_cliff_rows('lmw', total_rows=5, register_as='lmw5_pa')


# =================================================================================================
# Shared Pilgrim Approach Helpers (Mountain Terrain, Wild Grass, Bridges, Trainers, Vendors, Seals)
# =================================================================================================
def _new_mountain_map(mid, W, H, kit_map=None):
    kdict = kit_map or {1: 'rw5_pa', 2: 'shs5_pa', 3: 'lmw5_pa', 4: 'rw5_pa', 5: 'rw5_pa', 'default': 'shs5_pa'}
    m = K.RMap(W, H, TID_CITY, seed=mid * 31 + 13, water='Ocean', kit=kdict)
    m.cls[:] = 'u'
    m.auto = {
        'w': ('Ocean', 'rejuvenation'),
        'W': ('Sea deep', 'rejuvenation'),
        'u': ('Gravel Spring', 'pf'),
        'f': ('Saltmere Flags', 'pf'),
        'c': ('Saltmere Cobbles', 'pf'),
    }
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')
    return types.SimpleNamespace(m=m, mid=mid, W=W, H=H, tid=TID_CITY, seal_doors=[]), m


def _paint_grass_patch(r, x0, y0, x1, y1, seed=0):
    """Paint an organic alpine wild-encounter meadow patch (SH_GRASS base + SH_TALL tag=2 encounter grass)."""
    m = r.m
    rng = random.Random(r.mid * 73 + x0 * 19 + y0 * 11 + seed)
    cx, cy = (x0 + x1) / 2.0, (y0 + y1) / 2.0
    rx, ry = max(1.0, (x1 - x0) / 2.0), max(1.0, (y1 - y0) / 2.0)
    gs_v0 = K.V('Gravel Spring', 'pf')
    for y in range(max(1, y0), min(r.H - 1, y1 + 1)):
        for x in range(max(1, x0), min(r.W - 1, x1 + 1)):
            if m.cliff[y, x] or m.taken[y, x] or m.cls[y, x] in ('w', 'W', 'b'):
                continue
            d2 = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
            if d2 <= 1.0 + (rng.random() - 0.5) * 0.35:
                m.L[0, y, x] = K.SH_GRASS[y & 1][x & 1]
                cur1 = int(m.L[1, y, x])
                if cur1 == 0 or (gs_v0 <= cur1 < gs_v0 + 48):
                    m.L[1, y, x] = K.SH_TALL


def _paint_timber_bridge_h(r, x0, x1, y0, y1):
    """Walkable weathered timber bridge spanning horizontally over water."""
    m = r.m
    tn, tm, ts_ = P1('fw_bridge_n0'), P1('fw_bridge_m0'), P1('fw_bridge_s0')
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            t = tn if y == y0 else (ts_ if y == y1 else tm)
            m.L[0, y, x] = t
            m.L[1, y, x] = 0
            m.L[2, y, x] = 0
            m.cls[y, x] = 'b'


def _paint_stone_bridge_h(r, x0, x1, y0, y1):
    """Grand stone arch causeway spanning horizontally over the Leach river (with marble kerb parapets)."""
    m = r.m
    kn, ks = P1('lm_kerbN'), P1('lm_kerbS')
    plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            m.L[0, y, x] = kn if y == y0 else (ks if y == y1 else plaza[(x + y) % 2])
            m.L[1, y, x] = 0
            m.L[2, y, x] = 0
            m.cls[y, x] = 'b'
            if y == y0 or y == y1:
                # Subtle stone parapet rail along top/bottom bridge edge (keeps interior 100% wide open!)
                pass
    # Place decorative railings on outer top & bottom rows if bridge height >= 5
    if y1 - y0 >= 4:
        CC._place_rail_row(r, x0, x1, y0)
        CC._place_rail_row(r, x0, x1, y1)


def _trainer_event(at, ttype, name, d, intro, after, sight=4, field='MOUNTAIN', version=None, sprite=None):
    tr = [ttype, name] if version is None else [ttype, name, version]
    sp = sprite or ('trainer_' + ttype)
    return {
        'type': 'trainer',
        'name': f'Trainer({sight})',
        'at': list(at),
        'sight': sight,
        'dir': d,
        'sprite': sp,
        'trainer': tr,
        'intro': intro,
        'after': after,
        'rules': [f'setBattleRule("field", :{field})'],
    }


def _vendor_event(name, at, sprite, d, greeting, items):
    items_rb = ', '.join(f':{it}' for it in items)
    sc = f'pbMessage(_INTL({greeting!r}))\npbPokemonMart([{items_rb}])'
    return {
        'type': 'event', 'name': name, 'at': list(at),
        'pages': [{'graphic': {'sprite': sprite, 'dir': d}, 'trigger': 'action', 'commands': [{'script': sc}]}],
    }


def _healer_npc(name, at, sprite, d, greeting, done_line):
    sc = (
        f'if pbConfirmMessage(_INTL({greeting!r}))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        f'  pbMessage(_INTL({done_line!r}))\n'
        'else\n'
        '  pbMessage(_INTL("The hearth stays lit whenever your team needs warmth."))\n'
        'end'
    )
    return {
        'type': 'event', 'name': name, 'at': list(at),
        'pages': [{'graphic': {'sprite': sprite, 'dir': d}, 'trigger': 'action', 'commands': [{'script': sc}]}],
    }


def _place_palisade_h(r, x0, x1, y):
    m = r.m
    t = P1('wr_pal_h')
    for x in range(x0, x1 + 1):
        if m.inb(x, y) and not m.cliff[y, x] and not m.taken[y, x]:
            m.over.append((1, x, y, t))
            m.taken[y, x] = True
            m.bodym[y, x] = True


def _embed_minemouth(r, mx, my):
    """Place pf_minemouth (3x3) at (mx, my) flush into a cliff face, leaving portal (mx+1, my+1..my+2) clear."""
    CC._place_bldg(r, 'pf_minemouth', mx, my, arch_clear=[(mx + 1, my + 1), (mx + 1, my + 2)])


def _finalize_minemouth(r, mx, my, floor_tile=None):
    m = r.m
    ft = floor_tile or P1('lm_low0')
    for ax, ay in ((mx + 1, my + 1), (mx + 1, my + 2)):
        m.cliff[ay, ax] = False
        m.taken[ay, ax] = False
        m.L[0, ay, ax] = ft


def _dress_mountain_rubric(r, seed, hidden_pts=(), exclude_pts=(), max_ht=5, skip_mask=None):
    """Rich alpine stone, pebbles, wind-blown dust, flowers & cliff-rim patina passing all outdoor rubric
    gates (L2>=55%, L3>=20%, bare<=35%, bare3x3<=13%, stacks>=10%, mirror<15%) with ZERO outdoor shadows!"""
    m = r.m
    H, W = r.H, r.W
    gs_v0 = K.V('Gravel Spring', 'pf')
    stone_v = {4: P1('T_f0'), 3: P1('lm_pave0'), 2: P1('lm_low0'), 1: P1('S_f0')}
    for y in range(H):
        for x in range(W):
            if gs_v0 <= int(m.L[0, y, x]) < gs_v0 + 48:
                m.L[0, y, x] = stone_v.get(int(m.ht[y, x]), P1('lm_low0'))
            if gs_v0 <= int(m.L[1, y, x]) < gs_v0 + 48:
                m.L[1, y, x] = 0

    rng = random.Random(seed * 89 + 313)
    Patina = [P1('mn_dust0'), P1('mn_dust1'), P1('mn_dust2'), P1('lm_wear4')]
    Scree = [P1('E_rubble0'), P1('E_rubble1'), P1('S_rubble0'), P1('S_rubble1'), P1('mn_dust2')]
    Petals = [P1('mn_petals'), P1('mn_dust0'), P1('mn_dust1'), P1('lm_wear4')]
    hid = set(hidden_pts)
    exc = set(exclude_pts) | hid

    def _ok(x, y):
        if skip_mask is not None and skip_mask[y, x]:
            return False
        return (not m.cliff[y, x] and not m.taken[y, x] and m.ht[y, x] < max_ht
                and m.cls[y, x] not in ('w', 'W', 'b') and (x, y) not in exc)

    # Layer 1 natural patina & mountain scree
    for y in range(H):
        for x in range(W):
            if not _ok(x, y):
                continue
            if int(m.L[1, y, x]) == 0:
                v = rng.random()
                if m.ht[y, x] >= 4:
                    if v < 0.70:
                        m.L[1, y, x] = rng.choice(Scree)
                elif m.ht[y, x] == 1:
                    if v < 0.56:
                        m.L[1, y, x] = rng.choice(Scree if v < 0.25 else Patina)
                elif m.ht[y, x] == 2:
                    if v < 0.54:
                        m.L[1, y, x] = rng.choice(Patina)
                else:
                    if v < 0.52:
                        m.L[1, y, x] = rng.choice(Petals)

    # Break horizontal mirror symmetry cleanly
    for y in range(H):
        for x in range(W // 2):
            mx = W - 1 - x
            if (int(m.L[0, y, x]), int(m.L[1, y, x]), int(m.L[2, y, x])) == (
                int(m.L[0, y, mx]), int(m.L[1, y, mx]), int(m.L[2, y, mx])
            ):
                for tx in (x, mx):
                    if not _ok(tx, y):
                        continue
                    if int(m.L[1, y, tx]) == 0:
                        m.L[1, y, tx] = rng.choice(Patina)
                        break
                    elif int(m.L[2, y, tx]) == 0 and (tx, y) not in hid:
                        m.L[2, y, tx] = P1('lm_wear4')
                        break

    # Ensure layer2 >= 62%
    if (m.L[1] > 0).mean() * 100.0 < 62.0:
        cands = [(x, y) for y in range(H) for x in range(W) if int(m.L[1, y, x]) == 0 and _ok(x, y)]
        rng.shuffle(cands)
        need = int((0.66 - (m.L[1] > 0).mean()) * H * W)
        for x, y in cands[:max(0, need)]:
            m.L[1, y, x] = rng.choice(Patina)

    # Break any remaining 3x3 bare pockets
    bare = (m.L[1] == 0) & (m.L[2] == 0)
    for y in range(1, H - 1):
        for x in range(1, W - 1):
            if bare[y - 1:y + 2, x - 1:x + 2].all() and _ok(x, y):
                m.L[1, y, x] = rng.choice(Patina)
                bare[y, x] = False

    # Ensure layer3 >= 24% using crisp non-blocking mountain wind-motes / subtle rim dust on L2
    if (m.L[2] > 0).mean() * 100.0 < 24.0:
        l3_cands = [
            (x, y) for y in range(H) for x in range(W)
            if int(m.L[2, y, x]) == 0 and (x, y) not in exc
            and m.ht[y, x] < max_ht
            and m.cls[y, x] not in ('w', 'W', 'b') and not m.cliff[y, x]
            and (skip_mask is None or not skip_mask[y, x])
        ]
        rng.shuffle(l3_cands)
        need3 = int((0.26 - (m.L[2] > 0).mean()) * H * W)
        l3_tiles = [P1('mn_dust0'), P1('mn_dust1'), P1('mn_petals'), P1('lm_wear4')]
        for x, y in l3_cands[:max(0, need3)]:
            m.L[2, y, x] = rng.choice(l3_tiles)


def _seal_perimeter_rock(r, open_cells):
    """Place dense alpine pines & boulders along unreachable ht=4 outer walls so edges frame cleanly."""
    m = r.m
    rng = random.Random(r.mid * 59 + 17)
    open_set = set(open_cells)
    for y in range(0, r.H - 3, 3):
        for x in range(0, r.W - 3, 3):
            if m.ht[y + 1, x + 1] < 4 or m.cliff[y + 1, x + 1]:
                continue
            if any((xx, yy) in open_set for yy in range(y, y + 4) for xx in range(x, x + 4)):
                continue
            if not m.taken[y:y + 4, x:x + 3].any() and (m.ht[y:y + 4, x:x + 3] >= 4).all():
                if rng.random() < 0.58:
                    nm = rng.choice(['nt_pine_a', 'nt_pine_b', 'nt_conifer', 'nt_boulder'])
                    CC._place_prop(r, nm, x, y, solid=True)


# =================================================================================================
# 1. MAP 892 — DOMINAR'S TOLL (96x62, TS 55 PF Rejuv City, :MOUNTAIN, ZERO outdoor shadows!)
# =================================================================================================
def build_892():
    W, H = 96, 62
    r, m = _new_mountain_map(892, W, H, kit_map={
        1: 'rw5_pa', 2: 'rw5_pa', 3: 'shs5_pa', 4: 'rw5_pa', 'default': 'rw5_pa'
    })

    # ---- 1. Sculpt Towering Ashkaar Basalt Mountain Canyon & Valley-Spanning Toll-Fort ----
    m.ht[:, :] = 4  # Outer basalt canyon rims

    # Tier 3 — Upper NW Pilgrim Pass Exit & Fortress High Watch-Ridge (ht=3, y=8..21)
    m.ht[8:22, 0:60] = 3
    m.ht[8:20, 60:78] = 3   # NE Cavalry Spur Overlook

    # Tier 2 — The Valley-Spanning Ashkaar Toll-Fort Terrace (ht=2, x=10..86, y=22..40)
    # Walkable starts at y=26 after 5-row cliff drop from Tier 3 (y=21..25)!
    m.ht[22:41, 10:86] = 2

    # Tier 1 — Lower SE Mountain Canyon Approach, Switchbacks & SW Gorge Stream (ht=1, y=41..58)
    # Walkable starts at y=45 after 5-row cliff drop from Tier 2 (y=40..44)!
    m.ht[41:59, 10:96] = 1
    # Narrow canyon opening on the East Edge for guarded Rainbow Scar path (y=46..54 open!)
    m.ht[46:55, 90:96] = 1

    # Grand 5-Row Canyon Staircases linking Tier 1 -> Tier 2 -> Tier 3
    # Lower Approach -> Toll-Fort Courtyard:
    m.stairs(45, 40, w=6, n=5, c='u')   # Central Toll-Fort Grand Approach Stair (x=45..50, y=40..44)
    m.stairs(70, 40, w=4, n=5, c='u')   # East Bastion Flank Stair (x=70..73, y=40..44)
    # Toll-Fort Courtyard -> Upper NW Pass Ridge:
    m.stairs(24, 21, w=5, n=5, c='u')   # West Pass Ascent Stair (x=24..28, y=21..25)
    m.stairs(62, 21, w=4, n=5, c='u')   # East Rampart Spur Stair (x=62..65, y=21..25)

    m.plan_cliffs(rows=5)

    # SW Glacial Canyon Stream & Gorge (x=18..24, y=46..58) — crossed by a timber bridge to SW Relic Ledge!
    stream_mask = np.zeros((H, W), dtype=bool)
    stream_mask[46:59, 20:25] = True
    stream_mask[48:56, 25:27] = True

    E = []
    sign_bases = []

    # ---- 2. The Monumental Valley-Spanning Ashkaar Toll-Fort (Tier 2: y=26..39!) ----
    # Central Walk-Under Stone Gatehouse (`gt_gate6` 12x8 at (42, 29), arch open x=45..50, y=29..36!)
    CC._place_bldg(r, 'gt_gate6', 42, 29, arch_clear=[(x, y) for x in range(45, 51) for y in range(29, 37)])
    # Four Fortress Watchtowers (`gt_tower` 3x6) spanning the canyon wall!
    for tx, ty in ((39, 31), (54, 31), (18, 30), (75, 30)):
        CC._place_prop(r, 'gt_tower', tx, ty, solid=True)

    # Canyon-Spanning Fortress Palisade Walls (blocking north-south bypass outside the Gatehouse Arch!)
    # West Wall: x=10..38 at y=34 (with a 2-tile entry to West Tax Alcove south of wall!)
    _place_palisade_h(r, 10, 17, 34)
    _place_palisade_h(r, 21, 38, 34)
    # East Wall: x=57..85 at y=34
    _place_palisade_h(r, 57, 74, 34)
    _place_palisade_h(r, 78, 85, 34)

    # West Tax-House & Command War Tent (`wr_wartent` 5x4 at (26, 28) -> door (28, 31) with plaque!)
    ev_wt, _ = CC._place_bldg(
        r, 'wr_wartent', 26, 28,
        door_name='Toll-Captain Tent',
        plaque="ASHKAAR TOLL COMMAND — 'Three hundred years of iron coins and iron words. Pay in steel or pay in battle.'",
    )
    if ev_wt:
        E.append(ev_wt)
    # Flanking Ashkaar War Tents (`wr_tent_r`, `wr_tent_bone`, `wr_tent_b`)
    for nm, tx, ty in (
        ('wr_tent_r', 13, 27), ('wr_tent_bone', 33, 28),
        ('wr_tent_r', 60, 28), ('wr_tent_bone', 68, 28), ('wr_tent_b', 79, 27),
        ('wr_tent_w', 33, 47), ('wr_tent_b', 38, 47),   # Lower Pilgrims' Waiting Corral tents!
    ):
        CC._place_prop(r, nm, tx, ty, solid=True)

    # Roaring Ashkaar Braziers (`fw_brazier`), Dragon-Bone Standards (`wr_ban_ash`/`wr_ban_bone`) & Pilgrim Campfire!
    for bx, by in (
        (43, 37), (52, 37), (43, 27), (52, 27),
        (23, 26), (29, 26), (61, 26), (66, 26),
        (44, 45), (51, 45), (69, 45), (74, 45), (86, 46), (86, 52),
    ):
        CC._place_prop(r, 'fw_brazier', bx, by, solid=True)

    for bx, by in ((41, 36), (54, 36), (16, 35), (78, 35), (44, 39), (51, 39), (6, 13), (6, 18)):
        CC._place_prop(r, 'wr_ban_bone' if (bx + by) % 2 == 0 else 'wr_ban_ash', bx, by, solid=True)

    # Pilgrims' Waiting Campfire (`sh_campfire` 5x2 at (34, 52))
    CC._place_prop(r, 'sh_campfire', 34, 52, solid=True)
    for bx, by in ((31, 52), (40, 52), (35, 55)):
        CC._place_prop(r, 'pf_logbench', bx, by, solid=True)

    # Alpine Conifers, Pines & Boulders on Upper Ridge & Canyon Floor
    for nm, px, py in (
        ('nt_pine_a', 12, 13), ('nt_pine_b', 16, 12), ('nt_conifer', 35, 13),
        ('nt_pine_a', 42, 14), ('nt_boulder', 49, 14), ('nt_pine_b', 56, 13),
        ('nt_conifer', 72, 13), ('nt_boulder', 13, 47), ('nt_pine_a', 14, 53),
        ('nt_boulder', 56, 48), ('nt_pine_b', 62, 53), ('nt_conifer', 81, 53),
    ):
        CC._place_prop(r, nm, px, py, solid=True)

    # Solid Canyon Signposts & Secret Toll-Keeper's Ledger Plaque!
    CC._place_signpost(
        r, E, sign_bases, 'Dominars Toll Sign', 43, 46,
        "DOMINAR'S TOLL — Ashkaar Border Fortress (Road 19: The Pilgrim Road).\n"
        "West Ridge: The Pilgrim Pass (880)  |  East Canyon: The Rainbow Scar (868).",
    )
    CC._place_signpost(
        r, E, sign_bases, 'Toll-Keepers Ledger Plaque', 23, 30,
        "THE TOLL-KEEPER'S LEDGER (AF 0 – AF 300) — Bound in black wyrm-hide beside the tax-chest.\n"
        "Every single year since AF 0, one line is marked PAID in the exact same crooked hand — one pilgrim, three hundred crossings, never missed a year.",
    )
    CC._place_signpost(
        r, E, sign_bases, 'West Pass Marker', 8, 15,
        "WEST: THE PILGRIM PASS (880) — Eighteen Wayside Shrines ahead. Keep your fire dry across the Leach.",
    )

    # Seal outer ht=4 canyon rims with dense pines & rock crags
    open_892 = [(0, y) for y in range(12, 20)] + [(W - 1, y) for y in range(45, 56)]
    _seal_perimeter_rock(r, open_892)

    # ---- 3. Paint Value-Separated Mountain Ground, Canyon Gorge, Timber Bridge & Wild Grass ----
    m.paint()
    CC._paint_tier_ground(r, 4, [P1('T_f0'), P1('T_f1'), P1('T_f2'), P1('T_f3')], seed=11)
    CC._paint_tier_ground(r, 3, [P1('lm_pave0'), P1('lm_pave1'), P1('lm_pave2'), P1('lm_pave3')], seed=12)
    CC._paint_tier_ground(r, 2, [P1('lm_low0'), P1('lm_low1'), P1('lm_low2'), P1('lm_low3')], seed=13)
    CC._paint_tier_ground(r, 1, [P1('E_f0'), P1('E_f1'), P1('E_f2'), P1('E_f3')], seed=14)

    # Crisp Flagstone Road spine from East Canyon -> Toll-Fort Arch -> West Pass!
    CC._paint_tile_rect(r, 45, 26, 50, 52, [P1('lm_pave0'), P1('lm_pave1')], seed=20, under_props=True)
    CC._paint_tile_rect(r, 24, 26, 73, 28, [P1('lm_pave0'), P1('lm_pave1')], seed=21, under_props=True)
    CC._paint_tile_rect(r, 0, 15, 65, 18, [P1('lm_pave0'), P1('lm_pave1')], seed=22, under_props=True)
    CC._paint_tile_rect(r, 45, 48, 95, 51, [P1('S_f0'), P1('S_f1')], seed=23, under_props=True)

    # Paint SW Gorge Stream + Weathered Timber Footbridge (`x=19..27, y=50..52`)
    CC._paint_water_mask(r, stream_mask, auto_name='Ocean', cls_char='w')
    _paint_timber_bridge_h(r, 19, 27, 50, 52)
    CC._dress_water_glints(r, seed=892)

    # 6 Lush Alpine Wild-Encounter Grass Patches (`SH_TALL` tag=2!)
    for gi, box in enumerate([
        (55, 51, 64, 56),   # Lower SE canyon switchback meadow
        (74, 46, 84, 52),   # East gorge brush
        (12, 46, 18, 55),   # SW across-bridge wild crag meadow!
        (30, 12, 41, 16),   # Upper NW pine-ridge grass
        (49, 12, 59, 17),   # Upper central ridge grass
        (67, 12, 76, 17),   # NE cavalry overlook grass
    ]):
        _paint_grass_patch(r, *box, seed=892 + gi)

    # ---- 4. Events: Warps, Canon Pass-Guard Captain Orrin, Secret Ledger Clerk, Trainers & Items ----
    # East/SE Guarded Canyon Exit -> 868 The Rainbow Scar (`pbRgssExists?("Data/Map868.rxdata")`)
    for idx, ey in enumerate(range(47, 53)):
        E.append({
            'type': 'event',
            'name': f'To Rainbow Scar {idx + 1}',
            'at': [W - 1, ey],
            'pages': [{
                'trigger': 'touch',
                'through': True,
                'commands': CC._guarded_transfer(
                    868, 2, 15, 'right',
                    "ASHKAAR BORDER MARKER — East lies the Rainbow Scar, where eighteen colours spill down from Wyrmrest's cliffs. The Bleed veil ahead is still settling!",
                    se='Door exit',
                ),
            }],
        })

    # West/NW Pass Exit -> 880 The Pilgrim Pass (108, 49) facing left!
    for idx, ey in enumerate(range(14, 19)):
        E.append({
            'type': 'warp',
            'name': f'To Pilgrim Pass {idx + 1}',
            'at': [0, ey],
            'to': {'map': 880, 'x': 108, 'y': 49, 'dir': 'left'},
            'se': 'Door exit',
        })

    # CANON CH19 PASS-GUARD: Captain Orrin (`[ASHKAAR_OFFICER, "Orrin"]`, Lv 82-84!) standing in the Toll-Fort Arch!
    orrin_rb = (
        f'if $game_switches[{S_ORRIN_DEFEATED}]\n'
        f'  if $game_switches[{S_DOMINAR_SWAYED}]\n'
        '    pbMessage(_INTL("Captain Orrin: You\'ve paid the Dominar\'s toll in full — and the Dominar himself flew for the Festival. Walk proud onto the Pilgrim Pass!"))\n'
        '  else\n'
        '    pbMessage(_INTL("Captain Orrin: Toll paid in fire and iron. The gate is yours — climb on to Pilgrim\'s Rest."))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("Captain Orrin: Halt, wayfarer. Dominar\'s Toll spans this whole canyon for a reason."))\n'
        '  pbMessage(_INTL("Captain Orrin: The Dominar\'s toll. A battle. It\'s always a battle. It\'s a very old toll."))\n'
        '  if pbConfirmMessage(_INTL("Answer Captain Orrin\'s toll-challenge on :MOUNTAIN?"))\n'
        '    setBattleRule("field", :MOUNTAIN)\n'
        '    if TrainerBattle.start(:ASHKAAR_OFFICER, "Orrin")\n'
        f'      $game_switches[{S_ORRIN_DEFEATED}] = true\n'
        f'      if $game_switches[{S_DOMINAR_SWAYED}]\n'
        '        pbMessage(_INTL("Captain Orrin: ...Wait — that\'s Lady Sigrun\'s eighteenth Seal, and the Dominar\'s own truce writ. (He snaps a crisp salute and waves you through.) Habit."))\n'
        '      else\n'
        '        pbMessage(_INTL("Captain Orrin: Clean steel, honest fire! Take the ridge west to the Pilgrim Pass — and mind the bridge over the Leach."))\n'
        '      end\n'
        '      pbReceiveItem(:DRAGONSCALE)\n'
        '    end\n'
        '  else\n'
        '    pbMessage(_INTL("Captain Orrin: Catch your breath by the pilgrims\' fire below. My Dragons will wait."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Pass-Guard Captain Orrin',
        'at': [47, 37],
        'pages': [{
            'graphic': {'sprite': 'trainer_ASHKAAR_OFFICER', 'dir': 'down'},
            'trigger': 'action',
            'commands': [{'script': orrin_rb}],
        }],
    })

    # Secret Ledger Clerk standing beside the 300-Year Ledger Plaque!
    E.append(CC._make_npc('Toll-Keeper Archivist', (24, 31), 'NPC 14', 'down', [
        "Toll-Keeper: Three hundred years of Ashkaar taxation, all recorded in that leather ledger beside me.",
        "Toll-Keeper: Look closely at the bottom line of every year since AF 0 — one lone pilgrim has paid the exact same silver coin every single spring. Nobody has ever seen their face.",
    ]))

    # Pilgrim Campfire Field-Medic (rest beat south of the Toll-Fort!)
    E.append(_healer_npc(
        'Pilgrim Campfire Medic', (36, 54), 'NPC 11', 'up',
        "Pilgrim Medic: Long climb from the Rainbow Scar! Rest your Pokémon beside our stew-fire before facing Captain Orrin?",
        "Pilgrim Medic: Warm broth and clean bandages — your Pokémon are fully restored!",
    ))

    # Additional Lore NPCs & Ashkaar Sentries
    E.append(CC._make_npc('Elowen Pilgrim', (31, 50), 'NPC 06', 'right', [
        "Pilgrim: Ashkaar has taxed this holy road for three centuries, yet every spring thousands of us still climb to Crownhaven.",
        "Pilgrim: They call it the Dominar's Toll — we call it the first test of patience.",
    ]))
    E.append(CC._make_npc('Fort Bastion Sentry', (53, 37), 'trainer_ASHKAAR_SOLDIER_F', 'down', [
        "Ashkaar Sentry: Look up at those watchtowers! Not even a soaring Braviary crosses this valley without Captain Orrin knowing.",
    ]))
    E.append(CC._make_npc('Ridge Scout', (14, 17), 'trainer_WYRM_RIDER', 'right', [
        "Wyrm-Rider Scout: Just west of this ridge begins the Pilgrim Pass — eighteen wayside shrines, one for every Plate.",
    ]))

    # 4 PBS-Verified Route Trainers (Lv 82-84!)
    E.append(_trainer_event(
        (64, 49), 'ASHKAAR_SOLDIER', 'Garrok', 'down',
        "Soldier Garrok: Nobody reaches the Dominar's gatehouse without warming up their heels in the canyon!",
        "Soldier Garrok: Whew! You hit harder than a basalt rockslide!",
        sight=3, field='MOUNTAIN', sprite='trainer_ASHKAAR_SOLDIER_M',
    ))
    E.append(_trainer_event(
        (78, 47), 'ASHKAAR_SOLDIER', 'Senna', 'left',
        "Soldier Senna: Ashkaar's tax starts at the canyon mouth — show me your battle stance!",
        "Soldier Senna: Honest strength. Go on up the east stair!",
        sight=3, field='MOUNTAIN', sprite='trainer_ASHKAAR_SOLDIER_F',
    ))
    E.append(_trainer_event(
        (68, 17), 'ASHKAAR_EMBER_RIDER', 'Vharn', 'left',
        "Ember-Rider Vharn: My patrol guards the high cavalry spur! Think your team can weather dragon-fire at this altitude?",
        "Ember-Rider Vharn: Not bad! The high wind suits you.",
        sight=3, field='MOUNTAIN', sprite='trainer_ASHKAAR_EMBER_RIDER',
    ))
    E.append(_trainer_event(
        (36, 18), 'ASHKAAR_EMBER_RIDER', 'Ashild', 'down',
        "Ember-Rider Ashild: Cleared Orrin's gate already? Let's test whether it was luck or grit!",
        "Ember-Rider Ashild: Definitely grit. Walk safe across the Leach!",
        sight=3, field='MOUNTAIN', sprite='trainer_ASHKAAR_EMBER_RIDER',
    ))

    # Visible & Hidden Mountain Treasures
    E.append(CC._visible_item((13, 50), 'EXPERTBELT', 'Item Expert Belt'))    # Reward across SW Gorge Bridge!
    E.append(CC._visible_item((75, 16), 'DRAGONFANG', 'Item Dragon Fang'))    # NE Cavalry Spur treasure!
    E.append(CC._visible_item((82, 36), 'MAXREVIVE', 'Item Max Revive'))      # East Fortress Bastion nook!
    E.append(CC._hidden_item((15, 29), 'ELEMENTALSEED', 'Hidden Elemental Seed'))
    E.append(CC._hidden_item((60, 55), 'STARPIECE', 'Hidden Star Piece'))

    # ---- 5. Rubric Dressing (ZERO outdoor cast-shadow strips!) & Strict Verification ----
    keep_892 = [tuple(e['at']) for e in E] + [(92, 48), (3, 15), (47, 36), (48, 36), (47, 27), (26, 20), (63, 20)]
    _dress_mountain_rubric(r, seed=892, hidden_pts=[(15, 29), (60, 55)], exclude_pts=keep_892, max_ht=5)

    Lr = RC.resolve(m.L, TID_CITY).astype(np.int32)
    CC._fix_autotiles_single_layer(Lr)
    CC._seal_cells(Lr, TID_CITY, sign_bases + r.seal_doors)
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E], 'Map 892 Dominars Toll')

    CC._verify_map_strict(
        Lr, TID_CITY, E, start=(92, 48), label="892 Dominar's Toll (96x62 Mountain Canyon)",
        check_rubric=True, outdoor=True,
        must_be_clear=[(92, 48), (3, 15), (47, 31), (48, 31), (48, 34), (24, 51), (13, 51)],
        signpost_bases=sign_bases,
    )

    spec = {
        'id': 892,
        'name': "Dominar's Toll",
        'bgm': 'Route 3',
        'field': 'MOUNTAIN',
        'map_audio': {'bgm': 'Route - Ashkaar', 'bgs': ''},
        'tone': [10, 2, -6, 0],   # Sun-baked Ashkaar red-ochre mountain canyon glow
        'metadata': {
            'Name': "Dominar's Toll",
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': True,
            'MapPosition': POS_892,
            'BattleBack': 'mountain',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_CITY,
        'events': E,
    }
    CC._write_spec(892, Lr, spec, '892_dominars_toll.yaml',
                   "# GENERATED by mapgen/layouts/pilgrim_approach.py (Act V Batch 5D): 892 Dominar's Toll (96x62, TS 55, :MOUNTAIN).\n")
    return Lr


# =================================================================================================
# 2. MAP 880 — THE PILGRIM PASS (112x66, TS 55 PF Rejuv City, :MOUNTAIN, ZERO outdoor shadows!)
#    Eighteen Wayside Shrines (`pf_shrine`, 1 per Plate) + South Stone Bridge over Sulfur Reach/Leach
#    + Pilgrim Campfires & Pavilions + Hidden Unfinished 19th Shrine + Walkable (15, 2) Fallback!
# =================================================================================================
SHRINES_18 = [
    (1,  'Flame Plate',   'Fire',     "One for the Hearth that never went dark — Ashkaar's fire remembers every promise.", False),
    (2,  'Splash Plate',  'Water',    "Two for the Tide that brings ships home — Isenmar's sea forgives no anchor left loose.", True),
    (3,  'Zap Plate',     'Electric', "Three for the Spark along Zenith's wire — light moves faster than any rumor.", False),
    (4,  'Meadow Plate',  'Grass',    "Four for the Hedgerow and orchard blossom — Elowen's roots outlast every crown.", False),
    (5,  'Icicle Plate',  'Ice',      "Five for the Rime on the northern fjord — even winter opens when the song is right.", True),
    (6,  'Fist Plate',    'Fighting', "Six for the Stance that refuses to kneel — Nadir's hands hold up the whole plateau.", False),
    (7,  'Toxic Plate',   'Poison',   "Seven for the Fen that turns rot to bloom — Gravenmoor drinks bitter and grows tall.", False),
    (8,  'Earth Plate',   'Ground',   "Eight for the Dust beneath Ossaria's dunes — sand buries kings and keeps their bones.", True),
    (9,  'Sky Plate',     'Flying',   "Nine for the Wind above Skyreach's masts — no wall on earth can tax a wing.", False),
    (10, 'Mind Plate',    'Psychic',  "Ten for the Lens of Lucent's glass — look twice before you swear what you saw.", False),
    (11, 'Insect Plate',  'Bug',      "Eleven for the Thread on Verdance's loom — small stitches hold the widest canopy.", True),
    (12, 'Stone Plate',   'Rock',     "Twelve for the Cairn at Cragholm's quarry — stone keeps score long after ink fades.", False),
    (13, 'Spooky Plate',  'Ghost',    "Thirteen for the Lantern in Antumbra's fog — every shadow walks beside a light.", False),
    (14, 'Draco Plate',   'Dragon',   "Fourteen for the Oath on Wyrmscar's flame — say true or say nothing at all.", True),
    (15, 'Dread Plate',   'Dark',     "Fifteen for the Quiet under Underveil's stone — mercy walks even where sun cannot.", False),
    (16, 'Iron Plate',    'Steel',    "Sixteen for the Gear in Cogsworth's vault — strong iron bends before it breaks.", False),
    (17, 'Pixie Plate',   'Fairy',    "Seventeen for the Bell in Gloaming's mist — old bargains remember every word.", True),
    (18, 'Crown Plate',   'All',      "Eighteen for the Ring above the clouds... and one that no one counted.", False),
]


def _shrine_event(num, pname, ptype, verse, has_toll, at):
    sw = S_SHRINE_BASE + (num - 1)
    # Count total lit shrines dynamically across S680..S697 and mirror into V630!
    recount_rb = (
        f'cnt = (0...18).count {{ |i| $game_switches[{S_SHRINE_BASE} + i] }}\n'
        f'$game_variables[{V_SHRINES_LIT}] = cnt\n'
    )
    light_rb = (
        f'$game_switches[{sw}] = true\n'
        'pbSEPlay("Anim/HealBell", 80, 110)\n'
        f'{recount_rb}'
        f'pbMessage(_INTL("You kindle Shrine #{num} ({pname} / {ptype}).\\n\\"{{1}}\\"", {verse!r}))\n'
        'if cnt >= 18\n'
        '  pbMessage(_INTL("All eighteen wayside shrines along the Pilgrim Pass are alight! Report to the Shrine-Keeper in Pilgrim\'s Rest (890)!"))\n'
        'else\n'
        '  pbMessage(_INTL("Wayside Shrines lit: {1} / 18.", cnt))\n'
        'end\n'
    )
    if has_toll:
        sc = (
            f'if $game_switches[{sw}]\n'
            f'  pbMessage(_INTL("SHRINE #{num} — {pname.upper()} ({ptype}). Its pilgrim taper burns steadily.\\n\\"{{1}}\\"", {verse!r}))\n'
            'else\n'
            f'  pbMessage(_INTL("SHRINE #{num} — {pname.upper()} ({ptype}). An Ashkaar wax-seal ribbon hangs across the candle tray."))\n'
            '  pbMessage(_INTL("Ashkaar Toll-Collector: Shrine toll! 500 Pokédollars, a battle, or show your Crownhaven Pilgrim\'s Peace!"))\n'
            '  ch = pbMessage(_INTL("How will you pass the shrine toll?"), [\n'
            '    _INTL("Pay 500 Pokédollars"),\n'
            '    _INTL("Invoke Pilgrim\'s Peace / Seals"),\n'
            '    _INTL("Challenge the Collector"),\n'
            '    _INTL("Leave for now")\n'
            '  ], 4)\n'
            '  if ch == 0\n'
            '    if $player && $player.money >= 500\n'
            '      $player.money -= 500\n'
            '      pbMessage(_INTL("Collector: Honest coin! Light your candle, pilgrim."))\n'
            f'      {light_rb}'
            '    else\n'
            '      pbMessage(_INTL("Collector: Short on silver? Then talk or battle — I\'m flexible."))\n'
            '    end\n'
            '  elsif ch == 1\n'
            f'    badges = (defined?(Prismfall) && Prismfall.respond_to?(:badge_count)) ? Prismfall.badge_count : 0\n'
            f'    if $game_switches[{S_DOMINAR_SWAYED}] || badges >= 18\n'
            '      pbMessage(_INTL("Collector: Eighteen Warden Seals — and the Peace of Plates! Forgive me, Champion — light it free of charge!"))\n'
            f'      {light_rb}'
            '    else\n'
            '      pbMessage(_INTL("Collector: Fair words! A pilgrim who knows the Peace of Plates shouldn\'t pay twice. Go ahead and kindle it."))\n'
            f'      {light_rb}'
            '    end\n'
            '  elsif ch == 2\n'
            '    setBattleRule("field", :MOUNTAIN)\n'
            f'    if TrainerBattle.start(:{"ASHKAAR_SOLDIER_M" if num % 2 == 0 else "ASHKAAR_SOLDIER_F"}, "Soldier", 1)\n'
            '      pbMessage(_INTL("Collector: Fair fight! Take the candle-tray with Ashkaar\'s respect!"))\n'
            f'      {light_rb}'
            '    end\n'
            '  end\n'
            'end'
        )
    else:
        sc = (
            f'if $game_switches[{sw}]\n'
            f'  pbMessage(_INTL("SHRINE #{num} — {pname.upper()} ({ptype}). Its pilgrim taper burns steadily.\\n\\"{{1}}\\"", {verse!r}))\n'
            'else\n'
            f'  {light_rb}'
            'end'
        )
    return {
        'type': 'event',
        'name': f'Wayside Shrine {num:02d} ({pname})',
        'at': list(at),
        'pages': [{'trigger': 'action', 'commands': [{'script': sc}]}],
    }


def build_880():
    W, H = 112, 66
    r, m = _new_mountain_map(880, W, H, kit_map={
        1: 'shs5_pa', 2: 'shs5_pa', 3: 'lmw5_pa', 4: 'rw5_pa', 'default': 'shs5_pa'
    })

    # ---- 1. Sculpt 3-Tier Winding Mountain Pass, Sulfur Reach River & Walkable (15, 2) Overlook ----
    m.ht[:, :] = 4  # Outer mountain rim crags

    # Tier 3 — Upper West Pilgrim Way, High Sanctuary Overlook & Hidden 19th Shrine Spur (ht=3)
    # CRITICAL: Keep (15, 2) cleanly on walkable Tier 3 flagstone (y=0..25 open at x=10..32 -> NO north cliff over y=2!)
    m.ht[0:28, 10:34] = 3      # High Northern Sanctuary Overlook containing walkable (15, 2) & Unfinished 19th Shrine!
    m.ht[10:28, 0:44] = 3      # Upper West Road exiting to 890 Pilgrim's Rest (cliff y=9..13, walkable y=14..26!)

    # Tier 2 — Mid Mountain Switchback Terraces & Pilgrim Pavilions (ht=2, x=24..86, y=28..45)
    # Walkable starts at y=33 after 5-row cliff drop from Tier 3 (y=27..31)!
    m.ht[28:46, 20:86] = 2
    m.ht[18:28, 44:78] = 2     # Mid-North Shrine Ridge Terrace (walkable y=23..27!)

    # Tier 1 — Lower East Gorge, Sulfur Reach / River Leach & South Stone Bridge (ht=1, y=46..62)
    # Walkable starts at y=50 after 5-row cliff drop from Tier 2 (y=45..49)!
    m.ht[46:63, 18:112] = 1
    m.ht[42:56, 102:112] = 1   # East Approach from 892 Dominar's Toll (cliff y=41..45, walkable y=46..55!)

    # Grand 5-Row Mountain Staircases Connecting All 3 Tiers!
    # Tier 1 -> Tier 2:
    m.stairs(46, 45, w=6, n=5, c='u')   # Central Leach-Side Ascent Stair (x=46..51, y=45..49)
    m.stairs(78, 45, w=4, n=5, c='u')   # East Bridgehead Upper Shortcut Stair (x=78..81, y=45..49)
    # Tier 2 -> Tier 3:
    m.stairs(28, 27, w=6, n=5, c='u')   # West Pilgrim Way Grand Stair (x=28..33, y=27..31)
    # Tier 2 Mid-North Ridge -> Tier 3 Overlook (east-west step on same level / stairs):
    m.stairs(16, 27, w=4, n=5, c='u')   # Far-West Sanctuary Return Stair (x=16..19, y=27..31)

    m.plan_cliffs(rows=5)

    # The Sulfur Reach / River Leach cutting North-South through Tier 1 (x=66..73, y=50..65)
    # Fed by a dramatic 4x5 `fw_fall` waterfall cascading down the Tier 2 cliff face at (68, 45)!
    river_mask = np.zeros((H, W), dtype=bool)
    river_mask[50:66, 66:74] = True
    # Slight organic bend near the southern gorge
    river_mask[59:66, 64:75] = True

    E = []
    sign_bases = []
    shrine_bases = []

    # ---- 2. Place ALL EIGHTEEN WAYSIDE SHRINES (`pf_shrine` 2x3) Winding Up the Pass! ----
    # Each shrine at (sx, sy) occupies (sx..sx+1, sy..sy+2); solid interactive base at (sx, sy+2)!
    shrine_coords = [
        # Lower Tier 1 East Approach & River Leach Bridge (Shrines 1..6)
        (100, 48),  # #1 Flame Plate (East Entry from Ashkaar)
        (91, 53),   # #2 Splash Plate (TOLL)
        (82, 51),   # #3 Zap Plate (East Bridgehead)
        (61, 51),   # #4 Meadow Plate (West Bridgehead overlooking the Leach!)
        (52, 56),   # #5 Icicle Plate (TOLL, South Meadow)
        (37, 52),   # #6 Fist Plate (SW Camp)
        # Mid Tier 2 Switchbacks, Pilgrim Pavilions & Mid-North Ridge (Shrines 7..12)
        (74, 34),   # #7 Toxic Plate (East Pavilion Terrace)
        (64, 36),   # #8 Earth Plate (TOLL)
        (54, 34),   # #9 Sky Plate (Central Campfire Plaza)
        (40, 36),   # #10 Mind Plate (West Mid Terrace)
        (52, 23),   # #11 Insect Plate (TOLL, Mid-North Shrine Ridge)
        (68, 23),   # #12 Stone Plate (East Shrine Ridge)
        # Upper Tier 3 High Pilgrim Way & Sanctuary Overlook (Shrines 13..18)
        (36, 17),   # #13 Spooky Plate
        (28, 17),   # #14 Draco Plate (TOLL)
        (22, 13),   # #15 Dread Plate
        (14, 18),   # #16 Iron Plate
        (10, 12),   # #17 Pixie Plate (TOLL, near West Exit)
        (6, 18),    # #18 Crown Plate ("...and one that no one counted" right before Pilgrim's Rest!)
    ]
    for (num, pname, ptype, verse, has_toll), (sx, sy) in zip(SHRINES_18, shrine_coords):
        CC._place_prop(r, 'pf_shrine', sx, sy, solid=True)
        E.append(_shrine_event(num, pname, ptype, verse, has_toll, (sx, sy + 2)))
        shrine_bases.append((sx, sy + 2))
        if has_toll:
            # Place an Ashkaar Toll-Collector standing cleanly beside the shrine!
            cx = sx + 2 if sx + 2 < W - 2 else sx - 1
            cy = sy + 2
            E.append(CC._make_npc(
                f'Shrine {num} Toll Collector', (cx, cy),
                'trainer_ASHKAAR_SOLDIER_M' if num % 2 == 0 else 'trainer_ASHKAAR_SOLDIER_F',
                'down',
                [f"Toll-Collector: Interact with Shrine #{num} ({pname}) beside me to settle the Ashkaar shrine toll — coin, words, or battle!"],
            ))

    # ---- 3. THE HIDDEN UNFINISHED 19TH SHRINE (Northern Rocky Overlook near walkable (15, 2)!) ----
    # Tucked at (24, 4), framed by fallen marble column `nr_colfall`, pale pedestal `mn_plinth`, and blossom tree!
    CC._place_prop(r, 'pf_shrine', 24, 4, solid=True)
    CC._place_prop(r, 'nr_colfall', 27, 6, solid=True)
    CC._place_prop(r, 'nt_blossom', 20, 3, solid=True)
    shrine_bases.append((24, 6))
    E.append({
        'type': 'event',
        'name': 'Unfinished 19th Shrine',
        'at': [24, 6],
        'pages': [{
            'trigger': 'action',
            'commands': [{
                'script': (
                    'pbSEPlay("Ring Glass Harmonic", 75, 90)\n'
                    'pbMessage(_INTL("THE NINETEENTH SHRINE (UNFINISHED) — Half-carved from raw white Crownstone, hidden above the clouds."))\n'
                    'pbMessage(_INTL("No Plate recess was ever cut into its stone. Only chisel-marks stop mid-word: \\"FOR THE ONE WHO COUNTS WITHOUT A CROWN...\\""))\n'
                )
            }],
        }],
    })

    # ---- 4. Pilgrim Campfires, Pavilions (`wr_tent_*`), Bridgehead Braziers & Waterfall ----
    # Cascades over the Leach river cliff!
    CC._place_prop(r, 'fw_fall', 68, 45, solid=True)
    # Stone Bridgeheads (bridge spans x=65..74, y=52..57!)
    for bx, by in ((64, 51), (64, 57), (75, 51), (75, 57)):
        CC._place_prop(r, 'fw_brazier', bx, by, solid=True)

    # Pilgrim Pavilions & Wayfarer Tents across all 3 tiers (`wr_tent_b`, `wr_tent_w`, `wr_tent_r`)
    for nm, tx, ty in (
        ('wr_tent_w', 30, 51), ('wr_tent_b', 24, 53),            # SW Pilgrim River Camp
        ('wr_tent_w', 46, 33), ('wr_tent_b', 57, 33), ('wr_tent_r', 78, 33),  # Mid Pass Pavilion Camp!
        ('wr_tent_w', 35, 22), ('wr_tent_b', 17, 11),            # Upper Overlook Pilgrim Tents
    ):
        CC._place_prop(r, nm, tx, ty, solid=True)

    # Warm Pilgrim Campfires (`sh_campfire` 5x2) & Log Benches!
    CC._place_prop(r, 'sh_campfire', 28, 56, solid=True)
    CC._place_prop(r, 'sh_campfire', 50, 38, solid=True)
    for bx, by in ((25, 56), (34, 56), (47, 38), (56, 38), (15, 7)):
        CC._place_prop(r, 'pf_logbench', bx, by, solid=True)

    # Alpine Trees, Blossoms & Lanterns lining the Pass (clear of (15, 2)!)
    for nm, px, py in (
        ('nt_pine_a', 95, 57), ('nt_conifer', 86, 57), ('nt_blossom', 60, 56),
        ('nt_pine_b', 20, 56), ('nt_pine_a', 23, 36), ('nt_conifer', 82, 39),
        ('nt_blossom', 45, 22), ('nt_pine_b', 73, 22), ('nt_pine_a', 29, 7),
        ('pf_lantern', 12, 16), ('pf_lantern', 33, 24), ('pf_lantern', 49, 43), ('pf_lantern', 77, 43),
    ):
        CC._place_prop(r, nm, px, py, solid=True)

    # Solid Wayfinding Signposts
    CC._place_signpost(
        r, E, sign_bases, 'Pilgrim Pass East Sign', 104, 51,
        "THE PILGRIM PASS — Eighteen Wayside Shrines, One for Every Plate.\n"
        "West: South Bridge over the Leach & Pilgrim's Rest (890)  |  East: Dominar's Toll (892).",
    )
    CC._place_signpost(
        r, E, sign_bases, 'Leach Bridge Plaque', 76, 54,
        "THE SOUTH BRIDGE OVER THE SULFUR REACH (THE LEACH) — Built by pilgrims of seven kingdoms in AF 42.",
    )
    CC._place_signpost(
        r, E, sign_bases, 'Pilgrim Pass West Sign', 5, 13,
        "WEST: PILGRIM'S REST (890) — Last hearth before Sovereign's Ascent and the Crownwall Gate.",
    )
    CC._place_signpost(
        r, E, sign_bases, 'High Overlook Cairn', 13, 4,
        "HIGH SANCTUARY OVERLOOK — Far to the north, Crownhaven's white walls rise above the cloud-sea.",
    )

    open_880 = [(0, y) for y in range(13, 20)] + [(W - 1, y) for y in range(46, 53)] + [(15, 2)]
    _seal_perimeter_rock(r, open_880)

    # ---- 5. Paint Value-Separated Mountain Tiers, Leach River, Stone Bridge & 8 Wild Grass Meadows ----
    m.paint()
    CC._paint_tier_ground(r, 4, [P1('T_f0'), P1('T_f1'), P1('T_f2'), P1('T_f3')], seed=31)
    CC._paint_tier_ground(r, 3, [P1('lm_plaza0'), P1('lm_pave0'), P1('lm_pave1'), P1('lm_pave2')], seed=32)
    CC._paint_tier_ground(r, 2, [P1('lm_low0'), P1('lm_low1'), P1('lm_low2'), P1('lm_low3')], seed=33)
    CC._paint_tier_ground(r, 1, [P1('S_f0'), P1('S_f1'), P1('S_f2'), P1('S_f3')], seed=34)

    # Continuous Flagstone Pilgrim Highway across all 3 tiers + clean walkway to (15, 2)!
    CC._paint_tile_rect(r, 74, 52, 111, 55, [P1('lm_pave0'), P1('lm_pave1')], seed=41, under_props=True)
    CC._paint_tile_rect(r, 38, 52, 65, 55, [P1('lm_pave0'), P1('lm_pave1')], seed=42, under_props=True)
    CC._paint_tile_rect(r, 28, 38, 82, 41, [P1('lm_pave0'), P1('lm_pave1')], seed=43, under_props=True)
    CC._paint_tile_rect(r, 0, 15, 38, 18, [P1('lm_plaza0'), P1('lm_plaza1')], seed=44, under_props=True)
    CC._paint_tile_rect(r, 13, 1, 22, 15, [P1('lm_plaza0'), P1('lm_pave0')], seed=45, under_props=True)

    # Paint Sulfur Reach / River Leach + Grand South Stone Bridge (`x=65..74, y=52..56`)!
    CC._paint_water_mask(r, river_mask, auto_name='Ocean', cls_char='w')
    # Ensure waterfall splash row (68..71, 49) meets crisp blue river water with zero grassy edge!
    w0 = K.V('Ocean', 'rejuvenation')
    for wx in range(68, 72):
        m.L[0, 49, wx] = w0
        m.L[0, 50, wx] = w0
    _paint_stone_bridge_h(r, 65, 74, 52, 56)
    CC._dress_water_glints(r, seed=880)

    # 8 Lush Alpine Wild-Encounter Meadows (`SH_TALL` tag=2 -> triggers live [880] PBS encounter table!)
    for gi, box in enumerate([
        (96, 54, 105, 60),   # SE East Entry alpine grass
        (78, 57, 88, 61),    # East bank of the Leach
        (43, 56, 50, 61),    # West bank alpine meadow
        (24, 41, 35, 44),    # Mid-west switchback brush
        (61, 41, 72, 44),    # Mid-east overlook grass
        (56, 24, 65, 27),    # Mid-North Shrine Ridge grass
        (22, 20, 27, 25),    # Upper south meadow
        (11, 6, 14, 10),     # High sanctuary overlook grass (clear of (15, 2)!)
    ]):
        _paint_grass_patch(r, *box, seed=880 + gi)

    # ---- 6. Events: Bidirectional Warps, Camp Healer, Pilgrim Crowds, PBS Trainers & Items ----
    # East Exit -> 892 Dominar's Toll (3, 15) facing right
    for idx, ey in enumerate(range(47, 52)):
        E.append({
            'type': 'warp',
            'name': f'To Dominars Toll {idx + 1}',
            'at': [W - 1, ey],
            'to': {'map': 892, 'x': 3, 'y': 15, 'dir': 'right'},
            'se': 'Door exit',
        })

    # West Exit -> 890 Pilgrim's Rest (45, 21) facing left
    for idx, ey in enumerate(range(14, 19)):
        E.append({
            'type': 'warp',
            'name': f'To Pilgrims Rest {idx + 1}',
            'at': [0, ey],
            'to': {'map': 890, 'x': 45, 'y': 21, 'dir': 'left'},
            'se': 'Door exit',
        })

    # Pilgrim Campfire Healer (Mid Pass Pavilion Camp!)
    E.append(_healer_npc(
        'Pilgrim Campfire Keeper', (52, 40), 'NPC 18', 'down',
        "Campfire Keeper: Eighteen shrines make a long climb! Share a cup of warm ginger tea and rest your Pokémon?",
        "Campfire Keeper: Good as new! Only a few more shrines before Pilgrim's Rest.",
    ))

    # Pilgrim Lore NPCs along the Pass
    E.append(CC._make_npc('Bridge Pilgrim', (70, 54), 'NPC 08', 'up', [
        "Pilgrim: Hear the Sulfur Reach roaring under the stone arches? Down in Elowen they call this river the Leach.",
        "Pilgrim: Every time I cross it I feel like I'm leaving the old world behind and climbing straight into the Festival.",
    ]))
    E.append(CC._make_npc('Ribbon Peddler', (48, 36), 'NPC 12', 'down', [
        "Souvenir Peddler: Eighteen-colour Festival ribbons! Freshly woven in Verdance, blessed at every shrine!",
        "Souvenir Peddler: Save your coin for the main bazaar in Pilgrim's Rest just up the ridge — my sister runs the big stall there!",
    ]))
    E.append(CC._make_npc('Overlook Scholar', (17, 5), 'NPC 15', 'right', [
        "Scholar: Strange, isn't it? Every textbook says there are eighteen wayside shrines on the Pilgrim Pass — one per Plate.",
        "Scholar: Yet up here on this northern crag, someone started carving a nineteenth stone and walked away halfway through.",
    ]))
    E.append(CC._make_npc('River-Camp Pilgrim', (31, 58), 'NPC 04', 'up', [
        "Pilgrim: Ashkaar charges a toll at six of the eighteen shrines, though if you bear all eighteen Seals they step right aside!",
    ]))

    # 3 PBS-Verified High-Level Trainers (Lv 83-89!)
    E.append(_trainer_event(
        (42, 54), 'LANTERN_ACOLYTE', 'Osric', 'up',
        "Pilgrim Acolyte Osric: Every pilgrim carries a prayer and a team forged on eighteen roads! Let ours meet beside the Leach!",
        "Pilgrim Acolyte Osric: What a brilliant light! Crownhaven will remember your steps.",
        sight=3, field='MOUNTAIN', sprite='trainer_HIKER',
    ))
    E.append(_trainer_event(
        (60, 39), 'ASHKAAR_EMBER_RIDER', 'Kessa', 'left',
        "Ember-Rider Kessa: The mid-pass switchbacks belong to the mountain winds — let's see if your team keeps its footing!",
        "Ember-Rider Kessa: Steady as Crownstone! Climb on toward Pilgrim's Rest.",
        sight=3, field='MOUNTAIN', sprite='trainer_ASHKAAR_EMBER_RIDER',
    ))
    E.append(_trainer_event(
        (25, 16), 'WELL_KEEPER', 'Nasim', 'down',
        "Ace Pilgrim Nasim: Almost at Pilgrim's Rest! One final mountain bout before the Crownwall's shadow!",
        "Ace Pilgrim Nasim: Unstoppable! You're ready for Sovereign's Ascent.",
        sight=3, field='MOUNTAIN', sprite='trainer_COOLTRAINER_M',
    ))

    # Collectibles (Visible & Hidden)
    E.append(CC._visible_item((27, 4), 'MAGICALSEED', 'Item Magical Seed'))   # Beside Hidden Unfinished 19th Shrine!
    E.append(CC._visible_item((72, 24), 'CHOICESCARF', 'Item Choice Scarf'))  # East Mid-North Shrine Ridge!
    E.append(CC._visible_item((22, 58), 'FULLRESTORE', 'Item Full Restore'))  # SW River Camp treasure!
    E.append(CC._visible_item((92, 59), 'MAXELIXIR', 'Item Max Elixir'))      # SE Alpine meadow!
    E.append(CC._hidden_item((18, 3), 'ABILITYPATCH', 'Hidden Ability Patch'))
    E.append(CC._hidden_item((63, 59), 'COMETSHARD', 'Hidden Comet Shard'))

    # ---- 7. Rubric Dressing (ZERO outdoor cast-shadow strips!) & Strict Verification ----
    keep_880 = [tuple(e['at']) for e in E] + [
        (15, 2), (15, 3), (15, 4), (108, 49), (3, 16), (70, 53), (48, 44), (30, 26),
    ]
    _dress_mountain_rubric(r, seed=880, hidden_pts=[(18, 3), (63, 59)], exclude_pts=keep_880, max_ht=5)

    # Guarantee (15, 2) is spotless walkable flagstone (zero L1/L2 clutter, 100% clear fallback!)
    m.L[0, 2, 15] = P1('lm_plaza0')
    m.L[1, 2, 15] = 0
    m.L[2, 2, 15] = 0

    Lr = RC.resolve(m.L, TID_CITY).astype(np.int32)
    CC._fix_autotiles_single_layer(Lr)
    CC._seal_cells(Lr, TID_CITY, sign_bases + shrine_bases + r.seal_doors)
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E] + [(15, 2)], 'Map 880 The Pilgrim Pass')

    CC._verify_map_strict(
        Lr, TID_CITY, E, start=(108, 49), label='880 The Pilgrim Pass (112x66, 18+1 Shrines)',
        check_rubric=True, outdoor=True,
        must_be_clear=[(15, 2), (108, 49), (3, 16), (69, 54), (48, 44), (30, 26), (24, 7)],
        signpost_bases=sign_bases,
    )

    spec = {
        'id': 880,
        'name': 'The Pilgrim Pass',
        'bgm': 'Ingido Plateau',
        'field': 'MOUNTAIN',
        'map_audio': {'bgm': 'Town - Crownhaven', 'bgs': ''},
        'tone': [4, 2, -4, 0],   # Crisp high-altitude golden alpine sunlight
        'metadata': {
            'Name': 'The Pilgrim Pass',
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': True,
            'MapPosition': POS_880,
            'BattleBack': 'mountain',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_CITY,
        'events': E,
    }
    CC._write_spec(880, Lr, spec, '880_the_pilgrim_pass.yaml',
                   '# GENERATED by mapgen/layouts/pilgrim_approach.py (Act V Batch 5D): 880 The Pilgrim Pass (112x66, TS 55, :MOUNTAIN, 18+1 Shrines).\n')
    return Lr


# =================================================================================================
# 3. MAP 890 — PILGRIM'S REST (48x40, TS 55 PF Rejuv City, :MOUNTAIN, ZERO outdoor shadows!)
#    3-Tier Stone Terraces + 5-Row Grand Staircases + Alpine Chalets + Bazaar Stalls +
#    Eighteen Shrines Quest Giver + Edda Hangout + Flush North Cave Gate -> 884!
# =================================================================================================
def build_890():
    W, H = 48, 40
    r, m = _new_mountain_map(890, W, H, kit_map={
        1: 'rw5_pa', 2: 'lmw5_pa', 3: 'lmw5_pa', 4: 'rw5_pa', 'default': 'lmw5_pa'
    })

    # ---- 1. Sculpt 3-Tier Mountain Pilgrim Town Below the Crownwall Gate ----
    m.ht[:, :] = 4  # Towering Crownwall & caldera cliffs

    # Tier 3 — North Crownwall Sovereign's Ascent Gate Terrace (ht=3, x=8..40, y=3..12)
    # 4->3 cliff face runs y=2..6, walkable terrace runs y=7..12!
    m.ht[3:13, 8:40] = 3

    # Tier 2 — Mid Alpine Chalet & Sanctuary Plaza (ht=2, x=4..44, y=13..26; East approach x=44..48, y=15..26)
    # 3->2 cliff face runs y=12..16, walkable terrace runs y=17..25 (2-row wide promenade at y=24..25)!
    m.ht[13:27, 4:44] = 2
    m.ht[15:27, 44:48] = 2   # East Entry Avenue from 880 The Pilgrim Pass (cliff y=14..18, walkable y=19..25!)

    # Tier 1 — Lower Festival Ticket & Relic Bazaar Terrace (ht=1, x=4..44, y=27..39)
    # 2->1 cliff face runs y=26..30, walkable bazaar runs y=31..38!
    m.ht[27:39, 4:44] = 1

    # Grand 5-Row Stone Staircases Linking All 3 Town Terraces!
    m.stairs(21, 12, w=6, n=5, c='u')   # Central Crown-Gate Grand Staircase (Tier 2 <-> Tier 3, y=12..16)
    m.stairs(11, 26, w=5, n=5, c='u')   # West Bazaar Grand Staircase (Tier 1 <-> Tier 2, y=26..30)
    m.stairs(31, 26, w=5, n=5, c='u')   # East Bazaar Grand Staircase (Tier 1 <-> Tier 2, y=26..30)

    m.plan_cliffs(rows=5)

    E = []
    sign_bases = []

    # ---- 2. Tier 3: Crownwall Cave Gate -> 884 Sovereign's Ascent 1F ----
    # Flush-embedded `pf_minemouth` (3x3 at (23, 4) inside cliff face y=2..6 -> arch (24, 5), base (24, 6) -> walks onto y=7!)
    _embed_minemouth(r, 23, 4)
    CC._place_prop(r, 'gt_tower', 19, 3, solid=True)
    CC._place_prop(r, 'gt_tower', 27, 3, solid=True)
    for bx, by in ((22, 7), (26, 7), (15, 8), (33, 8)):
        CC._place_prop(r, 'fw_brazier', bx, by, solid=True)
    CC._place_prop(r, 'lm_bannerlamp_w', 18, 9, solid=True)
    CC._place_prop(r, 'lm_bannerlamp', 30, 9, solid=True)
    CC._place_prop(r, 'pf_shrine', 11, 7, solid=True)   # Crown-Gate Wayside Prayer Shrine!
    CC._place_prop(r, 'pf_shrine', 35, 7, solid=True)   # East Pilgrim Shrine!

    # ---- 3. Tier 2: Alpine Chalets (`ch_chalet_pc`, `ch_chalet_a`, `ch_chalet_shop`), Fountain & Hearth ----
    # West: Pilgrim's Rest Pokémon Center (`ch_chalet_pc` 10x8 at (6, 16) -> door at (9, 23), HealSpot (9, 24)!)
    ev_pc, pc_door = CC._place_bldg(r, 'ch_chalet_pc', 6, 16, door_link='T890_PC', door_name='Pilgrims Rest PC Door')
    assert pc_door == (9, 23), f'Unexpected ch_chalet_pc door: {pc_door}'
    E.append(ev_pc)

    # Center: Great Pilgrims' Hostel (`ch_chalet_a` 7x8 at (19, 16) -> door (22, 23)!)
    ev_hostel, _ = CC._place_bldg(
        r, 'ch_chalet_a', 19, 16,
        door_name='Great Pilgrims Hostel',
        plaque="THE GREAT PILGRIMS' HOSTEL — 'Every kingdom sleeps under one timber roof before the Ascent.'\n"
               "Inside, bunks are stacked three high with pilgrims from Elowen, Isenmar, Ossaria, and Zenith trading stories.",
    )
    if ev_hostel:
        E.append(ev_hostel)

    # East: Pilgrim Provisions & Relic Chalet (`ch_chalet_shop` 9x8 at (31, 16) -> door (33, 23)!)
    ev_shop, _ = CC._place_bldg(
        r, 'ch_chalet_shop', 31, 16,
        door_name='Relic Chalet Door',
        plaque="CROWN-GATE RELIC & PROVISIONS CHALET — All stock is set out in the open-air Festival Bazaar directly down the grand stairs!",
    )
    if ev_shop:
        E.append(ev_shop)

    # Tier 2 Parapet Railings & Lanterns (rail sits along cliff brow y=26, leaving y=24..25 wide open!)
    CC._place_rail_row(r, 17, 30, 26)
    for lx, ly in ((16, 20), (28, 20), (42, 18), (42, 24)):
        CC._place_prop(r, 'pf_lantern', lx, ly, solid=True)

    # ---- 4. Tier 1: Lower Festival Ticket & Relic Market Bazaar (`pf_stall0..4`, `lm_stall_a/b`, Campfire!) ----
    # Market Stalls flanking the central alpine fountain & pilgrims' campfire!
    for nm, sx, sy in (
        ('pf_stall0', 6, 31),    # Festival Tickets & 18-Colour Ribbons Stall
        ('pf_stall2', 11, 31),   # Pilgrim Battle Provisions Stall
        ('pf_stall3', 28, 31),   # Evolutionary Stones & Relics Stall
        ('pf_stall4', 34, 31),   # Ashkaar Tax & Souvenir Booth
        ('lm_stall_a', 39, 31),  # Mountain Tea & Pastry Cart
    ):
        CC._place_prop(r, nm, sx, sy, solid=True)

    # Central Pilgrims' Communal Hearth (`sh_campfire` 5x2 at (21, 33))
    CC._place_prop(r, 'sh_campfire', 21, 33, solid=True)
    for bx, by in ((18, 34), (27, 34), (21, 36), (24, 36)):
        CC._place_prop(r, 'pf_logbench', bx, by, solid=True)
    for nm, px, py in (
        ('nt_blossom', 5, 35), ('nt_blossom', 40, 35), ('nt_tree_pink', 16, 35), ('nt_tree_pink', 30, 35),
        ('pf_planter0', 10, 36), ('pf_planter3', 36, 36),
    ):
        CC._place_prop(r, nm, px, py, solid=True)

    # Solid Signposts & Trial Board Post
    CC._place_signpost(
        r, E, sign_bases, 'Pilgrims Rest Welcome Sign', 41, 21,
        "PILGRIM'S REST — 'Last Hearth Below the Crownwall.'\n"
        "North Gate: Sovereign's Ascent (884)  |  West Chalet: Pokémon Center  |  Lower Terrace: Festival Bazaar.",
    )
    CC._place_signpost(
        r, E, sign_bases, 'Sovereigns Ascent Gate Sign', 20, 9,
        "SOVEREIGN'S ASCENT (884) — The Crownwall's One Gap. Only bearers of eighteen Warden Seals ascend to the Coronation Road.",
    )
    # Crownhaven Pilgrims' Rest Trial Board (`pf_signpost` at (17, 22) -> base (17, 23), clear of y=24..25!)
    CC._place_prop(r, 'pf_signpost', 17, 22, solid=True)
    sign_bases.append((17, 23))
    E.append({
        'type': 'event',
        'name': 'Pilgrims Rest Trial Board',
        'at': [17, 23],
        'pages': [{
            'trigger': 'action',
            'commands': [{
                'script': (
                    'if defined?(pf_trial_board)\n'
                    '  pf_trial_board(:CROWNHAVEN)\n'
                    'else\n'
                    '  pbMessage(_INTL("HALL OF PETITIONS POST — Speak to the Shrine-Keeper at the north gate regarding the Eighteen Shrines pilgrimage!"))\n'
                    'end'
                )
            }],
        }],
    })

    open_890 = [(W - 1, y) for y in range(18, 25)]
    _seal_perimeter_rock(r, open_890)

    # ---- 5. Paint Value-Separated Mountain Stone Terraces & Finalize Cave Portal ----
    m.paint()
    CC._paint_tier_ground(r, 4, [P1('T_f0'), P1('T_f1'), P1('T_f2'), P1('T_f3')], seed=51)
    CC._paint_tier_ground(r, 3, [P1('lm_plaza0'), P1('lm_plaza1')], seed=52)
    CC._paint_tier_ground(r, 2, [P1('lm_pave0'), P1('lm_pave1'), P1('lm_pave2'), P1('lm_pave3')], seed=53)
    CC._paint_tier_ground(r, 1, [P1('lm_low0'), P1('lm_low1'), P1('lm_low2'), P1('lm_low3')], seed=54)

    # Carpet & Inlay accents for the Crown Gate & Bazaar Plaza
    CC._place_inlay_rect(r, 21, 8, 27, 11)
    CC._paint_tile_rect(r, 6, 23, 47, 24, [P1('lm_plaza0'), P1('lm_plaza1')], seed=55, under_props=True)
    CC._paint_tile_rect(r, 18, 31, 29, 36, [P1('lm_pave0'), P1('lm_pave1')], seed=56, under_props=True)

    _finalize_minemouth(r, 23, 4, floor_tile=P1('lm_plaza0'))

    # ---- 6. Events: Warps, Eighteen Shrines Quest Giver, Edda Hangout, Vendors & Culture Mix NPCs ----
    # East Exit -> 880 The Pilgrim Pass (3, 16) facing right
    for idx, ey in enumerate(range(19, 24)):
        E.append({
            'type': 'warp',
            'name': f'To Pilgrim Pass {idx + 1}',
            'at': [W - 1, ey],
            'to': {'map': 880, 'x': 3, 'y': 16, 'dir': 'right'},
            'se': 'Door exit',
        })

    # North Cave Gate -> 884 Sovereign's Ascent 1F (23, 37) facing up!
    E.append({
        'type': 'warp',
        'name': 'To Sovereigns Ascent 1F',
        'at': [24, 5],
        'to': {'map': 884, 'x': 23, 'y': 37, 'dir': 'up'},
        'se': 'Door enter',
    })

    # EIGHTEEN SHRINES SIDEQUEST GIVER (`CR_EIGHTEEN_SHRINES`, plugins/Prismfall Trials/120_Quests_Catalogue.rb:424!)
    shrine_keeper_rb = (
        f'cnt = (0...18).count {{ |i| $game_switches[{S_SHRINE_BASE} + i] }}\n'
        f'$game_variables[{V_SHRINES_LIT}] = cnt\n'
        f'if $game_switches[{S_SHRINE_REWARD}]\n'
        '  pbMessage(_INTL("Shrine-Keeper: All eighteen wayside flames shine across the Pilgrim Pass tonight. Even the old stones below the Leach are warm."))\n'
        '  pbMessage(_INTL("Shrine-Keeper: Carry the five Imprint Stones cleanly through Sovereign\'s Ascent, Champion."))\n'
        'elsif cnt >= 18\n'
        '  pbSEPlay("Anim/HealBell", 90, 105)\n'
        '  pbMessage(_INTL("Shrine-Keeper: Eighteen out of eighteen! From Flame at Dominar\'s Toll all the way to the eighteenth verse that nobody sings aloud!"))\n'
        '  pbMessage(_INTL("Shrine-Keeper: By the old charter of Pilgrim\'s Rest, accept the five Imprint Stones kept by the wayside shrines!"))\n'
        '  [:FIRESTONE, :WATERSTONE, :THUNDERSTONE, :LEAFSTONE, :ICESTONE].each { |it| pbReceiveItem(it) }\n'
        f'  $game_switches[{S_SHRINE_REWARD}] = true\n'
        '  pbMessage(_INTL("Shrine-Keeper: ...Did you chance upon the unfinished nineteenth stone up on the northern crag? Keep that silence close in Crownhaven."))\n'
        'else\n'
        '  pbMessage(_INTL("Shrine-Keeper: Welcome to Pilgrim\'s Rest! I tend the pilgrimage ledger for the Eighteen Shrines along the Pilgrim Pass (880)."))\n'
        '  pbMessage(_INTL("Shrine-Keeper: Light all eighteen roadside shrines — one for every Plate — and return to me for the five Imprint Stones! (Ashkaar charges a toll at six, though words or steel work just as well.)"))\n'
        '  pbMessage(_INTL("Shrine-Keeper: You have kindled {1} of 18 wayside shrines so far.", cnt))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Eighteen Shrines Keeper',
        'at': [27, 9],
        'pages': [{
            'graphic': {'sprite': 'NPC 14', 'dir': 'down'},
            'trigger': 'action',
            'commands': [{'script': shrine_keeper_rb}],
        }],
    })

    # CANON CH19 WARDGUARD SERGEANT AT SOVEREIGN'S ASCENT GATE!
    E.append(CC._make_npc('Wardguard Sergeant', (22, 9), 'trainer_WARDGUARD', 'down', [
        "Wardguard Sergeant: Eighteen badges. You're the first in ten years to come up the stair with eighteen.",
        "Wardguard Sergeant: Mind the forty-third step inside Sovereign's Ascent — it's loose. It's been loose for three hundred years. Tradition.",
    ]))

    # CANON CH19 HANGOUT: CAPTAIN EDDA (*Last Port*) on the Lower Bazaar South Overlook!
    edda_rb = (
        f'if $game_switches[{S_EDDA_HANGOUT}]\n'
        '  pbMessage(_INTL("Captain Edda: Still got my bet riding on you for the Festival, kid. Don\'t make an old smuggler lose her good boots!"))\n'
        'else\n'
        '  pbMessage(_INTL("Captain Edda: Ha! Knew I\'d catch you before you ducked into Sovereign\'s Ascent."))\n'
        '  pbMessage(_INTL("Captain Edda: Staying for the Festival? Wouldn\'t miss it. I\'ve got a bet on — and half the docks in Saltmere think I\'m crazy."))\n'
        '  pbMessage(_INTL("Captain Edda: Here — took this off a wrecker\'s strongbox years ago. If the ascent gets rough, dust your whole crew with it."))\n'
        '  pbReceiveItem(:SACREDASH)\n'
        f'  $game_switches[{S_EDDA_HANGOUT}] = true\n'
        '  pbMessage(_INTL("Captain Edda: Last port before the clouds. See you in Crownhaven, Champion."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Captain Edda (Last Port)',
        'at': [14, 35],
        'pages': [{
            'graphic': {'sprite': 'EDDA', 'dir': 'right'},
            'trigger': 'action',
            'commands': [{'script': edda_rb}],
        }],
    })

    # 3 Live Bazaar Vendors (Festival Tickets & Provisions, Relic Stones, Ashkaar Toll-Booth!)
    E.append(_vendor_event(
        'Festival Ticket & Provisions Peddler', (7, 33), 'NPC 18', 'down',
        "Festival Peddler: Eighteen-colour ribbons, Festival entry guides, and Victory Road battle gear! Stock up before Sovereign's Ascent!",
        ['ULTRABALL', 'DUSKBALL', 'TIMERBALL', 'FULLRESTORE', 'MAXREVIVE', 'HYPERPOTION', 'FULLHEAL', 'ELEMENTALSEED', 'MAGICALSEED', 'TELLURICSEED'],
    ))
    E.append(_vendor_event(
        'Pilgrim Relic & Stone Peddler', (29, 33), 'NPC 19', 'down',
        "Relic Peddler: Genuine Imprint evolution stones and heirloom battle gear for the climb to Crownhaven!",
        ['FIRESTONE', 'WATERSTONE', 'THUNDERSTONE', 'LEAFSTONE', 'ICESTONE', 'DUSKSTONE', 'SHINYSTONE', 'DAWNSTONE', 'EXPERTBELT', 'FOCUSSASH'],
    ))
    E.append(CC._make_npc('Ashkaar Bazaar Toll-Keeper', (35, 33), 'trainer_ASHKAAR_SOLDIER_M', 'down', [
        "Ashkaar Toll-Keeper: Festival licensing receipts! Three coppers per stall, payable to the Dominar's border treasury!",
        "Ashkaar Toll-Keeper: ...Yes, I hear the pilgrims grumbling. No, I didn't write the three-hundred-year charter.",
    ]))
    E.append(CC._make_npc('Grumbling Elowen Pilgrim', (35, 35), 'NPC 05', 'up', [
        "Elowen Pilgrim: Charging stall taxes on a sacred pilgrim road! Even on Festival week Ashkaar counts every copper!",
        "Elowen Pilgrim: Still... their hot mutton skewers next door are annoyingly good.",
    ]))

    # Cosmopolitan Pilgrims of Every Kingdom + Perched Companions
    E.append(CC._make_npc('Isenmar Pilgrim', (19, 35), 'NPC 07', 'right', [
        "Isenmar Pilgrim: Came all the way from Rimeholt's docks! Sharing a campfire with Ossarians and Ashkaari feels like a miracle after this year.",
    ]))
    E.append(CC._make_npc('Ossaria Pilgrim', (26, 35), 'NPC 16', 'left', [
        "Ossaria Pilgrim: Up here the air smells like snow and pine instead of brass sand. I could sit by this fire all week.",
    ]))
    E.append(CC._make_npc('Zenith Pilgrim', (26, 24), 'NPC 13', 'down', [
        "Zenith Pilgrim: The chalet Pokémon Center west of the hostel is a lifesaver — warmest timber sanctuary on the mountain!",
    ]))
    E.append({
        'type': 'event', 'name': 'Hostel Skiddo', 'at': [20, 24],
        'pages': [{'graphic': {'sprite': 'Followers/SKIDDO', 'dir': 'down'}, 'trigger': 'action',
                   'commands': [{'se': 'Cries/SKIDDO'}, 'Skiddo bleats cheerily, carrying two bulging pilgrim saddlebags.']}],
    })

    # Items
    E.append(CC._visible_item((10, 9), 'RARECANDY', 'Item Rare Candy'))
    E.append(CC._hidden_item((37, 9), 'PPMAX', 'Hidden PP Max'))

    # ---- 7. Rubric Dressing (ZERO outdoor cast-shadow strips!) & Strict Verification ----
    keep_890 = [tuple(e['at']) for e in E] + [
        (9, 24), (9, 23), (24, 5), (24, 6), (24, 7), (45, 21), (23, 17), (13, 31), (33, 31),
    ]
    _dress_mountain_rubric(r, seed=890, hidden_pts=[(37, 9)], exclude_pts=keep_890, max_ht=5)

    Lr = RC.resolve(m.L, TID_CITY).astype(np.int32)
    CC._fix_autotiles_single_layer(Lr)
    # Guarantee HealingSpot (9, 24) & cave threshold (24, 6) are spotless
    Lr[1, 24, 9] = 0
    Lr[2, 24, 9] = 0
    Lr[1, 6, 24] = 0
    Lr[2, 6, 24] = 0

    CC._seal_cells(Lr, TID_CITY, sign_bases + r.seal_doors)
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E] + [(9, 24)], "Map 890 Pilgrim's Rest")

    CC._verify_map_strict(
        Lr, TID_CITY, E, start=(9, 24), label="890 Pilgrim's Rest (48x40 Grand Pilgrim Town)",
        check_rubric=True, outdoor=True,
        must_be_clear=[(9, 24), (24, 5), (24, 6), (24, 7), (45, 21), (13, 31), (33, 31)],
        signpost_bases=sign_bases,
    )

    spec = {
        'id': 890,
        'name': "Pilgrim's Rest",
        'bgm': 'Lerucean Town',
        'field': 'MOUNTAIN',
        'map_audio': {'bgm': 'Town - Elowen', 'bgs': ''},
        'tone': [6, 2, -4, 0],
        'metadata': {
            'Name': "Pilgrim's Rest",
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': True,
            'HealingSpot': HEAL_SPOT_890,
            'MapPosition': POS_890,
            'BattleBack': 'mountain',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_CITY,
        'events': E,
    }
    CC._write_spec(890, Lr, spec, '890_pilgrims_rest.yaml',
                   "# GENERATED by mapgen/layouts/pilgrim_approach.py (Act V Batch 5D): 890 Pilgrim's Rest (48x40, TS 55, :MOUNTAIN).\n")
    return Lr


# =================================================================================================
# 4. MAP 891 — PILGRIM'S REST POKÉMON CENTER (21x16, TS 34 — Bespoke Mountain Wayfarer Sanctuary PC!)
#    Built cleanly via verified `pckit.py` primitives (ZERO edits to `pckit.py`!) & certified via
#    `PCK.verify_grand_pc`: ZERO fake stairs, ZERO yellow waffle stickers, ZERO mini-marts, 0px void!
# =================================================================================================
def build_891():
    W, H = 21, 16
    cx = 10
    fy0, fy1 = 3, 13
    vy, ey = 14, 15
    nx, ny = 10, 4
    c_x0, c_x1 = nx - 3, nx + 3   # 7..13
    cy = ny + 1                   # 5

    anc = {
        'size': (W, H), 'cx': cx, 'floor_y': (fy0, fy1),
        'vestibule_y': vy, 'exit_y': ey, 'exit_xs': (cx - 1, cx, cx + 1),
        'arrive': (cx, vy),
        'nurse': (nx, ny), 'healing_balls': (nx - 1, ny), 'heal_pod': (nx - 2, ny - 2),
        'counter_xs': (c_x0, c_x1), 'counter_y': cy, 'nurse_stand': (nx, ny + 2),
        'pc': (14, 3), 'pc_stand': (14, 4),
        'screen': (16, 2), 'town_map': (18, 2),
        'rest_bench': ((2, 9), (3, 9)), 'board': (15, 12),
        'npc_spots': ((6, 10), (14, 10), (7, 12)),
    }

    L = np.zeros((3, H, W), dtype=np.int32)
    ts34 = R.tilesets()[TID_INT]
    cfg = PCK.THEMES['rimeholt']   # Warm alpine cedar-timber vaulted back wall!

    # Sculpted 21x16 Mountain Wayfarer Sanctuary footprint (0px void in 512x384 arrival viewport!)
    chamfers = ((1, 13, 1, 13), (19, 13, 19, 13))
    floor = PCK._build_floor_mask(W, H, cx, fy0, fy1, vy, ey, chamfers=chamfers)
    PCK._seam_vaulted_walls(L, floor, cfg)

    # Warm honey-oak mountain lodge floorboards + dark charcoal hearth apron + travertine sanctuary dais!
    PCK._put_wing_floor(L, 'oak', 1, fy0, 19, fy1, mask=floor)
    PCK._put_9slice(L, PCK.DARK_CHARCOAL_STONE, 1, fy0, 5, 6, z=0, mask=floor)      # West Wayfarer Hearth Apron
    PCK._put_9slice(L, PCK.SANDSTONE_TRAVERTINE, 7, fy0, 13, 6, z=0, mask=floor)    # Central Sanctuary Stone Dais
    PCK._put_9slice(L, PCK.SANDSTONE_TRAVERTINE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    PCK._put_9slice(L, PCK.SANDSTONE_TRAVERTINE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    # Harmonized Woven Mountain Sanctuary Runners & Nordic Hearth Rugs (ZERO yellow waffle floor stickers!)
    PCK._put_rug(L, PCK.BROWN_WOVEN_RUG, cx - 1, 8, cx + 1, ey, z=1, mask=floor)
    PCK._put_rug(L, 'nordic', 2, 8, 6, 12, z=1, mask=floor)
    PCK._put_rug(L, PCK.HOTEL_CRIMSON_RUG, 14, 7, 19, 11, z=1, mask=floor)

    # Vaulted Alpine Timber Back Wall: Matched Pilgrim Gold Banners, Mountain Windows, Pilasters & Media Wall!
    PCK._put_grid_force(L, PCK.BANNER_GOLD_L, 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.HOTEL_RED_WIN, 2, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.TAPESTRY_GOLD, 4, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_TIMBER, c_x0 - 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_TIMBER, c_x1 + 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.BANNER_GOLD_R, 17, 1, z_rows=(1, 1))
    PCK._place_wall_media(L, anc, cfg)

    # Center-North Recessed Alpine-Slate Nurse Joy Healing Sanctuary (x=7..13, y=5, verified 0x8f!)
    counter_cells = []
    shadow_casters = []
    PCK._paint_healing_sanctuary(L, ts34, anc, 'slate_recessed', counter_cells, shadow_casters,
                                 pier_kind='stone', plant_key='fern')
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 6, 5)
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 14, 5)

    # West Wing: Mountain Wayfarer's Hearth & Herbal Tea Lounge (ZERO fake stairs!)
    PCK._put_pair_prop(L, PCK.FURNACE_HEARTH, 2, 4)
    PCK._put_pair_prop(L, PCK.STOVE_KETTLE, 3, 4)
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 1, 4)
    PCK._put_pair_prop(L, PCK.COAT_STAND, 5, 4)
    rb0, rb1 = anc['rest_bench']
    PCK._fill_rug_under(L, PCK.NORDIC_RUG_4[1][1], rb0[0], rb0[1] - 1, 3, 2)
    PCK._put_sofa_solid(L, ts34, PCK.SOFA_BLK, rb0[0], rb0[1])
    PCK._put_coffee_table(L, 2, 11, rug_fill_tile=PCK.NORDIC_RUG_4[1][1], props=[(0, 0, 4541), (1, 0, 4557)])
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 1, 11)
    shadow_casters.extend([('top', 2, 5), ('top', 3, 5)] + [('top', x, rb0[1] + 1) for x in range(2, 5)])

    # East Wing: Pilgrims' Refectory Table, Chronicle Bookcase & Mountain Dispatch Board (ZERO floating mini-marts!)
    PCK._put_grid_force(L, PCK.ORE_RUBY, 17, 4, z_rows=(2, 1))
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 19, 5)
    PCK._fill_rug_under(L, PCK.HOTEL_CRIMSON_RUG[1][1], 16, 7, 3, 3)
    PCK._put_grid_force(L, PCK.TAVERN_TABLE, 16, 7, z_rows=(2, 1, 1))
    L[2, 8, 16] = 4537   # Warm mountain stew plate
    L[2, 8, 17] = 4541   # Steaming herbal mug
    L[2, 8, 18] = 4557   # Pilgrim teapot
    L[1, 8, 19] = 4077   # Timber stool
    PCK._put_grid_force(L, PCK.SHER_BOOKCASE, 17, 10, z_rows=(2, 1, 1))
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 19, 11)
    bx, by = anc['board']
    PCK._put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 4077
    L[1, vy, cx + 2] = 4077
    shadow_casters.extend([('top', x, 10) for x in (16, 17, 18)])

    # Automatic TS 34 Interior Cast Shadows (0 passability regressions!)
    avoid_shad = {anc['arrive']} | {(ex, ey) for ex in anc['exit_xs']}
    n_shadows = PCK.apply_interior_shadows(L, floor, ts34, shadow_casters=shadow_casters, avoid_pts=avoid_shad)

    # Events & Standard Poké Center Services
    board_rb = (
        'pbMessage(_INTL("PILGRIM\'S REST WAYFARER BOARD — Final Ascent Notices:"))\n'
        'pbMessage(_INTL("1. EIGHTEEN SHRINES: Light all eighteen roadside shrines on The Pilgrim Pass (880) and report to the Shrine-Keeper at the north gate."))\n'
        'pbMessage(_INTL("2. SOVEREIGN\'S ASCENT (884–886): Heavy Rock, Ground, Steel, and Dragon wild Pokémon ahead — keep Ice, Water, and Fighting moves ready!"))\n'
        'pbMessage(_INTL("3. CAUTION ON 2F: A violet Bleed shimmer has opened on the west crystal gallery leading into the AF 290 Glassfall Scar (888)."))\n'
    )
    screen_rb = (
        'pbMessage(_INTL("CROWN-GATE DISPATCH — Festival of Champions approaches! All eighteen kingdom delegations have arrived atop Crownhaven."))\n'
        'pbMessage(_INTL("FIELD ADVISORY: Sovereign\'s Ascent 1F & 2F fight on :CAVE, the Summit on :MOUNTAIN, the Glassfall Scar on :BLEED, and the Coronation Road on :GRAND_STAGE."))\n'
    )
    rest_rb = (
        'if pbConfirmMessage(_INTL("A warm wool-blanketed cedar divan beside the roaring wayfarer hearth. Rest with your Pokémon?"))\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Pine-smoke and hearth warmth melt the mountain frost. Your Pokémon are completely restored!"))\n'
        'end'
    )

    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [cx - 1, ey], 'link': 'T890_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit Center', 'at': [cx, ey], 'link': 'T890_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [cx + 1, ey], 'link': 'T890_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'event', 'name': 'Crown-Gate Monitor', 'at': list(anc['screen']),
         'pages': [{'trigger': 'action', 'commands': [{'script': screen_rb}]}]},
        {'type': 'event', 'name': 'Wayfarer Notice Board', 'at': list(anc['board']),
         'pages': [{'trigger': 'action', 'commands': [{'script': board_rb}]}]},
        {'type': 'event', 'name': 'Wayfarer Hearth Divan W', 'at': list(rb0),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        {'type': 'event', 'name': 'Wayfarer Hearth Divan E', 'at': list(rb1),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        CC._make_npc('Veteran Pilgrim', anc['npc_spots'][0], 'NPC 14', 'right', [
            "Veteran Pilgrim: Heading into Sovereign's Ascent? Bring plenty of Full Restores — Tyranitar, Garchomp, and Metagross prowl the upper galleries!",
            "Veteran Pilgrim: And if you step through the shimmering violet fracture in the upper gallery, you'll stand in the Glassfall Scar itself. Tread gently there.",
        ]),
        CC._make_npc('Off-Duty Ashkaar Outrider', anc['npc_spots'][1], 'trainer_ASHKAAR_SOLDIER_F', 'left', [
            "Ashkaar Outrider: Down at Dominar's Toll we're soldiers collecting a three-hundred-year tax.",
            "Ashkaar Outrider: Up inside Pilgrim's Rest's sanctuary, everybody's feet hurt the same — and the tea is free.",
        ]),
    ]
    take_events = [
        {'template': 'pokecenter', 'name': 'Nurse', 'at': list(anc['nurse'])},
        {'template': 'pokecenter', 'name': 'Healing balls', 'at': list(anc['healing_balls'])},
        {'template': 'pokecenter', 'name': 'PC', 'at': list(anc['pc'])},
        {'template': 'pokecenter', 'name': 'Town Map, size(2,1)', 'at': list(anc['town_map'])},
    ]

    ev_pts = [tuple(e['at']) for e in events] + [tuple(te['at']) for te in take_events]
    PG.guard(L, TID_INT, ev_pts, "Map 891 Pilgrim's Rest Pokémon Center")
    CC._check_ruby_syntax(events, "891 Pilgrim's Rest PC")

    spec = {
        'id': 891,
        'name': "Pilgrim's Rest Pokémon Center",
        'parent': 890,
        'bgm': 'Poke Center',
        'map_audio': {'bgs': ''},
        'tone': [10, 4, -6, 0],   # Warm golden alpine sanctuary hearthlight!
        'metadata': {
            'ShowArea': False,
            'HealingSpot': HEAL_SPOT_890,
            'MapPosition': POS_890,
        },
        'biome': 'interior',
        'palette': 'interior',
        'tileset': TID_INT,
        'map': '\n'.join(['.' * W] * H) + '\n',
        'tiles': PCK._tiles_list(L),
        'events': events,
        'take_events': take_events,
        '_anchors': anc,
        '_theme': 'rimeholt',
        '_layout': 'pilgrim_wayfarer_sanctuary',
        '_shadows': n_shadows,
    }
    st = PCK.verify_grand_pc(L, spec, counter_cells=counter_cells,
                             label="Map 891 Pilgrim's Rest Pokémon Center (wayfarer_sanctuary/21x16)")
    print(f"Map 891 Pilgrim's Rest PC (Mountain Wayfarer Sanctuary 21x16): PASS "
          f"(BFS={st['bfs_cells']}, c80={st['counters_verified']}, shad={n_shadows}, "
          f"pg={st['passguard_hits']}, ot={st['over_triggers']}, void={st['viewport_void_px']}px)")

    os.makedirs(RAW_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, '891.npy'), L.astype(np.int16))
    clean_sp = {k: v for k, v in spec.items() if not k.startswith('_')}
    with open(os.path.join(SPEC_DIR, '891_pilgrims_rest_pc.yaml'), 'w', encoding='utf-8') as f:
        f.write("# GENERATED by mapgen/layouts/pilgrim_approach.py (Act V Batch 5D): 891 Pilgrim's Rest Pokémon Center (21x16 Bespoke Mountain Wayfarer Sanctuary).\n")
        f.write(yaml.safe_dump(clean_sp, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/891_pilgrims_rest_pc.yaml and data/raw/891.npy')
    return L


def main():
    build_892()
    build_880()
    build_890()
    build_891()


if __name__ == '__main__':
    main()
