#!/usr/bin/env python3
"""mapgen/layouts/batch6h_elowen_royal_way.py — Act III Batch 6H (Part A):
Elowen Royal Frontier, Prism Falls, Briarway, Royal Chase, Hollow Sanctuary & Gossamer Heartwood
(5 Grand v2 Maps: 681 Prism Falls, 682 The Royal Chase, 693 The Briarway, 698 Hollow Sanctuary, 703 Gossamer Heartwood).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard (`prismfall-map-v2`):
  - 681 Prism Falls (132x80, TS 53 PF Rejuv Wild, Outdoor Cascading Rainbow Canyon, :RAINBOW):
      * EXACT LIVE WEST LANDING from built `690_lanternroot.yaml`: `(2, 40, right)` spotless!
      * EXACT LIVE EAST LANDING from built `594_wallshadow_row.yaml`: `(128, 40, left)` spotless!
      * LIVE West `(0, 38..42)` -> `690 Lanternroot (73, 28, left)`, LIVE East `(131, 38..42)` ->
        `594 Wallshadow Row (2, 22, right)`, LIVE NW Rainbow Stair `(36..40, 0)` <-> `693 The Briarway (36, 116, up)`!
      * 3-Tier sculpted canyon terraces (5-row cliffs `sh5_h6` & `rw5_h6`) + THREE towering animated
        `RJ Waterfall` cascades plunging into a Surfable/Fishable `RJ Still water` plunge basin (0 walkable water!)
      * Surf-reached shelf behind the middle/third falls holding **Canon Hidden Mega Stone `BLASTOISINITE`**
        (`design/TRIAL_EVENTS.yaml`, `badges >= 8`) & **Canon Secret "Inverted Rainbow Grotto"** (`S826`)!
      * ALL 5 verified PBS trainers (`Evander`, `Lachlan`, `Iris`, `Celandine`, `Merle`)!
  - 693 The Briarway (72x120, TS 55 PF Rejuv City, Outdoor Royal Hedged Boulevard, :FAIRY_TALE):
      * EXACT LIVE NORTH LANDING from built `284_verdance_kingsgate_barbican.yaml`: `(36, 4, down)` spotless!
      * LIVE North `(34..38, 0)` -> `284 Kingsgate Barbican (19, 20, up)`, LIVE South `(34..38, 119)` <->
        `681 Prism Falls (38, 3, down)`, LIVE West Chase Gate `(0, 56..60)` <-> `682 The Royal Chase (81, 32, left)`!
      * Grand clipped rose-briar royal highway (`PF Saltmere Flags` & `PF Saltmere Cobbles`), Kingsgate
        approach arch (`gt_gate6`), ceremonial `pf_lacearch` trellises, 4 carved Royal Milestones,
        **Canon Secret "Gardeners' Door in the Hedge"** (`S827` + shortcut warp to `682` back fence `(81, 14, left)`)!
      * ALL 4 verified PBS trainers (`Rosamund`, `Godfrey`, `Hans & Gretl` double battle, `Aveline`)!
  - 682 The Royal Chase (84x64, TS 53 PF Rejuv Wild, Outdoor Royal Hunting Reserve, :MEADOW):
      * LIVE East Main Gate `(83, 30..34)` <-> `693 The Briarway (2, 58, right)`,
        LIVE East Back-Fence Gate `(83, 12..15)` <-> `693 (12, 25, right)`,
        LIVE North Bridleway `(40..44, 0)` <-> `700 The Hart's Run (16, 67, up)`!
      * NW Ruined Hunting Lodge Terrace (`sh_big` + `sh_cot`) holding **Canon Mega Stone `SCEPTILITE`**
        (`Object ball`, `badges >= 8`) & **Queen Maelis's Crown Stand**!
      * **Canon Cameo #4 — MELIA (Rejuvenation)** (`MELIA` + `Followers/TOGEKISS` "Hapi") at the Central
        Fishpond Copse (`CAMEOS.md` §4, `Prismfall.cameo_battle(:FESTIVAL_MELIA, "Melia", 1)`, `S184`, + postgame v2)!
      * **Canon `EL_GERALD` 6-Scatterbug Royal Hunt** (`Doris`, `Percival`, `Bramwell`, `Milly`, `Barnaby`,
        and `Gerald` inside the Queen's crown -> `S828` `SHINYSTONE` + Ch10 "The Royal We" comedy beat)!
      * ALL 3 verified PBS trainers (`Gawain`, `Roderick`, `Odila`)!
  - 698 Hollow Sanctuary (56x48, TS 53 PF Rejuv Wild, Secluded Root-Cathedral Sanctuary Grove, :SILKWOOD):
      * LIVE South Root-Curtain Passage `(26..29, 47)` -> `685 Grudgestone Quarry B1F (27, 12, down)`!
      * LIVE East Root-Arch Passage `(55, 22..26)` <-> `703 Gossamer Heartwood (3, 30, right)`!
      * Towering `pf_g_elder` Sanctuary Root-Cathedral centerpiece, luminous dew-pools, silk curtains,
        refuge cottages, **Canon Ch10 Brother Wick (`WICK`)** early Hymn verse (`S829`), Ancient Root Shrine
        (`S830`), Quiet Herb-Healer (free party rest), Hollow Runner & rescued Pokémon followers!
  - 703 Gossamer Heartwood (76x68, TS 53 PF Rejuv Wild, Ancient Luminous Silkwood Clearing, :SILKWOOD):
      * LIVE West Root-Arch `(0, 28..32)` <-> `698 Hollow Sanctuary (53, 24, left)`,
        LIVE North Silk-Track `(36..40, 0)` <-> `700 The Hart's Run (118, 67, up)`,
        LIVE South Deepwood Trail `(36..40, 67)` -> `525 Gossamer Deepwood (24, 6, down)`!
      * Elevated North-Center **Great Sap Tree (`pf_g_elder`)** hosting **Canon Boss Old Pincer Lv 62**
        (`Followers/PINSIR`, MOXIE, `EL_OLD_PINCER`, `S832` -> **`PINSIRITE`**)!
      * East Old Hive Tree hosting **Canon Hidden Mega Stone `BEEDRILLITE`** (`badges >= 9`)!
      * **Canon "The Forest Is a Loom" 3-Anchor Silk Resonance** (`S541..S543 -> S831` Vault Cache),
        Juno Ch11 silk-curtain flavour beat, and ALL 4 verified PBS trainers (`Silas`, `Thea`, `Sylvie`, `Arlo`)!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6h_elowen_royal_way.py
"""
import os
import random
import sys
from collections import deque

import numpy as np

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import rkit as K
from rkit import P1, STAMPS
import rcompose as RC
import render as R
import passguard as PG
import depthkit as DK
from terrain import NB2AUTO

import batch6c_war_fortresses as P6A
import act4_drowned_descent as P6B
import batch6e_cinderhorn_volcano as P6EC
import batch6f_ossaria_highlands as P6FA
from batch6f_ossaria_highlands import (
    _fill_canopy, _paint_grass_patches, _dress_ground_natural,
    _scatter_canopy_accents, _paint_waterfall,
)

TID_WILD = 53   # PF Rejuv Wild: 681, 682, 698, 703
TID_CITY = 55   # PF Rejuv City: 693 The Briarway

POS_681 = [0, 11, 11]
POS_682 = [0, 8, 11]
POS_693 = [0, 10, 11]
POS_698 = [0, 10, 13]
POS_703 = [0, 12, 13]

# Canonical Story / Cameo / Dungeon Flags (`design/FLAGS.md`, `design/DUNGEON_PUZZLES.md`)
S_JUNO_WARDEN = 125      # CH10_JUNO_WARDEN (J3)
S_ROYAL_CHASE_OPEN = 126 # CH10_ROYAL_CHASE_OPEN
S_POSTGAME = 160         # POSTGAME
S_HOLLOW_SANC_OPEN = 171 # HOLLOW_SANCTUARY_OPEN
S_CAMEO_VENAM = 182      # CAMEO_VENAM_DONE
S_CAMEO_MELIA = 184      # CAMEO_MELIA_DONE
S_LOOM_A = 541           # Gossamer Heartwood Silk Anchor West
S_LOOM_B = 542           # Gossamer Heartwood Silk Anchor Center
S_LOOM_C = 543           # Gossamer Heartwood Silk Anchor East

# Local Batch 6H Part A Switches (strictly >= 826 — verified 0 collisions repo-wide!)
S_PRISM_GROTTO_681 = 826  # 681 Prism Falls: Secret Inverted Rainbow Grotto behind falls
S_HEDGE_DOOR_693 = 827    # 693 The Briarway: Secret Gardeners' Door in the hedge
S_GERALD_682 = 828        # 682 The Royal Chase: EL_GERALD royal Scatterbugs completed
S_WICK_HYMN_698 = 829     # 698 Hollow Sanctuary: Brother Wick early Hymn verse & blessing
S_ROOT_SHRINE_698 = 830   # 698 Hollow Sanctuary: Ancient Root Sanctuary Shrine cache
S_LOOM_VAULT_703 = 831    # 703 Gossamer Heartwood: Silk-Loom Resonance Vault cache
S_OLD_PINCER_703 = 832    # 703 Gossamer Heartwood: Old Pincer Lv 62 boss defeated & PINSIRITE claimed

# Register 5-row tall cliff kits for Elowen canyons, royal terraces & silkwood basins
if 'sh5_h6' not in K.KITS:
    DK.extend_cliff_rows('sh', total_rows=5, register_as='sh5_h6')
if 'rw5_h6' not in K.KITS:
    _rw = DK.extend_cliff_rows('rw', total_rows=5, register_as='rw5_h6')
    _rw['vines'] = None
if 'lmw5_h6' not in K.KITS and 'lmw' in K.KITS:
    DK.extend_cliff_rows('lmw', total_rows=5, register_as='lmw5_h6')


def _seal_cutoff_protected(Lr, tid, start, rng, protect_rects=(), rock_keys=('E_rock0', 'E_rock1'),
                           canopy_keys=('tr_oak', 'nt_olive', 'nt_pine_a')):
    """Seal inaccessible rim ledges while NEVER sealing intentional Surf islands in `protect_rects`."""
    import build as B
    ts = R.tilesets()[tid]
    H, W = Lr.shape[1], Lr.shape[2]
    ok = np.array([[B.cell_passable(Lr, ts, x, y) for x in range(W)] for y in range(H)])
    seen = np.zeros_like(ok)
    q = deque([start])
    if ok[start[1], start[0]]:
        seen[start[1], start[0]] = True
    while q:
        cx, cy = q.popleft()
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < W and 0 <= ny < H and ok[ny, nx] and not seen[ny, nx]:
                seen[ny, nx] = True
                q.append((nx, ny))
    prot = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in protect_rects:
        prot[max(0, y0):min(H, y1 + 1), max(0, x0):min(W, x1 + 1)] = True
    cut = ok & (~seen) & (~prot)
    ys, xs = np.where(cut)
    if len(xs) == 0:
        return 0
    rocks = [int(RC.resolve(np.array([[[P1(k)]]], dtype=np.int32), tid)[0, 0, 0]) for k in rock_keys]
    c_stamps = [RC.resolve(np.array(STAMPS[k]['layers'], dtype=np.int32), tid) for k in canopy_keys]
    for y in range(0, H - 1, 2):
        for x in range(0, W - 2, 2):
            st = rng.choice(c_stamps)
            sh, sw = st.shape[1], st.shape[2]
            if x + sw > W or y + sh > H:
                continue
            by = y + sh - 1
            if not cut[by, x:x + sw].all():
                continue
            if seen[y:y + sh, x:x + sw].any() or prot[y:y + sh, x:x + sw].any():
                continue
            for dy in range(sh):
                for dx in range(sw):
                    t1 = int(st[1, dy, dx])
                    t2 = int(st[2, dy, dx])
                    if dy < sh - 1 and (t2 or t1):
                        if Lr[2, y + dy, x + dx] == 0:
                            Lr[2, y + dy, x + dx] = t2 or t1
                            if dy == sh - 2:
                                cut[y + dy, x + dx] = False
                    elif dy == sh - 1 and t1:
                        Lr[1, y + dy, x + dx] = t1
                        cut[y + dy, x + dx] = False
    ys2, xs2 = np.where(cut)
    for x, y in zip(xs2, ys2):
        xi, yi = int(x), int(y)
        if B.cell_passable(Lr, ts, xi, yi):
            Lr[1, yi, xi] = rng.choice(rocks)
            if B.cell_passable(Lr, ts, xi, yi):
                Lr[2, yi, xi] = 0
    return int(len(xs))


def _clear_pads_safe(Lr, W, H, coords, m=None, radius=1):
    """Clear L1 decorative accents right on arrival/event pads without clipping tree trunks (L2 intact)."""
    for cx, cy in coords:
        for dy in range(-radius, radius + 1):
            for dx in range(-radius, radius + 1):
                xx, yy = cx + dx, cy + dy
                if 0 <= xx < W and 0 <= yy < H:
                    if m is not None and (m.cliff[yy, xx] or m.ht[yy, xx] == 0 or m.cls[yy, xx] == 'w'):
                        continue
                    # Only clear small ground decals on L1 when there is no tall tree overhang directly above
                    if Lr[2, yy, xx] == 0:
                        Lr[1, yy, xx] = 0


def _mega_stone_event(name, at, stone_sym, badge_req=8, hidden=True, msg_locked=None):
    """Canonical Trial Mega Stone event matching `design/TRIAL_EVENTS.yaml`."""
    lock_txt = msg_locked or (
        f'A pale shard of prism-glass gleams faintly here... (Requires {badge_req} Warden Seals to resonate.)'
    )
    rb = (
        f'if $player && $player.badge_count >= {badge_req}\n'
        f'  if defined?(pf_mega_stone)\n'
        f'    pf_mega_stone(:{stone_sym})\n'
        f'  else\n'
        f'    pbReceiveItem(:{stone_sym})\n'
        f'  end\n'
        f'  $game_self_switches[[$game_map.map_id, @event_id, "A"]] = true\n'
        f'  $game_map.need_refresh = true\n'
        f'else\n'
        f'  pbMessage(_INTL("{lock_txt}"))\n'
        f'end'
    )
    pg1 = {'trigger': 'action', 'commands': [{'script': rb}]}
    if not hidden:
        pg1['graphic'] = {'sprite': 'Object ball', 'dir': 'down'}
        pg1['move'] = 'fixed'
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [
            pg1,
            {'cond': {'self_switch': 'A'}, 'trigger': 'action', 'through': True, 'commands': []},
        ],
    }


