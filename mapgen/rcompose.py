#!/usr/bin/env python3
"""rcompose.py - the Rejuvenation-family composite sheet "PF Rejuv" and the tilesets that use it (MAPGEN 2h).

One tall sheet = whole sheets from the downloaded games appended in a FIXED order (new parts only ever go at the end,
so ids never move).  Several tileset ids share the sheet, each with its own 7 autotiles, exactly as Rejuvenation
itself does (its tilesets 62/85/21 share `Goldenleaf Forrest`).
  composite id = part offset + (source id - 384)
Passages / priorities / terrain tags come from each part's source Tilesets.rxdata (safe parser). Terrain tags 17+ use
these games' numbering (Scripts/Field.rb) and are remapped with TAG_REMAP_GAMES (GAMES_READY.md).
Autotiles are copied with a prefix ("RJ ", "RB ") so they can never overwrite a project's stock `Sea.png` etc.

Virtual autotile ids: layouts and learned tables refer to an autotile by its source name, never by slot. A virtual id
is VBASE + 48 * index-in-AUTOS + shape; `resolve(layers, tileset_id)` turns them into that tileset's slot ids.

    python3 -I rcompose.py          # writes the sheet, autotile copies, registers ids 50-53, data/rj_compose.json"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
import rmarshal as M
import rref as RR
Image.MAX_IMAGE_PIXELS = None
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(os.path.dirname(HERE), 'maps_out')
REG = os.path.join(OUT, 'tilesets_prismfall.json')
SHEET = 'PF Rejuv'
TAG_REMAP_GAMES = {17: 0, 18: 16, 19: 0, 20: 0, 21: 0, 22: 0, 23: 0, 24: 3, 25: 3, 26: 0, 27: 0, 28: 0, 29: 5}

# (key, game, source tileset id for passages, sheet file).  APPEND ONLY.
PARTS = [('gl', 'rejuvenation', 62, 'Goldenleaf Forrest'),
         ('sh', 'rejuvenation', 126, 'Sheridan_2'),
         ('ak', 'rejuvenation', 211, 'Route 4'),
         ('kf', 'rejuvenation', 93, 'Kristiline Town (Frozen)'),
         ('rb4', 'reborn', 43, 'Route4'),
         ('ap', 'rejuvenation', 2, 'Aevium Past'),
         ('pf', None, None, None)]          # Prismfall custom pieces (rj_custom.png, built by rcustom.py)
CUSTOM_ROWS = 1400         # the pf part is the last part, so growing it moves no id (builder 7: 300 -> 400; builder 8: -> 800; builder 15: -> 1400)

# every autotile any PF Rejuv tileset may use: (game, source tileset whose passages it takes, source name)
AUTOS = [('rejuvenation', 126, 'Sea(Grass)'), ('rejuvenation', 126, 'DirtDark'), ('rejuvenation', 127, 'Dirt'),
         ('rejuvenation', 62, 'Gravel(G)'), ('rejuvenation', 62, 'Sea'), ('rejuvenation', 126, 'Waterfall crest'),
         ('rejuvenation', 126, 'Waterfall'), ('rejuvenation', 126, 'Waterfall bottom'), ('rejuvenation', 211, 'Ocean'),
         ('rejuvenation', 211, 'Sand shore_2'), ('rejuvenation', 211, 'Sea deep'), ('rejuvenation', 211, 'Dirt Route 4'),
         ('rejuvenation', 211, 'stillwaterr4'), ('rejuvenation', 93, 'KristilineWatersFrozen'),
         ('rejuvenation', 93, 'KristilineDirt'), ('rejuvenation', 93, 'Ocean(Terajuma)_2'),
         ('rejuvenation', 93, 'Sand shore(Terajuma)'), ('rejuvenation', 93, 'Waterfall crest (T)'),
         ('rejuvenation', 93, 'Waterfall (1)'), ('rejuvenation', 93, 'Waterfall bottom (T)'),
         ('reborn', 43, 'Still water grey'), ('reborn', 43, 'Still water snow'), ('rejuvenation', 62, 'Still water'),
         ('rejuvenation', 2, 'White path2'), ('rejuvenation', 7, 'Sand shore'),
         ('rejuvenation', 2, 'Hoenn Sea'), ('rejuvenation', 7, 'Dirt Route 5'), ('rejuvenation', 2, 'Still water - Copy'),
         ('pf', 62, 'Gravel Spring'), ('pf', 95, 'Packed Snow'), ('pf', 43, 'Frozen Pond'),
         ('pf', 75, 'Saltmere Cobbles'), ('pf', None, 'Saltmere Flags'),           # map builder 8 (tileset 55)
         ('pf', 43, 'Salt Lake'), ('pf', 43, 'Sea Cave'), ('pf', 43, 'Cave Pool'),   # map builder 13 (tileset 57)
         ('pf', 43, 'Lock Water'),                                                     # map builder 13 (tileset 58, Gym 3)
         ('pf', 43, 'Magma'),                                                          # Ch8 Tap Chamber (tileset 61)
         ('pf', None, 'Stream'), ('pf', None, 'Stream Crest'), ('pf', None, 'Stream Fall'), ('pf', None, 'Stream Foot'),   # tools/art/calm_water.py (tileset 62)
         ('pf', None, 'Copper'), ('pf', None, 'Copper Fall')]                                 # and a stream that runs off copper (tileset 63)


def _ice(x, y):
    """16-periodic ice texture on the 16-px logical grid (deepened V=78..84% so it separates >=14% below snow!)."""
    return (196, 226, 246) if ((x // 2) + (y // 2)) % 8 < 2 else (126, 178, 218)


def _ripple_fn(body, hi, lo):
    """16-periodic 2x pixel-art water shimmer (matches RJ Ocean stdL=5.5..7.5, safe under RMXP quarter-tile assembly)."""
    def _f(x, y):
        lx, ly = (x // 2) % 16, (y // 2) % 16
        if (ly in (3, 11) and (lx + (ly // 8) * 7) % 16 in (2, 3, 4, 5)) or (ly == 7 and lx in (10, 11, 12)):
            return hi
        if (ly in (4, 12) and (lx + (ly // 8) * 7) % 16 in (3, 4, 5)) or (ly == 8 and lx in (11, 12)):
            return lo
        if (lx + ly * 3) % 11 == 0:
            return lo
        return body
    return _f


def _magma_fn(x, y):
    """16-periodic volcanic basalt-crust + molten magma fissures (replaces flat 1-color orange rectangle!)."""
    lx, ly = (x // 2) % 16, (y // 2) % 16
    # Cooling basalt crust islands (dark volcanic maroon-charcoal)
    d1 = ((lx - 4) ** 2 + (ly - 4) ** 2)
    d2 = ((lx - 12) ** 2 + (ly - 11) ** 2)
    if d1 <= 5 or d2 <= 6:
        return (108, 32, 22) if (d1 <= 2 or d2 <= 3) else (154, 46, 22)
    # Incandescent fissure veins weaving between crust islands
    if (lx + ly) % 16 in (0, 1) or (lx - ly) % 16 == 8:
        return (252, 192, 74) if ((lx + ly) % 4 == 0) else (244, 134, 38)
    return (214, 78, 24)


DERIVED = {'Gravel Spring': ('rejuvenation', 'Gravel(G)', {(213, 184, 68): (94, 132, 58), (173, 133, 72): (72, 110, 46)}, {}),
           'Packed Snow': ('rejuvenation', 'Terajuma DirtSnow',
                           {(123, 134, 142): (208, 218, 232), (88, 105, 121): (172, 188, 212), (84, 105, 120): (172, 188, 212),
                            (132, 151, 159): (192, 206, 226), (92, 109, 122): (180, 196, 218), (170, 170, 197): (198, 210, 228)}, {}),
           'Frozen Pond': ('reborn', 'Still water snow',
                           {(48, 96, 160): (96, 148, 194), (63, 66, 80): (102, 126, 168), (92, 94, 102): (138, 158, 196),
                            (120, 121, 130): (172, 188, 218), (155, 156, 166): (198, 210, 230), (183, 185, 195): (214, 222, 238),
                            (230, 233, 234): (226, 234, 244)},
                           {'fn': {(96, 160, 216): _ice}, 'tag': 12, 'pas': 0})}
# Wave 0B: Calm Saltmere Cobbles (stdL 37.5 -> 11.5) & Flags (S 30% -> 18%), replacing neon teal-mint verges with true SH_GRASS!
DERIVED['Saltmere Cobbles'] = ('rejuvenation', 'CobblestoneGrass',
                               {(92, 95, 102): (96, 92, 90), (114, 117, 126): (112, 108, 104), (129, 133, 141): (126, 122, 116),
                                (143, 146, 153): (138, 134, 126), (169, 172, 177): (150, 146, 138),
                                (86, 149, 148): (86, 128, 52), (112, 192, 191): (104, 146, 64), (140, 202, 217): (122, 162, 78)}, {})
DERIVED['Saltmere Flags'] = ('rejuvenation', 'Brick path',
                             {(216, 224, 224): (186, 176, 158), (224, 232, 232): (196, 186, 168), (192, 200, 208): (172, 162, 144),
                              (168, 184, 200): (152, 142, 126)}, {})
_SWG = {'water': (96, 160, 216), 'deep': (48, 96, 160), 'r0': (63, 66, 80), 'r1': (92, 94, 102), 'r2': (120, 121, 130),
        'r3': (155, 156, 166), 'r4': (183, 185, 195), 'green': (66, 138, 77)}
def _cave_water(water, deep, r0, r1, r2, r3, r4, ground):
    return {_SWG['water']: water, _SWG['deep']: deep, _SWG['r0']: r0, _SWG['r1']: r1, _SWG['r2']: r2, _SWG['r3']: r3,
            _SWG['r4']: r4, _SWG['green']: ground}
DERIVED['Salt Lake'] = ('reborn', 'Still water grey', _cave_water((118, 186, 182), (82, 148, 154), (146, 114, 124), (182, 164, 172),
                        (204, 194, 198), (218, 212, 212), (228, 224, 222), (136, 124, 116)),
                        {'fn': {_SWG['water']: _ripple_fn((118, 186, 182), (148, 208, 202), (90, 156, 158))}, 'tag': 6})
DERIVED['Sea Cave'] = ('reborn', 'Still water grey', _cave_water((48, 116, 128), (30, 82, 98), (28, 34, 50), (48, 58, 78),
                       (72, 86, 108), (100, 116, 138), (134, 150, 170), (98, 98, 98)),
                       {'fn': {_SWG['water']: _ripple_fn((48, 116, 128), (74, 146, 156), (34, 92, 106))}, 'tag': 7})
DERIVED['Cave Pool'] = ('reborn', 'Still water grey', _cave_water((70, 120, 150), (40, 76, 108), (58, 38, 34), (90, 62, 48),
                        (122, 88, 64), (154, 118, 84), (186, 152, 108), (128, 102, 78)),
                        {'fn': {_SWG['water']: _ripple_fn((70, 120, 150), (98, 148, 176), (50, 96, 126))}, 'tag': 6})
DERIVED['Lock Water'] = ('reborn', 'Still water grey', _cave_water((40, 74, 108), (26, 52, 84), (52, 56, 70), (66, 70, 84),
                         (92, 98, 114), (116, 122, 138), (146, 152, 166), (92, 98, 114)),
                         {'fn': {_SWG['water']: _ripple_fn((40, 74, 108), (62, 102, 138), (28, 56, 86))}, 'tag': 0, 'pas': 15})
DERIVED['Magma'] = ('reborn', 'Still water grey', _cave_water((214, 78, 24), (148, 42, 20), (30, 24, 26), (48, 38, 38),
                    (68, 54, 50), (92, 72, 62), (118, 94, 78), (82, 64, 52)),
                    {'fn': {_SWG['water']: _magma_fn}, 'tag': 0, 'pas': 15})
VBASE = 100000
# v21.1 terrain tags for water autotiles these games leave at 0 (they script surfing differently): 5 DeepWater,
# 6 StillWater, 7 Water, 8 Waterfall, 9 WaterfallCrest.  Fishing and surfing need them.
AUTO_TAG = {'Sea(Grass)': 7, 'Sea': 7, 'Ocean': 7, 'Sea deep': 5, 'Hoenn Sea': 7, 'Ocean(Terajuma)_2': 7,
            'Still water': 6, 'Still water - Copy': 6, 'stillwaterr4': 6, 'Still water grey': 6, 'Still water snow': 6,
            'Waterfall': 8, 'Waterfall (1)': 8, 'Waterfall crest': 9, 'Waterfall crest (T)': 9, 'Waterfall bottom': 7,
            'Waterfall bottom (T)': 7, 'Stream': 7, 'Stream Fall': 8, 'Stream Crest': 9, 'Stream Foot': 7,
            'Copper': 7, 'Copper Fall': 8}
PREFIX = {'rejuvenation': 'RJ ', 'reborn': 'RB ', 'pf': 'PF '}
# tileset id -> (name, autotile keys (game, name), biome note).  The sheet is shared.
TILESETS = {
    50: ('PF Rejuv Village', [('rejuvenation', 'Sea(Grass)'), ('rejuvenation', 'DirtDark'), ('rejuvenation', 'Waterfall crest'),
                              ('rejuvenation', 'Waterfall'), ('rejuvenation', 'Waterfall bottom'), ('pf', 'Gravel Spring'),
                              ('rejuvenation', 'Dirt')]),
    51: ('PF Rejuv Coast', [('rejuvenation', 'Sea(Grass)'), ('rejuvenation', 'DirtDark'), ('rejuvenation', 'Ocean'),
                            ('rejuvenation', 'Sand shore_2'), ('rejuvenation', 'Sea deep'), ('pf', 'Gravel Spring'),
                            ('rejuvenation', 'Dirt')]),
    52: ('PF Rejuv Snow', [('rejuvenation', 'KristilineWatersFrozen'), ('rejuvenation', 'KristilineDirt'),
                           ('rejuvenation', 'Sea deep'), ('pf', 'Packed Snow'),
                           ('pf', 'Frozen Pond'), ('rejuvenation', 'Waterfall (1)'), ('reborn', 'Still water snow')]),
    53: ('PF Rejuv Wild', [('rejuvenation', 'Sea(Grass)'), ('rejuvenation', 'DirtDark'), ('rejuvenation', 'Dirt'),
                           ('rejuvenation', 'Gravel(G)'), ('rejuvenation', 'Still water'), ('rejuvenation', 'Waterfall'),
                           ('rejuvenation', 'Waterfall bottom')]),
    # map builder 8: cities (Saltmere 140/146/147).  54 is the puzzle engineer's "PF Rejuv Halls" (compose_halls.py).
    # map builder 10: the crafted coast roads (527 Lacecliff Walk, 528 Marram Down, 541 the Grey Saltings): warm Aevium
    # sand instead of Akuwa's white, the sea in two tones, inland water, lanes and dune sand
    56: ('PF Rejuv Shore', [('rejuvenation', 'Ocean'), ('rejuvenation', 'Sea deep'), ('rejuvenation', 'Sand shore'),
                            ('rejuvenation', 'Sea(Grass)'), ('rejuvenation', 'DirtDark'), ('pf', 'Gravel Spring'),
                            ('rejuvenation', 'Dirt')]),
    # map builder 13: caves (Brinecut Mine 544/545, Gullcry Caves 564): the cave kit (cdraw.py) and cave water
    57: ('PF Rejuv Cave', [('pf', 'Salt Lake'), ('pf', 'Sea Cave'), ('pf', 'Cave Pool'), ('rejuvenation', 'Sea deep'),
                           ('rejuvenation', 'Waterfall'), ('rejuvenation', 'Waterfall crest'), ('rejuvenation', 'Waterfall bottom')]),
    # map builder 13: the Tidelock Gym (Gym 3, 170-174): the timber lock hall kit (cdraw 'T'), lock water, the river
    58: ('PF Rejuv Locks', [('pf', 'Lock Water'), ('rejuvenation', 'Sea deep'), ('pf', 'Sea Cave'), ('rejuvenation', 'Waterfall'),
                            ('rejuvenation', 'Waterfall crest'), ('rejuvenation', 'Waterfall bottom'), ('pf', 'Cave Pool')]),
    # map builder 14: Thistledown Manor (546/547): the manor kit (mdraw.py) - walls, floors, furniture; no water
    59: ('PF Rejuv Manor', [('pf', 'Cave Pool'), ('rejuvenation', 'Sea deep')]),
    # map builder 15: Lumen City (180-199, 582, 608, 951) and Gym 4 (190-193): the Lumen kit (ldraw.py) - marble paving,
    # brass and glass buildings, arc lamps, the Lowlight's soot brick; garden water and the plateau's waterfalls
    60: ('PF Rejuv Lumen', [('rejuvenation', 'Still water'), ('rejuvenation', 'Sea deep'), ('pf', 'Gravel Spring'),
                            ('rejuvenation', 'DirtDark'), ('rejuvenation', 'Waterfall'), ('rejuvenation', 'Waterfall bottom'),
                            ('pf', 'Cave Pool')]),
    # Ch8: the Tap Chamber under Cindervault's Slag Ward (255): the earth cave kit (cdraw 'E') and the magma pit
    61: ('PF Rejuv Forge', [('pf', 'Magma'), ('pf', 'Cave Pool'), ('rejuvenation', 'Sea deep')]),
    # the villages' second water: brooks and ponds without the surf (tools/art/calm_water.py)
    62: ('PF Rejuv Stream', [('pf', 'Stream'), ('rejuvenation', 'DirtDark'), ('pf', 'Stream Crest'), ('pf', 'Stream Fall'), ('pf', 'Stream Foot'),
                             ('pf', 'Gravel Spring'), ('rejuvenation', 'Dirt')]),
    63: ('PF Rejuv Copper', [('pf', 'Stream'), ('rejuvenation', 'DirtDark'), ('pf', 'Copper'), ('pf', 'Copper Fall'), ('pf', 'Stream Foot'),
                             ('pf', 'Gravel Spring'), ('pf', 'Stream Fall')]),
    # the first road (520): 56's sea and warm sand with a beck coming over the cliff into the cove (Claude 2026-12-28)
    64: ('PF Rejuv Cove', [('rejuvenation', 'Ocean'), ('rejuvenation', 'Waterfall'), ('rejuvenation', 'Sand shore'), ('rejuvenation', 'Sea(Grass)'),
                           ('rejuvenation', 'DirtDark'), ('rejuvenation', 'Dirt'), ('rejuvenation', 'Waterfall bottom')]),
    65: ('PF Rejuv Port', [('rejuvenation', 'Ocean'), ('rejuvenation', 'Sea deep'), ('rejuvenation', 'Sand shore_2'), ('pf', 'Saltmere Cobbles'), ('pf', 'Saltmere Flags'), ('pf', 'Salt Lake'), ('pf', 'Gravel Spring')]),   # Saltmere: the city with the salt lake's water (Bryony)
    66: ('PF Rejuv Shoals', [('pf', 'Stream'), ('rejuvenation', 'Sea deep'), ('rejuvenation', 'Sand shore_2'), ('pf', 'Sea Cave'), ('rejuvenation', 'Sea(Grass)'), ('rejuvenation', 'DirtDark'), ('pf', 'Gravel Spring')]),   # the Tide-Vault Shoals: a warm sea and a cold one with a sandbar between (Bryony)
    55: ('PF Rejuv City', [('rejuvenation', 'Ocean'), ('rejuvenation', 'Sea deep'), ('rejuvenation', 'Sand shore_2'),
                           ('pf', 'Saltmere Cobbles'), ('pf', 'Saltmere Flags'), ('rejuvenation', 'DirtDark'),
                           ('pf', 'Gravel Spring')]),
}
_CFG = None


def cfg():
    global _CFG
    if _CFG is None:
        _CFG = json.load(open(os.path.join(HERE, 'data', 'rj_compose.json')))
    return _CFG


def offset(key):
    return cfg()['parts'][key]['offset']


def vauto(game, name, shape=0):
    i = next(k for k, a in enumerate(AUTOS) if a[0] == game and a[2] == name)
    return VBASE + 48 * i + shape


def vauto_name(v):
    a = AUTOS[(v - VBASE) // 48]; return a[0], a[2]


def to_composite(L, game, src_tileset, part):
    """A reference map's layers -> composite ids (sheet tiles) and virtual autotile ids; unknown autotiles -> -1."""
    ts = RR.tileset(game, src_tileset); off = offset(part)
    out = np.zeros_like(L)
    sheet = L >= 384
    out[sheet] = L[sheet] - 384 + off
    au = (L >= 48) & (L < 384)
    for v in np.unique(L[au]):
        nm = ts['autotile_names'][v // 48 - 1]
        try: out[L == v] = vauto(game, nm, v % 48)
        except StopIteration: out[L == v] = -1
    return out


def resolve(L, tid):
    """Virtual autotile ids -> slot ids of tileset `tid` (raises on an autotile the tileset lacks)."""
    keys = TILESETS[tid][1]
    out = L.copy()
    v = L >= VBASE
    for val in np.unique(L[v]):
        g, n = vauto_name(int(val))
        if (g, n) not in keys:
            raise ValueError('autotile %s/%s is not in tileset %d %s' % (g, n, tid, TILESETS[tid][0]))
        out[L == val] = (keys.index((g, n)) + 1) * 48 + (int(val) - VBASE) % 48
    out[out < 0] = 0
    return out


def door_tiles(pri):
    """Composite ids that must be passable because a door event sits on them: in every stamp with a `door`, the tiles of
    the door cell from the top layer down to the first priority-0 tile (RMXP's passable? stops there).  These games mark
    their door tiles solid (their doors drop you BELOW the door); ours land the player ON the door tile, and the door
    event walks them out, so a solid door tile strands the player (playtest, 2026-11-17).  A tile that also appears in a
    non-door cell of any stamp is a shared wall piece: it is reported and left solid."""
    st = {}
    for fn in ('stamps_rj.json', 'stamps_rjc.json'):
        p = os.path.join(HERE, 'data', fn)
        if os.path.exists(p): st.update({k: v for k, v in json.load(open(p)).items() if not k.startswith('_')})
    door, other = set(), set()
    pri0 = lambda t: t < len(pri) and pri[t] == 0
    for n, s in st.items():
        L = np.array(s['layers'])
        dc = tuple(s['door']) if 'door' in s else None
        for z in range(3):
            for y in range(s['h']):
                for x in range(s['w']):
                    t = int(L[z, y, x])
                    if t <= 0 or t >= VBASE: continue
                    (other if (x, y) != dc else door).add(t)
        if dc:
            for z in (2, 1, 0):
                t = int(L[z, dc[1], dc[0]])
                if 0 < t < VBASE:
                    door.add(t)
                    if pri0(t): break
    keep = {t for t in door if t not in other or t in DOOR_FORCE}
    return keep, sorted(door - keep)


# door tiles that also appear as a second, event-less door of a stamp (sh_big's west door): passable anyway; rkit puts
# a "locked" sign on those cells (rkit.EXTRA_DOORS)
DOOR_FORCE = {5885}


def patch_doors(reg=None, quiet=False):
    """set passage 0 on the door tiles of every PF Rejuv tileset in the registry (run by rcompose and by rstamps, whose
    stamps are mined after the sheet is composed)"""
    own = reg is None
    if own: reg = json.load(open(REG))
    n = 0; shared = []
    for t in reg:
        if t['id'] not in TILESETS: continue
        keep, shared = door_tiles(t['priorities'])
        for i in keep:
            if t['passages'][i] != 0: t['passages'][i] = 0; n += 1
    if own: json.dump(reg, open(REG, 'w'))
    if not quiet:
        print('door tiles made passable: %d (per tileset %d)%s' % (n, len(keep), ('; shared wall pieces left solid: %s' % shared) if shared else ''))
    return reg


def main():
    ims = []; pas = [0] * 384; pri = [0] * 384; tag = [0] * 384; parts = {}
    src_ts = {}
    for key, game, tid, fname in PARTS:
        if key == 'pf':
            p = os.path.join(HERE, 'data', 'rj_custom.png')
            im = Image.open(p).convert('RGBA') if os.path.exists(p) else Image.new('RGBA', (256, CUSTOM_ROWS * 32))
            im = im.crop((0, 0, 256, CUSTOM_ROWS * 32)); n = CUSTOM_ROWS * 8
            cp = os.path.join(HERE, 'data', 'rj_custom.json')
            cprops = json.load(open(cp)) if os.path.exists(cp) else {}
            parts[key] = {'offset': len(pas), 'tiles': n}
            p_ = [15] * n; q_ = [0] * n; t_ = [0] * n
            for i, (a, b, c) in cprops.get('props', {}).items():
                p_[int(i)], q_[int(i)], t_[int(i)] = a, b, c
            pas += p_; pri += q_; tag += t_; ims.append(im); continue
        im = Image.open(os.path.join(RR.GAMES[game], 'Graphics', 'Tilesets', fname + '.png')).convert('RGBA')
        im = im.crop((0, 0, 256, im.height // 32 * 32)); n = im.height // 32 * 8
        t = RR.tileset(game, tid)
        parts[key] = {'offset': len(pas), 'tiles': n, 'game': game, 'src_tileset': tid, 'sheet': fname}
        p = t['passages'][384:384 + n]; q = t['priorities'][384:384 + n]
        g = [x if x <= 16 else TAG_REMAP_GAMES.get(x, 0) for x in t['terrain_tags'][384:384 + n]]
        pas += p + [0] * (n - len(p)); pri += q + [0] * (n - len(q)); tag += g + [0] * (n - len(g))
        ims.append(im)
    H = sum(i.height for i in ims)
    sheet = Image.new('RGBA', (256, H)); y = 0
    for i in ims: sheet.paste(i, (0, y)); y += i.height
    os.makedirs(os.path.join(OUT, 'Graphics', 'Tilesets'), exist_ok=True)
    os.makedirs(os.path.join(OUT, 'Graphics', 'Autotiles'), exist_ok=True)
    sheet.save(os.path.join(OUT, 'Graphics', 'Tilesets', SHEET + '.png'))
    autos = []
    for game, tid, name in AUTOS:
        dst_name = PREFIX[game] + name
        extra = {}
        if game == 'pf':
            sg, sn, cmap, extra = DERIVED[name]
            im = Image.open(os.path.join(RR.GAMES[sg], 'Graphics', 'Autotiles', sn + '.png')).convert('RGBA'); px = im.load()
            fn = extra.get('fn', {})
            for yy in range(im.height):
                for xx in range(im.width):
                    r, g_, b, al = px[xx, yy]
                    if not al: continue
                    if (r, g_, b) in fn: px[xx, yy] = fn[(r, g_, b)](xx, yy) + (al,)
                    elif (r, g_, b) in cmap: px[xx, yy] = cmap[(r, g_, b)] + (al,)
            im.save(os.path.join(OUT, 'Graphics', 'Autotiles', dst_name + '.png'))
            if tid is None:                     # an autotile no source tileset uses: passable, no tag, priority 0
                t = {'autotile_names': [sn], 'passages': [0] * 96, 'priorities': [0] * 96, 'terrain_tags': [0] * 96}; s = 1
            else:
                t = RR.tileset(sg, tid); s = t['autotile_names'].index(sn) + 1
        else:
            src = os.path.join(RR.GAMES[game], 'Graphics', 'Autotiles', name + '.png')
            Image.open(src).save(os.path.join(OUT, 'Graphics', 'Autotiles', dst_name + '.png'))
            t = RR.tileset(game, tid); s = t['autotile_names'].index(name) + 1
        tags = [AUTO_TAG.get(name, x if x <= 16 else TAG_REMAP_GAMES.get(x, 0)) if (x == 0 or x > 16) else x
                for x in t['terrain_tags'][48 * s:48 * s + 48]]
        apas = t['passages'][48 * s:48 * s + 48]
        if 'tag' in extra: tags = [extra['tag']] * 48
        if 'pas' in extra: apas = [extra['pas']] * 48
        autos.append(dict(game=game, name=name, file=dst_name, passages=apas, priorities=t['priorities'][48 * s:48 * s + 48], tags=tags))
    json.dump({'sheet': SHEET, 'parts': parts, 'n_tiles': len(pas)}, open(os.path.join(HERE, 'data', 'rj_compose.json'), 'w'), indent=1)
    reg = json.load(open(REG)) if os.path.exists(REG) else []
    for tid, (name, keys) in TILESETS.items():
        p, q, g = list(pas), list(pri), list(tag)
        names = []
        for s, (game, an) in enumerate(keys, 1):
            a = next(a for a in autos if a['game'] == game and a['name'] == an)
            names.append(a['file'])
            p[48 * s:48 * s + 48] = a['passages']; q[48 * s:48 * s + 48] = a['priorities']; g[48 * s:48 * s + 48] = a['tags']
        names += [''] * (7 - len(names))
        e = dict(id=tid, name=name, tileset_name=SHEET, autotile_names=names, panorama='', fog='', battleback='',
                 n_tiles=len(p), passages=p, priorities=q, terrain_tags=g)
        reg = [t for t in reg if t['id'] != tid] + [e]
        print('registered %d %s: %d tiles, autotiles %s' % (tid, name, len(p) - 384, names))
    reg = patch_doors(reg)
    json.dump(sorted(reg, key=lambda t: t['id']), open(REG, 'w'))
    print('sheet %s: %d rows; parts %s' % (SHEET, H // 32, {k: v['offset'] for k, v in parts.items()}))


if __name__ == '__main__':
    main()
