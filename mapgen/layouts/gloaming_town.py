#!/usr/bin/env python3
"""mapgen/layouts/gloaming_town.py — Act V Batch 5A: Gloaming Grand v2 & Great Tree Roots (4 Maps: 440..443).

Builds all 4 Gloaming town, service & subterranean root-cathedral maps to Map v2 Grand Standard:
  - 440 Gloaming                    (84x68, TS 55 PF Rejuv City, Outdoor, :FAIRY_TALE, rubric: true)
      Permanent-dusk Elowen woodland sanctuary beneath the titanic Great Tree (violet, rose & firefly-gold
      twilight palette, 3-tier moss-and-stone forest terraces with 5-row cliffs `ak5` + `rw5_moss`,
      ZERO automated outdoor depthkit.py shadow strips!):
      * Tier 2 (Upper Acropolis, ht=2):
          - NW Great Tree Sanctuary: towering `pf_g_elder` (12x12) flanked by grown root-trees & blossom groves,
            root-door (23, 16) -> link GLOAM_ROOTS -> 443 Great Tree Roots (step-out clear (23, 17, down)).
          - Central Dusk-Chapel Steps & Cloister Plaza: twin `pf_shrine` dusk-chapels, Quiet Way Lantern Board
            (`pf_trial_board(:ELOWEN)`), Abbess of the Twilight Cloister (`EL_TWILIGHT_CLOISTER` Trials hook),
            Envoys Hallgerd & Tavi (`V139 == 4 -> 5`, `:war_legend` autorun), and Shiv ("Dreamwalker" cameo,
            `S187`, `Prismfall.cameo_battle(:FESTIVAL_SHIV, "Shiv", 1)` after Gym 17!).
          - NE Storybook Twilight Cloister (Gym 17): monumental `cv_lantern` (12x9) framed by `wb_gate`
            floral fairy archway & twin `pf_g_tree2` spires; door (61, 14) -> 450 Gloaming Gym - Entrance!
      * Tier 1 (Mid Village Terraces, ht=1):
          - West Civic Terrace: Gloaming Pokémon Center (`cv_pc` door (13, 36) -> C440_PC -> 441; HealingSpot
            [440, 13, 37]) & Gloaming Mart (`cv_mart` door (27, 35) -> C440_MART -> 442).
          - Dusk-Honey Bakery (`sh_cot` + outdoor booth): Juno & Kestrel — Ch18 Comedy Scene "Phrasing"
            (V139 4..5), Juno's Dusk-Honey Cakes hangout (V139 4..8), Kestrel ("Not here. At the roots. After.").
          - Lantern-Moth Market Plaza: 5 festoon-lit stalls (`pf_stall0..4`), Glass-Jar Moth Vendor
            (`GO_FAIR_BARGAIN` exact canon bargain!), Nadir Kelp-Tea & Sweetrot Courier (`NA_SWEETROT` /
            `EL_ENCORE` hooks), Isenmar & Ashkaar Deserters (canon truth-lines), and Ashkaar Deserter gifting
            **Hatenna "Hush"** (Lv 50, Magic Bounce)!
          - East Grown Tree-House Quarter (`pf_g_tree6`, `pf_g_tree4`, `pf_g_tree4p`) + West Forest Gate
            (x=0, y=38..40) guarded transfer -> 841 Gloamwood Verge + Town Arrival Autorun (`V139 == 3 -> 4`,
            Ogerpon follower hook when `S223 OGERPON_TRUSTED` is ON!).
      * Tier 0 (Lower Dusk-Garden & Twilight Brook Valley, ht=0):
          - SW Queen Maelis's Dusk-Garden: `wb_gate` floral entrance, `pf_fountain`, dusk-rose beds, polite
            Thornguard escorts, and **Queen Maelis (`MAELIS.png`)** awarding **ROYAL WRIT**!
          - Central South Gate (x=39..43, y=67) -> guarded transfer to 860 The Gloamwood + Chapter 18 Close
            Autorun (`V139 == 8 -> 9`, `V102 = 19`, Ogerpon farewell when `S223`, Celestine holding a lantern!).
          - SE Twilight Brook & Root-Glade: winding pond + cedar boardwalk + collectibles (FAIRYFEATHER,
            SHINYSTONE, hidden MAGICALSEED).
  - 441 Gloaming Pokémon Center     (21x16, TS 34 Prismfall Interior — Bespoke Twilight Botanical Conservatory)
      Built cleanly using verified `pckit.py` TS 34 primitives & verified by `PCK.verify_grand_pc`:
      0 fake stairs, 0 yellow waffle floor stickers, 0 floating mini-marts, 0px arrival void, HealingSpot
      synced to [440, 13, 37]!
  - 442 Gloaming Mart               (12x10, TS 34 Prismfall Interior — Certified Gold Standard)
      Spotless 5-tile 0x8f L-counter + Badge-17 Fairy/Misty stock (FAIRYFEATHER, MISTYSEED, ROSELIBERRY, LIGHTCLAY).
  - 443 Great Tree Roots            (40x36, TS 59 PF Rejuv Manor, :SILKWOOD, SnapEdges: True)
      Living-root subterranean cathedral cavern beneath the Great Tree (`cvE4`/`cvF4`/`cvG4` 4-row walls +
      `depthkit` interior cast shadows, glowing lantern-moth pools, bioluminescent fungi, cedar root-bridges):
      * Dusk-Chapel Choir Sanctuary (16 moth-grey Gloaming choir singers before the Root Altar!).
      * North High Root Altar — **Celestine (`CELESTINE.png`)**: **Hymn of Return** (`V139 == 6 -> 7`, `S151 = ON`,
        all 6 canon verses, Maren's Page / Wick's `S171` reaction, awards **THE HYMN OF RETURN**) + Hangout!
      * Central Root-Clearing — **Rival Battle K7 (`V139 == 7 -> 8`, `S152 = ON`, `V114 = 4`)**: Kestrel
        (`Prismfall.rival_battle(:RIVAL_KESTREL, "Kestrel", 7, field: :FAIRY_TALE, can_lose: true)`), Morwen's
        Ring choice `:ch18_kestrel_ring` (`:give_now` / `:keep`), and **`GO_STAY_OUT`** ("Somebody Else's Story")!
      * West Root-Knot & Ancient Pixie Plate Shrine: **Glassfall Sliver #5** + Pixie Plate lore & item!

Run:
    /usr/bin/python3 -I mapgen/layouts/gloaming_town.py
"""
import math
import os
import random
import re
import subprocess
import sys
import tempfile
from collections import deque

import numpy as np
import yaml

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import rkit as K
from rkit import C, P1, STAMPS
import rcompose as RC
import render as R
import passguard as PG
import depthkit as DK
import pckit as PCK
from cavekit import Cave, FLOOR, TER
from terrain import NB2AUTO, vnoise
from interiorkit import TF
from wave10_towns_craft import (
    ROYAL_CANOPY,
    reserve_mask,
    seal_unconnected_edges,
    can_put_clean,
    put_safe,
    place_canopy_grove,
    add_festoon_strings,
    add_water_glints,
)

RAW_DIR = os.path.join(HERE, 'data', 'raw')
SPEC_DIR = os.path.join(HERE, 'specs')

TID_OUT = 55        # PF Rejuv City: lush woodland grass, cobbles, flags, DirtDark, Ocean/Sea deep, grown trees!
TID_MANOR = 59      # PF Rejuv Manor: living-root cathedral cavern (cvE4/cvF4/cvG4), lantern pools, choir pews!
TID_INT = 34        # Prismfall Interior: Bespoke Twilight Botanical Conservatory PC & Mart
VOID34 = 5437

GLOAM_POS = [0, 22, 17]
GLOAM_HEAL_SPOT = [440, 13, 37]  # Dry, passable, tag==0, event-free tile directly south of cv_pc door (13, 36)!

# Register 5-row mossy woodland cliffs (`ak5`) & vine-draped dusk-stone retaining walls (`rw5_moss`)
# ZERO automated outdoor depthkit.py cast-shadow strips on outdoor Map 440!
DK.extend_cliff_rows('ak', total_rows=5, register_as='ak5')
DK.extend_cliff_rows('rw', total_rows=5, register_as='rw5_moss')

# Register 4-row interior living-root & dusk-chapel wall kits for 443 Great Tree Roots (TS 59)
DK.extend_cliff_rows('cvE', total_rows=4, register_as='cvE4')
DK.extend_cliff_rows('cvF', total_rows=4, register_as='cvF4')
DK.extend_cliff_rows('cvG', total_rows=4, register_as='cvG4')
DK.extend_cliff_rows('cvH', total_rows=4, register_as='cvH4')

# Canonical Chapter 18 Integer Flag IDs (NEVER edit mapgen/flags.yaml here!)
V_STORY_CHAPTER = 102    # STORY_CHAPTER (set to 19 on Ch18 close!)
V_KESTREL_STAGE = 114    # KESTREL_STAGE (set to 4 after K7!)
V_CAMEOS_DONE = 123      # CAMEO_QUESTS_DONE
V_CH18_STEP = 139        # CH18_STEP: 3=Verge -> 4=Gloaming -> 5=Envoys -> 6=Gym17 -> 7=Hymn -> 8=K7 -> 9=Close
S_PECHARUNT = 150        # CH18_PECHARUNT_DONE
S_HYMN_GOT = 151         # CH18_HYMN_GOT
S_K7_DONE = 152          # CH18_K7_DONE
S_HOLLOW_SANC = 171      # HOLLOW_SANCTUARY_OPEN (Wick's verse)
S_SHIV_DONE = 187        # CAMEO_SHIV_DONE
S_OGERPON = 223          # OGERPON_TRUSTED

# Verified Cedar Boardwalk Planks on TS 55 (same verified cedar planks as Verdance 280/294!)
BRIDGE_P = [C('ak', 1524), C('ak', 1525), C('ak', 1526)]
T_PETALS = P1('mn_petals')
GLOAM_CANOPY = ['tr_pink', 'nt_blossom', 'tr_teal', 'nt_teal_a', 'tr_oak2', 'nt_dark_sh', 'nt_dpine_sh']

# Certified TS 34 Mart Palettes (Exact 302/322/342/382 Gold Standard)
SKY_SLATE = [[1152, 1153, 1154], [1160, 1161, 1162], [1168, 1169, 1170]]
DARK_WOOD = [[5352, 5353, 5354], [5360, 5361, 5362], [5360, 5361, 5362]]
BROWN_WOVEN_RUG = [[8620, 8621, 8622], [8628, 8629, 8630], [8636, 8637, 8638]]
WALL_PAINTING_3 = [[3398, 3399], [3406, 3407]]
WALL_WOOD_SHELF = [[3456, 3457], [3464, 3465]]
GEO_MAP = [[4730, 4731], [4738, 4739]]


# =================================================================================================
# Shared Event, Tile, Autotile, Ruby Syntax & Strict Reachability Helpers
# =================================================================================================
def _guarded_transfer(map_id, tx, ty, direction, blocked_text, pre_check_ruby=None, se='Door enter'):
    """Guarded transfer for cross-batch / unbuilt route destinations (0 build warnings, live when present)."""
    dir_num = {'down': 2, 'left': 4, 'right': 6, 'up': 8}[direction]
    se_line = f'pbSEPlay("{se}", 80, 100)\n' if se else ''
    transfer_rb = (
        f'{se_line}'
        'pbFadeOutIn do\n'
        f'  $game_temp.player_new_map_id = {map_id}\n'
        f'  $game_temp.player_new_x = {tx}\n'
        f'  $game_temp.player_new_y = {ty}\n'
        f'  $game_temp.player_new_direction = {dir_num}\n'
        '  $scene.transfer_player\n'
        'end'
    )
    if pre_check_ruby:
        then_body = [{'script': pre_check_ruby.replace('__TRANSFER__', transfer_rb)}]
    else:
        then_body = [{'script': transfer_rb}]
    return [{
        'if': f'pbRgssExists?("Data/Map{map_id:03d}.rxdata")',
        'then': then_body,
        'else': [
            blocked_text,
            {'script': 'pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)'},
        ],
    }]


def _make_npc(name, at, sprite, d, lines, move='fixed', opacity=255):
    return {
        'type': 'event', 'name': name, 'at': list(at),
        'pages': [{
            'graphic': {'sprite': sprite, 'dir': d, 'opacity': opacity},
            'trigger': 'action', 'move': move, 'commands': list(lines),
        }],
    }


def _sign(name, at, text):
    return {'type': 'sign', 'name': name, 'at': list(at), 'post': False, 'text': text}


def _visible_item(at, item_id, name='Item'):
    return {'type': 'item', 'name': name, 'at': list(at), 'item': item_id, 'hidden': False}


def _hidden_item(at, item_id, name='HiddenItem'):
    return {'type': 'item', 'name': name, 'at': list(at), 'item': item_id, 'hidden': True}


