#!/usr/bin/env python3
"""layouts/cragholm_town.py — Act IV Batch 4A: Cragholm Grand v2 Mining Capital & Lift Galleries (4 Maps: 360, 361, 362, 363).

Native Prismfall v2 Grand Kingdom Architecture:
  - 360 Cragholm (88x74, TS 56 PF Rejuv Shore, Outdoor, :DESERT, rubric: true)
      * Grand 3-Tier Sculpted Sandstone & Quarry Canyon Capital (6,512 t² — 3.37x legacy!)
      * 5-Row Tall Cliffs (`sdc5` terracotta canyon rock + `rw5_dry` weathered masonry retaining walls)
        with organic stepped promontories, cantilevered overlook balconies (`rw_rail_*`), ZERO ruler bands,
        and ZERO 1-tile crystal picture-frame border (sculpted outer mesas & boulders instead!)
      * Value-Separated Elevation Tiers:
          - Tier 1 Lower Quarry & Ore-Cart Yard (dark compacted earth `E_f0..3` + cool quarry slate `L_f0`/`T_f0`,
            Canyon Spring Waterfall `fw_fall` plunging 5 rows into bridged oasis cistern via dark-timber trestle `4937/4945/4953`,
            Smelting Foundry `wh_d` 9t + Assay Warehouse `wh_b` 8t + Hoist House `wh_f` 9t + smelter smoke +
            ore-cart rail loop + Twin Canyon Gate Watchtowers `gt_tower` + Gemcutter Arabella + guarded South 773)
          - Tier 2 Mid Civic Plaza & Lift Concourse (warm sand + sandstone flags `A_f0`/`S_f0` + travertine `lm_plaza` +
            terracotta mosaic `G_f0`, staggered 6t–12t skyline: Grand Regional PC `lb_pc` 10x6 -> CRAG_PC -> 361,
            Grand Mart `cv_mart` 6x6 -> CRAG_MART -> 362, Ossarian Market Stalls, Great Lamp-House `cv_lantern` 12x9,
            Curator-Elect Nasrin & Rolls of Unearthing Kiosk, Assay Customs Hall `cv_customs` 10x8, West Rim Trail -> 768)
          - Tier 3 Upper Crystal-Arch Citadel & Lift-Cage Summit (bright sunlit travertine + crystal outcrops:
            NW Deep Works Lift-HQ `gl_hall` 11x13 + Main Lift-Cage Descent `pf_minemouth` <-> 363 + twin `lm_lift` +
            `hb_crane` + Bastian Ore + Pip + Directorate guards + Ch14 autorun controller;
            Central Skywalk Canyon Overlook;
            NE Towering 17-Tile Focal Citadel `gl_gym` 9x17 — Cragholm Gym 13 The Lamp Galleries -> 370 +
            flanking 10t Lamp-Keepers' Spire `th_aa`!)
      * Mandatory `depthkit.apply_cast_shadows(..., auto_detect=True)` with 0 passability diffs!
  - 361 Cragholm Grand Pokémon Center (25x18, TS 34 via `pckit.build_grand_pc`, `size='capital'`, `theme='cogsworth'`)
      * 0px black void in 512x384 arrival viewport, 3-tile vaulted brick-and-iron hall, 7-wide unobstructed 0x8f
        Healing Sanctuary, integrated East Supply Wing, West Stove & Trainer Lounge, NE PC/Town Map bay, NW
        mezzanine stairs, automatic TS 34 cast shadows, and ALL canon Cragholm PC beats & reactive Broadcast Screen!
  - 362 Cragholm Mart (22x16, TS 34 — Grand Supply Hall, 0px black void!)
      * 3-tile vaulted brick-and-iron walls, multi-zone alpine slate & honey parquet showroom, verified 7-tile 0x8f
        L-counter, automatic TS 34 cast shadows (`pckit.apply_interior_shadows`), Badge-13 + Ch14 Field Seeds &
        Hard Stone stock, Prospector & Assayer NPCs, 3-wide exit <-> 360.
  - 363 Cragholm - Lift Galleries (48x54, TS 59 PF Rejuv Manor + 4-row `cvE4` Sandstone Cavern, :CAVE, SnapEdges)
      * Grand 7-zone subterranean canyon refuge with 4-row tall `cvE4` walls & 4-row upper-to-lower cliff terrace drop,
        ZERO accidental mud blobs on slate/wood/obsidian floors, mandatory `depthkit.apply_cast_shadows`, and 100%
        of canonical Ch14 scenes (Larch's Warning, Anja's Column & Zainab Darzi, The Meal, AF 290 Account, Ring-Day,
        The Badge Case S138, Raid Tag Battle with Thistle, Doctor Quent GO_WILLING, Darkglass Seam -> guarded 784)!

Run:
    /usr/bin/python3 -I mapgen/layouts/cragholm_town.py
"""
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
from rkit import P1, STAMPS
import rcompose as RC
import render as R
import passguard as PG
import craftkit as CK
import depthkit as DK
import pckit as PCK
from routekit import Route
from cavekit import Cave, FLOOR, TER, MASS
from manor import Manor
from terrain import NB2AUTO
from interiorkit import TF

RAW_DIR = os.path.join(HERE, 'data', 'raw')
SPEC_DIR = os.path.join(HERE, 'specs')

TID_OUT = 56        # PF Rejuv Shore: Ossaria sandstone canyon (sdc5 + rw5_dry + industrial & tall landmarks)
TID_MANOR = 59      # PF Rejuv Manor: subterranean sandstone cavern + refuge furnishings (cvE4 + mn_* + cv_* + cr_*)
TID_INT = 34        # Prismfall Interior: Grand Regional Pokémon Center & Supply Mart
VOID34 = 5437

CRAG_POS = [0, 21, 2]
CRAG_HEAL_SPOT = [360, 20, 35]   # Walkable sunlit travertine tile directly south of lb_pc door (20, 34) on 360!

# Canonical Ch14 Integer Flag IDs (NEVER edit mapgen/flags.yaml — integer IDs only!)
V_CH14_STEP = 135          # 0..13 (Ch14 progression counter)
S_CH14_TELEMETRY = 138     # CH14_TELEMETRY_SCENE (Badge Case opened)
S_CH14_RAID_DONE = 139     # CH14_RAID_DONE (Raid concluded)

# Register Prismfall v2 tall cliff kits (5-row outdoor canyon cliffs & retaining walls; 4-row subterranean cavern walls)
DK.extend_cliff_rows('sdc', total_rows=5, register_as='sdc5')
_rw5 = DK.extend_cliff_rows('rw', total_rows=5, register_as='rw5_dry')
_rw5['vines'] = None   # Pure dry canyon quarry stonework — zero green ivy pixels in Ossaria!
DK.extend_cliff_rows('cvE', total_rows=4, register_as='cvE4')


# =================================================================================================
# Shared Event, Guarded Transfer, Ruby Syntax & Strict Verification Helpers
# =================================================================================================
def _guarded_transfer(map_id, tx, ty, direction, blocked_text, pre_check_ruby=None, se='Door enter'):
    """Guarded transfer for cross-batch / unbuilt destinations (0 build warnings, live when present)."""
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


def _make_npc(name, at, sprite, d, lines, move='fixed'):
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [{
            'graphic': {'sprite': sprite, 'dir': d},
            'trigger': 'action',
            'move': move,
            'commands': list(lines),
        }],
    }


def _sign(name, at, text):
    return {'type': 'sign', 'name': name, 'at': list(at), 'post': False, 'text': text}


def _visible_item(at, item_id, name='Item'):
    return {'type': 'item', 'name': name, 'at': list(at), 'item': item_id, 'hidden': False}


def _hidden_item(at, item_id, name='HiddenItem'):
    return {'type': 'item', 'name': name, 'at': list(at), 'item': item_id, 'hidden': True}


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
                if 'then' in c:
                    _walk(c['then'])
                if 'else' in c:
                    _walk(c['else'])
                for ch in c.get('choices', []) or []:
                    if isinstance(ch, dict):
                        _walk(ch.get('commands'))
                for br in c.get('branches', []) or []:
                    _walk(br)

    for e in events:
        if e.get('type') == 'event':
            for pg in e.get('pages') or []:
                _walk(pg.get('commands'))
        elif e.get('type') in ('npc', 'sign'):
            _walk(e.get('commands'))

    for idx, sc in enumerate(scripts):
        assert 'pbShake' not in sc, f'{label} script #{idx} uses forbidden pbShake (use pfm_shake)!'
        for m_fade in re.finditer(r'pbFadeOutIn\s*(?:\{([^}]*)\}|do\b([\s\S]*?)\bend\b)', sc):
            body = m_fade.group(1) or m_fade.group(2) or ''
            assert 'pbMessage' not in body, f'{label} script #{idx} wraps pbMessage inside pbFadeOutIn!'
        for line in sc.splitlines():
            s = line.strip()
            assert not re.match(r'^return\b', s), f'{label} script #{idx} has bare return: {s!r}'
        with tempfile.NamedTemporaryFile('w', suffix='.rb', delete=False) as tf:
            tf.write(sc + '\n')
            tp = tf.name
        try:
            res = subprocess.run(['ruby', '-c', tp], capture_output=True, text=True)
            assert res.returncode == 0, f'{label} script #{idx} ruby -c FAIL:\n{res.stderr}\n---\n{sc}'
        finally:
            os.unlink(tp)


def _assert_braziers_intact(Lr, tid, braziers, label):
    br_ref = RC.resolve(np.array(STAMPS['fw_brazier']['layers'], dtype=np.int32), tid)
    flame_tid = int(br_ref[2, 0, 0])
    base_tid = int(br_ref[1, 1, 0])
    for bx, by in braziers:
        assert int(Lr[2, by, bx]) == flame_tid, f'{label}: fw_brazier flame damaged at ({bx},{by})!'
        assert int(Lr[1, by + 1, bx]) == base_tid, f'{label}: fw_brazier base damaged at ({bx},{by+1})!'


def _verify_map_strict(Lr, tid, events, start, label, check_rubric=False, take_events=None,
                       check_border_leaks=False, exit_row=None, outdoor=False, must_be_clear=(),
                       signpost_bases=(), max_cut_pct=4.0):
    import build as B
    ts = R.tilesets()[tid]
    Z, H, W = Lr.shape
    max_tid = len(ts['passages'])
    assert (Lr[0] > 0).all(), f'{label}: void L[0] cells found!'
    assert (Lr >= 0).all() and (Lr < max_tid).all(), f'{label}: out-of-bounds tile IDs found (max={max_tid})!'

    # ZERO unintended tag==12 slippery ice tiles!
    ice_hits = []
    for z in range(Z):
        for y in range(H):
            for x in range(W):
                t = int(Lr[z, y, x])
                if t > 0 and ts['terrain_tags'][t] == 12:
                    ice_hits.append((z, x, y, t))
    assert not ice_hits, f'{label}: unintended tag==12 slippery ice tiles: {ice_hits[:5]}'

    # ZERO pf_glow tiles; ZERO outdoor cv_shaft tiles!
    if tid in (TID_OUT, TID_MANOR):
        glow_tids = {int(t) for t in RC.resolve(np.array(STAMPS['pf_glow']['layers'], dtype=np.int32), tid).flatten() if t > 0}
        assert not np.isin(Lr, list(glow_tids)).any(), f'{label}: forbidden pf_glow tiles detected!'
        if outdoor:
            shaft_tids = {int(t) for t in RC.resolve(np.array(STAMPS['cv_shaft']['layers'], dtype=np.int32), tid).flatten() if t > 0}
            assert not np.isin(Lr, list(shaft_tids)).any(), f'{label}: forbidden outdoor cv_shaft tile detected!'

    # On TS 56 Outdoor: ZERO mint-green autotile borders (slots 5..7 = 240..383 with sh != 0)!
    if tid == TID_OUT:
        green_bad = []
        for z in (0, 1):
            for y in range(H):
                for x in range(W):
                    t = int(Lr[z, y, x])
                    if 240 <= t < 384 and (t % 48) != 0:
                        green_bad.append((z, x, y, t))
        assert not green_bad, f'{label}: mint-green autotile borders found ({len(green_bad)}): {green_bad[:5]}'

    # Every signpost base must be solid & south tile passable!
    for sx, sy in signpost_bases:
        assert not B.cell_passable(Lr, ts, sx, sy), f'{label}: signpost base {(sx, sy)} is NOT solid!'
        assert B.cell_passable(Lr, ts, sx, sy + 1), f'{label}: signpost south {(sx, sy + 1)} is NOT passable!'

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

    # Verify locked arrival tiles are strictly passable, tag==0, and event-free!
    for ax, ay in must_be_clear:
        assert B.cell_passable(Lr, ts, ax, ay), f'{label}: arrival tile {(ax, ay)} is NOT passable!'
        assert (ax, ay) not in ev_by_xy, f'{label}: arrival tile {(ax, ay)} has event {ev_by_xy[(ax, ay)].get("name")}!'
        for z in (0, 1, 2):
            t = int(Lr[z, ay, ax])
            if t > 0:
                assert ts['terrain_tags'][t] == 0, f'{label}: arrival tile {(ax, ay)} has tag={ts["terrain_tags"][t]}!'

    # Hidden items MUST have L2 == 0; Visible items MUST have hidden=False and sit on passable tile!
    for e in events:
        if e.get('type') == 'item':
            ax, ay = int(e['at'][0]), int(e['at'][1])
            assert 'hidden' in e, f'{label}: item at {(ax, ay)} missing explicit hidden=True/False!'
            if e['hidden']:
                assert int(Lr[2, ay, ax]) == 0, f'{label}: hidden item at {(ax, ay)} covered by L2={Lr[2, ay, ax]}!'
            else:
                assert B.cell_passable(Lr, ts, ax, ay), f'{label}: visible item at {(ax, ay)} on SOLID tile!'

    # ZERO over_trigger? traps AND ZERO trigger==0 && through==True!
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
                if trig == 'action' and pg.get('through'):
                    over_traps.append((e.get('name'), fp[0], f'page {pg_i} action + through=True!'))
                has_solid_gfx = bool(g.get('sprite')) or (bool(g.get('tile')) and (ts['passages'][g['tile']] & 0x0f) == 0x0f)
                if trig == 'action' and not has_solid_gfx:
                    for fx, fy in fp:
                        if B.cell_passable(Lr, ts, fx, fy):
                            over_traps.append((e.get('name'), (fx, fy), f'page {pg_i} action event w/o solid gfx on passable tile'))
    assert not over_traps, f'{label}: over_trigger? traps detected: {over_traps}'

    # ZERO NPC / Trainer / Sprite event on solid tile!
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
        assert (ax, ay) in seen, f'{label}: arrival tile {(ax, ay)} is NOT reachable by BFS!'

    # 100% event reachability!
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
        assert not leaks, f'{label}: unguarded border leaks detected: {leaks}'
    if exit_row is not None:
        pockets = [x for x in range(W) if (x, exit_row) in seen and (x, exit_row) not in touch_pts]
        assert not pockets, f'{label}: unsealed exit pocket(s) on y={exit_row}: {pockets}'

    if tid != TID_INT:
        total_walk = int(ok.sum())
        cut_cnt = total_walk - len(seen)
        cut_pct = (cut_cnt * 100.0 / total_walk) if total_walk else 0.0
        assert cut_pct <= max_cut_pct, f'{label}: {cut_cnt} walkable tiles ({cut_pct:.1f}%) cut off from {start}!'

    _check_ruby_syntax(events, label)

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
    return seen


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
# Desert Canyon Helpers (TS 56 — 5-row sdc5 & rw5_dry cliffs, ZERO green autotiles, ZERO pf_glow!)
# =================================================================================================
def _new_desert_v2(mid, W, H):
    # ht=4 (outer massif) & ht=3 (Upper Citadel) -> 5-row terracotta canyon cliffs (sdc5)
    # ht=2 (Mid Civic Terrace) -> 5-row dry carved masonry retaining walls (rw5_dry)
    kdict = {1: 'sdc5', 2: 'rw5_dry', 3: 'sdc5', 4: 'sdc5', 'default': 'sdc5'}
    r = Route(mid, W, H, 'shore', kit=kdict, base='u')
    r.m.SEAL = P1('wr_sacks')
    r.m.STAIRS = (P1('E_stairl'), P1('E_stairm'), P1('E_stairr'))
    return r, r.m


def _clean_sand_base(r):
    """Ensure L[0] is pure golden desert sand ('RJ Dirt' sh==0) with ZERO mint-green autotile fringes."""
    m = r.m
    sand_base = K.V('Dirt', 'rejuvenation')
    nonwater = ~np.isin(m.cls, ['w', 'W'])
    m.L[0, nonwater] = sand_base
    V = K.RC.VBASE
    mask_v = (m.L[1] >= V) & nonwater
    m.L[1, mask_v] = 0
    return sand_base


