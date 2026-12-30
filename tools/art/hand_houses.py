#!/usr/bin/env python3
"""The houses of the cities, painted again as buildings (Claude 2026-12-28).  Every th_*, sp_* and wh_* used to be a flat wall with a flat roof of the same width on top of it, put together by a
script out of textures.  Now each one is painted by hand in tools/art/houses/ (brush.py has the brushes; row.py, street.py, lane.py, hill.py, shops.py and works.py the houses, more.py fourteen new ones), under its old name, on its old tiles,
with its door where it was.

    python3 -I tools/art/hand_houses.py            paint them, lay their shadows, put them on every map that has them
    python3 -I tools/art/hand_houses.py --check [COMMIT]    no old house left on any map, every new one whole, you can walk exactly where you could, and the built maps have them (COMMIT: the maps
                                                            to compare with, from before)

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
import house_swap
SHADOW = (26, 20, 52, 92); cell = lambda t: ((t - 384) // 8 * 32, (t - 384) % 8 * 32)
# where a town used one front for several houses, the second and third are somebody else's now: (the house, where its top left corner is): who lives there instead.  Same size, same door
INSTEAD = {
    140: {('sp_books', 0, 0): 'th_ah', ('sp_books', 56, 0): 'th_ag', ('sp_books', 67, 0): 'th_ah', ('sp_books', 65, 17): 'th_ag', ('sp_books', 13, 35): 'th_ah', ('sp_books', 37, 42): 'th_ag', ('th_o', 59, 1): 'th_aj', ('th_o', 16, 35): 'th_aj', ('th_s', 81, 14): 'th_h'},
    146: {('wh_a', 79, 12): 'wh_h', ('wh_a', 0, 24): 'wh_h', ('wh_f', 6, 12): 'th_ab', ('wh_d', 72, 12): 'wh_g', ('wh_d', 20, 24): 'wh_g'},
    147: {('th_h', 78, 8): 'th_ak', ('th_ae', 49, 8): 'th_ao', ('th_t', 19, 51): 'th_ak', ('th_s', 43, 51): 'th_h', ('th_q', 59, 8): 'th_u', ('th_m', 52, 41): 'th_ap'},
    280: {('th_y', 12, 39): 'th_an', ('th_k', 25, 31): 'th_ai', ('th_k', 19, 38): 'th_a', ('th_ae', 23, 38): 'th_ao', ('sp_chand', 82, 57): 'sp_berry', ('th_m', 88, 58): 'th_ap', ('th_m', 28, 68): 'th_ap', ('th_h', 12, 68): 'th_ak'},
    420: {('wh_d', 40, 51): 'wh_g', ('th_aa', 50, 26): 'th_am'},                                            # Underveil: the way down to the docks, and the bell tower
    811: {('th_k', 48, 9): 'th_ai', ('th_k', 92, 9): 'th_ai', ('th_ac', 60, 7): 'th_al'}, 820: {('wh_c', 45, 28): 'wh_i', ('wh_c', 21, 47): 'wh_i'}, 821: {('th_y', 51, 33): 'th_an', ('th_y', 45, 61): 'th_an', ('th_ac', 43, 64): 'th_al'},
    832: {('th_ac', 44, 7): 'th_al', ('th_aa', 56, 4): 'th_am'}}
# a square you can walk now and couldn't: behind the ferryman's roof, where one shut tile of somebody else's lay
FREED = {'147': [(87, 9)]}
# what the old square roofs hid and these don't: a strip of somebody's wall laid just where a roof would cover it.  Underveil gets the middle of its cliff back,
# Gravenmoor its grass, Cindervault its bare earth.
# map: [(layer, x, y, what lies there, what should)]
MEND = {
    249: [(1, x, y, t, 0) for x in (7, 14) for y, t in ((1, 23688), (2, 23682), (3, 23683))],
    380: [(1, x, 14, 20216, 0) for x in range(62, 66)],
    420: [(1, x, 25, 24430, 28067) for x in range(7, 11)] + [(1, x, 26, 24430, 28067) for x in range(50, 54)] + [(1, x, 51, 20481, 28067) for x in range(40, 47)] + [(1, 78, 27, 20563, 28067), (1, 78, 28, 20563, 28070)] + [(1, 78, y, 20563, 0) for y in (29, 30, 31)]}
# every other building that stands on these maps, for its shadow: read off its picture, or here, where its walls meet the ground (x0, x1, y in dots of the drawing) when the picture has a yard in it
YARD = [(8, 127, 108)]; HALL = [(0, 127, 192), (128, 175, 176)]
OTHERS = {**dict.fromkeys("""blue_cot blue_flat blue_mart blue_shed ch_chalet_a ch_chalet_b ch_chalet_pc ch_chalet_shop cu_flat cu_cot cu_shed cu_mart cu_pc cv_customs cv_lantern cv_little cv_mart cv_pc gl_cot gl_flat1
    gl_gym gl_pc gl_shed gt_gate4 gt_gate6 gt_tower kf_aframe kf_aframe2 kf_flat lb_apt lb_arcade lb_council lb_cycle lb_gate lb_gym lb_l3a lb_l4a lb_l5a lb_l5b lb_l6a lb_l6b lb_lab lb_pc lb_spire lb_t10a
    lb_t4a lb_t4b lb_t5a lb_t5b lb_t6a lb_t6b lb_t6c lb_t7a lb_t7b lb_t8a lb_t8b lb_t9a lighthouse new_flat new_shed new_cot red_care red_cot red_flat red_mart red_shed red_pc sh_big sh_cot sh_inn sh_small
    turn_cot turn_flat turn_shed wb_hut wb_inn wb_long wb_long2 wb_long3 wb_pc wb_short pf_playhouse2 hb_shed hb_wheelhouse""".split()),
          'gl_ell': YARD, 'blue_ell': YARD, 'cu_ell': YARD, 'red_ell': YARD, 'gl_hall': HALL, 'cu_hall': HALL, 'red_hall': HALL, 'sh_ell': [(16, 79, 95), (80, 159, 175)], 'gl_flat2': [(16, 111, 80)], 'gl_mart': [(0, 95, 80)]}


def painted():
    out = {}
    for m in ('row', 'street', 'lane', 'hill', 'shops', 'works', 'more'):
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
    for n, o in T['like'].items(): stamps.setdefault(n, dict(w=stamps[o]['w'], h=stamps[o]['h'], layers=None, door=stamps[o]['door'], src=['own', 0, 'painted by hand']))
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
def restamp(T, done):
    """data/raw: the old fronts changed for the new, then INSTEAD.  Returns the maps that have any"""
    built = []; new = {n: np.array(g) for n, g in T['new'].items()}; ours = {t for n in done for t in new[n].ravel().tolist()}
    for f in sorted(glob.glob(G('raw', '*.npy'))):
        a = np.load(f); mid = os.path.basename(f)[:-4]; b = house_swap.renew(a, done); H, W = a.shape[1:]
        for (n, x, y), m in INSTEAD.get(int(mid) if mid.isdigit() else -1, {}).items():
            for r, c in np.ndindex(new[n].shape):
                if 0 <= y + r < H and 0 <= x + c < W: q = b[:, y + r, x + c]; q[q == new[n][r, c]] = new[m][r, c]
        for z, x, y, t, u in MEND.get(int(mid) if mid.isdigit() else -1, ()):
            if b[z, y, x] == t: b[z, y, x] = u
        if (a != b).any(): np.save(f, b.astype(a.dtype))
        if set(np.unique(b).tolist()) & ours: built.append(mid)
    return sorted(set(built), key=lambda s: (len(s), s))


def check(base=None):
    """every way this could have gone wrong that a machine can see"""
    import io, subprocess, render as RD, shade, rmarshal as M
    T = json.load(open(G('house_tiles.json'))); mart = set(T['mart']); old = {t for g in T['old'].values() for r in g for t in r} - mart; new = {n: np.array(g) for n, g in T['new'].items()}; own = {int(t): (n, r, c) for n, g in new.items() for (r, c), t in np.ndenumerate(g)}; bad = []; seen = collections.Counter(); maps = 0; same = 0; lit = 0; stale = []
    def ways(L, ts):
        """for every square, which of the four ways you can go and what is underfoot, as the game works it out"""
        P, Q, G_ = (np.array(ts[k]) for k in ('passages', 'priorities', 'terrain_tags')); H, W = L.shape[1:]; out = np.full((H, W), 15); done = np.zeros((H, W), bool); tag = np.zeros((H, W), int)
        for z in (2, 1, 0):
            t = L[z]; on = (t > 0) & (G_[t] != 13); full = on & (P[t] & 15 == 15); out = np.where(on & ~done, np.where(full, 0, out & ~(P[t] & 15)), out); done |= full | on & (Q[t] == 0); tag = np.where((tag == 0) & on, G_[t], tag)
        return out, np.where(out > 0, tag, 0)                                                       # what's underfoot matters only where you can stand
    specs = {}
    import re
    for f in glob.glob(os.path.join(ROOT, 'mapgen', 'specs', '*.yaml')):
        s = open(f, encoding='utf-8').read(); r = re.search(r'(?m)^raw: *[\'"]?data/raw/(\w+)\.npy', s); t = re.search(r'(?m)^tileset: *(\d+)', s); i = re.search(r'(?m)^id: *(\d+)', s)
        if r and t and i: specs[r[1]] = (int(i[1]), int(t[1]))
    for f in sorted(glob.glob(G('raw', '*.npy'))):
        mid = os.path.basename(f)[:-4]; a = np.load(f).astype(int); u = set(np.unique(a).tolist())
        if u & old: bad.append('%s still has %d tiles of the old houses: run tools/art/hand_houses.py' % (mid, int(np.isin(a, list(old)).sum())))
        if mid not in specs: continue
        ts = RD.tilesets().get(specs[mid][1])
        if not ts or ts['tileset_name'] != 'PF Rejuv': continue
        c = shade.cast(a, specs[mid][1]); lit += int((c != a).any(0).sum())
        if any((x != y).any() for x, y in zip(ways(a, ts), ways(c, ts))): bad.append('%s: a shadow changes where you can walk' % mid)
        p = os.path.join(ROOT, 'maps_out', 'Data', 'Map%03d.rxdata' % specs[mid][0])
        if os.path.exists(p) and not (M.load_file(p).data.data == c).all(): stale.append(mid)
        if not u & set(own): continue
        maps += 1; at = collections.defaultdict(set); H, W = a.shape[1:]
        for z, y, x in np.argwhere(np.isin(a, list(own))): n, r, q = own[int(a[z, y, x])]; at[(n, int(x) - q, int(y) - r)].add((r, q))
        for (n, x, y), cells in at.items():
            seen[n] += 1; inb = {(r, q) for r, q in np.ndindex(new[n].shape) if 0 <= y + r < H and 0 <= x + q < W}
            if len(cells) < len(inb): tops = {r for r, _ in cells}; q = 'its top %d rows, whole' % len(tops) if cells == {(r, c_) for r, c_ in inb if r in tops} and tops == set(range(len(tops))) else '%d of its %d tiles: something else has the rest' % (len(cells), len(inb)); print('  %s %s at %d,%d shows %s' % (mid, n, x, y, q))
        if base:
            o = np.load(io.BytesIO(subprocess.run(['git', '-C', ROOT, 'show', '%s:mapgen/data/raw/%s.npy' % (base, mid)], capture_output=True).stdout)).astype(int)
            if o.shape != a.shape: bad.append('%s changed size' % mid); continue
            w0, w1 = ways(o, ts), ways(a, ts); same += 1
            for X, Y in FREED.get(mid, ()): w0[0][Y, X] = w1[0][Y, X]
            if (w0[0] != w1[0]).any(): bad.append('%s: %d squares can be walked differently, e.g. %s' % (mid, int((w0[0] != w1[0]).sum()), [tuple(int(v) for v in q[::-1]) for q in np.argwhere(w0[0] != w1[0])[:4]]))
    print('%d houses stand on %d maps, %d kinds; %d maps walk as they did; %d squares have a shadow on them' % (sum(seen.values()), maps, len(seen), same, lit)); print('built maps behind their drawing: %s' % (' '.join(stale) or 'none')); [print('BAD', b) for b in bad]; return not bad and not stale


if __name__ == '__main__':
    if '--check' in sys.argv: i = sys.argv.index('--check'); sys.exit(0 if check(sys.argv[i + 1] if len(sys.argv) > i + 1 else None) else 1)
    main()