def _fix_autotiles(Lr):
    Z, H, W = Lr.shape
    for z in range(Z):
        layer = Lr[z]
        auto_mask = (layer >= 48) & (layer < 384)
        if not auto_mask.any():
            continue
        for slot in np.unique(layer[auto_mask] // 48):
            m = (layer >= slot * 48) & (layer < (slot + 1) * 48)
            pad = np.pad(m, 1, constant_values=True)
            for y, x in np.argwhere(m):
                b = 0
                for dx, dy, bit in ((0, -1, 1), (1, -1, 2), (1, 0, 4), (1, 1, 8),
                                    (0, 1, 16), (-1, 1, 32), (-1, 0, 64), (-1, -1, 128)):
                    if pad[y + 1 + dy, x + 1 + dx]:
                        b |= bit
                Lr[z, y, x] = int(slot * 48 + NB2AUTO[b])


def _strip_tag2_grass(Lr, tid):
    tags = R.tilesets()[tid]['terrain_tags']
    _, H, W = Lr.shape
    for y in range(H):
        for x in range(W):
            for z in (1, 2):
                t = int(Lr[z, y, x])
                if t > 0 and t < len(tags) and tags[t] == 2:
                    Lr[z, y, x] = 0


def _event_footprint(e):
    ax, ay = int(e['at'][0]), int(e['at'][1])
    nm = e.get('name') or ''
    m = re.search(r'size\((\d+),(\d+)\)', nm, re.I)
    if not m:
        return [(ax, ay)]
    w, h = int(m.group(1)), int(m.group(2))
    return [(ax + dx, ay - dy) for dx in range(w) for dy in range(h)]


def _check_ruby_syntax(events, label):
    scripts = []

    def _walk(cmds):
        for c in cmds or []:
            if isinstance(c, dict):
                if 'script' in c:
                    scripts.append(c['script'])
                for k in ('then', 'else'):
                    if k in c:
                        _walk(c[k])
                for ch in c.get('choices', []) or []:
                    if isinstance(ch, dict):
                        _walk(ch.get('commands'))
                for br in c.get('branches', []) or []:
                    _walk(br)

    for e in events:
        if e.get('type') == 'event':
            for pg_i, pg in enumerate(e.get('pages') or []):
                if pg.get('trigger', 'action') == 'action' and pg.get('through') is True:
                    raise AssertionError(f'{label}: event {e["name"]} p{pg_i} has trigger=action + through=True!')
                _walk(pg.get('commands'))
        elif e.get('type') in ('npc', 'sign'):
            _walk(e.get('commands'))

    for idx, sc in enumerate(scripts):
        assert 'pbShake' not in sc, f'{label} script #{idx} uses forbidden pbShake!'
        for blk in re.findall(r'pbFadeOutIn\s*(?:do([\s\S]*?)end|\{([^}]*)\})', sc):
            body = blk[0] or blk[1]
            assert 'pbMessage' not in body, f'{label} script #{idx} wraps pbMessage inside pbFadeOutIn!'
        stripped = re.sub(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'', '""', sc)
        for line in stripped.splitlines():
            s = line.strip()
            assert not re.match(r'^return\b', s), f'{label} script #{idx} has bare return: {s!r}'
        with tempfile.NamedTemporaryFile('w', suffix='.rb', delete=False) as tf:
            tf.write(sc + '\n')
            tp = tf.name
        try:
            res = subprocess.run(['/usr/bin/ruby', '-c', tp], capture_output=True, text=True)
            assert res.returncode == 0, f'{label} script #{idx} ruby -c FAIL:\n{res.stderr}\n---\n{sc}'
        finally:
            os.unlink(tp)


def _verify_map_strict(Lr, tid, events, start, label, check_rubric=False, take_events=None,
                       check_border_leaks=False, exit_row=None, outdoor=False, must_be_clear=()):
    import build as B
    ts = R.tilesets()[tid]
    Z, H, W = Lr.shape
    max_tid = len(ts['passages'])
    assert (Lr[0] > 0).all(), f'{label}: void L[0] cells found!'
    assert (Lr >= 0).all() and (Lr < max_tid).all(), f'{label}: out-of-bounds tile IDs found (max={max_tid})!'

    # ZERO unintended tag==12 slippery ice tiles!
    for z in range(Z):
        for y in range(H):
            for x in range(W):
                t = int(Lr[z, y, x])
                if t > 0 and ts['terrain_tags'][t] == 12:
                    raise AssertionError(f'{label}: unintended tag==12 ice tile {t} at {(z, x, y)}')

    # ZERO pf_glow tiles; ZERO outdoor cv_shaft tiles!
    if tid in (TID_OUT, TID_MANOR):
        glow_tids = {int(t) for t in RC.resolve(np.array(STAMPS['pf_glow']['layers'], dtype=np.int32), tid).flatten() if t > 0}
        assert not np.isin(Lr, list(glow_tids)).any(), f'{label}: forbidden pf_glow tiles detected!'
        if outdoor:
            shaft_tids = {int(t) for t in RC.resolve(np.array(STAMPS['cv_shaft']['layers'], dtype=np.int32), tid).flatten() if t > 0}
            assert not np.isin(Lr, list(shaft_tids)).any(), f'{label}: forbidden outdoor cv_shaft tile detected!'

    ev_pts = [tuple(e['at']) for e in events if e and e.get('at')]
    if take_events:
        ev_pts += [tuple(te['at']) for te in take_events if te.get('at')]
    hits = PG.hits(Lr, ts, ev_pts)
    assert not hits, f'{label}: passguard hits {hits[:5]}'

    solid_ev = set()
    ev_by_xy = {}
    for e in events:
        at = tuple(e['at'])
        ev_by_xy[at] = e
        if e.get('type') in ('npc', 'trainer', 'mart', 'item'):
            if not e.get('hidden'):
                solid_ev.add(at)
        elif e.get('type') == 'event':
            pg0 = (e.get('pages') or [{}])[0]
            g = pg0.get('graphic') or {}
            if (g.get('sprite') or g.get('tile')) and not pg0.get('through'):
                solid_ev.add(at)
    if take_events:
        for te in take_events:
            if te.get('name') in ('Nurse', 'Healing balls', 'PC'):
                solid_ev.add(tuple(te['at']))

    for ax, ay in must_be_clear:
        assert B.cell_passable(Lr, ts, ax, ay), f'{label}: arrival tile {(ax, ay)} is NOT passable!'
        assert (ax, ay) not in ev_by_xy, f'{label}: arrival tile {(ax, ay)} has event {ev_by_xy[(ax, ay)].get("name")}!'
        for z in (0, 1, 2):
            t = int(Lr[z, ay, ax])
            if t > 0:
                assert ts['terrain_tags'][t] == 0, f'{label}: arrival tile {(ax, ay)} has tag={ts["terrain_tags"][t]}!'

    for e in events:
        if e.get('type') == 'item':
            ax, ay = int(e['at'][0]), int(e['at'][1])
            assert 'hidden' in e, f'{label}: item at {(ax, ay)} missing explicit hidden=True/False!'
            if e['hidden']:
                assert int(Lr[2, ay, ax]) == 0, f'{label}: hidden item at {(ax, ay)} covered by L2={Lr[2, ay, ax]}!'
            else:
                assert B.cell_passable(Lr, ts, ax, ay), f'{label}: visible item at {(ax, ay)} on SOLID tile!'

    # ZERO over_trigger? traps!
    over_traps = []
    for e in events:
        et = e.get('type')
        fp = _event_footprint(e)
        if et == 'sign':
            for fx, fy in fp:
                if B.cell_passable(Lr, ts, fx, fy):
                    over_traps.append((e.get('name'), (fx, fy), 'sign on passable tile'))
        elif et == 'event':
            for pg_i, pg in enumerate(e.get('pages') or [{}]):
                trig = pg.get('trigger', 'action')
                g = pg.get('graphic') or {}
                has_solid_gfx = bool(g.get('sprite')) or (bool(g.get('tile')) and (ts['passages'][g['tile']] & 0x0f) == 0x0f)
                if trig == 'action' and not has_solid_gfx:
                    for fx, fy in fp:
                        if B.cell_passable(Lr, ts, fx, fy):
                            over_traps.append((e.get('name'), (fx, fy), f'page {pg_i} action w/o solid gfx on passable tile'))
    assert not over_traps, f'{label}: over_trigger? traps detected: {over_traps}'

    # ZERO NPC/sprite event on solid tile!
    for e in events:
        et = e.get('type')
        ax, ay = int(e['at'][0]), int(e['at'][1])
        if et in ('trainer', 'npc'):
            assert B.cell_passable(Lr, ts, ax, ay), f'{label}: {et} {e.get("name")} at {(ax, ay)} on SOLID tile!'
        elif et == 'event':
            for pg in e.get('pages') or []:
                if (pg.get('graphic') or {}).get('sprite') and not pg.get('through'):
                    assert B.cell_passable(Lr, ts, ax, ay), f'{label}: sprite event {e.get("name")} at {(ax, ay)} on SOLID tile!'

    # Exact 4-bit directional BFS
    ok = np.array([[B.cell_passable(Lr, ts, x, y) and (x, y) not in solid_ev for x in range(W)] for y in range(H)])

    def edge_ok(x, y, d):
        bit = 1 << (d // 2 - 1)
        for z in (2, 1, 0):
            t = int(Lr[z, y, x])
            if t == 0:
                continue
            tag = ts['terrain_tags'][t] if t < len(ts['terrain_tags']) else 0
            if tag in (13, 15):
                continue
            if ts['passages'][t] & bit:
                return False
            if ts['priorities'][t] == 0:
                return True
        return True

    sx, sy = start
    assert ok[sy, sx], f'{label}: BFS start {start} is NOT walkable!'
    seen = {start}
    q = deque([start])
    while q:
        cx, cy = q.popleft()
        for dx, dy, d in ((0, 1, 2), (0, -1, 8), (1, 0, 6), (-1, 0, 4)):
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in seen and ok[ny, nx]:
                if edge_ok(cx, cy, d) and edge_ok(nx, ny, 10 - d):
                    seen.add((nx, ny))
                    q.append((nx, ny))

    for ax, ay in must_be_clear:
        assert (ax, ay) in seen, f'{label}: arrival tile {(ax, ay)} NOT reachable by BFS!'

    missing = []
    for e in events:
        at = tuple(e['at'])
        fp = _event_footprint(e)
        et = e.get('type')
        is_touch = et in ('exit', 'warp', 'door')
        if et == 'event':
            pages = e.get('pages') or [{}]
            pg0 = pages[0]
            if pg0.get('trigger') in ('autorun', 'parallel'):
                continue
            if not pg0.get('commands') and len(pages) > 1 and any(p.get('trigger') in ('autorun', 'parallel') for p in pages[1:]):
                continue
            if pg0.get('trigger') == 'touch' and pg0.get('commands'):
                is_touch = True
        if is_touch:
            assert B.cell_passable(Lr, ts, at[0], at[1]), f'{label}: touch/warp/door {e.get("name")} at {at} is SOLID!'
            reach = at in seen
        else:
            reach = any(
                (fx, fy) in seen or any((fx + dx, fy + dy) in seen for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)))
                for fx, fy in fp
            )
            if not reach:
                for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                    mx, my = at[0] + dx, at[1] + dy
                    px, py = at[0] + 2 * dx, at[1] + 2 * dy
                    if 0 <= mx < W and 0 <= my < H and (px, py) in seen:
                        if any((int(Lr[z, my, mx]) > 0 and (ts['passages'][int(Lr[z, my, mx])] & 0x80)) for z in (0, 1, 2)):
                            reach = True
                            break
        if not reach:
            missing.append((e.get('name') or et, at))
    assert not missing, f'{label}: unreachable events: {missing}'

    touch_pts = {tuple(e['at']) for e in events if e.get('type') in ('warp', 'exit', 'door') or (
        e.get('type') == 'event' and (e.get('pages') or [{}])[0].get('trigger') == 'touch' and (e.get('pages') or [{}])[0].get('commands')
    )}
    if check_border_leaks:
        leaks = []
        for x in range(W):
            for y in (0, H - 1):
                if (x, y) in seen and (x, y) not in touch_pts:
                    leaks.append((x, y))
        for y in range(H):
            for x in (0, W - 1):
                if (x, y) in seen and (x, y) not in touch_pts:
                    leaks.append((x, y))
        assert not leaks, f'{label}: border leaks detected: {leaks}'
    if exit_row is not None:
        pockets = [x for x in range(W) if (x, exit_row) in seen and (x, exit_row) not in touch_pts]
        assert not pockets, f'{label}: unsealed exit pockets on y={exit_row}: {pockets}'

    if tid != TID_INT:
        total_walk = int(ok.sum())
        cut_cnt = total_walk - len(seen)
        cut_pct = (cut_cnt * 100.0 / total_walk) if total_walk else 0.0
        assert cut_pct <= 4.0, f'{label}: {cut_cnt} walkable tiles ({cut_pct:.1f}%) cut off from {start}!'

    _check_ruby_syntax(events, label)

    rub = None
    if check_rubric:
        rub = B.rubric(Lr)
        print(f'{label} RUBRIC:', {k: round(v, 1) for k, v in rub.items()})
        assert rub['layer2'] >= 55.0, f'{label}: rubric layer2 {rub["layer2"]:.1f} < 55'
        assert rub['layer3'] >= 20.0, f'{label}: rubric layer3 {rub["layer3"]:.1f} < 20'
        assert rub['bare'] <= 35.0, f'{label}: rubric bare {rub["bare"]:.1f} > 35'
        assert rub['bare3x3'] <= 13.0, f'{label}: rubric bare3x3 {rub["bare3x3"]:.1f} > 13'
        assert rub['stacks'] >= 10.0, f'{label}: rubric stacks {rub["stacks"]:.1f} < 10'
        assert rub['mirror'] <= 15.0, f'{label}: rubric mirror {rub["mirror"]:.1f} > 15'

    print(f'{label}: PASS (BFS={len(seen)} cells, {len(events)} events, 0 over_trigger, 0 passguard, 0 ice, ruby -c OK)')
    return seen, rub


def _write_spec(mid, Lr, spec, fn, comment):
    os.makedirs(RAW_DIR, exist_ok=True)
    rel = f'data/raw/{mid:03d}.npy'
    np.save(os.path.join(HERE, rel), Lr.astype(np.int16))
    spec = dict(spec)
    spec['raw'] = rel
    with open(os.path.join(SPEC_DIR, fn), 'w', encoding='utf-8') as f:
        f.write(comment)
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print(f'Wrote specs/{fn} and {rel}')


# =================================================================================================
# TS 34 Certified Interior Helpers (for 442 Gloaming Mart)
# =================================================================================================
def _put_tf34(L, name, x, y):
    rows, top = TF[name]
    H, W = L.shape[1:]
    for dy, row in enumerate(rows):
        for dx, t in enumerate(row):
            if not t:
                continue
            xx, yy = x + dx, y + dy
            if not (0 <= xx < W and 0 <= yy < H):
                continue
            z = 2 if dy < top else 1
            if z == 1 and L[1, yy, xx]:
                z = 2
            L[z, yy, xx] = t


def _put_grid34(L, grid, x, y, z_rows=None):
    H, W = L.shape[1:]
    for dy, row in enumerate(grid):
        z_def = z_rows[dy] if z_rows is not None else 1
        for dx, t in enumerate(row):
            if not t:
                continue
            xx, yy = x + dx, y + dy
            if not (0 <= xx < W and 0 <= yy < H):
                continue
            z = z_def
            if z == 1 and L[1, yy, xx]:
                z = 2
            L[z, yy, xx] = t


def _put_9slice34(L, tiles9, x0, y0, x1, y1, z=0, mask=None):
    for y in range(y0, y1 + 1):
        ry = 0 if y == y0 else (2 if y == y1 else 1)
        for x in range(x0, x1 + 1):
            if mask is not None and not mask[y, x]:
                continue
            rx = 0 if x == x0 else (2 if x == x1 else 1)
            L[z, y, x] = tiles9[ry][rx]


def _seam_timber_ts34(L, floor, wall_rows=2):
    H, W = floor.shape
    L[0, :, :] = VOID34
    wall_face = np.zeros((H, W), dtype=bool)
    for y in range(wall_rows, H):
        for x in range(1, W - 1):
            if floor[y, x] and not floor[y - 1, x]:
                for k in range(1, wall_rows + 1):
                    if y - k >= 0:
                        wall_face[y - k, x] = True
    interior = floor | wall_face
    for y in range(H):
        for x in range(W):
            if floor[y, x]:
                L[0, y, x] = 1161
            elif wall_face[y, x]:
                is_lower = (y + 1 < H and floor[y + 1, x])
                left_end = (x == 0) or not wall_face[y, x - 1]
                right_end = (x + 1 >= W) or not wall_face[y, x + 1]
                if left_end:
                    L[0, y, x] = 5571 if is_lower else 5563
                elif right_end:
                    L[0, y, x] = 5572 if is_lower else 5564
                else:
                    L[0, y, x] = 5555 if is_lower else 5547
            else:
                N = y > 0 and interior[y - 1, x]
                S = y + 1 < H and interior[y + 1, x]
                W_ = x > 0 and interior[y, x - 1]
                E = x + 1 < W and interior[y, x + 1]
                NW = y > 0 and x > 0 and interior[y - 1, x - 1]
                NE = y > 0 and x + 1 < W and interior[y - 1, x + 1]
                SW = y + 1 < H and x > 0 and interior[y + 1, x - 1]
                SE = y + 1 < H and x + 1 < W and interior[y + 1, x + 1]
                if S and E:
                    L[0, y, x] = 5562
                elif S and W_:
                    L[0, y, x] = 5561
                elif N and E:
                    L[0, y, x] = 5554
                elif N and W_:
                    L[0, y, x] = 5553
                elif S:
                    L[0, y, x] = 5534
                elif N:
                    L[0, y, x] = 5550
                elif E:
                    L[0, y, x] = 5541
                elif W_:
                    L[0, y, x] = 5543
                elif SE:
                    L[0, y, x] = 5533
                elif SW:
                    L[0, y, x] = 5535
                elif NE:
                    L[0, y, x] = 5549
                elif NW:
                    L[0, y, x] = 5551