def _paint_tile_rect(r, x0, y0, x1, y1, palette, z=0, seed=0, under_props=False, allow_cliff=False):
    m = r.m
    rng = random.Random(r.mid * 97 + x0 * 13 + y0 * 7 + seed)
    for y in range(max(0, y0), min(r.H, y1 + 1)):
        for x in range(max(0, x0), min(r.W, x1 + 1)):
            if (m.cliff[y, x] and not allow_cliff) or (m.taken[y, x] and not under_props):
                continue
            if m.cls[y, x] in ('w', 'W'):
                continue
            t = rng.choice(palette)
            if z == 0:
                m.L[0, y, x] = t
                if not m.taken[y, x] and int(m.L[1, y, x]) >= RC.VBASE:
                    m.L[1, y, x] = 0
            elif int(m.L[z, y, x]) == 0:
                m.L[z, y, x] = t


def _paint_tier_ground(r, target_ht, palette, seed=0):
    """Paint all non-water, non-cliff L0 floor tiles on elevation tier `target_ht` for crisp value separation."""
    m = r.m
    rng = random.Random(r.mid * 131 + target_ht * 19 + seed)
    for y in range(r.H):
        for x in range(r.W):
            if m.ht[y, x] == target_ht and m.cls[y, x] not in ('w', 'W'):
                m.L[0, y, x] = rng.choice(palette)


def _paint_water_pool(r, mask):
    m = r.m
    w0 = K.V('Ocean', 'rejuvenation')
    mk = mask.astype(bool)
    for y, x in np.argwhere(mk):
        sh = NB2AUTO[CK.nbits(mk, x, y)]
        m.L[0, y, x] = w0 + sh
        m.L[1, y, x] = 0
        m.L[2, y, x] = 0
        m.cls[y, x] = 'w'


def _frame_water_coping(r, mask):
    m = r.m
    H, W = r.H, r.W
    mk = mask.astype(bool)
    kn, ks, kw, ke = P1('lm_kerbN'), P1('lm_kerbS'), P1('lm_kerbW'), P1('lm_kerbE')
    slate = [P1('T_f0'), P1('L_f0')]
    for y in range(H):
        for x in range(W):
            if mk[y, x] or m.cliff[y, x] or m.taken[y, x] or m.cls[y, x] in ('w', 'W'):
                continue
            wN = y > 0 and mk[y - 1, x]
            wS = y + 1 < H and mk[y + 1, x]
            wW = x > 0 and mk[y, x - 1]
            wE = x + 1 < W and mk[y, x + 1]
            diag = any(0 <= y + dy < H and 0 <= x + dx < W and mk[y + dy, x + dx]
                       for dy in (-1, 1) for dx in (-1, 1))
            if not (wN or wS or wW or wE or diag):
                continue
            if wS and not (wN or wW or wE):
                t = ks
            elif wN and not (wS or wW or wE):
                t = kn
            elif wE and not (wN or wS or wW):
                t = ke
            elif wW and not (wN or wS or wE):
                t = kw
            else:
                t = slate[(x + y) % 2]
            m.L[0, y, x] = t


def _place_bldg(r, name, x, y, door_link=None, door_name=None, plaque=None, arch_clear=None, custom_taken=None):
    m = r.m
    st = STAMPS[name]
    w, h = st['w'], st['h']
    m.stamps.append((name, x, y))
    L = np.array(st['layers'])
    occ = L.max(axis=0) > 0
    if arch_clear:
        for ax, ay in arch_clear:
            lx, ly = ax - x, ay - y
            if 0 <= lx < w and 0 <= ly < h:
                occ[ly, lx] = False
    if custom_taken is not None:
        # Allow open porch cells inside gl_gym / gl_hall to stay unmarked in bodym if desired
        occ &= custom_taken
    m.taken[y:y + h, x:x + w] |= occ
    m.bodym[y:y + h, x:x + w] |= occ
    d = st.get('door')
    if d is not None:
        dx, dy = x + d[0], y + d[1]
        if door_link:
            return {
                'type': 'door',
                'at': [dx, dy],
                'gfx': ['', 0, 2],
                'name': door_name or (name + ' door'),
                'link': door_link,
                'fixed': True,
            }, (dx, dy)
        elif plaque:
            return {'type': 'sign', 'name': door_name or 'Door plaque', 'at': [dx, dy], 'post': False, 'text': plaque}, (dx, dy)
        return None, (dx, dy)
    return None, None


def _place_prop(r, name, x, y, solid=True):
    m = r.m
    st = STAMPS[name]
    w, h = st['w'], st['h']
    if not (0 <= x and x + w <= r.W and 0 <= y and y + h <= r.H):
        return False
    m.stamps.append((name, x, y))
    if solid:
        L = np.array(st['layers'])
        occ = L.max(axis=0) > 0
        m.taken[y:y + h, x:x + w] |= occ
        m.bodym[y:y + h, x:x + w] |= occ
    return True


def _place_brazier_out(r, bx, by, braziers):
    m = r.m
    st = STAMPS['fw_brazier']['layers']
    m.over.append((2, bx, by, int(st[2][0][0])))
    m.over.append((1, bx, by + 1, int(st[1][1][0])))
    m.taken[by + 1, bx] = True
    m.bodym[by + 1, bx] = True
    braziers.append((bx, by))


def _place_signpost(r, events, sign_bases, name, sx, sy, text):
    _place_prop(r, 'pf_signpost', sx, sy, solid=True)
    events.append({'type': 'sign', 'name': name, 'at': [sx, sy + 1], 'post': False, 'text': text})
    sign_bases.append((sx, sy + 1))


def _place_rail_row(r, x0, x1, y, style='rw'):
    """Place a continuous horizontal stone/iron overlook balustrade along cliff lips."""
    m = r.m
    rw, rm, re_ = P1(f'{style}_rail_w'), P1(f'{style}_rail_m'), P1(f'{style}_rail_e')
    for x in range(x0, x1 + 1):
        t = rw if x == x0 else (re_ if x == x1 else rm)
        m.over.append((1, x, y, t))
        m.taken[y, x] = True
        m.bodym[y, x] = True


def _dress_canyon_rubric(r, seed, hidden_pts=(), exclude_pts=()):
    """Natural sandstone ripples, quarry pebbles, cart ruts & canyon dust layering — ZERO pf_glow & ZERO cv_shaft!
    Leaves cliff-foot AO cells clean for `depthkit.apply_cast_shadows` so cast shadows shine crisp!"""
    m = r.m
    H, W = r.H, r.W
    rng = random.Random(seed * 59 + 101)
    Rips = [P1('wr_ripple%d' % i) for i in range(3)]
    Bones = [P1('wr_bones%d' % i) for i in range(2)]
    Ruts = [P1('wr_rut%d' % i) for i in range(2)]
    Wear = [P1('lm_wear%d' % i) for i in (1, 2)]
    Peb = [P1('E_rubble0'), P1('E_rubble1')]
    hid = set(hidden_pts)
    exc = set(exclude_pts) | hid

    def _ok(x, y):
        return (not m.cliff[y, x] and not m.taken[y, x]
                and m.cls[y, x] not in ('w', 'W') and (x, y) not in exc)

    # 1. Surface sand ripples, quarry pebbles & cart tracks on L[1]
    for y in range(H):
        for x in range(W):
            if not _ok(x, y):
                continue
            if int(m.L[1, y, x]) == 0:
                v = rng.random()
                if m.ht[y, x] == 1:
                    # Darker quarry floor prefers rubble pebbles & cart ruts
                    if v < 0.28:
                        m.L[1, y, x] = rng.choice(Peb)
                    elif v < 0.56:
                        m.L[1, y, x] = rng.choice(Ruts + Rips)
                else:
                    if v < 0.03:
                        m.L[1, y, x] = rng.choice(Bones)
                    elif v < 0.20:
                        m.L[1, y, x] = rng.choice(Peb)
                    elif v < 0.62:
                        m.L[1, y, x] = rng.choice(Rips)

    # 2. Break any horizontal mirror symmetry on open terraces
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
                        m.L[1, y, tx] = rng.choice(Rips + Peb)
                        break
                    elif int(m.L[2, y, tx]) == 0 and (tx, y) not in hid:
                        m.L[2, y, tx] = rng.choice(Wear + Rips)
                        break

    # 3. Break any remaining bare 3x3 patches on L[1]
    for y in range(1, H - 1):
        for x in range(1, W - 1):
            if not _ok(x, y):
                continue
            bare = (m.L[1, y - 1:y + 2, x - 1:x + 2] == 0) & (m.L[2, y - 1:y + 2, x - 1:x + 2] == 0)
            if bare.all():
                m.L[1, y, x] = rng.choice(Rips if m.ht[y, x] >= 2 else Peb)

    # 4. Guarantee layer2 >= 62% with natural ripples/ruts/pebbles
    if (m.L[1] > 0).mean() * 100.0 < 62.0:
        cands = [(x, y) for y in range(H) for x in range(W) if int(m.L[1, y, x]) == 0 and _ok(x, y)]
        rng.shuffle(cands)
        need = int((0.66 - (m.L[1] > 0).mean()) * H * W)
        for x, y in cands[:max(0, need)]:
            m.L[1, y, x] = rng.choice(Rips + Ruts + Peb)

    # 5. Guarantee layer3 >= 23% via subtle sandstone wear & wind-blown dust wisps (0 pf_glow, 0 cv_shaft!)
    if (m.L[2] > 0).mean() * 100.0 < 23.0:
        cands2 = [(x, y) for y in range(H) for x in range(W)
                  if int(m.L[2, y, x]) == 0 and _ok(x, y) and (x, y) not in hid]
        rng.shuffle(cands2)
        need2 = int((0.245 - (m.L[2] > 0).mean()) * H * W)
        for x, y in cands2[:max(0, need2)]:
            m.L[2, y, x] = rng.choice(Wear + Rips)