def _verify_no_walkable_water(Lr, tid, label, bridges=()):
    """Hard P0 check: ZERO walkable-on-foot water tiles (L0 terrain_tag in {5,6,7} with cell_passable==True off bridges)."""
    import build as B
    ts = R.tilesets()[tid]
    tags = ts['terrain_tags']
    H, W = Lr.shape[1], Lr.shape[2]
    bmask = np.zeros((H, W), dtype=bool)
    for b in bridges:
        if isinstance(b, (tuple, list)) and len(b) == 4:
            x0, y0, x1, y1 = b
            bmask[max(0, y0):min(H, y1 + 1), max(0, x0):min(W, x1 + 1)] = True
    bad = []
    for y in range(H):
        for x in range(W):
            if bmask[y, x]:
                continue
            t0 = int(Lr[0, y, x])
            tag = tags[t0] if 0 <= t0 < len(tags) else 0
            if tag in (5, 6, 7) and B.cell_passable(Lr, ts, x, y):
                bad.append((x, y, t0, int(Lr[1, y, x]), int(Lr[2, y, x])))
    assert len(bad) == 0, f'{label}: FOUND {len(bad)} walkable-on-foot water tiles (e.g. {bad[:5]})!'


# =================================================================================================
# 1. MAP 681 — PRISM FALLS (132x80, TS 53 PF Rejuv Wild, Cascading Rainbow Canyon, :RAINBOW)
#    CRITICAL LIVE INCOMING WARPS:
#      - 690_lanternroot.yaml   -> 681 (2, 40, right)
#      - 594_wallshadow_row.yaml -> 681 (128, 40, left)
#      - 693_the_briarway.yaml  -> 681 (38, 3, down)
# =================================================================================================
def build_681():
    """Prism Falls: Colossal 132x80 3-tier cascading rainbow canyon on Elowen's Root Road.
    Three towering animated waterfalls drop from the Upper Rainbow Crest down through the
    Mid Mist Terrace into a Surfable/Fishable plunge basin hiding BLASTOISINITE & the Secret
    Inverted Rainbow Grotto (S826). Hosts all 5 verified PBS trainers!"""
    W, H = 132, 80
    rng = random.Random(68101)
    kdict = {1: 'sh5_h6', 2: 'sh5_h6', 3: 'rw5_h6', 'default': 'sh5_h6'}
    m = K.RMap(W, H, TID_WILD, seed=68101, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'd': ('Dirt', 'rejuvenation'),
        'g': ('Gravel(G)', 'rejuvenation'),
        's': ('DirtDark', 'rejuvenation'),
    }

    # --- 1. 3-Tier Sculpted Cascading Canyon Topography (5-Row Vertical Cliffs, Organic Asymmetry!) ---
    m.ht[:] = 1
    m.ht[0:51, :] = 2
    # Asymmetric stepped upper rainbow promontory (breaks horizontal mirror cleanly!)
    m.ht[0:23, 0:24] = 3
    m.ht[0:24, 24:92] = 3
    m.ht[0:28, 92:132] = 3
    # Asymmetric lower gorge rim stepping
    m.ht[48:51, 0:22] = 1
    m.ht[51:56, 92:132] = 2

    # Monumental 5-Row Canyon Stairways (asymmetric placement!)
    m.stairs(32, 23, w=5, n=5, c='d')   # NW Rainbow Stair (`ylip=23 -> lands y=28 on ht=2`)
    m.stairs(96, 27, w=5, n=5, c='d')   # East Crest Overlook Stair (`ylip=27 -> lands y=32 on ht=2`)
    m.stairs(22, 50, w=5, n=5, c='d')   # West Lower Gorge Stair (`ylip=50 -> lands y=55 on ht=1`)
    m.stairs(106, 55, w=5, n=5, c='d')  # East Lower Gorge Stair (`ylip=55 -> lands y=60 on ht=1`)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. THREE Cascading Prismatic Streams (West-of-Center) & Surfable Plunge-Pool Basin ---
    water_mask = np.zeros((H, W), dtype=bool)
    water_mask[8:23, 41:82] = True
    water_mask[8:13, 41:48] = False
    water_mask[8:11, 75:82] = False
    # Mid terrace river pools (asymmetric widths, shifted west-of-center!)
    water_mask[29:50, 41:49] = True     # West Cascade Stream
    water_mask[29:50, 56:65] = True     # Middle Great Cascade Stream
    water_mask[29:50, 73:81] = True     # East Third Cascade Stream
    # Lower Prism Plunge-Pool Basin (Surfable + Fishable, shifted west!)
    water_mask[56:73, 30:87] = True
    water_mask[68:73, 30:38] = False
    water_mask[70:73, 80:87] = False
    # Behind-the-Falls Dry Prism Crystal Shelf (`x=58..66, y=58..63`) surrounded by Surfable water!
    water_mask[58:64, 58:67] = False
    water_mask &= (~m.cliff)

    P6A._paint_auto_mask(m, water_mask, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[water_mask] = 0

    # Paint THREE towering 5-row animated `RJ Waterfall` cascades on BOTH cliff tiers!
    _paint_waterfall(m, 42, 46, 24, 28, bottom_row=True)
    _paint_waterfall(m, 58, 63, 24, 28, bottom_row=True)
    _paint_waterfall(m, 74, 78, 24, 28, bottom_row=True)
    _paint_waterfall(m, 42, 47, 51, 55, bottom_row=True)
    _paint_waterfall(m, 59, 64, 51, 55, bottom_row=True)
    _paint_waterfall(m, 74, 79, 51, 55, bottom_row=True)

    # --- 3. Sweeping Organic Root Road (West 690 -> Bridges -> Curved East Downs -> 594) ---
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[38:43, 0:95] = True       # West Arrival `(2, 40)` across all 3 Prism Bridges!
    road_mask[41:46, 90:115] = True     # Scenic southern bend across East Mist Meadow
    road_mask[38:44, 110:132] = True    # Curves back to East Wallshadow Landing `(128, 40)`!
    road_mask[28:39, 32:37] = True
    road_mask[0:24, 34:41] = True       # NW Briarway Road (`(38, 3)` landing from 693!)
    road_mask[14:24, 32:38] = True
    road_mask[14:19, 83:103] = True     # Upper East Crest Walk
    road_mask[32:43, 96:101] = True     # East Crest Stair Link
    road_mask[18:28, 96:101] = True
    road_mask[42:51, 22:27] = True
    road_mask[55:68, 21:28] = True
    road_mask[63:68, 23:31] = True      # West Surf Launch Cove
    road_mask[45:56, 106:111] = True
    road_mask[60:71, 104:111] = True
    road_mask[62:67, 87:107] = True     # East Fishing Pier Approach (Lachlan!)
    road_mask[73:77, 23:109] = True

    grv_t = K.V('Gravel(G)', 'rejuvenation') + NB2AUTO[255]
    drt_t = K.V('Dirt', 'rejuvenation') + NB2AUTO[255]
    drk_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    plaza_pair = (P1('lm_plaza0'), P1('lm_plaza1'))
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w':
                continue
            if 58 <= x <= 66 and 58 <= y <= 63:
                m.L[0, y, x] = plaza_pair[(x + y) % 2]
            elif road_mask[y, x]:
                m.L[0, y, x] = grv_t if m.ht[y, x] >= 3 else (drt_t if m.ht[y, x] == 2 else drk_t)
                m.L[1, y, x] = 0

    bridges = [
        P6A._paint_bridge_h(m, 40, 49, 38, 42, style='fw'),
        P6A._paint_bridge_h(m, 55, 65, 38, 42, style='fw'),
        P6A._paint_bridge_h(m, 72, 81, 38, 42, style='fw'),
        P6A._paint_bridge_h(m, 81, 89, 63, 65, style='fw'),
    ]

    # --- 4. Wild Tall Grass Meadows (`[681]` Land Encounters) ---
    grass_rects = [
        (7, 30, 19, 36), (8, 43, 20, 47),
        (21, 9, 32, 20), (83, 8, 95, 13),
        (102, 9, 120, 18), (103, 19, 118, 25),
        (102, 34, 123, 38), (94, 47, 105, 53), (112, 46, 124, 53),
        (9, 55, 20, 68), (112, 60, 123, 70),
        (50, 31, 55, 36), (66, 44, 72, 49),
    ]
    _paint_grass_patches(m, grass_rects)
    grass_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in grass_rects:
        grass_mask[y0:y1 + 1, x0:x1 + 1] = True

    # --- 5. Hero Architecture, Prism Crystal Clusters, Scenic Waystation & Dense 3-4 Row Canopy Walls ---
    bldgs = []
    P6A._stamp_into(m, W, H, 'sh_cot', 14, 29, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'sh_small', 86, 31, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'pf_lacearch', 35, 3, solid=True, top_rows=3)
    P6A._stamp_into(m, W, H, 'pf_minemouth', 61, 58, solid=True, top_rows=2)

    for nm, px, py in (
        ('cr_pink_t', 40, 32), ('cr_blue_t', 50, 32), ('cr_teal_t', 54, 34),
        ('cr_yellow_t', 66, 34), ('cr_purple_t', 71, 32), ('cr_pink_t', 82, 32),
        ('cr_teal_t', 40, 45), ('cr_blue_t', 66, 45), ('cr_pink_t', 82, 45),
        ('cr_blue_t', 59, 59), ('cr_pink_t', 65, 59), ('cr_purple_t', 59, 62), ('cr_yellow_t', 65, 62),
        ('pf_lantern', 31, 37), ('pf_lantern', 38, 37),
        ('pf_lantern', 83, 37), ('pf_lantern', 95, 40),
        ('pf_lantern', 122, 37), ('pf_lantern', 6, 37),
        ('pf_lantern', 33, 22), ('pf_lantern', 39, 22),
        ('pf_stonebench', 36, 35), ('pf_stonebench', 91, 35),
        ('pf_signpost', 8, 37),
        ('pf_signpost', 124, 37),
        ('pf_signpost', 30, 28),
        ('pf_well', 25, 33),
        ('fw_brazier', 23, 35),
        ('pf_fountain', 29, 30),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    # Sculpt organic water-safe shoal rocks (`pas=0x0f`, 0 walkable water!) across upper headwater &
    # plunge-pool basin while preserving a wide open Surf channel from West Cove & East Pier to the
    # Behind-the-Falls Crystal Shelf (`x=58..66, y=58..63`)!
    wrock_pool = [P1('cs_wrock0'), P1('cs_wrock1'), P1('cs_wrock2'), P1('cs_wrockb0'), P1('cs_wrockb1')]
    for y in range(8, 73):
        for x in range(30, 87):
            if not water_mask[y, x] or m.L[1, y, x] != 0 or m.L[2, y, x] != 0:
                continue
            # Keep waterfall drop zones, bridge spans, Behind-the-Falls Shelf rim & wide Surf channel clear!
            if 37 <= y <= 43:
                continue
            if 55 <= y <= 57 and (41 <= x <= 48 or 58 <= x <= 65 or 73 <= x <= 80):
                continue
            if 22 <= y <= 29:
                continue
            if 57 <= y <= 65 and 56 <= x <= 68:
                continue
            if 64 <= y <= 66 and 30 <= x <= 82:
                continue
            if (x % 3 == (y % 3)) and rng.random() < 0.72:
                m.L[1, y, x] = rng.choice(wrock_pool)
            elif rng.random() < 0.14:
                m.L[1, y, x] = rng.choice(wrock_pool)

    canopy_mask = np.zeros((H, W), dtype=bool)
    canopy_mask[0:11, :] = True
    canopy_mask[H - 7:H, :] = True
    canopy_mask[:, 0:10] = True
    canopy_mask[:, W - 10:W] = True
    canopy_mask[0:22, 0:22] = True
    canopy_mask[0:27, 114:132] = True
    canopy_mask[54:80, 0:12] = True
    canopy_mask[57:80, 121:132] = True
    canopy_mask[65:74, 89:104] = True
    canopy_mask[28:40, 102:120] = True
    canopy_mask[44:50, 84:96] = True
    canopy_mask &= (~road_mask) & (~grass_mask) & (~m.cliff) & (m.ht >= 1)
    canopy_mask[35:46, 0:14] = False
    canopy_mask[35:46, 120:132] = False
    canopy_mask[0:10, 32:44] = False
    _fill_canopy(m, W, H, canopy_mask, rng,
                 trees=('tr_oak', 'tr_oak2', 'nt_blossom', 'nt_lime', 'nt_olive', 'tr_pink'), step_x=2, step_y=2)

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road_mask) & (~grass_mask) & (~canopy_mask) & (m.cls != 'w')
    open_mask[56:66, 56:69] = False
    open_mask[28:48, 13:39] = False
    _scatter_canopy_accents(
        m, W, H, rng, open_mask,
        ('tr_oak', 'nt_blossom', 'tr_pink', 'nt_azalea0', 'nt_azalea1', 'nt_azalea2', 'nt_shrub0', 'nt_boulder'),
        count=185,
    )

    tex = [P1('gr_clover0'), P1('gr_clover1'), P1('gr_tuft0'), P1('gr_tuft1'), P1('nt_stone_gl'), P1('nt_stone_gl2')]
    _dress_ground_natural(m, W, H, tex, rng, road_mask, prob=0.82,
                          exclude_rects=[(0, 36, 12, 44), (120, 36, 131, 44), (32, 0, 42, 8), (57, 57, 67, 64)])
    # Also dress the gentle road verges lightly with clover/pebbles so wide roads stay rich yet crisp
    for y in range(2, H - 2):
        for x in range(2, W - 2):
            if road_mask[y, x] and not m.cliff[y, x] and m.ht[y, x] >= 1 and m.L[1, y, x] == 0 and m.L[2, y, x] == 0:
                if not (37 <= y <= 43 and (x <= 12 or x >= 118)):
                    if rng.random() < 0.24:
                        m.L[1, y, x] = rng.choice((P1('gr_clover0'), P1('gr_tuft0'), P1('nt_stone_gl')))

    Lr = RC.resolve(m.L, TID_WILD).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _seal_cutoff_protected(Lr, TID_WILD, (2, 40), rng, protect_rects=[(57, 57, 67, 64)])

    key_pads = [(2, 40), (128, 40), (38, 3), (38, 0), (0, 40), (131, 40), (62, 61), (23, 37)]
    _clear_pads_safe(Lr, W, H, key_pads, m=m, radius=1)

    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_WILD,
        building_rects=bldgs,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=bridges,
        avoid_pts=key_pads,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        bridge_shadows=True,
        prop_shadows=False,
    )
    print(f'  [681 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 6. Events: Live Warps, BLASTOISINITE, Secret Inverted Rainbow Grotto, 5 Verified PBS Trainers & Story NPCs ---
    E = []
    P6A._warp_strip(E, 'West Trail to Lanternroot', [(0, y) for y in range(38, 43)], 690, 73, 28, 'left', se='Door exit')
    P6A._warp_strip(E, 'East Road to Wallshadow Row', [(131, y) for y in range(38, 43)], 594, 2, 22, 'right', se='Door exit')
    P6A._warp_strip(E, 'NW Rainbow Stair to The Briarway', [(x, 0) for x in range(36, 41)], 693, 36, 116, 'up', se='Door exit')

    # CANON HIDDEN MEGA STONE: BLASTOISINITE (`design/TRIAL_EVENTS.yaml` — behind the falls, Surf, badges >= 8!)
    E.append(_mega_stone_event(
        'Mega Stone: BLASTOISINITE', [61, 62], 'BLASTOISINITE', badge_req=8, hidden=True,
        msg_locked='A cool cerulean prism-stone pulses behind the waterfall curtain... (Requires 8 Warden Seals.)',
    ))

    # CANON SECRET: "Behind the falls, a cave where the rainbow is the wrong way round" (`S826`!)
    grotto_rb = (
        f'if $game_switches[{S_PRISM_GROTTO_681}]\n'
        '  pbMessage(_INTL("Inside the mist-veiled hollow behind the middle fall, the seven bands of the Imprint bend violet-outer to crimson-inner — an inverted rainbow humming softly in the wet limestone."))\n'
        'else\n'
        '  pbMessage(_INTL("Behind the roar of the middle cascade opens a hushed crystal hollow where the rainbow arcs upside-down — violet on top, deep crimson along the pool!"))\n'
        '  pbMessage(_INTL("Where the inverted spectrum meets the water, two prism-bright relics glint among the wet stones!"))\n'
        '  pbReceiveItem(:MYSTICWATER)\n'
        '  pbReceiveItem(:PRISMSCALE)\n'
        f'  $game_switches[{S_PRISM_GROTTO_681}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Inverted Rainbow Grotto (Secret)', 'at': [62, 60],
        'pages': [{'trigger': 'action', 'commands': [{'script': grotto_rb}]}],
    })

    E.append(P6A._medic_npc(
        'Mist-Watch Herbalist', [22, 36], 'NPC 08', 'down',
        'Mist-Watch Herbalist: Rainbow spray chills even the sturdiest boots. Warm up by the brazier while I brew petal-tea for your team!',
        'Herbalist: Bright and dry again! Follow the Rainbow Stair north-west for the Briarway and Verdance.',
    ))

    # ALL 5 VERIFIED PBS TRAINERS FOR MAP 681 (`pbs/trainers.txt`!)
    E.append(P6B._trainer_event(
        'Swimmer Evander', [28, 65], 'trainer_SWIMMER_M', 'left', 'SWIMMER_M', 'Evander',
        'Evander: Three terraces of falls and a rainbow that never blinks! Think you can handle the plunge-pool current?',
        'Evander: I swam up one terrace. One. My arms are still shaking.',
        field='RAINBOW', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Fisherman Lachlan', [85, 64], 'trainer_FISHERMAN', 'left', 'FISHERMAN', 'Lachlan',
        'Lachlan: Keep your voice low! There\'s a long blue dragon under the third fall — unless your battle scares it off!',
        'Lachlan: There\'s a long blue one under the third fall. That\'s the rumour, anyway. Try a Good or Super Rod!',
        field='RAINBOW', sight=3,
    ))
    E.append(P6B._trainer_event(
        'Painter Iris', [37, 36], 'trainer_PAINTER', 'down', 'PAINTER', 'Iris',
        'Iris: Stand right there in the mist — the prism light on your team is extraordinary! Let\'s paint a battle!',
        'Iris: Seven colours and I only brought six. That\'s what went wrong.',
        field='RAINBOW', sight=3,
    ))
    E.append(P6B._trainer_event(
        'Beauty Celandine', [93, 42], 'trainer_BEAUTY', 'down', 'BEAUTY', 'Celandine',
        'Celandine: Everyone from Verdance stops at Prism Falls to let the Imprint mist set their complexion. Care to spar?',
        'Celandine: The spray does wonders for the skin. Less for the record.',
        field='RAINBOW', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Bird Keeper Merle', [94, 16], 'trainer_BIRDKEEPER', 'left', 'BIRDKEEPER', 'Merle',
        'Merle: Up on the crest you can see the whole rainbow arch! My flyers love diving straight through the prism!',
        'Merle: They fly through the rainbow and come out the same colour. Shame.',
        field='RAINBOW', sight=4,
    ))

    E.append(P6A._npc('Imprint Surveyor', [53, 37], 'NPC 14', 'down', [
        'Surveyor: Midnight, noon, thunderstorm — Prism Falls throws a full seven-band rainbow without fail. That\'s Elowen\'s Imprint refracting through the mist.',
        'Surveyor: If you have Surf, check the hollow behind the middle fall at the bottom of the gorge — my lens swears the spectrum flips upside down back there!',
    ]))
    E.append(P6A._follower('Mist Swirlix', [20, 36], 'SWIRLIX', 'right',
                           'Swirlix bounces happily through the sweet rainbow mist beside the tea cottage!'))
    E.append(P6A._follower('Crest Altaria', [38, 16], 'ALTARIA', 'down',
                           'Altaria drifts lazily above the rainbow spray, its cloud-wings catching pastel light.'))

    E.append(P6A._item_ball([27, 17], 'PRISMSCALE', 'Item 681 PrismScale'))
    E.append(P6A._item_ball([114, 63], 'MAXPOTION', 'Item 681 MaxPotion'))
    E.append(P6A._item_ball([14, 61], 'PIXIEPLATE', 'Item 681 PixiePlate'))
    E.append(P6A._hidden_item([63, 62], 'BIGPEARL', 'Hidden 681 BigPearl'))
    E.append(P6A._hidden_item([106, 17], 'STARPIECE', 'Hidden 681 StarPiece'))
    E.append(P6A._sign('Prism Falls West Sign', [8, 38],
                       'PRISM FALLS — The Root Road. ← Lanternroot Waystation · ↑ Rainbow Stair & The Briarway (Verdance) · → Wallshadow Row.'))
    E.append(P6A._sign('Prism Falls East Sign', [124, 38],
                       '← Prism Falls & Verdance (by The Briarway) · → Wallshadow Row & The Crown Road.'))
    E.append(P6A._sign('Rainbow Stair Marker', [30, 29],
                       'THE RAINBOW STAIR — Ascend to The Briarway and Verdance\'s Kingsgate.'))

    P6A._seal_cells(Lr, TID_WILD, [(8, 38), (124, 38), (30, 29), (23, 36), (62, 60)])
    _verify_no_walkable_water(Lr, TID_WILD, '681 Prism Falls', bridges=bridges)
    PG.guard(Lr, TID_WILD, [tuple(e['at']) for e in E])
    P6EC._verify_cinderhorn_map(
        Lr, TID_WILD, E, starts=[(2, 40), (62, 61)], label='681 Prism Falls',
        must_be_clear=[(2, 40), (128, 40), (38, 3), (38, 0), (0, 40), (131, 40), (62, 61)],
        outdoor=True, check_rubric=True,
    )

    spec = {
        'id': 681,
        'name': 'Prism Falls',
        'parent': 690,
        'bgm': 'Route 1',
        'map_audio': {'bgm': 'Route - Elowen', 'bgs': 'Waterfall'},
        'field': 'RAINBOW',
        'tone': [6, 4, 8, 0],
        'fog': {'name': 'prismfall_seamist', 'opacity': 34, 'blend': 1, 'zoom': 190, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_681,
            'BattleBack': 'forest',
        },
        'biome': 'route',
        'rubric': True,
        'walk_from': [[62, 61]],
        'tileset': TID_WILD,
        'events': E,
    }
    P6A._write_spec(681, Lr, spec, '681_prism_falls.yaml',
                    '# GENERATED by mapgen/layouts/batch6h_elowen_royal_way.py (Batch 6H): 681 Prism Falls (132x80, TS 53, :RAINBOW, live <-> 690/594/693).\n')
    return Lr


