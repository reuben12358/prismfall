#!/usr/bin/env python3
"""The optional areas' caves (design/content/optional_areas.yaml, planned by tools/content/plan_areas.py; Claude, 2026-12-20).

Procedural stand-ins on tileset 57 (the cave kit, painted the way extra_puzzles.py's _cave_grid_room paints Gemini's
X rooms): three to five chambers joined by galleries, the way out at the south, an item ball in each far chamber, the
host's wild Pokemon (pbs/encounters.txt). Every map is checked by reboot_new_maps.write_spec_and_raw (walkable, every
event reachable from the arrival). Gemini owns the art: redraw any of these, keeping the id, the arrival and the way out.

    python3 -I layouts/gen_optional_areas.py [ids...]
"""
import glob
import os
import random
import sys

import numpy as np
import yaml

LAY = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY)
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, LAY)
from cavekit import Cave, FLOOR          # noqa: E402
import rcompose as RC                     # noqa: E402
from reboot_new_maps import TID57, write_spec_and_raw, verify_4bit_bfs, fix_autotiles_single_layer   # noqa: E402

SRC = os.path.join(ROOT, 'design', 'content', 'optional_areas.yaml')


def carve(W, H, seed):
    """floor mask: chambers (rough ellipses) joined by two-wide galleries, all one piece, the entry at the south"""
    rng = random.Random(seed)
    mask = np.zeros((H, W), bool)
    cx, ey = W // 2, H - 4
    rooms = [(cx, H - 8, 4, 3)]
    for _ in range(rng.randint(3, 5)):
        for _try in range(200):
            rx, ry = rng.randint(2, 4), rng.randint(2, 3)
            x, y = rng.randint(4 + rx, W - 5 - rx), rng.randint(4 + ry, H - 11)
            if all(abs(x - a) > rx + c + 1 or abs(y - b) > ry + d + 1 for a, b, c, d in rooms):
                rooms.append((x, y, rx, ry)); break
    for (x, y, rx, ry) in rooms:
        for yy in range(y - ry, y + ry + 1):
            for xx in range(x - rx, x + rx + 1):
                if ((xx - x) / (rx + .5)) ** 2 + ((yy - y) / (ry + .5)) ** 2 <= 1 + rng.random() * .15: mask[yy, xx] = True
    order = [0] + sorted(range(1, len(rooms)), key=lambda i: -rooms[i][1])
    for a, b in zip(order, order[1:]):
        (x0, y0, _, _), (x1, y1, _, _) = rooms[a], rooms[b]
        x, y = x0, y0
        while (x, y) != (x1, y1):
            mask[y:y + 3, x:x + 3] = True
            if x != x1 and (y == y1 or rng.random() < .5): x += 1 if x1 > x else -1
            else: y += 1 if y1 > y else -1
        mask[y:y + 3, x:x + 3] = True
    mask[H - 8:ey + 1, cx - 1:cx + 2] = True               # the mouth: down to the way out
    mask[:3, :] = mask[-2:, :] = False
    mask[:, :3] = mask[:, -3:] = False
    return mask, rooms, (cx, ey)


def far_cells(mask, start, rooms, n):
    """an open cell near the middle of each chamber, farthest from the arrival first"""
    from collections import deque
    dist = {start: 0}; q = deque([start])
    while q:
        x, y = q.popleft()
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= ny < mask.shape[0] and 0 <= nx < mask.shape[1] and mask[ny, nx] and (nx, ny) not in dist:
                dist[(nx, ny)] = dist[(x, y)] + 1; q.append((nx, ny))
    picks = []
    for (x, y, _rx, _ry) in rooms[1:]:
        c = min((c for c in dist if abs(c[0] - x) <= 1 and abs(c[1] - y) <= 1), key=lambda c: abs(c[0] - x) + abs(c[1] - y), default=None)
        if c: picks.append(c)
    for c in sorted(dist, key=lambda c: -dist[c]):                 # then the far dead ends
        if len(picks) >= n: break
        if all(abs(c[0] - p[0]) + abs(c[1] - p[1]) >= 6 for p in picks) and dist[c] >= 8: picks.append(c)
    picks.sort(key=lambda c: -dist[c])
    return picks[:n], dist


def pieces(cells):
    left, n = set(cells), 0
    while left:
        n += 1; st = [left.pop()]
        while st:
            x, y = st.pop()
            for nb in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if nb in left: left.discard(nb); st.append(nb)
    return n


# Regional atmospheric fogs for the 160 optional side caves
_FOG_CAVE  = {'name': 'prismfall_cave', 'opacity': 24, 'blend': 0, 'zoom': 150, 'sx': 1, 'sy': 0}
_FOG_EMBER = {'name': 'prismfall_cave', 'opacity': 28, 'blend': 1, 'zoom': 170, 'sx': 1, 'sy': -1}
_FOG_MIST  = {'name': 'prismfall_seamist', 'opacity': 20, 'blend': 1, 'zoom': 160, 'sx': -1, 'sy': 0}
_FOG_GLASS = {'name': 'prismfall_glass', 'opacity': 18, 'blend': 1, 'zoom': 150, 'sx': 1, 'sy': 0}
_FOG_PIPES = {'name': 'prismfall_gutterfall_pipes', 'opacity': 18, 'blend': 1, 'zoom': 160, 'sx': -1, 'sy': 0}

