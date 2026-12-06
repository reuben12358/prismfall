#!/usr/bin/env python3
"""layouts/ironreach_shafts.py - Claude-owned (2026-12-04): the two Ironreach rooms story/27 (Chapter 9) names that had
no map, drawn on Tileset 57 (Gemini's Iron Pit palette, layouts/ironreach_town.py) so they sit with 263:

  264 The Reliquary        (31x24) the Pit's upper ring: the Fist Plate's plinth on a red runner under the Conclave
                           banners, scaffolding on the west side, the Meridian service lift in the east wall, the gallery
                           edge (a balustrade) to the south-west; the stair down to 263's east gallery.
  265 The Old Aurel Shafts (30x24) the old mine shafts between Kaito's gym (270) and the Conclave galleries (263):
                           timber props, ore carts, crates, braziers; the gym stair (south) and the shaft stair up (north).

Tiles and exits only (the story events are mapgen/layouts/story_ch9.py's). Writes mapgen/data/raw/{264,265}.npy and
mapgen/specs/{264_the_reliquary,265_old_aurel_shafts}.yaml. A visual pass is queued for Gemini (REFINE_QUEUE).
    python3 -I mapgen/layouts/ironreach_shafts.py && python3 -I mapgen/layouts/story_ch9.py"""
import os, random
import numpy as np
import yaml

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = np.load(os.path.join(HERE, 'data', 'raw', '263.npy'))   # the Iron Pit: the palette these rooms are cut from

FLOOR = [23700, 23701, 23702, 23703]
VOID, DARK_A, DARK_B = 23710, 23708, 23707
TOP_ROCK, TOP_FACE = 23780, 23782                               # 263's north wall (rows 0-1)
LEFT_EDGE, RIGHT_EDGE, BOTTOM_EDGE = 23794, 23793, 23791
POST_TOP, POST_BASE = 23917, 23918                              # a timber prop (263's posts)
CRATE_TOP, CRATE_BASE = (19413, 19414), (19411, 19412)
BRAZIER_TOP, BRAZIER_BASE = 19229, 19230
STAIR = (20196, 20198, 20200)


def room(w, h, seed):
    rnd = random.Random(seed)
    a = np.zeros((3, h, w), dtype=np.int16)
    a[0, :, :] = VOID
    for y in range(1, h - 1):
        for x in range(1, w - 1):
            a[0, y, x] = rnd.choice(FLOOR)
    for x in range(1, w - 1):
        a[0, 0, x] = DARK_B if x % 3 else DARK_A
        a[1, 0, x] = TOP_ROCK
        a[1, 1, x] = TOP_FACE
        a[0, h - 2, x] = DARK_B
        a[1, h - 2, x] = BOTTOM_EDGE
        a[0, h - 1, x] = VOID
    for y in range(1, h - 2):
        a[0, y, 1] = DARK_A; a[1, y, 1] = LEFT_EDGE
        a[0, y, w - 2] = DARK_A; a[1, y, w - 2] = RIGHT_EDGE
    return a


def post(a, x, y):
    a[2, y - 1, x] = POST_TOP; a[1, y, x] = POST_BASE


def crates(a, x, y):
    a[2, y - 1, x], a[2, y - 1, x + 1] = CRATE_TOP
    a[1, y, x], a[1, y, x + 1] = CRATE_BASE


def brazier(a, x, y):
    a[2, y - 1, x] = BRAZIER_TOP; a[1, y, x] = BRAZIER_BASE


def stair(a, x0, rows, opening=True):
    """a three-wide stair (263's dais stair) at x0..x0+2 on the given rows, cut through the wall"""
    for y in rows:
        for i, t in enumerate(STAIR):
            a[0, y, x0 + i] = FLOOR[1]
            a[1, y, x0 + i] = 0
            a[2, y, x0 + i] = t


def paste(a, src_rect, dst_xy, layers=(1, 2)):
    sx, sy, w, h = src_rect
    dx, dy = dst_xy
    for L in layers:
        a[L, dy:dy + h, dx:dx + w] = SRC[L, sy:sy + h, sx:sx + w]


def shafts():
    a = room(30, 24, 265)
    stair(a, 14, (0, 1))                                        # up to the Conclave galleries
    stair(a, 14, (21, 22))                                      # down to Kaito's gym
    for x, y in ((6, 6), (6, 12), (6, 17), (23, 6), (23, 12), (23, 17), (11, 9), (18, 9), (11, 15), (18, 15),
                 (3, 9), (26, 14)):
        post(a, x, y)
    crates(a, 3, 4); crates(a, 24, 20); crates(a, 3, 20); crates(a, 25, 4)
    for x, y in ((12, 3), (18, 3), (12, 20), (18, 20)):
        brazier(a, x, y)
    return a