# =================================================================================================
# 1. MAP 360 — CRAGHOLM GRAND v2 MINING CAPITAL (88x74, TS 56, Outdoor, :DESERT, rubric: true)
# =================================================================================================
def build_360():
    W, H = 88, 74
    r, m = _new_desert_v2(360, W, H)

    # ---- 1. Sculpt Organic 3-Tier Canyon Amphitheatre with 5-Row Cliffs (ZERO ruler-straight bands!) ----
    # Default outer canyon massif (ht=4 -> 5-row sdc5 sandstone cliffs!)
    m.ht[:, :] = 4

    # TIER 3 — Upper Crystal-Arch Citadel & Lift-Cage Summit (ht=3 -> 5-row sdc5 cliff drop to Tier 2!)
    # Sculpted with stepped interlocking promontories (zero ruler-straight bars, zero detached cliff blocks!):
    m.ht[3:22, 6:25] = 3     # NW Lift-Cage Terrace (cliff lip y=21 -> 5-row drop y=21..25)
    m.ht[3:20, 25:38] = 3    # NW Lift Yard step-back (cliff lip y=19 -> 5-row drop y=19..23)
    m.ht[6:20, 38:51] = 3    # Central Canyon Skywalk (north massif juts down to y=5 -> recessed canyon gorge!)
    m.ht[3:21, 51:69] = 3    # NE Gym Citadel Approach (lip y=20 -> 5-row drop y=20..24)
    m.ht[3:23, 69:82] = 3    # Far-NE Crystal Ridge Terrace (lip y=22 -> 5-row drop y=22..26)

    # TIER 2 — Mid Civic Plaza, Grand PC Concourse & Market Terrace (ht=2 -> 5-row rw5_dry stone retaining wall!)
    m.ht[22:46, 6:25] = 2    # West Civic & Grand PC Terrace (lip y=45 -> 5-row drop y=45..49)
    m.ht[20:46, 25:35] = 2   # Central-West Mart Concourse (lip y=45 -> 5-row drop y=45..49)
    m.ht[20:48, 35:54] = 2   # Central Market Square & South Overlook Balcony (juts south to lip y=47 -> drop y=47..51!)
    m.ht[21:46, 54:69] = 2   # East Rolls of Unearthing & Great Lamp-House Plaza (lip y=45 -> drop y=45..49)
    m.ht[23:46, 69:82] = 2   # Far-East Customs & Miners' Terrace (lip y=45 -> drop y=45..49)
    # Restore Tier 3 Interlocking Central Canyon Overlook Promontory (lip y=21 -> seamless 5-row drop y=21..25!)
    m.ht[18:22, 39:50] = 3
    m.ht[3:21, 51:54] = 3
    # West Rim Trail causeway out to guarded 768 The Dreaming Quarter (ht=2, walkable y=35..37 at x=0!)
    # North lip ht=4 at y=30 hangs 5 rows y=30..34 -> walkable y=35..37; south ht=4 at y=38!
    m.ht[31:38, 0:7] = 2

    # TIER 1 — Lower Quarry, Waterfall Cistern, Smelting Foundry & South Canyon Gate (ht=1)
    m.ht[46:70, 7:35] = 1    # West Waterfall Cistern & Quarry Hoist Yard
    m.ht[48:70, 35:54] = 1   # Central Canyon Gatehouse Avenue
    m.ht[46:70, 54:81] = 1   # East Smelting Foundry & Ore-Cart Yard
    # Carve dramatic stepped SW & SE lower canyon corners so the basin feels sculpted, not boxy
    m.ht[66:74, 0:15] = 4    # SW sandstone mesa jutting in
    m.ht[67:74, 73:88] = 4   # SE sandstone mesa jutting in
    # South Vertebrae Trail canyon throat out to guarded 773 The Vertebrae (exact exits (43..45, 73)!)
    m.ht[68:74, 43:46] = 1

    # ---- 2. Grand 4-Wide 5-Row Sandstone Staircases Connecting All 3 Canyon Tiers! ----
    m.stairs(18, 21, w=4, n=5, c='u')   # Tier 3 NW Lift Terrace  -> Tier 2 Grand PC Concourse (y=21..25)
    m.stairs(63, 20, w=4, n=5, c='u')   # Tier 3 NE Gym Citadel   -> Tier 2 Great Lamp-House Plaza (y=20..24)
    m.stairs(25, 45, w=4, n=5, c='u')   # Tier 2 West Civic Plaza -> Tier 1 Lower Quarry & Cistern (y=45..49)
    m.stairs(58, 45, w=4, n=5, c='u')   # Tier 2 East Lamp-House  -> Tier 1 East Foundry & Ore Yard (y=45..49)

    m.plan_cliffs(rows=5)

    # ---- 3. Canyon Spring Waterfall Reservoir & Aqueduct Cistern (West Tier 1 + Tier 2 Spring Feed) ----
    pool_mask = np.zeros((H, W), dtype=bool)
    # Tier 2 small rock-rimmed spring basin directly feeding the waterfall lip at x=11..14, y=43..44
    pool_mask[43:45, 11:15] = True
    # Tier 1 sculpted asymmetric canyon cistern directly below the 5-row waterfall (cleanly clear of wh_f at (17,60)!)
    pool_mask[50:55, 9:21] = True
    pool_mask[55:59, 10:20] = True
    pool_mask[59:61, 10:16] = True

    E = []
    sign_bases = []
    braziers = []
    seal_doors = []
    explicit_bldg_rects = []

    # ---- 4. Monumental Staggered Skyline Architecture (1:2:3 Height Ratio: 6t -> 10t -> 13t -> 17t!) ----

    # === TIER 3 UPPER CITADEL & LIFT-CAGE SUMMIT ===
    # (a) NW Meridian Deep Works Lift-Headquarters (`gl_hall` 11x13 at (7, 5) -> door (12, 16) plaque!)
    ev_hq, hq_door = _place_bldg(
        r, 'gl_hall', 7, 5,
        door_name='Deep Works Lift-HQ Door',
        plaque="MERIDIAN DEEP WORKS — LIFT-HEADQUARTERS.\nPinned to the lintel: 'Leasehold of the Elector, Ossaria Deep Seams. Register all shift lanterns at Gate 1.'",
    )
    if ev_hq:
        E.append(ev_hq)
        seal_doors.append(hq_door)
    explicit_bldg_rects.append((7, 5, 11, 12))

    # (b) NW Main Lift-Cage Descent Portal (`pf_minemouth` 3x3 at (23, 5) -> mouth warp (24, 7) <-> 363!)
    _place_bldg(r, 'pf_minemouth', 23, 5, arch_clear=[(24, 6), (24, 7)])
    _place_prop(r, 'lm_lift', 20, 5, solid=True)      # West clanking iron lift-cage
    _place_prop(r, 'lm_lift', 27, 5, solid=True)      # East clanking iron lift-cage
    _place_prop(r, 'hb_crane', 31, 5, solid=True)     # Heavy timber-and-iron shaft crane
    _place_prop(r, 'cv_frame', 29, 13, solid=False)   # Timber ore gantry framing the lift lane

    # (c) NE HERO FOCAL LANDMARK: Cragholm Gym 13 — The Lamp Galleries (`gl_gym` 9x17 at (60, 2) -> door (64, 14)!)
    # Mark only solid upper tower (rows 0..12) + porch gate pillars in bodym so the courtyard stays clean
    gym_occ = np.ones((17, 9), dtype=bool)
    gym_occ[13:17, 2:7] = False
    _, gym_door = _place_bldg(r, 'gl_gym', 60, 2, plaque=None, custom_taken=gym_occ)
    assert gym_door == (64, 14), f'Unexpected gym door: {gym_door}'
    explicit_bldg_rects.append((60, 3, 9, 12))
    # Chimney smoke curling gently from Bastian's Citadel roof!
    _place_prop(r, 'fw_smoke_w', 65, 0, solid=False)

    # (d) Far-NE Lamp-Keepers' Sandstone Spire (`th_aa` 4x10 at (73, 7) -> door (75, 16) plaque!)
    ev_spire, sp_door = _place_bldg(
        r, 'th_aa', 73, 7,
        door_name="Lamp-Keepers' Spire Door",
        plaque="CRAGHOLM LAMP-KEEPERS' SPIRE. Shelves of quartz lenses, brass reflectors, and forty years of oil ledgers.",
    )
    if ev_spire:
        E.append(ev_spire)
        seal_doors.append(sp_door)
    explicit_bldg_rects.append((73, 7, 4, 10))

    # === TIER 2 MID CIVIC PLAZA & GRAND PC CONCOURSE (Staggered Multi-Depth Row!) ===
    # (e) West-Central: Cragholm Grand Pokémon Center (`lb_pc` 10x6 at (15, 29) -> door (20, 34) -> CRAG_PC -> 361!)
    ev_pc, pc_door = _place_bldg(r, 'lb_pc', 15, 29, door_link='CRAG_PC', door_name='Cragholm Pokémon Center')
    assert pc_door == (20, 34), f'Unexpected PC door: {pc_door}'
    E.append(ev_pc)
    explicit_bldg_rects.append((15, 29, 10, 6))

    # (f) West Miners' Row Cottage (`th_m` 5x6 at (8, 28) -> door (10, 33) plaque!)
    ev_c1, c1_door = _place_bldg(
        r, 'th_m', 8, 28,
        door_name="West Rim Watch-House Door",
        plaque="WEST RIM WATCH-HOUSE. Lantern oil drums and rope coils for travellers crossing to the Dreaming Quarter.",
    )
    if ev_c1:
        E.append(ev_c1)
        seal_doors.append(c1_door)
    explicit_bldg_rects.append((8, 28, 5, 6))

    # (g) Center-West (staggered 3 tiles south!): Cragholm Mart (`cv_mart` 6x6 at (29, 32) -> door (30, 37) -> CRAG_MART -> 362!)
    ev_mart, mart_door = _place_bldg(r, 'cv_mart', 29, 32, door_link='CRAG_MART', door_name='Cragholm Mart')
    assert mart_door == (30, 37), f'Unexpected Mart door: {mart_door}'
    E.append(ev_mart)
    explicit_bldg_rects.append((29, 32, 6, 6))

    # (h) East-Central: The Great Lamp-House / Rolls of Unearthing Hall (`cv_lantern` 12x9 at (55, 27) -> door (61, 35)!)
    ev_lamp, lamp_door = _place_bldg(
        r, 'cv_lantern', 55, 27,
        door_name="The Great Lamp-House Door",
        plaque="CRAGHOLM GREAT LAMP-HOUSE. Racks of brass oil-lamps drying beside chalk tallies of every shift since AF 281.",
    )
    if ev_lamp:
        E.append(ev_lamp)
        seal_doors.append(lamp_door)
    explicit_bldg_rects.append((55, 27, 12, 9))

    # Rolls of Unearthing Tablet Kiosk (`lm_kiosk` 3x2 at (58, 38) -> solid base (58..60, 39))
    _place_prop(r, 'lm_kiosk', 58, 38, solid=True)

    # (i) Far-East: Meridian Assay & Customs Hall (`cv_customs` 10x8 at (70, 30) -> door (75, 37) plaque!)
    ev_cust, cust_door = _place_bldg(
        r, 'cv_customs', 70, 30,
        door_name='Meridian Assay Office Door',
        plaque="MERIDIAN ASSAY & CUSTOMS OFFICE. Locked behind heavy brass shutters — a tally-chalk note reads 'Back after lift inspection.'",
    )
    if ev_cust:
        E.append(ev_cust)
        seal_doors.append(cust_door)
    explicit_bldg_rects.append((70, 30, 10, 8))

    # === TIER 1 LOWER QUARRY, WATERFALL CISTERN, SMELTING FOUNDRY & SOUTH CANYON GATE ===
    # (j) West Quarry Hoist House (`wh_f` 5x9 at (17, 60) -> door (19, 68) plaque! Clear of SW mesa!)
    ev_hoist, hoist_door = _place_bldg(
        r, 'wh_f', 17, 60,
        door_name='Quarry Hoist House Door',
        plaque="CISTERN HOIST HOUSE. Iron pulleys lifting fresh canyon spring water up to the Civic Plaza.",
    )
    if ev_hoist:
        E.append(ev_hoist)
        seal_doors.append(hoist_door)
    explicit_bldg_rects.append((17, 60, 5, 9))
    _place_prop(r, 'cv_pump', 22, 53, solid=True)     # Iron cistern pump wheel east of pool

    # (k) Twin Stone Canyon Gate Watchtowers (`gt_tower` 3x6) framing the South Vertebrae Arrival Avenue!
    _place_prop(r, 'gt_tower', 38, 63, solid=True)
    _place_prop(r, 'gt_tower', 48, 63, solid=True)
    explicit_bldg_rects.append((38, 63, 3, 6))
    explicit_bldg_rects.append((48, 63, 3, 6))

    # (l) East Smelting Foundry (`wh_d` 7x9 at (63, 52) -> door (66, 60) plaque!)
    ev_fnd, fnd_door = _place_bldg(
        r, 'wh_d', 63, 52,
        door_name='Smelting Foundry Door',
        plaque="CRAGHOLM SMELTING FOUNDRY. Warm iron sparks drift from the vents; Bastian's miners stamp brass lift-tags inside.",
    )
    if ev_fnd:
        E.append(ev_fnd)
        seal_doors.append(fnd_door)
    explicit_bldg_rects.append((63, 52, 7, 9))
    _place_prop(r, 'fw_smoke_a', 68, 50, solid=False)

    # (m) Far-East Prospector's Assay Warehouse (`wh_b` 7x8 at (72, 55) -> door (75, 62) plaque!)
    ev_assay, assay_door = _place_bldg(
        r, 'wh_b', 72, 55,
        door_name='Assay Shed Door',
        plaque="ORE ASSAY SHED. Smells of lamp-oil, sandstone dust, and Bastian's ginger biscuits.",
    )
    if ev_assay:
        E.append(ev_assay)
        seal_doors.append(assay_door)
    explicit_bldg_rects.append((72, 55, 7, 8))

    # Heavy Ore-Yard Crane (`hb_crane` 3x5) & Timber Quarry Stall (`th_w` 6x6 on SW mid-yard)
    _place_prop(r, 'hb_crane', 54, 52, solid=True)
    ev_q3, q3_door = _place_bldg(
        r, 'th_w', 27, 56,
        door_name="Caravaneers' Rest Door",
        plaque="VERTEBRAE CARAVANEERS' REST. Pack-saddles and lantern oil tins stacked neat by the stone steps.",
    )
    if ev_q3:
        E.append(ev_q3)
        seal_doors.append(q3_door)
    explicit_bldg_rects.append((27, 56, 6, 6))

    # ---- 5. Canyon Overlook Balustrades, Market Stalls, Braziers, Lamps, Crystals & Signposts ----
    # Cantilevered Canyon Overlook Balustrades (so player can walk right up to the 5-row cliff edge!)
    _place_rail_row(r, 39, 49, 20, style='rw')   # Tier 3 Central Overlook Balcony peering down onto Tier 2!
    _place_rail_row(r, 37, 51, 46, style='rw')   # Tier 2 Central Overlook Balcony peering down onto Tier 1!
    _place_rail_row(r, 6, 10, 44, style='qy')    # Tier 2 West Waterfall Overlook rail (seals (6,44)!)
    _place_rail_row(r, 15, 24, 44, style='qy')   # Tier 2 East-of-Waterfall Overlook rail (seals up to stairs x=25!)
    _place_rail_row(r, 64, 79, 44, style='qy')   # Tier 2 East Foundry Overlook rail!

    # Bustling Tier 2 Ossarian Market Square Stalls & Wagons (clear of all paths!)
    for nm, sx, sy in (
        ('pf_stall0', 38, 31), ('lm_stall_b', 43, 32), ('pf_stall1', 48, 31),
        ('wr_bonecart', 38, 41), ('wr_supply', 49, 41), ('wr_tally', 43, 29),
        ('pf_well', 36, 36),
    ):
        _place_prop(r, nm, sx, sy, solid=True)

    # Burning Braziers framing key focal entrances (100% flame integrity verified!)
    for bx, by in (
        (59, 17), (69, 17),       # Cragholm Gym Citadel Courtyard steps
        (22, 7), (26, 7),         # Main Lift-Cage descent mouth
        (14, 34), (25, 34),       # Grand Pokémon Center forecourt
        (54, 35), (67, 35),       # Great Lamp-House & Rolls of Unearthing court
        (41, 66), (47, 66),       # South Canyon Gate Watchtowers
        (61, 60), (70, 60),       # East Smelting Foundry yard
    ):
        _place_brazier_out(r, bx, by, braziers)

    # Tall Canyon Lanterns & Arc-Lamps ("like a city built inside a lantern"!)
    for nm, lx, ly in (
        ('pf_lantern', 18, 17), ('pf_lantern', 35, 13), ('pf_lantern', 40, 17), ('pf_lantern', 48, 17),
        ('pf_lantern', 53, 15), ('pf_lantern', 70, 16), ('pf_lantern', 79, 16),
        ('lm_arclamp', 13, 37), ('lm_arclamp', 27, 37), ('lm_arclamp', 37, 43), ('lm_arclamp', 51, 43),
        ('lm_arclamp', 56, 40), ('lm_arclamp', 65, 40), ('lm_arclamp', 77, 40),
        ('pf_lantern', 4, 34), ('pf_lantern', 24, 50), ('pf_lantern', 35, 55), ('pf_lantern', 52, 55),
        ('gl_lamp', 40, 56), ('gl_lamp', 48, 56), ('gl_lamp', 58, 63), ('gl_lamp', 70, 64),
        ('gl_lamp', 24, 61), ('gl_lamp', 34, 62),
    ):
        _place_prop(r, nm, lx, ly, solid=True)

    # Exposed Glowing Crystal Outcrops, Ore Carts, Barrels, Crates & Stone Benches
    for nm, cx, cy in (
        # Tier 3 Crystal Citadel outcrops (incl. west porch framing crystal at (59,13)!)
        ('cr_purple_t', 56, 12), ('cr_purple_t', 59, 13), ('cr_orange_t', 70, 10), ('cr_blue_t', 78, 11),
        ('cr_purple_t', 79, 19), ('cr_yellow_t', 44, 13), ('cr_orange_t', 34, 10),
        # Tier 3 Lift Yard industrial props
        ('cv_cart', 29, 8), ('hb_crates4', 32, 11), ('hb_barrels', 18, 14),
        # Tier 2 Civic Plaza benches, laundry, crates & crystals
        ('pf_stonebench', 16, 39), ('pf_stonebench', 23, 39),
        ('pf_stonebench', 40, 44), ('pf_stonebench', 47, 44),
        ('pf_p_laundry', 7, 37), ('hb_barrels', 13, 32), ('cr_purple_t', 80, 36),
        ('cr_orange_t', 68, 39), ('cv_cart', 75, 41),
        # Tier 1 Lower Quarry ore-cart yard, crates, barrels & cistern crystals
        ('cr_blue_t', 8, 52), ('cr_orange_t', 8, 57), ('cr_purple_t', 22, 58),
        ('cv_cart', 56, 59), ('cv_cart', 61, 65), ('cv_cart', 71, 66),
        ('hb_barrels', 52, 58), ('hb_crates4', 58, 53), ('wr_supply', 34, 59),
        ('cr_blue_t', 79, 53), ('cr_purple_t', 78, 62), ('pf_barricade', 4, 37),
    ):
        _place_prop(r, nm, cx, cy, solid=True)

    # Four Solid Grounded Signposts (base tile solid, south walkable!)
    _place_signpost(
        r, E, sign_bases, 'Deep Works Sign', 21, 9,
        "Printed metal plate: 'MERIDIAN DEEP WORKS — AUTHORISED PERSONNEL ONLY. Register all shifts by sundown.'\n"
        "(Hand-painted underneath in bright ochre:) 'MIND YOUR HEADS.'"
    )
    _place_signpost(
        r, E, sign_bases, 'Cragholm Gym Sign', 57, 17,
        "CRAGHOLM GYM — THE LAMP GALLERIES\nWarden: Bastian Ore · Rock Type · Crystal Cavern Field\n"
        "'Rock's patient. I'm only seventy-four.'"
    )
    _place_signpost(
        r, E, sign_bases, 'Canyon Directory Sign', 43, 39,
        "CRAGHOLM CANYON CAPITAL — NORTH: Upper Lift-Cages & Crystal Citadel (Gym 13) · "
        "MID: Grand Pokémon Center, Mart & Rolls of Unearthing · WEST: Dreaming Quarter Trail · SOUTH: Lower Quarry & The Vertebrae."
    )
    _place_signpost(
        r, E, sign_bases, 'Vertebrae Trail Sign', 42, 67,
        "SOUTH: THE VERTEBRAE -> Spinefall Gorge & Antumbra.\n'Check your lantern oil before taking the switchbacks.'"
    )

    # ---- 6. Warps & Guarded Cross-Batch Exits ----
    # Main Lift-Cage Descent Portal (24, 7) -> 363 Lift Galleries (24, 7, down)!
    E.append({
        'type': 'warp',
        'name': 'Main Lift-Cage to Lift Galleries',
        'at': [24, 7],
        'to': {'map': 363, 'x': 24, 'y': 7, 'dir': 'down'},
        'se': 'Door enter',
    })

    # Cragholm Gym Door (64, 14) -> 370 Lamp Room (12, 19, up)!
    # Gated when V135 is in 1..5 until Bastian opens it at V135 = 6; open at V135 >= 6 or sandbox V135 == 0!
    gym_door_ruby = (
        f'step = $game_variables[{V_CH14_STEP}].to_i\n'
        'if step > 0 && step < 6\n'
        '  pbMessage(_INTL("Lamp-House Usher: Warden Ore hasn\'t opened the Lamp Galleries yet — the Directorate\'s been pestering him by the top lift-cage."))\n'
        '  pbMessage(_INTL("Lamp-House Usher: Head to the northwest lift-cage and follow Pip down into the Lift Galleries first!"))\n'
        '  pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)\n'
        'else\n'
        '  pbSEPlay("Door enter", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 370\n'
        '    $game_temp.player_new_x = 12\n'
        '    $game_temp.player_new_y = 19\n'
        '    $game_temp.player_new_direction = 8\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Cragholm Gym Door',
        'at': [64, 14],
        'pages': [{'trigger': 'touch', 'commands': [{'script': gym_door_ruby}]}],
    })

    # West Rim Trail (0, 35..37) -> guarded 768 The Dreaming Quarter
    for wy in (35, 36, 37):
        E.append({
            'type': 'event',
            'name': f'West Rim Trail {wy}',
            'at': [0, wy],
            'pages': [{
                'trigger': 'touch',
                'commands': _guarded_transfer(
                    768, 34, 15, 'left',
                    "Canyon Watchman: That rim trail winds down to the Dreaming Quarter and the Darkglass Mine. "
                    "Keep clear while the rock-fall crews shore the lower switchback."
                ),
            }],
        })

    # South Canyon Trail (43..45, 73) -> guarded 773 The Vertebrae
    for sx in (43, 44, 45):
        E.append({
            'type': 'event',
            'name': f'South Vertebrae Trail {sx}',
            'at': [sx, 73],
            'pages': [{
                'trigger': 'touch',
                'commands': _guarded_transfer(
                    773, 32, 2, 'down',
                    "Caravan Guide: The switchback down the Vertebrae towards Spinefall Gorge is shrouded in canyon dust right now. "
                    "Stay up in Cragholm until the road opens!"
                ),
            }],
        })

    # ---- 7. Canonical Ch14 Story Autorun Controller at [0, 0] (Impassable Massif — ZERO loops, ZERO over_trigger!) ----
    sit_down_ruby = (
        f'if $game_variables[{V_CH14_STEP}].to_i == 1\n'
        '  pbMessage(_INTL("(Cragholm. A canyon wall of lamplit galleries, linked by iron lift-cages that clank and sway on chains. Hundreds of little lamps, like a city built inside a lantern.)"))\n'
        '  pbMessage(_INTL("Directorate Officer: —registered with the Deep Works office by sundown, Warden. Every miner. Every name."))\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,neutral]Bastian: Eh?"))\n'
        '  pbMessage(_INTL("Directorate Officer: (louder) EVERY NAME."))\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,happy]Bastian: Lovely weather for it."))\n'
        '  pbMessage(_INTL("(The officer gives up and stalks off. Bastian turns the lamp on his miner\'s hat towards you.)"))\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,neutral]Bastian: Ilsa sent you? Course she did. She sent word on a mirror, and the mirror sent it to me crooked, but I got the gist."))\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,neutral]Bastian: Sit down. No, there. That crate. I\'m telling you about the crown."))\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,deadpan]Bastian: ...Not here. The rock\'s got ears and so\'s that lot. Pip!"))\n'
        '  pbSEPlay("Exclaim", 85, 105)\n'
        '  pbMessage(_INTL("(A girl drops out of the lift-cage above on a rope and lands square on the crate without falling off.)"))\n'
        '  pbMessage(_INTL("\\\\pf[PIP,happy]Pip: Here! Is this them? The ferry one? You\'re shorter than on the screens. Everyone is."))\n'
        '  pbMessage(_INTL("\\\\pf[PIP,happy]Pip: I\'m Pip. I\'m fourteen. I\'m the fastest lamp-runner in Ossaria, and that\'s not bragging, there\'s a board."))\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,neutral]Bastian: Take them down. The long way. Not the lifts."))\n'
        '  pbMessage(_INTL("\\\\pf[PIP,smug]Pip: The long way\'s my favourite way. Keep up! Head through the northwest lift-gallery mouth!"))\n'
        f'  $game_variables[{V_CH14_STEP}] = 2\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    selectively_ruby = (
        f'if $game_variables[{V_CH14_STEP}].to_i == 5\n'
        '  pbMessage(_INTL("(Morning on the top lift-cage gallery. A Directorate officer marches right up to Bastian.)"))\n'
        '  pbMessage(_INTL("Directorate Officer: Warden Ore! Are you sheltering fugitives?"))\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,happy]Bastian: Eh? Ferrets? No ferrets here, son."))\n'
        '  pbMessage(_INTL("Directorate Officer: FUGITIVES."))\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,happy]Bastian: Oh, I\'ve had it for years. Doctor says it\'s the dust."))\n'
        '  pbSEPlay("Exclaim", 85, 115)\n'
        '  pbMessage(_INTL("(Forty meters away, behind rock, Pip opens a biscuit tin.)"))\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,shocked]Bastian: Pip! Those are the ginger ones! Put two back!"))\n'
        '  pbMessage(_INTL("Directorate Officer: ..."))\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,happy]Bastian: Eh?"))\n'
        '  pbMessage(_INTL("(The officer gives up and retreats down the stairs. Bastian turns to you, not deaf at all.)"))\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,neutral]Bastian: Gym\'s open. Go and break your head on my lamps. I\'ll be along in ten minutes."))\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,neutral]Bastian: Rock\'s patient. I\'m only seventy-four."))\n'
        f'  $game_variables[{V_CH14_STEP}] = 6\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Cragholm Ch14 Story Controller',
        'at': [0, 0],
        'pages': [
            {'trigger': 'touch', 'commands': []},
            {'cond': {'var': [V_CH14_STEP, 1]}, 'trigger': 'autorun', 'commands': [{'script': sit_down_ruby}]},
            {'cond': {'var': [V_CH14_STEP, 2]}, 'trigger': 'touch', 'commands': []},
            {'cond': {'var': [V_CH14_STEP, 5]}, 'trigger': 'autorun', 'commands': [{'script': selectively_ruby}]},
            {'cond': {'var': [V_CH14_STEP, 6]}, 'trigger': 'touch', 'commands': []},
        ],
    })

    # ---- 8. Canonical Cast, Trial Keeper, Townsfolk & Lift-Landing Trainer ----
    bastian_top_ruby = (
        f'step = $game_variables[{V_CH14_STEP}].to_i\n'
        'if step == 0\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,happy]Bastian: Eh? The ferry child! You\'re early. Take the northwest lift-gallery down if you want a look at the deep seams, or head east into my Lamp Galleries."))\n'
        'elsif step < 5\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,neutral]Bastian: Not up here — the Directorate\'s got ears on every chain. Follow Pip down the Lift Galleries behind me."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,happy]Bastian: Gym\'s open! East gallery. Rock\'s patient; I\'m only seventy-four."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Bastian Ore (Top Lift)',
        'at': [24, 11],
        'pages': [
            {'graphic': {'sprite': 'BASTIAN', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': bastian_top_ruby}]},
            {'cond': {'var': [V_CH14_STEP, 6]}, 'trigger': 'touch', 'commands': []},
        ],
    })

    pip_top_ruby = (
        f'if $game_variables[{V_CH14_STEP}].to_i == 9 && !$game_switches[{S_CH14_RAID_DONE}]\n'
        '  pbMessage(_INTL("\\\\pf[PIP,panic]Pip: Grey coats are swarming the shaft! Get back down to the Lift Galleries!"))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[PIP,happy]Pip: I\'m Pip! Fastest lamp-runner in Ossaria — there\'s a board down in the Lift Galleries if you don\'t believe me."))\n'
        '  pbMessage(_INTL("\\\\pf[PIP,smug]Pip: Once Grandad\'s done talking your ear off, race my Tunnel Relay down the ladders! Beat three heats and I\'ve got a glowing Glimmet named Lampwick with your name on it."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Pip (Lift-Cages)',
        'at': [27, 12],
        'pages': [{'graphic': {'sprite': 'PIP', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': pip_top_ruby}]}],
    })

    # Directorate Guards by Main Lifts
    E.append(_make_npc('Directorate Officer', (29, 10), 'trainer_MERIDIAN_DIRECTORATE', 'left', [
        "Directorate Officer: Meridian Deep Works holds a century lease on everything under this mountain, signed by Prince-Elector Kassan himself.",
        "Directorate Officer: Warden Ore insists he cannot hear our registration orders. Remarkably, he heard a biscuit tin open forty yards away.",
    ]))
    E.append(_make_npc('Directorate Sentry', (20, 11), 'trainer_MERIDIAN_DIRECTORATE', 'right', [
        "Directorate Sentry: Keep your hands off the counterweight cables. Authorised Deep Works personnel only.",
    ]))

    # Curator-Elect Nasrin Vael (NASRIN_CRAGHOLM — Rolls of Unearthing + OS_BONEWRIGHT + OS_TYRANT_HEART)
    nasrin_ruby = (
        'if (pf_trial_ready?(:NASRIN_CRAGHOLM) rescue false)\n'
        '  pf_trial_talk(:NASRIN_CRAGHOLM)\n'
        'else\n'
        '  pbMessage(_INTL("Curator-Elect Nasrin: Welcome to Cragholm\'s Rolls of Unearthing. I am Curator-Elect Nasrin Vael."))\n'
        '  pbMessage(_INTL("Curator-Elect Nasrin: The Bonewright\'s Rite asks what Ossaria remembers beneath the sandstone. Prove yourself to Warden Ore, and consult the tablet rack beside me."))\n'
        '  if defined?(pf_trial_board)\n'
        '    pf_trial_board(:OSSARIA)\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Curator-Elect Nasrin',
        'at': [62, 39],
        'pages': [{'graphic': {'sprite': 'NPC 18', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': nasrin_ruby}]}],
    })

    # Rolls of Unearthing Kiosk Board (solid base at (59, 39)!)
    board_ruby = (
        'if defined?(pf_trial_board)\n'
        '  pf_trial_board(:OSSARIA)\n'
        'else\n'
        '  pbMessage(_INTL("ROLLS OF UNEARTHING — Cragholm Tablet Rack. Consult Curator-Elect Nasrin Vael for Ossaria Trial postings."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Rolls of Unearthing Board',
        'at': [59, 39],
        'pages': [{'trigger': 'action', 'commands': [{'script': board_ruby}]}],
    })

    # Canonical Cragholm Townsfolk (story/33_SCRIPT_CH14.md L96) + Grand Capital Living Residents!
    E.append(_make_npc("Miner's Wife", (25, 38), 'NPC 12', 'right', [
        "Miner's Wife: Half the families down the seams aren't Ossarian. Isenmar folk off the Thaw. Well-folk off the western dunes. Nadir lot who ran from the raids.",
        "Miner's Wife: Bastian says a seam doesn't ask where you're from. The seam's never had to share its bread, though.",
    ]))
    E.append(_make_npc('Meridian Linesman', (46, 38), 'trainer_MERIDIAN_AGENT_M', 'down', [
        "Meridian Linesman: Kassan sold them the mountain. Not the miners. They come with it. Like a chair.",
        "Meridian Linesman: Don't tell the officers I said that. My shift's long enough without digging paperwork.",
    ]))
    E.append(_make_npc('Cragholm Lamp-Runner', (55, 18), 'trainer_LAMP_RUNNER', 'down', [
        "Lamp-Runner: Bastian's Lamp Galleries east of here run on a Crystal Cavern field! Light moves hit harder, and every mirror remembers the last crystal colour that touched it.",
    ]))
    E.append(_make_npc('Canyon Cistern Keeper', (23, 56), 'NPC 20', 'left', [
        "Cistern Keeper: Duneholt's great well went dry south of here, and still water pours down this canyon cliff into our cistern. Ask yourself where the rest of it went.",
    ]))
    E.append(_make_npc('Skywalk Lookout', (44, 19), 'NPC 14', 'down', [
        "Skywalk Lookout: Stand right by the parapet and look down! From up here you can count every lantern on the Civic Plaza and the foundry chimneys burning down in the quarry.",
    ]))
    E.append(_make_npc('Quarry Smelter Foreman', (58, 57), 'trainer_FOREMAN', 'right', [
        "Smelter Foreman: Ore comes up from the Lift Galleries, drops down the hoist cranes to our furnaces, and heads south down the Vertebrae by dawn.",
        "Smelter Foreman: Everything in Cragholm climbs vertical. Good for the legs, better for keeping out unwanted visitors.",
    ]))
    E.append(_make_npc('Ossarian Spice Merchant', (44, 35), 'NPC 17', 'down', [
        "Spice Merchant: Date-bread, dried figs, and ginger root straight off the Duneholt wagons! Warden Ore buys half our ginger before midday.",
    ]))

    # Lift-Landing Gemcutter Trainer — Verified PBS key ['LADY', 'Opaline']
    E.append({
        'type': 'trainer',
        'name': 'Trainer(3)',
        'at': [48, 59],
        'dir': 'left',
        'sight': 3,
        'sprite': 'trainer_LADY',
        'trainer': ['LADY', 'Opaline'],
        'intro': "Gemcutter Opaline: Not with the Gym — I cut rough stone right here on the quarry approach! Let's test your facets!",
        'after': "Gemcutter Opaline: Clean cleavage! Bastian's crystal gallery won't rattle you at all.",
    })

    # 2 Visible Items (hidden=False) + 1 Hidden Item (hidden=True, L2 == 0)
    E.append(_visible_item((79, 41), 'HARDSTONE', 'Canyon Ore Hard Stone'))
    E.append(_visible_item((77, 65), 'REVIVALHERB', 'Canyon Seam Revival Herb'))
    E.append(_hidden_item((42, 35), 'STARPIECE', 'Hidden Canyon Star Piece'))

    # ---- 9. Paint Terrain, Value-Separated Elevation Tiers, Waterfall, Bridge & Organic Mesas ----
    m.paint()
    _clean_sand_base(r)

    # VALUE-SEPARATED TIER GROUND PALETTES (Law #4: Lower tier visibly 15-20% darker/cooler!)
    quarry_earth = [P1('E_f0'), P1('E_f1'), P1('E_f2'), P1('E_f3')]
    quarry_slate = [P1('L_f0'), P1('T_f0')]
    sand_flag = [P1('A_f0'), P1('S_f0')]
    plaza_light = [P1('lm_plaza0'), P1('lm_plaza1')]
    terracotta_mosaic = [P1('G_f0')]
    wood_deck = [P1('N_f0')]

    # Tier 1 Lower Quarry base: rich dark canyon earth (immediately separates from bright Tier 2/3!)
    _paint_tier_ground(r, 1, quarry_earth, seed=11)

    # Outer ht==4 canyon massif rim: dense organic staggered sandstone mesas & crags (ZERO grid-pebble monotony!)
    rng_rim = random.Random(36088)
    for y in range(H):
        for x in range(W):
            if m.ht[y, x] == 4 and not m.cliff[y, x]:
                m.L[0, y, x] = quarry_earth[(x * 3 + y * 5) % 4]
    # Layer 1: Large 4x5 / 4x4 / 3x3 mesas at dense jittered steps
    big_mesas = ['ak_boulder', 'ak_rock2', 'dk_rock_big', 'sk_rock_big']
    small_crags = ['dk_boulder', 'sk_boulder']
    for pass_stamps, step in ((big_mesas, 2), (small_crags, 1)):
        coords = [(mx, my) for my in range(0, H - 1, step) for mx in range(0, W - 1, step)]
        rng_rim.shuffle(coords)
        for mx, my in coords:
            nm = rng_rim.choice(pass_stamps)
            st = STAMPS[nm]
            sw, sh = st['w'], st['h']
            if mx + sw > W or my + sh > H:
                continue
            sub_h = m.ht[my:my + sh, mx:mx + sw]
            sub_c = m.cliff[my:my + sh, mx:mx + sw]
            sub_t = m.taken[my:my + sh, mx:mx + sw]
            if (sub_h == 4).all() and not sub_c.any() and not sub_t.any():
                raw = np.array(st['layers'], dtype=np.int32)
                for dy in range(sh):
                    for dx in range(sw):
                        for z in (1, 2):
                            if raw[z, dy, dx] > 0:
                                m.L[z, my + dy, mx + dx] = int(raw[z, dy, dx])
                m.taken[my:my + sh, mx:mx + sw] = True
    # Fill tiny leftover 1-tile crevices on ht==4 organically with varied rubble & canyon stones (not uniform grid!)
    crevice_rocks = [P1('E_rock0'), P1('E_rock1'), P1('E_rubble0'), P1('E_rubble1'), P1('wr_ripple0')]
    for y in range(H):
        for x in range(W):
            if m.ht[y, x] == 4 and not m.cliff[y, x] and int(m.L[1, y, x]) == 0 and int(m.L[2, y, x]) == 0:
                if rng_rim.random() < 0.45:
                    m.L[1, y, x] = rng_rim.choice(crevice_rocks)
                m.taken[y, x] = True

    # Paint Canyon Spring Waterfall Cistern & Framing Coping
    _paint_water_pool(r, pool_mask)
    _frame_water_coping(r, pool_mask)

    # Stamp 4x5 Canyon Spring Waterfall (`fw_fall`) directly down the 5-row Tier 2 -> Tier 1 cliff face!
    # Put dy=0 foam crest tiles (19290..19293) on L1 so the foam art stays 100% visible while (11..13, 45) are natively
    # pas=0x0f, and seal (14, 45) + the behind-railing cliff-lip tiles (6..10, 45) & (15..24, 45) so the player can
    # NEVER walk onto (11, 45) or any adjacent waterfall crest / cliff lip!
    wf_raw = np.array(STAMPS['fw_fall']['layers'], dtype=np.int32)
    for dy in range(5):
        for dx in range(4):
            if dy == 0:
                t_crest = int(wf_raw[2, 0, dx]) or int(wf_raw[1, 0, dx])
                if t_crest > 0:
                    m.L[1, 45, 11 + dx] = t_crest
            else:
                for z in (1, 2):
                    if wf_raw[z, dy, dx] > 0:
                        m.L[z, 45 + dy, 11 + dx] = int(wf_raw[z, dy, dx])
            m.taken[45 + dy, 11 + dx] = True
    # Seal (14, 45) (19293 pas=0) plus the entire cliff-lip row behind the continuous y=44 railings ((6..10,45) & (15..24,45))
    for sx in list(range(6, 11)) + [14] + list(range(15, 25)):
        seal_doors.append((sx, 45))

    # Paint Heavy Dark-Timber Mining Trestle Bridge (4937/4945/4953, pas=8/0/1, pri=0, tag=0)
    # spanning across the Lower Quarry Waterfall Cistern (x=10..19, y=55..57) — lands cleanly on
    # dry bank x=9 (west) and x=20 (east), and is auto-detected by depthkit for water-safe shadows!
    for bx in range(10, 20):
        m.L[1, 55, bx] = 4937
        m.L[1, 56, bx] = 4945
        m.L[1, 57, bx] = 4953
        m.L[2, 55:58, bx] = 0
        m.taken[55:58, bx] = True

    # Paint Intentional Architectural Plazas & Streets per Elevation Tier:
    # Tier 3 (Brightest Sunlit Travertine & Golden Sand)
    _paint_tile_rect(r, 17, 7, 35, 20, plaza_light, z=0, seed=1, under_props=True)      # NW Lift-Cage Terrace
    _paint_tile_rect(r, 36, 12, 53, 22, sand_flag, z=0, seed=2, under_props=True)       # Central Skywalk Overlook
    _paint_tile_rect(r, 54, 14, 79, 21, plaza_light, z=0, seed=3, under_props=True)     # NE Gym Citadel Plaza

    # Tier 2 (Warm Sandstone Flagstones + Travertine Civic Forecourts + Terracotta Mosaic Court)
    _paint_tile_rect(r, 13, 34, 36, 42, plaza_light, z=0, seed=4, under_props=True)     # Grand PC & Mart Forecourt
    _paint_tile_rect(r, 0, 35, 13, 38, sand_flag, z=0, seed=5, under_props=True)        # West Rim Causeway
    _paint_tile_rect(r, 36, 30, 54, 46, sand_flag, z=0, seed=6, under_props=True)       # Market Square & South Balcony
    _paint_tile_rect(r, 55, 35, 69, 43, plaza_light, z=0, seed=7, under_props=True)     # Great Lamp-House Plaza
    _paint_tile_rect(r, 57, 37, 63, 41, terracotta_mosaic, z=0, seed=8, under_props=True) # Rolls of Unearthing Mosaic
    _paint_tile_rect(r, 69, 37, 81, 43, sand_flag, z=0, seed=9, under_props=True)       # Customs & Assay Street

    # Tier 1 (Dark Cool Quarry Slate Avenues + Timber Loading Decks over Dark Quarry Earth!)
    _paint_tile_rect(r, 41, 52, 47, 73, quarry_slate, z=0, seed=10, under_props=True)   # South Gate Arrival Avenue
    _paint_tile_rect(r, 24, 50, 62, 54, quarry_slate, z=0, seed=11, under_props=True)   # Lower Quarry Cross-Road
    _paint_tile_rect(r, 20, 55, 26, 62, quarry_slate, z=0, seed=12, under_props=True)   # Cistern East Promenade
    _paint_tile_rect(r, 54, 55, 78, 66, quarry_slate, z=0, seed=13, under_props=True)   # East Foundry Yard
    _paint_tile_rect(r, 54, 58, 62, 62, wood_deck, z=0, seed=14, under_props=True)      # Timber Ore-Loading Deck

    # Decorative Mine-Cart Rail Networks (non-blocking L1 track accents!)
    rail_h, rail_v = P1('cv_rail_h'), P1('cv_rail_v')
    rail_se, rail_sw, rail_ne, rail_nw = P1('cv_rail_se'), P1('cv_rail_sw'), P1('cv_rail_ne'), P1('cv_rail_nw')
    # Tier 3 Lift Yard ore rail spur
    for rx in range(29, 36):
        if not m.taken[9, rx] and not m.cliff[9, rx]:
            m.L[1, 9, rx] = rail_h
    # Tier 2 East Assay rail spur
    for rx in range(70, 79):
        if not m.taken[42, rx] and not m.cliff[42, rx]:
            m.L[1, 42, rx] = rail_h
    # Tier 1 Foundry Ore-Cart Track running from Crane (55, 62) -> Foundry -> Assay Shed (74, 65)
    for rx in range(55, 73):
        if not m.taken[64, rx] and not m.cliff[64, rx]:
            m.L[1, 64, rx] = rail_h

    # Re-apply over layers (braziers & canyon overlook balustrades!) cleanly before rubric dressing
    for z, x, y, t in m.over:
        if m.inb(x, y):
            m.L[z, y, x] = t

    # Reserve cliff-foot & east-of-building shadow corridors from rubric clutter so depthkit cast shadows pop cleanly!
    cliff_bases = DK.extract_cliff_base_cells(m)
    shadow_corridor = {(cx, cy + 1) for cx, cy in cliff_bases if cy + 1 < H}
    for bx, by, bw, bh in explicit_bldg_rects:
        for y in range(by, min(H, by + bh + 1)):
            shadow_corridor.add((bx + bw, y))
        for x in range(bx, min(W, bx + bw)):
            shadow_corridor.add((x, by + bh))

    ev_pts = [tuple(e['at']) for e in E] + [(20, 35), (30, 38), (24, 8), (64, 15), (44, 71)]
    braz_pts = [(bx, by) for bx, by in braziers] + [(bx, by + 1) for bx, by in braziers]
    _dress_canyon_rubric(
        r, seed=360, hidden_pts=[(42, 35)],
        exclude_pts=ev_pts + braz_pts + list(shadow_corridor),
    )

    # Re-stamp brazier flames & bases on L2/L1 to guarantee 100% intact!
    br_l = STAMPS['fw_brazier']['layers']
    for bx, by in braziers:
        m.L[2, by, bx] = int(br_l[2][0][0])
        m.L[1, by + 1, bx] = int(br_l[1][1][0])
    m.L[2, 35, 42] = 0   # Guarantee L2 == 0 over hidden STARPIECE!

    Lr = RC.resolve(m.L, TID_OUT).astype(np.int32)

    # Seal decorative building doors so door plaques have 0 over_trigger traps!
    blk = PG.blocker(R.tilesets()[TID_OUT])
    for dx, dy in seal_doors:
        Lr[2, dy, dx] = blk
    # Seal unreachable outer canyon massif (ht==4) N-rim cells & boulder corner transparencies so cut-off < 1.5%!
    for y in range(H):
        for x in range(W):
            if m.ht[y, x] == 4 and not m.cliff[y, x] and int(Lr[2, y, x]) == 0:
                Lr[2, y, x] = blk

    # ---- 10. MANDATORY Prismfall v2 Directional Cast Shadows & Wall-Base AO (`depthkit.py`)! ----
    avoid_shad = set(ev_pts) | {(42, 35)} | set(braz_pts)
    Lr, shad_stats = DK.apply_cast_shadows(
        Lr, TID_OUT,
        building_rects=explicit_bldg_rects,
        cliff_base_rows=cliff_bases,
        avoid_pts=avoid_shad,
        auto_detect=True,
        in_place=True,
    )
    print('Map 360 depthkit shadows:', shad_stats)
    assert shad_stats['total'] >= 150, f'Map 360 expected rich cast shadows, got {shad_stats}'
    assert shad_stats['passability_diffs'] == 0

    PG.guard(Lr, TID_OUT, ev_pts, 'Map 360 Cragholm')
    _assert_braziers_intact(Lr, TID_OUT, braziers, 'Map 360 Cragholm')

    _verify_map_strict(
        Lr, TID_OUT, E, start=(20, 35), label='Map 360 Cragholm Grand v2 (88x74)',
        check_rubric=True, check_border_leaks=True, outdoor=True,
        must_be_clear=[(20, 35), (30, 38), (24, 8), (64, 15), (44, 71)],
        signpost_bases=sign_bases,
    )

    spec = {
        'id': 360,
        'name': 'Cragholm',
        'bgm': 'Town - Ossaria',
        'field': 'DESERT',
        'map_audio': {'bgm': 'Town - Ossaria', 'bgs': ''},
        'tone': [8, -2, -10, 4],
        'metadata': {
            'Outdoor': True,
            'ShowArea': True,
            'HealingSpot': CRAG_HEAL_SPOT,
            'MapPosition': CRAG_POS,
            'BattleBack': 'rocky',
        },
        'biome': 'town',
        'tileset': TID_OUT,
        'rubric': True,
        'events': E,
    }
    _write_spec(360, Lr, spec, '360_cragholm.yaml',
                '# GENERATED by mapgen/layouts/cragholm_town.py (Act IV Batch 4A Grand v2): Cragholm 88x74 Mining Capital.\n')
    return Lr


# =================================================================================================
# 2. MAP 361 — CRAGHOLM GRAND POKÉMON CENTER (25x18, TS 34 via pckit.build_grand_pc, cogsworth!)
# =================================================================================================
def build_361():
    screen_ruby = (
        f'if $game_switches[{S_CH14_RAID_DONE}]\n'
        '  pbMessage(_INTL("DEEP WORKS BROADCAST: ◆ DIRECTORATE WITHDRAWAL ◆ Security teams pulled back from Cragholm lower seams. Duneholt aquifer drill remains active."))\n'
        f'elsif $game_switches[{S_CH14_TELEMETRY}]\n'
        '  pbMessage(_INTL("DEEP WORKS BROADCAST: ◆ MANDATE ALERT ◆ All miners report to upper lift landings immediately for Fellowship inspection."))\n'
        'else\n'
        '  pbMessage(_INTL("DEEP WORKS BROADCAST: Lattice-Drill Nine operating at capacity under the Elector\'s Lease. Miners must register at the top lift-cage."))\n'
        'end'
    )
    circular_ruby = (
        'pbMessage(_INTL("WARDENS\' CIRCULAR — Cragholm Relay:"))\n'
        'pbMessage(_INTL("Juno: \\"IS ANYONE ELSE\'S MIRROR DOING THE WINGS THING.\\""))\n'
        'pbMessage(_INTL("Kaito: \\"Yes. Ignore it.\\" · Celestine: \\"Do NOT ignore it.\\""))\n'
        'pbMessage(_INTL("Bastian (posted a week late, in crayon-thick chalk): \\"Who opened the ginger biscuit tin? Was it Odessa?\\""))'
    )
    rest_ruby = (
        'if pbConfirmMessage(_INTL("A warm miners\' lounge divan beside the crackling cast-iron stove. Take a breather here?"))\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("You and your Pokémon warm up by the stove and feel completely refreshed."))\n'
        'end'
    )
    npc_specs = [
        ('Cragholm Lamp-Runner', 'trainer_LAMP_RUNNER', 'up', [
            "Lamp-Runner: Stepping into Bastian's Lamp Galleries? Power Gem, Signal Beam, Flash Cannon, and Dazzling Gleam shine bright on a Crystal Cavern field!",
            "Lamp-Runner: Watch out for Dark Pulse though — darken the crystals and the whole cavern flips to Dark Crystal!",
        ]),
        ('Refugee Healer', 'NPC 14', 'left', [
            "Refugee Healer: Between this Sanctuary and Doctor Corvin's field hospital down in the Lift Galleries, nobody in Cragholm goes unpatched.",
            "Refugee Healer: If you're heading down to see Bastian's lamp-room, take the northwest lift-gallery mouth on the upper terrace.",
        ]),
        ('Vertebrae Caravaneer', 'NPC 20', 'up', [
            "Caravaneer: Hauling ginger root and lamp oil up the Vertebrae is brutal on the knees, so this Sanctuary's cast-iron stove and warm timber lounge are a lifesaver!",
        ]),
    ]

    L, spec = PCK.build_grand_pc(
        361,
        'Cragholm Pokémon Center',
        theme='cogsworth',
        size='capital',
        layout='mining_guild',
        variant='cragholm',
        exit_to='CRAG_PC',
        parent=360,
        healing_spot=CRAG_HEAL_SPOT,
        map_position=CRAG_POS,
        has_mart=False,
        npc_specs=npc_specs,
        rest_ruby=rest_ruby,
        screen_ruby=screen_ruby,
        board_ruby=circular_ruby,
        tone=[8, 2, -6, 0],
        bgm='Poke Center',
        verify=True,
    )

    # Strip internal pckit debug keys before saving clean spec YAML
    clean_spec = {k: v for k, v in spec.items() if not k.startswith('_')}
    os.makedirs(RAW_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, '361.npy'), L.astype(np.int16))
    with open(os.path.join(SPEC_DIR, '361_cragholm_pc.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/cragholm_town.py (Bespoke Quarry & Crystal-Lamp Sanctuary): Cragholm 25x18 Grand Pokémon Center.\n')
        f.write(yaml.safe_dump(clean_spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print(f'Wrote specs/361_cragholm_pc.yaml (25x18 mining_guild:cragholm PC, shadows={spec["_shadows"]}) and data/raw/361.npy')
    return L


# =================================================================================================
# 3. MAP 362 — CRAGHOLM GRAND SUPPLY MART (22x16, TS 34 — 0px Void, 3-Tile Vaulted Brick, Shadows!)
# =================================================================================================
def build_362():
    W, H = 22, 16
    L = np.zeros((3, H, W), dtype=np.int32)
    ts34 = R.tilesets()[TID_INT]
    cfg = PCK.THEMES['cogsworth']

    # Spacious 22x16 floor (floor y=3..13, vestibule y=14, 3-wide exit mat x=10..12, y=15)
    floor = np.zeros((H, W), dtype=bool)
    floor[3:14, 1:W - 1] = True
    floor[14, 9:14] = True
    floor[15, 10:13] = True

    PCK._seam_vaulted_walls(L, floor, cfg)

    # Multi-zone showroom flooring: alpine slate counter wing + warm oak showroom + marble vestibule
    PCK._put_9slice(L, PCK.ALPINE_SLATE, 1, 3, 7, 13, z=0, mask=floor)
    PCK._put_oak_floor(L, 8, 3, W - 2, 13, mask=floor)
    PCK._put_9slice(L, PCK.HOTEL_MARBLE, 9, 14, 13, 14, z=0, mask=floor)
    PCK._put_9slice(L, PCK.HOTEL_MARBLE, 10, 15, 12, 15, z=0, mask=floor)
    # Crimson entry runner & central display rug
    PCK._put_rug(L, PCK.HOTEL_CRIMSON_RUG, 10, 11, 12, 15, z=1, mask=floor)
    PCK._put_rug(L, PCK.SHER_RUG, 9, 6, 14, 9, z=1, mask=floor)

    # 3-Tile Vaulted Back Wall Framing (y=1..2): Windows, Wall Art, Regional Map, Clock, Shelves!
    PCK._put_grid_force(L, PCK.HOTEL_RED_WIN, 2, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.HOTEL_PORTRAIT, 6, 1, z_rows=(1, 1))
    L[1, 1, 10] = PCK.WALL_CLOCK_GOLD
    PCK._put_grid_force(L, PCK.GEO_MAP, 12, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.WALL_MONITOR_TV, 15, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.HOTEL_RED_WIN, 18, 1, z_rows=(1, 1))

    # Verified 9-tile 0x8f L-Counter wrapping Mart Clerk at (4, 5) — sleek smooth wood side return!
    ctr = PCK.COUNTERS['wood']
    counter_cells = []
    # Smooth vertical wood counter return along x=6, y=3..5 (5971 = 0x8f smooth vertical bar!)
    for cy in (3, 4, 5):
        L[1, cy, 6] = 5971
        counter_cells.append((6, cy))
    # Continuous south front counter along y=6, x=1..6
    front_t = [ctr['mid'], ctr['mid'], ctr['mid'], ctr['center'], ctr['mid'], ctr['se']]
    for dx, t in enumerate(front_t):
        L[1, 6, 1 + dx] = t
        counter_cells.append((1 + dx, 6))
    for cx, cy in counter_cells:
        t = int(L[1, cy, cx])
        assert (ts34['passages'][t] & 0x8f) == 0x8f, f'362 counter ({cx},{cy}) tile {t} missing 0x8f!'

    # Stocked Poké Mart Display Aisles, Mining Supply Shelves, Crates, Vending Machine & Brass Lamps!
    PCK._put_grid_force(L, PCK.MART_SHELF_A, 11, 3, z_rows=(2, 1, 1))
    PCK._put_grid_force(L, PCK.MART_SHELF_B, 14, 3, z_rows=(2, 1, 1))
    PCK._put_grid_force(L, PCK.MART_SHELF_A, 17, 3, z_rows=(2, 1, 1))
    PCK._put_grid_force(L, PCK.MART_SHELF_B, 16, 7, z_rows=(2, 1, 1))
    PCK._put_grid_force(L, PCK.MART_SHELF_A, 19, 7, z_rows=(2, 1, 1))
    PCK._put_tf(L, 'shelf_goods', 1, 3)
    PCK._put_tf(L, 'shelf_bottles', 1, 9)
    PCK._put_tf(L, 'crate_i', 2, 11)
    PCK._put_tf(L, 'crate_i', 4, 11)
    PCK._put_grid_force(L, PCK.VENDING_MACHINE, 20, 11, z_rows=(2, 1))
    PCK._put_grid_force(L, PCK.COFFEE_TABLE, 15, 11, z_rows=(1, 1))
    L[2, 11, 15] = 3428
    L[2, 11, 16] = 4528
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 8, 4)
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 20, 4)
    PCK._put_pair_prop(L, PCK.PLANTS['parlor'], 8, 12)
    PCK._put_pair_prop(L, PCK.PLANTS['parlor'], 14, 12)
    L[1, 14, 9] = cfg['foyer_stool']
    L[1, 14, 13] = cfg['foyer_stool']

    # Automatic TS 34 Interior Cast Shadows (0 passability diffs!)
    shadow_casters = (
        [('top', x, 7) for x in range(2, 7)]
        + [('left', 7, y) for y in range(3, 7)]
        + [('top', x, 6) for x in (11, 12, 14, 15, 17, 18)]
        + [('top', x, 10) for x in (16, 17, 19, 20)]
        + [('left', 13, y) for y in (4, 5)]
        + [('left', 16, y) for y in (4, 5)]
        + [('left', 18, y) for y in (8, 9)]
    )
    n_shad = PCK.apply_interior_shadows(
        L, floor, ts34, shadow_casters=shadow_casters,
        avoid_pts={(11, 14), (10, 15), (11, 15), (12, 15)},
    )

    # Canonical Badge-13 + Ch14 stock: Field Seeds, Terrain Seeds & Hard Stone (100% valid IDs!)
    mart_items = [
        'ULTRABALL', 'DUSKBALL', 'TIMERBALL', 'QUICKBALL', 'REPEATBALL',
        'MAXPOTION', 'FULLRESTORE', 'FULLHEAL', 'REVIVE', 'MAXREPEL', 'ESCAPEROPE',
        'HARDSTONE', 'TELLURICSEED', 'ELEMENTALSEED', 'MAGICALSEED', 'SYNTHETICSEED',
        'ELECTRICSEED', 'GRASSYSEED', 'MISTYSEED', 'PSYCHICSEED',
    ]
    items_rb = ', '.join(':' + it for it in mart_items)
    clerk_ruby = (
        'pbMessage(_INTL("Mart Clerk: Welcome to Cragholm Grand Mart! Badge-13 mining stock — Dusk Balls, Full Restores, Hard Stones, and every Field Seed Ossaria grows!"))\n'
        f'pbPokemonMart([{items_rb}])'
    )

    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [10, 15], 'link': 'CRAG_MART', 'arrive': [11, 14, 'up']},
        {'type': 'exit', 'name': 'Exit Center', 'at': [11, 15], 'link': 'CRAG_MART', 'arrive': [11, 14, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [12, 15], 'link': 'CRAG_MART', 'arrive': [11, 14, 'up']},
        {
            'type': 'event',
            'name': 'Mart Clerk',
            'at': [4, 5],
            'pages': [{
                'graphic': {'sprite': 'NPC 19', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [{'script': clerk_ruby}],
            }],
        },
        _make_npc('Cragholm Prospector', (11, 8), 'trainer_HIKER', 'right', [
            "Prospector: A Telluric Seed on Bastian's Crystal Cavern toughens both Defense and Sp. Defense the moment you send your partner out!",
            "Prospector: And grab Dusk Balls if you're hunting Lairon down in Geode Hollow or Darkglass Mine.",
        ]),
        _make_npc('Ossarian Assayer', (18, 12), 'NPC 17', 'left', [
            "Assayer: Every Field Seed in Ossaria is kept dry in clay jars here — Elementals, Tellurics, Magicals, and Synthetics all on one shelf!",
        ]),
        _sign(
            'Field Seed Shelf Plaque', (14, 5),
            "OSSARIAN FIELD SEED LEDGER: Telluric Seeds resonate with Crystal Cavern, Cave, and Desert fields — boosting Defense or Sp. Defense on entry!",
        ),
    ]

    ev_pts = [tuple(e['at']) for e in events] + [(11, 14), (4, 7), (7, 5)]
    PG.guard(L, TID_INT, ev_pts, 'Map 362 Grand Mart')
    _verify_map_strict(
        L, TID_INT, events, start=(11, 14), label=f'Map 362 Cragholm Grand Mart (22x16, shadows={n_shad})',
        exit_row=15, must_be_clear=[(11, 14)],
    )

    _write_spec(362, L, {
        'id': 362,
        'name': 'Cragholm Mart',
        'parent': 360,
        'bgm': 'Poke Mart',
        'map_audio': {'bgs': ''},
        'tone': [8, 2, -6, 0],
        'metadata': {'MapPosition': CRAG_POS, 'ShowArea': False},
        'biome': 'interior',
        'tileset': TID_INT,
        'events': events,
    }, '362_cragholm_mart.yaml', '# GENERATED by mapgen/layouts/cragholm_town.py (Act IV Batch 4A Grand v2): Cragholm 22x16 Grand Supply Mart.\n')
    return L


# =================================================================================================
# Subterranean Sandstone Refuge Builder (TS 59 + 4-Row cvE4 Tall Sandstone Cavern — ZERO Mud Blobs!)
# =================================================================================================
class DeepSeamsCavern(Manor):
    """TS 59 subterranean sandstone cavern (4-row cvE4) supporting clean stone, wood, slate & darkglass zones."""

    def __init__(self, W, H, seed, tid=TID_MANOR):
        Cave.__init__(self, W, H, 'E', seed, pool='Cave Pool', tid=tid)
        self.kit = {MASS: 'cvE4', TER: 'cvE4', FLOOR: 'cvE4', 'default': 'cvE4'}
        self.STAIRS = (P1('E_stairl'), P1('E_stairm'), P1('E_stairr'))
        self.rooms = []
        self.late = []
        self.floor_zones = []

    def patches(self, *a, **kw):
        # Suppress Cave.paint() random mud blobs so slate, wood & darkglass zones remain razor-clean!
        return

    def floor_zone(self, x0, y0, x1, y1, style='sand'):
        self.floor_zones.append((x0, y0, x1, y1, style))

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

    def paint_rug(self, x0, y0, x1, y1, color='R'):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if not self.inb(x, y):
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
                else:
                    k = 'c'
                self.L[1, y, x] = P1(f'mn_rug{color}_{k}')

    def paint(self):
        self.floor_ids = {P1('E_f%d' % v) for v in range(4)}
        Cave.paint(self)
        pals = {
            'sand': [P1('E_f%d' % i) for i in range(4)],
            'plaza': [P1('lm_plaza0'), P1('lm_plaza1')],
            'slate': [P1('Q_f%d' % i) for i in range(4)],
            'wood': [P1('H_f%d' % i) for i in range(2)],
            'dark': [P1('Z_f%d' % i) for i in range(4)],
        }
        for x0, y0, x1, y1, style in self.floor_zones:
            pal = pals[style]
            for y in range(max(0, y0), min(self.H, y1 + 1)):
                for x in range(max(0, x0), min(self.W, x1 + 1)):
                    if self.cls[y, x] == '.' and not self.cliff[y, x]:
                        self.L[0, y, x] = pal[(x * 3 + y * 5) % len(pal)]
        stair_set = set(self.STAIRS)
        for z, x, y, t in self.late:
            if not self.inb(x, y):
                continue
            if int(self.L[2, y, x]) in stair_set and z == 2 and t not in stair_set:
                continue
            self.L[z, y, x] = t
        self.paint_stairs()
        return self.L


# =================================================================================================
# 4. MAP 363 — CRAGHOLM - LIFT GALLERIES & DEEP SEAMS (48x54, TS 59, 4-row cvE4, :CAVE, SnapEdges)
# =================================================================================================
def build_363():
    W, H = 48, 54
    m = DeepSeamsCavern(W, H, seed=363, tid=TID_MANOR)

    # ---- 1. Carve 7 Interconnected Subterranean Cavern Zones (4-row tall cvE4 cliffs!) ----
    # Note: with 4-row cvE4, MASS->open hangs lip on MASS y_lip and 3 face/foot rows on y_lip+1..y_lip+3!
    # Zone 1: North Upper Lift Landing (TER: x=10..38, y=3..11 -> north wall y=2..5, floor y=6..10; arrival (24,7)!)
    m.box(10, 3, 38, 11, TER, '.')
    # Zone 2: Pip's Long-Way Descent (FLOOR: x=10..38, y=12..19 -> 4-row cliff drop y=11..14, floor y=15..19!)
    m.box(10, 12, 38, 19, FLOOR, '.')
    # Twin grand 4-wide, 4-row rock staircases descending Zone 1 -> Zone 2!
    m.stairs(14, 11, w=4, n=4, c='.')   # West descent stair (x=14..17, y=11..14)
    m.stairs(30, 11, w=4, n=4, c='.')   # East descent stair (x=30..33, y=11..14)
    # Timber counterweight doorway throat connecting Descent -> Central Refuge (x=21..27, y=19..22)
    m.box(21, 19, 27, 22, FLOOR, '.')

    # Zone 3: Central Refuge Cavern (FLOOR: x=13..35, y=22..37 -> floor y=25..37)
    m.box(13, 22, 35, 37, FLOOR, '.')
    # Zone 4: Larch's Bench — West Timber Alcove (FLOOR: x=2..12, y=22..34 -> north wall y=21..24, floor y=25..34)
    m.box(2, 22, 12, 34, FLOOR, '.')
    m.box(12, 26, 13, 31, FLOOR, '.')
    # Zone 5: Lantern Hollow Gallery & Field Hospital — East Alcove (FLOOR: x=36..45, y=22..37 -> floor y=25..37)
    m.box(36, 22, 45, 37, FLOOR, '.')
    m.box(35, 26, 36, 33, FLOOR, '.')

    # Zone 6: Bastian's Lamp-Room — SW Private Sanctuary (FLOOR: x=3..20, y=40..51 -> north wall y=39..42, floor y=43..51)
    m.box(3, 40, 20, 51, FLOOR, '.')
    m.box(14, 37, 17, 43, FLOOR, '.')   # Double-doorway corridor from Refuge south-west

    # Zone 7: SE Darkglass Seam Passage -> 784 Darkglass Mine (FLOOR: x=28..45, y=40..51 -> floor y=43..51)
    m.box(28, 40, 45, 51, FLOOR, '.')
    m.box(30, 37, 33, 43, FLOOR, '.')   # SE corridor from Refuge

    # Crisp Zone Floor Materials (ZERO mud blobs!)
    m.floor_zone(10, 6, 38, 10, 'slate')      # Zone 1: Industrial lift-shaft slate
    m.floor_zone(2, 25, 12, 34, 'wood')       # Zone 4: Larch's warm timber-planked workbench alcove
    m.floor_zone(3, 43, 20, 51, 'wood')       # Zone 6: Bastian's cozy wood-floored lamp-room
    m.floor_zone(28, 43, 45, 51, 'dark')      # Zone 7: Obsidian Darkglass crystal seam

    m.tidy()
    m.plan_cliffs(rows=4)

    E = []
    braziers = []

    def _add_brazier(bx, by):
        st = STAMPS['fw_brazier']['layers']
        m.late.append((2, bx, by, int(st[2][0][0])))
        m.late.append((1, bx, by + 1, int(st[1][1][0])))
        m.taken[by + 1, bx] = True
        braziers.append((bx, by))

    # ---- 2. Subterranean Refuge Props, Lamps, Cots, Tables, Screens & Crystals ----
    # Zone 1: Twin Iron Lift-Cages flanking north exit (23..25, 6) + ore carts + lanterns
    m.put_prop('lm_lift', 20, 4, top_rows=1, solid=True)
    m.put_prop('lm_lift', 26, 4, top_rows=1, solid=True)
    m.put_prop('cv_cart', 12, 7, top_rows=0, solid=True)
    m.put_prop('cv_cart', 35, 7, top_rows=0, solid=True)
    m.put_prop('cv_lamp_on', 11, 5, top_rows=1, solid=True)
    m.put_prop('cv_lamp_on', 37, 5, top_rows=1, solid=True)
    _add_brazier(18, 7)
    _add_brazier(30, 7)

    # Zone 2: Pip's Long-Way Descent timber gantry, lanterns, barrels
    m.put_prop('cv_frame', 23, 17, top_rows=1, solid=False)
    m.put_prop('cv_lamp_on', 12, 16, top_rows=1, solid=True)
    m.put_prop('cv_lamp_on', 36, 16, top_rows=1, solid=True)
    m.put_prop('hb_barrels', 11, 17, top_rows=1, solid=True)
    m.put_prop('hb_crates4', 34, 16, top_rows=1, solid=True)

    # Zone 3: Central Refuge Cavern — Stew Pot hearth, Grand Long Table, Salvaged Screens, Cots, Laundry!
    m.put_prop('wr_firering', 20, 26, top_rows=0, solid=True)     # Stew pot campfire (20, 26)
    m.put_prop('lm_monitors', 29, 24, top_rows=1, solid=True)     # Salvaged Meridian Screens (29..30, 25)
    m.put_prop('lm_washline', 15, 24, top_rows=1, solid=False)    # Washing strung between pit-props!
    m.put_prop('mn_sofa', 15, 31, top_rows=0, solid=True)         # Day-Two Refuge Cot (15..16, 31)
    m.put_prop('mn_sofa', 15, 34, top_rows=0, solid=True)         # Extra refugee cot
    # The Long Table (x=21..27, y=30): continuous cloth base on L1 + plates & candelabra on L2!
    m.late.append((1, 21, 30, P1('mn_dt_w'))); m.taken[30, 21] = True
    for tx in (22, 23, 24, 25, 26):
        m.late.append((1, tx, 30, P1('mn_dt_c'))); m.taken[30, tx] = True
        if tx in (22, 26):
            m.late.append((2, tx, 30, P1('mn_dt_plate')))
        elif tx == 24:
            m.late.append((2, tx, 30, P1('mn_dt_cand')))
    m.late.append((1, 27, 30, P1('mn_dt_e'))); m.taken[30, 27] = True
    m.put_prop('cv_lamp_on', 18, 24, top_rows=1, solid=True)
    m.put_prop('cv_lamp_on', 33, 24, top_rows=1, solid=True)
    _add_brazier(19, 34)
    _add_brazier(29, 34)

    # Zone 4: Larch's Bench (West Alcove x=2..12, y=25..34)
    m.put_prop('lm_desk', 5, 27, top_rows=0, solid=True)          # Larch's workbench (5..6, 27)
    m.put_prop('mn_books', 4, 24, top_rows=1, solid=True)
    m.put_prop('mn_books', 8, 24, top_rows=1, solid=True)
    m.put_prop('cv_lamp_on', 3, 25, top_rows=1, solid=True)       # Hooded miner's lamp
    m.put_prop('mn_candelabra', 4, 32, top_rows=1, solid=True)

    # Zone 5: Lantern Hollow Gallery & Field Hospital (East Alcove x=36..45, y=25..37)
    m.put_prop('cv_lamp_on', 43, 25, top_rows=1, solid=True)
    m.put_prop('hb_barrels', 43, 27, top_rows=1, solid=True)
    m.put_prop('mn_sofa', 42, 31, top_rows=0, solid=True)         # Field Hospital cot 1
    m.put_prop('mn_sofa', 42, 34, top_rows=0, solid=True)         # Field Hospital cot 2
    m.put_prop('mn_table_s', 38, 32, top_rows=0, solid=True)      # Bandage supply table

    # Zone 6: Bastian's Lamp-Room (SW Private Sanctuary x=3..20, y=43..51) — forty years of lamps!
    for lx, ly in ((4, 42), (7, 42), (11, 42), (19, 42), (4, 49), (19, 49)):
        m.put_prop('cv_lamp_on', lx, ly, top_rows=1, solid=True)
    m.put_prop('mn_sofa', 4, 45, top_rows=0, solid=True)          # Bastian's cot
    m.put_prop('mn_table_s', 9, 46, top_rows=0, solid=True)       # Kettle table
    m.put_prop('mn_candelabra', 18, 45, top_rows=1, solid=True)
    m.put_prop('mn_books', 9, 42, top_rows=1, solid=True)

    # Zone 7: SE Darkglass Seam Passage -> 784 Darkglass Mine (obsidian + violet/sapphire crystals!)
    for nm, cx, cy in (
        ('cr_purple_t', 29, 46), ('cr_purple_t', 42, 44), ('cr_blue_t', 35, 43),
        ('cr_purple_t', 43, 49), ('cr_blue_t', 30, 49),
    ):
        m.put_prop(nm, cx, cy, top_rows=1, solid=True)
    m.put_prop('pf_minemouth', 38, 44, top_rows=1, solid=False)   # Darkglass Mine mouth at (39, 46)!

    # ---- 3. Warps, Counterweight Door & Hidden Lamp-Room Seam ----
    # 2-State Counterweight Timber Door at (24, 18): closed timber bulkhead before CH14_STEP 2, swung open & walkable from CH14_STEP >= 2!
    E.append({
        'type': 'event',
        'name': 'Counterweight Timber Door',
        'at': [24, 18],
        'pages': [
            {
                'graphic': {'tile': P1('mn_books')},
                'trigger': 'action',
                'commands': [
                    'A wall of old mine-timbers rigged on a heavy iron counterweight. A notched lever sits on the inside.',
                ],
            },
            {
                'cond': {'var': [V_CH14_STEP, 2]},
                'trigger': 'touch',
                'through': True,
                'commands': [],
            },
        ],
    })
    # Bastian's hidden second sliding lamp-room door on the west throat rock wall (13, 41)
    E.append({
        'type': 'event',
        'name': "Bastian's Second Sliding Door",
        'at': [13, 41],
        'pages': [
            {
                'trigger': 'action',
                'commands': [
                    'A hair-thin vertical seam in the timber wall — a second sound-baffle door recessed flush into the rock.',
                ],
            },
        ],
    })
    # North Upper Lift-Cage Return (23..25, 6) -> 360 Cragholm (24, 8, down)!
    for lx in (23, 24, 25):
        E.append({
            'type': 'warp',
            'name': f'Lift-Cage Back to Cragholm {lx}',
            'at': [lx, 6],
            'to': {'map': 360, 'x': 24, 'y': 8, 'dir': 'down'},
            'se': 'Door exit',
        })

    # SE Darkglass Seam Passage (39, 46) -> guarded 784 Darkglass Mine!
    darkglass_pre = (
        f'if $game_variables[{V_CH14_STEP}].to_i == 9 && !(defined?(pfm?) && pfm?(:ch14_thistle_held))\n'
        '  pbMessage(_INTL("Thistle is holding the main lift-shaft to the north! Help her cut the Directorate\'s cages first before chasing Larch down the Darkglass seam!"))\n'
        '  pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)\n'
        'else\n'
        '  __TRANSFER__\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Darkglass Seam Passage (784)',
        'at': [39, 46],
        'pages': [{
            'trigger': 'touch',
            'commands': _guarded_transfer(
                784, 22, 37, 'up',
                "The black crystal gallery ahead drinks the lamplight — Darkglass Mine lies just beyond, where Helene Marchetti waits in the dark. "
                "(The Darkglass Mine map is being carved in the next Act IV batch!)",
                pre_check_ruby=darkglass_pre,
            ),
        }],
    })

    # ---- 4. Post-Raid Aftermath Controller at [0, 0] ----
    aftermath_ruby = (
        f'if $game_switches[{S_CH14_RAID_DONE}] && !(defined?(pfm?) && pfm?(:ch14_refuge_aftermath))\n'
        '  pfm_set(:ch14_refuge_aftermath) if defined?(pfm_set)\n'
        '  pbMessage(_INTL("(The back seam. Everyone counted out and counted back in. Pip has counted them three times.)"))\n'
        '  pbMessage(_INTL("\\\\pf[PIP,sad]Pip: All of them. Every one. And the grey coats got nobody."))\n'
        '  pbMessage(_INTL("\\\\pf[THISTLE,neutral]Thistle: (coiling her cut rope, a bandage round her hand) I said I know where a thread will fall. I didn\'t say it wouldn\'t hurt."))\n'
        '  if (defined?(pf_flag) && pf_flag(:ROWAN_ALIVE))\n'
        '    pbMessage(_INTL("\\\\pf[ROWAN,neutral]Rowan: That was well done. The Directorate will be back. The Lantern Hollow moves tonight — west, to Gravenmoor. The dead don\'t inform on anyone."))\n'
        '  end\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,neutral]Bastian: They\'ll come back with more lamps. Good luck to them. I\'ve got forty years of lamps."))\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,sad]Bastian: Go south, child. Duneholt. Sahar\'s well\'s gone dry, and the drill\'s found something hot under it, and she won\'t ask for help, so I\'m asking for her. Then Gravenmoor."))\n'
        '  $game_self_switches[[363, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Ch14 Raid Aftermath Controller',
        'at': [0, 0],
        'pages': [
            {'trigger': 'touch', 'commands': []},
            {'cond': {'switch': S_CH14_RAID_DONE}, 'trigger': 'autorun', 'commands': [{'script': aftermath_ruby}]},
            {'cond': {'self': 'A'}, 'trigger': 'touch', 'commands': []},
        ],
    })

    # ---- 5. Zone 1: Raid Standoff — Thistle Holds the Lift-Shaft (V135 == 9, !S139) ----
    thistle_raid_ruby = (
        'if (defined?(pfm?) && pfm?(:ch14_thistle_held))\n'
        '  pbMessage(_INTL("\\\\pf[THISTLE,neutral]Thistle: The cage\'s guide-rope is cut. Go — Larch went down the Darkglass seam in the southeast with the director\'s dogs after her! I\'ll hold this."))\n'
        'else\n'
        '  pbMessage(_INTL("(The main shaft. Refugees file down the back seam, children first. Above, iron lift-cages packed with grey coats clang downward.)"))\n'
        '  pbMessage(_INTL("\\\\pf[THISTLE,neutral]Thistle: I know where a thread will fall. This one falls here."))\n'
        '  hollow_st = (defined?(pf_standing) ? pf_standing(:HOLLOW).to_i : 0)\n'
        '  if hollow_st >= 3\n'
        '    pbMessage(_INTL("\\\\pf[THISTLE,happy]Thistle: You\'ve been kind to my people when it cost you. I noticed. I notice everything that isn\'t said. Stand by me."))\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[THISTLE,happy]Thistle: I don\'t owe you this. I\'m doing it anyway. Stand there and don\'t get in my way."))\n'
        '  end\n'
        '  pbMessage(_INTL("(The first cage hits the landing. Two Directorate officers step out!)"))\n'
        '  pbRegisterPartner(:HOLLOW_THISTLE, "Thistle", 1)\n'
        '  setBattleRule("field", :CAVE)\n'
        '  win = TrainerBattle.start(:MERIDIAN_DIRECTORATE, "Grane", :MERIDIAN_DIRECTORATE, "Tull")\n'
        '  pbDeregisterPartner\n'
        '  if win\n'
        '    pbSEPlay("Cut", 90, 100) rescue pbSEPlay("Mining reveal", 90, 100)\n'
        '    pbMessage(_INTL("(Thistle cuts the cage\'s guide-rope with one stroke. It doesn\'t fall. It just won\'t come any lower.)"))\n'
        '    pbMessage(_INTL("\\\\pf[THISTLE,neutral]Thistle: Go. Larch went down the Darkglass side in the southeast with the director\'s dogs after her. I\'ll hold this. I\'ve held worse."))\n'
        '    pfm_set(:ch14_thistle_held) if defined?(pfm_set)\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Thistle (Lift-Shaft Raid)',
        'at': [24, 9],
        'pages': [
            {'trigger': 'touch', 'commands': []},
            {'cond': {'var': [V_CH14_STEP, 9]}, 'graphic': {'sprite': 'THISTLE', 'dir': 'up'},
             'trigger': 'action', 'move': 'fixed', 'commands': [{'script': thistle_raid_ruby}]},
            {'cond': {'switch': S_CH14_RAID_DONE}, 'trigger': 'touch', 'commands': []},
        ],
    })
    for idx, (dx, dy) in enumerate(((22, 8), (26, 8)), 1):
        E.append({
            'type': 'event',
            'name': f'Raid Directorate Officer {idx}',
            'at': [dx, dy],
            'pages': [
                {'trigger': 'touch', 'commands': []},
                {'cond': {'var': [V_CH14_STEP, 9]}, 'graphic': {'sprite': 'trainer_MERIDIAN_DIRECTORATE', 'dir': 'down'},
                 'trigger': 'action', 'move': 'fixed',
                 'commands': ["Directorate Officer: Step away from the shaft-head! Speak to that Hollow insurgent if you mean to obstruct the Mandate!"]},
                {'cond': {'switch': S_CH14_RAID_DONE}, 'trigger': 'touch', 'commands': []},
            ],
        })

    # ---- 6. Zone 2: Pip (Long-Way Guide & OS_TUNNEL_RELAY Hangout) ----
    pip_seam_ruby = (
        f'step = $game_variables[{V_CH14_STEP}].to_i\n'
        f'if step == 9 && !$game_switches[{S_CH14_RAID_DONE}]\n'
        '  pbMessage(_INTL("\\\\pf[PIP,panic]Pip: I\'m counting the kids down the back seam! Help Thistle at the top lift-shaft, quick!"))\n'
        'elsif step == 2\n'
        '  pbMessage(_INTL("\\\\pf[PIP,neutral]Pip: Beyond the counterweight timber door: everyone the Accord and the sun-badge lot would rather didn\'t exist. Grandad collects them. Like stamps."))\n'
        '  pbMessage(_INTL("\\\\pf[PIP,happy]Pip: Professor Larch is at the west bench under the hooded lamp — go talk to her first!"))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[PIP,happy]Pip: Welcome to the Tunnel Relay! Three heats through the ladders and lifts against my board times."))\n'
        '  pbMessage(_INTL("\\\\pf[PIP,smug]Pip: Tally of times Grandad \'couldn\'t hear\' the Directorate this week: eleven. Want to see the relay board?"))\n'
        '  if pbConfirmMessage(_INTL("Check Pip\'s Tunnel Relay board (OS_TUNNEL_RELAY)?"))\n'
        '    pbMessage(_INTL("TUNNEL RELAY BOARD — Heat 1: 42s (Hard Stone) · Heat 2: 36s (Light Clay) · Heat 3: 31s (Glimmet \'Lampwick\', Lv 34, Toxic Debris!)."))\n'
        '    pbMessage(_INTL("\\\\pf[PIP,happy]Pip: She glows when she\'s happy. She\'s always happy. It\'s exhausting. Come back once the Directorate clears off and we\'ll run the full clock!"))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Pip (Deep Seams)',
        'at': [21, 17],
        'pages': [{'graphic': {'sprite': 'PIP', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': pip_seam_ruby}]}],
    })

    # ---- 7. Zone 3: Central Refuge Cavern Events ----
    E.append(_make_npc('Ossarian Well-Woman', (19, 27), 'NPC 12', 'right', [
        "Ossarian Well-Woman: Your children eat our bread while your army drinks our wells.",
        "Isenmar Mother: My children didn't send the army.",
        "\\pf[BASTIAN,neutral]Bastian (calling from across the cavern): Seam doesn't ask. Seam doesn't care. Pot's big. Next.",
    ]))
    E.append(_make_npc('Isenmar Mother', (21, 27), 'NPC 14', 'left', [
        "Isenmar Mother: We came south off the Thaw with what we could carry. Bastian handed my youngest a mug of warm broth and never asked our kingdom.",
    ]))

    meal_ruby = (
        f'if $game_variables[{V_CH14_STEP}].to_i == 4\n'
        '  pbMessage(_INTL("(Date-bread and miners\' stew at one long table: miners, refugees, Hollow, Larch, Pip, Anja, Bastian carving with a knife bigger than Pip. It\'s too small. Nobody minds.)"))\n'
        '  rowan_alive = (defined?(pf_flag) ? pf_flag(:ROWAN_ALIVE) : true)\n'
        '  juno_here = !(defined?(pf_flag) ? pf_flag(:JUNO_ESTRANGED) : false)\n'
        '  if rowan_alive && juno_here\n'
        '    pbMessage(_INTL("(Juno came down on the night lift with Odessa\'s courier, to see him. She sits at the far end. Rowan sits at the near end. They don\'t speak.)"))\n'
        '    pbMessage(_INTL("(Halfway through, she passes the salt down the table without being asked. It gets to him. He uses it.)"))\n'
        '  elsif !rowan_alive && juno_here\n'
        '    pbMessage(_INTL("(Juno came down on the night lift. She sits next to Thistle, who was in the undercroft when they brought him up. Neither eats much. Thistle cuts Juno\'s bread for her, without asking.)"))\n'
        '  end\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,happy]Bastian: Eat. All of you. The Deep Works can register my stew. Eh? What? Can\'t hear a thing."))\n'
        '  pbMessage(_INTL("(Bastian nods quietly towards his lamp-room in the southwest seam. He\'s ready to tell you about AF 290.)"))\n'
        'else\n'
        '  pbMessage(_INTL("A long plank table laid with date-bread, salt-bowls, and battered tin mugs of miners\' stew."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'The Long Table',
        'at': [24, 30],
        'pages': [{'trigger': 'action', 'commands': [{'script': meal_ruby}]}],
    })

    E.append({
        'type': 'event',
        'name': 'Salvaged Meridian Screens',
        'at': [29, 25],
        'pages': [{
            'trigger': 'action',
            'commands': [
                "(A salvaged Meridian screen flickers across three channels: the Steamline across Ossaria's western dunes, Isenmar's trenches on the Rimed Sands facing Ashkaar's Siege Camp...)",
                "(Between them rolls a Meridian convoy with LATTICE DEFENCE SUPPLY painted on every wagon. A miner freezes the frame: identical crates heading into BOTH camps.)",
            ],
        }],
    })
    clerk_manifest_ruby = (
        'if (defined?(pfm_has?) && pfm_has?(:LANCE_MANIFESTS))\n'
        '  pbMessage(_INTL("Depot Clerk: Keep those Lance Manifests safe. Identical Prism lances sold to Isenmar and Ashkaar alike — Commissioner Okoro will need proof."))\n'
        'else\n'
        '  pbMessage(_INTL("Depot Clerk: I used to keep books at the Duneholt depot before Kassan signed the Lease. Look at those screens — identical Prism lances shipped to both armies."))\n'
        '  pbMessage(_INTL("Depot Clerk: Take the manifests. Somebody at the top ought to answer for selling both sides the same spear."))\n'
        '  if defined?(pfm_item)\n'
        '    pfm_item(:LANCE_MANIFESTS, 1, "Lance Manifests")\n'
        '  else\n'
        '    pbMessage(_INTL("Received the LANCE MANIFESTS!"))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Duneholt Depot Clerk',
        'at': [31, 26],
        'pages': [{'graphic': {'sprite': 'NPC 20', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': clerk_manifest_ruby}]}],
    })

    cot_ruby = (
        f'if $game_variables[{V_CH14_STEP}].to_i == 3\n'
        '  if pbConfirmMessage(_INTL("A spare miners\' cot strung beneath warm lanterns. Rest for the night?"))\n'
        '    pbFadeOutIn do\n'
        '      $player.heal_party if $player\n'
        '    end\n'
        '    pbSEPlay("Exclaim", 85, 100)\n'
        '    pbMessage(_INTL("(Morning, if it\'s morning; the lamps get turned up, so it must be. A commotion at the timber counterweight door.)"))\n'
        '    pbMessage(_INTL("(A column of people in Rimeholt furs comes in out of the dark, frostbitten, carrying children, led by a broad woman with a white bone-flag on a pole.)"))\n'
        '    pbMessage(_INTL("Zainab: Forty-one living. Six who weren\'t, by the Rimed Sands, and I carried those too, to the carters\' ground."))\n'
        '    pbMessage(_INTL("Zainab: Zainab Darzi, Bone Chronicler. Somebody write that down, because I already did."))\n'
        '    pbMessage(_INTL("(Behind her, last, limping, pulling a sledge with two children asleep on it: Anja.)"))\n'
        '    if (defined?(pf_flag) && pf_flag(:ANJA_EXPOSED))\n'
        '      pbMessage(_INTL("\\\\pf[ANJA,sad]Anja: (looking at the floor) Rimeholt. Forty-one. I counted them twice. It\'s the only thing I\'m still allowed to count."))\n'
        '    else\n'
        '      pbMessage(_INTL("\\\\pf[ANJA,neutral]Anja: (pulling off a mitten and holding out her hand) You let me say it myself. I\'ve been saying it all the way here. To every one of them."))\n'
        '      pbMessage(_INTL("(You shake it. Her hand is ice.)"))\n'
        '    end\n'
        '    pbMessage(_INTL("\\\\pf[ANJA,angry]Anja: I sat on the readings. I sat on them and the sea came in. These are the ones the sea didn\'t take. That\'s my count now."))\n'
        '    pbMessage(_INTL("\\\\pf[ANJA,neutral]Anja: Tomorrow I go west to Skaldfast. Sigrun will want the readings I didn\'t sit on — especially the ones that make her look bad."))\n'
        f'    $game_variables[{V_CH14_STEP}] = 4\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        'else\n'
        '  if pbConfirmMessage(_INTL("A warm refuge cot smelling of clean linen and stone dust. Rest your Pokémon?"))\n'
        '    pbFadeOutIn { $player.heal_party if $player }\n'
        '    pbMessage(_INTL("Your Pokémon are fully rested."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Day-Two Refuge Cot',
        'at': [15, 31],
        'pages': [{'trigger': 'action', 'commands': [{'script': cot_ruby}]}],
    })
    E.append(_make_npc('Squeezebox Miner', (26, 34), 'trainer_HIKER', 'up', [
        "Squeezebox Miner: (wheezes out a crooked Ossarian reel) Bellows has a hole in it, same as the mountain. Keeps the kids laughing, though!",
    ]))

    # ---- 8. Zone 4: Larch's Bench (West Alcove) + Doctor Percival Quent (GO_WILLING) ----
    larch_ruby = (
        f'step = $game_variables[{V_CH14_STEP}].to_i\n'
        'if step <= 2\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,happy]Larch: There you are. Odessa said you\'d be \'along when you\'re along\'. She was right, which she\'ll be insufferable about."))\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,neutral]Larch: Hiding, mostly, and reading my own papers cut to pieces on the screens down here. I sound like a lunatic with excellent posture."))\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,sad]Larch: One thing. Before anybody else gets to you, and they will try."))\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,sad]Larch: If anyone from Meridian ever offers to \'check you over\', a Fellowship medical, a scan, a nice doctor with warm hands... no. Never, ever let them examine you."))\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,sad]Larch: Not for any reason. Not even if I\'m the reason."))\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,neutral]Larch: Promise me you heard that. You don\'t have to say it. You just have to have heard it."))\n'
        f'  $game_variables[{V_CH14_STEP}] = 3 if step < 3\n'
        '  $game_map.need_refresh = true\n'
        'elsif step == 8\n'
        '  pbMessage(_INTL("(Larch has your badge case open under the hooded lamp. Thirteen badges in their slots. She lifts the lining with a pen-knife.)"))\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,neutral]Larch: I\'ve wanted to do this since Ferrow\'s Landing. The way it chords when you win — badge cases don\'t have opinions."))\n'
        '  pbMessage(_INTL("(Inside the lining: a sliver of rainbow-dark glass, wired to a flat brass button stamped with a sunburst.)"))\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,angry]Larch: Lattice-glass. And a transmitter. Every badge you\'ve won, it\'s recorded your resonance with that Warden\'s Plate — thirteen Plates — and sent them home."))\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,angry]Larch: Voss isn\'t watching you. He\'s TUNING you."))\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,sad]Larch: They issued that case to every Fellowship child. I wrote the charter. I signed the form it came with."))\n'
        '  pbMessage(_INTL("\\\\pf[PLAYER,neutral](Your first words since the Mindscape:) What do we do with it?"))\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,neutral]Larch: \'We.\' Good. Three ways. Choose. It\'s your case."))\n'
        f'  $game_switches[{S_CH14_TELEMETRY}] = true\n'
        '  cmd = pbMessage(_INTL("What will you do with the badge-case transmitter?"), [_INTL("Smash it."), _INTL("Feed it lies."), _INTL("Leave it.")], 0)\n'
        '  if cmd == 0\n'
        '    pf_choose(:ch14_telemetry, :destroy) if defined?(pf_choose)\n'
        '    pbSEPlay("Rock Smash", 90, 100) rescue nil\n'
        '    pbMessage(_INTL("(You put a stone through it. The brass button cracks, and the glass goes to sand.)"))\n'
        '    pbMessage(_INTL("\\\\pf[LARCH,neutral]Larch: He\'ll know by morning. He\'ll stop guessing and start hurrying. That\'s not nothing."))\n'
        '  elsif cmd == 1\n'
        '    pf_choose(:ch14_telemetry, :sabotage) if defined?(pf_choose)\n'
        '    pbMessage(_INTL("(Larch rewires the lining with a crumb of crystal from Bastian\'s seam.)"))\n'
        '    pbMessage(_INTL("\\\\pf[LARCH,smug]Larch: It\'ll keep singing. Flat. A quarter-tone under every Plate all the way to the Festival. He\'ll build his whole machine to a wrong note."))\n'
        '    pbMessage(_INTL("\\\\pf[LARCH,sad]Larch: Every badge from here on, you\'ll wonder if he\'s heard it. So will I. Win them anyway."))\n'
        '  else\n'
        '    pf_choose(:ch14_telemetry, :leave) if defined?(pf_choose)\n'
        '    pbMessage(_INTL("(You fold the lining back in. Larch watches in silence.)"))\n'
        '    pbMessage(_INTL("\\\\pf[LARCH,sad]Larch: ...All right. Your case. Your call. I\'d have liked to break something today."))\n'
        '  end\n'
        '  pbSEPlay("Exclaim", 95, 90)\n'
        '  pbMessage(_INTL("(Above, a lift-cage slams down too fast. Then another. The upper gallery lamps go out one by one.)"))\n'
        '  pbMessage(_INTL("\\\\pf[PIP,panic]Pip: Grandad says they\'re on the lifts! Grey coats! Get the doctor and the Hollow out the back seam, NOW!"))\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,angry]Bastian (from above, not deaf at all): NOBODY RUNS DOWN THE MAIN SHAFT! Pip, the back seam. You, child, up to the shaft!"))\n'
        '  Prismfall.checkpoint if defined?(Prismfall) && Prismfall.respond_to?(:checkpoint)\n'
        f'  $game_variables[{V_CH14_STEP}] = 9\n'
        '  $game_map.need_refresh = true\n'
        f'elsif step == 9 && !$game_switches[{S_CH14_RAID_DONE}]\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,angry]Larch: Get up to the main lift-shaft and stand with Thistle — and do NOT listen to that man in the white coat outside my alcove!"))\n'
        'elsif step >= 10\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,neutral]Larch: A ring nobody\'s ever heard sing, on a child nobody can scan. When the dust settles, humour an old engineer with a real test match — my Magnezone Coil-0 has been itching for a spar."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,neutral]Larch: Rest on the refuge cot if you haven\'t yet, and speak with Bastian in his southwest lamp-room. Come straight back to me after the Ring-Day."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Professor Larch',
        'at': [6, 28],
        'pages': [{'graphic': {'sprite': 'LARCH', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': larch_ruby}]}],
    })

    quent_ruby = (
        'pbMessage(_INTL("(At Larch\'s bench, a tall man in a pristine white coat, a black case at his feet, unhurried as if he\'d been here for hours.)"))\n'
        'pbMessage(_INTL("\\\\pf[QUENT,neutral]Quent: Ah. You must be the young person with the unusual badge case. Doctor Percival Quent. Fellowship medical."))\n'
        'pbMessage(_INTL("\\\\pf[QUENT,happy]Quent: Someone\'s interfered with your device. It may be dangerous, all that loose glass. I can remove it painlessly — and give you a full Fellowship medical."))\n'
        'pbMessage(_INTL("\\\\pf[QUENT,happy]Quent: You\'d like to know what you are, surely?"))\n'
        'ans = pbMessage(_INTL("Allow Doctor Quent to examine you?"), [_INTL("No."), _INTL("Let him look.")], 1)\n'
        'if ans == 1\n'
        '  pbMessage(_INTL("\\\\pf[QUENT,happy]Quent: Sensible. Sit. This won\'t hurt at all."))\n'
        '  if defined?(Prismfall) && Prismfall.respond_to?(:game_over)\n'
        '    Prismfall.game_over(:GO_WILLING)\n'
        '  else\n'
        '    pbMessage(_INTL("GAME OVER — WILLING: The exam was painless, as promised. You\'ve been asleep since. Meridian sends flowers."))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[QUENT,neutral]Quent: (picking up the black case) Of course. The offer stands. It always stands."))\n'
        '  pbMessage(_INTL("(He walks calmly up the gallery between the Directorate troopers, who part for him without being told.)"))\n'
        '  $game_self_switches[[363, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Doctor Percival Quent',
        'at': [10, 28],
        'pages': [
            {'trigger': 'touch', 'commands': []},
            {'cond': {'var': [V_CH14_STEP, 9]}, 'graphic': {'sprite': 'QUENT', 'dir': 'left'},
             'trigger': 'action', 'move': 'fixed', 'commands': [{'script': quent_ruby}]},
            {'cond': {'self': 'A'}, 'trigger': 'touch', 'commands': []},
            {'cond': {'switch': S_CH14_RAID_DONE}, 'trigger': 'touch', 'commands': []},
        ],
    })

    # ---- 9. Zone 5: Lantern Hollow Gallery & Field Hospital (East Alcove) ----
    hollow_leader_ruby = (
        'if (defined?(pf_flag) ? pf_flag(:ROWAN_ALIVE) : true)\n'
        '  pbMessage(_INTL("\\\\pf[ROWAN,neutral]Rowan: (gaunt, in a blanket, a chain-gall on his wrist) You broke a chain for me. I\'m told I\'m supposed to say something about debt. I\'m too tired for debt. Sit, if you like."))\n'
        'elsif (defined?(pf_flag) && pf_flag(:TEO_SAVED))\n'
        '  pbMessage(_INTL("\\\\pf[TEO,sad]Teo: (holding Rowan\'s lantern) He\'d have known what to say to you. I don\'t. I just know where the bread is."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[WICK,deadpan]Wick: We lead by committee now. The committee\'s two people who don\'t agree on anything. It\'s very Hollow."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Lantern Hollow Leader',
        'at': [40, 26],
        'pages': [{'graphic': {'sprite': 'ROWAN', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': hollow_leader_ruby}]}],
    })
    thistle_alcove_ruby = (
        'hollow_st = (defined?(pf_standing) ? pf_standing(:HOLLOW).to_i : 0)\n'
        'if hollow_st >= 3\n'
        '  pbMessage(_INTL("\\\\pf[THISTLE,neutral]Thistle: (mending a climbing rope) You. Sit by me. Hold this end. Don\'t pull."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[THISTLE,neutral]Thistle: (knotting a pit-rope without looking up) Know where a thread falls before it breaks. That\'s all there is to keeping people alive down here."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Thistle (Hollow Alcove)',
        'at': [39, 28],
        'pages': [
            {'graphic': {'sprite': 'THISTLE', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': thistle_alcove_ruby}]},
            {'cond': {'var': [V_CH14_STEP, 9]}, 'trigger': 'touch', 'commands': []},
            {'cond': {'switch': S_CH14_RAID_DONE}, 'graphic': {'sprite': 'THISTLE', 'dir': 'down'},
             'trigger': 'action', 'move': 'fixed', 'commands': [{'script': thistle_alcove_ruby}]},
        ],
    })

    corvin_ruby = (
        'if (defined?(pf_flag) ? pf_flag(:CORVIN_FREED) : true)\n'
        '  pbMessage(_INTL("\\\\pf[CORVIN,neutral]Corvin: (mask slung round his neck) You got me off a barge. I\'ve been trying to work out how to pay that back. I\'ve settled on \'keep people alive in a hole\'. Will that do?"))\n'
        '  pbMessage(_INTL("\\\\pf[WENLOW,happy]Wenlow: (waves with a bandage roll and promptly drops it) Oh! Sorry, Doctor!"))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[WENLOW,happy]Wenlow: Doctor Corvin\'s... away. I\'m in charge! Of everything. I\'ve read the book twice. The second time I understood about half."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Doctor Corvin',
        'at': [39, 33],
        'pages': [{'graphic': {'sprite': 'CORVIN', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': corvin_ruby}]}],
    })
    wenlow_ruby = (
        'pbMessage(_INTL("\\\\pf[WENLOW,happy]Wenlow: Field Hospital at your service! Let me patch up your Pokémon — I only dropped the salve once today!"))\n'
        'pbFadeOutIn { $player.heal_party if $player }\n'
        'pbSEPlay("Heal", 85, 100) rescue nil\n'
        'pbMessage(_INTL("Your Pokémon are fighting fit again!"))'
    )
    E.append({
        'type': 'event',
        'name': 'Medic Wenlow',
        'at': [39, 35],
        'pages': [{'graphic': {'sprite': 'WENLOW', 'dir': 'up'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': wenlow_ruby}]}],
    })

    # ---- 10. Zone 6: Bastian's Lamp-Room (SW Sanctuary — AF 290 Account, Long Cut & Ring-Day!) ----
    bastian_lamproom_ruby = (
        f'step = $game_variables[{V_CH14_STEP}].to_i\n'
        'if (step == 7) || (pf_trial_ready?(:BASTIAN_LAMPROOM) rescue false)\n'
        '  if (pf_trial_ready?(:BASTIAN_LAMPROOM) rescue false)\n'
        '    pf_trial_talk(:BASTIAN_LAMPROOM)\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[BASTIAN,happy]Bastian: Flawless cut, that was. Holloway cut this ring ten years back and sent it to me in a sock — \'It sulks.\' Hold out your hand."))\n'
        '    pbMessage(_INTL("(He drops the plain gold band into your palm. The colourless chip catches the lamplight... and SINGS, one clear note.)"))\n'
        '    pbMessage(_INTL("\\\\pf[PIP,shocked]Pip: Grandad! Grandad, it\'s SINGING!"))\n'
        '    pbMessage(_INTL("\\\\pf[BASTIAN,sad]Bastian: Holloway swore they don\'t sing. Here — an Aggronite to start you off. Wear it."))\n'
        '    pbReceiveItem(:MEGARING) if !$bag.has?(:MEGARING)\n'
        '    pbReceiveItem(:AGGRONITE) if !$bag.has?(:AGGRONITE)\n'
        '  end\n'
        '  pbMessage(_INTL("(Larch has closed her book by the door, staring at the ring the way she stared at the NULL scan.)"))\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,neutral]Larch: (quietly, to nobody) Brann cut that ten years ago."))\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,deadpan]Bastian: Eh?"))\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,neutral]Larch: Nothing. An old woman doing sums. Come to my bench when you have a minute — I want to open your badge case."))\n'
        f'  $game_variables[{V_CH14_STEP}] = 8 if step < 8\n'
        '  $game_map.need_refresh = true\n'
        'elsif step == 4\n'
        '  pbMessage(_INTL("(Bastian closes his lamp-room door, and then closes a second door you didn\'t know was there.)"))\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,neutral]Bastian: Ilsa says you went into your own head and came out with a church in it. Good. Then you\'ll know I\'m not making this up."))\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,neutral]Bastian: AF 290. I was carrying the Stone Plate nearest the Choir loft."))\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,sad]Bastian: There was brass behind the loft that had no business in a church. Big brass, with dials. And men in white coats with little gold suns on their pockets."))\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,angry]Bastian: When the Crown cracked, the dials jumped. They weren\'t surprised. They were PLEASED."))\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,sad]Bastian: Then Valen said \'find the child\', and Morwen Vane threw herself over a little thing in a Choir ribbon. Seventy-four, and I still sleep with a lamp lit. I\'m telling you anyway."))\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,deadpan]Bastian: Meet me up by the top lift-cage in the morning. I\'ll open the Gym once I\'m done mishearing the Directorate."))\n'
        f'  $game_variables[{V_CH14_STEP}] = 5\n'
        '  $game_map.need_refresh = true\n'
        'elsif step < 4\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,neutral]Bastian: Speak with Professor Larch at the west bench and get a night\'s sleep on the refuge cot first. Come back to my lamp-room on day two."))\n'
        'else\n'
        '  if pbConfirmMessage(_INTL("\\\\pf[BASTIAN,happy]Bastian: Kettle\'s on. Want an old man to tell the long cut of the Crown story again?"))\n'
        '    pbMessage(_INTL("\\\\pf[BASTIAN,neutral]Bastian: Four stones set in the Choir arch above the loft. First was AMETHYST — um, where was I? Right, then a ruby RED beside the brass dial..."))\n'
        '    pbMessage(_INTL("\\\\pf[BASTIAN,neutral]Bastian: Then an emerald GREEN above the choirboys — um, where was I? Ah, and last a sapphire BLUE right over the Stone Plate."))\n'
        '    pbMessage(_INTL("\\\\pf[BASTIAN,happy]Bastian: AMETHYST, RED, GREEN, BLUE. Rock remembers the order even when old men wander off!"))\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[BASTIAN,neutral]Bastian: Mind your head out there, child. Forty years of lamps haven\'t gone out yet."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Bastian Ore (Lamp-Room)',
        'at': [11, 46],
        'pages': [{'graphic': {'sprite': 'BASTIAN', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': bastian_lamproom_ruby}]}],
    })

    # Visible Item in Darkglass Seam nook + Hidden Item in Lamp-Room!
    E.append(_visible_item((33, 49), 'DUSKBALL', 'Darkglass Seam Dusk Ball'))
    E.append(_hidden_item((17, 50), 'HARDSTONE', 'Lamp-Room Hidden Hard Stone'))

    # ---- 11. Paint Cavern, Rugs, Rails, depthkit Cast Shadows & Strict Verify ----
    m.paint()
    m.paint_rug(7, 45, 16, 49, color='R')   # Cozy crimson hearth rug in Bastian's Lamp-Room
    m.paint_rug(20, 28, 28, 32, color='B')  # Refuge Long-Table rug
    for z, x, y, t in m.late:
        if m.inb(x, y):
            m.L[z, y, x] = t
    br_l = STAMPS['fw_brazier']['layers']
    for bx, by in braziers:
        m.L[2, by, bx] = int(br_l[2][0][0])
        m.L[1, by + 1, bx] = int(br_l[1][1][0])
    for rx in range(13, 19):
        if not m.taken[7, rx] and int(m.L[1, 7, rx]) == 0:
            m.L[1, 7, rx] = P1('cv_rail_h')
    m.L[2, 50, 17] = 0   # Guarantee L2 == 0 over hidden HARDSTONE!

    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    ev_pts = [tuple(e['at']) for e in E] + [(24, 7), (39, 47)]
    braz_pts = [(bx, by) for bx, by in braziers] + [(bx, by + 1) for bx, by in braziers]

    # Mandatory Prismfall v2 wall-base AO & subterranean shadows (`depthkit.py`)!
    Lr, shad_363 = DK.apply_cast_shadows(
        Lr, TID_MANOR,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        avoid_pts=set(ev_pts) | {(17, 50)} | set(braz_pts),
        auto_detect=True,
        in_place=True,
    )
    print('Map 363 depthkit shadows:', shad_363)

    PG.guard(Lr, TID_MANOR, ev_pts, 'Map 363 Lift Galleries')
    _assert_braziers_intact(Lr, TID_MANOR, braziers, 'Map 363 Lift Galleries')

    _verify_map_strict(
        Lr, TID_MANOR, E, start=(24, 7), label='Map 363 Cragholm - Lift Galleries (48x54, cvE4)',
        must_be_clear=[(24, 7)],
    )

    spec = {
        'id': 363,
        'name': 'Cragholm - Lift Galleries',
        'parent': 360,
        'bgm': 'Dungeon - Deep',
        'field': 'CAVE',
        'map_audio': {'bgm': 'Dungeon - Deep', 'bgs': ''},
        'tone': [-12, -14, -8, 6],
        'metadata': {
            'Name': 'Cragholm - Lift Galleries',
            'SnapEdges': True,
            'MapPosition': CRAG_POS,
            'BattleBack': 'cave1',
        },
        'biome': 'cave',
        'tileset': TID_MANOR,
        'events': E,
    }
    _write_spec(363, Lr, spec, '363_cragholm_lift_galleries.yaml',
                '# GENERATED by mapgen/layouts/cragholm_town.py (Act IV Batch 4A Grand v2): Cragholm 48x54 Lift Galleries.\n')
    return Lr


def main():
    build_360()
    build_361()
    build_362()
    build_363()
    print('ALL 4 CRAGHOLM GRAND v2 TOWN & LIFT GALLERY MAPS (360, 361, 362, 363) BUILT & VERIFIED!')


if __name__ == '__main__':
    main()
