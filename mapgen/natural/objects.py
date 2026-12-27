"""natural/objects.py - sort a built map's tiles into what's worth keeping (buildings, statues, bridges, anything an event is about) and
what the redraw replaces (ground, trees, rocks, cliffs, stairs, loose decorations)."""
import json
import os
import re
import sys

import numpy as np

from . import recover
import rkit as K
import rcompose as RC
import craftkit

NATURAL = re.compile(r'^(nt_|tr_|pine|kf_tree|ck_|dk_|sk_|ak_|gr_|cs_|gs_|bl_|sn_|salt\d|gp\d|gd_|dye_|cr_|.*floorpatch|'
                     r'pf_(shrub|stump|log|seastack)|fw_(drift|ice\d|icy|crack|floe|tracks|reeds|gust|log|hole)|'
                     r'wr_(ember|frost|steam|ripple|bones|rut)|cv_(x|fung|shelf|nest|guano|wrack|kelp|mud|bar|chalkx|tide)|lm_(steam|wear|void|veil)|hb_glint|mn_(dt|dust|shards)|pf_g_|br[pgx]_|brine_|[SLETB]_(rock|rubble|stal))')
CLIFFY = re.compile(r'^(rw_|qy_|sdc_|gdc_|lmw_|lg|sdl_|gdl_|[SLETFHNPGAZYQB]l?_(lip|face|base|N|W$|E$|inW|inE|m\d|mP|f\d|fd|shadow|rubble|w$|m$|e$))')
STAIR = re.compile(r'stair')
FLOOR = re.compile(r'_(pave|low|plaza|road|f)\d|_floor|_wet_')
DECK = re.compile(r'^(fw_bridge|gw_bridge|fw_walk|lm_grate|cv_tres|cv_points_tres|sb_|bw_|hb_plank|.*_deck|.*pier|.*jetty)|^cv_raft')
PLANKS = {7964, 7965, 7966, 7967, 7972, 7973, 7974, 7980, 7981, 7982, 7983}               # the old jetty boards have no name
RAIL = re.compile(r'^(lm_track|cv_rail|cv_points)')
_SP = {t for top, bot, _w in __import__('craftkit').SPECIES.values() for part in (top, bot) for r in part for t in r if t}
LOOSE = _SP | {24334, 25824} | set(range(5608, 5624)) | set(range(9634, 9644)) | set(range(9824, 9896)) | set(range(9944, 10008)) | set(range(23490, 23560)) | set(range(17088, 17120)) | set(range(14440, 14449)) | {25949, 505}      # painted shadows, slack wires, blanks
_N = {}


def names(tid):
    """{tile id: stamp name} for every tile a stamp uses, and the ids of the cliff kits' and trees' tiles"""
    if tid in _N: return _N[tid]
    nm = {}
    for f in ('stamps_rj.json', 'stamps_rjc.json'):
        for k, v in json.load(open(os.path.join(recover.HERE, 'data', f))).items():
            if k[0] == '_' or 'layers' not in v: continue
            for L in v['layers']:
                for row in L:
                    for t in row:
                        if t and t < RC.VBASE and (t not in nm or len(k) < len(nm[t])): nm[t] = k
    cliff = set()
    for k, kit in K.KITS.items():
        if not kit: continue
        for key in ('N', 'inW', 'inE'):
            cliff.update(kit[key] or ())
        cliff.update((kit['W'], kit['E'])); [cliff.update(r) for r in kit['rows']]
        for a, v in (kit.get('alt') or {}).items(): cliff.add(v[0])
        if kit.get('vines'): cliff.add(kit['vines'][0])
    tree = set()
    for src in (K.RMap.TREES_SH, getattr(K.RMap, 'TREES_SNOW', []), K.RMap.PINES):
        for top, bot, _w in src:
            for part in (top, bot):
                for row in part: tree.update(t for t in row if t)
    stair = set(K.STAIRS_STONE) | set(K.STAIRS_TIMBER) | set(K.OLD_SLAB)
    grass = {t for r in K.SH_GRASS for t in r} | {t for r in K.GRASS_DARK for t in r} | {t for r in K.GRASS_WORN for t in r} | {t for a in (K.GRASS_PATCH or []) for b in a for t in b}
    decor = set()
    for d in (K.DECOR_SH, K.DECOR_SNOW):
        for v in d.values(): decor.update(v)
    _N[tid] = (nm, cliff - {0}, tree - {0}, stair, grass, decor)
    return _N[tid]


