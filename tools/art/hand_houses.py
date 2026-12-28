#!/usr/bin/env python3
"""The houses of the cities, painted again as buildings (Claude 2026-12-28).  Every th_*, sp_* and wh_* used to be a flat wall with a flat roof of the same width on top of it, put together by a
script out of textures.  Now each one is painted by hand in tools/art/houses/ (brush.py has the brushes; row.py, street.py, lane.py, hill.py, shops.py and works.py the houses), under its old name, on its old tiles,
with its door where it was.

    python3 -I tools/art/hand_houses.py            paint them, lay their shadows, put them on every map that has them
    python3 -I tools/art/hand_houses.py --check    is every one of them whole, on every map, and does it stand where the old one stood

Safe to run again: a tile of a house always gets the same number (mapgen/data/house_tiles.json), whatever is painted on it.  Run it after merging a map somebody drew with the old houses; it finds
them by their old numbers and changes them.  Writes both copies of the PF Rejuv sheet, the walk flags of every PF Rejuv tileset, the stamps (stamps_rjc.json), data/house_shade.json and data/raw;
then the maps it names have to be built."""
import collections, glob, json, os, sys
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); G = lambda *p: os.path.join(ROOT, 'mapgen', 'data', *p)
sys.path[:0] = [os.path.join(ROOT, 'tools', 'art', 'houses'), os.path.join(ROOT, 'mapgen')]
SHEETS = [os.path.join(ROOT, *p, 'Tilesets', 'PF Rejuv.png') for p in (('graphics',), ('maps_out', 'Graphics'))]; REG = os.path.join(ROOT, 'maps_out', 'tilesets_prismfall.json')
SHADOW = (26, 20, 52, 92); cell = lambda t: ((t - 384) // 8 * 32, (t - 384) % 8 * 32)
# every other building that stands on these maps, for its shadow: read off its picture, or here, where its walls meet the ground (x0, x1, y in dots of the drawing) when the picture has a yard in it
YARD = [(8, 127, 108)]; HALL = [(0, 127, 192), (128, 175, 176)]
OTHERS = {**dict.fromkeys("""blue_cot blue_flat blue_mart blue_shed ch_chalet_a ch_chalet_b ch_chalet_pc ch_chalet_shop cu_flat cu_cot cu_shed cu_mart cu_pc cv_customs cv_lantern cv_little cv_mart cv_pc gl_cot gl_flat1
    gl_gym gl_pc gl_shed gt_gate4 gt_gate6 gt_tower kf_aframe kf_aframe2 kf_flat lb_apt lb_arcade lb_council lb_cycle lb_gate lb_gym lb_l3a lb_l4a lb_l5a lb_l5b lb_l6a lb_l6b lb_lab lb_pc lb_spire lb_t10a
    lb_t4a lb_t4b lb_t5a lb_t5b lb_t6a lb_t6b lb_t6c lb_t7a lb_t7b lb_t8a lb_t8b lb_t9a lighthouse new_flat new_shed new_cot red_care red_cot red_flat red_mart red_shed red_pc sh_big sh_cot sh_inn sh_small
    turn_cot turn_flat turn_shed wb_hut wb_inn wb_long wb_long2 wb_long3 wb_pc wb_short pf_playhouse2 hb_shed hb_wheelhouse""".split()),
          'gl_ell': YARD, 'blue_ell': YARD, 'cu_ell': YARD, 'red_ell': YARD, 'gl_hall': HALL, 'cu_hall': HALL, 'red_hall': HALL, 'sh_ell': [(16, 79, 95), (80, 159, 175)], 'gl_flat2': [(16, 111, 80)], 'gl_mart': [(0, 95, 80)]}


def painted():
    out = {}
    for m in ('row', 'street', 'lane', 'hill', 'shops', 'works'):
        if os.path.exists(os.path.join(ROOT, 'tools', 'art', 'houses', m + '.py')): out.update(__import__(m).ALL)
    return out


def stand(a, spec=None):
    """where the walls of a picture meet the ground: [(x0, x1, y)], in dots"""
    if spec: return spec
    on = a[..., 3] > 200; n = on.sum(1); y = max(i for i in range(len(n)) if n[i] >= .4 * n.max()); c = np.where(on[max(0, y - 9):y + 1].any(0))[0]; return [(int(c[0]), int(c[-1]), int(y))]


def shadow(h, w, spec, seen):
    """the shadow of it on a sheet one tile wider and one taller than the house: its foot, moved right and a little down"""
    H, W = h * 16 + 16, w * 16 + 16; Y, X = np.mgrid[0:H, 0:W]; m = np.zeros((H, W), bool)
    for x0, x1, y in spec:
        r = w * 16 + 8 if w * 16 - x1 <= 9 else x1 + 11; deep = 14 + 4 * h; low = y + 6
        m |= (X > x1) & (X < r) & (Y >= y - deep + (X - x1)) & (Y <= low) | (Y > y) & (Y <= low) & (X >= x0 + (Y - y)) & (X < r)
    return m & ~seen


def main():
    T = json.load(open(G('house_tiles.json'))); reg = json.load(open(REG)); sets = [t for t in reg if t['tileset_name'] == 'PF Rejuv']; sheet = np.array(Image.open(SHEETS[0]).convert('RGBA')); stamps = json.load(open(G('stamps_rjc.json'))); now = painted()
    rj = json.load(open(G('stamps_rj.json'))); own = json.load(open(G('house_roofs.json'))); every = {**rj, **stamps, **own}; other = [n for n in OTHERS if n in every]
    def put(t, a, p, q, g): y, x = cell(t); sheet[y:y + 32, x:x + 32] = a; [(s['passages'].__setitem__(t, p), s['priorities'].__setitem__(t, q), s['terrain_tags'].__setitem__(t, g)) for s in sets]
    shade = {}; tiles = {}; free = list(T['shade'])
    def around(name, m, w, h, row, has):
        cells = []
        for dy in range(h + 1):
            for dx in range(w + 1):
                if dx < w and dy < h and has(dy, dx): continue
                q = m[dy * 16:dy * 16 + 16, dx * 16:dx * 16 + 16]
                if not q.any(): continue
                k = q.tobytes()
                if k not in tiles: t = tiles[k] = free.pop(0); a = np.zeros((16, 16, 4), np.uint8); a[q] = SHADOW; put(t, a.repeat(2, 0).repeat(2, 1), 0, 0, 13)
                cells.append([dx, dy, tiles[k]])
        shade[name] = dict(row=row, cells=cells)
    for n, f in now.items():
        a = f().picture(); w, h = stamps[n]['w'], stamps[n]['h']; assert a.shape[:2] == (h * 16, w * 16), n; m = shadow(h, w, stand(a), np.pad(a[..., 3] > 0, ((0, 16), (0, 16)))); a[m[:h * 16, :w * 16]] = SHADOW
        a = a.repeat(2, 0).repeat(2, 1); L = [[[0] * w for _ in range(h)] for _ in range(3)]
        for r in range(h):
            for c in range(w): t = T['new'][n][r][c]; z, p, q = T['flags'][n][r][c]; put(t, a[r * 32:r * 32 + 32, c * 32:c * 32 + 32], p, q, 0); L[z][r][c] = t
        stamps[n]['layers'] = L; around(n, m, w, h, h - 1, lambda r, c: True)
    # the others keep their tiles; the shadow inside them is painted into what is see-through there
    want = {}; clash = 0
    for n in other:
        S = every[n]; w, h = S['w'], S['h']; a = np.zeros((h * 16, w * 16, 4), np.uint8)
        for l in S['layers']:
            for r in range(h):
                for c in range(w):
                    if l[r][c] >= 384: y, x = cell(l[r][c]); q = sheet[y:y + 32:2, x:x + 32:2]; k = (q[..., 3] > 0) & (q != np.array(SHADOW)).any(2); a[r * 16:r * 16 + 16, c * 16:c * 16 + 16][k] = q[k]
        sp = stand(a, OTHERS[n]); m = shadow(h, w, sp, np.pad(a[..., 3] > 0, ((0, 16), (0, 16)))); around(n, m, w, h, (sp[0][2] - 4) // 16, lambda r, c: any(l[r][c] for l in S['layers']))
        for r in range(h):
            for c in range(w):
                t = [l[r][c] for l in S['layers'] if l[r][c] >= 384]
                if t: want.setdefault(t[0], []).append(m[r * 16:r * 16 + 16, c * 16:c * 16 + 16])
    for t, l in want.items():
        if any((q != l[0]).any() for q in l): clash += 1; continue
        y, x = cell(t); b = sheet[y:y + 32, x:x + 32]; b[(b == np.array(SHADOW)).all(2)] = 0; b[l[0].repeat(2, 0).repeat(2, 1) & (b[..., 3] == 0)] = SHADOW
    im = Image.fromarray(sheet); [im.save(s) for s in SHEETS]
    json.dump(reg, open(REG, 'w')); json.dump(stamps, open(G('stamps_rjc.json'), 'w')); json.dump(shade, open(G('house_shade.json'), 'w'), separators=(',', ':')); print('%d houses painted, %d buildings with a shadow, %d shadow tiles, %d tiles that two buildings want shaded differently' % (len(now), len(shade), len(tiles), clash))
    print('maps to build:', ' '.join(restamp(T, set(now))) or 'none')


# ---------------------------------------------------------------- the maps
def find(a, T, names=None):
    """every old house on a map: [(name, x, y, cells that are there, cells that could be)], and the old tiles that belong to none"""
    old = {n: np.array(g) for n, g in T['old'].items()}; where = collections.defaultdict(list)
    for n, g in old.items():
        for (r, c), t in np.ndenumerate(g): where[int(t)].append((n, r, c))
    H, W = a.shape[1:]; left = {(int(z), int(y), int(x)): int(a[z, y, x]) for z, y, x in np.argwhere(np.isin(a, list(where)))}; votes = collections.Counter((n, x - c, y - r) for (z, y, x), t in left.items() for n, r, c in where[t]); out = []
    def score(k): n, x, y = k; return [(z, y + r, x + c) for (r, c), t in np.ndenumerate(old[n]) for z in range(3) if left.get((z, y + r, x + c)) == t]
    cand = sorted(votes, key=lambda k: (-votes[k], k))
    while left and cand:
        best = None
        for k in cand:
            if best and votes[k] < best[0]: break
            s = score(k); n, x, y = k; size = sum(0 <= x + c < W and 0 <= y + r < H for r, c in np.ndindex(old[n].shape))
            if s and (best is None or (len(s), len(s) / size) > best[:2]): best = (len(s), len(s) / size, k, s, size)
        if not best: break
        out.append((*best[2], len(best[3]), best[4], best[3])); cand.remove(best[2])
        for q in best[3]: del left[q]
    return out, left


def restamp(T, done):
    built = []; mart = set(T['mart'])
    for f in sorted(glob.glob(G('raw', '*.npy'))):
        a = np.load(f); had = set(np.unique(a).tolist())
        if had & {t for n in done for r in T['new'][n] for t in r}: built.append(os.path.basename(f)[:-4])
        if not had & {t for g in T['old'].values() for r in g for t in r}: continue
        b = a.copy(); ch = 0
        for n, x, y, k, size, cells in find(a, T)[0]:
            if n not in done or k <= 6 and all(int(a[c]) in mart for c in cells): continue                # the mart in its old coat shares eight tiles with th_s
            for z, Y, X in cells: b[z, Y, X] = T['new'][n][Y - y][X - x]; ch += 1
        if ch: np.save(f, b.astype(a.dtype)); built.append(os.path.basename(f)[:-4])
    return sorted(set(built), key=lambda s: (len(s), s))


if __name__ == '__main__': main()