# =================================================================================================
# 2. MAP 693 — THE BRIARWAY (72x120, TS 55 PF Rejuv City, Royal Hedged Boulevard, :FAIRY_TALE)
#    CRITICAL LIVE INCOMING WARPS:
#      - 284_verdance_kingsgate_barbican.yaml -> 693 (36, 4, down)
#      - 681_prism_falls.yaml                 -> 693 (36, 116, up)
#      - 682_the_royal_chase.yaml             -> 693 (2, 58, right) & (12, 25, right)
# =================================================================================================
def build_693():
    """The Briarway: Grand 72x120 clipped rose-briar royal highway leading north from Prism Falls (681)
    to Verdance's Kingsgate Barbican (284), with West Royal Chase Gate (682), 4 carved Royal Milestones,
    Secret Gardeners' Hedge Door (S827), and ALL 4 verified PBS trainers (incl. Hans & Gretl double!)."""
    W, H = 72, 120
    rng = random.Random(69301)
    kdict = {1: 'sh5_h6', 2: 'lmw5_h6', 3: 'rw5_h6', 'default': 'sh5_h6'}
    m = K.RMap(W, H, TID_CITY, seed=69301, water='Ocean', kit=kdict)
    m.auto = {
        'w': ('Ocean', 'rejuvenation'),
        'd': ('DirtDark', 'rejuvenation'),
        's': ('Sand shore_2', 'rejuvenation'),
    }

    # --- 1. Sculpted 3-Tier Royal Hedgerow Terraces (5-Row Vertical Retaining Walls!) ---
    #   ht=3 (y=0..33):   Upper Kingsgate Royal Approach Terrace (receives `284 -> (36, 4, down)`!)
    #   ht=2 (y=34..79):  Central Briar Boulevard & Royal Chase West Archway (`(0, 56..60)` -> `682`)!
    #   ht=1 (y=80..119): South Prism-Mist Boulevard (`(34..38, 119)` <-> `681 (38, 3, down)`)!
    m.ht[:] = 1
    m.ht[0:80, :] = 2
    m.ht[0:34, :] = 3
    # Organic projecting terrace bastions along the hedgerow embankments (breaks flat horizontal bands!)
    m.ht[34:37, 14:27] = 3
    m.ht[34:37, 45:58] = 3
    m.ht[80:83, 12:25] = 2
    m.ht[80:83, 47:60] = 2

    # Grand Royal Ceremonial 5-Row Processional Stairs (`w=7` centered on `x=33..39`!)
    m.stairs(33, 33, w=7, n=5, c='d')     # Upper Kingsgate Processional Stair (`ylip=33 -> lands y=38`)
    m.stairs(33, 79, w=7, n=5, c='d')     # Lower Briarway Terrace Stair (`ylip=79 -> lands y=84`)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Royal Ornamental Reflecting Canals (0 walkable water!) ---
    pond_mask = np.zeros((H, W), dtype=bool)
    pond_mask[44:52, 46:57] = True        # East Queen's Rose-Pond (Central Terrace)
    pond_mask[91:99, 15:26] = True        # West Milestone Reflecting Pool (South Terrace)
    pond_mask &= (~m.cliff)
    P6A._paint_auto_mask(m, pond_mask, 'Ocean', 'rejuvenation', cls_char='w')
    m.ht[pond_mask] = 0

    # --- 3. Value-Separated Royal Cobblestone & Flagstone Highway + Secret Gardeners' Hedge Walk ---
    road_mask = np.zeros((H, W), dtype=bool)
    # Main North-South Ceremonial Royal Boulevard (`x=33..39, y=0..119`) with graceful widened Milestone Plazas!
    road_mask[0:120, 33:40] = True
    road_mask[2:14, 29:44] = True         # Kingsgate South Forecourt (`(36, 4)` arrival spotless!)
    road_mask[22:28, 11:34] = True        # Secret Gardeners' Hedge-Door Side Lane (`(11, 24)`!)
    road_mask[54:62, 0:46] = True         # West Royal Chase Approach Avenue (`(0, 56..60)` -> `682`!)
    road_mask[50:66, 28:44] = True        # Central Royal Fountain Plaza!
    road_mask[92:102, 27:47] = True       # South Milestone Rest Square
    road_mask[108:120, 32:41] = True      # South Prism Falls Approach (`(36, 116)` arrival spotless!)
    # Scenic side-promenades for wildflower pockets & trainers
    road_mask[16:29, 40:54] = True        # NE Royal Rose-Garden Parterre
    road_mask[66:76, 18:34] = True        # SW Hedge-Clippers' Yard
    road_mask[88:106, 46:57] = True       # SE Fairy-Tale Breadcrumb Bend (Hans & Gretl!)

    cob_t = K.V('Saltmere Cobbles', 'pf') + NB2AUTO[255]
    flg_t = K.V('Saltmere Flags', 'pf') + NB2AUTO[255]
    grv_t = K.V('Gravel Spring', 'pf') + NB2AUTO[255]
    drk_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w':
                continue
            if road_mask[y, x]:
                if 34 <= x <= 38 or (29 <= x <= 43 and 2 <= y <= 13) or (29 <= x <= 43 and 52 <= y <= 64):
                    m.L[0, y, x] = flg_t
                elif 11 <= x <= 28 and 22 <= y <= 27:
                    m.L[0, y, x] = grv_t
                else:
                    m.L[0, y, x] = cob_t
                m.L[1, y, x] = 0
            elif m.ht[y, x] == 1 and ((86 <= y <= 104 and 12 <= x <= 28) or (100 <= y <= 112 and 44 <= x <= 58)):
                m.L[0, y, x] = drk_t

    # Ornamental Footbridge over the East Queen's Rose-Pond (`x=46..56, y=47..49`)
    bridges = [
        P6A._paint_bridge_h(m, 46, 56, 47, 49, style='fw'),
    ]

    # --- 4. Wild Briar-Margin Tall Grass (`[693]` roadside alcoves) ---
    grass_rects = [
        (14, 41, 25, 49), (47, 65, 58, 74),
        (14, 102, 26, 111), (46, 104, 57, 112),
    ]
    _paint_grass_patches(m, grass_rects)
    grass_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in grass_rects:
        grass_mask[y0:y1 + 1, x0:x1 + 1] = True

    # --- 5. Hero Architecture: Kingsgate Forecourt, Lace-Briar Arches, Gardeners' Shed & Clipped Hedgerow Walls ---
    bldgs = []
    # Framing Kingsgate Approach Towers & Royal Lace Arches (clear of `(36, 4)`!)
    P6A._stamp_into(m, W, H, 'gt_tower', 27, 2, solid=True, top_rows=3, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'gt_tower', 42, 2, solid=True, top_rows=3, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'pf_lacearch', 33, 15, solid=True, top_rows=3, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'pf_lacearch', 33, 64, solid=True, top_rows=3, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'pf_lacearch', 33, 105, solid=True, top_rows=3, record_bldg=bldgs)
    # Royal Hedge-Clippers' Lodge (`gl_cot` 7x9) & East Rose Pavilion (`sh_cot` 8x7)
    P6A._stamp_into(m, W, H, 'gl_cot', 16, 62, solid=True, top_rows=3, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'sh_cot', 48, 16, solid=True, top_rows=2, record_bldg=bldgs)
    # Secret Gardeners' Door Gatehouse tucked into the NW briar wall (`sh_gate` at `(10, 21)`, arch base `(11, 24)`!)
    P6A._stamp_into(m, W, H, 'sh_gate', 10, 20, solid=True, top_rows=3, record_bldg=bldgs)

    # Central Royal Fountain (`pf_fountain` 5x4) + 4 Carved Royal Milestones + Lantern Avenue + Rose Planters!
    for nm, px, py in (
        ('pf_fountain', 42, 54),
        ('pf_roadstone', 31, 12),   # Royal Milestone I — Kingsgate League
        ('pf_roadstone', 41, 41),   # Royal Milestone II — Chase Turning
        ('pf_roadstone', 31, 74),   # Royal Milestone III — Briar Terrace
        ('pf_roadstone', 41, 102),  # Royal Milestone IV — Falls League
        ('pf_lantern', 32, 7), ('pf_lantern', 40, 7),
        ('pf_lantern', 32, 26), ('pf_lantern', 40, 26),
        ('pf_lantern', 32, 46), ('pf_lantern', 40, 46),
        ('pf_lantern', 32, 70), ('pf_lantern', 40, 70),
        ('pf_lantern', 32, 91), ('pf_lantern', 40, 91),
        ('pf_lantern', 32, 111), ('pf_lantern', 40, 111),
        ('pf_lantern', 6, 54), ('pf_lantern', 6, 61),
        ('pf_planter0', 29, 10), ('pf_planter1', 42, 10),
        ('pf_planter2', 29, 52), ('pf_planter3', 42, 52),
        ('pf_planter0', 28, 95), ('pf_planter1', 43, 95),
        ('pf_stonebench', 28, 97), ('pf_stonebench', 43, 97),
        ('pf_signpost', 31, 53),    # Chase Crossroad Sign (base 31,54)
        ('pf_signpost', 31, 114),   # South Briarway Welcome Sign (base 31,115)
        ('fw_brazier', 26, 95),     # Wayfarer's Rest Brazier (base 26,96)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    canopy_mask = np.zeros((H, W), dtype=bool)
    canopy_mask[:, 0:13] = True
    canopy_mask[:, W - 13:W] = True
    canopy_mask[0:6, 0:26] = True
    canopy_mask[0:6, 46:W] = True
    canopy_mask[H - 6:H, 0:30] = True
    canopy_mask[H - 6:H, 42:W] = True
    canopy_mask &= (~road_mask) & (~grass_mask) & (~m.cliff) & (m.ht >= 1)
    canopy_mask[53:64, 0:15] = False
    canopy_mask[20:28, 9:16] = False
    _fill_canopy(m, W, H, canopy_mask, rng,
                 trees=('tr_pink', 'nt_blossom', 'tr_oak', 'tr_oak2', 'nt_olive'), step_x=2, step_y=2)

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road_mask) & (~grass_mask) & (~canopy_mask) & (m.cls != 'w')
    open_mask[18:29, 9:17] = False
    open_mask[50:66, 26:46] = False
    _scatter_canopy_accents(
        m, W, H, rng, open_mask,
        ('nt_azalea0', 'nt_azalea1', 'nt_azalea2', 'tr_pink', 'nt_blossom', 'nt_shrub0', 'nt_shrub1'),
        count=105,
    )

    tex = [P1('gr_clover0'), P1('gr_clover1'), P1('gr_tuft0'), P1('gr_tuft1'), P1('nt_fern0'), P1('nt_fern1')]
    _dress_ground_natural(m, W, H, tex, rng, road_mask, prob=0.66,
                          exclude_rects=[(28, 0, 44, 14), (0, 53, 10, 63), (31, 112, 41, 119)])

    Lr = RC.resolve(m.L, TID_CITY).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _seal_cutoff_protected(Lr, TID_CITY, (36, 4), rng)

    key_pads = [(36, 4), (36, 0), (36, 116), (36, 119), (2, 58), (0, 58), (12, 25), (11, 24)]
    _clear_pads_safe(Lr, W, H, key_pads, m=m, radius=1)

    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_CITY,
        building_rects=bldgs,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=bridges,
        avoid_pts=key_pads,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        bridge_shadows=True,
        prop_shadows=False,
    )
    print(f'  [693 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 6. Events: Live Warps, Secret Gardeners' Door, 4 Verified PBS Trainers (incl. Hans & Gretl!) & Milestones ---
    E = []
    # LIVE Bidirectional Warps!
    P6A._warp_strip(E, 'North to Verdance Kingsgate Barbican', [(x, 0) for x in range(34, 39)], 284, 19, 20, 'up', se='Door exit')
    P6A._warp_strip(E, 'South to Prism Falls', [(x, 119) for x in range(34, 39)], 681, 38, 3, 'down', se='Door exit')
    P6A._warp_strip(E, 'West Gate to The Royal Chase', [(0, y) for y in range(56, 61)], 682, 81, 32, 'left', se='Door exit')

    # CANON SECRET: "A gardeners' door in the hedge to the Royal Chase's back fence" (`S827` + Live Shortcut!)
    hedge_rb = (
        f'if !$game_switches[{S_HEDGE_DOOR_693}]\n'
        '  pbMessage(_INTL("Tucked flush behind the clipped rose-briars sits a mossy oak gardeners\' door — unlocked on a brass latch! Beneath its sill rests a forgotten pruning satchel."))\n'
        '  pbReceiveItem(:MIRACLESEED)\n'
        '  pbReceiveItem(:BIGROOT)\n'
        f'  $game_switches[{S_HEDGE_DOOR_693}] = true\n'
        'end\n'
        'if pbConfirmMessage(_INTL("Slip through the gardeners\' hedge door to the back fence of The Royal Chase?"))\n'
        '  pbSEPlay("Door enter", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 682\n'
        '    $game_temp.player_new_x = 81\n'
        '    $game_temp.player_new_y = 14\n'
        '    $game_temp.player_new_direction = 4\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': "Gardeners' Hedge Door (Secret)", 'at': [11, 24],
        'pages': [{'trigger': 'action', 'commands': [{'script': hedge_rb}]}],
    })

    # ALL 4 VERIFIED PBS TRAINERS FOR MAP 693 (`pbs/trainers.txt`!)
    E.append(P6B._trainer_event(
        'Lady Rosamund', [38, 92], 'trainer_LADY', 'left', 'LADY', 'Rosamund',
        'Rosamund: Welcome to the Queen\'s Briarway! Do observe courtly form — and do try to keep up!',
        'Rosamund: One does not lose on the royal road. One is merely delayed.',
        field='FAIRY_TALE', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Gentleman Godfrey', [34, 71], 'trainer_GENTLEMAN', 'right', 'GENTLEMAN', 'Godfrey',
        'Godfrey: Thirty winters clipping Elowen\'s briar walls by hand! Let\'s see if your team\'s as sharp as my shears!',
        'Godfrey: I clip the briars for the Queen. You\'ve clipped me.',
        field='FAIRY_TALE', sight=4,
    ))
    # Double Battle: TWINS Hans & Gretl (canon Fairy-Tale breadcrumb gag!)
    E.append(P6B._trainer_event(
        'Twins Hans & Gretl', [50, 96], 'trainer_TWINS', 'left', 'TWINS', 'Hans & Gretl',
        'Hans: Look, Gretl — someone followed our briar-cake trail! Gretl: Then they owe us a double battle!',
        'Hans: The crumbs! Gretl: You ATE the crumbs.',
        field='FAIRY_TALE', sight=3,
    ))
    E.append(P6B._trainer_event(
        'Ace Trainer Aveline', [38, 22], 'trainer_COOLTRAINER_F', 'left', 'COOLTRAINER_F', 'Aveline',
        'Aveline: Only a few furlongs left to Verdance\'s Kingsgate. Show me you\'re ready to stand before the Court!',
        'Aveline: The Kingsgate\'s ahead. Mind your manners and your flank.',
        field='FAIRY_TALE', sight=4,
    ))

    # Royal Milestones, Rest NPC, Chase Gatekeeper & Followers
    E.append(P6A._medic_npc(
        'Briarway Tea-Porter', [28, 96], 'NPC 20', 'right',
        'Tea-Porter: Walking up from Prism Falls? Have a cup of rosehip cordial by the brazier while your Pokémon rest!',
        'Tea-Porter: Sweet as Verdance honey! Watch for the Twins\' crumb trail on the eastern bend.',
    ))
    E.append(P6A._npc('Royal Chase Gatekeeper', [11, 56], 'NPC 14', 'down', [
        'Gatekeeper: West through the briar-arch lies The Royal Chase — Queen Maelis\'s hunting wood, opened to all trainers of late.',
        'Gatekeeper: Rumour says the Queen\'s Keeper of Small Creatures is frantic over six escaped Scatterbugs inside!',
    ]))
    E.append(P6A._follower('Hedge Ribombee', [25, 69], 'RIBOMBEE', 'right',
                           'Ribombee dusts golden pollen along the clipped rose-briar hedges beside the clippers\' lodge!'))
    E.append(P6A._follower('Garden Comfey', [45, 25], 'COMFEY', 'down',
                           'Comfey weaves a fragrant ring of pink briar-blossoms in the sunlit parterre!'))

    # 4 Royal Milestones + Signs + Collectibles
    E.append(P6A._sign('Royal Milestone I', [31, 13],
                       'ROYAL MILESTONE I — "One furlong to Verdance\'s Kingsgate. Clipped by the Crown since the First Monarch."'))
    E.append(P6A._sign('Royal Milestone II', [41, 42],
                       'ROYAL MILESTONE II — "Half-league to the Kingsgate. ← West Turning: The Royal Chase."'))
    E.append(P6A._sign('Royal Milestone III', [31, 75],
                       'ROYAL MILESTONE III — "Briar Terrace. Mind the thorny crowns; leave no lantern unlit."'))
    E.append(P6A._sign('Royal Milestone IV', [41, 103],
                       'ROYAL MILESTONE IV — "One league from Prism Falls. Tread the Briarway in peace."'))
    E.append(P6A._sign('Briarway Crossroad Sign', [31, 54],
                       'THE BRIARWAY — ↑ Verdance (Kingsgate Barbican) · ← The Royal Chase · ↓ Prism Falls.'))
    E.append(P6A._sign('South Briarway Sign', [31, 115],
                       'THE BRIARWAY — Royal Road of Elowen. Hedged by the First Monarch and clipped ever since.'))
    E.append(P6A._item_ball([52, 23], 'FAIRYFEATHER', 'Item 693 FairyFeather'))
    E.append(P6A._item_ball([20, 46], 'SHINYSTONE', 'Item 693 ShinyStone'))
    E.append(P6A._item_ball([53, 70], 'HYPERPOTION', 'Item 693 HyperPotion'))
    E.append(P6A._hidden_item([53, 92], 'RARECANDY', 'Hidden 693 RareCandy'))

    P6A._seal_cells(Lr, TID_CITY, [(31, 13), (41, 42), (31, 75), (41, 103), (31, 54), (31, 115), (26, 96), (11, 24)])
    _verify_no_walkable_water(Lr, TID_CITY, '693 The Briarway')
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_CITY, E, start=(36, 4), label='693 The Briarway',
        check_rubric=True, outdoor=True,
        must_be_clear=[(36, 4), (36, 0), (36, 116), (36, 119), (2, 58), (0, 58), (12, 25)],
    )

    spec = {
        'id': 693,
        'name': 'The Briarway',
        'parent': 280,
        'bgm': 'Route 1',
        'map_audio': {'bgm': 'Route - Elowen', 'bgs': ''},
        'field': 'FAIRY_TALE',
        'tone': [8, 4, 2, 0],
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_693,
            'BattleBack': 'forest',
        },
        'biome': 'route',
        'rubric': True,
        'tileset': TID_CITY,
        'events': E,
    }
    P6A._write_spec(693, Lr, spec, '693_the_briarway.yaml',
                    '# GENERATED by mapgen/layouts/batch6h_elowen_royal_way.py (Batch 6H): 693 The Briarway (72x120, TS 55, :FAIRY_TALE, live <-> 284/681/682).\n')
    return Lr