class Objects:
    """keep: [(name, set of (y, x))] in drawing order; stairs: set of (y, x)"""
    def __init__(self, b, an, keep=(), drop=()):
        nm, cliff, tree, stair, grass, decor = names(b.tid); L, H, W = b.L, b.H, b.W
        ev = np.zeros((H, W), bool); spot = np.zeros((H, W), bool)
        for e in b.events:
            ev[e.y, e.x] = True
        near1 = _dil(ev, 1)
        found = b.find_stamps()
        self.stamps = found; used = np.zeros((H, W), bool); K_, small = [], []
        kr = [re.compile(k) for k in keep]; dr = [re.compile(k) for k in drop]
        for name, x, y, cs in found:
            if DECK.match(name): continue
            cells = {c for c in cs}; mine = np.zeros((H, W), bool)
            for c in cells: mine[c] = True
            if any(r.search(name) for r in dr): used |= mine; continue
            if STAIR.search(name) or CLIFFY.match(name) or FLOOR.search(name): continue
            used |= mine
            st = K.STAMPS[name]; area = st['w'] * st['h']; forced = any(r.search(name) for r in kr)
            solid = mine & ~b.ok
            if forced: K_.append((name, cells)); continue
            if NATURAL.match(name):
                if (solid & ev).any() and area <= 16: K_.append((name, cells))
                continue
            if area >= 4 and not name.startswith(('pf_p_', 'gw_drape')): K_.append((name, cells))
            else: small.append((name, cells, mine))
        big = np.zeros((H, W), bool)
        for n, cs in K_:
            for c in cs: big[c] = True
        nb = _dil(big, 1)
        for name, cells, mine in small:
            if (mine & (near1 | nb)).any(): K_.append((name, cells))
        self.stairs = {(int(y), int(x)) for z in (1, 2) for y, x in np.argwhere(L[z] >= 384) if int(L[z, y, x]) in stair or STAIR.search(nm.get(int(L[z, y, x]), ''))}
        # everything else that isn't ground, cliff, tree or decoration, by connected clump
        rest = np.zeros((H, W), bool); self.unknown = {}
        for z in (1, 2):
            for y, x in np.argwhere(L[z] >= 384):
                t = int(L[z, y, x]); n = nm.get(t, '')
                if used[y, x] or t in cliff or t in tree or t in stair or t in grass or t in decor or t in LOOSE or b.tag[y, x] == 2: continue
                if n and any(r.search(n) for r in dr): continue
                if t in PLANKS and an.land[y, x] or n and (NATURAL.match(n) or DECK.match(n) or CLIFFY.match(n) or STAIR.search(n) or FLOOR.search(n)): continue
                rest[y, x] = True; self.unknown[t] = self.unknown.get(t, 0) + 1
        self.rest = rest; self.clumps = []
        from .shape import comps
        for c in comps(rest, 8):
            cells = {(int(a), int(q)) for a, q in c}; ys = c[:, 0]; xs = c[:, 1]
            tag = 'bridge' if any(an.bridge[a, q] for a, q in cells) else 'clump'
            touch = any(near1[a, q] for a, q in cells)
            self.clumps.append((tag, cells, touch, (xs.min(), ys.min(), xs.max(), ys.max())))
            rail = sum(1 for c in cells if any(RAIL.match(nm.get(int(L[z][c]), '')) for z in (1, 2)))
            if rail * 2 > len(cells) and len(cells) < 12: continue        # a few odd lengths of track
            if tag == 'bridge' or len(cells) >= 4 or touch: K_.append((tag, cells))
        self.keep = K_
        # planks over water: a crossing stays where it is
        wet = _dil(b.water | b.lava | np.vectorize(lambda n: 'Frozen Pond' in n)(b.auto) | ((L[0] == 0) & (L[1] <= 505) & (L[2] == 0)), 1); self.deck = np.zeros((H, W), bool)
        for z in (0, 1, 2):
            for y, x in np.argwhere(L[z] >= 384):
                if an.land[y, x] and (int(L[z, y, x]) in PLANKS or DECK.match(nm.get(int(L[z, y, x]), ''))): self.deck[y, x] = True
        for c in comps(self.deck, 4):
            if not wet[c[:, 0], c[:, 1]].any(): self.deck[c[:, 0], c[:, 1]] = False
        self.deck |= an.bridge
        rails = {(int(y), int(x)) for z in (1, 2) for y, x in np.argwhere(L[z] >= 384) if not an.land[y, x] and DECK.match(nm.get(int(L[z, y, x]), ''))}
        near = _dil(self.deck, 1); rails = {c for c in rails if near[c]}
        if rails: self.keep.append(('rail', rails))
        self.nm = nm; self.rock = cliff; self.scenery = cliff | tree | grass | decor | LOOSE

    def copy(self, t):
        """does this old tile belong to something we keep?"""
        n = self.nm.get(t, ''); return t >= 384 and t not in self.scenery and not (n and (NATURAL.match(n) or CLIFFY.match(n) or FLOOR.search(n)))


def _dil(m, r):
    H, W = m.shape; p = np.pad(m, r); out = np.zeros_like(m)
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1): out |= p[r + dy:r + dy + H, r + dx:r + dx + W]
    return out