# Kingdom-specific biome themes for the 160 optional side caves (verified TID57/TID61 palettes, pools, fogs, tones!)
KINGDOM_THEME = {
    'Elowen': dict(
        p='L', tid=57, pool='Sea Cave', field='CAVE', bgm='Dungeon - Cave', bgs='Drip - Nadir', bb='cave',
        fog=_FOG_CAVE, tone=[-6, 4, -4, 4],
        props=['L_rock0', 'L_rock1', 'cv_xsea', 'cv_barn'],
        decals=[(['L_fd0', 'L_fd1', 'L_fd2'], 5), (['L_rubble0', 'L_rubble1'], 3), (['cv_fung0', 'cv_fung1', 'cv_kelp0'], 4)],
    ),
    'Isenmar': dict(
        p='S', tid=57, pool='Salt Lake', field='FROZEN_LAKE', bgm='Dungeon - Cave', bgs='Wind - Isenmar', bb='ice',
        fog=_FOG_MIST, tone=[-16, -6, 16, 8],
        props=['S_rock0', 'S_rock1', 'cv_xblue', 'cv_xsalt'],
        decals=[(['S_fd0', 'S_fd1', 'S_fd2'], 5), (['fw_drift0', 'fw_drift1', 'fw_crack0'], 4), (['S_rubble0', 'S_rubble1'], 3)],
    ),
    'Zenith': dict(
        p='L', tid=57, pool='Cave Pool', field='FACTORY', bgm='Dungeon - Deep', bgs='Machinery - Zenith', bb='cave',
        fog=_FOG_PIPES, tone=[-4, -4, 4, 6],
        props=['L_rock0', 'L_rock1', 'cv_tools', 'cv_cart', 'cv_xblue'],
        decals=[(['L_fd0', 'L_fd1', 'L_fd2'], 5), (['L_rubble0', 'L_rubble1'], 4), (['cv_chalkx'], 2)],
    ),
    'Ossaria': dict(
        p='E', tid=57, pool='Cave Pool', field='DESERT', bgm='Dungeon - Ruins', bgs='', bb='rocky',
        fog=None, tone=[10, 0, -12, 4],
        props=['E_rock0', 'E_rock1', 'cv_tools', 'cv_nest'],
        decals=[(['E_fd0', 'E_fd1', 'E_fd2'], 6), (['E_rubble0', 'E_rubble1'], 4)],
    ),
    'Ashkaar': dict(
        p='L', tid=61, pool='Magma', field='VOLCANIC', bgm='Dungeon - Deep', bgs='Lava - Ashkaar', bb='cave',
        fog=_FOG_EMBER, tone=[14, -6, -16, 6],
        props=['L_rock0', 'L_rock1', 'cv_tools', 'cv_cart'],
        decals=[(['L_fd0', 'L_fd1', 'L_fd2'], 5), (['L_rubble0', 'L_rubble1'], 5)],
    ),
    'Nadir': dict(
        p='S', tid=57, pool='Cave Pool', field='SWAMP', bgm='Dungeon - Deep', bgs='Drip - Nadir', bb='cave',
        fog=_FOG_CAVE, tone=[-14, 4, -8, 12],
        props=['S_rock0', 'S_rock1', 'cv_tools', 'cv_cart'],
        decals=[(['S_fd0', 'S_fd1', 'S_fd2'], 4), (['cv_fung0', 'cv_fung1'], 6), (['S_rubble0', 'S_rubble1'], 3)],
    ),
    'Antumbra': dict(
        p='S', tid=57, pool='Cave Pool', field='CRYSTAL_CAVERN', bgm='Mood - Mystery', bgs='Glassfall Bleed', bb='cave',
        fog=_FOG_GLASS, tone=[-18, -14, 18, 10],
        props=['S_rock0', 'S_rock1', 'cv_xblue', 'cv_xsalt'],
        decals=[(['S_fd0', 'S_fd1', 'S_fd2'], 5), (['cv_xblue', 'cv_xrose2', 'fw_crack0'], 4), (['S_rubble0'], 3)],
    ),
    'Crownhaven': dict(
        p='E', tid=57, pool='Cave Pool', field='HOLLOW_CATHEDRAL', bgm='Dungeon - Ruins', bgs='Drip - Nadir', bb='cave',
        fog=_FOG_GLASS, tone=[-8, -6, 10, 8],
        props=['E_rock0', 'E_rock1', 'cv_tools', 'cv_xsalt'],
        decals=[(['E_fd0', 'E_fd1', 'E_fd2'], 5), (['E_rubble0', 'E_rubble1'], 4), (['cv_chalkx'], 2)],
    ),
}


def pick_theme(a):
    k_str = a.get('kingdom') or 'Elowen'
    for k in KINGDOM_THEME:
        if k in k_str:
            return KINGDOM_THEME[k]
    return KINGDOM_THEME['Elowen']