# =================================================================================================
# 3. MAP 682 — THE ROYAL CHASE (84x64, TS 53 PF Rejuv Wild, Royal Hunting Reserve, :MEADOW)
#    LIVE WARPS:
#      - East Main Gate       (83, 30..34) <-> 693 The Briarway (2, 58, right)
#      - East Back-Fence Gate (83, 12..15) <-> 693 Gardeners' Door (12, 25, right)
#      - North Bridleway      (40..44, 0)  <-> 700 The Hart's Run (16, 67, up)
# =================================================================================================
def build_682():
    """The Royal Chase: Grand 84x64 royal hunting reserve west of The Briarway.
    Features the NW Ruined Royal Hunting Lodge (SCEPTILITE + Queen Maelis's Crown & Gerald),
    Central Fishpond Copse hosting Canon Cameo #4 MELIA (Rejuvenation) + Togekiss 'Hapi' (S184),
    EL_GERALD 6-Scatterbug hide-and-seek (S828), and ALL 3 verified PBS trainers (Gawain, Roderick, Odila)!"""
    W, H = 84, 64
    rng = random.Random(68201)
    kdict = {1: 'sh5_h6', 2: 'rw5_h6', 'default': 'sh5_h6'}
    m = K.RMap(W, H, TID_WILD, seed=68201, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'd': ('Dirt', 'rejuvenation'),
        'g': ('Gravel(G)', 'rejuvenation'),
        's': ('DirtDark', 'rejuvenation'),
    }

    # --- 1. Sculpted 2-Tier Hunting-Wood Topography (5-Row Mossy Lodge Bluff!) ---
    #   ht=2: NW Ruined Royal Hunting Lodge Promontory (`x=8..35, y=6..24`) & NE Back-Fence Meadow (`x=56..83, y=6..21`)
    #   ht=1: Central Fishpond Copse, East Keeper's Gatehouse & Southern Deer Glades!
    m.ht[:] = 1
    m.ht[6:25, 8:36] = 2      # NW Ruined Hunting Lodge Bluff (`ylip=24`)
    m.ht[6:21, 56:84] = 2     # NE Back-Fence Paddock Terrace (receives `693` Secret Hedge Door at `(81, 14)`!)
    m.ht[42:56, 8:26] = 2     # SW Stag-Watch Overlook Knoll (`ylip=55`)

    # 5-Row Timber & Stone Reserve Stairs!
    m.stairs(20, 24, w=5, n=5, c='d')   # NW Hunting Lodge Stair (`ylip=24 -> lands y=29`)
    m.stairs(64, 20, w=5, n=5, c='d')   # NE Back-Fence Paddock Stair (`ylip=20 -> lands y=25`)
    m.stairs(15, 55, w=4, n=5, c='d')   # SW Stag-Watch Knoll Stair (`ylip=55 -> lands y=60`)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Central Fishpond Copse (Melia's Clearing!) — Surfable `RJ Still water` (0 walkable water!) ---
    pond_mask = np.zeros((H, W), dtype=bool)
    pond_mask[31:45, 33:55] = True
    pond_mask[31:34, 33:37] = False
    pond_mask[42:45, 51:55] = False
    # Carve central Fishpond Copse Willow Island (`x=39..49, y=34..42`) joined by twin timber footbridges!
    pond_mask[34:42, 39:50] = False
    pond_mask &= (~m.cliff)
    P6A._paint_auto_mask(m, pond_mask, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[pond_mask] = 0

    # --- 3. Winding Royal Hunting Bridleways & Paddock Paths ---
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[30:35, 55:84] = True      # East Main Royal Gate -> Keeper's Yard (`(81, 32)` spotless!)
    road_mask[25:33, 52:70] = True      # North-East Crossing
    road_mask[11:20, 62:84] = True      # NE Back-Fence Gardeners' Paddock (`(81, 14)` spotless!)
    road_mask[0:32, 40:45] = True       # North Bridleway to `700 The Hart's Run` (`(42, 3)` spotless!)
    road_mask[26:32, 18:56] = True      # Central Lodge-to-Gate Bridleway
    road_mask[18:25, 17:32] = True      # NW Hunting Lodge Terrace Courtyard
    road_mask[36:40, 26:60] = True      # Fishpond Copse Twin-Bridge Crossing!
    road_mask[30:56, 26:31] = True      # West Reserve Loop
    road_mask[46:52, 26:64] = True      # South Deer-Park Track
    road_mask[56:61, 13:30] = True      # SW Knoll Stair Loop

    drt_t = K.V('Dirt', 'rejuvenation') + NB2AUTO[255]
    grv_t = K.V('Gravel(G)', 'rejuvenation') + NB2AUTO[255]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w':
                continue
            if road_mask[y, x]:
                m.L[0, y, x] = grv_t if (m.ht[y, x] >= 2 or (39 <= x <= 49 and 34 <= y <= 41)) else drt_t
                m.L[1, y, x] = 0

    bridges = [
        P6A._paint_bridge_h(m, 32, 39, 36, 39, style='fw'),  # West Bridge into Melia's Fishpond Copse!
        P6A._paint_bridge_h(m, 49, 55, 36, 39, style='fw'),  # East Bridge into Melia's Fishpond Copse!
    ]

    # --- 4. Lush Safari Reserve Deer-Glades (`[682]` Land Encounters!) ---
    grass_rects = [
        (47, 8, 54, 21), (59, 38, 72, 45),
        (33, 52, 54, 58), (11, 33, 23, 39),
        (11, 45, 22, 52), (57, 52, 71, 58),
    ]
    _paint_grass_patches(m, grass_rects)
    grass_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in grass_rects:
        grass_mask[y0:y1 + 1, x0:x1 + 1] = True

    # --- 5. Hero Architecture: Ruined Hunting Lodge, Keeper's Lodge, Kennels & Dense 3-4 Row Forest ---
    bldgs = []
    # NW HERO LANDMARK: The Old Royal Hunting Lodge (`sh_big` 11x12 at `(13, 8)` + Caretaker Shed `sh_small` 4x6)!
    P6A._stamp_into(m, W, H, 'sh_big', 13, 8, solid=True, top_rows=3, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'sh_small', 28, 12, solid=True, top_rows=2, record_bldg=bldgs)
    # East Gate Keeper's Lodge (`sh_cot` 8x7) & Royal Hounds Kennel (`pf_hounds` 4x5)
    P6A._stamp_into(m, W, H, 'sh_cot', 70, 22, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'pf_hounds', 60, 27, solid=True, top_rows=2, record_bldg=bldgs)
    # North Chase Arch framing the Hart's Run Bridleway
    P6A._stamp_into(m, W, H, 'sh_arch', 39, 3, solid=True, top_rows=2, record_bldg=bldgs)

    # Reserve Details: Warm Stones (Doris), Hayrick (Bramwell), Crown Stand (Gerald), Lanterns & Benches!
    for nm, px, py in (
        ('pf_hayrick', 69, 13),       # Scatterbug #3 Bramwell hides by the Back-Fence Hayrick!
        ('nt_stonering', 15, 47),     # Warm Stones on SW Knoll (Scatterbug #1 Doris!)
        ('pf_stonebench', 42, 34),    # Melia's Fishpond Copse Bench!
        ('pf_lantern', 77, 29), ('pf_lantern', 77, 35),
        ('pf_lantern', 40, 26), ('pf_lantern', 45, 26),
        ('pf_lantern', 18, 20), ('pf_lantern', 26, 20),
        ('pf_signpost', 76, 34),      # Royal Chase Welcome Sign (base 76,35)
        ('pf_signpost', 39, 8),       # North Hart's Run Bridleway Sign (base 39,9)
        ('fw_brazier', 68, 29),       # Keeper's Warm Brazier (base 68,30)
        ('pf_wagon', 65, 36),
        ('pf_well', 35, 25),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    # Dense 3-4 Row Overlapping Royal Hunting-Wood Perimeter Canopy
    canopy_mask = np.zeros((H, W), dtype=bool)
    canopy_mask[0:6, :] = True
    canopy_mask[H - 6:H, :] = True
    canopy_mask[:, 0:8] = True
    canopy_mask[:, W - 7:W] = True
    canopy_mask &= (~road_mask) & (~grass_mask) & (~m.cliff) & (m.ht >= 1)
    canopy_mask[28:37, 74:84] = False  # East Main Gate clear!
    canopy_mask[10:18, 74:84] = False  # East Back-Fence Gate clear!
    canopy_mask[0:10, 38:47] = False   # North Bridleway clear!
    _fill_canopy(m, W, H, canopy_mask, rng,
                 trees=('tr_oak', 'tr_oak2', 'nt_olive', 'nt_lime', 'nt_pine_a', 'nt_blossom'), step_x=2, step_y=2)

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road_mask) & (~grass_mask) & (~canopy_mask) & (m.cls != 'w')
    open_mask[33:43, 38:51] = False    # Keep Melia's Fishpond Copse Island clean!
    open_mask[16:25, 11:34] = False    # Keep Hunting Lodge front porch clean!
    _scatter_canopy_accents(
        m, W, H, rng, open_mask,
        ('tr_oak', 'nt_olive', 'nt_azalea0', 'nt_azalea1', 'nt_shrub0', 'nt_boulder'),
        count=72,
    )

    tex = [P1('gr_clover0'), P1('gr_clover1'), P1('gr_tuft0'), P1('gr_tuft1'), P1('nt_fern0'), P1('nt_fern1')]
    _dress_ground_natural(m, W, H, tex, rng, road_mask, prob=0.60,
                          exclude_rects=[(75, 29, 83, 35), (75, 11, 83, 17), (39, 0, 45, 8), (39, 34, 49, 41)])

    Lr = RC.resolve(m.L, TID_WILD).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _seal_cutoff_protected(Lr, TID_WILD, (81, 32), rng)

    key_pads = [(81, 32), (83, 32), (81, 14), (83, 14), (42, 3), (42, 0), (44, 37), (19, 20), (24, 20)]
    _clear_pads_safe(Lr, W, H, key_pads, m=m, radius=1)

    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_WILD,
        building_rects=bldgs,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=bridges,
        avoid_pts=key_pads,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        bridge_shadows=True,
        prop_shadows=False,
    )
    print(f'  [682 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 6. Events: Live Warps, SCEPTILITE, MELIA CAMEO, EL_GERALD 6-Scatterbug Hunt, 3 Verified PBS Trainers! ---
    E = []
    P6A._warp_strip(E, 'East Main Gate to The Briarway', [(83, y) for y in range(30, 35)], 693, 2, 58, 'right', se='Door exit')
    P6A._warp_strip(E, 'East Back-Fence Gate to Briarway Hedge', [(83, y) for y in range(12, 16)], 693, 12, 25, 'right', se='Door exit')
    P6A._warp_strip(E, "North Bridleway to The Hart's Run", [(x, 0) for x in range(40, 45)], 700, 16, 67, 'up', se='Door exit')

    # CANON MEGA STONE: SCEPTILITE (`design/TRIAL_EVENTS.yaml` — mantel of the ruined hunting lodge, Object ball, badges >= 8!)
    E.append(_mega_stone_event(
        'Mega Stone: SCEPTILITE', [16, 20], 'SCEPTILITE', badge_req=8, hidden=False,
        msg_locked='A deep emerald Mega Stone sits on the ruined hunting lodge mantel... (Requires 8 Warden Seals.)',
    ))

    # CANON CAMEO #4: "What Are You For?" — MELIA (Rejuvenation) at the Fishpond Copse (`CAMEOS.md` §4, `S184`!)
    melia_rb = (
        f'if $game_switches[{S_POSTGAME}] && $game_switches[{S_CAMEO_MELIA}]\n'
        '  pbMessage(_INTL("Melia: Champion of the Accord! Hapi has been twitching her wings ever since we heard — care for an all-out post-game rematch?"))\n'
        '  if pbConfirmMessage(_INTL("Challenge Melia (Rematch)?"))\n'
        '    if defined?(Prismfall) && Prismfall.respond_to?(:cameo_battle)\n'
        '      Prismfall.cameo_battle(:FESTIVAL_MELIA, "Melia", 2)\n'
        '    else\n'
        '      TrainerBattle.start(:FESTIVAL_MELIA, "Melia", 2)\n'
        '    end\n'
        '  end\n'
        f'elsif $game_switches[{S_CAMEO_MELIA}]\n'
        '  pbMessage(_INTL("Melia: Don\'t forget what I asked, alright? Everyone keeps telling you what you\'re FOR. Make sure the answer is yours."))\n'
        'else\n'
        '  pbMessage(_INTL("Melia: Hey! Sorry — the Queen\'s huntsmen thought I was poaching, just because Hapi flew down to look at the pond!"))\n'
        f'  if $game_switches[{S_CAMEO_VENAM}]\n'
        '    pbMessage(_INTL("Melia: Wait — you MET Venam?! Down in some toxic caverns, and she made it home safe?! Oh, thank goodness... that sounds SO like her."))\n'
        '  else\n'
        '    pbMessage(_INTL("Melia: I\'m looking for a friend of mine who fell through a sewer back home. Purple hair, terrible temper, big heart — let me know if you spot her."))\n'
        '  end\n'
        '  pbMessage(_INTL("Melia: I saw Juno\'s confirmation in Verdance from the crowd. Everyone keeps telling you what you\'re FOR. Have you decided yet? Let\'s find out in a battle!"))\n'
        '  if pbConfirmMessage(_INTL("Battle Melia by the fishpond?"))\n'
        '    won = (defined?(Prismfall) && Prismfall.respond_to?(:cameo_battle)) ? Prismfall.cameo_battle(:FESTIVAL_MELIA, "Melia", 1) : TrainerBattle.start(:FESTIVAL_MELIA, "Melia", 1)\n'
        '    if won\n'
        f'      $game_switches[{S_CAMEO_MELIA}] = true\n'
        '      pbMessage(_INTL("Melia: Haha — yeah, I think you DO know who you are! Take this Fairy Feather from Hapi and me!"))\n'
        '      pbReceiveItem(:FAIRYFEATHER)\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Melia', 'at': [44, 36],
        'pages': [{'graphic': {'sprite': 'MELIA', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': melia_rb}]}],
    })
    E.append(P6A._follower('Hapi (Togekiss)', [45, 36], 'TOGEKISS', 'down',
                           'Hapi the Togekiss trills brightly at your badge case and flutters round Melia\'s shoulder!'))

    # CANON QUEST: "GERALD" (`EL_GERALD`) + "THE ROYAL WE" COMEDY BEAT (`S828`)!
    keeper_rb = (
        f'if $game_switches[{S_GERALD_682}]\n'
        '  pbMessage(_INTL("Keeper of Small Creatures: Gerald\'s four-page file has been dispatched to your satchel — do read page three regarding warm stones!"))\n'
        'else\n'
        '  pbMessage(_INTL("Keeper of Small Creatures: Disaster! Queen Maelis\'s six named Scatterbugs have escaped into the Royal Chase — and Gerald\'s personality file is FOUR PAGES LONG!"))\n'
        '  pbMessage(_INTL("Keeper: Doris likes warm stones on the south-west knoll; Percival despises blue flowers; Bramwell nests by the north-east hayrick; Milly likes honey-bushes; Barnaby watches the fishpond."))\n'
        '  pbMessage(_INTL("Keeper: As for Gerald himself... check the Queen\'s spare crown-stand up on the ruined hunting lodge porch!"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': "Queen's Keeper of Small Creatures", 'at': [72, 30],
        'pages': [{'graphic': {'sprite': 'NPC 14', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': keeper_rb}]}],
    })
    # Five field Scatterbugs (flavour hide-and-seek hints) + #6 GERALD on the Hunting Lodge Porch!
    for sname, scoord, sline in (
        ('Scatterbug Doris', [16, 49], 'Doris the Scatterbug is sunbathing blissfully on the warm stones! She gives a tiny royal nod and flutters back toward the Keeper.'),
        ('Scatterbug Percival', [57, 29], 'Percival the Scatterbug sits defiantly beside a yellow azalea, glaring at every blue flower in sight!'),
        ('Scatterbug Bramwell', [70, 15], 'Bramwell the Scatterbug pops out of the dry hayrick with a piece of straw balanced like a sceptre!'),
        ('Scatterbug Milly', [31, 49], 'Milly the Scatterbug is humming softly in a honey-clover clump!'),
        ('Scatterbug Barnaby', [41, 40], 'Barnaby the Scatterbug watches the ripples on the fishpond with immense dignity.'),
    ):
        E.append(P6A._follower(sname, scoord, 'SCATTERBUG', 'down', sline))

    gerald_rb = (
        f'if $game_switches[{S_GERALD_682}]\n'
        '  pbMessage(_INTL("The Queen\'s gilded crown-stand sits empty on the hunting lodge porch. Page three of Gerald\'s file reads: \'Prefers warm limestone and polite company.\'"))\n'
        'else\n'
        '  pbMessage(_INTL("Peeking out from inside Queen Maelis\'s ceremonial hunting crown on its porch stand is a single profoundly dignified Scatterbug — GERALD!"))\n'
        '  pbMessage(_INTL("\\\\pf[MAELIS,neutral]Queen Maelis (passing on horseback): Ah. Gerald. And you have found all six of Our small creatures."))\n'
        '  if pbConfirmMessage(_INTL("Return Gerald to Queen Maelis? (No = Keep Gerald\'s favour)"))\n'
        '    pbMessage(_INTL("\\\\pf[MAELIS,neutral]Maelis: ...Hm. Well. Thank you. We shall remember this. Take this Shiny Stone and Nugget with the Crown\'s thanks."))\n'
        '    pbReceiveItem(:SHINYSTONE)\n'
        '    pbReceiveItem(:NUGGET)\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[MAELIS,neutral]Maelis: Then Gerald has chosen. We shall have his file sent on. All four pages. You\'ll want to read page three in particular — it concerns warm stones."))\n'
        '    pbReceiveItem(:SHINYSTONE)\n'
        '    pbReceiveItem(:SILVERPOWDER)\n'
        '  end\n'
        f'  $game_switches[{S_GERALD_682}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': "Gerald (Queen's Crown Stand)", 'at': [24, 19],
        'pages': [{'graphic': {'sprite': 'Followers/SCATTERBUG', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': gerald_rb}]}],
    })

    # ALL 3 VERIFIED PBS TRAINERS FOR MAP 682 (`pbs/trainers.txt`!)
    E.append(P6B._trainer_event(
        'Tamer Gawain', [28, 34], 'trainer_TAMER', 'right', 'TAMER', 'Gawain',
        'Gawain: For three centuries only the Crown rode the Chase. Now it\'s open — let\'s test your mettle on its turf!',
        'Gawain: The Chase was a king\'s hunting ground. Today I was the quarry.',
        field='MEADOW', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Ranger Roderick', [56, 48], 'trainer_POKEMONRANGER_M', 'up', 'POKEMONRANGER_M', 'Roderick',
        'Roderick: Ranger check! No snares, no nets — only fair Pokémon battles inside the Royal Chase!',
        'Roderick: No snares in the reserve. No mercy either, I see.',
        field='MEADOW', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Breeder Odila', [62, 16], 'trainer_POKEMONBREEDER', 'right', 'POKEMONBREEDER', 'Odila',
        'Odila: Came through the gardeners\' back fence? Splendid! My meadow team loves a surprise visitor!',
        'Odila: They\'re all the Queen\'s, on paper. They\'ve never read the paper.',
        field='MEADOW', sight=4,
    ))

    # Reserve Medic, Wild Deer Followers, Signs & Collectibles
    E.append(P6A._medic_npc(
        'Chase Game-Warden', [67, 30], 'NPC 06', 'down',
        'Game-Warden: Rest beside the kennel hearth any time, traveller — I\'ll patch your team right up!',
        'Game-Warden: Good hunting — with Poké Balls only, mind you!',
    ))
    E.append(P6A._follower('Chase Stantler', [36, 48], 'STANTLER', 'right',
                           'A proud Stantler raises its antlers in the dappled hunting-wood sunlight.'))
    E.append(P6A._follower('Chase Sawsbuck', [52, 24], 'SAWSBUCK', 'left',
                           'Sawsbuck grazes calmly along the mossy royal glade, blossoms woven through its antlers.'))

    E.append(P6A._item_ball([12, 22], 'LEAFSTONE', 'Item 682 LeafStone'))
    E.append(P6A._item_ball([20, 51], 'SILKSCARF', 'Item 682 SilkScarf'))
    E.append(P6A._item_ball([73, 49], 'ULTRABALL', 'Item 682 UltraBall'))
    E.append(P6A._hidden_item([46, 39], 'BIGROOT', 'Hidden 682 BigRoot'))
    E.append(P6A._sign('Royal Chase Welcome Sign', [76, 35],
                       'THE ROYAL CHASE — Queen Maelis\'s Reserve (Opened by Royal Charter). ↑ The Hart\'s Run · → The Briarway · ↖ Old Hunting Lodge.'))
    E.append(P6A._sign('North Bridleway Sign', [39, 9],
                       '↑ THE HART\'S RUN — Royal Hunt Bridleway (North-West toward The Hoarwood & Isenmar).'))

    P6A._seal_cells(Lr, TID_WILD, [(76, 35), (39, 9), (68, 30)])
    _verify_no_walkable_water(Lr, TID_WILD, '682 The Royal Chase')
    PG.guard(Lr, TID_WILD, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_WILD, E, start=(81, 32), label='682 The Royal Chase',
        check_rubric=True, outdoor=True,
        must_be_clear=[(81, 32), (83, 32), (81, 14), (83, 14), (42, 3), (42, 0), (44, 37), (17, 20), (24, 20)],
    )

    spec = {
        'id': 682,
        'name': 'The Royal Chase',
        'parent': 693,
        'bgm': 'Route 1',
        'map_audio': {'bgm': 'Route - Elowen', 'bgs': ''},
        'field': 'MEADOW',
        'tone': [4, 6, -4, 0],
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_682,
            'BattleBack': 'forest',
        },
        'biome': 'route',
        'rubric': True,
        'tileset': TID_WILD,
        'events': E,
    }
    P6A._write_spec(682, Lr, spec, '682_the_royal_chase.yaml',
                    '# GENERATED by mapgen/layouts/batch6h_elowen_royal_way.py (Batch 6H): 682 The Royal Chase (84x64, TS 53, :MEADOW, Melia cameo + EL_GERALD).\n')
    return Lr


# =================================================================================================
# 4. MAP 698 — HOLLOW SANCTUARY (56x48, TS 53 PF Rejuv Wild, Secluded Sanctuary Grove, :SILKWOOD)
#    LIVE WARPS:
#      - South Root-Curtain Passage (26..29, 47) -> 685 Grudgestone Quarry B1F (27, 12, down)
#      - East Root-Arch Passage     (55, 22..26) <-> 703 Gossamer Heartwood (3, 30, right)
# =================================================================================================
def build_698():
    """Hollow Sanctuary: Secluded 56x48 sunken Gossamer root-cathedral refuge grove hidden behind
    Grudgestone Quarry B1F's Hanging Root Curtain and linked east to Gossamer Heartwood (703).
    Hosts Canon Ch10 Brother Wick early Hymn verse (S829), Ancient Root Shrine (S830), Quiet
    Herb-Healer, Hollow Runner, and rescued Pokémon followers."""
    W, H = 56, 48
    rng = random.Random(69801)
    kdict = {1: 'sh5_h6', 2: 'rw5_h6', 'default': 'sh5_h6'}
    m = K.RMap(W, H, TID_WILD, seed=69801, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'd': ('Dirt', 'rejuvenation'),
        'g': ('Gravel(G)', 'rejuvenation'),
        's': ('DirtDark', 'rejuvenation'),
    }

    # --- 1. Sunken Amphitheatre Sanctuary Basin (5-Row Mossy Ring-Cliffs framing `pf_g_elder`!) ---
    m.ht[:] = 1
    # Upper Sanctuary Elder-Root Terrace (`ht=2`, `x=14..42, y=6..21`) + Scenic Rim Overlooks!
    m.ht[5:22, 13:43] = 2
    m.ht[0:7, :] = 2
    m.ht[0:18, 0:13] = 2
    m.ht[0:18, 43:56] = 2
    m.ht[30:42, 0:11] = 2
    m.ht[30:42, 45:56] = 2

    # Central Grand 5-Row Root-Sanctuary Stairway (`x=25..30, ylip=21 -> lands y=26`)!
    m.stairs(25, 21, w=6, n=5, c='d')

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Twin Tranquil Sanctuary Dew-Pools (`RJ Still water`, 0 walkable water!) ---
    pond_mask = np.zeros((H, W), dtype=bool)
    pond_mask[28:36, 13:22] = True        # West Sanctuary Reflecting Pool
    pond_mask[28:36, 34:43] = True        # East Sanctuary Reflecting Pool
    pond_mask &= (~m.cliff)
    P6A._paint_auto_mask(m, pond_mask, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[pond_mask] = 0

    # --- 3. Soft Mossy Sanctuary Paths & Flagstone Elder-Tree Dais ---
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[25:48, 25:31] = True        # South Quarry Root-Curtain Path -> Sanctuary Plaza
    road_mask[22:27, 25:56] = True        # East Root-Arch Path to `703 Gossamer Heartwood` (`(53, 24)` spotless!)
    road_mask[16:22, 19:37] = True        # Upper Elder-Root Sanctuary Dais (Brother Wick!)
    road_mask[36:41, 14:43] = True        # Lower Refuge Cabin Walk
    road_mask[24:38, 22:34] = True        # Central Lantern Courtyard

    grv_t = K.V('Gravel(G)', 'rejuvenation') + NB2AUTO[255]
    drt_t = K.V('Dirt', 'rejuvenation') + NB2AUTO[255]
    plaza_pair = (P1('lm_plaza0'), P1('lm_plaza1'))
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w':
                continue
            if 22 <= x <= 33 and 16 <= y <= 21:
                m.L[0, y, x] = plaza_pair[(x + y) % 2]
            elif road_mask[y, x]:
                m.L[0, y, x] = grv_t if m.ht[y, x] >= 2 else drt_t
                m.L[1, y, x] = 0

    # --- 4. Hero Architecture: Colossal `pf_g_elder`, Silkwood Refuge Cabins, Silk Curtains & Glowing Lanterns ---
    bldgs = []
    # HERO CENTERPIECE: Colossal Hollow Elder Tree (`pf_g_elder` 12x12 at `(22, 4)`!)
    P6A._stamp_into(m, W, H, 'pf_g_elder', 22, 4, solid=True, top_rows=9)
    # Flanking Ancient Silkwood Trees (`pf_g_tree4p` 6x7)
    P6A._stamp_into(m, W, H, 'pf_g_tree4p', 14, 9, solid=True, top_rows=5)
    P6A._stamp_into(m, W, H, 'pf_g_tree4p', 36, 9, solid=True, top_rows=5)
    # Two Sheltered Timber Refuge Cabins (`sh_cot` 8x7 & `sh_help` 7x7) on the Lower Courtyard
    P6A._stamp_into(m, W, H, 'sh_cot', 13, 37, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'sh_help', 36, 37, solid=True, top_rows=2, record_bldg=bldgs)

    # Luminous Silk-Lanterns, Ancient Root Shrine, Silk Strands, Glowing Fungi & Rest Brazier!
    for nm, px, py in (
        ('pf_shrine', 20, 17),        # Ancient Root Sanctuary Shrine (`S830`, base 20,19!)
        ('pf_glow', 23, 19), ('pf_glow', 32, 19),
        ('pf_glow', 22, 28), ('pf_glow', 32, 28),
        ('pf_glow', 23, 41), ('pf_glow', 32, 41),
        ('pf_p_lantern', 18, 25), ('pf_p_lantern', 35, 25),
        ('pf_p_strand_p', 19, 14), ('pf_p_strand_w', 35, 14),
        ('pf_p_silk', 22, 44), ('pf_p_silk', 32, 44),
        ('pf_p_web', 47, 20),
        ('pf_lantern', 24, 24), ('pf_lantern', 31, 24),
        ('pf_lantern', 49, 21), ('pf_lantern', 49, 27),
        ('pf_stonebench', 23, 32), ('pf_stonebench', 31, 32),
        ('fw_brazier', 33, 39),       # Warm Sanctuary Rest Brazier (base 33,40!)
        ('pf_signpost', 24, 43),      # South Root-Curtain Sign (base 24,44!)
        ('pf_signpost', 49, 25),      # East Heartwood Sign (base 49,26!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    # Dense 3-4 Row Overlapping Silkwood Canopy Perimeter
    canopy_mask = np.zeros((H, W), dtype=bool)
    canopy_mask[0:6, :] = True
    canopy_mask[H - 5:H, :] = True
    canopy_mask[:, 0:10] = True
    canopy_mask[:, W - 9:W] = True
    canopy_mask[5:18, 0:13] = True
    canopy_mask[5:18, 43:56] = True
    canopy_mask &= (~road_mask) & (~m.cliff) & (m.ht >= 1)
    canopy_mask[42:48, 24:32] = False  # South Root-Curtain exit clear!
    canopy_mask[20:28, 48:56] = False  # East Heartwood Root-Arch clear!
    _fill_canopy(m, W, H, canopy_mask, rng,
                 trees=('nt_teal_a', 'nt_teal_b', 'nt_tree_purp', 'tr_oak', 'nt_blossom'), step_x=2, step_y=2)

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road_mask) & (~canopy_mask) & (m.cls != 'w')
    open_mask[15:23, 18:38] = False
    open_mask[36:45, 19:37] = False
    _scatter_canopy_accents(
        m, W, H, rng, open_mask,
        ('nt_azalea1', 'nt_azalea2', 'nt_shrub0', 'nt_boulder', 'nt_pine_purp'),
        count=36,
    )

    tex = [P1('gr_clover0'), P1('gr_clover1'), P1('gr_tuft0'), P1('gr_tuft1'), P1('cv_fung0'), P1('cv_fung1')]
    _dress_ground_natural(m, W, H, tex, rng, road_mask, prob=0.84,
                          exclude_rects=[(24, 42, 31, 47), (48, 21, 55, 27), (21, 15, 34, 22), (31, 38, 36, 43)])
    for y in range(24, H - 3):
        for x in range(10, W - 5):
            if road_mask[y, x] and not m.cliff[y, x] and m.ht[y, x] >= 1 and m.L[1, y, x] == 0 and m.L[2, y, x] == 0:
                if not (24 <= x <= 31 and y >= 42) and not (x >= 48 and 21 <= y <= 27):
                    if rng.random() < 0.24:
                        m.L[1, y, x] = rng.choice((P1('gr_clover0'), P1('gr_clover1'), P1('gr_tuft0')))

    Lr = RC.resolve(m.L, TID_WILD).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _seal_cutoff_protected(Lr, TID_WILD, (27, 45), rng)

    key_pads = [(27, 45), (27, 47), (53, 24), (55, 24), (28, 19), (20, 20), (30, 38)]
    _clear_pads_safe(Lr, W, H, key_pads, m=m, radius=1)

    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_WILD,
        building_rects=bldgs,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=[],
        avoid_pts=key_pads,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        bridge_shadows=False,
        prop_shadows=False,
    )
    print(f'  [698 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]})')

    # --- 5. Events: Live Warps, Canon Brother Wick Early Hymn Verse, Ancient Root Shrine, Refuge NPCs ---
    E = []
    P6A._warp_strip(E, 'South Root-Curtain to Grudgestone Quarry B1F', [(x, 47) for x in range(26, 30)], 685, 27, 12, 'down', se='Door exit')
    P6A._warp_strip(E, 'East Root-Arch to Gossamer Heartwood', [(55, y) for y in range(22, 27)], 703, 3, 30, 'right', se='Door exit')

    # CANON CH10 HOLLOW STANDING BRANCH: BROTHER WICK (`WICK` — missing verse of Maren's Hymn early!)
    wick_rb = (
        f'if $game_switches[{S_WICK_HYMN_698}]\n'
        '  pbMessage(_INTL("\\\\pf[WICK,neutral]Brother Wick: Remember the seventh line when the choir falls silent, traveller: \'Not what was held, but what was let go.\' Rest here whenever the road grows loud."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[WICK,neutral]Brother Wick: You came through the root curtain. Good. The roots only part for folk who walk softly."))\n'
        '  pbMessage(_INTL("\\\\pf[WICK,neutral]Brother Wick: The Accord cut one verse out of Princess Maren\'s Hymn before they carved it in stone — the verse about returning what the Crown borrowed."))\n'
        '  pbMessage(_INTL("\\\\pf[WICK,neutral]Brother Wick: Listen closely: \'When the eight strings ache, slacken the peg; what breaks in the hand heals in the earth.\' Carry that with you into Verdance."))\n'
        '  pbMessage(_INTL("\\\\pf[WICK,neutral]Brother Wick: Take this Cleanse Tag and Leftovers from our stores. The Hollow remembers who stood by Nadir."))\n'
        '  pbReceiveItem(:CLEANSETAG)\n'
        '  pbReceiveItem(:LEFTOVERS)\n'
        f'  $game_switches[{S_WICK_HYMN_698}] = true\n'
        f'  $game_switches[{S_HOLLOW_SANC_OPEN}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Brother Wick (Hollow Sanctuary)', 'at': [28, 17],
        'pages': [{'graphic': {'sprite': 'WICK', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': wick_rb}]}],
    })

    # Ancient Root Sanctuary Shrine (`S830`)
    shrine_rb = (
        f'if $game_switches[{S_ROOT_SHRINE_698}]\n'
        '  pbMessage(_INTL("A quiet shrine woven from living Gossamer root-threads. Pale lantern-spores drift upward from its stone bowl."))\n'
        'else\n'
        '  pbMessage(_INTL("At the foot of the Elder Tree sits an ancient shrine carved before Verdance had a wall. Nestled inside the moss lie two luminous root-charms!"))\n'
        '  pbReceiveItem(:BIGROOT)\n'
        '  pbReceiveItem(:MIRACLESEED)\n'
        f'  $game_switches[{S_ROOT_SHRINE_698}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Ancient Root Sanctuary Shrine', 'at': [20, 19],
        'pages': [{'trigger': 'action', 'commands': [{'script': shrine_rb}]}],
    })

    E.append(P6A._medic_npc(
        'Hollow Herb-Keeper', [31, 38], 'NPC 08', 'left',
        'Herb-Keeper: Welcome to the Sanctuary, friend. No names asked, no bells rung — let me soothe your Pokémon with root-balm.',
        'Herb-Keeper: Warm and whole again. Walk softly out there.',
    ))
    E.append(P6A._npc('Hollow Runner', [25, 30], 'NPC 14', 'right', [
        'Hollow Runner: Told you it wasn\'t for anything bad! Not for anything bad twice!',
        'Hollow Runner: East through the silk root-arch leads straight into the Gossamer Heartwood if you\'d rather take the forest back up toward Elowen.',
    ]))
    E.append(P6A._npc('Nadir Refuge Weaver', [22, 38], 'NPC 20', 'right', [
        'Weaver: Down in Ironreach the air tastes of iron filings. Here under the Elder Tree it smells of rain and warm cedar.',
    ]))
    E.append(P6A._follower('Sanctuary Shiinotic', [31, 29], 'SHIINOTIC', 'left',
                           'Shiinotic sheds a calm emerald-violet glow across the sanctuary stones.'))
    E.append(P6A._follower('Sanctuary Comfey', [24, 20], 'COMFEY', 'down',
                           'Comfey circles softly beneath the Elder Tree\'s hanging silk roots.'))

    E.append(P6A._item_ball([38, 19], 'REVIVALHERB', 'Item 698 RevivalHerb'))
    E.append(P6A._hidden_item([21, 36], 'LUMINOUSMOSS', 'Hidden 698 LuminousMoss'))
    E.append(P6A._sign('Sanctuary Root Sign', [24, 44],
                       'HOLLOW SANCTUARY — ↓ Hanging Root Curtain (to Grudgestone Quarry B1F) · ↑ Elder Root Dais · → Gossamer Heartwood.'))
    E.append(P6A._sign('Heartwood Arch Sign', [49, 26],
                       '→ GOSSAMER HEARTWOOD — Ancient Silkwood Clearing (mind the great sap tree!).'))

    P6A._seal_cells(Lr, TID_WILD, [(24, 44), (49, 26), (33, 40), (20, 19)])
    _verify_no_walkable_water(Lr, TID_WILD, '698 Hollow Sanctuary')
    PG.guard(Lr, TID_WILD, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_WILD, E, start=(27, 45), label='698 Hollow Sanctuary',
        check_rubric=True, outdoor=True,
        must_be_clear=[(27, 45), (27, 47), (53, 24), (55, 24), (28, 18), (20, 20), (30, 38)],
    )

    spec = {
        'id': 698,
        'name': 'Hollow Sanctuary',
        'parent': 685,
        'bgm': 'Lerucean Town',
        'map_audio': {'bgm': 'Town - Elowen', 'bgs': ''},
        'field': 'SILKWOOD',
        'tone': [-4, 4, 8, 6],
        'fog': {'name': 'prismfall_spores', 'opacity': 28, 'blend': 1, 'zoom': 185, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': False,
            'MapPosition': POS_698,
            'BattleBack': 'forest',
        },
        'biome': 'forest',
        'rubric': True,
        'tileset': TID_WILD,
        'events': E,
    }
    P6A._write_spec(698, Lr, spec, '698_hollow_sanctuary.yaml',
                    '# GENERATED by mapgen/layouts/batch6h_elowen_royal_way.py (Batch 6H): 698 Hollow Sanctuary (56x48, TS 53, :SILKWOOD, Wick + live <-> 685/703).\n')
    return Lr


# =================================================================================================
# 5. MAP 703 — GOSSAMER HEARTWOOD (76x68, TS 53 PF Rejuv Wild, Ancient Silkwood Clearing, :SILKWOOD)
#    LIVE WARPS:
#      - West Root-Arch      (0, 28..32)  <-> 698 Hollow Sanctuary (53, 24, left)
#      - North Silk-Track    (36..40, 0)  <-> 700 The Hart's Run (118, 67, up)
#      - South Deepwood Trail(36..40, 67) -> 525 Gossamer Deepwood (24, 6, down)
# =================================================================================================
def build_703():
    """Gossamer Heartwood: Grand 76x68 ancient luminous silkwood clearing & Elowen Silkwood revisit.
    Crowned by the elevated Great Sap Tree (`pf_g_elder`) hosting Canon Boss Old Pincer (Lv 62 MOXIE ->
    PINSIRITE, `S832`), East Old Hive Tree holding Canon Hidden `BEEDRILLITE`, 3 Silk-Loom Resonance
    Anchors (`S541..S543 -> S831`), Juno silk-curtain beat, and ALL 4 verified PBS trainers!"""
    W, H = 76, 68
    rng = random.Random(70301)
    kdict = {1: 'sh5_h6', 2: 'rw5_h6', 'default': 'sh5_h6'}
    m = K.RMap(W, H, TID_WILD, seed=70301, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'd': ('Dirt', 'rejuvenation'),
        'g': ('Gravel(G)', 'rejuvenation'),
        's': ('DirtDark', 'rejuvenation'),
    }

    # --- 1. Multi-Tier Luminous Silkwood Cathedral Terraces (5-Row Mossy Cliffs, Organic Asymmetry!) ---
    m.ht[:] = 1
    m.ht[8:27, 20:52] = 2     # Hero North-West-of-Center Great Sap Tree Terrace (`ylip=26`)!
    m.ht[31:48, 53:69] = 2    # East Old Hive Tree Bluff (`BEEDRILLITE`, shifted north `ylip=47`)!
    m.ht[38:52, 7:22] = 2     # West Silk-Loom Overlook Bluff (shifted south `ylip=51`)!

    # 5-Row Silkwood Moss-Stairs
    m.stairs(34, 26, w=6, n=5, c='d')   # Grand Central Ascent to Great Sap Tree (`ylip=26 -> lands y=31`)
    m.stairs(58, 47, w=5, n=5, c='d')   # East Old Hive Tree Stair (`ylip=47 -> lands y=52`)
    m.stairs(13, 51, w=4, n=5, c='d')   # West Silk-Loom Stair (`ylip=51 -> lands y=56`)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Asymmetric Luminous Silk-Dew Pools (`RJ Still water`, 0 walkable water!) ---
    pond_mask = np.zeros((H, W), dtype=bool)
    pond_mask[32:40, 23:32] = True      # West Sap-Dew Reflecting Pool (higher)
    pond_mask[42:51, 43:51] = True      # East Sap-Dew Lagoon (lower)
    pond_mask &= (~m.cliff)
    P6A._paint_auto_mask(m, pond_mask, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[pond_mask] = 0

    # --- 3. Winding Silkwood Trails & Great Sap Tree Courtyard ---
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[0:10, 35:41] = True       # North Trail to `700 The Hart's Run` (`(38, 3)` spotless!)
    road_mask[4:11, 14:58] = True       # North Silk-Canopy Ring skirting behind the Great Sap Tree
    road_mask[10:34, 13:19] = True      # West Canopy Trail
    road_mask[10:31, 55:61] = True      # East Canopy Trail
    road_mask[28:33, 0:59] = True       # West Root-Arch (`(3, 30)` <-> `698`) -> Central Silk-Loom Plaza!
    road_mask[31:68, 35:41] = True      # Central Processional -> South Deepwood Trail (`(38, 65)` -> `525`)!
    road_mask[43:49, 24:43] = True      # Mid Silk-Loom Crossing
    road_mask[53:60, 12:64] = True      # South Loom & Hive Approach Ring
    road_mask[19:26, 26:48] = True      # Upper Great Sap Tree Clearing (`Old Pincer` arena!)
    road_mask[36:47, 56:66] = True      # East Old Hive Terrace Walk (`BEEDRILLITE`!)
    road_mask[42:51, 10:19] = True      # West Loom Anchor Terrace Walk

    grv_t = K.V('Gravel(G)', 'rejuvenation') + NB2AUTO[255]
    drt_t = K.V('Dirt', 'rejuvenation') + NB2AUTO[255]
    plaza_pair = (P1('lm_plaza0'), P1('lm_plaza1'))
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w':
                continue
            if 33 <= x <= 43 and 20 <= y <= 25:
                m.L[0, y, x] = plaza_pair[(x + y) % 2]
            elif road_mask[y, x]:
                m.L[0, y, x] = grv_t if m.ht[y, x] >= 2 else drt_t
                m.L[1, y, x] = 0

    # --- 4. Wild Luminous Bug/Silkwood Grass Glades (`[703]` Land Encounters!) ---
    grass_rects = [
        (6, 12, 12, 26), (62, 11, 69, 27),
        (24, 49, 34, 55), (42, 52, 54, 56),
        (16, 60, 33, 64), (44, 59, 62, 64),
        (43, 33, 51, 40),
    ]
    _paint_grass_patches(m, grass_rects)
    grass_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in grass_rects:
        grass_mask[y0:y1 + 1, x0:x1 + 1] = True

    # --- 5. Hero Architecture: Great Sap Tree, Old Hive Tree, Ancient Silk-Looms & Luminous Canopy ---
    bldgs = []
    P6A._stamp_into(m, W, H, 'pf_g_elder', 32, 8, solid=True, top_rows=9)
    P6A._stamp_into(m, W, H, 'pf_g_tree6', 57, 32, solid=True, top_rows=6)
    P6A._stamp_into(m, W, H, 'pf_g_tree4p', 22, 11, solid=True, top_rows=5)
    P6A._stamp_into(m, W, H, 'pf_g_tree4p', 45, 11, solid=True, top_rows=5)
    P6A._stamp_into(m, W, H, 'pf_g_tree4', 9, 39, solid=True, top_rows=5)

    for nm, px, py in (
        ('pf_p_loom', 14, 46),        # Silk Anchor I (West Bluff Loom, S541!)
        ('pf_p_loom', 37, 46),        # Silk Anchor II (Central Loom, S542!)
        ('pf_p_loom', 59, 43),        # Silk Anchor III (East Hive Loom, S543!)
        ('pf_shrine', 37, 32),        # Silk-Loom Resonance Vault Shrine (`S831`!)
        ('pf_p_lantern', 29, 21), ('pf_p_lantern', 43, 21),
        ('pf_p_lantern', 31, 45), ('pf_p_lantern', 39, 38),
        ('pf_p_web', 34, 57), ('pf_p_web', 7, 27),
        ('pf_p_strand_p', 28, 17), ('pf_p_strand_w', 45, 17),
        ('pf_glow', 34, 23), ('pf_glow', 41, 23),
        ('pf_glow', 34, 34), ('pf_glow', 41, 34),
        ('pf_glow', 58, 41), ('pf_glow', 16, 44),
        ('pf_lantern', 34, 6), ('pf_lantern', 41, 6),
        ('pf_lantern', 34, 61), ('pf_lantern', 41, 61),
        ('fw_brazier', 33, 55),
        ('pf_signpost', 34, 62),
        ('pf_signpost', 8, 27),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    canopy_mask = np.zeros((H, W), dtype=bool)
    canopy_mask[0:6, :] = True
    canopy_mask[H - 5:H, :] = True
    canopy_mask[:, 0:8] = True
    canopy_mask[:, W - 8:W] = True
    canopy_mask[5:16, 0:13] = True
    canopy_mask[5:15, 62:76] = True
    canopy_mask[44:52, 23:32] = True   # West Central Silkwood Copse (breaks mirror & boosts L2!)
    canopy_mask &= (~road_mask) & (~grass_mask) & (~m.cliff) & (m.ht >= 1)
    canopy_mask[0:10, 33:43] = False
    canopy_mask[61:68, 33:43] = False
    canopy_mask[26:35, 0:10] = False
    _fill_canopy(m, W, H, canopy_mask, rng,
                 trees=('nt_teal_a', 'nt_teal_b', 'nt_tree_purp', 'nt_tree_blue', 'tr_oak', 'nt_blossom'), step_x=2, step_y=2)

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road_mask) & (~grass_mask) & (~canopy_mask) & (m.cls != 'w')
    open_mask[18:27, 25:49] = False
    open_mask[35:47, 54:67] = False
    open_mask[41:51, 9:20] = False
    _scatter_canopy_accents(
        m, W, H, rng, open_mask,
        ('nt_teal_a', 'nt_tree_purp', 'nt_azalea1', 'nt_azalea2', 'nt_pine_purp', 'nt_pine_blue', 'nt_shrub0', 'nt_boulder'),
        count=115,
    )

    tex = [P1('gr_clover0'), P1('gr_clover1'), P1('gr_tuft0'), P1('gr_tuft1'), P1('cv_fung0'), P1('cv_fung1')]
    _dress_ground_natural(m, W, H, tex, rng, road_mask, prob=0.78,
                          exclude_rects=[(34, 0, 42, 7), (34, 61, 42, 67), (0, 27, 8, 33), (32, 19, 44, 26)])
    for y in range(2, H - 2):
        for x in range(2, W - 2):
            if road_mask[y, x] and not m.cliff[y, x] and m.ht[y, x] >= 1 and m.L[1, y, x] == 0 and m.L[2, y, x] == 0:
                if not (32 <= x <= 44 and 19 <= y <= 26):
                    if rng.random() < 0.22:
                        m.L[1, y, x] = rng.choice((P1('gr_clover0'), P1('gr_tuft0'), P1('cv_fung0')))

    Lr = RC.resolve(m.L, TID_WILD).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _seal_cutoff_protected(Lr, TID_WILD, (38, 64), rng)

    key_pads = [(38, 64), (38, 67), (38, 3), (38, 0), (3, 30), (0, 30), (38, 21), (61, 41), (38, 35)]
    _clear_pads_safe(Lr, W, H, key_pads, m=m, radius=1)

    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_WILD,
        building_rects=bldgs,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=[],
        avoid_pts=key_pads,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        bridge_shadows=False,
        prop_shadows=False,
    )
    print(f'  [703 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]})')

    # --- 6. Events: Old Pincer Boss (PINSIRITE), Hidden BEEDRILLITE, Silk-Loom Anchors, Juno Beat & 4 PBS Trainers ---
    E = []
    P6A._warp_strip(E, 'West Root-Arch to Hollow Sanctuary', [(0, y) for y in range(28, 33)], 698, 53, 24, 'left', se='Door exit')
    P6A._warp_strip(E, "North Silk-Track to The Hart's Run", [(x, 0) for x in range(36, 41)], 700, 118, 67, 'up', se='Door exit')
    P6A._warp_strip(E, 'South Trail to Gossamer Deepwood', [(x, 67) for x in range(36, 41)], 525, 24, 6, 'down', se='Door exit')

    # CANON BOSS: OLD PINCER (Lv 62 MOXIE Pinsir at the Great Sap Tree -> PINSIRITE, `design/TRIAL_EVENTS.yaml`!)
    pincer_rb = (
        f'if $game_switches[{S_OLD_PINCER_703}]\n'
        '  pbMessage(_INTL("The Great Sap Tree drips clear amber sap undisturbed. Deep pincer-grooves mark the bark where Old Pincer stood guard for twenty years."))\n'
        'else\n'
        '  pbMessage(_INTL("Clinging to the Great Sap Tree\'s scarred trunk is OLD PINCER — a battle-scarred giant Pinsir clutching a gleaming Mega Stone between its horns!"))\n'
        '  if pbConfirmMessage(_INTL("Challenge Old Pincer (Lv 62) to free the Heartwood\'s sap tree?"))\n'
        '    setBattleRule("field", :SILKWOOD) if defined?(setBattleRule)\n'
        '    res = WildBattle.start(:PINSIR, 62)\n'
        '    if res == 1 || res == 4\n'
        '      pbMessage(_INTL("Old Pincer bows its horned crest in ancient respect, drops the gleaming Mega Stone at your boots, and stalks off into the high canopy!"))\n'
        '      if defined?(pf_mega_stone)\n'
        '        pf_mega_stone(:PINSIRITE)\n'
        '      else\n'
        '        pbReceiveItem(:PINSIRITE)\n'
        '      end\n'
        f'      $game_switches[{S_OLD_PINCER_703}] = true\n'
        '      $game_map.need_refresh = true\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Old Pincer', 'at': [38, 20],
        'pages': [
            {'graphic': {'sprite': 'Followers/PINSIR', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': pincer_rb}]},
            {'cond': {'switch': S_OLD_PINCER_703}, 'trigger': 'action', 'through': True, 'commands': []},
        ],
    })

    # CANON HIDDEN MEGA STONE: BEEDRILLITE (`design/TRIAL_EVENTS.yaml` — inside the hollow of the old hive tree, badges >= 9!)
    E.append(_mega_stone_event(
        'Mega Stone: BEEDRILLITE', [61, 40], 'BEEDRILLITE', badge_req=9, hidden=True,
        msg_locked='Inside the amber hollow of the Old Hive Tree glints a wasp-striped Mega Stone... (Requires 9 Warden Seals.)',
    ))

    # CANON "THE FOREST IS A LOOM" — 3 Silk-Tension Resonance Anchors (`S541..S543`) unlocking Vault Shrine (`S831`)!
    for aname, apos, asw, alabel in (
        ('Silk-Loom Anchor West', [15, 47], S_LOOM_A, 'West Warp-Thread'),
        ('Silk-Loom Anchor Center', [38, 47], S_LOOM_B, 'Center Shuttle-Thread'),
        ('Silk-Loom Anchor East', [60, 44], S_LOOM_C, 'East Weft-Thread'),
    ):
        anc_rb = (
            f'if $game_switches[{asw}]\n'
            f'  pbMessage(_INTL("{alabel}: The ancient silk cord hums taut in bright golden resonance."))\n'
            'else\n'
            '  pbSEPlay("Anim/HealBell", 80, 110)\n'
            f'  $game_switches[{asw}] = true\n'
            f'  cnt = [{S_LOOM_A}, {S_LOOM_B}, {S_LOOM_C}].count {{ |s| $game_switches[s] }}\n'
            f'  pbMessage(_INTL("You draw the {alabel} taut across the living loom! ({{1}}/3 Heartwood silk-threads singing.)", cnt))\n'
            'end'
        )
        E.append({'type': 'event', 'name': aname, 'at': apos,
                  'pages': [{'trigger': 'action', 'commands': [{'script': anc_rb}]}]})

    vault_rb = (
        f'if $game_switches[{S_LOOM_VAULT_703}]\n'
        '  pbMessage(_INTL("The Silk-Loom Shrine hums gently in three-part harmony beneath the Great Sap Tree."))\n'
        f'elsif $game_switches[{S_LOOM_A}] && $game_switches[{S_LOOM_B}] && $game_switches[{S_LOOM_C}]\n'
        '  pbSEPlay("Anim/HealBell", 85, 120)\n'
        '  pbMessage(_INTL("All three Heartwood silk-threads sing in unison! The woven cocoon-seal parts, revealing an ancient weaver\'s cache!"))\n'
        '  pbReceiveItem(:SILVERPOWDER)\n'
        '  pbReceiveItem(:LEFTOVERS)\n'
        f'  $game_switches[{S_LOOM_VAULT_703}] = true\n'
        'else\n'
        f'  cnt = [{S_LOOM_A}, {S_LOOM_B}, {S_LOOM_C}].count {{ |s| $game_switches[s] }}\n'
        '  pbMessage(_INTL("THE FOREST IS A LOOM — Draw all three ancient silk-looms taut (West Bluff, Center Crossing, East Hive Bluff) to unseal this shrine. ({1}/3 taut)", cnt))\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Silk-Loom Resonance Shrine', 'at': [38, 34],
              'pages': [{'trigger': 'action', 'commands': [{'script': vault_rb}]}]})

    E.append(P6A._npc('Juno (Heartwood)', [36, 56], 'JUNO', 'right', [
        '\\pf[JUNO,neutral]Juno: This is where you found the Matriarch\'s glass, isn\'t it? Everybody in Elowen tells that story wrong.',
        '\\pf[JUNO,happy]Juno: I\'d like to hear it right one day — once we\'ve finished with the Thane in Rimeholt!',
    ]))

    E.append(P6A._medic_npc(
        'Woodward\'s Assistant', [32, 56], 'NPC 14', 'right',
        'Woodward\'s Assistant: Watch your step near the Great Sap Tree — Old Pincer\'s been fierce since spring! Let me rest your team first.',
        'Assistant: All healed up! Check the three old silk-looms if you want to hear the whole Heartwood sing.',
    ))

    # ALL 4 VERIFIED PBS TRAINERS FOR MAP 703 (`pbs/trainers.txt`!)
    E.append(P6B._trainer_event(
        'Bug Catcher Silas', [18, 30], 'trainer_BUGCATCHER', 'down', 'BUGCATCHER', 'Silas',
        'Silas: I hiked all the way from Briarwick to see what lives in the Heartwood! Come meet my big-league bugs!',
        'Silas: The big ones live in the heartwood. I am aware of that now.',
        field='SILKWOOD', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Ranger Thea', [57, 25], 'trainer_POKEMONRANGER_F', 'left', 'POKEMONRANGER_F', 'Thea',
        'Thea: Step lightly around the hanging threads — this silk\'s older than Briarwick\'s Loomhouse. Show me your respect!',
        'Thea: The silk\'s older than the Loomhouse here. Mind it.',
        field='SILKWOOD', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Aroma Lady Sylvie', [16, 17], 'trainer_AROMALADY', 'right', 'AROMALADY', 'Sylvie',
        'Sylvie: Can you smell that? Every blossom in the Heartwood opened at once! Let\'s battle in the perfume!',
        'Sylvie: Everything\'s in bloom at once. It\'s too much. So were you.',
        field='SILKWOOD', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Poké Maniac Arlo', [46, 56], 'trainer_POKEMANIAC', 'up', 'POKEMANIAC', 'Arlo',
        'Arlo: Rare bugs! Rare sap! Rare silk! Don\'t tell me you\'re hunting the Heartwood\'s crown specimen too!',
        'Arlo: I came for one rare bug. I\'m leaving with none and a limp.',
        field='SILKWOOD', sight=4,
    ))

    E.append(P6A._follower('Heartwood Vivillon', [43, 24], 'VIVILLON', 'left',
                           'A luminous Vivillon flutters lazily through the amber shafts of light below the Great Sap Tree!'))
    E.append(P6A._follower('Loom Galvantula', [17, 48], 'GALVANTULA', 'left',
                           'Galvantula plucks a golden silk strand like a harp string beside the West Loom!'))

    E.append(P6A._item_ball([58, 17], 'NETBALL', 'Item 703 NetBall'))
    E.append(P6A._item_ball([12, 49], 'BIGROOT', 'Item 703 BigRoot'))
    E.append(P6A._item_ball([64, 41], 'HONEY', 'Item 703 Honey'))
    E.append(P6A._hidden_item([45, 22], 'PPUP', 'Hidden 703 PPUp'))
    E.append(P6A._sign('Heartwood South Sign', [34, 63],
                       'GOSSAMER HEARTWOOD — Ancient Silkwood Core. ↑ Great Sap Tree & The Hart\'s Run · ← Hollow Sanctuary · ↓ Gossamer Deepwood.'))
    E.append(P6A._sign('West Sanctuary Sign', [8, 28],
                       '← HOLLOW SANCTUARY — Root-curtain refuge beneath the silkwood.'))

    P6A._seal_cells(Lr, TID_WILD, [(34, 63), (8, 28), (33, 56), (15, 47), (38, 47), (60, 44), (38, 34)])
    _verify_no_walkable_water(Lr, TID_WILD, '703 Gossamer Heartwood')
    PG.guard(Lr, TID_WILD, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_WILD, E, start=(38, 64), label='703 Gossamer Heartwood',
        check_rubric=True, outdoor=True,
        must_be_clear=[(38, 64), (38, 67), (38, 3), (38, 0), (3, 30), (0, 30), (38, 21), (61, 41)],
    )

    spec = {
        'id': 703,
        'name': 'Gossamer Heartwood',
        'parent': 525,
        'bgm': 'Route 1',
        'map_audio': {'bgm': 'Route - Elowen', 'bgs': ''},
        'field': 'SILKWOOD',
        'tone': [-2, 6, 4, 4],
        'fog': {'name': 'prismfall_spores', 'opacity': 28, 'blend': 1, 'zoom': 190, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_703,
            'BattleBack': 'forest',
        },
        'biome': 'forest',
        'rubric': True,
        'tileset': TID_WILD,
        'events': E,
    }
    P6A._write_spec(703, Lr, spec, '703_gossamer_heartwood.yaml',
                    '# GENERATED by mapgen/layouts/batch6h_elowen_royal_way.py (Batch 6H): 703 Gossamer Heartwood (76x68, TS 53, :SILKWOOD, Old Pincer + BEEDRILLITE).\n')
    return Lr


def build_all():
    print('=== Building Batch 6H Part A: Elowen Royal Frontier (681, 693, 682, 698, 703) ===')
    out = {}
    out[681] = build_681()
    out[693] = build_693()
    out[682] = build_682()
    out[698] = build_698()
    out[703] = build_703()
    print('=== Part A COMPLETE (5/5 Elowen Royal Frontier maps built & verified!) ===')
    return out


if __name__ == '__main__':
    build_all()
