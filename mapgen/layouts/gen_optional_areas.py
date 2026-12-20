#!/usr/bin/env python3
"""The optional areas' caves (design/content/optional_areas.yaml, planned by tools/content/plan_areas.py; Claude, 2026-12-20).

Procedural stand-ins on tileset 57 (the cave kit, painted the way extra_puzzles.py's _cave_grid_room paints Gemini's
X rooms): three to five chambers joined by galleries, the way out at the south, an item ball in each far chamber, the
host's wild Pokemon (pbs/encounters.txt). Every map is checked by reboot_new_maps.write_spec_and_raw (walkable, every
event reachable from the arrival). Gemini owns the art: redraw any of these, keeping the id, the arrival and the way out.

    python3 -I layouts/gen_optional_areas.py [ids...]
"""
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


# Kingdom-specific biome themes for the 160 optional side caves (verified TID57 palettes, fields, and BGM/BGS!)
KINGDOM_THEME = {
    'Elowen':     dict(p='L', pool='Sea Cave',  field='CAVE',             bgm='Dungeon - Cave',  bgs='Drip - Nadir',       bb='cave'),
    'Isenmar':    dict(p='S', pool='Salt Lake', field='FROZEN_LAKE',      bgm='Dungeon - Cave',  bgs='Wind - Isenmar',     bb='ice'),
    'Zenith':     dict(p='L', pool='Cave Pool', field='FACTORY',          bgm='Dungeon - Deep',  bgs='Machinery - Zenith', bb='cave'),
    'Ossaria':    dict(p='E', pool='Cave Pool', field='DESERT',           bgm='Dungeon - Ruins', bgs='',                   bb='rocky'),
    'Ashkaar':    dict(p='L', pool='Magma',     field='VOLCANIC',         bgm='Dungeon - Deep',  bgs='Lava - Ashkaar',     bb='cave'),
    'Nadir':      dict(p='L', pool='Cave Pool', field='SWAMP',            bgm='Dungeon - Deep',  bgs='Drip - Nadir',       bb='cave'),
    'Antumbra':   dict(p='S', pool='Cave Pool', field='CRYSTAL_CAVERN',   bgm='Mood - Mystery',  bgs='Glassfall Bleed',    bb='cave'),
    'Crownhaven': dict(p='E', pool='Cave Pool', field='HOLLOW_CATHEDRAL', bgm='Dungeon - Ruins', bgs='Drip - Nadir',       bb='cave'),
}


def pick_theme(a):
    k_str = a.get('kingdom') or 'Elowen'
    for k in KINGDOM_THEME:
        if k in k_str:
            return KINGDOM_THEME[k]
    return KINGDOM_THEME['Elowen']


def build(a):
    W, H = a['size']
    th = pick_theme(a)
    import io, contextlib
    for attempt in range(30):
        mask, rooms, (cx, ey) = carve(W, H, a['seed'] + attempt * 101)
        arrive = (cx, ey - 1)
        m = Cave(W, H, th['p'], seed=a['seed'] + attempt, pool=th['pool'])
        for y in range(H):
            for x in range(W):
                if mask[y, x]: m.cls[y, x] = '.'; m.ht[y, x] = FLOOR
        m.plan_cliffs(rows=2)
        m.patches()
        m.paint()
        m.dress(n=10, seed=a['seed'] + attempt, avoid={arrive, (cx, ey)})
        m.shadows()
        L = RC.resolve(m.L, TID57).astype(np.int32)
        T = L.copy(); fix_autotiles_single_layer(T)
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                seen = verify_4bit_bfs(T, TID57, [], arrive, [], 'probe')
        except AssertionError:
            continue
        if (cx, ey) not in seen or len(seen) < 120: continue
        # items: roomy cells far from the arrival whose taking splits nothing, six or more steps apart
        from collections import deque
        dist = {arrive: 0}; q = deque([arrive])
        while q:
            x, y = q.popleft()
            for nb in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if nb in seen and nb not in dist: dist[nb] = dist[(x, y)] + 1; q.append(nb)
        base = pieces(seen)
        spots = []
        for c in sorted(dist, key=lambda c: (-dist[c], c)):
            if len(spots) == len(a['items']): break
            if dist[c] < 8 or sum((c[0] + dx, c[1] + dy) in seen for dx in (-1, 0, 1) for dy in (-1, 0, 1)) < 7: continue
            if any(abs(c[0] - p[0]) + abs(c[1] - p[1]) < 6 for p in spots): continue
            if pieces(seen - set(spots) - {c}) != base: continue
            spots.append(c)
        if len(spots) == len(a['items']): break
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
    for i, ((x, y), (item, _n)) in enumerate(zip(spots, a['items'])):   # one ball each (Essentials item balls hold one)
        events.append({'type': 'item', 'at': [x, y], 'item': item, 'name': 'OA item %d' % (i + 1)})
    head = {'_file': a['spec'], 'id': a['id'], 'name': a['name'], 'parent': a['host'], 'bgm': th['bgm'],
            'map_audio': {'bgm': th['bgm'], 'bgs': th['bgs']},
            'field': th['field'],
            'metadata': {'Name': a['name'], 'Outdoor': False, 'ShowArea': True, 'BattleBack': th['bb'], 'SnapEdges': True},
            'biome': 'cave', 'encounter_step': 25}
    write_spec_and_raw(L, a['id'], TID57, head, events,
                       '# %d: %s - an optional side cave off map %d (GENERATED by mapgen/layouts/gen_optional_areas.py;\n'
                       '# regional theme=%s field=%s; keeps id, arrival (%d,%d) and way out (%d,%d)).\n'
                       % (a['id'], a['name'], a['host'], th['p'], th['field'], cx, ey - 1, cx, ey), start=arrive)
    return arrive


def main():
    areas = (yaml.safe_load(open(SRC, encoding='utf-8')) or {}).get('areas') or []
    want = {int(x) for x in sys.argv[1:]}
    n = 0
    for a in areas:
        if want and a['id'] not in want: continue
        arrive = build(a)
        if a.get('arrive') != list(arrive): a['arrive'] = list(arrive)
        n += 1
    # the arrival cells go back into the plan (the host's way in sends the player there)
    text = open(SRC, encoding='utf-8').read()
    head = ''.join(l for l in text.splitlines(True) if l.startswith('#'))

    class D(yaml.SafeDumper):
        def ignore_aliases(self, _d): return True
    open(SRC, 'w', encoding='utf-8').write(head + yaml.dump({'areas': areas}, Dumper=D, sort_keys=False, allow_unicode=True, width=150))
    print('gen_optional_areas: %d caves' % n)


if __name__ == '__main__':
    main()