def _apply_archetype_features(m, mask, rooms, cx, ey, arch, rng, th):
    """Add asymmetric multi-elevation terraces, organic pools/chasm/rails to procedural OA caves (Wave 4C)."""
    W, H = m.W, m.H
    side = -1 if (arch % 2 == 0) else 1  # Alternate west/east asymmetry across caves!
    # Helper: pick a non-entry room far from south mouth for a geological feature
    far_rooms = sorted(rooms[1:], key=lambda r: (r[1], r[0] * side))

    if arch == 0 and far_rooms:
        # 0: Winding River Grotto — organic curved pool in a side lobe + raised far overlook terrace
        px = max(6, min(W - 7, cx + side * max(4, W // 5)))
        py = max(7, min(H - 10, H // 2 + rng.randint(-2, 2)))
        m.room(px, py, 3.2, 2.2, h=FLOOR, c='w', rough=0.35, seed=7)
        if th['pool'] == 'Sea Cave':
            m.room(px - side * 2, py + 1, 2.0, 1.5, h=FLOOR, c='b', rough=0.30, seed=8)
    elif arch == 1 and W >= 24 and H >= 22:
        # 1: Chasm Switchback — central/offset volcanic or abyssal sinkhole PIT with surrounding gallery loop!
        px = max(7, min(W - 8, cx + side * 3))
        py = max(8, min(H - 10, H // 2))
        m.room(px, py, 2.6, 1.8, h=0, c='p', rough=0.25, seed=9)
        m.room(px, py, 5.2, 3.8, h=FLOOR, c='.', rough=0.25, seed=10)
        m.room(px, py, 2.4, 1.6, h=0, c='p', rough=0.22, seed=11)
    elif arch == 2 and W >= 24 and H >= 22:
        # 2: Flooded Lagoon Cove — organic water pocket + dry curving rim path
        px = max(7, min(W - 8, cx - side * 3))
        py = max(8, min(H - 10, H // 2 + 1))
        m.room(px, py, 5.6, 3.8, h=FLOOR, c='.', rough=0.25, seed=12)
        m.room(px, py, 2.8, 1.8, h=FLOOR, c='w', rough=0.30, seed=13)
    elif arch == 3 and W >= 24 and H >= 22:
        # 3: Mine-Seam Shaft — authentic minecart rail spur + side brine/lava pocket
        mid_y = max(9, min(H - 9, H // 2 + 2))
        rx = max(6, min(W - 7, cx + side * 5))
        m.box(min(cx, rx), mid_y - 1, max(cx, rx), mid_y + 1, h=FLOOR, c='.')
        m.box(cx - 1, mid_y, cx + 1, ey - 2, h=FLOOR, c='.')
        m.rails([(cx, ey - 3), (cx, mid_y), (rx, mid_y)])
        m.room(max(6, min(W - 7, cx - side * 5)), max(7, mid_y - 3), 2.2, 1.8, h=FLOOR, c='w', rough=0.30, seed=14)
    elif arch == 4 and W >= 24 and H >= 24:
        # 4: Raised Corner Sanctuary Terrace (offset west or east — NOT centered mirror!) + stairs
        tx0 = 5 if side < 0 else max(6, W - 14)
        tx1 = min(W - 6, tx0 + 8)
        if tx1 - tx0 >= 6:
            m.box(tx0, 7, tx1, 13, h=FLOOR, c='.')
            m.box(tx0, 4, tx1, 7, h=TER, c='.')
            sx = (tx0 + tx1) // 2 - 1
            m.stairs(sx, 7, w=3, n=2, c='.')
            # Side spring opposite the terrace
            ox = W - 8 if side < 0 else 7
            m.room(ox, max(9, H // 2 + 1), 2.5, 2.0, h=FLOOR, c='w', rough=0.32, seed=15)
    elif arch == 5 and W >= 24 and H >= 22:
        # 5: Sunken Pillar Hall — organic rock pillar island + flanking glowing spring
        px = max(8, min(W - 9, cx + side * 2))
        py = max(8, min(H - 10, H // 2))
        m.room(px, py, 6.0, 4.2, h=FLOOR, c='.', rough=0.28, seed=16)
        m.room(px, py, 1.8, 1.4, h=6, c='x', rough=0.20, seed=17)
        m.room(max(6, min(W - 7, px - side * 5)), max(7, py - 2), 2.2, 1.7, h=FLOOR, c='w', rough=0.28, seed=18)

    # Protect outer rock border and south arrival vestibule cleanly
    m.cls[:3, :] = 'x'; m.ht[:3, :] = 6
    m.cls[-2:, :] = 'x'; m.ht[-2:, :] = 6
    m.cls[:, :3] = 'x'; m.ht[:, :3] = 6
    m.cls[:, -3:] = 'x'; m.ht[:, -3:] = 6
    m.cls[ey - 2:ey + 1, cx - 1:cx + 2] = '.'
    m.ht[ey - 2:ey + 1, cx - 1:cx + 2] = FLOOR
    m.tidy(passes=2)


def build(a):
    W, H = a['size']
    th = pick_theme(a)
    tid = th.get('tid', TID57)
    arch = a['id'] % 6
    import io, contextlib
    for attempt in range(30):
        rng = random.Random(a['seed'] + attempt * 131)
        mask, rooms, (cx, ey) = carve(W, H, a['seed'] + attempt * 101)
        arrive = (cx, ey - 1)
        m = Cave(W, H, th['p'], seed=a['seed'] + attempt, pool=th['pool'], tid=tid)
        for y in range(H):
            for x in range(W):
                if mask[y, x]:
                    m.cls[y, x] = '.'
                    m.ht[y, x] = FLOOR
        # Apply multi-elevation geological archetype on first 20 attempts (fallback clean carve if tight)
        if attempt < 20:
            _apply_archetype_features(m, mask, rooms, cx, ey, arch, rng, th)
        m.plan_cliffs(rows=2)
        keep = {arrive, (cx, ey), (cx, ey - 2), (cx - 1, ey - 1), (cx + 1, ey - 1)}
        for sx, sy, sw, sn in m.stairs_at:
            for yy in range(sy - 1, sy + sn + 2):
                for xx in range(sx - 1, sx + sw + 1):
                    keep.add((xx, yy))
        m.keep_clear |= keep
        m.solid_props(th['props'], n=10, near_wall=True, seed=a['seed'] + attempt + 17, avoid=keep)
        m.patches()
        m.paint()
        m.dress(n=16, groups=th['decals'], seed=a['seed'] + attempt + 29, avoid=keep)
        _mount_wall_lamps(m, 5, rng)
        m.shadows()
        L = RC.resolve(m.L, tid).astype(np.int32)
        T = L.copy(); fix_autotiles_single_layer(T)
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                seen = verify_4bit_bfs(T, tid, [], arrive, [], 'probe')
        except AssertionError:
            continue
        if (cx, ey) not in seen or len(seen) < 100:
            continue
        from collections import deque
        dist = {arrive: 0}; q = deque([arrive])
        while q:
            x, y = q.popleft()
            for nb in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if nb in seen and nb not in dist:
                    dist[nb] = dist[(x, y)] + 1; q.append(nb)
        base = pieces(seen)
        spots = []
        for c in sorted(dist, key=lambda c: (-dist[c], c)):
            if len(spots) == len(a['items']):
                break
            if dist[c] < 7 or sum((c[0] + dx, c[1] + dy) in seen for dx in (-1, 0, 1) for dy in (-1, 0, 1)) < 6:
                continue
            if any(abs(c[0] - p[0]) + abs(c[1] - p[1]) < 6 for p in spots):
                continue
            if pieces(seen - set(spots) - {c}) != base:
                continue
            spots.append(c)
        if len(spots) == len(a['items']):
            break
    else:
        raise SystemExit('gen_optional_areas: %d would not carve' % a['id'])
    hx, hy = a['door']
    out = ('pbSEPlay("Door exit", 80, 100) rescue nil\n'
           'pbFadeOutIn do\n'
           '  $game_temp.player_new_map_id = %d\n'
           '  $game_temp.player_new_x = %d\n'
           '  $game_temp.player_new_y = %d\n'
           '  $game_temp.player_new_direction = 2\n'
           '  $scene.transfer_player\n'
           'end' % (a['host'], hx, hy + 1))
    events = [{'type': 'event', 'name': 'OA way out', 'at': [cx, ey],
               'pages': [{'trigger': 'touch', 'move': 'fixed', 'through': True, 'commands': [{'script': out}]}]}]
    for i, ((x, y), (item, _n)) in enumerate(zip(spots, a['items'])):
        events.append({'type': 'item', 'at': [x, y], 'item': item, 'name': 'OA item %d' % (i + 1)})
    head = {'_file': a['spec'], 'id': a['id'], 'name': a['name'], 'parent': a['host'], 'bgm': th['bgm'],
            'map_audio': {'bgm': th['bgm'], 'bgs': th['bgs']},
            'field': th['field'],
            'tone': th['tone'],
            'metadata': {'Name': a['name'], 'Outdoor': False, 'ShowArea': True, 'BattleBack': th['bb'], 'SnapEdges': True},
            'biome': 'cave', 'encounter_step': 25}
    if th.get('fog'):
        head['fog'] = th['fog']
    write_spec_and_raw(L, a['id'], tid, head, events,
                       '# %d: %s - an optional side cave off map %d (GENERATED by mapgen/layouts/gen_optional_areas.py;\n'
                       '# Wave 4C arch=%d theme=%s tid=%d field=%s; keeps id, arrival (%d,%d) and way out (%d,%d)).\n'
                       % (a['id'], a['name'], a['host'], arch, th['p'], tid, th['field'], cx, ey - 1, cx, ey), start=arrive)
    return arrive


from cavekit import Cave, FLOOR, TER   # noqa: E402


# ==============================================================================
# OPT-4: 8 FLAGSHIP REGIONAL BESPOKE SIDE CAVES (1 PER KINGDOM)
# Keeps exact id, size, arrival cell, way out, and items; upgrades geometry to
# multi-tier 3-row cliffs, stone stairs, scenic regional pools/rails, wall lamps,
# rich regional props, and an atmospheric discovery lore marker.
# ==============================================================================
BESPOKE_CAVES = {
    519: {
        'tag': 'elowen_tidepool',
        'plaque_name': 'Windfall Cider Marker',
        'plaque_text': "WINDFALL ROW BURROW — Orchard pickers used to cool late cider casks beside the tidepool when autumn gales blew off the cove.",
        'solid_props': ['L_rock0', 'L_rock1', 'cv_xsea', 'cv_barn'],
        'big_stamps': ['cv_xsea2', 'L_stal', 'cv_lamp_on'],
        'decals': [(['L_fd0', 'L_fd1', 'L_fd2'], 5), (['L_rubble0', 'L_rubble1'], 3), (['cv_fung0', 'cv_fung1', 'cv_kelp0', 'cv_kelp1'], 4)],
        'wall_lamps': 5,
    },
    549: {
        'tag': 'borderland_mine',
        'plaque_name': 'Brinecut Tally Board',
        'plaque_text': "BRINECUT MINE HOLLOW — Salt-haulers' tally: 'Seven tubs to the mule-way; keep lanterns high where the brine seeps through the seam.'",
        'solid_props': ['L_rock0', 'L_rock1', 'cv_xsalt', 'cv_tools', 'cv_cart_salt', 'cv_cart'],
        'big_stamps': ['cv_post', 'cv_lamp_on', 'cv_saltblocks', 'L_stal'],
        'decals': [(['L_fd0', 'L_fd1', 'L_fd2'], 5), (['L_rubble0', 'L_rubble1'], 4), (['cv_chalkx'], 2)],
        'wall_lamps': 6,
    },
    567: {
        'tag': 'isenmar_icefall',
        'plaque_name': 'Gullcry Icefall Marker',
        'plaque_text': "GULLCRY ICEFALL — Sea-cliff meltwater freezes here in layered salt-glass curtains; the coastal gale hums through the upper vents.",
        'solid_props': ['S_rock0', 'S_rock1', 'cv_xblue', 'cv_xsalt'],
        'big_stamps': ['cv_xblue2', 'S_stal', 'cv_lamp_on'],
        'decals': [(['S_fd0', 'S_fd1', 'S_fd2'], 6), (['S_rubble0', 'S_rubble1'], 3), (['cv_fung0'], 1)],
        'wall_lamps': 6,
    },
    609: {
        'tag': 'ossaria_cistern',
        'plaque_name': 'Caravan Water-Mark',
        'plaque_text': "RIB ROAD DUNE GROTTO — Caravan chisel-mark in the sandstone: 'Drink before the bone-flats. Leave one lantern dry for the next driver.'",
        'solid_props': ['E_rock0', 'E_rock1', 'cv_tools', 'cv_nest'],
        'big_stamps': ['E_stal', 'cv_lamp_on', 'cv_drift'],
        'decals': [(['E_fd0', 'E_fd1', 'E_fd2'], 6), (['E_rubble0', 'E_rubble1'], 4), (['cv_guano'], 1)],
        'wall_lamps': 6,
    },
    643: {
        'tag': 'nadir_soot',
        'plaque_name': 'Soot Cellar Sump Ledger',
        'plaque_text': "MIASMA SOOT CELLAR — Old Nadir sump note: 'When the upper stacks belch black, the glow-caps down here bloom twice as bright.'",
        'solid_props': ['L_rock0', 'L_rock1', 'cv_tools', 'cv_cart'],
        'big_stamps': ['cv_pump', 'cv_lamp_on', 'cv_post', 'L_stal'],
        'decals': [(['L_fd0', 'L_fd1', 'L_fd2'], 4), (['L_rubble0', 'L_rubble1'], 3), (['cv_fung0', 'cv_fung1'], 6)],
        'wall_lamps': 6,
    },
    667: {
        'tag': 'ashkaar_slag',
        'plaque_name': 'Forgemaster Crucible Note',
        'plaque_text': "CINDERHORN SLAG GROTTO — Forgemasters cooled crucible slag in this basalt pocket; the magma vein below still keeps the stone warm.",
        'solid_props': ['L_rock0', 'L_rock1', 'cv_tools', 'cv_cart'],
        'big_stamps': ['L_stal', 'cv_lamp_on', 'cv_post'],
        'decals': [(['L_fd0', 'L_fd1', 'L_fd2'], 5), (['L_rubble0', 'L_rubble1'], 5), (['cv_chalkx'], 2)],
        'wall_lamps': 6,
    },
    722: {
        'tag': 'zenith_cable',
        'plaque_name': 'Zenith Transit Maintenance Plate',
        'plaque_text': "CLOUDSTAIR CABLE CUT — Zenith Transit Note: 'Counterweight anchor 4B. Inspect tension pins after mountain frost; watch the sump drop.'",
        'solid_props': ['L_rock0', 'L_rock1', 'cv_tools', 'cv_cart', 'cv_xblue'],
        'big_stamps': ['cv_pump', 'cv_lamp_on', 'cv_post', 'cv_xblue2'],
        'decals': [(['L_fd0', 'L_fd1', 'L_fd2'], 5), (['L_rubble0', 'L_rubble1'], 3), (['cv_chalkx'], 2)],
        'wall_lamps': 6,
    },
    782: {
        'tag': 'antumbra_veil',
        'plaque_name': 'Glass-Vein Resonance Stone',
        'plaque_text': "HINDMOOR VEIL HOLLOW — Pale veins of prism crystal thread the bedrock here, humming softly whenever a storm crosses the moor.",
        'solid_props': ['S_rock0', 'S_rock1', 'cv_xblue', 'cv_xsalt'],
        'big_stamps': ['cv_xrose2', 'cv_xblue2', 'S_stal', 'cv_lamp_on'],
        'decals': [(['S_fd0', 'S_fd1', 'S_fd2'], 6), (['S_rubble0', 'S_rubble1'], 3), (['cv_fung0', 'cv_fung1'], 2)],
        'wall_lamps': 6,
    },
}


def _place_bespoke_big_stamps(m, names, target_n, rng, avoid):
    """Safely stamp 1x2 / 2x2 cave landmarks on free floor cells without blocking corridors."""
    from rkit import STAMPS
    placed = []
    cand = list(m.floor_cells(free=True))
    rng.shuffle(cand)
    for x, y in cand:
        if len(placed) >= target_n:
            break
        nm = rng.choice(names)
        if nm not in STAMPS:
            continue
        st = STAMPS[nm]
        w, h = st['w'], st['h']
        if x + w > m.W - 3 or y + h > m.H - 3 or x < 3 or y < 4:
            continue
        ok = True
        for dy in range(h):
            for dx in range(w):
                cx, cy = x + dx, y + dy
                if (cx, cy) in avoid or (cx, cy) in m.keep_clear:
                    ok = False; break
                if m.cls[cy, cx] != '.' or m.cliff[cy, cx] or m.taken[cy, cx]:
                    ok = False; break
                if (cx, cy) in m.track:
                    ok = False; break
                if any(abs(cx - px) + abs(cy - py) <= 2 for px, py in placed):
                    ok = False; break
            if not ok:
                break
        if not ok:
            continue
        # Only place where adjacent cells stay generous (avoid plugging 2-wide corridors)
        open_nb = sum(1 for ox in range(-1, w + 1) for oy in range(-1, h + 1)
                      if m.inb(x + ox, y + oy) and m.cls[y + oy, x + ox] == '.' and not m.cliff[y + oy, x + ox] and not m.taken[y + oy, x + ox])
        if open_nb < w * h + 6:
            continue
        m.put(nm, x, y)
        placed.append((x, y))
    return placed


def _mount_wall_lamps(m, max_lamps, rng):
    """Mount glowing cv_walllamp sconces onto south-facing cliff face rows (k == 1)."""
    from rkit import P1
    faces = [(x, y) for (x, y), (kind, k, _h) in getattr(m, 'pieces', {}).items()
             if kind == 'row' and k == 1 and m.L[2, y, x] == 0 and m.inb(x, y + 2) and m.cls[y + 2, x] in '.bw']
    rng.shuffle(faces)
    placed = []
    for x, y in faces:
        if len(placed) >= max_lamps:
            break
        if any(abs(x - px) + abs(y - py) < 5 for px, py in placed):
            continue
        m.L[2, y, x] = P1('cv_walllamp')
        placed.append((x, y))


def _sculpt_bespoke_geometry(m, cfg, ax, ay):
    """Carve each kingdom's flagship grotto layout (3-row cliffs, raised north dais + flush stairs, pools/rails)."""
    W, H = m.W, m.H
    tag = cfg['tag']
    cx = ax

    # 1. Entry mouth + welcoming south vestibule around arrive (ax, ay) & exit (ax, ay+1)
    m.box(cx - 2, ay - 3, cx + 2, ay + 1, h=FLOOR, c='.')
    m.room(cx, ay - 3, 4.2, 2.8, h=FLOOR, c='.', rough=0.35, seed=1)

    # 2. Raised Northern Sanctuary Terrace (TER=2) with flush FLOOR immediately at ylip+1 (ZERO MASS gap!)
    if tag == 'elowen_tidepool':
        # Central tidepool lagoon surrounded by curving stone ring & sandbar causeway + raised north cider terrace
        m.room(cx, 13, 10.0, 5.5, h=FLOOR, c='.', rough=0.30, seed=2)
        m.room(6, 14, 3.2, 3.2, h=FLOOR, c='.', rough=0.30, seed=3)
        m.room(W - 7, 14, 3.2, 3.2, h=FLOOR, c='.', rough=0.30, seed=4)
        # Raised north terrace (y=4..7) with 3-row cliff drop y=7..9 -> stairs at cx-1..cx+1
        m.box(8, 4, W - 9, 7, h=TER, c='.')
        m.box(cx - 2, 7, cx + 2, 11, h=FLOOR, c='.')
        m.stairs(cx - 1, 7, w=3, n=3, c='.')
        # Scenic central Sea Cave tidepool + sandbar rim
        m.room(cx, 14, 4.2, 2.3, h=FLOOR, c='b', rough=0.25, seed=5)
        m.room(cx, 14, 2.8, 1.5, h=FLOOR, c='w', rough=0.20, seed=6)
        m.box(cx - 8, 10, cx + 8, 11, h=FLOOR, c='.')
        m.box(cx - 7, 17, cx + 7, 19, h=FLOOR, c='.')

    elif tag == 'borderland_mine':
        # Wide salt-mine main hall, west brine sump, east salt-seam gallery, raised north ore platform + minecart rails!
        m.room(cx, 22, 8.5, 4.5, h=FLOOR, c='.', rough=0.30, seed=2)
        m.room(8, 16, 4.2, 5.0, h=FLOOR, c='.', rough=0.28, seed=3)
        m.room(W - 9, 17, 4.5, 5.2, h=FLOOR, c='.', rough=0.28, seed=4)
        # Flush FLOOR from y=9 right under TER (y=4..8) so 3-row cliff sits at y=8..10 flush with stairs!
        m.box(8, 9, W - 9, 21, h=FLOOR, c='.')
        m.box(8, 4, W - 9, 8, h=TER, c='.')
        m.stairs(cx - 1, 8, w=3, n=3, c='.')
        # West brine sump pool & east shallow brine pocket
        m.room(8, 17, 2.5, 2.4, h=FLOOR, c='w', rough=0.20, seed=5)
        m.room(W - 8, 22, 2.0, 1.8, h=FLOOR, c='w', rough=0.20, seed=6)
        # Authentic minecart rail spur running from vestibule -> east seam -> north stair approach
        m.rails([(cx, 25), (cx, 16), (W - 10, 16)])
        m.rails([(cx, 16), (13, 16), (13, 13)])

    elif tag == 'isenmar_icefall':
        # Crescent Salt Lake frozen pool in center, twin curving crystal galleries, raised north glacial balcony
        m.room(cx, 18, 10.5, 5.0, h=FLOOR, c='.', rough=0.30, seed=2)
        m.room(7, 14, 3.8, 4.5, h=FLOOR, c='.', rough=0.30, seed=3)
        m.room(W - 8, 14, 3.8, 4.5, h=FLOOR, c='.', rough=0.30, seed=4)
        # Flush FLOOR from y=8 right under TER (y=4..7) so twin stairs cut cleanly through one 3-row frost cliff!
        m.box(7, 8, W - 8, 14, h=FLOOR, c='.')
        m.box(7, 4, W - 8, 7, h=TER, c='.')
        m.stairs(11, 7, w=3, n=3, c='.')
        m.stairs(W - 14, 7, w=3, n=3, c='.')
        # Central Salt Lake ice pool
        m.room(cx, 17, 4.8, 2.4, h=FLOOR, c='w', rough=0.22, seed=5)
        m.box(cx - 10, 21, cx + 10, 23, h=FLOOR, c='.')

    elif tag == 'ossaria_cistern':
        # Sweeping sandstone oasis cistern with warm sandstone central causeway + grand 4-wide stair to north sanctuary
        m.room(cx, 20, 12.5, 6.2, h=FLOOR, c='.', rough=0.28, seed=2)
        m.room(7, 16, 4.2, 5.0, h=FLOOR, c='.', rough=0.30, seed=3)
        m.room(W - 8, 16, 4.2, 5.0, h=FLOOR, c='.', rough=0.30, seed=4)
        # Flush FLOOR from y=9 right under TER (y=4..8)
        m.box(7, 9, W - 8, 15, h=FLOOR, c='.')
        m.box(9, 4, W - 10, 8, h=TER, c='.')
        m.stairs(cx - 2, 8, w=4, n=3, c='.')
        # Twin oasis pools separated by a warm sandstone walkway (c='.' harmonizes with Ossaria ochre!)
        m.room(cx - 5, 19, 3.0, 2.5, h=FLOOR, c='w', rough=0.20, seed=5)
        m.room(cx + 5, 19, 3.0, 2.5, h=FLOOR, c='w', rough=0.20, seed=6)
        m.box(cx - 1, 15, cx + 1, 24, h=FLOOR, c='.')
        m.box(cx - 10, 24, cx + 10, 26, h=FLOOR, c='.')

    elif tag == 'nadir_soot':
        # Asymmetric sunken sump basin on the west + raised northeast pump terrace (NO 90-deg box pools!)
        m.room(cx, 22, 9.5, 4.8, h=FLOOR, c='.', rough=0.34, seed=2)
        m.room(cx - 2, 15, 10.5, 5.2, h=FLOOR, c='.', rough=0.32, seed=3)
        m.box(cx - 2, 9, W - 7, 25, h=FLOOR, c='.')
        m.box(cx - 1, 4, W - 7, 8, h=TER, c='.')
        m.stairs(cx + 3, 8, w=3, n=3, c='.')
        # Organic curved sump pools (west main basin + southeast seepage pocket)
        m.room(9, 17, 3.6, 3.0, h=FLOOR, c='w', rough=0.35, seed=5)
        m.room(W - 9, 21, 2.4, 2.0, h=FLOOR, c='w', rough=0.32, seed=6)
        m.box(cx - 2, 11, cx + 2, 26, h=FLOOR, c='.')

    elif tag == 'ashkaar_slag':
        # Volcanic basalt gallery looping around a glowing organic PF Magma caldera + raised northwest forge ledge!
        m.room(cx, 17, 10.5, 6.0, h=FLOOR, c='.', rough=0.32, seed=2)
        m.box(5, 8, W - 6, 22, h=FLOOR, c='.')
        m.box(5, 4, cx + 3, 7, h=TER, c='.')
        m.stairs(cx - 3, 7, w=3, n=3, c='.')
        # Organic glowing PF Magma caldera pool (offset east) + deep volcanic vent pit!
        m.room(cx + 2, 16, 4.2, 2.6, h=FLOOR, c='w', rough=0.35, seed=5)
        m.room(8, 19, 2.4, 1.8, h=0, c='p', rough=0.28, seed=6)
        m.box(5, 10, W - 6, 12, h=FLOOR, c='.')
        m.box(cx - 2, 20, W - 6, 22, h=FLOOR, c='.')

    elif tag == 'zenith_cable':
        # Cable maintenance cut: curved granite vault, organic east coolant lagoon, rail spur, raised northwest winch deck
        m.room(cx, 16, 10.0, 5.8, h=FLOOR, c='.', rough=0.28, seed=2)
        m.box(6, 8, W - 7, 22, h=FLOOR, c='.')
        m.box(6, 4, cx + 4, 7, h=TER, c='.')
        m.stairs(cx - 2, 7, w=3, n=3, c='.')
        # Organic east coolant sump lagoon (NO rectangle!)
        m.room(W - 9, 16, 3.4, 2.8, h=FLOOR, c='w', rough=0.32, seed=5)
        # Clean service rail spur from south vestibule to west alcove
        m.rails([(cx, 22), (cx, 14), (8, 14)])

    elif tag == 'antumbra_veil':
        # Asymmetric crystal reflection crescent + curving luminous aisle + raised east prism gallery
        m.room(cx, 15, 11.5, 5.2, h=FLOOR, c='.', rough=0.34, seed=2)
        m.box(6, 7, W - 7, 19, h=FLOOR, c='.')
        m.box(cx - 2, 4, W - 8, 6, h=TER, c='.')
        m.stairs(cx + 1, 6, w=3, n=3, c='.')
        # Organic crystal reflection pools (offset west & southeast — breaks symmetry!)
        m.room(9, 14, 3.2, 2.4, h=FLOOR, c='w', rough=0.34, seed=5)
        m.room(W - 10, 17, 2.8, 2.0, h=FLOOR, c='w', rough=0.32, seed=6)
        m.box(cx - 2, 9, cx + 2, 21, h=FLOOR, c='.')

    # Protect outer rock frame so 3-row cliffs never clip map edges
    m.cls[:3, :] = 'x'; m.ht[:3, :] = 6
    m.cls[-2:, :] = 'x'; m.ht[-2:, :] = 6
    m.cls[:, :3] = 'x'; m.ht[:, :3] = 6
    m.cls[:, -3:] = 'x'; m.ht[:, -3:] = 6
    # Guarantee entry mouth & exit remain clean floor
    m.cls[ay - 2:ay + 2, cx - 1:cx + 2] = '.'
    m.ht[ay - 2:ay + 2, cx - 1:cx + 2] = FLOOR
    m.tidy(passes=2)


def build_bespoke(a):
    """Build one of the 8 flagship regional optional side caves with Prismfall v2 craftsmanship."""
    import io, contextlib
    from collections import deque
    W, H = a['size']
    th = pick_theme(a)
    tid = th.get('tid', TID57)
    cfg = BESPOKE_CAVES[a['id']]
    ax, ay = tuple(a['arrive'])
    cx, ey = ax, ay + 1
    rng = random.Random(a['seed'] + 777)

    m = Cave(W, H, cfg.get('p_override', th['p']), seed=a['seed'], pool=th['pool'], tid=tid)
    _sculpt_bespoke_geometry(m, cfg, ax, ay)
    m.plan_cliffs(rows=3)

    # Protect arrival, exit, stair aprons, and discovery plaque cell from props
    plaque_pt = (ax - 2, ay - 1) if m.cls[ay - 1, ax - 2] == '.' and not m.cliff[ay - 1, ax - 2] else (ax + 2, ay - 1)
    keep = {(ax, ay), (cx, ey), (ax, ay - 1), (ax - 1, ay), (ax + 1, ay), plaque_pt}
    for sx, sy, sw, sn in m.stairs_at:
        for yy in range(sy - 1, sy + sn + 2):
            for xx in range(sx - 1, sx + sw + 1):
                keep.add((xx, yy))
    m.keep_clear |= keep

    # Place rich regional props & 1x2 / 2x2 landmark stamps BEFORE paint()
    m.solid_props(cfg['solid_props'], n=14, near_wall=True, seed=a['seed'] + 11, avoid=keep)
    _place_bespoke_big_stamps(m, cfg['big_stamps'], target_n=6, rng=rng, avoid=keep)

    # Paint ground, autotiles (regional pool/Magma!), floor patches, 3-row cliffs, tracks, stairs, stamps, wall-foot AO shadows
    m.paint()
    m.dress(n=18, groups=cfg['decals'], seed=a['seed'] + 23, avoid=keep)
    _mount_wall_lamps(m, cfg['wall_lamps'], rng)

    L = RC.resolve(m.L, tid).astype(np.int32)
    T = L.copy(); fix_autotiles_single_layer(T)
    with contextlib.redirect_stdout(io.StringIO()):
        seen = verify_4bit_bfs(T, tid, [], (ax, ay), [], f"bespoke_{a['id']}")
    assert (cx, ey) in seen, f"bespoke {a['id']}: exit {(cx, ey)} unreachable"

    # Choose a reachable plaque tile near arrival (adjacent to seen so player can inspect it!)
    if plaque_pt not in seen:
        plaque_pt = min((c for c in seen if c not in {(ax, ay), (cx, ey)} and 2 <= abs(c[0] - ax) + abs(c[1] - ay) <= 4),
                        key=lambda c: abs(c[0] - ax) + abs(c[1] - ay))

    # Place all 3 item balls cleanly: guarantee 1 on the raised terrace (TER) and 2 in far alcoves!
    dist = {(ax, ay): 0}; q = deque([(ax, ay)])
    while q:
        x, y = q.popleft()
        for nb in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if nb in seen and nb not in dist:
                dist[nb] = dist[(x, y)] + 1; q.append(nb)
    base = pieces(seen)
    spots = []
    ter_cands = [c for c in sorted(dist, key=lambda c: (-dist[c], c))
                 if m.ht[c[1], c[0]] == TER and c != plaque_pt
                 and sum((c[0] + dx, c[1] + dy) in seen for dx in (-1, 0, 1) for dy in (-1, 0, 1)) >= 6
                 and pieces(seen - {c}) == base]
    if ter_cands:
        spots.append(ter_cands[0])
    for c in sorted(dist, key=lambda c: (-dist[c], c)):
        if len(spots) == len(a['items']):
            break
        if c in spots or c == plaque_pt or c in {(ax, ay), (cx, ey)} or dist[c] < 7:
            continue
        if sum((c[0] + dx, c[1] + dy) in seen for dx in (-1, 0, 1) for dy in (-1, 0, 1)) < 6:
            continue
        if any(abs(c[0] - p[0]) + abs(c[1] - p[1]) < 7 for p in spots):
            continue
        if pieces(seen - set(spots) - {c}) != base:
            continue
        spots.append(c)
    assert len(spots) == len(a['items']), f"bespoke {a['id']}: only placed {len(spots)}/{len(a['items'])} items"

    hx, hy = a['door']
    out = ('pbSEPlay("Door exit", 80, 100) rescue nil\n'
           'pbFadeOutIn do\n'
           '  $game_temp.player_new_map_id = %d\n'
           '  $game_temp.player_new_x = %d\n'
           '  $game_temp.player_new_y = %d\n'
           '  $game_temp.player_new_direction = 2\n'
           '  $scene.transfer_player\n'
           'end' % (a['host'], hx, hy + 1))
    events = [
        {'type': 'event', 'name': 'OA way out', 'at': [cx, ey],
         'pages': [{'trigger': 'touch', 'move': 'fixed', 'through': True, 'commands': [{'script': out}]}]},
        {'type': 'sign', 'name': cfg['plaque_name'], 'at': [plaque_pt[0], plaque_pt[1]],
         'post': True, 'text': cfg['plaque_text']},
    ]
    for i, ((x, y), (item, _n)) in enumerate(zip(spots, a['items'])):
        events.append({'type': 'item', 'at': [x, y], 'item': item, 'name': 'OA item %d' % (i + 1)})

    head = {'_file': a['spec'], 'id': a['id'], 'name': a['name'], 'parent': a['host'], 'bgm': th['bgm'],
            'map_audio': {'bgm': th['bgm'], 'bgs': th['bgs']},
            'field': th['field'],
            'tone': th['tone'],
            'metadata': {'Name': a['name'], 'Outdoor': False, 'ShowArea': True, 'BattleBack': th['bb'], 'SnapEdges': True},
            'biome': 'cave', 'encounter_step': 25}
    if th.get('fog'):
        head['fog'] = th['fog']
    write_spec_and_raw(L, a['id'], tid, head, events,
                       '# %d: %s - BESPOKE flagship optional side cave off map %d (mapgen/layouts/gen_optional_areas.py;\n'
                       '# Wave 4C Prismfall v2 grotto: 3-row cliffs, asymmetric terrace + stairs, organic pool/Magma, fog/tone; arrival (%d,%d)).\n'
                       % (a['id'], a['name'], a['host'], ax, ay), start=(ax, ay))
    return (ax, ay)


def main():
    areas = (yaml.safe_load(open(SRC, encoding='utf-8')) or {}).get('areas') or []
    want = {int(x) for x in sys.argv[1:]}
    n = 0
    changed_arrive = False
    for a in areas:
        if want and a['id'] not in want: continue
        if glob.glob(os.path.join(HERE, 'natural', 'drawn', '*_%d.py' % a['id'])): print('%d is drawn by hand now: left alone' % a['id']); continue
        arrive = build_bespoke(a) if a['id'] in BESPOKE_CAVES else build(a)
        if a.get('arrive') != list(arrive):
            a['arrive'] = list(arrive)
            changed_arrive = True
        n += 1
    # Only rewrite optional_areas.yaml when an arrival cell actually moved (keeps diffs clean!)
    if changed_arrive:
        text = open(SRC, encoding='utf-8').read()
        head = ''.join(l for l in text.splitlines(True) if l.startswith('#'))

        class D(yaml.SafeDumper):
            def ignore_aliases(self, _d): return True
        open(SRC, 'w', encoding='utf-8').write(head + yaml.dump({'areas': areas}, Dumper=D, sort_keys=False, allow_unicode=True, width=150))
    print('gen_optional_areas: %d caves' % n)


if __name__ == '__main__':
    main()
