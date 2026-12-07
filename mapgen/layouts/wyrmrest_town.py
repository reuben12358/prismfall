#!/usr/bin/env python3
"""mapgen/layouts/wyrmrest_town.py — Act V Batch 5B: Wyrmrest Grand v2 (3 Maps: 460, 461, 462).

Builds all 3 Wyrmrest mountain-stronghold & service maps to Prismfall v2 Grand Standard:
  - 460 Wyrmrest                    (84x68, TS 52 PF Rejuv Snow, Outdoor, :ASHEN_WASTE, rubric: true)
      Ashkaar's alpine dragon-crest fortress-city carved into snow-crowned basalt peaks along the Wyrmspine:
      * 3-Tier Value-Separated Mountain Terraces with 5-row cliffs (`shs5` snow-slate basalt cliffs Tier 0->1
        + `rw5_dry` dry fortress masonry retaining walls Tier 1->2) — ZERO automated outdoor shadow strips!
      * Tier 2 (Upper Dragon-Keep Acropolis, ht=2):
          - Central Focal Citadel: Wyrmrest Gym 18 — The Weighing Hall (`cv_lantern` 12x9) flanked by twin
            `gt_tower` bastion watchtowers, roaring `fw_brazier` braziers & Ashkaar bone standards (`wr_ban_bone`);
            door (42, 15) -> link WYRMREST_GYM -> 470 Wyrmrest Gym - Entrance!
          - NW Dragon-Roost Overlook & "The Wall at Night": `wb_long` Roost-Master's Hall, `wb_hut` Harness Shed,
            perched Flygon & Noivern, NW Rainbow Scar / Pilgrim Pass Arch (`wb_gate` -> guarded 868 Rainbow Scar),
            and **Sigrun (`SIGRUN.png`) + Salamence (`Followers/SALAMENCE`)** hosting Ch19 Comedy **"Weighed"**
            (`V140 == 1 -> 2`), **Sigrun Hangout (*Weights and Measures*)**, and **Flight to the Glass Dunes (930)**!
          - NE Wyrmrest Proving Ground & Rift Gate: ceremonial `wb_gate` & brazier arena hosting **Legate Varra Kosk**
            (`AS_DRAGONSWORN` Trial -> `:DRAGONS_DEN` bout -> `LIFEORB` + Dragonsworn Oath!), Ashkaar Trials Board
            (`pf_trial_board(:ASHKAAR)`), perched Haxorus & Dragapult, and East Wyrmscar Rift Gate -> guarded 864!
      * Tier 1 (Mid Longhouse Hold & Hearth Plaza, ht=1):
          - West Service Terrace: Wyrmrest Pokémon Center (`wb_pc` 9x6 dragon-prow lodge, door (15, 34) -> C460_PC
            -> 461; HealingSpot `[460, 15, 35]`) & Wyrmrest Mart (`wb_short` 6x6 timber supply hall, door (27, 34)
            -> C460_MART -> 462).
          - Central Great Mead-Hall (`wb_inn` 12x6) & Roaring Hearth Market (`sh_campfire`, Ashkaar Honest-Sign
            Stalls "ADEQUATE SWORDS" / "BREAD (YESTERDAY'S)", Dragon-Rider Recruit afraid of heights + Trapinch,
            War-State Legion Quartermaster reacting to S167 / V122).
          - East Nordic Dragon-Prow Longhouse Quarter (`wb_long2`, `wb_long3`, `wb_hut`, curling chimney smoke,
            perched Axew & Bagon).
      * Tier 0 (Lower Gatehouse Ward, Thermal Hot-Spring Tarn & The Last Gate, ht=0):
          - Monumental Central Fortress Gate (`gt_gate6` 12x8 twin-turret stone gatehouse at (36, 54)) with
            canonical Ch19 opening **"The Last Gate"** (`V140 == 0 -> 1`, Gate-Guard + Sigrun + Salamence!)
            leading south to guarded exit -> `872 The Wyrmspine`.
          - SW Steaming Alpine Hot-Spring Tarn (unfrozen thermal water + timber footbridge + bathhouse + DRAGONFANG).
          - SE Dragon-Bone Cairn & South Watchtower (`gt_tower`, `fw_skull`, DRAGONSCALE, hidden ELEMENTALSEED).
  - 461 Wyrmrest Pokémon Center     (21x16, TS 34 Prismfall Interior — Bespoke Nordic Alpine Dragon-Lodge Hearth Sanctuary)
      Built cleanly using verified `pckit.py` TS 34 primitives (ZERO edits to `pckit.py`!) & verified via
      `PCK.verify_grand_pc`: warm Sheridan cedar timber walls, dark-slate fireplace hearthstone, recessed
      volcanic-slate `0x8f` Healing Sanctuary, West Dragon-Riders' Hearth & Broth Lounge, East Roost-Keepers'
      Dining & Hoard Nook, 0 fake stairs, 0 yellow waffle floor stickers, 0 floating mini-marts, 0px arrival void,
      HealingSpot synced to `[460, 15, 35]`!
  - 462 Wyrmrest Mart               (12x10, TS 34 Prismfall Interior — Certified Gold Standard)
      Spotless 5-tile verified `0x8f` L-counter + Badge-18 Dragon/Ice/Elite endgame stock (DRAGONFANG,
      ELEMENTALSEED, HABANBERRY, YACHEBERRY, HEATROCK, ICYROCK, FULLRESTORE, ULTRABALL, DUSKBALL, etc.).

Run:
    /usr/bin/python3 -I mapgen/layouts/wyrmrest_town.py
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
from terrain import NB2AUTO
from interiorkit import TF
from rimeholt_town import (
    KF_TEAL_PINE_A,
    KF_TEAL_PINE_B,
    KF_SPRUCE_A,
    KF_SPRUCE_B,
    KF_SHRUB_A,
    KF_BOULDER,
    SNOW_BASE,
    SAFE_CRACKS,
    SAFE_PUDDLES,
    SAFE_FROST,
    DOCK_TOP,
    DOCK_MID,
    _put_sprite,
)
from wave10_towns_craft import (
    reserve_mask,
    seal_unconnected_edges,
    can_put_clean,
    add_water_glints,
)

RAW_DIR = os.path.join(HERE, 'data', 'raw')
SPEC_DIR = os.path.join(HERE, 'specs')

TID_SNOW = 52       # PF Rejuv Snow: snow plateaus, packed snow roads, basalt dirt, thermal springs, wb_* dragon longhouses!
TID_INT = 34        # Prismfall Interior: Bespoke Nordic Alpine Dragon-Lodge Hearth Sanctuary PC & Mart
VOID34 = 5437

WYRMREST_POS = [0, 25, 13]
WYRMREST_HEAL_SPOT = [460, 15, 35]  # Dry, passable, tag==0, L1/L2=0, event-free tile directly south of wb_pc door (15, 34)!

# Register Prismfall v2 5-row Alpine & Fortress Cliffs (ZERO outdoor depthkit.py cast-shadow strips on 460!)
DK.extend_cliff_rows('shs', total_rows=5, register_as='shs5')
_rw5_dry = DK.extend_cliff_rows('rw', total_rows=5, register_as='rw5_dry')
_rw5_dry['vines'] = None   # Crisp dry alpine obsidian-basalt masonry — ZERO green ivy pixels on snowy mountain stronghold!

# Canonical Chapter 19 & Ashkaar Integer Flag IDs (NEVER edit mapgen/flags.yaml!)
V_STORY_CHAPTER = 102    # STORY_CHAPTER
V_WAR_STATE = 122        # WAR_STATE (0..6)
V_CH19_STEP = 140        # CH19_STEP: 0=Truce Rd -> 1=Gate -> 2=Weighed -> 3=Oath -> 4=Flight -> ... -> 10=Return -> 11=Gym18
S_CH19_OATH = 153        # CH19_OATH_SPOKEN
S_CH19_RESHIRAM = 154    # CH19_RESHIRAM_DONE
S_DOMINAR_LEGIONS = 167  # DOMINAR_LEGIONS (Ashkaar legions camp at Wyrmrest)

# Certified TS 34 Mart Palettes (Exact 302/322/342/382/442 Gold Standard)
ALPINE_SLATE = [[1152, 1153, 1154], [1160, 1161, 1162], [1168, 1169, 1170]]
DARK_WOOD = [[5352, 5353, 5354], [5360, 5361, 5362], [5360, 5361, 5362]]
BROWN_WOVEN_RUG = [[8620, 8621, 8622], [8628, 8629, 8630], [8636, 8637, 8638]]
HOTEL_CRIMSON_RUG = [[7172, 7173, 7174], [7180, 7181, 7182], [7188, 7189, 7190]]
WALL_PAINTING_WARM = [[3373, 3374], [3381, 3382]]
WALL_WOOD_SHELF = [[3456, 3457], [3464, 3465]]
GEO_MAP = [[4730, 4731], [4738, 4739]]


# =================================================================================================
# Shared Event, Tile, Autotile, Ruby Syntax & Strict Reachability Helpers
# =================================================================================================
def _guarded_transfer(map_id, tx, ty, direction, blocked_text, pre_check_ruby=None, se='Door enter'):
    """Guarded transfer for cross-batch / unbuilt route destinations (0 build warnings, live when built)."""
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


def _make_follower(name, at, species, d, cry_line):
    return {
        'type': 'event', 'name': name, 'at': list(at),
        'pages': [{
            'graphic': {'sprite': f'Followers/{species}', 'dir': d},
            'trigger': 'action', 'move': 'fixed',
            'commands': [
                {'se': f'Cries/{species}'},
                cry_line,
            ],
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

    if not scripts:
        return
    with tempfile.NamedTemporaryFile('w', suffix='.rb', delete=False, encoding='utf-8') as tf:
        for i, sc in enumerate(scripts):
            tf.write(f'# --- script {i} ---\ndef _pf_chk_{i}\n{sc}\nend\n')
        tmp = tf.name
    try:
        res = subprocess.run(['ruby', '-c', tmp], capture_output=True, text=True)
        if res.returncode != 0:
            raise AssertionError(f'{label}: ruby -c FAILED!\n{res.stderr}\n{res.stdout}')
    finally:
        os.unlink(tmp)


def _verify_map_strict(Lr, tid, events, start, label, check_rubric=False, check_border_leaks=False,
                       exit_row=None, must_be_clear=(), outdoor=False):
    import build as B
    ts = R.tilesets()[tid]
    H, W = Lr.shape[1:]

    # 1. Zero slippery tag==12 ice tiles anywhere
    for y in range(H):
        for x in range(W):
            for z in (0, 1, 2):
                t = int(Lr[z, y, x])
                if t > 0 and t < len(ts['terrain_tags']) and ts['terrain_tags'][t] == 12:
                    raise AssertionError(f'{label}: slippery tag=12 ice tile {t} at ({x},{y}) z={z}!')

    # 2. Zero over_trigger? bugs (trigger=action + no graphic + walkable tile = invisible underfoot trap!)
    ot_bad = []
    for e in events:
        at = tuple(e['at'])
        et = e.get('type')
        if et == 'sign':
            if B.cell_passable(Lr, ts, at[0], at[1]):
                ot_bad.append((e.get('name'), at, 'sign on passable tile'))
        elif et == 'event':
            for pg_i, pg in enumerate(e.get('pages') or []):
                trig = pg.get('trigger', 'action')
                has_gfx = bool((pg.get('graphic') or {}).get('sprite'))
                if trig == 'action' and not has_gfx and not pg.get('through'):
                    if B.cell_passable(Lr, ts, at[0], at[1]):
                        ot_bad.append((e.get('name'), at, f'p{pg_i} action/no-gfx on passable tile'))
    assert not ot_bad, f'{label}: over_trigger? hazards: {ot_bad}'

    # 3. Arrival & must_be_clear tiles passable & event-free
    ev_at = {}
    for e in events:
        if e.get('type') in ('warp', 'exit', 'door'):
            continue
        pg0 = (e.get('pages') or [{}])[0] if e.get('type') == 'event' else {}
        if pg0.get('trigger') in ('touch', 'autorun', 'parallel') and not (pg0.get('graphic') or {}).get('sprite'):
            continue
        for fp in _event_footprint(e):
            ev_at.setdefault(fp, []).append(e.get('name') or e.get('type'))
    for ax, ay in must_be_clear:
        assert B.cell_passable(Lr, ts, ax, ay), f'{label}: arrival tile {(ax, ay)} is SOLID!'
        assert (ax, ay) not in ev_at, f'{label}: arrival tile {(ax, ay)} occupied by {ev_at[(ax, ay)]}!'

    # 4. 4-bit directional Essentials BFS
    solid_ev = set()
    for e in events:
        et = e.get('type')
        if et in ('npc', 'trainer', 'mart'):
            solid_ev.update(_event_footprint(e))
        elif et == 'item' and not e.get('hidden'):
            solid_ev.update(_event_footprint(e))
        elif et == 'event':
            pg0 = (e.get('pages') or [{}])[0]
            if (pg0.get('graphic') or {}).get('sprite') and not pg0.get('through'):
                solid_ev.update(_event_footprint(e))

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


def _infill_alpine_spruces(m, seed=460):
    """Fill every bare 'T' perimeter/grove cell with dense overlapping snow-laden spruces & teal alpine pines."""
    H, W = m.H, m.W
    rng = random.Random(seed + 4601)
    for y in range(H - 1, -1, -1):
        for x in range(W):
            if m.cls[y, x] != 'T' or m.cliff[y, x]:
                continue
            if int(m.L[1, y, x]) != 0:
                continue
            sp = rng.choice((KF_SPRUCE_A, KF_SPRUCE_B, KF_TEAL_PINE_A, KF_TEAL_PINE_B))
            h_top, h_bot = len(sp[0]), len(sp[1])
            w = len(sp[1][0])
            x0, y0 = x - w // 2, y - h_top - h_bot + 1
            if 0 <= x0 and x0 + w <= W and 0 <= y0 and y0 + h_top + h_bot <= H:
                y_bot = y0 + h_top
                if np.all(m.cls[y_bot:y_bot + h_bot, x0:x0 + w] == 'T') and not m.cliff[y_bot:y_bot + h_bot, x0:x0 + w].any():
                    if not m.taken[y_bot:y_bot + h_bot, x0:x0 + w].any():
                        _put_sprite(m, x0, y0, *sp, on='T', post_paint=True)
                        continue
            if int(m.L[1, y, x]) == 0:
                m.L[1, y, x] = KF_SHRUB_A[1][0][x % 2]
                if y > 0 and int(m.L[2, y - 1, x]) == 0:
                    m.L[2, y - 1, x] = KF_SHRUB_A[0][0][x % 2]


def _place_alpine_grove(m, cx, cy, count, radius, prot, seed=0):
    """Scatter organic multi-tile snow-spruce / alpine-pine clusters framing open terraces."""
    rng = random.Random(seed + 881)
    placed = 0
    for _ in range(count * 8):
        if placed >= count:
            break
        ang = rng.uniform(0, math.tau)
        rad = rng.uniform(0, radius)
        px = int(round(cx + math.cos(ang) * rad))
        py = int(round(cy + math.sin(ang) * rad))
        sp = rng.choice((KF_SPRUCE_A, KF_SPRUCE_B, KF_TEAL_PINE_A, KF_TEAL_PINE_B))
        if _put_sprite(m, px, py, *sp, on='.T', avoid_mask=prot, post_paint=False):
            placed += 1


def _stamp_chimney_smoke(m, pts):
    sm = STAMPS['fw_smoke_w']['layers']
    for sx, sy in pts:
        for dy in range(len(sm[0])):
            yy = sy + dy
            if not m.inb(sx, yy):
                continue
            t = int(sm[2][dy][0] or sm[1][dy][0] or sm[0][dy][0])
            if t and int(m.L[2, yy, sx]) == 0:
                m.L[2, yy, sx] = t


def _place_1x2_over(m, stamp_name, x, y_base, solid=True):
    """Place a 1x2 vertical prop (fw_brazier, wr_ban_bone, pf_signpost, etc.) cleanly with top on L2 & base on L1."""
    st = STAMPS[stamp_name]['layers']
    h = len(st[0])
    y0 = y_base - h + 1
    for dy in range(h):
        yy = y0 + dy
        if not m.inb(x, yy):
            continue
        for sz in (0, 1, 2):
            t = int(st[sz][dy][0])
            if t:
                tz = 2 if (dy < h - 1 or sz == 2) else 1
                m.over.append((tz, x, yy, t))
    if solid and m.inb(x, y_base):
        m.taken[y_base, x] = True


# =================================================================================================
# TS 34 Certified Interior Helpers (for 462 Wyrmrest Mart)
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
# 1. MAP 460 — WYRMREST GRAND v2 (84x68, TS 52 PF Rejuv Snow, Outdoor, :ASHEN_WASTE, rubric: true)
#    * 3-Tier Alpine Dragon-Crest Mountain Stronghold with 5-Row Cliffs (`shs5` & `rw5_dry`)!
#    * ZERO automated outdoor depthkit.py cast-shadow strips!
# =================================================================================================
def build_460():
    W, H = 84, 68
    m = K.RMap(W, H, TID_SNOW, 460, water='Still water snow',
               kit={1: 'shs5', 2: 'rw5_dry', 'default': 'shs5'},
               grass=K.SNOW_GROUND, decor=K.DECOR_SNOW)
    m.tall = K.SNOW_TALL
    m.STAIRS = tuple(STAMPS['fw_stair_' + k]['layers'][1][0][0] for k in 'lmr')
    m.grass2 = None
    m.lattice = K.RMap.TREES_SNOW
    m.SEAL = int(np.array(STAMPS['fw_stone']['layers']).max())
    m.auto = {
        'd': ('Packed Snow', 'pf'),
        'e': ('KristilineDirt', 'rejuvenation'),
        'w': ('Still water snow', 'reborn'),
        'W': ('Sea deep', 'rejuvenation'),
    }
    m.JOIN = dict(K.RMap.JOIN, w='wW', W='wW', e='e', d='d')
    m.AUTO_Z = dict(K.RMap.AUTO_Z, w=0, W=0, d=1, e=1)

    # ---- 1. Sculpted 3-Tier Asymmetric Alpine Dragon-Crest Terraces (5-Row Cliffs, ZERO 1-tile notches!) ----
    # Clean monumental stepped alpine terraces (3 distinct broad elevation shelves -> crisp 5-row cliff silhouettes!)
    m.ht[:, :] = 0
    m.ht[0:21, 0:33] = 2
    m.ht[0:22, 33:67] = 2
    m.ht[0:21, 67:W] = 2
    m.ht[21:46, 0:33] = 1
    m.ht[22:47, 33:67] = 1
    m.ht[21:47, 67:W] = 1
    m.ht[46:68, 0:33] = 0
    m.ht[47:68, 33:W] = 0

    # ---- 2. Carve SW Steaming Thermal Hot-Spring Tarn (Tier 0, x=11..29, y=56..63 — clear of Bathhouse!) ----
    for y in range(56, 64):
        for x in range(11, 30):
            dx = (x - 20.0) / 9.2
            dy = (y - 59.5 + 0.45 * math.sin(x / 4.5)) / 3.0
            if dx * dx + dy * dy <= 1.0:
                m.cls[y, x] = 'w'
    for y in range(57, 63):
        for x in range(13, 28):
            if not (17 <= x <= 22) and m.cls[y, x] == 'w':
                if all(m.cls[y + dy, x + dx] == 'w' for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                    m.cls[y, x] = 'W'

    # ---- 3. Deep Overlapping Alpine Spruce Perimeter Ridges (Asymmetric 3-6 Rows Deep, 3 Gateways!) ----
    for y in range(H):
        for x in range(W):
            if m.cls[y, x] != '.':
                continue
            outer = (x < 5 or x > W - 5 or y < 4 or y > H - 4)
            if x < 7 and 22 <= y <= 35:
                outer = True
            if x > W - 7 and 22 <= y <= 28:
                outer = True
            # Open NW Rainbow Scar / Pilgrim Road Gate (x=14..16, y=0..6)
            if 13 <= x <= 17 and y <= 7:
                outer = False
            # Open East Wyrmscar Rift Trail (x=77..83, y=13..17)
            if x >= 76 and 13 <= y <= 17:
                outer = False
            # Open South Wyrmspine Gate Road (x=38..45, y=60..67)
            if 38 <= x <= 45 and y >= 60:
                outer = False
            if outer:
                m.cls[y, x] = 'T'

    # ---- 4. Plan 5-Row Cliffs & 5 Grand 5-Wide Stone Staircases ----
    m.stairs(20, 20, w=5, kit_rows=5, kind='stone', c='d')
    m.stairs(56, 21, w=5, kit_rows=5, kind='stone', c='d')
    m.stairs(16, 45, w=5, kit_rows=5, kind='stone', c='d')
    m.stairs(39, 46, w=5, kit_rows=5, kind='stone', c='d')
    m.stairs(64, 46, w=5, kit_rows=5, kind='stone', c='d')
    m.plan_cliffs(rows=5)

    # ---- 5. Value-Separated Paths, Organic Rounded Basalt Plazas & Ceremonial Sightlines ----
    # Tier 2: Crisp packed-snow ridge avenues ('d') + organic rounded dark-basalt citadel/proving courts ('e')!
    m.rect(14, 0, 3, 18, 'd', only='.T')         # NW Pilgrim / Rainbow Scar Gate Road
    m.rect(7, 14, 24, 6, 'd', only='.T')         # NW Dragon-Roost & Wall at Night Terrace
    m.blob(44, 17.5, 9.0, 3.6, 'e', seed=461, rough=0.14, only='.Td')   # Organic Weighing Hall Basalt Forecourt!
    m.rect(38, 15, 12, 5, 'e', only='.Td')
    m.rect(28, 16, 10, 3, 'd', only='.T')        # West Citadel Link
    m.rect(50, 16, 10, 3, 'd', only='.T')        # East Citadel Link
    m.blob(66, 14.5, 8.2, 4.6, 'e', seed=462, rough=0.16, only='.Td')   # Organic Rounded Proving Ground Ring!
    m.rect(73, 14, 11, 3, 'd', only='.T')        # East Wyrmscar Rift Gate Trail (-> 864!)
    m.rect(20, 17, 5, 4, 'd', only='.Te')        # Stair 2W Upper Landing
    m.rect(56, 18, 5, 4, 'd', only='.Te')        # Stair 2E Upper Landing

    # Tier 1: Warm packed-snow civic roads ('d') + organic sculpted basalt Hearth Plaza ('e')!
    m.rect(10, 34, 24, 4, 'd', only='.T')        # West PC (15,34) & Mart (27,34) Civic Avenue
    m.rect(20, 25, 5, 10, 'd', only='.T')        # Stair 2W -> Civic Avenue Link
    m.rect(56, 26, 5, 11, 'd', only='.T')        # Stair 2E -> East Hold Link
    m.blob(43, 38.5, 13.0, 5.2, 'e', seed=463, rough=0.16, only='.Td')  # Organic Sculpted Hearth & Market Plaza!
    m.rect(34, 35, 19, 7, 'e', only='.Td')
    m.rect(55, 35, 22, 8, 'd', only='.T')        # East Nordic Longhouse Quarter Avenue
    m.rect(16, 37, 5, 9, 'd', only='.Te')        # Stair 1W Upper Landing
    m.rect(39, 43, 5, 4, 'e', only='.Td')        # Stair 1C Upper Landing
    m.rect(64, 42, 5, 5, 'd', only='.Te')        # Stair 1E Upper Landing

    # Tier 0: Ceremonial Last Gate basalt-earth approach ('e') + packed-snow thermal & cairn trails ('d')!
    m.rect(38, 51, 8, 17, 'e', only='.Td')       # Central Last Gate & Wyrmspine Approach Road!
    m.rect(16, 50, 5, 5, 'd', only='.T')         # Stair 1W Lower Landing -> Thermal Bridge
    m.rect(12, 53, 27, 3, 'd', only='.T')        # West Bathhouse & Tarn North Rim Trail
    m.rect(7, 63, 32, 3, 'd', only='.T')         # SW Tarn South Shore -> Last Gate Trail
    m.rect(45, 52, 24, 3, 'd', only='.T')        # East Cairn & Watchtower North Trail
    m.rect(64, 51, 5, 4, 'd', only='.T')         # Stair 1E Lower Landing
    m.rect(45, 61, 31, 3, 'd', only='.T')        # SE Cairn & Collectibles Trail

    # ---- 6. Monumental Staggered Skyline Buildings (Dragon-Prow Nordic Longhouses + Gothic Keep!) ----
    # Tier 2 Center: WYRMREST GYM 18 — THE WEIGHING HALL (`cv_lantern` 12x9, door [6,8] -> (44, 15))!
    m.stamp('cv_lantern', 38, 7, link='WYRMREST_GYM', dname='Wyrmrest Gym 18 Door')
    # Flanking Stone Keep Watchtowers (`gt_tower` 3x6 — asymmetric staggered elevation!)
    m.stamp('gt_tower', 32, 9)
    m.stamp('gt_tower', 52, 8)
    # Tier 2 NW: Roost-Master's Dragon-Prow Longhouse + Harness Hut + NW Rainbow Scar Gate Arch
    m.stamp('wb_long', 6, 8)                     # 9x6 (door (10,13))
    m.stamp('wb_hut', 21, 9)                     # 5x5 (door (23,13))
    m.stamp('wb_gate', 13, 3)                    # 5x5 walk-through arch over NW Rainbow Scar Road (x=14..16)!
    # Tier 2 NE: Proving Ground Ceremonial Arch (`wb_gate` at (63, 6))
    m.stamp('wb_gate', 63, 6)

    # Tier 1 West: WYRMREST POKÉMON CENTER (`wb_pc` 9x6, door [4,5] -> (15, 34)) & MART (`wb_short` 6x6, door [3,5] -> (27, 34))!
    m.stamp('wb_pc', 11, 29, link='C460_PC', dname='Wyrmrest PC Door')
    m.stamp('wb_short', 24, 29, link='C460_MART', dname='Wyrmrest Mart Door')
    # Tier 1 Center: Great Wyrm-Rest Mead-Hall (`wb_inn` 12x6, shifted west to (34, 28), door (40, 33))
    m.stamp('wb_inn', 34, 28)
    # Tier 1 East: Nordic Dragon-Prow Longhouses (`wb_long2`, `wb_long3`, `wb_hut`)
    m.stamp('wb_long2', 57, 29)                  # 8x6
    m.stamp('wb_long3', 66, 30)                  # 11x6
    m.stamp('wb_hut', 70, 39)                    # 5x5

    # Tier 0 Center: THE LAST GATE (`gt_gate6` 12x8 at (36, 54); 6-wide arch x=39..44, y=55..61 walkable!)
    m.stamp('gt_gate6', 36, 54)
    # Tier 0 SW Thermal Bathhouse (`wb_hut` 5x5 at (7, 51) — 100% clear below cliff foot!) & SE South Bastion Tower (`gt_tower` 3x6 at (69, 54))
    m.stamp('wb_hut', 7, 51)
    m.stamp('gt_tower', 69, 54)

    # Market Stalls, Communal Hearth, Well & Dragon-Skull Cairn!
    m.stamp('sh_campfire', 39, 38)               # Roaring central hearth (5x2, x=39..43, y=38..39)
    m.stamp('fw_stall_e', 47, 36)                # Honest-Trade Stall 1: "ADEQUATE SWORDS"
    m.stamp('fw_stall_i', 51, 36)                # Honest-Trade Stall 2: "BREAD (YESTERDAY'S)"
    m.stamp('pf_well', 33, 38)                   # Snow-rimmed stone well
    m.stamp('fw_skull', 57, 57)                  # Ancient Wyrm-Skull Cairn on SE terrace

    # Keep `gt_gate6` central arch (x=39..44, y=54..61) and `wb_gate` arches strictly clear of solid m.taken!
    for gx in range(39, 45):
        for gy in range(54, 62):
            m.taken[gy, gx] = False
    for gx in (14, 15, 16):
        for gy in range(3, 8):
            m.taken[gy, gx] = False
    for gx in (64, 65, 66):
        for gy in range(6, 11):
            m.taken[gy, gx] = False

    # ---- 7. Canonical Chapter 19, Ashkaar Trial, Comedy & Living Stronghold Events ----
    E = list(m.events)  # Doors: WYRMREST_GYM (42,15), C460_PC (15,34), C460_MART (27,34)

    # --- A. THREE GUARDED ROUTE TRANSFERS (0 build warnings now; live the instant routes build!) ---
    # 1. South Gate -> 872 The Wyrmspine (x=39..44, y=67)
    for gx in range(39, 45):
        E.append({
            'type': 'event', 'name': f'South Gate to Wyrmspine {gx}', 'at': [gx, 67],
            'pages': [{'trigger': 'touch', 'commands': _guarded_transfer(
                872, 75, 4, 'down',
                "The red ridge road winds south down the Wyrmspine toward the Thornwar Marches and Gloaming.",
            )}],
        })
    # 2. East Gate -> 864 Wyrmscar Rift (x=83, y=14..16)
    for gy in (14, 15, 16):
        E.append({
            'type': 'event', 'name': f'East Gate to Wyrmscar Rift {gy}', 'at': [83, gy],
            'pages': [{'trigger': 'touch', 'commands': _guarded_transfer(
                864, 3, 18, 'right',
                "The red-glass gorge of the Wyrmscar Rift drops east into the mountain's heart — where Sigrun's Draco Brazier burns white.",
            )}],
        })
    # 3. NW Arch -> 868 Rainbow Scar & Pilgrim Road to Crownhaven (x=14..16, y=0)
    rainbow_gate_rb = (
        'if (defined?(Prismfall) && Prismfall.has_badge?(18)) || $game_variables[140].to_i >= 11\n'
        '  __TRANSFER__\n'
        'else\n'
        '  pbMessage(_INTL("Wyrmrest Gate-Sentinel: The Pilgrim Road through the Rainbow Scar opens only to bearers of all eighteen Warden Seals — pass Warden Sigrun\'s Weighing Hall first!"))\n'
        '  pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)\n'
        'end'
    )
    for gx in (14, 15, 16):
        E.append({
            'type': 'event', 'name': f'NW Arch to Rainbow Scar {gx}', 'at': [gx, 0],
            'pages': [{'trigger': 'touch', 'commands': _guarded_transfer(
                868, 22, 34, 'up',
                "North beyond the Rainbow Scar lies Dominar's Toll, the Pilgrim Pass, and Crownhaven above the clouds.",
                pre_check_ruby=rainbow_gate_rb,
            )}],
        })

    # --- B. CH19 OPENING SCENE: "THE LAST GATE" (V140 == 0 -> 1, exact 38_SCRIPT_CH19.md!) ---
    last_gate_rb = (
        'pbSEPlay("Wind", 70, 95) rescue nil\n'
        'pbMessage(_INTL("Gate-guard: Halt. By the Dominar\'s order, the pass is closed to all things Zenith-tainted."))\n'
        'pbMessage(_INTL("Gate-guard: Meridian\'s Fellowship. Meridian\'s badge case."))\n'
        'pbSEPlay("GUI sel cursor", 75, 100) rescue nil\n'
        'pbWait(0.45)\n'
        'pbMessage(_INTL("Gate-guard: Say true or say nothing."))\n'
        'pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: Open it."))\n'
        'pbMessage(_INTL("Gate-guard: My lady, the Dominar —"))\n'
        'pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: Wyrmrest is the last gate."))\n'
        'pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: Dragons don\'t let anything through they haven\'t weighed."))\n'
        'pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: *I* do the weighing. Not my father. Open it."))\n'
        'pbSEPlay("Door open", 90, 75) rescue nil\n'
        '$game_screen.start_shake(4, 4, 16) rescue nil\n'
        'pbWait(0.5)\n'
        'pbSEPlay("Player bump", 85, 72) rescue nil\n'
        '$game_screen.start_flash(Color.new(255, 220, 175, 90), 12) rescue nil\n'
        'pbWait(0.3)\n'
        'pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: You don\'t challenge me yet. First you walk the Rift with me, to the Draco Plate, and you say out loud what you mean to do at the Festival. Then we\'ll see if you\'re worth a badge."))\n'
        'pbMessage(_INTL("\\\\pf[SIGRUN,deadpan]Sigrun: Tomorrow. Tonight you eat. You look like a dragon\'s leftovers."))\n'
        'pbMessage(_INTL("Find Sigrun and her Salamence along the northwest dragon-roost wall tonight before heading east to the Wyrmscar Rift."))\n'
        f'$game_variables[{V_CH19_STEP}] = 1 if $game_variables[{V_CH19_STEP}].to_i < 1\n'
        f'$game_variables[{V_STORY_CHAPTER}] = 19 if $game_variables[{V_STORY_CHAPTER}].to_i < 19\n'
        '$game_map.need_refresh = true'
    )
    for gx in range(39, 45):
        E.append({
            'type': 'event', 'name': f'Last Gate Trigger {gx}', 'at': [gx, 62],
            'pages': [
                {'trigger': 'touch', 'through': True, 'commands': [{'script': last_gate_rb}]},
                {'cond': {'var': [V_CH19_STEP, 1]}, 'trigger': 'touch', 'commands': []},
            ],
        })
    E.append({
        'type': 'event', 'name': 'Gate-Guard Captain W', 'at': [38, 62],
        'pages': [
            {'graphic': {'sprite': 'trainer_WYRM_RIDER', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': last_gate_rb}]},
            {'cond': {'var': [V_CH19_STEP, 1]}, 'graphic': {'sprite': 'trainer_WYRM_RIDER', 'dir': 'down'},
             'trigger': 'action', 'move': 'fixed',
             'commands': [
                 "Gate-guard: Lady Sigrun vouched for your passage through the Last Gate. Remember Ashkaar's law: say true or say nothing.",
             ]},
        ],
    })
    E.append(_make_npc('Gate-Guard Rider E', (45, 62), 'trainer_ASHKAAR_EMBER_RIDER', 'down', [
        "Ember-Rider: Most of the Dominar's legions rode west to Ossaria's sands. Sigrun's own wing holds Wyrmrest's walls until the war breaks.",
    ]))

    # --- C. CH19 COMEDY "WEIGHED" (V140 == 1 -> 2) + SIGRUN HANGOUT ("Weights and Measures") + FLIGHT TO 930! ---
    sigrun_wall_rb = (
        f'step = $game_variables[{V_CH19_STEP}].to_i\n'
        'if step <= 1\n'
        '  pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: Dragons don\'t let anything through they haven\'t weighed."))\n'
        '  sal = $game_map.events.values.find { |e| e.name.to_s.include?("Dreamwing") } rescue nil\n'
        '  Pokemon.play_cry(:SALAMENCE, 0, 90, 100) rescue nil\n'
        '  if sal\n'
        '    pbMoveRoute(sal, [PBMoveRoute::TURN_TOWARD_PLAYER, PBMoveRoute::WAIT, 8, PBMoveRoute::JUMP, 0, 0]) rescue nil\n'
        '    pbWait(0.45)\n'
        '  end\n'
        '  pbSEPlay("Battle damage normal", 85, 68) rescue nil\n'
        '  $game_screen.start_shake(6, 6, 18) rescue nil\n'
        '  pbWait(0.45)\n'
        '  pbMessage(_INTL("\\\\pf[SIGRUN,deadpan]Sigrun: He\'s weighing you."))\n'
        '  c = pbMessage(_INTL("Pinned beneath a very warm, very heavy Salamence."), [_INTL("Help."), _INTL("...")], 1)\n'
        '  if c == 0\n'
        '    pbMessage(_INTL("\\\\pf[SIGRUN,deadpan]Sigrun: It\'s a thorough process."))\n'
        '  end\n'
        '  Pokemon.play_cry(:SALAMENCE, 0, 70, 92) rescue nil\n'
        '  if sal\n'
        '    pbMoveRoute(sal, [PBMoveRoute::JUMP, 0, 0, PBMoveRoute::TURN_DOWN]) rescue nil\n'
        '    pbWait(0.4)\n'
        '  end\n'
        '  pbMessage(_INTL("\\\\pf[SIGRUN,smug]Sigrun: He says you\'re light. He says \'eat something\'. He\'s never said that about anyone. Neither have I. Eat something."))\n'
        '  pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: Sleep. The Rift doesn\'t care if you\'re tired."))\n'
        '  pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: I do, a little. Don\'t tell anyone."))\n'
        '  pbMessage(_INTL("Tomorrow: meet Sigrun east at the Wyrmscar Rift, or step into the Weighing Hall once your oath is spoken."))\n'
        f'  $game_variables[{V_CH19_STEP}] = 2\n'
        '  $game_map.need_refresh = true\n'
        'else\n'
        '  opts = [_INTL("Weights and Measures (Hangout)"), _INTL("Ask about the Weighing Hall")]\n'
        '  can_fly = (step >= 3 && pbRgssExists?("Data/Map930.rxdata"))\n'
        '  opts.push(_INTL("Fly to the Bone-Carters\' Camp (Glass Dunes)")) if can_fly\n'
        '  opts.push(_INTL("Leave"))\n'
        '  ch = pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: The mountain wind keeps a clear head. One honest question — and I\'ll give you one honest answer."), opts, opts.length)\n'
        '  if ch == 0\n'
        '    q = pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: Ask."), [\n'
        '      _INTL("Why did you leave the Ashkaar throne?"),\n'
        '      _INTL("What did Valen teach you?"),\n'
        '      _INTL("How is Salamence today?"),\n'
        '      _INTL("Never mind.")\n'
        '    ], 4)\n'
        '    if q == 0\n'
        '      pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: Father wants an empire that burns louder than Zenith\'s engines. Dragons don\'t need an empire — they need truth and clean sky. So I took the Warden\'s oath instead."))\n'
        '      pbMessage(_INTL("\\\\pf[SIGRUN,sad]Sigrun: He hasn\'t forgiven me for it. Maybe he never will. I\'d still make the same choice."))\n'
        '    elsif q == 1\n'
        '      pbMessage(_INTL("\\\\pf[SIGRUN,sad]Sigrun: Valen trained me to carry the Crown. Then he told me I\'d never survive it — and the worst thing I\'ve ever done was feel relieved."))\n'
        '      pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: That\'s why I\'m not going easy on you in the Hall. If you walk into Crownhaven, you walk in with your eyes open."))\n'
        '    elsif q == 2\n'
        '      pbMessage(_INTL("\\\\pf[SIGRUN,happy]Sigrun: Dreamwing? Still waiting for you to eat a decent meal. He dreamed of wings until he grew them — stubbornness runs in this roost."))\n'
        '    end\n'
        '  elsif ch == 1\n'
        '    pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: The Weighing Hall stands straight east on the upper crest. Scales, chained statues, and the rising magma tide — nothing passes unweighed."))\n'
        '    pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: Inside my arena, the Dragon\'s Den wakes its Wyrmfire every turn. Bring your sharpest answer."))\n'
        '  elsif can_fly && ch == 2\n'
        '    pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: Climb on Dreamwing. Hold tight — the wind over the Bone Sands bites."))\n'
        '    Pokemon.play_cry(:SALAMENCE, 0, 90, 100) rescue nil\n'
        '    pbFadeOutIn do\n'
        '      $game_temp.player_new_map_id = 930\n'
        '      $game_temp.player_new_x = 21\n'
        '      $game_temp.player_new_y = 22\n'
        '      $game_temp.player_new_direction = 8\n'
        '      $scene.transfer_player\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Sigrun on the Wall (Weighed & Hangout)', 'at': [17, 17],
        'pages': [{'graphic': {'sprite': 'SIGRUN', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': sigrun_wall_rb}]}],
    })
    E.append(_make_follower('Sigrun Salamence (Dreamwing)', (18, 17), 'SALAMENCE', 'down',
                            "Dreamwing the Salamence rumbles approvingly and glances meaningfully toward the mead-hall hearth — he still thinks you should eat something."))

    # --- D. NE PROVING GROUND: LEGATE VARRA KOSK (CANON TRIAL `AS_DRAGONSWORN`!) & ASHKAAR TRIAL BOARD ---
    varra_kosk_rb = (
        'if $game_self_switches[[460, @event_id, "A"]]\n'
        '  pbMessage(_INTL("Legate Varra Kosk: The proving ground remembers every stance that held firm. Carry Ashkaar\'s fire cleanly into Crownhaven, Dragonsworn."))\n'
        'else\n'
        '  badges = (defined?(Prismfall) && Prismfall.respond_to?(:badge_count)) ? Prismfall.badge_count : 17\n'
        '  if badges < 17\n'
        '    pbMessage(_INTL("Legate Varra Kosk: This is the Wyrmrest Proving Ground — home of Ashkaar\'s highest Trial, the Dragonsworn brand."))\n'
        '    pbMessage(_INTL("Legate Varra Kosk: Return when seventeen Warden Seals sing in your case."))\n'
        '  else\n'
        '    pbMessage(_INTL("Legate Varra Kosk: Seventeen Seals. Then you qualify for the highest brand in Ashkaar — the Dragonsworn Trial."))\n'
        '    pbMessage(_INTL("Legate Varra Kosk: Stand in the Dragon\'s Den and face my war-captain\'s team while the roost watches!"))\n'
        '    if pbConfirmMessage(_INTL("Accept Legate Varra Kosk\'s Dragonsworn Trial on :DRAGONS_DEN?"))\n'
        '      setBattleRule("field", :DRAGONS_DEN)\n'
        '      if TrainerBattle.start(:ASHKAAR_OFFICER, "Captain", 1)\n'
        '        pbMessage(_INTL("Legate Varra Kosk: Magnificent! Even Lady Sigrun paused on the parapet to watch that finish."))\n'
        '        c = pbMessage(_INTL("Legate Varra Kosk: By ancient custom, the victor is offered the Dragonsworn Oath to the Dominar. Will you kneel?"), [_INTL("Swear to Ashkaar"), _INTL("Refuse to kneel")], 2)\n'
        '        if c == 0\n'
        '          pbMessage(_INTL("Legate Varra Kosk: Well sworn. The fire hears an honest oath."))\n'
        '        else\n'
        '          pbMessage(_INTL("Legate Varra Kosk: Strength that won\'t kneel. Good. The dragons respect that even more."))\n'
        '        end\n'
        '        pbReceiveItem(:LOADEDDICE)\n'
        '        $game_self_switches[[460, @event_id, "A"]] = true\n'
        '        $game_map.need_refresh = true\n'
        '      end\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Legate Varra Kosk (AS_DRAGONSWORN)', 'at': [66, 13],
        'pages': [{'graphic': {'sprite': 'trainer_ASHKAAR_OFFICER', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': varra_kosk_rb}]}],
    })
    E.append({
        'type': 'event', 'name': 'Ashkaar Trial Board', 'at': [56, 15],
        'pages': [{'trigger': 'action', 'commands': [{
            'script': 'if defined?(pf_trial_board)\n  pf_trial_board(:ASHKAAR)\nelse\n  pbMessage(_INTL("ASHKAAR TRIAL BY FLAMES — Speak to Legate Varra Kosk on the Wyrmrest Proving Ground."))\nend'
        }]}],
    })

    # --- E. CANON ASHKAAR HONEST-SIGN COMEDY, DRAGON-RIDER RECRUIT + TRAPINCH, WAR-STATE NPCS & DRAGON ROOSTS! ---
    E.append(_make_npc('Honest Swordsmith', (48, 39), 'NPC 19', 'down', [
        "Swordsmith: Read the sign — 'ADEQUATE SWORDS.' In Ashkaar lying is a capital crime, so I'm not calling them 'legendary' when they're merely very sharp.",
    ]))
    E.append(_make_npc('Honest Baker', (52, 39), 'NPC 18', 'down', [
        "Baker: 'BREAD (YESTERDAY'S).' Still warm off the hearthstone, completely honest, half price!",
        "Baker: If you want today's loaves, come back in forty minutes when the oven stops roaring.",
    ]))
    E.append(_make_npc('Heights-Shy Recruit', (34, 42), 'trainer_ASHKAAR_SOLDIER_M', 'right', [
        "Dragon-Rider Recruit: Yes, I'm afraid of heights. Yes, I joined Ashkaar's sky-legions anyway. Don't ask.",
        "Dragon-Rider Recruit: Roost-Master assigned me a Trapinch 'until I'm ready.' Honestly? Trapinch is doing great on solid snow.",
    ]))
    E.append(_make_follower('Recruit Trapinch', (35, 42), 'TRAPINCH', 'left',
                            "Trapinch snaps its jaws enthusiastically from the absolute safety of ground level."))

    quartermaster_rb = (
        f'if $game_switches[{S_DOMINAR_LEGIONS}] || $game_variables[{V_WAR_STATE}].to_i >= 4\n'
        '  pbMessage(_INTL("Legion Quartermaster: Word flew back from the Glass Dunes — the horns have quieted, and riders are landing by the dozen along the eastern roosts."))\n'
        '  pbMessage(_INTL("Legion Quartermaster: Whatever comes at Crownhaven\'s Festival, Wyrmrest\'s sky-wing will be ready."))\n'
        'else\n'
        '  pbMessage(_INTL("Legion Quartermaster: Half the barracks are empty — Dominar Hrothgar marched the main legions west into Ossaria\'s dunes."))\n'
        '  pbMessage(_INTL("Legion Quartermaster: Only Lady Sigrun\'s personal wing remains on these cliffs. Keep your footing on the icy stairs."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Legion Quartermaster (War State)', 'at': [45, 42],
        'pages': [{'graphic': {'sprite': 'trainer_ASHKAAR_OFFICER', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': quartermaster_rb}]}],
    })
    E.append(_make_npc('Rift-Trail Watcher', (78, 13), 'trainer_WYRM_RIDER', 'down', [
        "Rift-Trail Watcher: The eastern trail drops straight into the Wyrmscar Rift, where the Draco Plate's white fire burns.",
        "Rift-Trail Watcher: Ashkaar burns liars. When you stand before the brazier, speak only what you mean.",
    ]))
    E.append(_make_npc('Pilgrim Pass Sentinel', (12, 6), 'trainer_ASHKAAR_SOLDIER_F', 'right', [
        "Pass Sentinel: Through this northern arch lies the Rainbow Scar and the Pilgrim Road to Crownhaven.",
        "Pass Sentinel: Only bearers of Lady Sigrun's Wyrm Badge — the eighteenth and final Seal — may cross.",
    ]))
    E.append(_make_npc('Mead-Hall Hearthkeeper', (42, 34), 'NPC 11', 'down', [
        "Hearthkeeper: Wyrm-Rest Great Hall keeps the fires roaring day and night! Even Lady Sigrun slips in for mutton stew when she thinks the riders aren't looking.",
    ]))
    E.append(_make_npc('Alpine Bathhouse Keeper', (12, 55), 'NPC 08', 'down', [
        "Bathhouse Keeper: Volcanic vents beneath the Wyrmspine keep this tarn steaming even in deep snow. Dragons love soaking their wings here after patrol.",
    ]))
    E.append(_make_npc('Cairn Chronicler', (60, 58), 'NPC 14', 'left', [
        "Chronicler: That great dragon skull marks the roost where the first Dominar swore the Fire-Court Law three centuries ago.",
        "Chronicler: 'Say true or say nothing.' Every stone in Wyrmrest was laid on those five words.",
    ]))
    E.append(_make_npc('East Hold Rider', (63, 37), 'trainer_ASHKAAR_EMBER_RIDER', 'down', [
        "Ember-Rider: Look at the dragon prows carved into every gable — we build our halls to look like ships sailing the clouds.",
    ]))

    # Perched Dragon Roost Followers across all 3 tiers (atmospheric living dragon stronghold!)
    E.append(_make_follower('Roost Flygon', (10, 17), 'FLYGON', 'right',
                            "Flygon beats its emerald wings, kicking up a crisp swirl of snow and warm ash."))
    E.append(_make_follower('Roost Noivern', (28, 16), 'NOIVERN', 'down',
                            "Noivern perches calmly on the watch-terrace, listening to wind echoes rolling up the Wyrmspine."))
    E.append(_make_follower('Roost Haxorus', (72, 12), 'HAXORUS', 'left',
                            "Haxorus polishes its obsidian tusks against a basalt pillar beside the Proving Ground."))
    E.append(_make_follower('Roost Dragapult', (55, 11), 'DRAGAPULT', 'down',
                            "Dragapult hovers silently beside the Weighing Hall tower, Dreepy peeking curiously from its horns."))
    E.append(_make_follower('Hold Axew', (64, 39), 'AXEW', 'left',
                            "Axew nibbles happily on a frost-sweetened berry outside the riders' longhouse."))
    E.append(_make_follower('Hold Bagon', (56, 42), 'BAGON', 'up',
                            "Bagon gazes longingly up at the soaring dragons above the Weighing Hall, dreaming of wings."))

    # Collectibles (2 visible items + 1 hidden item!)
    E.append(_visible_item((9, 63), 'DRAGONFANG', 'Item (Dragon Fang)'))
    E.append(_visible_item((73, 62), 'DRAGONSCALE', 'Item (Dragon Scale)'))
    E.append(_hidden_item((54, 63), 'ELEMENTALSEED', 'HiddenItem (Elemental Seed)'))

    # Solid Town Signs (placed on solid signpost bases -> 0 over_trigger!)
    E.append(_sign('Wyrmrest Stronghold Sign', (20, 35),
                   "WYRMREST — 'The Last Gate of Ashkaar. Say true or say nothing.'"))
    E.append(_sign('Weighing Hall Sign', (36, 16),
                   "WYRMREST GYM 18 — THE WEIGHING HALL. Warden Sigrun Ashfall (Dragon / :DRAGONS_DEN)."))
    E.append(_sign('Proving Ground Sign', (59, 18),
                   "THE WYRMREST PROVING GROUND — Ashkaar's Dragonsworn Brand. Speak with Legate Varra Kosk."))
    E.append(_sign('Wyrmrest Mart Sign', (29, 34),
                   "WYRMREST SUPPLY HALL — Honest Coin, Endgame Dragon & Elite Provisions."))
    E.append(_sign('Last Gate Plaque', (35, 62),
                   "THE LAST GATE — South: The Wyrmspine (872). East Crest: Wyrmscar Rift (864). North Arch: Rainbow Scar (868)."))

    # ---- 8. Protection Mask, Thermal Footbridge, Braziers, Standards, Signposts & Alpine Groves ----
    keep_pts = [tuple(e['at']) for e in E] + [
        (15, 35), (27, 35), (44, 16), (40, 34),
        (22, 19), (22, 25), (58, 20), (58, 26),
        (18, 44), (18, 50), (41, 45), (41, 51), (66, 45), (66, 51),
        (41, 58), (42, 58), (41, 61), (42, 61), (41, 66), (15, 1), (15, 2), (81, 15), (82, 15),
    ]
    prot = reserve_mask(m, keep_pts, pad=1)

    # Timber Footbridge over the SW Steaming Hot-Spring Tarn (x=18..21, y=56..63)
    for y in range(56, 64):
        if m.cls[y, 19] in ('w', 'W') or m.cls[y, 20] in ('w', 'W'):
            for dx, bx in enumerate((18, 19, 20, 21)):
                col = 0 if dx == 0 else (2 if dx == 3 else 1)
                m.over.append((1, bx, y, DOCK_MID[col]))
                m.taken[y, bx] = True

    # Place solid wooden signposts & Trial Board post at exact sign coords!
    for sx, sy in ((20, 35), (36, 16), (59, 18), (29, 34), (35, 62), (56, 15)):
        _place_1x2_over(m, 'pf_signpost', sx, sy, solid=True)

    # Blazing Ashkaar Flame Braziers (`fw_brazier`) lining the Weighing Hall, Proving Ground, Hearth & Last Gate!
    brazier_pts = [
        (39, 16), (49, 16), (39, 19), (49, 19),             # Weighing Hall Citadel & Overlook
        (31, 15), (54, 15),                                  # Flanking Bastion Towers
        (58, 11), (73, 11), (58, 17), (73, 17),             # Proving Ground 4-Corner Braziers!
        (13, 17), (22, 17),                                  # NW Roost Wall
        (12, 35), (18, 35), (25, 35),                        # PC & Mart Braziers
        (36, 37), (46, 37), (36, 42), (46, 42),             # Hearth Plaza
        (37, 53), (46, 53), (37, 63), (46, 63),             # The Last Gate Braziers!
        (55, 57), (61, 57), (68, 60),                       # SE Dragon-Bone Cairn & Watchtower
    ]
    for bx, by in brazier_pts:
        if not prot[by, bx] and m.inb(bx, by - 1) and not m.cliff[by, bx] and not m.taken[by, bx]:
            _place_1x2_over(m, 'fw_brazier', bx, by, solid=True)

    # Ashkaar Dragon-Bone War Standards (`wr_ban_bone`) flanking the citadel, stairheads & Last Gate!
    banner_pts = [
        (36, 19), (51, 19), (19, 18), (61, 19),
        (38, 45), (44, 45), (35, 61), (48, 61), (75, 13), (12, 4),
    ]
    for bx, by in banner_pts:
        if not prot[by, bx] and m.inb(bx, by - 2) and not m.cliff[by, bx] and not m.taken[by, bx]:
            _place_1x2_over(m, 'wr_ban_bone', bx, by, solid=True)

    # Timber Benches around the Hearth & Overlook
    for bx, by in ((39, 41), (42, 41), (15, 19), (41, 19), (46, 19), (14, 54), (62, 53)):
        if can_put_clean(m, 'pf_logbench', bx, by, on='.de', prot=prot):
            m.stamp('pf_logbench', bx, by)

    # Deep Overlapping Alpine Spruce & Teal Pine Groves framing every tier!
    groves = [
        (4, 12, 5, 3.0), (26, 6, 4, 2.4), (56, 6, 4, 2.4), (77, 8, 5, 2.8),
        (5, 28, 5, 2.8), (5, 42, 5, 2.8), (78, 28, 5, 2.8), (78, 43, 5, 2.8),
        (5, 58, 5, 2.8), (32, 57, 4, 2.4), (77, 57, 5, 2.8), (50, 56, 3, 2.2),
        (6, 65, 5, 2.6), (30, 65, 5, 2.6), (51, 65, 5, 2.6), (72, 65, 5, 2.6),
    ]
    for gi, (gx, gy, cnt, rad) in enumerate(groves):
        _place_alpine_grove(m, gx, gy, count=cnt, radius=rad, prot=prot, seed=460 + gi)

    # Paint map + infill dense snow-spruce borders + curling chimney smoke + water glints!
    m.paint()
    _infill_alpine_spruces(m, seed=460)
    add_water_glints(m, water_cls='wW', seed=460, density=0.08)

    # Curling white chimney smoke over longhouses, PC, Bathhouse, and Great Mead-Hall!
    _stamp_chimney_smoke(m, [
        (17, 27), (41, 26), (12, 6), (62, 27), (72, 28), (27, 27), (10, 49),
    ])

    # Crisp Alpine Snow Drifts, Tracks, Frost & Cliff Icicles (rich natural texture & rubric layer2/layer3!)
    rng = random.Random(46099)
    drifts = [P1('fw_drift0'), P1('fw_drift1'), P1('fw_drift2')]
    tracks = [P1('fw_tracks0'), P1('fw_tracks1')]
    icys = [P1('fw_icy0'), P1('fw_icy1'), P1('fw_icy2')]
    keep_set = set(keep_pts)
    for y in range(2, H - 2):
        for x in range(2, W - 2):
            if m.cliff[y, x]:
                if int(m.L[2, y, x]) == 0 and rng.random() < 0.42:
                    m.L[2, y, x] = rng.choice(icys)
                continue
            if m.taken[y, x] or m.cls[y, x] in ('w', 'W', 'T') or (x, y) in keep_set:
                continue
            if (x, y) == tuple(WYRMREST_HEAL_SPOT[1:]):
                continue
            if int(m.L[1, y, x]) == 0 and int(m.L[2, y, x]) == 0:
                r = rng.random()
                if m.cls[y, x] == '.' and r < 0.28:
                    m.L[1, y, x] = rng.choice(drifts) if r < 0.18 else rng.choice(SAFE_FROST)
                elif m.cls[y, x] in ('d', 'e') and r < 0.22:
                    m.L[1, y, x] = rng.choice(tracks) if r < 0.13 else rng.choice(SAFE_CRACKS)
            elif int(m.L[2, y, x]) == 0 and m.cls[y, x] in ('.', 'd', 'e') and rng.random() < 0.10:
                m.L[2, y, x] = rng.choice(SAFE_FROST)

    # Seal unconnected outer perimeter edges cleanly (only NW x=14..16 y=0, East x=83 y=14..16, South x=39..44 y=67 open!)
    open_edges = (
        [(gx, 0) for gx in (14, 15, 16)]
        + [(W - 1, gy) for gy in (14, 15, 16)]
        + [(gx, H - 1) for gx in range(39, 45)]
    )
    seal_unconnected_edges(m, open_cells=open_edges)

    # Resolve to real TS 52 tile IDs (ZERO automated outdoor depthkit.py cast-shadow strips!)
    Lr = RC.resolve(m.L, TID_SNOW).astype(np.int32)
    _fix_autotiles(Lr)

    # Guard HealingSpot (15, 35) & HiddenItem (54, 63) completely spotless!
    Lr[1, 35, 15] = 0
    Lr[2, 35, 15] = 0
    Lr[2, 63, 54] = 0

    PG.guard(Lr, TID_SNOW, [tuple(e['at']) for e in E] + [tuple(WYRMREST_HEAL_SPOT[1:])], 'Map 460 Wyrmrest')
    _verify_map_strict(
        Lr, TID_SNOW, E, start=(15, 35), label='Map 460 Wyrmrest (84x68 Grand v2)',
        check_rubric=True, check_border_leaks=True, outdoor=True,
        must_be_clear=[(15, 35), (27, 35), (44, 16), (41, 65), (15, 1), (82, 15)],
    )

    spec = {
        'id': 460,
        'name': 'Wyrmrest',
        'bgm': 'Ingido Plateau',
        'field': 'ASHEN_WASTE',
        'map_audio': {'bgm': 'Town - Crownhaven', 'bgs': ''},
        'tone': [8, 0, -6, 2],   # Crisp alpine twilight-ember glow over snowy dragon-crest peaks!
        'metadata': {
            'Name': 'Wyrmrest',
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': True,
            'HealingSpot': WYRMREST_HEAL_SPOT,
            'MapPosition': WYRMREST_POS,
            'BattleBack': 'mountain',
        },
        'biome': 'city',
        'tileset': TID_SNOW,
        'events': E,
    }
    _write_spec(460, Lr, spec, '460_wyrmrest.yaml',
                '# GENERATED by mapgen/layouts/wyrmrest_town.py (Batch 5B Grand v2): Wyrmrest 84x68 Alpine Dragon Stronghold.\n')
    return Lr


# =================================================================================================
# 2. MAP 461 — WYRMREST POKÉMON CENTER (21x16, TS 34 — Bespoke Nordic Alpine Dragon-Lodge Hearth Sanctuary)
#    Built cleanly using verified `pckit.py` primitives (ZERO edits to `pckit.py`!) & verified via
#    `PCK.verify_grand_pc`: 0 fake stairs, 0 yellow waffle stickers, 0 floating mini-marts, 0px void!
# =================================================================================================
def build_461():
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
    cfg = PCK.THEMES['rimeholt']   # Warm Sheridan cedar timber vaulted back wall!

    # Sculpted 21x16 Dragon-Lodge footprint (subtle outer corner chamfers outside arrival camera -> 0px void!)
    chamfers = ((1, 13, 1, 13), (19, 13, 19, 13))
    floor = PCK._build_floor_mask(W, H, cx, fy0, fy1, vy, ey, chamfers=chamfers)
    PCK._seam_vaulted_walls(L, floor, cfg)

    # Warm honey-oak floorboards + dark volcanic-slate hearthstone alcove & sanctuary + sandstone foyer!
    PCK._put_wing_floor(L, 'oak', 1, fy0, 19, fy1, mask=floor)
    PCK._put_9slice(L, PCK.DARK_CHARCOAL_STONE, 1, fy0, 5, 6, z=0, mask=floor)      # West Hearthstone Fireplace Apron!
    PCK._put_9slice(L, PCK.SANDSTONE_TRAVERTINE, 7, fy0, 13, 6, z=0, mask=floor)    # Central Sanctuary Dais Stone
    PCK._put_9slice(L, PCK.SANDSTONE_TRAVERTINE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    PCK._put_9slice(L, PCK.SANDSTONE_TRAVERTINE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    # Harmonized Crimson Dragon-Banner Runner & Warm Nordic Woven Hearth Rugs (ZERO yellow waffle stickers!)
    PCK._put_rug(L, PCK.HOTEL_CRIMSON_RUG, cx - 1, 8, cx + 1, ey, z=1, mask=floor)
    PCK._put_rug(L, 'nordic', 2, 8, 6, 12, z=1, mask=floor)
    PCK._put_rug(L, PCK.BROWN_WOVEN_RUG, 14, 7, 19, 11, z=1, mask=floor)

    # Vaulted Timber Back Wall: Matched Gold Dragon Banners, Crimson Alpine Windows, Timber Pilasters & Media Wall!
    PCK._put_grid_force(L, PCK.BANNER_GOLD_L, 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.HOTEL_RED_WIN, 2, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.TAPESTRY_GOLD, 4, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_TIMBER, c_x0 - 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_TIMBER, c_x1 + 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.BANNER_GOLD_R, 17, 1, z_rows=(1, 1))
    PCK._place_wall_media(L, anc, cfg)

    # Center-North Recessed Volcanic-Slate Healing Sanctuary (x=7..13, y=5, verified spotless 0x8f!)
    counter_cells = []
    shadow_casters = []
    PCK._paint_healing_sanctuary(L, ts34, anc, 'slate_recessed', counter_cells, shadow_casters,
                                 pier_kind='stone', plant_key='fern')
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 6, 5)
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 14, 5)

    # West Dragon-Riders' Hearth & Broth Lounge: Roaring Furnace Hearth + Kettle Stove + Coat Stand + Rest Divan + Tea Table!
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

    # East Roost-Keepers' Charter & Hearth Table Nook: Communal Broth Table, Dragon-Hoard Ruby Ore, Bookcase & Easel!
    PCK._put_grid_force(L, PCK.ORE_RUBY, 17, 4, z_rows=(2, 1))
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 19, 5)
    PCK._fill_rug_under(L, PCK.BROWN_WOVEN_RUG[1][1], 16, 7, 3, 3)
    PCK._put_grid_force(L, PCK.TAVERN_TABLE, 16, 7, z_rows=(2, 1, 1))
    L[2, 8, 16] = 4537   # Warm mutton stew plate
    L[2, 8, 17] = 4541   # Steaming mug
    L[2, 8, 18] = 4557   # Teapot
    L[1, 8, 19] = 4077   # Timber stool east of table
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

    # Canonical Events & take_events
    circular_rb = (
        'pbMessage(_INTL("WARDENS\' CIRCULAR — Wyrmrest Posting (Final Gate):"))\n'
        'pbMessage(_INTL("Sigrun: \\"Eighteen roads lead to Crownhaven. None of them cross Wyrmrest unweighed.\\""))\n'
        'pbMessage(_INTL("Brann: \\"Tell your riders to stop borrowing my forge tongs for roasting chestnuts.\\""))\n'
        'pbMessage(_INTL("Sigrun: \\"Buy longer tongs, Brann.\\""))\n'
    )
    screen_rb = (
        'pbMessage(_INTL("ACCORD BROADCAST — Ashkaar Mountain Dispatch: Wyrmrest stands as the eighteenth and final Warden Gate before Crownhaven\'s Festival of Champions."))\n'
        'pbMessage(_INTL("FIELD BRIEFING (:DRAGONS_DEN): Inside Sigrun\'s Weighing Hall, heat surges into Awakened Wyrmfire — Dragon x2, Fire x1.5, Ice halved, and Dragons heal each turn! An Elemental Seed grants +1 Atk, +1 Speed & Flash Fire."))\n'
    )
    rest_rb = (
        'if pbConfirmMessage(_INTL("A fur-draped cedar divan beside the roaring alpine dragon-hearth. Rest with your Pokémon?"))\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Crackling cedar warmth melts the mountain chill. Your Pokémon are completely restored!"))\n'
        'end'
    )

    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [cx - 1, ey], 'link': 'C460_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit Center', 'at': [cx, ey], 'link': 'C460_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [cx + 1, ey], 'link': 'C460_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'event', 'name': 'Dispatch Monitor', 'at': list(anc['screen']),
         'pages': [{'trigger': 'action', 'commands': [{'script': screen_rb}]}]},
        {'type': 'event', 'name': 'Wardens Circular Board', 'at': list(anc['board']),
         'pages': [{'trigger': 'action', 'commands': [{'script': circular_rb}]}]},
        {'type': 'event', 'name': 'Hearth Divan W', 'at': list(rb0),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        {'type': 'event', 'name': 'Hearth Divan E', 'at': list(rb1),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        _make_npc('Dragon-Rider Scout', anc['npc_spots'][0], 'trainer_WYRM_RIDER', 'right', [
            "Wyrm-Rider Scout: Don't rely on Ice moves alone inside Warden Sigrun's Weighing Hall! When the Dragon's Den wakes its Wyrmfire, Ice attacks are cut in half.",
            "Wyrm-Rider Scout: Fairy coverage, Haban Berries, and an Elemental Seed from our Mart next door will keep your team standing against her Mega Salamence!",
        ]),
        _make_npc('Hearth-Tender Elder', anc['npc_spots'][1], 'NPC 14', 'left', [
            "Hearth Elder: Ashkaar's oldest law is carved into every stone of the Wyrmscar Rift: 'Say true or say nothing.'",
            "Hearth Elder: Warm yourself by the fire tonight, young walker. Tomorrow the mountain weighs your heart.",
        ]),
    ]
    take_events = [
        {'template': 'pokecenter', 'name': 'Nurse', 'at': list(anc['nurse'])},
        {'template': 'pokecenter', 'name': 'Healing balls', 'at': list(anc['healing_balls'])},
        {'template': 'pokecenter', 'name': 'PC', 'at': list(anc['pc'])},
        {'template': 'pokecenter', 'name': 'Town Map, size(2,1)', 'at': list(anc['town_map'])},
    ]

    ev_pts = [tuple(e['at']) for e in events] + [tuple(te['at']) for te in take_events]
    PG.guard(L, TID_INT, ev_pts, 'Map 461 Wyrmrest Pokémon Center')

    spec = {
        'id': 461,
        'name': 'Wyrmrest Pokémon Center',
        'parent': 460,
        'bgm': 'Poke Center',
        'map_audio': {'bgs': ''},
        'tone': [10, 2, -8, 0],   # Warm amber alpine hearth-lodge glow!
        'metadata': {
            'ShowArea': False,
            'HealingSpot': WYRMREST_HEAL_SPOT,
            'MapPosition': WYRMREST_POS,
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
        '_layout': 'wyrmrest_alpine_hearth',
        '_shadows': n_shadows,
    }
    st = PCK.verify_grand_pc(L, spec, counter_cells=counter_cells,
                             label='Map 461 Wyrmrest Pokémon Center (wyrmrest_alpine_hearth/21x16)')
    print(f"Map 461 Wyrmrest Pokémon Center (Nordic Alpine Hearth Sanctuary 21x16): PASS "
          f"(BFS={st['bfs_cells']}, c80={st['counters_verified']}, shad={n_shadows}, "
          f"pg={st['passguard_hits']}, ot={st['over_triggers']}, void={st['viewport_void_px']}px)")

    os.makedirs(RAW_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, '461.npy'), L.astype(np.int16))
    clean_sp = {k: v for k, v in spec.items() if not k.startswith('_')}
    with open(os.path.join(SPEC_DIR, '461_wyrmrest_pc.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/wyrmrest_town.py (Batch 5B Grand v2): Wyrmrest Pokémon Center (21x16 Nordic Alpine Hearth Sanctuary).\n')
        f.write(yaml.safe_dump(clean_sp, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/461_wyrmrest_pc.yaml and data/raw/461.npy')
    return L


# =================================================================================================
# 3. MAP 462 — WYRMREST MART (12x10, TS 34 — Spotless 0x8f Counter + Badge-18 Dragon/Elite Stock)
# =================================================================================================
def build_462():
    W, H = 12, 10
    L = np.zeros((3, H, W), dtype=np.int32)
    floor = np.zeros((H, W), dtype=bool)
    floor[2:9, 1:11] = True
    floor[8, 1] = False
    floor[8, 10] = False
    floor[9, 5:7] = True

    _seam_timber_ts34(L, floor, wall_rows=2)
    _put_9slice34(L, ALPINE_SLATE, 1, 2, 10, 8, z=0, mask=floor)
    _put_9slice34(L, ALPINE_SLATE, 5, 9, 6, 9, z=0, mask=floor)
    _put_9slice34(L, DARK_WOOD, 4, 2, 9, 7, z=0, mask=floor)
    _put_9slice34(L, HOTEL_CRIMSON_RUG, 5, 4, 7, 6, z=1, mask=floor)
    L[1, 8, 5] = 7172; L[1, 8, 6] = 7174
    L[1, 9, 5] = 7188; L[1, 9, 6] = 7190

    _put_grid34(L, WALL_PAINTING_WARM, 1, 0, z_rows=(1, 1))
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
        assert ts34['passages'][t] == 0x8f, f'462 counter ({cx},{cy}) tile {t} pas={hex(ts34["passages"][t])} != 0x8f!'

    _put_tf34(L, 'shelf_goods', 9, 2)
    _put_tf34(L, 'shelf_bottles', 1, 6)
    _put_tf34(L, 'crate_i', 8, 5)
    L[1, 7, 10] = 4077
    L[2, 7, 9] = 2271
    L[1, 8, 9] = 2279

    # Canonical Ch19 Badge-18 Dragon/Ice/Elite Endgame Stock (ALL verified Essentials IDs!)
    mart_items = [
        'POKEBALL', 'GREATBALL', 'ULTRABALL', 'DUSKBALL', 'TIMERBALL', 'QUICKBALL', 'REPEATBALL',
        'HYPERPOTION', 'MAXPOTION', 'FULLRESTORE', 'FULLHEAL', 'REVIVE', 'MAXREPEL', 'ESCAPEROPE',
        'DRAGONFANG', 'ELEMENTALSEED', 'HABANBERRY', 'YACHEBERRY', 'HEATROCK', 'ICYROCK',
    ]
    items_rb = ', '.join(':' + it for it in mart_items)
    clerk_ruby = (
        'pbMessage(_INTL("Mart Clerk: Honest Ashkaar provisions — no false weights, no inflated boasts! Full Restores, Dragon Fangs, Elemental Seeds, Haban & Yache Berries, and Festival-grade Balls."))\n'
        f'pbPokemonMart([{items_rb}])'
    )

    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [5, 9], 'link': 'C460_MART', 'arrive': [5, 9, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [6, 9], 'link': 'C460_MART', 'arrive': [5, 9, 'up']},
        {
            'type': 'event', 'name': 'Mart Clerk', 'at': [2, 3],
            'pages': [{
                'graphic': {'sprite': 'NPC 19', 'dir': 'right'},
                'trigger': 'action', 'move': 'fixed',
                'commands': [{'script': clerk_ruby}],
            }],
        },
        _make_npc('Wyrmrest Provisioner', (7, 6), 'trainer_COOLTRAINER_M', 'right', [
            "Provisioner: Stock up on Elemental Seeds before climbing to Sigrun's Weighing Hall!",
            "Provisioner: On the Dragon's Den field, an Elemental Seed boosts Attack and Speed and grants Flash Fire — it's saved more challengers than any potion.",
        ]),
    ]

    ev_pts = [(5, 9), (6, 9), (5, 8), (4, 3), (2, 5), (2, 3), (7, 6)]
    PG.guard(L, TID_INT, ev_pts, 'Map 462 Wyrmrest Mart')
    _verify_map_strict(L, TID_INT, events, start=(5, 8), label='Map 462 Wyrmrest Mart', exit_row=9)

    _write_spec(462, L, {
        'id': 462,
        'name': 'Wyrmrest Mart',
        'parent': 460,
        'bgm': 'Poke Mart',
        'map_audio': {'bgs': ''},
        'tone': [8, 2, -6, 0],
        'metadata': {'MapPosition': WYRMREST_POS},
        'biome': 'interior',
        'tileset': TID_INT,
        'events': events,
    }, '462_wyrmrest_mart.yaml', '# GENERATED by mapgen/layouts/wyrmrest_town.py (Batch 5B): Wyrmrest Mart.\n')
    return L


def main():
    build_460()
    build_461()
    build_462()
    print('ALL 3 WYRMREST GRAND v2 TOWN & SERVICE MAPS (460..462) BUILT & STRICTLY VERIFIED!')


if __name__ == '__main__':
    main()