def reliquary():
    a = room(31, 24, 264)
    paste(a, (10, 2, 21, 2), (5, 2))                            # the Conclave's banners and rods along the north wall
    paste(a, (19, 4, 3, 4), (14, 7), layers=(1,))              # the red runner and the Plate's sigil under the plinth
    paste(a, (10, 6, 9, 2), (3, 18))                            # the gallery edge: the balustrade over the Pit
    stair(a, 14, (21, 22))                                      # down to 263's east gallery
    for x, y in ((3, 7), (6, 7), (3, 10), (6, 10)):            # the scaffolding on the west side of the ring
        post(a, x, y)
    crates(a, 4, 11)
    for x, y in ((11, 8), (19, 8), (11, 15), (19, 15)):
        brazier(a, x, y)
    return a


def warp(name, x, y, to, d):
    return {'type': 'warp', 'name': name, 'at': [x, y], 'to': {'map': to[0], 'x': to[1], 'y': to[2], 'dir': d},
            'se': 'Door exit'}


SPECS = {
    265: dict(file='265_old_aurel_shafts.yaml', name='The Old Aurel Shafts', parent=260, bgm='Cave', field='CAVE',
              tone=[-24, -22, -10, 30], build=shafts,
              events=[warp('Shaft stair up %d' % x, x, 0, (263, 3, 11), 'down') for x in (14, 15, 16)] +
                     [warp('Gym stair down %d' % x, x, 22, (270, 10, 14), 'up') for x in (14, 15, 16)]),
    264: dict(file='264_the_reliquary.yaml', name='The Reliquary', parent=263, bgm='Cave', field='COLOSSEUM',
              tone=[-10, -14, -8, 12], build=reliquary,
              events=[warp('Ring stair down %d' % x, x, 22, (263, 36, 11), 'down') for x in (14, 15, 16)]),
}


def main():
    # SUPERSEDED 2026-12-05: Gemini's layouts/story_places_v2.py owns 264 and 265 now (commit 8d62c7ea; same event
    # names, exits and walkable cells). Running this would overwrite its dressing. Kept for reference only.
    raise SystemExit('ironreach_shafts.py is superseded by layouts/story_places_v2.py (264, 265): not run')
    for mid, s in SPECS.items():
        a = s['build']()
        np.save(os.path.join(HERE, 'data', 'raw', '%d.npy' % mid), a)
        head = ('# GENERATED by mapgen/layouts/ironreach_shafts.py (Claude, Ch9): %s. Story events: layouts/story_ch9.py.\n'
                '# Edit the layout script, not this file.\n' % s['name'])
        doc = {'id': mid, 'name': s['name'], 'parent': s['parent'], 'bgm': s['bgm'], 'field': s['field'],
               'map_audio': {'bgm': 'Route - Nadir', 'bgs': 'Drip - Nadir', 'bgs_volume': 30, 'rain': False},
               'tone': s['tone'], 'metadata': None, 'biome': 'interior', 'tileset': 57, 'raw': 'data/raw/%d.npy' % mid}
        body = yaml.safe_dump(doc, sort_keys=False, allow_unicode=True, width=150)
        body += yaml.safe_dump({'events': s['events']}, sort_keys=False, allow_unicode=True, width=150)
        path = os.path.join(HERE, 'specs', s['file'])
        old = open(path, encoding='utf-8').read() if os.path.exists(path) else ''
        if old and 'story: ch9' in old:
            # keep the story layer's events (story_ch9.py upserts them by name): only the tiles and exits are ours here
            keep = yaml.safe_load(old).get('events') or []
            names = {e['name'] for e in s['events']}
            evs = s['events'] + [e for e in keep if e.get('name') not in names]
            body = yaml.safe_dump(doc, sort_keys=False, allow_unicode=True, width=150)
            body += yaml.safe_dump({'events': evs}, sort_keys=False, allow_unicode=True, width=150)
        open(path, 'w', encoding='utf-8').write(head + body)
        print('map %d: %dx%d, %d exits -> specs/%s' % (mid, a.shape[2], a.shape[1], len(s['events']), s['file']))


if __name__ == '__main__':
    main()