# =================================================================================================
# 1. MAP 440 — GLOAMING GRAND v2 (84x68, TS 55, Outdoor, :FAIRY_TALE, rubric: true)
#    * 3-Tier Moss-and-Stone Forest Terraces (ht=2 Upper Acropolis, ht=1 Mid Village & Market,
#      ht=0 Lower Dusk-Garden & Twilight Brook) with 5-row cliffs (`ak5` & `rw5_moss`)!
#    * ZERO automated outdoor depthkit.py cast-shadow strips!
# =================================================================================================
def build_440():
    W, H = 84, 68
    m = K.RMap(W, H, TID_OUT, 440, water='Ocean', kit={1: 'ak5', 2: 'rw5_moss', 'default': 'ak5'})
    m.keep_under = 'cfdg'
    m.gv_dark = 0.62

    # ---- 1. Sculpted 3-Tier Moss-and-Stone Forest Terraces (5-Row Cliffs!) ----
    # Smooth, continuous organic contours (zero jagged 1-tile double-cliff notches!)
    m.ht[:, :] = 0
    for y in range(H):
        for x in range(W):
            wob1 = int(round(1.0 * math.sin(x / 14.0)))
            wob2 = int(round(1.0 * math.cos(x / 15.0)))
            if y <= 46 + wob1:
                m.ht[y, x] = 1
            if y <= 21 + wob2 and 3 <= x <= 80:
                m.ht[y, x] = 2

    # Level exact flat cliff lips & stair landings for all 5 Grand 5-Wide Stone Staircases!
    # Upper Stairs (Tier 1 -> Tier 2, lip at y=21, 5 rows y=21..25):
    for sx in (20, 58):
        for x in range(sx - 3, sx + 8):
            for y in range(18, 22):
                m.ht[y, x] = 2
            for y in range(22, 29):
                m.ht[y, x] = 1
    m.ht[0:22, 0:84] = 2
    # Gentle organic curve on upper cliff face ONLY outside stair runs
    for x in range(0, W):
        if not (17 <= x <= 27 or 55 <= x <= 65):
            if math.cos(x / 12.0) < -0.5:
                m.ht[21, x] = 1

    # Lower Stairs (Tier 0 -> Tier 1, lip at y=46, 5 rows y=46..50):
    m.ht[22:47, 0:84] = 1
    for x in range(0, W):
        if not (15 <= x <= 25 or 36 <= x <= 46 or 58 <= x <= 68):
            if math.sin(x / 12.0) < -0.5:
                m.ht[46, x] = 0
    m.ht[34:44, 0:18] = 1
    m.ht[47:68, :] = 0

    # ---- 2. Carve Winding SE Twilight Brook & Lantern-Moth Pond (Tier 0, ht=0) ----
    for y in range(55, 62):
        for x in range(50, 77):
            dx = (x - 63.0) / 12.0
            dy = (y - 58.3 + 0.6 * math.sin(x / 5.0)) / 2.7
            if dx * dx + dy * dy <= 1.0:
                m.cls[y, x] = 'w'
    # Deep water shimmer center in pond (keeping bridge x=61..65 clear!)
    for y in range(56, 61):
        for x in range(53, 73):
            if not (60 <= x <= 66) and m.cls[y, x] == 'w':
                if m.cls[y - 1, x] == 'w' and m.cls[y + 1, x] == 'w' and m.cls[y, x - 1] == 'w' and m.cls[y, x + 1] == 'w':
                    m.cls[y, x] = 'W'
    # Small NW Tier-1 Lantern-Moth Reflection Spring beside the PC garden (x=4..8, y=29..34)
    for y in range(29, 34):
        for x in range(4, 9):
            if ((x - 6.0) / 2.4) ** 2 + ((y - 31.0) / 2.2) ** 2 <= 1.05:
                m.cls[y, x] = 'w'

    # ---- 3. Outer Oldwood Canopy Forest Frame (3-5 Row Deep Overlapping Woods!) ----
    for y in range(H):
        for x in range(W):
            if m.cls[y, x] != '.':
                continue
            outer = (x < 4 or x > W - 5 or y < 4 or y > H - 4)
            if x <= 7 and 37 <= y <= 41:
                outer = False
            if 38 <= x <= 44 and y >= 61:
                outer = False
            if outer:
                m.cls[y, x] = 'T'

    # ---- 4. Plan 5-Row Cliffs & Grand 5-Wide Stone Staircases ----
    # Note: m.stairs(x, y_lip) takes the LAST row of the upper tier (y=21 for ht=2->1, y=46 for ht=1->0)!
    m.stairs(20, 21, w=5, kit_rows=5, kind='stone', c='f')
    m.stairs(58, 21, w=5, kit_rows=5, kind='stone', c='f')
    m.stairs(18, 46, w=5, kit_rows=5, kind='stone', c='f')
    m.stairs(39, 46, w=5, kit_rows=5, kind='stone', c='f')
    m.stairs(61, 46, w=5, kit_rows=5, kind='stone', c='f')
    m.plan_cliffs(rows=5)

    # ---- 5. Value-Separated Paths, Plazas & Ceremonial Sightlines ----
    # Tier 2 (Bright Flagstone Plazas — Great Tree Acropolis <-> Dusk-Chapel Steps <-> Storybook Cloister!)
    m.rect(18, 16, 11, 5, 'f', only='.tTc')     # Great Tree Forecourt
    m.blob(44, 15, 9.5, 4.8, 'f', seed=445, rough=0.18, only='.tTc')  # Organic Dusk-Chapel Steps Plaza
    m.rect(38, 12, 12, 7, 'f', only='.tTc')
    m.rect(56, 14, 11, 7, 'f', only='.tTc')     # Storybook Cloister (Gym 17) Forecourt
    m.rect(28, 16, 29, 3, 'f', only='.tTc')     # Grand Upper Cloister Promenade linking all 3 landmarks!

    # Tier 1 (Warm Cobble Lanes & Flagstone Lantern-Moth Market Plaza — organic, non-boxy landings!)
    m.rect(0, 38, 18, 3, 'c', only='.tT')       # West Forest Gate Avenue (from 841 Verge!)
    m.rect(9, 36, 24, 3, 'c', only='.tT')       # PC (13,36) & Mart (27,35) Civic Forecourt
    m.rect(20, 26, 5, 11, 'c', only='.tT')      # Stair 2W Cobble Link (blends cleanly into civic avenue!)
    m.rect(58, 26, 5, 11, 'c', only='.tT')      # Stair 2E Cobble Link
    m.rect(33, 35, 31, 3, 'c', only='.tT')      # Bakery & East Tree-House Avenue
    m.rect(26, 38, 34, 7, 'f', only='.tTc')     # Central Lantern-Moth Market Plaza!
    m.rect(60, 36, 16, 7, 'c', only='.tT')      # East Residential & Deserters' Camp Lane
    m.rect(18, 43, 5, 4, 'c', only='.tT')       # Stair 1W Upper Landing
    m.rect(39, 44, 5, 3, 'f', only='.tTc')      # Stair 1C Upper Landing
    m.rect(61, 43, 5, 4, 'c', only='.tT')       # Stair 1E Upper Landing

    # Tier 0 (Lush Emerald Royal Dusk-Garden + Framed Cobble/Flag Walks + Shaded Twilight Brook Trail!)
    m.blob(20, 58, 7.5, 4.8, 'g', seed=446, rough=0.15, only='.tT')   # Soft Garden Gravel Courtyard around Fountain
    m.rect(18, 51, 5, 5, 'c', only='.tTg')      # Stair 1W -> Floral Gate Cobble Walk
    m.rect(16, 59, 9, 4, 'g', only='.tT')       # Maelis's Rose-Pruning Terrace
    m.rect(38, 51, 7, 17, 'c', only='.tT')      # South Gate Cobble Road (-> 860 Gloamwood!)
    m.rect(25, 58, 14, 3, 'c', only='.tTg')     # Garden -> South Gate Curved Cobble Walk (no ugly dirt box!)
    m.rect(45, 52, 19, 3, 'c', only='.tT')      # South Gate -> SE Brook Overlook Trail
    m.rect(61, 51, 4, 5, 'c', only='.tT')       # Stair 1E Foot Trail
    m.rect(50, 62, 26, 3, 'c', only='.tT')      # South Root-Glade Collectibles Trail

    # ---- 6. Monumental Landmark Buildings (1:2:3 Skyline — Grown Tree-Houses + Storybook Cloister!) ----
    # Tier 2 NW: THE GREAT TREE (`pf_g_elder`, 12x12, door [6,11] -> (23, 16))!
    m.stamp('pf_g_elder', 17, 5, link='GLOAM_ROOTS', dname='Great Tree Roots Door')
    m.stamp('pf_g_tree6', 7, 6)                 # West Great-Root Living Tree-House (8x8)
    m.stamp('pf_g_tree4p', 30, 7)               # East Root-Bough Tree (6x7)

    # Tier 2 Center: Twin Dusk-Chapels (`pf_shrine`, 2x3) framing the Envoys & Abbess Plaza!
    m.stamp('pf_shrine', 38, 9)
    m.stamp('pf_shrine', 48, 9)

    # Tier 2 NE: GLOAMING GYM 17 — STORYBOOK TWILIGHT CLOISTER (`cv_lantern`, 12x9, door [6,8] -> (61, 14))!
    m.stamp('cv_lantern', 55, 6, dname='Gloaming Gym Cloister Door')
    m.stamp('pf_g_tree2', 51, 8)                # West Cloister Living Spire (4x6)
    m.stamp('pf_g_tree2', 68, 8)                # East Cloister Living Spire (4x6)
    m.stamp('wb_gate', 59, 15)                  # Pink-Blossom Fairy Archway (walkable 3-wide center x=60..62!)

    # Tier 1 West Civic & Dusk-Honey Bakery:
    m.stamp('cv_pc', 10, 30, link='C440_PC', dname='Gloaming PC Door')        # door (13, 36) -> HealSpot (13, 37)!
    m.stamp('cv_mart', 26, 30, link='C440_MART', dname='Gloaming Mart Door')  # door (27, 35)
    m.stamp('sh_cot', 35, 29)                                                 # Dusk-Honey Bakery (8x7, door (38,35))
    m.stamp('pf_g_tree4', 50, 29)                                             # Grown Tree-House (6x7)
    m.stamp('pf_g_tree6', 65, 29)                                             # Elder's Grown Tree-House (8x8)
    m.stamp('pf_g_tree4p', 73, 31)                                            # East Canopy Tree-House (6x7)
    # West village cottage south of West Gate road
    m.stamp('pf_g_tree4', 6, 41)                                              # SW Grown Root-Cottage (6x7)

    # Tier 1 Lantern-Moth Market Plaza — 5 Festive Lantern-Lit Stalls!
    m.stamp('pf_stall0', 27, 39)   # Dusk-Honey & Berry Stall
    m.stamp('pf_stall1', 33, 39)   # Glass-Jar Lantern-Moth Vendor (GO_FAIR_BARGAIN!)
    m.stamp('pf_stall2', 45, 39)   # Moth-Silk & Fairy Ribbon Stall
    m.stamp('pf_stall3', 51, 39)   # Nadir Kelp-Tea & Sweetrot News Stall
    m.stamp('pf_stall4', 66, 39)   # Deserters' Campfire & Rest Stall

    # Tier 0 SW Queen Maelis's Dusk-Garden:
    m.stamp('wb_gate', 18, 51)     # Floral Fairy Archway cleanly south of Stair 1W (y=46..50; walkable center x=19..21!)
    m.stamp('pf_fountain', 18, 56) # Dusk-Garden Stone Fountain (5x4; solid rows y=57..59)

    # ---- 7. Collectibles, Lanterns, Cedar Bridges, Blossom Groves & Events ----
    E = []
    # Warp doors (linked doors from m.stamp: GLOAM_ROOTS, C440_PC, C440_MART)
    E.append({'type': 'door', 'name': 'Great Tree Roots Door', 'at': [23, 16], 'link': 'GLOAM_ROOTS'})
    E.append({'type': 'door', 'name': 'Gloaming PC Door', 'at': [13, 36], 'link': 'C440_PC'})
    E.append({'type': 'door', 'name': 'Gloaming Mart Door', 'at': [27, 35], 'link': 'C440_MART'})
    # Direct Gym 17 Warp -> 450 Gloaming Gym - Entrance (12, 19, up)
    E.append({
        'type': 'warp', 'name': 'Gloaming Gym Cloister Door', 'at': [61, 14],
        'to': {'map': 450, 'x': 12, 'y': 19, 'dir': 'up'}, 'se': 'Door enter',
    })

    # Guarded Route Exits -> 841 The Gloamwood Verge (West) & 860 The Gloamwood (South)
    for gy in (38, 39, 40):
        E.append({
            'type': 'event', 'name': f'West Gate to Gloamwood Verge {gy}', 'at': [0, gy],
            'pages': [{
                'trigger': 'touch',
                'commands': _guarded_transfer(
                    841, 70, 65, 'left',
                    "The woven-thorn trail west leads back into the Gloamwood Verge, where Meridian's survey flags hang quiet in the dusk.",
                    se='Exit',
                ),
            }],
        })
    for gx in (39, 40, 41, 42, 43):
        E.append({
            'type': 'event', 'name': f'South Gate to Gloamwood {gx}', 'at': [gx, 67],
            'pages': [{
                'trigger': 'touch',
                'commands': _guarded_transfer(
                    860, 70, 3, 'down',
                    "The Truce Road south winds through the deep Gloamwood toward the Thornwar Marches and Wyrmrest.",
                    se='Exit',
                ),
            }],
        })

    # --- A. TOWN ARRIVAL AUTORUN (V139 == 3 -> 4, with Ogerpon follower beat if S223 ON!) ---
    arrival_rb = (
        '$game_screen.start_flash(Color.new(255, 224, 150, 95), 20) rescue nil\n'
        'pbSEPlay("Anim/HealBell", 55, 120) rescue nil\n'
        'pbWait(0.45)\n'
        f'if $game_switches[{S_OGERPON}]\n'
        '  Pokemon.play_cry(:OGERPON, 0, 80, 108) rescue nil\n'
        '  pbWait(0.45)\n'
        'end\n'
        'pbMessage(_INTL("\\\\pf[CELESTINE,happy]Celestine: Welcome to Gloaming, little walker. Houses grown, not built — and dusk that has stayed forty years."))\n'
        'pbMessage(_INTL("\\\\pf[CELESTINE,neutral]Celestine: Remember my one rule in the lantern-moth market: always ask what it costs BEFORE you say yes. Always. Even me."))\n'
        'pbMessage(_INTL("\\\\pf[CELESTINE,neutral]Celestine: When you are ready, climb the upper terrace to the Storybook Cloister — or pause on the dusk-chapel steps, where two travellers have been waiting for you."))\n'
        f'$game_variables[{V_CH18_STEP}] = 4\n'
        '$game_self_switches[[440, @event_id, "A"]] = true\n'
        '$game_map.need_refresh = true'
    )
    E.append({
        'type': 'event', 'name': 'Gloaming Arrival Autorun', 'at': [2, 39],
        'pages': [
            {'trigger': 'touch', 'commands': []},
            {'cond': {'var': [V_CH18_STEP, 3]}, 'trigger': 'autorun', 'through': True, 'commands': [{'script': arrival_rb}]},
            {'cond': {'var': [V_CH18_STEP, 4]}, 'trigger': 'touch', 'commands': []},
            {'cond': {'self': 'A'}, 'trigger': 'touch', 'commands': []},
        ],
    })

    # --- B. THE ENVOYS: HALLGERD & TAVI (:war_legend, V139 == 4 -> 5 on Dusk-Chapel Steps!) ---
    envoys_rb = (
        'hal = $game_map.events.values.find { |e| e.name.to_s.include?("Hallgerd") } rescue nil\n'
        'tav = $game_map.events.values.find { |e| e.name.to_s.include?("Tavi") } rescue nil\n'
        'pbMoveRoute(hal, [PBMoveRoute::TURN_TOWARD_PLAYER]) rescue nil if hal\n'
        'pbMoveRoute(tav, [PBMoveRoute::TURN_TOWARD_PLAYER]) rescue nil if tav\n'
        'pbMessage(_INTL("Hallgerd (skald): Unimprinted. The Thane asks. The sea-beast sleeps in the Ice Vault under Lake Rime, where your Primal waking left it."))\n'
        'pbMessage(_INTL("Hallgerd (skald): Calm it for us, so it follows our horns east to the front, and the war ends in a morning."))\n'
        'pbMessage(_INTL("Tavi (Ember-Captain): The Dominar asks. The white dragon sleeps in the Wyrmscar. Speak the oath with Sigrun early and wake it, and it will burn the sea back off our dunes, and the war ends in a morning."))\n'
        'pbWait(0.45)\n'
        'pbMoveRoute(hal, [PBMoveRoute::TURN_RIGHT]) rescue nil if hal\n'
        'pbMessage(_INTL("Hallgerd: A legend on the sands calls its opposite. You know the old song."))\n'
        'pbMoveRoute(tav, [PBMoveRoute::TURN_LEFT]) rescue nil if tav\n'
        'pbMessage(_INTL("Tavi: I know the old song. I asked anyway."))\n'
        'ch = pbMessage(_INTL("How do you answer the two envoys?"), [\n'
        '  _INTL("Calm Kyogre (Isenmar\'s ask)"),\n'
        '  _INTL("Wake Reshiram (Ashkaar\'s ask)"),\n'
        '  _INTL("Neither.")\n'
        '], 3)\n'
        'if ch == 0\n'
        '  pf_choose(:war_legend, :calm_kyogre) if defined?(pf_choose)\n'
        '  pbMessage(_INTL("Hallgerd: Then the sea comes east, gently. As gently as a sea can."))\n'
        '  pbMessage(_INTL("Tavi: And the white one will answer it. Remember I said that."))\n'
        'elsif ch == 1\n'
        '  pf_choose(:war_legend, :wake_reshiram) if defined?(pf_choose)\n'
        '  pbMessage(_INTL("Tavi: Then the fire comes west."))\n'
        '  pbMessage(_INTL("Hallgerd: And the sea will answer it. You\'ve chosen both, Unimprinted. You just said one name."))\n'
        'else\n'
        '  pf_choose(:war_legend, :neither) if defined?(pf_choose)\n'
        '  pbMoveRoute(hal, [PBMoveRoute::TURN_TOWARD_PLAYER, PBMoveRoute::WAIT, 10, PBMoveRoute::TURN_RIGHT]) rescue nil if hal\n'
        '  pbMoveRoute(tav, [PBMoveRoute::TURN_TOWARD_PLAYER, PBMoveRoute::WAIT, 10, PBMoveRoute::TURN_LEFT]) rescue nil if tav\n'
        '  pbWait(0.55)\n'
        '  pbMessage(_INTL("Hallgerd: ...Then we fight it with what we have."))\n'
        '  pbMessage(_INTL("Tavi: Which is each other. That\'s the most honest thing anyone\'s said on these steps in a week."))\n'
        'end\n'
        'pbMoveRoute(hal, [PBMoveRoute::TURN_DOWN]) rescue nil if hal\n'
        'pbMoveRoute(tav, [PBMoveRoute::TURN_DOWN]) rescue nil if tav\n'
        f'$game_variables[{V_CH18_STEP}] = 5\n'
        '$game_self_switches[[440, @event_id, "A"]] = true\n'
        '$game_map.need_refresh = true'
    )
    E.append({
        'type': 'event', 'name': 'Envoy Hallgerd (Isenmar)', 'at': [41, 14],
        'pages': [
            {'graphic': {'sprite': 'trainer_ISENMAR_SOLDIER_F', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'if': f'$game_variables[{V_CH18_STEP}] == 4', 'then': [{'script': envoys_rb}],
                           'else': ["Hallgerd (skald): In Gloaming no skald can sweeten a verse. We carry your answer back to the Thane."]}]},
            {'cond': {'var': [V_CH18_STEP, 6]}, 'trigger': 'touch', 'commands': []},
        ],
    })
    E.append({
        'type': 'event', 'name': 'Envoy Tavi (Ashkaar)', 'at': [47, 14],
        'pages': [
            {'graphic': {'sprite': 'trainer_ASHKAAR_SOLDIER_F', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'if': f'$game_variables[{V_CH18_STEP}] == 4', 'then': [{'script': envoys_rb}],
                           'else': ["Tavi (Ember-Captain): I walked across Velmora to hear an honest answer. You gave me one. Fair wind, Unimprinted."]}]},
            {'cond': {'var': [V_CH18_STEP, 6]}, 'trigger': 'touch', 'commands': []},
        ],
    })
    # Step trigger across the Dusk-Chapel Steps so player cannot miss the V139 == 4 -> 5 envoy beat!
    for tx in (43, 44, 45):
        E.append({
            'type': 'event', 'name': f'Envoy Chapel Step Trigger {tx}', 'at': [tx, 16],
            'pages': [
                {'trigger': 'touch', 'commands': []},
                {'cond': {'var': [V_CH18_STEP, 4]}, 'trigger': 'touch', 'through': True, 'commands': [{'script': envoys_rb}]},
                {'cond': {'var': [V_CH18_STEP, 5]}, 'trigger': 'touch', 'commands': []},
            ],
        })

    # --- C. ABBESS OF THE TWILIGHT CLOISTER (EL_TWILIGHT_CLOISTER) & QUIET WAY BOARD ---
    abbess_rb = (
        'if defined?(pf_trial_ready?) && pf_trial_ready?(:ABBESS)\n'
        '  pf_trial_talk(:ABBESS)\n'
        'else\n'
        '  pbMessage(_INTL("Abbess of the Twilight Cloister: The last trial of Elowen\'s Quiet Way is simple and terrible — walk the seven dusk-chapels without speaking a single word."))\n'
        '  if $player && $player.badge_count >= 16\n'
        '    if !pfm?(:el_twilight_cloister_done)\n'
        '      if pbConfirmMessage(_INTL("Begin the Silent Walk of the Twilight Cloister now?"))\n'
        '        ok = true\n'
        '        pbSEPlay("Anim/HealBell", 60, 118) rescue nil\n'
        '        c1 = pbMessage(_INTL("Chapel I — Lost Child: \'Which way to the lantern market?\'"), [_INTL("Point silently toward the lamps."), _INTL("Tell her to head south.")], 1)\n'
        '        ok = false if c1 != 0\n'
        '        if ok\n'
        '          pbSEPlay("Anim/HealBell", 60, 108) rescue nil\n'
        '          c2 = pbMessage(_INTL("Chapel IV — Thornguard: \'Outlander. Have you nothing to say for yourself?\'"), [_INTL("Hold his gaze in stillness."), _INTL("Answer him sharply.")], 1)\n'
        '          ok = false if c2 != 0\n'
        '        end\n'
        '        if ok\n'
        '          pbSEPlay("Anim/HealBell", 65, 92) rescue nil\n'
        '          $game_screen.start_flash(Color.new(210, 225, 255, 110), 16) rescue nil\n'
        '          c3 = pbMessage(_INTL("Chapel VII — Moth-Grey Echo: ..."), [_INTL("Bow your head without a sound."), _INTL("Call out to her.")], 1)\n'
        '          ok = false if c3 != 0\n'
        '        end\n'
        '        if ok\n'
        '          pbSEPlay("Anim/HealBell", 80, 128) rescue nil\n'
        '          $game_screen.start_flash(Color.new(255, 232, 165, 140), 20) rescue nil\n'
        '          pbWait(0.45)\n'
        '          pbMessage(_INTL("Abbess: You heard the forest without answering over it. Take the Quiet Way\'s final blessing."))\n'
        '          pbReceiveItem(:MAGICALSEED, 3)\n'
        '          pf_resonance_add(2) if defined?(pf_resonance_add)\n'
        '          pfm_set(:el_twilight_cloister_done) if defined?(pfm_set)\n'
        '        else\n'
        '          pbMessage(_INTL("Abbess: You spoke — gently, kindly, yet still a voice. The cloister forgives; return whenever you are ready to walk in stillness."))\n'
        '        end\n'
        '      end\n'
        '    else\n'
        '      pbMessage(_INTL("Abbess: You hold the Evergreen stillness of the Twilight Cloister. Walk softly, walker."))\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Abbess of the Twilight Cloister', 'at': [44, 12],
        'pages': [{'graphic': {'sprite': 'NPC 22', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': abbess_rb}]}],
    })

    # --- D. OPTIONAL CAMEO: SHIV ("DREAMWALKER", CAMEOS §7, S187, after Gym 17 / badges >= 17!) ---
    shiv_rb = (
        f'if $game_switches[{S_SHIV_DONE}]\n'
        '  pbMessage(_INTL("\\\\pf[SHIV,happy]Shiv: Careful what you dream in endless dusk, lighthouse. Come back after the Festival."))\n'
        '  if $game_switches[160] && pbConfirmMessage(_INTL("Challenge Champion Shiv to a Lv. 100 post-game Dreamwalker rematch?"))\n'
        '    won2 = if defined?(Prismfall) && Prismfall.respond_to?(:cameo_battle)\n'
        '             Prismfall.cameo_battle(:FESTIVAL_SHIV, "Shiv", 2)\n'
        '           else\n'
        '             setBattleRule("canLose")\n'
        '             TrainerBattle.start(:FESTIVAL_SHIV, "Shiv", 2)\n'
        '           end\n'
        '    if won2\n'
        '      pbMessage(_INTL("\\\\pf[SHIV,happy]Shiv: Still wide awake at full tilt. Guess Ayrith\'s Champion owes you a bow, lighthouse."))\n'
        '    else\n'
        '      $player.heal_party if $player\n'
        '      pbMessage(_INTL("\\\\pf[SHIV,happy]Shiv: Caught you nodding off there. Shake it out. I\'ll be waiting right by this lantern."))\n'
        '    end\n'
        '  end\n'
        f'elsif ($player && $player.badge_count >= 17) || $game_variables[{V_CH18_STEP}].to_i >= 6\n'
        '  pbMessage(_INTL("\\\\pf[SHIV,happy]Shiv: Met you already. You were standing on a ferry, glowing like a lighthouse."))\n'
        '  if defined?(Prismfall::Ledger) && !Prismfall::Ledger.game_overs_found.empty?\n'
        '    pbMessage(_INTL("\\\\pf[SHIV,neutral]Shiv: ...You\'ve done this before, haven\'t you. I can smell the other nights on you."))\n'
        '  end\n'
        '  pbMessage(_INTL("\\\\pf[SHIV,neutral]Shiv: Dreams leak through your Glass like water through a roof. I followed one too far."))\n'
        '  pbMessage(_INTL("\\\\pf[SHIV,neutral]Shiv: Spent the evening sorting a lost name, a half-said sentence, and a stray dreamer here."))\n'
        '  pbMessage(_INTL("\\\\pf[SHIV,happy]Shiv: Before I head back down the dream-road, want to see what Ayrith\'s Champion fights like?"))\n'
        '  if pbConfirmMessage(_INTL("Accept Shiv\'s Dreamwalker challenge?"))\n'
        '    won = if defined?(Prismfall) && Prismfall.respond_to?(:cameo_battle)\n'
        '            Prismfall.cameo_battle(:FESTIVAL_SHIV, "Shiv", 1)\n'
        '          else\n'
        '            setBattleRule("canLose")\n'
        '            TrainerBattle.start(:FESTIVAL_SHIV, "Shiv", 1)\n'
        '          end\n'
        '    if won\n'
        '      pbMessage(_INTL("\\\\pf[SHIV,happy]Shiv: Ha! Not bad, lighthouse. Ambipom\'s going to sulk all the way back to Ayrith."))\n'
        '      pbReceiveItem(:DUSKSTONE)\n'
        '      pfm_item(:DREAM_MIST, 1, "Dream Mist") if defined?(pfm_item)\n'
        f'      $game_switches[{S_SHIV_DONE}] = true\n'
        f'      $game_variables[{V_CAMEOS_DONE}] = $game_variables[{V_CAMEOS_DONE}].to_i + 1\n'
        '      $game_map.need_refresh = true\n'
        '    else\n'
        '      $player.heal_party if $player\n'
        '      pbMessage(_INTL("\\\\pf[SHIV,happy]Shiv: Slept right through that turn, didn\'t you? Shake it off and catch your breath."))\n'
        '      pbMessage(_INTL("\\\\pf[SHIV,neutral]Shiv: I\'m not going anywhere until dusk lifts. Around here, that gives us plenty of time."))\n'
        '    end\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[SHIV,happy]Shiv: Met you already, lighthouse. On a ferry that hasn\'t docked in your dreams yet."))\n'
        '  pbMessage(_INTL("\\\\pf[SHIV,neutral]Shiv: Go let Lady Celestine have her turn with you at the Cloister first."))\n'
        '  pbMessage(_INTL("\\\\pf[SHIV,neutral]Shiv: Once you\'re carrying seventeen badges, find me back here under the lantern."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Shiv', 'at': [50, 12],
        'pages': [
            {'graphic': {'sprite': 'SHIV', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': shiv_rb}]},
        ],
    })

    # --- E. DUSK-HONEY BAKERY BOOTH: JUNO & KESTREL (Ch18 Comedy "Phrasing" + Juno Hangout!) ---
    juno_bakery_rb = (
        f'if $game_variables[{V_CH18_STEP}].to_i.between?(4, 5) && !pfm?(:ch18_phrasing_seen)\n'
        '  pbMessage(_INTL("\\\\pf[JUNO,angry]Juno: I came south to shout at Prince Caedmon about the Forest Compact! He\'s my COUSIN. He\'s my cousin and an IDIOT."))\n'
        '  pbMessage(_INTL("\\\\pf[JUNO,happy]Juno: Anyway! I borrowed the bakery oven and made dusk-honey cakes! Lady Celestine, do you like them?"))\n'
        '  pbMessage(_INTL("\\\\pf[CELESTINE,neutral]Celestine: ..."))\n'
        '  pbMessage(_INTL("\\\\pf[CELESTINE,happy]Celestine: I have never had anything like them."))\n'
        '  pbMessage(_INTL("\\\\pf[JUNO,happy]Juno: Really?!"))\n'
        '  pbMessage(_INTL("\\\\pf[CELESTINE,happy]Celestine: I will remember them for the rest of my life."))\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,deadpan]Kestrel: She can\'t lie."))\n'
        '  pbMessage(_INTL("\\\\pf[CELESTINE,smug]Celestine: I cannot lie. I can, however, PHRASE."))\n'
        '  pbMessage(_INTL("\\\\pf[JUNO,crying]Juno: KESTREL, are they bad?!"))\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,panic]Kestrel: Why are you asking ME? I ate four!"))\n'
        '  pfm_set(:ch18_phrasing_seen) if defined?(pfm_set)\n'
        '  pf_bond_add(:JUNO, 1) if defined?(pf_bond_add)\n'
        'else\n'
        '  n = defined?(pfm_count) ? pfm_count(:juno_cakes_hangout) : 0\n'
        '  if n == 0\n'
        '    pbMessage(_INTL("\\\\pf[JUNO,happy]Juno: Pull up a stool! Second batch of dusk-honey cakes — half as much cinnamon, twice as much honey."))\n'
        '    pbMessage(_INTL("\\\\pf[CELESTINE,happy]Celestine: Markedly more traditional than the first."))\n'
        '    juno_ev = $game_map.events[@event_id] rescue nil\n'
        '    pbMoveRoute(juno_ev, [PBMoveRoute::JUMP, 0, 0]) rescue nil if juno_ev\n'
        '    pbSEPlay("GUI sel decision", 75, 115) rescue nil\n'
        '    pbWait(0.35)\n'
        '    pfm_add(:juno_cakes_hangout, 1) if defined?(pfm_add)\n'
        '    pf_bond_add(:JUNO, 1) if defined?(pf_bond_add)\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[JUNO,happy]Juno: Third batch! Even the bakery moth-lamps stopped flickering when I pulled the tray out. We\'re going to make it to Crownhaven together, alright?"))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Juno at Bakery Booth', 'at': [44, 34],
        'pages': [
            {'graphic': {'sprite': 'JUNO', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': juno_bakery_rb}]},
            {'cond': {'var': [V_CH18_STEP, 9]}, 'trigger': 'touch', 'commands': []},
        ],
    })
    E.append({
        'type': 'event', 'name': 'Kestrel at Bakery Booth', 'at': [46, 34],
        'pages': [
            {'graphic': {'sprite': 'KESTREL', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [
                 "\\pf[KESTREL,neutral]Kestrel: Not here. At the roots. After.",
             ]},
            {'cond': {'var': [V_CH18_STEP, 7]}, 'trigger': 'touch', 'commands': []},
        ],
    })

    # --- F. LANTERN-MOTH MARKET PLAZA: GO_FAIR_BARGAIN, DESERTERS, HATENNA "HUSH", NA_SWEETROT / EL_ENCORE ---
    fair_bargain_rb = (
        '$game_screen.start_flash(Color.new(255, 220, 130, 110), 16) rescue nil\n'
        'pbSEPlay("Anim/HealBell", 55, 135) rescue nil\n'
        'pbMessage(_INTL("Moth Vendor: For you? Something special. The answer to your mother\'s last question."))\n'
        'pbMessage(_INTL("Mother\'s letter — the last line: \'Did I do right by you?\'"))\n'
        'c = pbMessage(_INTL("What will you do?"), [_INTL("Buy it."), _INTL("Ask what it costs."), _INTL("Walk on.")], 3)\n'
        'if c == 0\n'
        '  $game_screen.start_flash(Color.new(255, 215, 115, 130), 18) rescue nil\n'
        '  pbMessage(_INTL("Moth Vendor: Lovely. No need to ask the price. You\'ll pay it either way."))\n'
        '  c2 = pbMessage(_INTL("The glass jar glows warmly in her palm."), [_INTL("Take the jar."), _INTL("Ask the price first.")], 2)\n'
        '  if c2 == 0\n'
        '    if defined?(Prismfall) && Prismfall.respond_to?(:game_over)\n'
        '      Prismfall.game_over(:GO_FAIR_BARGAIN)\n'
        '    else\n'
        '      pbMessage(_INTL("GAME OVER — The price was your name. You are very happy now, as a lantern-moth, and you will glow at every dusk."))\n'
        '    end\n'
        '  else\n'
        '    pbMessage(_INTL("Moth Vendor: Oh, you\'ve been talking to HER. Your name, sweetheart. Just your name. ...No? Then no."))\n'
        '  end\n'
        'elsif c == 1\n'
        '  pbMessage(_INTL("Moth Vendor: Oh, you\'ve been talking to HER. Your name, sweetheart. Just your name. ...No? Then no."))\n'
        'else\n'
        '  pbMessage(_INTL("Moth Vendor: Wise little walker. The jar will keep."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Lantern-Moth Vendor (GO_FAIR_BARGAIN)', 'at': [34, 41],
        'pages': [{'graphic': {'sprite': 'trainer_BEAUTY', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': fair_bargain_rb}]}],
    })
    E.append(_make_npc('Dusk-Honey Vendor', (28, 41), 'NPC 18', 'down', [
        "Honey Vendor: Fresh dusk-honey comb from the lower boughs — guaranteed truthful weight, because nobody in Gloaming can shave an ounce!",
        "Honey Vendor: Lady Juno bought three jars this morning. We're still sweeping up flour.",
    ]))
    E.append(_make_npc('Moth-Silk Weaver', (46, 41), 'trainer_AROMALADY', 'down', [
        "Silk Weaver: Celestine's Storybook Cloister lies on the northeast terrace. Every door and guest inside is oath-bound to the truth — mind how they phrase it!",
    ]))
    sweetrot_courier_rb = (
        f'if $game_switches[{S_PECHARUNT}]\n'
        '  pbMessage(_INTL("Nadir Tea-Runner: Word just came up the Blind Road — the pink crystals in the Lightless Deep went dark and the Sweet Market woke up!"))\n'
        '  pbMessage(_INTL("Nadir Tea-Runner: If you stop back at Underveil\'s Moon Market, Larch\'s kelp tea quest (NA_SWEETROT) is open — a grateful Poltchageist is waiting for you there!"))\n'
        'else\n'
        '  pbMessage(_INTL("Nadir Tea-Runner: Strange sweet fog keeps drifting up from the Blindwater shafts below Underveil. And down in Saltmere, Dorian\'s been asking for an Encore partner (EL_ENCORE) too."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Nadir Tea-Runner (NA_SWEETROT / EL_ENCORE)', 'at': [52, 41],
        'pages': [{'graphic': {'sprite': 'NPC 14', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': sweetrot_courier_rb}]}],
    })

    # Deserters from both armies (canon truth-lines + Hatenna "Hush" Lv 50 Magic Bounce gift!)
    E.append(_make_npc('Isenmar Deserter', (66, 41), 'trainer_ISENMAR_SOLDIER_M', 'down', [
        "Isenmar Harpooner: Walked the length of Velmora to the one town where nobody can lie to us. Turns out we can't lie here either.",
        "Isenmar Harpooner: I ran because I liked it. The first one. I liked it. I'm not going back to find out if I'd like the second.",
    ]))
    E.append(_make_npc('Ashkaar Deserter', (68, 41), 'trainer_ASHKAAR_SOLDIER_M', 'down', [
        "Ashkaar Dragon-Rider: My dragon wouldn't fly at children. I'm not braver than my dragon.",
    ]))
    hush_gift_rb = (
        'if $game_self_switches[[440, @event_id, "A"]]\n'
        '  pbMessage(_INTL("Quiet Deserter: Is Hush sleeping better with you? Good. Keep her somewhere the war drums don\'t reach."))\n'
        'else\n'
        '  pbMessage(_INTL("Quiet Deserter: She feels what people feel. In the camp, she screamed for a week. Here she\'s quiet."))\n'
        '  pbMessage(_INTL("Quiet Deserter: Take her somewhere quieter still. Is there anywhere?"))\n'
        '  if pbConfirmMessage(_INTL("Accept Hatenna \\"Hush\\" (Lv. 50, Magic Bounce)?"))\n'
        '    pkmn = Pokemon.new(:HATENNA, 50)\n'
        '    pkmn.name = "Hush"\n'
        '    pkmn.ability_index = 2\n'
        '    if pbAddPokemon(pkmn)\n'
        '      $game_self_switches[[440, @event_id, "A"]] = true\n'
        '      $game_map.need_refresh = true\n'
        '      pbMessage(_INTL("Quiet Deserter: Thank you. Look after her — she hears the truth before you even say it."))\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Ashkaar Deserter (Hatenna Hush Gift)', 'at': [70, 41],
        'pages': [{'graphic': {'sprite': 'trainer_ASHKAAR_SOLDIER_F', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': hush_gift_rb}]}],
    })

    # --- G. SW QUEEN MAELIS'S DUSK-GARDEN (ROYAL WRIT!) ---
    maelis_rb = (
        'if pfm_has?(:ROYAL_WRIT) || $game_self_switches[[440, @event_id, "A"]]\n'
        '  pbMessage(_INTL("\\\\pf[MAELIS,smug]Queen Maelis: Carry my writ cleanly, walker. When I disown Caedmon\'s Compact, I want all of Crownhaven to know which side Elowen chose."))\n'
        'else\n'
        '  pbSEPlay("GUI sel cursor", 70, 125) rescue nil\n'
        '  pbWait(0.3)\n'
        '  pbMessage(_INTL("\\\\pf[MAELIS,neutral]Queen Maelis: My son thinks the forest is a resource. I\'ve been queen for sixty years. The forest is the SOVEREIGN."))\n'
        '  pbMessage(_INTL("\\\\pf[MAELIS,neutral]Queen Maelis: I\'m just the gardener it tolerates."))\n'
        '  pbMessage(_INTL("\\\\pf[MAELIS,smug]Queen Maelis: He thinks I\'m resting. I am. I\'m resting the way a bow rests when it\'s strung."))\n'
        '  pbMessage(_INTL("\\\\pf[MAELIS,neutral]Queen Maelis: Take this. It opens the Wardguard\'s escort to Crownhaven, whatever the Accord thinks of you. When I disown his Compact, I want it known that I\'d already chosen a side."))\n'
        '  pfm_item(:ROYAL_WRIT, 1, "Royal Writ") if defined?(pfm_item)\n'
        '  $game_self_switches[[440, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Queen Maelis', 'at': [20, 61],
        'pages': [{'graphic': {'sprite': 'MAELIS', 'dir': 'up'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': maelis_rb}]}],
    })
    E.append(_make_npc('Thornguard Escort W', (16, 56), 'trainer_THORNGUARD', 'right', [
        "Thornguard Escort: Her Majesty's dusk-garden is quiet by royal custom. She asked that you be admitted without hindrance.",
    ]))
    E.append(_make_npc('Thornguard Escort E', (24, 56), 'trainer_THORNGUARD', 'left', [
        "Thornguard Escort: Prince Caedmon ordered us to watch Her Majesty's 'rest.' None of us is foolish enough to tell Queen Maelis what to prune.",
    ]))

    # --- H. SOUTH GATE CHAPTER 18 CLOSE (V139 == 8 -> 9, V102 = 19, Ogerpon farewell!) ---
    ch18_close_rb = (
        'pbSEPlay("Wind", 70, 90) rescue nil\n'
        '$game_screen.start_flash(Color.new(255, 232, 185, 85), 22) rescue nil\n'
        'pbWait(0.5)\n'
        f'if $game_switches[{S_OGERPON}]\n'
        '  Pokemon.play_cry(:OGERPON, 0, 78, 92) rescue nil\n'
        '  pbWait(0.55)\n'
        'end\n'
        'pbMessage(_INTL("\\\\pf[CELESTINE,neutral]Celestine: One badge left, little walker. Sigrun\'s."))\n'
        'pbMessage(_INTL("\\\\pf[CELESTINE,neutral]Celestine: She\'s the only Warden in Velmora who\'s harder to talk to than me."))\n'
        'pbMessage(_INTL("\\\\pf[CELESTINE,neutral]Celestine: I can\'t come with you. Gloaming is the only place I\'m true. Everywhere else, I\'m just old."))\n'
        f'$game_variables[{V_CH18_STEP}] = 9\n'
        f'$game_variables[{V_STORY_CHAPTER}] = 19 if $game_variables[{V_STORY_CHAPTER}].to_i < 19\n'
        'pfm_quest(:ch18_eighteen_roads, "Eighteen Roads", "South-west through the Thornwar Marches to Wyrmrest. Gym 18. Then Crownhaven.") if defined?(pfm_quest)\n'
        '$game_self_switches[[440, @event_id, "A"]] = true\n'
        '$game_map.need_refresh = true'
    )
    E.append({
        'type': 'event', 'name': 'Celestine at South Gate', 'at': [43, 63],
        'pages': [
            {'trigger': 'touch', 'commands': []},
            {'cond': {'var': [V_CH18_STEP, 8]}, 'graphic': {'sprite': 'CELESTINE', 'dir': 'left'},
             'trigger': 'action', 'move': 'fixed',
             'commands': [{'if': f'$game_variables[{V_CH18_STEP}] == 8', 'then': [{'script': ch18_close_rb}],
                           'else': ["\\pf[CELESTINE,happy]Celestine: Walk gently through the Marches, little walker. Sigrun weighs every promise."]}]},
        ],
    })
    for gx in (39, 40, 41, 42):
        E.append({
            'type': 'event', 'name': f'Ch18 Close Trigger {gx}', 'at': [gx, 64],
            'pages': [
                {'trigger': 'touch', 'commands': []},
                {'cond': {'var': [V_CH18_STEP, 8]}, 'trigger': 'touch', 'through': True, 'commands': [{'script': ch18_close_rb}]},
                {'cond': {'var': [V_CH18_STEP, 9]}, 'trigger': 'touch', 'commands': []},
            ],
        })

    # Additional living villagers for warm twilight atmosphere
    E.append(_make_npc('Lantern Keeper', (18, 37), 'NPC 11', 'down', [
        "Lantern Keeper: Every lamp in Gloaming burns moth-pollen oil. Stay on the lit stones when dusk thickens!",
    ]))
    E.append(_make_npc('Root-Gardener', (54, 36), 'NPC 08', 'down', [
        "Root-Gardener: Our cottages aren't hammered together — we sing saplings into rooms over thirty winters. The Great Tree shares its bark with anyone who keeps the oath.",
    ]))

    # Collectibles (2 visible items + 1 hidden item!)
    E.append(_visible_item((73, 63), 'FAIRYFEATHER', 'Item (Fairy Feather)'))
    E.append(_visible_item((11, 61), 'SHINYSTONE', 'Item (Shiny Stone)'))
    E.append(_hidden_item((53, 63), 'MAGICALSEED', 'HiddenItem (Magical Seed)'))

    # Town Signs & Quiet Way Lantern Board (ALL placed on solid signpost/shrine tiles -> 0 over_trigger!)
    E.append({
        'type': 'event', 'name': 'Quiet Way Lantern Board', 'at': [38, 11],
        'pages': [{'trigger': 'action', 'commands': [{
            'script': 'if defined?(pf_trial_board)\n  pf_trial_board(:ELOWEN)\nelse\n  pbMessage(_INTL("QUIET WAY LANTERN BOARD — Elowen Trials posted beneath the Great Tree."))\nend'
        }]}],
    })
    E.append(_sign('Gloaming Town Sign', (16, 36),
                   "GLOAMING — 'Houses grown, not built. Speak only what is true; ask what every bargain costs.'"))
    E.append(_sign('Storybook Cloister Sign', (54, 14),
                   "GLOAMING GYM 17 — THE STORYBOOK CLOISTER. Warden Celestine Aubade (Fairy / Fairy Tale Double Battle)."))
    E.append(_sign('Great Tree Sign', (28, 16),
                   "THE GREAT TREE ROOTS — Dusk-Chapel of the Hymn of Return."))
    E.append(_sign('Dusk-Garden Sign', (16, 54),
                   "QUEEN MAELIS'S DUSK-GARDEN — 'Forty years of twilight roses.'"))

    # ---- 8. Reserve Protection Mask & Place Props, Lanterns, Bridges, Groves ----
    keep_pts = [tuple(e['at']) for e in E] + [
        (23, 17), (61, 15), (13, 37), (27, 36), (38, 36),
        (22, 21), (22, 27), (60, 21), (60, 27),
        (20, 46), (20, 52), (41, 46), (41, 52), (63, 46), (63, 52),
        (41, 65), (41, 66), (1, 39), (2, 39), (3, 39),
        (19, 53), (20, 53), (21, 53), (20, 54), (60, 17), (61, 17), (62, 17),
    ]
    prot = reserve_mask(m, keep_pts, pad=1)

    # Cedar Footbridge over the SE Twilight Brook Pond (x=61..65, y=56..61)
    for y in range(55, 63):
        if m.cls[y, 63] in ('w', 'W') or m.cls[y, 62] in ('w', 'W'):
            for dx, bx in enumerate((61, 62, 63, 64)):
                pt = BRIDGE_P[0] if dx == 0 else (BRIDGE_P[2] if dx == 3 else BRIDGE_P[1])
                m.over.append((1, bx, y, pt))
                m.taken[y, bx] = True

    # Place solid wooden signposts at sign spots that aren't already on building walls!
    for sx, sy in ((16, 36), (54, 14), (28, 16), (16, 54)):
        m.over.append((1, sx, sy, P1('pf_signpost') if 'pf_signpost' in STAMPS else P1('lm_bollard')))
        if 'pf_signpost' in STAMPS:
            st = STAMPS['pf_signpost']['layers']
            m.over.append((2, sx, sy - 1, int(st[2][0][0] or st[1][0][0])))
            m.over.append((1, sx, sy, int(st[1][1][0])))
        m.taken[sy, sx] = True

    # Glowing Moth-Lantern Posts, Rose Planters & Benches across all 3 tiers!
    # (Hand-Off A7: enriched Lantern-Moth Market lantern ring + Dusk-Chapel Alcove framing around Shiv [50, 12]!)
    lantern_pts = [
        (18, 18), (27, 18), (36, 17), (51, 17), (56, 18), (66, 18),
        (37, 12), (47, 12), (52, 12),  # Dusk-chapel alcove & Shiv's lantern-lit shrine
        (9, 37), (17, 37), (25, 36), (32, 36), (43, 36), (56, 36), (64, 37),
        (26, 41), (31, 41), (38, 41), (43, 41), (49, 41), (55, 41), (63, 41),  # Lantern-Moth Market stall lanterns
        (26, 44), (37, 44), (47, 44), (58, 44),
        (14, 55), (26, 55), (37, 55), (45, 55), (37, 62), (45, 62), (57, 54), (67, 54),
    ]
    for lx, ly in lantern_pts:
        if not prot[ly, lx] and m.inb(lx, ly - 2) and not m.cliff[ly, lx] and not m.taken[ly, lx]:
            st = STAMPS['pf_lantern']
            for dy in range(st['h']):
                for z in (1, 2):
                    t = st['layers'][z][dy][0]
                    if t:
                        m.over.append((z, lx, ly - 2 + dy, t))
            m.taken[ly, lx] = True

    # Extra Dusk-Market Craft Stall (`pf_stall0` at (39, 39)) between Moth-Vendor (33,39) & Silk-Weaver (45,39)!
    if can_put_clean(m, 'pf_stall0', 39, 39, on='.cfgd', prot=prot):
        m.stamp('pf_stall0', 39, 39)

    # Lush Dusk-Rose Planters & Wooden Benches (including Dusk-Chapel Alcove & Market Courtyard!)
    for px, py in ((14, 59), (24, 59), (14, 62), (24, 62), (35, 19), (51, 19), (44, 31), (47, 31),
                   (30, 40), (36, 40), (42, 40), (48, 40), (54, 40)):
        if can_put_clean(m, 'pf_planter0', px, py, on='.cfgd', prot=prot):
            m.stamp('pf_planter0', px, py)
    for bx, by in ((31, 18), (47, 18), (41, 36), (48, 36), (29, 44), (53, 44), (17, 62), (23, 62)):
        if can_put_clean(m, 'pf_logbench', bx, by, on='.cfgd', prot=prot):
            m.stamp('pf_logbench', bx, by)

    # Dense Enchanted Pink-Blossom, Teal & Dark-Woodland Canopy Groves framing every terrace!
    groves = [
        (5, 11, 5, 3.0), (14, 11, 4, 2.5), (34, 6, 5, 2.8), (48, 6, 4, 2.5), (75, 11, 6, 3.2),
        (4, 25, 5, 2.6), (76, 26, 5, 2.8), (78, 42, 6, 3.2), (4, 44, 5, 2.8),
        (7, 56, 6, 3.2), (31, 54, 4, 2.5), (76, 56, 6, 3.2), (49, 58, 4, 2.4),
        (10, 65, 5, 2.8), (30, 65, 5, 2.8), (50, 65, 5, 2.8), (70, 65, 5, 2.8),
    ]
    for gi, (gx, gy, cnt, rad) in enumerate(groves):
        place_canopy_grove(m, gx, gy, GLOAM_CANOPY, count=cnt, radius=rad, on='.tT', seed=440 + gi, prot=prot)

    # Festive Amber Lantern-Moth Festoon Garlands strung across the Market Plaza & Dusk-Chapel Alcove!
    add_festoon_strings(m, [
        (26, 37, 37, 37), (44, 37, 56, 37), (26, 42, 56, 42),
        (27, 39, 55, 39), (30, 44, 52, 44),  # Rich Lantern-Moth Market overhead garlands!
        (36, 15, 51, 15), (46, 11, 53, 11),  # Dusk-Chapel & Shiv alcove garland!
        (18, 19, 28, 19), (56, 19, 66, 19),
    ])

    # Paint map & dress water glints + scattered dusk-rose petals!
    m.paint()
    add_water_glints(m, water_cls='wW', seed=440, density=0.07)

    # Scatter glowing fairy dusk-petals & mossy stones on open walkways/gardens (for rich rubric layer2/layer3!)
    rng = random.Random(44099)
    petals = P1('mn_petals')
    leaves = [P1('mn_leaves0'), P1('mn_leaves1'), P1('mn_leaves2')]
    for y in range(2, H - 2):
        for x in range(2, W - 2):
            if m.cliff[y, x] or m.taken[y, x] or m.cls[y, x] in ('w', 'W', 'T'):
                continue
            if (x, y) in keep_pts or (x, y) == (13, 37):
                continue
            if int(m.L[1, y, x]) == 0 and int(m.L[2, y, x]) == 0:
                r = rng.random()
                if m.ht[y, x] == 0 and r < 0.28:
                    m.L[1, y, x] = petals if r < 0.16 else rng.choice(leaves)
                elif m.ht[y, x] >= 1 and r < 0.22:
                    m.L[1, y, x] = petals if r < 0.13 else rng.choice(leaves)
            elif int(m.L[2, y, x]) == 0 and m.cls[y, x] in ('f', 'c', 'd', 'g') and rng.random() < 0.12:
                m.L[2, y, x] = petals

    # Seal unconnected perimeter edges cleanly (only West Gate x=0 y=38..40 & South Gate y=67 x=39..43 open!)
    open_edges = [(0, gy) for gy in (38, 39, 40)] + [(gx, 67) for gx in (39, 40, 41, 42, 43)]
    seal_unconnected_edges(m, open_cells=open_edges)

    # Resolve to real TS 55 tile IDs + Crisp Hand-Off A7 depthkit Cast Shadows on Market Stalls, Dusk-Chapels & Civic Halls!
    Lr = RC.resolve(m.L, TID_OUT).astype(np.int32)
    _fix_autotiles(Lr)
    _strip_tag2_grass(Lr, TID_OUT)

    import depthkit as DK
    market_boxes = [
        (38, 9, 2, 3), (48, 9, 2, 3),             # Twin Dusk-Chapels
        (27, 39, 3, 2), (33, 39, 3, 2), (39, 39, 3, 2), (45, 39, 3, 2), (51, 39, 3, 2), (66, 39, 3, 2),  # Market Stalls
        (35, 29, 8, 7),                           # Dusk-Honey Bakery
    ]
    Lr, sh440 = DK.apply_cast_shadows(
        Lr, TID_OUT,
        building_rects=market_boxes,
        avoid_pts=keep_pts + [(13, 37), (50, 12), (50, 13)],
        auto_detect=False,
        east_shadows=True,
        building_south_ao=True,
        cliff_ao=False,
        bridge_shadows=False,
        prop_shadows=False,
        water_cliff_shadows=False,
    )
    print(f'  [440 depthkit] market+chapel shadows={sh440["total"]}')

    # Guard HealingSpot (13, 37) completely clean of L1/L2 decor
    Lr[1, 37, 13] = 0
    Lr[2, 37, 13] = 0
    # Guarantee hidden item (53, 63) has L2 == 0
    Lr[2, 63, 53] = 0

    PG.guard(Lr, TID_OUT, [tuple(e['at']) for e in E] + [tuple(GLOAM_HEAL_SPOT[1:])], 'Map 440 Gloaming')
    _verify_map_strict(
        Lr, TID_OUT, E, start=(13, 37), label='Map 440 Gloaming (84x68 Grand v2)',
        check_rubric=True, check_border_leaks=True, outdoor=True,
        must_be_clear=[(13, 37), (23, 17), (61, 15), (27, 36), (1, 39), (41, 65)],
    )

    spec = {
        'id': 440,
        'name': 'Gloaming',
        'bgm': 'Natural Park',
        'field': 'FAIRY_TALE',
        'map_audio': {'bgm': 'Town - Elowen', 'bgs': ''},
        'tone': [4, -6, 22, 0],   # Luminous permanent dusk: violet-rose glow that stays readable under PBDayNight!
        'metadata': {
            'Name': 'Gloaming',
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': True,
            'HealingSpot': GLOAM_HEAL_SPOT,
            'MapPosition': GLOAM_POS,
            'BattleBack': 'forest',
        },
        'biome': 'city',
        'tileset': TID_OUT,
        'events': E,
    }
    _write_spec(440, Lr, spec, '440_gloaming.yaml',
                '# GENERATED by mapgen/layouts/gloaming_town.py (Batch 5A Grand v2): Gloaming 84x68 Permanent-Dusk Sanctuary.\n')
    return Lr


# =================================================================================================
# 2. MAP 441 — GLOAMING POKÉMON CENTER (21x16, TS 34 — Bespoke Twilight Botanical Conservatory)
#    Built cleanly via imported `pckit.py` verified primitives & verified via `PCK.verify_grand_pc`
#    (ZERO edits to pckit.py; ZERO fake stairs; ZERO waffle stickers; ZERO floating mini-marts;
#     0px black void in 512x384 arrival viewport; HealingSpot synced to [440, 13, 37]!)
# =================================================================================================
def build_441():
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
        'rest_bench': ((3, 9), (4, 9)), 'board': (15, 12),
        'npc_spots': ((6, 10), (14, 9), (7, 12)),
    }

    L = np.zeros((3, H, W), dtype=np.int32)
    ts34 = R.tilesets()[TID_INT]
    cfg = PCK.THEMES['verdance']

    # Sculpted 21x16 Conservatory footprint (subtle outer corner chamfers outside arrival camera -> 0px void!)
    chamfers = ((1, 13, 1, 13), (19, 13, 19, 13))
    floor = PCK._build_floor_mask(W, H, cx, fy0, fy1, vy, ey, chamfers=chamfers)
    PCK._seam_vaulted_walls(L, floor, cfg)

    # Emerald-diamond glass wings + sage-marble central garden sanctuary + smooth twilight indoor lawn!
    PCK._put_wing_floor(L, 'glass', 1, fy0, 6, fy1, mask=floor)
    PCK._put_wing_floor(L, 'glass', 14, fy0, 19, fy1, mask=floor)
    PCK._put_9slice(L, PCK.SAGE_MARBLE, 7, fy0, 13, fy1, z=0, mask=floor)
    PCK._put_9slice(L, PCK.SAGE_MARBLE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    PCK._put_9slice(L, PCK.SAGE_MARBLE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)
    for yy in range(4, 12):
        for xx in range(2, 6):
            if floor[yy, xx]:
                L[0, yy, xx] = PCK.SUNLIT_LAWN[(yy % 2) * 2 + (xx % 2)]

    # Harmonized Gen 4/5 botanical emerald-moss & cedar runner (ZERO Gen-3 yellow borders/stickers!)
    PCK._put_rug(L, PCK.EMERALD_MOSS_RUG, cx - 1, 8, cx + 1, ey, z=1, mask=floor)

    # Panoramic Glass Conservatory North Facade + Timber Pilasters + Media Wall (clear of y=2 counter caps!)
    PCK._put_grid_force(L, PCK.GLASS_WIN_L, 2, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_TIMBER, c_x0 - 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.MODERN_WIN_2X2, 8, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.MODERN_WIN_2X2, 11, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_TIMBER, c_x1 + 1, 1, z_rows=(1, 1))
    PCK._place_wall_media(L, anc, cfg)

    # Center-North Recessed Spotless Emerald-and-Gold Botanical Counter (x=7..13, y=5, walnut-mahogany rails, ZERO plant barricades!)
    counter_cells = []
    shadow_casters = []
    PCK._paint_healing_sanctuary(L, ts34, anc, 'emerald_recessed', counter_cells, shadow_casters,
                                 pier_kind='timber', plant_key='ficus')
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 6, 5)
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 14, 5)

    # West Twilight Conservatory Grove: 3x3 Indoor Tree + Dusk Flowerbed + Wooden Garden Rest Bench + Tea Table!
    PCK._put_grid_force(L, PCK.INDOOR_TREE_3X3, 2, 4, z_rows=(2, 1, 1))
    PCK._put_grid_force(L, PCK.FLOWERBED_2X2, 1, 11, z_rows=(1, 1))
    rb0, rb1 = anc['rest_bench']
    PCK._put_sofa_solid(L, ts34, PCK.WOOD_BENCH, rb0[0], rb0[1])
    PCK._put_coffee_table(L, 3, 11, props=[(0, 0, 4557), (1, 0, 4541)])
    PCK._put_pair_prop(L, PCK.PLANTS['fern'], 1, 8)
    shadow_casters.extend([('top', x, 7) for x in (2, 3, 4)])

    # East Herbarium & Moth-Lantern Nook: Bonsai + Herb Bottle Shelf + Flower Cart + Lanterns + Circular Easel!
    PCK._put_grid_force(L, PCK.BONSAI, 17, 4, z_rows=(2, 1))
    PCK._put_grid_force(L, PCK.PANTRY_BOTTLES, 18, 6, z_rows=(2, 1))
    PCK._put_grid_force(L, PCK.FLOWERBED_2X2, 17, 9, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.FLOWER_CART, 17, 11, z_rows=(2, 1))
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 19, 8)
    PCK._put_pair_prop(L, PCK.PLANTS['ficus'], 19, 11)
    bx, by = anc['board']
    PCK._put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 3391
    L[1, vy, cx + 2] = 3391

    # Automatic TS 34 Interior Cast Shadows (0 passability regressions!)
    avoid_shad = {anc['arrive']} | {(ex, ey) for ex in anc['exit_xs']}
    n_shadows = PCK.apply_interior_shadows(L, floor, ts34, shadow_casters=shadow_casters, avoid_pts=avoid_shad)

    # Canonical Events & take_events
    circular_rb = (
        'pbMessage(_INTL("WARDENS\' CIRCULAR — Gloaming Posting:"))\n'
        'pbMessage(_INTL("Celestine: \\"Every guest who enters the Storybook Cloister leaves a little wiser, or a little further south.\\""))\n'
        'pbMessage(_INTL("Juno: \\"Please tell everyone my second batch of dusk-honey cakes was genuinely good!\\""))\n'
        'pbMessage(_INTL("Celestine: \\"It was markedly more traditional than the first.\\""))\n'
    )
    screen_rb = (
        'pbMessage(_INTL("ACCORD BROADCAST — Elowen Twilight Dispatch: The Crownhaven Festival approaches. Only two Warden Seals remain across Velmora: Gloaming and Wyrmrest."))\n'
        'pbMessage(_INTL("FIELD BRIEFING (Fairy Tale): Fairy, Steel, and Dragon lore shape Celestine\'s Double Battle arena — three Dragon attacks wake the Dragon\'s Den beneath the castle!"))\n'
    )
    rest_rb = (
        'if pbConfirmMessage(_INTL("A warm lantern-lit cedar bench beneath the conservatory boughs. Rest with your Pokémon?"))\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Soft moth-light warms the glasshouse. Your Pokémon feel fully restored."))\n'
        'end'
    )

    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [cx - 1, ey], 'link': 'C440_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit Center', 'at': [cx, ey], 'link': 'C440_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [cx + 1, ey], 'link': 'C440_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'event', 'name': 'Dispatch Monitor', 'at': list(anc['screen']),
         'pages': [{'trigger': 'action', 'commands': [{'script': screen_rb}]}]},
        {'type': 'event', 'name': 'Wardens Circular Board', 'at': list(anc['board']),
         'pages': [{'trigger': 'action', 'commands': [{'script': circular_rb}]}]},
        {'type': 'event', 'name': 'Conservatory Bench W', 'at': list(rb0),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        {'type': 'event', 'name': 'Conservatory Bench E', 'at': list(rb1),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        _make_npc('Fairy-Tale Scholar', anc['npc_spots'][0], 'trainer_AROMALADY', 'right', [
            "Scholar: Warden Celestine fights a Double Battle on the Fairy Tale Field — 'the knight and the dragon,' she calls it.",
            "Scholar: Watch out for her Mimikyu's unique Z-Move, Let's Snuggle Forever! A Fairy Feather or Magical Seed from Gloaming's market can turn the page in your favor.",
        ]),
        _make_npc('Twilight Wayfarer', anc['npc_spots'][1], 'NPC 14', 'left', [
            "Wayfarer: Word of advice before you browse the lantern-moth market outside — NEVER take a glowing glass jar without asking its price first!",
            "Wayfarer: Nobody in Gloaming can lie, so they'll tell you the truth if you ask. If you don't ask... well, there are a lot of moths here.",
        ]),
    ]
    take_events = [
        {'template': 'pokecenter', 'name': 'Nurse', 'at': list(anc['nurse'])},
        {'template': 'pokecenter', 'name': 'Healing balls', 'at': list(anc['healing_balls'])},
        {'template': 'pokecenter', 'name': 'PC', 'at': list(anc['pc'])},
        {'template': 'pokecenter', 'name': 'Town Map, size(2,1)', 'at': list(anc['town_map'])},
    ]

    ev_pts = [tuple(e['at']) for e in events] + [tuple(te['at']) for te in take_events]
    PG.guard(L, TID_INT, ev_pts, 'Map 441 Gloaming Pokémon Center')

    spec = {
        'id': 441,
        'name': 'Gloaming Pokémon Center',
        'parent': 440,
        'bgm': 'Poke Center',
        'map_audio': {'bgs': ''},
        'tone': [-10, -14, 10, 8],
        'metadata': {
            'ShowArea': False,
            'HealingSpot': GLOAM_HEAL_SPOT,
            'MapPosition': GLOAM_POS,
        },
        'biome': 'interior',
        'palette': 'interior',
        'tileset': TID_INT,
        'map': '\n'.join(['.' * W] * H) + '\n',
        'tiles': PCK._tiles_list(L),
        'events': events,
        'take_events': take_events,
        '_anchors': anc,
        '_theme': 'verdance',
        '_layout': 'conservatory_town',
        '_shadows': n_shadows,
    }
    st = PCK.verify_grand_pc(L, spec, counter_cells=counter_cells,
                             label='Map 441 Gloaming Pokémon Center (conservatory_town/21x16)')
    print(f"Map 441 Gloaming Pokémon Center (Botanical Conservatory 21x16): PASS "
          f"(BFS={st['bfs_cells']}, c80={st['counters_verified']}, shad={n_shadows}, "
          f"pg={st['passguard_hits']}, ot={st['over_triggers']}, void={st['viewport_void_px']}px)")

    os.makedirs(RAW_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, '441.npy'), L.astype(np.int16))
    clean_sp = {k: v for k, v in spec.items() if not k.startswith('_')}
    with open(os.path.join(SPEC_DIR, '441_gloaming_pc.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/gloaming_town.py (Batch 5A Grand v2): Gloaming Pokémon Center (21x16 Twilight Botanical Conservatory).\n')
        f.write(yaml.safe_dump(clean_sp, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/441_gloaming_pc.yaml and data/raw/441.npy')
    return L


# =================================================================================================
# 3. MAP 442 — GLOAMING MART (12x10, TS 34 — Certified Spotless 0x8f Counter + Badge-17 Fairy Stock)
# =================================================================================================
def build_442():
    W, H = 12, 10
    L = np.zeros((3, H, W), dtype=np.int32)
    floor = np.zeros((H, W), dtype=bool)
    floor[2:9, 1:11] = True
    floor[8, 1] = False
    floor[8, 10] = False
    floor[9, 5:7] = True

    _seam_timber_ts34(L, floor, wall_rows=2)
    _put_9slice34(L, SKY_SLATE, 1, 2, 10, 8, z=0, mask=floor)
    _put_9slice34(L, SKY_SLATE, 5, 9, 6, 9, z=0, mask=floor)
    _put_9slice34(L, DARK_WOOD, 4, 2, 9, 7, z=0, mask=floor)
    _put_9slice34(L, BROWN_WOVEN_RUG, 5, 4, 7, 6, z=1, mask=floor)
    L[1, 8, 5] = 7172; L[1, 8, 6] = 7174
    L[1, 9, 5] = 7188; L[1, 9, 6] = 7190

    _put_grid34(L, WALL_PAINTING_3, 1, 0, z_rows=(1, 1))
    _put_grid34(L, WALL_WOOD_SHELF, 4, 0, z_rows=(1, 1))
    _put_grid34(L, GEO_MAP, 7, 0, z_rows=(1, 1))

    # Flush 5-tile verified spotless 0x8f L-counter wrapping Clerk at (2, 3)!
    L[1, 2, 3] = 5971
    L[1, 3, 3] = 5971
    L[1, 4, 1] = 5962
    L[1, 4, 2] = 5962
    L[1, 4, 3] = 5963
    ts34 = R.tilesets()[TID_INT]
    for cx, cy in ((3, 2), (3, 3), (1, 4), (2, 4), (3, 4)):
        t = int(L[1, cy, cx])
        assert ts34['passages'][t] == 0x8f, f'442 counter ({cx},{cy}) tile {t} pas={hex(ts34["passages"][t])} != 0x8f!'

    _put_tf34(L, 'shelf_goods', 9, 2)
    _put_tf34(L, 'shelf_bottles', 1, 6)
    _put_tf34(L, 'crate_i', 8, 5)
    L[1, 7, 10] = 3391
    L[2, 7, 9] = 2271
    L[1, 8, 9] = 2279

    # Canonical Ch18 Badge-17 Fairy/Misty Stock (ALL verified Essentials IDs!)
    mart_items = [
        'POKEBALL', 'GREATBALL', 'ULTRABALL', 'DUSKBALL', 'HEALBALL', 'TIMERBALL', 'QUICKBALL',
        'HYPERPOTION', 'MAXPOTION', 'FULLRESTORE', 'FULLHEAL', 'REVIVE', 'MAXREPEL', 'ESCAPEROPE',
        'FAIRYFEATHER', 'MISTYSEED', 'ROSELIBERRY', 'LIGHTCLAY',
    ]
    items_rb = ', '.join(':' + it for it in mart_items)
    clerk_ruby = (
        'pbMessage(_INTL("Mart Clerk: Honest dusk-prices in Gloaming — every tag is plainly marked! We stock Dusk Balls, Full Restores, Fairy Feathers, Misty Seeds, Roseli Berries, and Light Clay."))\n'
        f'pbPokemonMart([{items_rb}])'
    )

    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [5, 9], 'link': 'C440_MART', 'arrive': [5, 9, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [6, 9], 'link': 'C440_MART', 'arrive': [5, 9, 'up']},
        {
            'type': 'event', 'name': 'Mart Clerk', 'at': [2, 3],
            'pages': [{
                'graphic': {'sprite': 'NPC 19', 'dir': 'right'},
                'trigger': 'action', 'move': 'fixed',
                'commands': [{'script': clerk_ruby}],
            }],
        },
        _make_npc('Gloaming Shopper', (7, 6), 'trainer_LADY', 'right', [
            "Shopper: A Roseli Berry and a Fairy Feather right on the shelf — Celestine's Sylveon and Mimikyu won't catch me off-guard twice!",
            "Shopper: Best of all, this Mart takes real coin instead of your name.",
        ]),
    ]

    ev_pts = [(5, 9), (6, 9), (5, 8), (4, 3), (2, 5), (2, 3), (7, 6)]
    PG.guard(L, TID_INT, ev_pts, 'Map 442 Gloaming Mart')
    _verify_map_strict(L, TID_INT, events, start=(5, 8), label='Map 442 Gloaming Mart', exit_row=9)

    _write_spec(442, L, {
        'id': 442,
        'name': 'Gloaming Mart',
        'parent': 440,
        'bgm': 'Poke Mart',
        'map_audio': {'bgs': ''},
        'tone': [-10, -14, 10, 8],
        'metadata': {'MapPosition': GLOAM_POS},
        'biome': 'interior',
        'tileset': TID_INT,
        'events': events,
    }, '442_gloaming_mart.yaml', '# GENERATED by mapgen/layouts/gloaming_town.py (Batch 5A): Gloaming Mart.\n')
    return L


# =================================================================================================
# 4. MAP 443 — GREAT TREE ROOTS (40x36, TS 59 PF Rejuv Manor, :SILKWOOD, SnapEdges: True)
#    Atmospheric living-root cathedral cavern beneath the Great Tree:
#      - Glowing lantern-moth subterranean root pools + bioluminescent fungi + cedar root-bridges
#      - East/North Dusk-Chapel Choir Sanctuary (16 moth-grey choir singers) + High Root Altar
#      - Celestine: Hymn of Return (V139 == 6 -> 7, S151=ON, all 6 verses, THE HYMN OF RETURN) + Hangout
#      - Central Root-Clearing: Rival Battle K7 (V139 == 7 -> 8, S152=ON, V114=4, :ch18_kestrel_ring, GO_STAY_OUT!)
#      - West Root-Knot Alcove: Glassfall Sliver #5 + Ancient Pixie Plate Shrine!
# =================================================================================================
class RootCathedral(Cave):
    """Grand v2 TS 59 subterranean living-root cathedral builder for 443 Great Tree Roots."""

    def __init__(self, W, H, seed):
        super().__init__(W, H, 'F', seed, pool='Cave Pool', tid=TID_MANOR)
        self.kit = {'default': 'cvE4', TER: 'cvF4'}
        self.STAIRS = tuple(P1('mn_stair_' + k) for k in 'lmr')
        self.late = []
        self.floor_zones = []
        self.rugs = []

    def floor_zone(self, x0, y0, x1, y1, style='walnut'):
        self.floor_zones.append((x0, y0, x1, y1, style))

    def add_rug(self, color, x0, y0, x1, y1, medallion=False):
        self.rugs.append((color, x0, y0, x1, y1, medallion))

    def put_prop(self, name, x, y, top_rows=1, solid=True):
        st = STAMPS[name]
        w, h = st['w'], st['h']
        for dy in range(h):
            for dx in range(w):
                xx, yy = x + dx, y + dy
                if not self.inb(xx, yy):
                    continue
                for z in (1, 2):
                    t = st['layers'][z][dy][dx]
                    if t:
                        tz = 2 if dy < top_rows else z
                        self.late.append((tz, xx, yy, t))
                if solid and dy >= top_rows:
                    self.taken[yy, xx] = True

    def put_brazier(self, bx, by, braziers_list):
        st = STAMPS['fw_brazier']['layers']
        self.late.append((2, bx, by, int(st[2][0][0])))
        self.late.append((1, bx, by + 1, int(st[1][1][0])))
        self.taken[by + 1, bx] = True
        braziers_list.append((bx, by))

    def paint(self):
        self.floor_ids = {P1('F_f%d' % v) for v in range(4)}
        super().paint()
        L = self.L
        pave = [P1('lm_pave%d' % i) for i in range(8)]
        plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
        for x0, y0, x1, y1, style in self.floor_zones:
            for y in range(max(0, y0), min(self.H, y1 + 1)):
                for x in range(max(0, x0), min(self.W, x1 + 1)):
                    if self.cls[y, x] != '.' or self.cliff[y, x]:
                        continue
                    if style == 'walnut':
                        L[0, y, x] = P1('H_f%d' % ((x + y) % 4))
                    elif style == 'mahogany':
                        L[0, y, x] = P1('N_f%d' % ((x + y) % 4))
                    elif style == 'slate':
                        L[0, y, x] = P1('T_f%d' % ((x * 3 + y * 5) % 4))
                    elif style == 'pave':
                        L[0, y, x] = pave[(x * 7 + y * 11) % len(pave)]
                    elif style == 'plaza':
                        L[0, y, x] = plaza[(x + y) % 2]
        for color, x0, y0, x1, y1, med in self.rugs:
            mx, my = (x0 + x1) // 2, (y0 + y1) // 2
            for y in range(max(0, y0), min(self.H, y1 + 1)):
                for x in range(max(0, x0), min(self.W, x1 + 1)):
                    if self.cls[y, x] != '.' or self.cliff[y, x]:
                        continue
                    if y == y0 and x == x0:
                        k = 'nw'
                    elif y == y0 and x == x1:
                        k = 'ne'
                    elif y == y1 and x == x0:
                        k = 'sw'
                    elif y == y1 and x == x1:
                        k = 'se'
                    elif y == y0:
                        k = 'n'
                    elif y == y1:
                        k = 's'
                    elif x == x0:
                        k = 'w'
                    elif x == x1:
                        k = 'e'
                    elif med and x == mx and y == my:
                        k = 'c2'
                    else:
                        k = 'c'
                    L[1, y, x] = P1('mn_rug%s_%s' % (color, k))
        stair_set = set(self.STAIRS)
        carpets = {P1('mn_rug%s_%s' % (k, p)) for k in 'RBG' for p in ('nw', 'n', 'ne', 'w', 'c', 'e', 'sw', 's', 'se', 'c2')}
        for z, x, y, t in self.late:
            if not self.inb(x, y):
                continue
            if int(L[2, y, x]) in stair_set and z == 2 and t not in stair_set:
                continue
            if z == 1 and int(L[1, y, x]) in carpets and t not in carpets and not int(L[2, y, x]):
                z = 2
            L[z, y, x] = t
        self.paint_stairs()
        return L


def build_443():
    W, H = 40, 36
    m = RootCathedral(W, H, seed=443)

    # ---- 1. Sculpted Subterranean Living-Root Cathedral Floorplan ----
    # Main Cavern Nave & K7 Root-Clearing (x=11..28, y=13..31)
    m.box(11, 13, 28, 31, FLOOR, '.')
    # South Root Entry Vestibule (x=18..21, y=31..34 -> exits y=34)
    m.box(18, 31, 21, 34, FLOOR, '.')
    # Elevated North Dusk-Chapel Choir Sanctuary & High Root Altar (TER, x=9..30, y=3..12!)
    m.box(9, 3, 30, 12, TER, '.')
    # West Root-Knot & Pixie Plate Alcove (x=3..11, y=18..27)
    m.box(3, 18, 11, 27, FLOOR, '.')
    # East Lantern-Moth Root-Pool Grotto (x=28..36, y=18..27)
    m.box(28, 18, 36, 27, FLOOR, '.')
    # Carve organic curved glowing Lantern-Moth Root-Pools (zero boxy square rectangles!)
    m.box(31, 21, 35, 25, FLOOR, 'W')
    m.cls[21, 31] = '.'; m.cls[25, 31] = '.'; m.cls[21, 35] = '.'; m.cls[25, 35] = '.'
    for px, py in ((13, 27), (14, 27), (12, 28), (13, 28), (14, 28), (15, 28), (13, 29), (14, 29),
                   (25, 27), (26, 27), (24, 28), (25, 28), (26, 28), (27, 28), (25, 29), (26, 29)):
        m.cls[py, px] = 'W'

    # Grand 4-wide Central Sanctuary Stair ascending from K7 Clearing (y=12..15) -> Choir Altar Dais (y=11)!
    m.stairs(18, 12, w=4, kit_rows=4)
    m.plan_cliffs(rows=4)

    # Multi-zone cathedral floors & plush choir carpets
    m.floor_zone(9, 6, 30, 12, 'plaza')      # Luminous Moon-Stone Dusk-Chapel Altar Dais
    m.floor_zone(11, 17, 28, 34, 'walnut')   # Warm Ancient Living-Root Wood Nave
    m.floor_zone(3, 21, 10, 27, 'slate')     # Cool Root-Knot Pixie Shrine Stone
    m.floor_zone(29, 21, 36, 27, 'slate')    # East Lantern-Pool Stone
    m.add_rug('B', 18, 8, 21, 34, medallion=True)   # Twilight-Blue Processional Runner
    m.add_rug('R', 14, 7, 25, 11, medallion=True)   # Crimson High Altar Sanctuary Carpet

    # Bioluminescent Root-Fungi, Lanterns, Stained Oculus, Harp, Statues & Intact Braziers!
    m.late.append((2, 19, 4, int(STAMPS['mn_oculus']['layers'][1][0][0])))
    m.late.append((2, 20, 4, int(STAMPS['mn_oculus']['layers'][1][0][1])))
    m.late.append((2, 19, 5, int(STAMPS['mn_oculus']['layers'][1][1][0])))
    m.late.append((2, 20, 5, int(STAMPS['mn_oculus']['layers'][1][1][1])))

    for bx, by in ((11, 7), (28, 7), (12, 18), (27, 18), (4, 22), (30, 22)):
        m.put_prop('mn_candelabra', bx, by, top_rows=1, solid=True)
    m.put_prop('mn_harp', 15, 7, top_rows=1, solid=True)
    m.put_prop('mn_harp', 24, 7, top_rows=1, solid=True)
    m.put_prop('mn_statue', 5, 20, top_rows=1, solid=True)    # Ancient Pixie Plate Root-Shrine Statue!
    m.put_prop('mn_statue', 9, 20, top_rows=1, solid=True)

    braziers = []
    for bx, by in ((16, 17), (23, 17), (16, 29), (23, 29), (13, 7), (26, 7)):
        m.put_brazier(bx, by, braziers)

    # Bioluminescent root-fungi (`cv_fung0/1`), ferns (`mn_fern`) & white petals (`mn_petals`)!
    f0, f1, fern, pet = P1('cv_fung0'), P1('cv_fung1'), P1('mn_fern'), P1('mn_petals')
    for fx, fy in ((11, 24), (16, 25), (23, 25), (28, 24), (30, 26), (34, 26), (4, 26), (9, 26), (11, 12), (28, 12)):
        m.late.append((1, fx, fy, f0 if (fx + fy) % 2 == 0 else f1))
    for fx, fy in ((12, 21), (27, 21), (13, 30), (26, 30), (6, 26), (29, 20)):
        m.late.append((1, fx, fy, fern))
    for px, py in ((19, 10), (20, 10), (18, 20), (21, 20), (19, 23), (20, 23), (7, 23), (8, 24)):
        m.late.append((1, px, py, pet))

    # ---- 2. Events: Exit, Choir (16 NPCs), Celestine Hymn of Return, K7 + Ring + GO_STAY_OUT, Sliver #5 ----
    E = []
    # South 4-wide Exit -> 440 Gloaming Great Tree Door (GLOAM_ROOTS, arrive (19, 33, up))
    for ex in (18, 19, 20, 21):
        E.append({'type': 'exit', 'name': f'Exit to Gloaming {ex}', 'at': [ex, 34],
                  'link': 'GLOAM_ROOTS', 'arrive': [19, 33, 'up']})

    # --- A. THE GLOAMING CHOIR (16 moth-grey singers arranged neatly on left & right choir risers!) ---
    choir_spots = [
        # West Choir Wing (children in front row y=10, elders behind y=9)
        (10, 9, 'NPC 22'), (11, 9, 'NPC 18'), (12, 9, 'NPC 14'), (13, 9, 'NPC 12'),
        (10, 11, 'NPC 03'), (11, 11, 'NPC 04'), (12, 11, 'NPC 05'), (13, 11, 'NPC 06'),
        # East Choir Wing
        (26, 9, 'NPC 12'), (27, 9, 'NPC 14'), (28, 9, 'NPC 18'), (29, 9, 'NPC 22'),
        (26, 11, 'NPC 06'), (27, 11, 'NPC 05'), (28, 11, 'NPC 04'), (29, 11, 'NPC 03'),
    ]
    for ci, (cx, cy, spr) in enumerate(choir_spots, 1):
        line = ("Choir Child: We practice all six verses every dusk. Lady Celestine says we only sing the last one for the walker."
                if cy == 11 else
                "Choir Singer: Eighteen we borrowed, eighteen we keep... the roots themselves hum the bass note.")
        E.append(_make_npc(f'Gloaming Choir {ci}', (cx, cy), spr, 'right' if cx < 20 else 'left', [line]))

    # --- B. HIGH ROOT ALTAR: CELESTINE — THE HYMN OF RETURN (V139 == 6 -> 7, S151=ON!) + HANGOUT ---
    hymn_rb = (
        f'if $game_variables[{V_CH18_STEP}].to_i < 6\n'
        '  pbMessage(_INTL("\\\\pf[CELESTINE,neutral]Celestine: The choir is tuned and the lantern-moths are listening, little walker."))\n'
        '  pbMessage(_INTL("\\\\pf[CELESTINE,happy]Celestine: A song has its proper order, though. Meet me first inside the Storybook Cloister above — earn the Oath Seal, and then come down to the roots for the whole Hymn."))\n'
        f'elsif $game_variables[{V_CH18_STEP}].to_i == 6\n'
        '  $game_screen.start_flash(Color.new(255, 224, 155, 95), 22) rescue nil\n'
        '  pbMessage(_INTL("\\\\pf[CELESTINE,neutral]Celestine: I\'ve been waiting for you for forty years, little colourless thing."))\n'
        '  pbMessage(_INTL("\\\\pf[CELESTINE,neutral]Celestine: Listen. They don\'t sing it for anyone else."))\n'
        '  pbSEPlay("Anim/HealBell", 80, 95) rescue nil\n'
        '  pbWait(0.35)\n'
        '  pbSEPlay("Anim/HealBell", 70, 114) rescue nil\n'
        '  $game_screen.start_flash(Color.new(255, 236, 180, 120), 22) rescue nil\n'
        '  pbWait(0.4)\n'
        '  pbMessage(_INTL("Eighteen we borrowed, eighteen we keep / till the wounded land has learned to sleep;"))\n'
        '  pbMessage(_INTL("then one of no color, the eighteen roads walked, / shall carry them home, as the old ones talked —"))\n'
        '  pbMessage(_INTL("not chained, not broken, not bought, not crowned: / given back, as a gift is found."))\n'
        f'  if (defined?(pfm_has?) && pfm_has?(:MARENS_HYMN_PAGE)) || $game_switches[{S_HOLLOW_SANC}]\n'
        '    pbSEPlay("Anim/HealBell", 75, 130) rescue nil\n'
        '    $game_screen.start_flash(Color.new(255, 245, 200, 145), 20) rescue nil\n'
        '    pbWait(0.45)\n'
        '    pbMessage(_INTL("Maren\'s Hymn Page warms in your Bag — the missing final line writes itself in: \'given back, as a gift is found.\'"))\n'
        '  end\n'
        '  pbMessage(_INTL("\\\\pf[CELESTINE,neutral]Celestine: Valen reads \'one of no color\' as VESSEL. The Hollow read it as HAMMER. Meridian reads it as KEY."))\n'
        '  pbMessage(_INTL("\\\\pf[CELESTINE,neutral]Celestine: It says WALKER."))\n'
        '  pbMessage(_INTL("\\\\pf[CELESTINE,smug]Celestine: I cannot lie. I can, however, sing. These are the verses I sing."))\n'
        '  pfm_item(:HYMN_OF_RETURN, 1, "The Hymn of Return") if defined?(pfm_item)\n'
        f'  $game_switches[{S_HYMN_GOT}] = true\n'
        f'  $game_variables[{V_CH18_STEP}] = 7\n'
        '  $game_map.need_refresh = true\n'
        '  pbMessage(_INTL("Down below the altar steps, beneath the tangled roots, someone is waiting for you."))\n'
        'else\n'
        '  # Celestine Dusk-Chapel Hangout!\n'
        '  n = defined?(pfm_count) ? pfm_count(:celestine_chapel_hangout) : 0\n'
        '  if n == 0\n'
        '    pbMessage(_INTL("\\\\pf[CELESTINE,happy]Celestine: Stay a moment beneath the roots, walker. Even old stories like quiet company."))\n'
        '    pbMessage(_INTL("\\\\pf[CELESTINE,neutral]Celestine: When I was young I thought oaths were cages. Now I know they are lanterns — they keep the dark from lying about where the path lies."))\n'
        '    pfm_add(:celestine_chapel_hangout, 1) if defined?(pfm_add)\n'
        '    pf_bond_add(:CELESTINE, 1) if defined?(pf_bond_add)\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[CELESTINE,happy]Celestine: The Pixie Plate rested in the western root-knot before the First Festival. It left its kindness in the sap. Walk well, walker."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Celestine at Root Altar', 'at': [19, 8],
        'pages': [{'graphic': {'sprite': 'CELESTINE', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': hymn_rb}]}],
    })

    # --- C. CENTRAL ROOT-CLEARING: RIVAL BATTLE K7 (V139 == 7 -> 8, S152=ON, V114=4, :ch18_kestrel_ring, GO_STAY_OUT!) ---
    k7_rb = (
        'kes = $game_map.events.values.find { |e| e.name.to_s.include?("Kestrel under the Roots") } rescue nil\n'
        'pbMoveRoute(kes, [PBMoveRoute::TURN_TOWARD_PLAYER]) rescue nil if kes\n'
        'pbMessage(_INTL("\\\\pf[KESTREL,neutral]Kestrel: They all want to use you. Valen wants a lock. Voss wants a key. Your Hollow friends want a crowbar."))\n'
        'pbMessage(_INTL("\\\\pf[KESTREL,angry]Kestrel: Stay out of Crownhaven and let me end it. I\'ll beat Valen in front of the whole world and make him say her name."))\n'
        'pbMessage(_INTL("\\\\pf[KESTREL,neutral]Kestrel: In stories there\'s a knight and a dragon. I\'m the knight. Guess."))\n'
        'if defined?(pf_bond) && (pf_bond(:KESTREL) >= 3 rescue false)\n'
        '  pbWait(0.35)\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,sad]Kestrel: ...Stop looking at me like she did."))\n'
        'end\n'
        'won = if defined?(Prismfall) && Prismfall.respond_to?(:rival_battle)\n'
        '        Prismfall.rival_battle(:RIVAL_KESTREL, "Kestrel", 7, field: :FAIRY_TALE, can_lose: true)\n'
        '      else\n'
        '        setBattleRule("field", :FAIRY_TALE)\n'
        '        setBattleRule("canLose")\n'
        '        TrainerBattle.start(:RIVAL_KESTREL, "Kestrel", 70)\n'
        '      end\n'
        'if !won\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,sad]Kestrel: Stay down. Please. For once in your life, stay down."))\n'
        'end\n'
        'pbMoveRoute(kes, [PBMoveRoute::TURN_DOWN]) rescue nil if kes\n'
        'pbWait(0.45)\n'
        'if defined?(pfm_has?) && pfm_has?(:MORWENS_RING)\n'
        '  rc = pbMessage(_INTL("Morwen\'s Ring rests in your pocket — black glass and silver."), [\n'
        '    _INTL("Give him Morwen\'s Ring now."),\n'
        '    _INTL("Keep it for now.")\n'
        '  ], 1)\n'
        '  if rc == 0\n'
        '    pf_choose(:ch18_kestrel_ring, :give_now) if defined?(pf_choose)\n'
        '    pfm_take(:MORWENS_RING) if defined?(pfm_take)\n'
        '    pbSEPlay("Anim/HealBell", 65, 128) rescue nil\n'
        '    $game_screen.start_flash(Color.new(235, 240, 255, 110), 16) rescue nil\n'
        '    pbMoveRoute(kes, [PBMoveRoute::TURN_TOWARD_PLAYER]) rescue nil if kes\n'
        '    pbMessage(_INTL("\\\\pf[PLAYER,neutral]Edda kept it. Ten years. She said give it to you when you\'d not throw it in the sea."))\n'
        '    pbWait(0.65)\n'
        '  else\n'
        '    pf_choose(:ch18_kestrel_ring, :keep) if defined?(pf_choose)\n'
        '    pbWait(0.35)\n'
        '  end\n'
        'end\n'
        'pbMoveRoute(kes, [PBMoveRoute::TURN_TOWARD_PLAYER]) rescue nil if kes\n'
        'pbMessage(_INTL("\\\\pf[KESTREL,neutral]Kestrel: Last chance. Stay out of Crownhaven?"))\n'
        'stay = pbMessage(_INTL("Stay out of Crownhaven?"), [_INTL("Yes."), _INTL("No.")], 2)\n'
        'if stay == 0\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,sad]Kestrel: ...Okay. Okay. Good. Thank you."))\n'
        '  if kes\n'
        '    pbMoveRoute(kes, [PBMoveRoute::THROUGH_ON, PBMoveRoute::DOWN, PBMoveRoute::DOWN, PBMoveRoute::DOWN, PBMoveRoute::OPACITY, 0]) rescue nil\n'
        '    pbWait(0.8)\n'
        '  end\n'
        '  if defined?(Prismfall) && Prismfall.respond_to?(:game_over)\n'
        '    Prismfall.game_over(:GO_STAY_OUT)\n'
        '  else\n'
        '    pbMessage(_INTL("GAME OVER — Somebody Else\'s Story. You stayed out of Crownhaven, and the Engine took Kestrel instead."))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,angry]Kestrel: Don\'t come. I mean it."))\n'
        '  pbWait(0.4)\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,neutral]Kestrel: ...You\'re going to come. Fine. Then don\'t lose before you reach me."))\n'
        f'  $game_switches[{S_K7_DONE}] = true\n'
        f'  $game_variables[{V_KESTREL_STAGE}] = 4\n'
        f'  $game_variables[{V_CH18_STEP}] = 8\n'
        '  $game_self_switches[[443, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Kestrel under the Roots (K7)', 'at': [19, 22],
        'pages': [
            {'trigger': 'touch', 'commands': []},
            {'cond': {'var': [V_CH18_STEP, 7]}, 'graphic': {'sprite': 'KESTREL', 'dir': 'up'},
             'trigger': 'action', 'move': 'fixed', 'commands': [{'script': k7_rb}]},
            {'cond': {'var': [V_CH18_STEP, 8]}, 'trigger': 'touch', 'commands': []},
        ],
    })
    # Step trigger across the central nave below the altar stairs so leaving after Hymn triggers K7 cleanly!
    for kx in (18, 19, 20, 21):
        E.append({
            'type': 'event', 'name': f'K7 Root-Clearing Trigger {kx}', 'at': [kx, 19],
            'pages': [
                {'trigger': 'touch', 'commands': []},
                {'cond': {'var': [V_CH18_STEP, 7]}, 'trigger': 'touch', 'through': True, 'commands': [{'script': k7_rb}]},
                {'cond': {'var': [V_CH18_STEP, 8]}, 'trigger': 'touch', 'commands': []},
            ],
        })

    # --- D. WEST ROOT-KNOT: GLASSFALL SLIVER #5 & ANCIENT PIXIE PLATE SHRINE ---
    sliver5_rb = (
        'if $game_self_switches[[443, @event_id, "A"]]\n'
        '  pbMessage(_INTL("A hollow pocket inside the ancient root-knot where a Glassfall Sliver once sang softly."))\n'
        'else\n'
        '  pbSEPlay("Anim/HealBell", 80, 125) rescue nil\n'
        '  $game_screen.start_flash(Color.new(235, 215, 255, 130), 16) rescue nil\n'
        '  pbMessage(_INTL("Twined deep inside the Great Tree\'s western root-knot, a pale shard of Glass hums in harmony with the choir above."))\n'
        '  pfm_item(:GLASSFALL_SLIVER, 1, "Glassfall Sliver") if defined?(pfm_item)\n'
        '  $game_self_switches[[443, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Great Tree Root-Knot (Gloaming Sliver 5/5)', 'at': [7, 22],
        'pages': [
            {'graphic': {'sprite': 'Object ball', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': sliver5_rb}]},
            {'cond': {'self': 'A'}, 'trigger': 'touch', 'commands': []},
        ],
    })
    E.append(_sign('Pixie Plate Root Shrine Plaque', (5, 21),
                   "ANCIENT ROOT SHRINE — 'Here slept the Pixie Plate before the First Festival. Its kindness lingers in every bloom of Gloaming.'"))
    E.append(_visible_item((32, 26), 'PIXIEPLATE', 'Item (Pixie Plate)'))
    E.append(_visible_item((13, 21), 'BIGROOT', 'Item (Big Root)'))

    # Paint & apply interior cast shadows (TS 59 indoor cavern!)
    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    _fix_autotiles(Lr)

    avoid = {tuple(e['at']) for e in E} | {(19, 33), (20, 33)}
    for bx, by in braziers:
        avoid.add((bx, by)); avoid.add((bx, by + 1))
    for y in range(H):
        for x in range(W):
            if int(Lr[1, y, x]) != 0 or int(Lr[2, y, x]) != 0:
                avoid.add((x, y))
    Lr, _ = DK.apply_cast_shadows(Lr, TID_MANOR, auto_detect=True, avoid_pts=avoid)
    br_ref = RC.resolve(np.array(STAMPS['fw_brazier']['layers'], dtype=np.int32), TID_MANOR)
    for bx, by in braziers:
        assert int(Lr[2, by, bx]) == int(br_ref[2, 0, 0]), f'443 brazier flame damaged at {(bx, by)}!'
        assert int(Lr[1, by + 1, bx]) == int(br_ref[1, 1, 0]), f'443 brazier base damaged at {(bx, by + 1)}!'

    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E] + [(19, 33), (20, 33)], 'Map 443 Great Tree Roots')
    _verify_map_strict(
        Lr, TID_MANOR, E, start=(19, 33), label='Map 443 Great Tree Roots (40x36)',
        exit_row=34, must_be_clear=[(19, 33), (20, 33), (19, 10)],
    )

    spec = {
        'id': 443,
        'name': 'Great Tree Roots',
        'parent': 440,
        'bgm': 'Natural Park',
        'field': 'SILKWOOD',
        'map_audio': {'bgm': 'Town - Elowen', 'bgs': ''},
        'tone': [-18, -22, 16, 16],
        'metadata': {
            'Name': 'Great Tree Roots',
            'SnapEdges': True,
            'MapPosition': GLOAM_POS,
            'BattleBack': 'cave1',
        },
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }
    _write_spec(443, Lr, spec, '443_great_tree_roots.yaml',
                '# GENERATED by mapgen/layouts/gloaming_town.py (Batch 5A Grand v2): Great Tree Roots 40x36 Living-Root Cathedral.\n')
    return Lr


def main():
    build_440()
    build_441()
    build_442()
    build_443()
    print('ALL 4 GLOAMING TOWN & ROOTS MAPS (440..443) BUILT & STRICTLY VERIFIED!')


if __name__ == '__main__':
    main()
