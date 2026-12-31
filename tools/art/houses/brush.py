"""brush.py - the brushes the houses are painted with (Claude 2026-12-28).  No house is decided here: every wall, slope, window and pot is put down by hand in row.py, street.py, lane.py, hill.py, shops.py and works.py.

One pixel here is two on the screen.  A pixel holds a material and a tone (0 the lightest, 6 the darkest, 7 ink), never a loose colour, so a shadow that falls across a roof, a gutter and a window
darkens each of them in its own colours, there are no gradients, and no outline is black.  Light comes from the top left.

How a roof is seen.  You look down on it from the front: a front slope is as tall as it is on the screen, the back slope shows as a strip above the ridge, a ridge that runs away from you runs up
the screen, and a slope that faces left is lit and one that faces right is not."""
import numpy as np
from PIL import Image, ImageDraw

R = {   # the colours are the old fronts' own, picked off them and evened out into eight steps
    'terra':  [(250, 178, 118), (234, 144, 88), (214, 114, 62), (188, 92, 48), (156, 70, 38), (124, 52, 32), (88, 36, 28), (56, 24, 26)],
    'orange': [(248, 184, 112), (230, 150, 78), (204, 122, 56), (180, 102, 44), (150, 80, 38), (118, 60, 32), (82, 40, 26), (52, 26, 24)],
    'crimson': [(248, 140, 116), (226, 98, 82), (200, 70, 62), (172, 52, 54), (142, 38, 46), (112, 28, 40), (80, 20, 34), (50, 14, 28)],
    'navy':   [(120, 140, 178), (88, 106, 146), (64, 80, 118), (50, 62, 96), (40, 50, 80), (32, 40, 66), (24, 30, 50), (18, 20, 36)],
    'slate':  [(152, 172, 196), (118, 142, 172), (94, 114, 146), (76, 94, 126), (60, 76, 106), (48, 60, 86), (36, 44, 64), (24, 28, 44)],
    'blue':   [(152, 190, 212), (112, 154, 186), (86, 128, 162), (68, 108, 142), (54, 88, 120), (42, 70, 98), (34, 50, 72), (26, 30, 48)],
    'green':  [(120, 178, 144), (82, 146, 118), (52, 116, 96), (34, 94, 80), (22, 76, 66), (12, 58, 54), (8, 42, 44), (8, 26, 34)],
    'teal':   [(156, 208, 188), (120, 180, 164), (96, 156, 144), (78, 136, 128), (62, 114, 110), (48, 92, 92), (36, 68, 72), (24, 42, 52)],
    'umber':  [(204, 150, 98), (178, 122, 76), (154, 98, 58), (130, 78, 46), (108, 60, 36), (84, 46, 28), (60, 32, 22), (38, 22, 22)],
    'bark':   [(166, 106, 66), (140, 82, 48), (118, 64, 36), (100, 52, 30), (82, 42, 26), (66, 32, 22), (48, 24, 20), (32, 18, 20)],
    'plum':   [(190, 158, 176), (162, 132, 150), (138, 108, 128), (118, 90, 110), (98, 74, 94), (78, 58, 78), (56, 42, 58), (38, 28, 44)],
    # walls
    'ochre':  [(250, 206, 122), (234, 174, 88), (216, 154, 72), (196, 134, 64), (170, 112, 58), (138, 86, 50), (98, 60, 42), (58, 36, 34)],
    'amber':  [(252, 190, 98), (236, 156, 64), (220, 140, 54), (196, 122, 46), (166, 98, 42), (130, 74, 38), (90, 50, 32), (52, 32, 28)],
    'sage':   [(208, 224, 190), (188, 210, 176), (170, 200, 164), (150, 180, 148), (128, 156, 132), (102, 128, 114), (74, 94, 88), (44, 56, 60)],
    'sky':    [(200, 222, 224), (176, 206, 212), (156, 188, 194), (138, 168, 178), (116, 144, 158), (94, 118, 136), (68, 84, 104), (42, 50, 70)],
    'lilac':  [(226, 212, 228), (206, 190, 210), (190, 174, 196), (170, 154, 178), (146, 130, 156), (120, 104, 132), (88, 74, 98), (54, 44, 66)],
    'rose':   [(248, 190, 156), (234, 158, 118), (220, 134, 90), (200, 116, 78), (172, 94, 70), (140, 72, 60), (100, 50, 48), (60, 30, 36)],
    'fire':   [(250, 164, 84), (232, 130, 54), (214, 112, 42), (190, 94, 38), (156, 72, 34), (120, 52, 30), (84, 36, 26), (52, 24, 24)],
    'cream':  [(250, 238, 208), (236, 218, 180), (218, 196, 156), (196, 174, 140), (168, 146, 120), (136, 116, 100), (100, 82, 74), (62, 50, 50)],
    'brick':  [(222, 134, 98), (204, 112, 78), (186, 92, 60), (170, 82, 54), (148, 70, 48), (120, 56, 42), (86, 40, 36), (52, 26, 30)],
    'rust':   [(208, 128, 92), (186, 106, 74), (166, 88, 60), (150, 76, 52), (128, 62, 44), (102, 48, 38), (74, 36, 32), (46, 24, 28)],
    'mauve':  [(214, 170, 152), (190, 142, 124), (166, 118, 102), (150, 102, 88), (130, 84, 76), (106, 66, 62), (78, 46, 48), (48, 28, 34)],
    'stone':  [(224, 216, 196), (202, 192, 172), (180, 170, 150), (158, 148, 130), (134, 124, 112), (106, 98, 92), (78, 70, 70), (48, 42, 48)],
    'grey':   [(206, 212, 214), (180, 186, 190), (154, 160, 166), (130, 136, 144), (106, 112, 122), (84, 88, 100), (60, 62, 74), (38, 38, 52)],
    'moor':   [(182, 168, 138), (156, 140, 112), (134, 118, 92), (112, 98, 78), (92, 78, 64), (72, 60, 52), (52, 44, 42), (34, 28, 32)],
    'white':  [(250, 248, 240), (234, 232, 222), (214, 212, 204), (190, 190, 186), (160, 162, 164), (128, 130, 138), (92, 94, 106), (56, 56, 72)],
    # joinery and the rest
    'wood':   [(226, 172, 116), (196, 140, 88), (166, 112, 68), (138, 90, 54), (110, 70, 44), (84, 52, 36), (60, 36, 28), (38, 24, 24)],
    'oak':    [(150, 112, 78), (122, 88, 60), (100, 70, 48), (82, 56, 40), (66, 44, 34), (52, 34, 28), (40, 26, 24), (28, 18, 20)],
    'red':    [(244, 140, 110), (222, 92, 74), (194, 62, 56), (162, 46, 50), (130, 36, 46), (100, 28, 40), (72, 22, 34), (46, 16, 28)],
    'wine':   [(196, 112, 134), (164, 76, 100), (134, 54, 80), (110, 42, 66), (90, 34, 56), (72, 28, 48), (54, 22, 40), (36, 16, 30)],
    'fir':    [(116, 164, 116), (82, 134, 94), (58, 108, 80), (42, 86, 66), (32, 70, 56), (24, 56, 48), (18, 42, 40), (14, 28, 32)],
    'navyp':  [(136, 164, 204), (100, 130, 178), (74, 104, 152), (58, 84, 128), (46, 68, 106), (36, 54, 86), (28, 40, 64), (20, 26, 44)],
    'glass':  [(232, 246, 246), (196, 224, 230), (158, 194, 208), (122, 162, 182), (92, 130, 156), (68, 102, 130), (50, 74, 100), (32, 44, 66)],
    'lamp':   [(255, 246, 206), (254, 226, 156), (248, 198, 108), (232, 164, 76), (200, 126, 58), (156, 92, 50), (108, 62, 42), (60, 36, 36)],
    'dark':   [(110, 110, 124), (90, 88, 104), (72, 70, 86), (58, 56, 72), (48, 44, 60), (40, 36, 52), (32, 28, 42), (24, 20, 34)],
    'iron':   [(160, 170, 186), (126, 134, 152), (98, 104, 122), (76, 80, 98), (58, 60, 78), (46, 46, 62), (36, 34, 48), (24, 22, 36)],
    'brass':  [(255, 240, 170), (246, 212, 112), (222, 176, 74), (188, 138, 54), (148, 102, 44), (110, 72, 38), (76, 48, 32), (46, 30, 30)],
    'copper': [(178, 226, 204), (138, 198, 178), (104, 168, 152), (80, 142, 130), (62, 116, 110), (48, 92, 92), (36, 66, 72), (24, 42, 52)],
    'leaf':   [(186, 214, 110), (142, 186, 82), (104, 156, 66), (76, 128, 58), (56, 102, 52), (42, 80, 48), (30, 58, 42), (20, 36, 34)],
    'moss':   [(170, 178, 96), (138, 152, 78), (110, 126, 66), (88, 104, 58), (70, 84, 52), (56, 68, 46), (42, 50, 40), (28, 32, 32)],
    'soot':   [(140, 128, 128), (112, 100, 104), (90, 80, 86), (72, 64, 72), (58, 50, 60), (46, 40, 50), (36, 30, 40), (24, 20, 30)],
    'cloth':  [(252, 248, 238), (236, 230, 220), (214, 208, 204), (186, 182, 186), (156, 152, 164), (124, 120, 138), (90, 86, 106), (56, 52, 72)],
    'gold':   [(255, 236, 150), (248, 206, 92), (228, 170, 58), (198, 134, 46), (160, 100, 42), (120, 72, 38), (80, 48, 32), (48, 30, 30)],
    'pink':   [(255, 206, 214), (244, 160, 182), (224, 118, 152), (196, 88, 128), (158, 66, 106), (120, 48, 84), (84, 34, 62), (50, 22, 42)],
    'violet': [(214, 196, 240), (180, 154, 220), (146, 116, 196), (116, 88, 168), (90, 66, 138), (68, 50, 108), (50, 36, 80), (32, 22, 52)],
    # Lumen, picked off the good buildings that were there already, and the Lowlight under it
    'marble': [(253, 249, 228), (241, 231, 202), (223, 210, 177), (199, 183, 152), (169, 153, 130), (131, 118, 106), (91, 83, 84), (47, 43, 57)],
    'lime':   [(251, 233, 202), (235, 212, 176), (213, 184, 146), (188, 156, 120), (158, 126, 98), (122, 94, 77), (84, 64, 59), (50, 36, 41)],
    'keep':   [(162, 184, 184), (124, 148, 152), (99, 121, 130), (80, 100, 114), (64, 80, 98), (50, 62, 82), (38, 46, 66), (24, 28, 46)],
    'nave':   [(160, 146, 172), (128, 115, 144), (104, 92, 122), (83, 73, 104), (66, 58, 88), (52, 46, 74), (40, 34, 60), (26, 22, 44)],
    'snow':   [(255, 255, 255), (238, 246, 252), (212, 228, 242), (182, 204, 226), (150, 176, 206), (118, 144, 180), (86, 110, 148), (52, 70, 104)],
    'spire':  [(255, 249, 234), (236, 228, 212), (216, 206, 188), (192, 180, 164), (166, 153, 140), (128, 118, 112), (90, 86, 88), (44, 50, 70)],
    'verdi':  [(132, 190, 164), (88, 158, 136), (60, 132, 114), (45, 109, 97), (34, 88, 82), (26, 68, 69), (20, 48, 55), (14, 30, 41)],
    'zinc':   [(162, 182, 190), (128, 150, 162), (102, 126, 144), (81, 103, 125), (64, 84, 107), (50, 66, 88), (38, 48, 68), (26, 32, 48)],
    'bronze': [(234, 199, 144), (206, 161, 107), (173, 126, 80), (141, 99, 63), (111, 77, 53), (83, 57, 45), (59, 41, 39), (38, 26, 31)],
    'glow':   [(255, 254, 232), (253, 241, 198), (245, 219, 156), (225, 187, 123), (184, 144, 96), (136, 102, 76), (92, 68, 60), (54, 40, 45)],
    'volt':   [(228, 255, 250), (160, 247, 241), (90, 223, 225), (47, 183, 197), (32, 139, 159), (26, 98, 121), (22, 64, 85), (16, 36, 53)],
    'tar':    [(122, 118, 124), (98, 94, 104), (78, 76, 88), (62, 60, 73), (49, 48, 61), (39, 37, 50), (30, 27, 39), (20, 17, 27)],
    'ox':     [(172, 96, 72), (144, 74, 57), (118, 58, 47), (96, 46, 40), (78, 37, 35), (61, 29, 31), (46, 22, 26), (30, 15, 20)],
    'low':    [(190, 124, 82), (160, 97, 63), (130, 75, 50), (106, 60, 43), (86, 48, 38), (67, 37, 33), (50, 28, 29), (32, 19, 22)],
    'ash':    [(160, 150, 156), (132, 123, 133), (108, 100, 113), (88, 81, 96), (70, 65, 81), (55, 50, 66), (41, 37, 51), (26, 23, 34)],
    'ember':  [(255, 236, 168), (255, 209, 112), (251, 172, 72), (229, 133, 52), (181, 94, 43), (129, 62, 39), (85, 41, 35), (47, 24, 29)],
}
MATS = list(R); MI = {k: i for i, k in enumerate(MATS)}; TAB = np.array([R[k] for k in MATS], np.uint8)


def hsh(*k):
    """a steady random number for a place: the same tile is always the same tile"""
    v = np.zeros(np.broadcast(*[np.asarray(i) for i in k]).shape, np.int64) + 1469598103
    for i in k: v = (v ^ (np.asarray(i, np.int64) & 0xffffffff)) * 16777619 % 4294967291; v ^= v >> 13
    v = v * 26544357 % 4294967291; return ((v ^ (v >> 15)) % 10007) / 10007.0


def bend(*pts):
    """a verge that isn't straight: (how far out, how far down), one after another"""
    return lambda d: np.interp(d, [0] + [p[0] for p in pts], [0] + [p[1] for p in pts])


class Board:
    def __init__(s, w, h, seed=1):
        s.W, s.H, s.seed = w * 16, h * 16, seed; s.m = np.zeros((s.H, s.W), int); s.t = np.zeros((s.H, s.W), int); s.on = np.zeros((s.H, s.W), bool)
        s.Y, s.X = np.mgrid[0:s.H, 0:s.W]

    # ---- where
    def box(s, x0, y0, x1, y1):
        """x0..x1, y0..y1, both ends in"""
        return (s.X >= x0) & (s.X <= x1) & (s.Y >= y0) & (s.Y <= y1)
    def poly(s, *p):
        """pixels whose middle is inside the corners"""
        x, y = s.X + .5, s.Y + .5; m = np.zeros((s.H, s.W), bool)
        for (x0, y0), (x1, y1) in zip(p, p[1:] + p[:1]):
            if y0 == y1: continue
            c = (y0 <= y) & (y < y1) | (y1 <= y) & (y < y0); m ^= c & (x < x0 + (y - y0) * (x1 - x0) / (y1 - y0))
        return m
    def below(s, cx, ya, p, x0, x1, y1):
        """the wall under a gable, right up to its verge: the same cx, ya and p as the roof"""
        d = np.where(s.X < cx, cx - 1 - s.X, s.X - cx); return (s.X >= x0) & (s.X <= x1) & (s.Y <= y1) & (s.Y >= ya + np.floor(p(d) if callable(p) else p * d))
    def disc(s, cx, cy, r, ry=None): return ((s.X + .5 - cx) / r) ** 2 + ((s.Y + .5 - cy) / (ry or r)) ** 2 <= 1
    def edge(s, m, dx, dy):
        """the pixels of m with nothing of m on that side of them"""
        q = np.zeros_like(m); H, W = m.shape; q[max(0, -dy):H - max(0, dy), max(0, -dx):W - max(0, dx)] = m[max(0, dy):H + min(0, dy), max(0, dx):W + min(0, dx)]; return m & ~q

    # ---- ink
    def fill(s, m, mat, t):
        s.on |= m; s.m[m] = MI[mat]; s.t[m] = t[m] if isinstance(t, np.ndarray) else t
    def b(s, x0, y0, x1, y1, mat, t): s.fill(s.box(x0, y0, x1, y1), mat, t)
    def hl(s, x0, x1, y, mat, t): s.b(x0, y, x1, y, mat, t)
    def vl(s, x, y0, y1, mat, t): s.b(x, y0, x, y1, mat, t)
    def dot(s, mat, t, *p):
        for x, y in p:
            if 0 <= x < s.W and 0 <= y < s.H: s.on[y, x] = True; s.m[y, x] = MI[mat]; s.t[y, x] = t
    def ln(s, x0, y0, x1, y1, mat, t, w=1):
        n = max(abs(x1 - x0), abs(y1 - y0)) or 1
        for i in range(n + 1):
            x, y = int(np.floor(x0 + (x1 - x0) * i / n + .5)), int(np.floor(y0 + (y1 - y0) * i / n + .5))
            for k in range(w): s.dot(mat, t, (x, y + k) if abs(x1 - x0) >= abs(y1 - y0) else (x + k, y))
    def shade(s, m, n=1, top=6): m = m & s.on & (s.t < 7); s.t[m] = np.clip(s.t[m] + n, 0, top)
    def sb(s, x0, y0, x1, y1, n=1): s.shade(s.box(x0, y0, x1, y1), n)
    def art(s, x, y, rows, key, flip=False):
        """a little thing drawn in letters: key = {'a': ('wood', 3)}; a dot is nothing"""
        for j, r in enumerate(rows):
            for i, c in enumerate(r[::-1] if flip else r):
                if c in key: s.dot(*key[c], (x + i, y + j))

    # ---- roofs
    def rows(s, m, a, b, mat, t, kind='slate', ch=4, tw=6, top=1, low=1, seed=0, wild=1.0):
        """lay a covering over m.  a runs along the eave, b down the slope from the ridge.  The top courses are a tone lighter, the low ones a tone darker, and where one stops and the next begins
        follows the tiles.  kind: slate, pan (clay pantiles), shake (split wood), plank, seam (sheet metal), scale"""
        a, b = a.astype(int), b.astype(int); q = s.seed * 97 + seed; k = b // ch; r = b % ch; n = int(b[m].max()) // ch + 1 if m.any() else 1; o = np.zeros_like(a)
        if kind in ('slate', 'shake', 'scale'):
            off = (k % 2) * (tw // 2) + (hsh(k, q) * (3 if kind == 'shake' else 1.99)).astype(int); j = (a + off) // tw; e = (a + off) % tw; v = hsh(k, j, q); u = hsh(j, k, q + 5)
            if kind == 'shake': cut = (u * 3).astype(int); j = j * 2 + (e > cut + 1); joint = (e == cut + 1) | (e == 0) & (u > .55); v = hsh(k, j, q + 9)
            else: joint = e == 0
            line = r == ch - 1
            if kind == 'shake': line = r == ch - 1 - (hsh(j, k, q + 3) < .25)
            o += np.where(v < .15 * wild, -1, np.where(v > 1 - .13 * wild, 1, 0)); o = np.where(joint & (u > .22), np.maximum(o, 0) + 1, o); o = np.where(line, 1, o)
            if kind == 'scale': o = np.where(line & (e == tw // 2), 0, o); o = np.where((r == ch - 2) & (e == 0), 1, o)
        elif kind == 'pan':
            j = a // tw; e = a % tw; v = hsh(k, j, q); o = np.array([1, 0, -1, 0, 0, 0][:tw])[e % 6]; o = np.where(r == ch - 1, np.where(e == 0, 2, 1), o); o = np.where((v < .10 * wild) & (r < ch - 1), o - 1, np.where((v > 1 - .10 * wild) & (e > 0), o + 1, o))
        elif kind == 'plank':
            j = (a + (hsh(k, q) * 40).astype(int)) // 22; e = (a + (hsh(k, q) * 40).astype(int)) % 22; v = hsh(k, j, q); o = np.where(v < .2, -1, np.where(v > .8, 1, 0)); o = np.where(r == ch - 1, 1, o); o = np.where(e == 0, 1, o)
        elif kind == 'seam':
            j = a // tw; e = a % tw; v = hsh(j, q); o = np.where(e == 0, 1, np.where(e == 1, -1, 0)); o = np.where((hsh(j, k // 5, q) < .3) & (b % (ch * 5) == 0), 1, o)
        lv = k + (hsh(j, k // 3, q + 1) < .5)
        o = o + np.where(lv < top, -1, 0) + np.where(lv >= n - low, 1, 0); s.fill(m, mat, np.clip(t + o, 0, 6))
    def front(s, m, y0, mat, t=3, **k):
        """a slope that faces you: y0 is its ridge"""
        s.rows(m, s.X, s.Y - y0, mat, t, **k)
    def side(s, m, x0, way, mat, t, p=0.0, **k):
        """a slope that runs away from you: x0 its ridge, way -1 falls to the left, 1 to the right.  p: how fast the verge drops as it goes out"""
        d = (s.X - x0) * way; d = d if way > 0 else d - 1; s.rows(m, s.Y - np.floor(p(d) if callable(p) else p * d), np.maximum(d, 0), mat, t, **k)

    def gable(s, cx, half, ya, p, deep, mat, kind='slate', lit=2, dim=4, verge=2, vm=None, ridge=True, left=None, right=None, **k):
        """a roof whose end faces you.  The ridge is the line between columns cx-1 and cx, half how far the slopes go out, ya where the point of the verge is, p how steep, deep how far back it runs.
        left / right: that side goes out further or less (a cat-slide).  p can be bend(...), for a roof that changes its pitch"""
        fall = p if callable(p) else lambda d: p * d
        L, Q = left or half, right or half; d = np.where(s.X < cx, cx - 1 - s.X, s.X - cx); y = ya + np.floor(fall(d)); inn = np.where(s.X < cx, d < L, d < Q); m = inn & (s.Y >= y - deep) & (s.Y < y)
        s.side(m & (s.X < cx), cx, -1, mat, lit, p, **k); s.side(m & (s.X >= cx), cx, 1, mat, dim, p, seed=7, **k)
        top = inn & (s.Y == y - deep); s.fill(top, mat, 6)
        if ridge:
            for x, t in ((cx - 2, lit - 1), (cx - 1, lit - 2), (cx, lit - 1), (cx + 1, dim)):
                yy = int(ya + np.floor(fall(cx - 1 - x if x < cx else x - cx)))
                for q in range(yy - deep + 1, yy): s.dot(mat, max(0, t + (1 if (q - ya) % 5 == 0 else 0)), (x, q))
        vm = vm or mat; v = inn & (s.Y >= y) & (s.Y < y + verge); s.fill(v & (s.X < cx), vm, lit - 1); s.fill(v & (s.X >= cx), vm, dim); s.fill(v & (s.Y == y + verge - 1), vm, 5); s.fill(inn & (s.Y == y + verge), vm, 7)
        for x, w in ((cx - L, L), (cx + Q - 1, Q)): yy = int(ya + np.floor(fall(w - 1))); s.vl(x, yy - deep, yy + verge, mat, 6)
        under = inn & (s.Y > y + verge) & (s.Y <= y + verge + 3); s.shade(under, 2); s.shade(inn & (s.Y == y + verge + 4), 1); return m
    def hip(s, x0, x1, E, deep, rise, run, mat, kind='slate', lit=2, face=3, dim=4, flat=None, lrun=None, rrun=None, frun=None, left=True, right=True, caps=True, **k):
        """a roof that falls to the front and to both sides.  Its eaves are a rectangle on the ground plan, x0..x1 wide and `deep` from front to back, E the screen row of the front eave; the top
        stands `rise` over them, `run` in from each side.  Seen from above and in front, so the back corners are up the screen and the outline comes in towards the top.  Where the four slopes
        don't meet there is a flat (flat = its material and tone).  Returns the corners of the top"""
        l, r, f = (run if v is None else v for v in (lrun, rrun, frun)); l, r = l if left else 0, r if right else 0; x1 += 1; a, b = x0 + l, x1 - r; top, back = E - f - rise, min(E - f - rise, E - deep + f - rise)
        F = s.poly((x0, E), (a, top), (b, top), (x1, E)); s.front(F, top, mat, face, kind=kind, **k)
        if l: m = s.poly((x0, E), (x0, E - deep), (a, back), (a, top)); s.side(m, a, -1, mat, lit, rise / l, kind=kind, **{**k, 'ch': 3, 'low': 0, 'top': 0})
        if r: m = s.poly((x1, E), (x1, E - deep), (b, back), (b, top)); s.side(m, b, 1, mat, dim, rise / r, kind=kind, **{**k, 'ch': 3, 'low': 0, 'top': 0})
        if E - deep < back: s.rows(s.poly((x0, E - deep), (x1, E - deep), (b, back), (a, back)), s.X, back - s.Y, mat, max(0, lit - 1), kind=kind, **{**k, 'low': 0, 'top': 0})      # a low roof: the back slope shows too
        if back < top: m = s.poly((a, back), (b, back), (b, top), (a, top)); fm, ft = flat or (mat, lit - 1); s.rows(m, s.X, s.Y - back, fm, ft, kind='plank' if flat else kind, ch=5 if flat else 4, top=0, low=0)
        if caps:
            if l: s.ln(x0, E - 1, a, top, mat, lit - 2 if lit > 1 else 0); s.ln(x0 + 1, E - 1, a + 1, top, mat, face + 1)
            if r: s.ln(x1 - 1, E - 1, b - 1, top, mat, face - 1); s.ln(x1, E - 1, b, top, mat, dim + 1)
        return a, b - 1, top, back
    def ridge(s, x0, x1, y, mat, t=1, h=2, step=6):
        """a row of ridge tiles, lit along the top, with their shadow on the slope under them"""
        s.b(x0, y, x1, y + h - 1, mat, t); s.hl(x0, x1, y + h - 1, mat, t + 1)
        for x in range(x0 + step - 1, x1, step): s.vl(x, y, y + h - 1, mat, t + 2)
        s.hl(x0, x1, y + h, mat, 5)
    def eave(s, x0, x1, y, mat, t=3, drop=4, tails=0, wood='oak', wx0=None, wx1=None):
        """the front edge of a roof: the ends of the last tiles catch the light, a dark board under them, then the shadow on the wall.  The wall runs wx0..wx1 and is narrower than the roof"""
        s.hl(x0, x1, y, mat, max(0, t - 2)); s.hl(x0, x1, y + 1, wood, 4); s.hl(x0, x1, y + 2, wood, 7); a, b = wx0 if wx0 is not None else x0, wx1 if wx1 is not None else x1
        s.sb(a, y + 3, b, y + 2 + drop - 1, 2); s.sb(a, y + 2 + drop, b, y + 2 + drop, 1)
        if tails:
            for x in range(a + 2, b - 1, tails): s.dot(wood, 2, (x, y + 3)); s.dot(wood, 4, (x + 1, y + 3)); s.dot(wood, 5, (x, y + 4), (x + 1, y + 4))

    def mansard(s, x0, x1, E, T, inset, mat, dp=10, curve=1.6, kind='slate', lit=1, face=2, dim=4, rib='bronze', crest=0, gutter='bronze', wx=None, drop=4, **k):
        """a steep roof with a flat top, its sides curving in.  E the row of the eave, T where the steep part stops, inset how far in it has come by then, dp how deep the house is on the screen (the flat
        top is a strip dp high).  Returns the corners of the flat top: x0, x1, y0, y1"""
        k = {**dict(ch=4, tw=6, top=1, low=1), **k}; w = lambda y: np.floor(inset * (1 - np.clip((y - T) / max(1, E - T), 0, 1)) ** curve + .5); a, b = w(s.Y), w(s.Y + dp); f = (s.Y >= T) & (s.Y < E) & (s.X >= x0 + a) & (s.X <= x1 - a); s.front(f, T, mat, face, kind=kind, **k); q = {**k, 'ch': 3, 'top': 0, 'low': 0}
        on = (s.Y >= T - dp) & (s.Y < E); s.side(on & (s.X >= x0 + b) & (s.X < x0 + a), x0 + inset, -1, mat, lit, 0, kind=kind, **q); s.side(on & (s.X <= x1 - b) & (s.X > x1 - a), x1 - inset, 1, mat, dim, 0, kind=kind, seed=5, **q)
        t = s.box(x0 + inset, T - dp, x1 - inset, T - 1); s.rows(t, s.Y, s.X, mat, max(0, lit - 1), kind='seam', ch=9, tw=99, top=0, low=0); s.shade(t & ((s.X - x0) % 11 == 0), 1); s.hl(x0 + inset, x1 - inset, T - dp, mat, 5)
        if rib:
            for y in range(T, E): i = int(np.floor(inset * (1 - (y - T) / max(1, E - T)) ** curve + .5)); s.dot(rib, 1, (x0 + i, y)); s.dot(rib, 4, (x0 + i + 1, y), (x1 - i, y)); s.dot(rib, 3, (x1 - i - 1, y))
            s.hl(x0 + inset, x1 - inset, T, rib, 1); s.hl(x0 + inset, x1 - inset, T + 1, rib, 4); s.hl(x0 + inset + 1, x1 - inset - 1, T + 2, mat, 5)
        if crest:
            for x in range(x0 + inset, x1 - inset + 1, 3): s.vl(x, T - crest, T - 1, rib or 'iron', 3 if (x - x0) % 9 else 1)
            s.hl(x0 + inset, x1 - inset, T - crest + 1, rib or 'iron', 2)
        c, d = wx or (x0 + 4, x1 - 4); s.hl(x0, x1, E, gutter, 0); s.hl(x0, x1, E + 1, gutter, 3); s.hl(x0, x1, E + 2, gutter, 6); s.sb(c, E + 3, d, E + 2 + drop, 2); s.sb(c, E + 3 + drop, d, E + 3 + drop, 1); return x0 + inset, x1 - inset, T - dp, T - 1
    def swell(s, m, n=1):
        """m and everything n pixels round it"""
        for i in range(n):
            p = np.pad(m, 1); m = p[1:-1, 1:-1] | p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]
            if i % 2 == 0: m = m | p[:-2, :-2] | p[:-2, 2:] | p[2:, :-2] | p[2:, 2:]
        return m
    def arched(s, x, y, w, h, lit=True, frame='bronze', stone='marble', t=1, cols=2, rows=3, arch=None, curtain=None, key=True, sill=True, light='glow', edge=2):
        """a tall window with a round head in a dressed stone surround, set back in the wall: x, y, w, h are the hole.  arch: how high the round part is (None: half the width; 0: square)"""
        r = w / 2 if arch is None else arch; m = s.box(x, y, x + w - 1, y + h - 1) if not r else s.box(x, int(y + np.ceil(r)), x + w - 1, y + h - 1) | s.disc(x + w / 2, y + r, w / 2, r) & (s.Y < y + np.ceil(r)); q = s.swell(m, edge) & (s.Y < y + h); s.fill(q, stone, t); s.shade(s.edge(q, -1, 0) | s.edge(q, 0, -1), -1); s.shade(s.edge(q, 1, 0), 2); s.fill(m, frame, 5); g = m & ~s.edge(m, -1, 0) & ~s.edge(m, 1, 0) & ~s.edge(m, 0, -1)
        k = (s.X - x) + (s.Y - y); s.fill(g, light if lit else 'glass', np.where(s.Y < y + 3, 3, np.where(s.Y < y + h * .4, 2, 1)) if lit else np.where(k % 9 == 3, 2, np.where(k % 9 == 4, 3, 4))); s.shade(s.edge(g, -1, 0) | s.edge(g, 0, -1), 1)
        if curtain: s.fill(g & (s.edge(g, -1, 0) | (s.X == x + 2) & (s.Y < y + h * .5)), curtain, 2); s.fill(g & (s.edge(g, 1, 0) | (s.X == x + w - 3) & (s.Y < y + h * .5)), curtain, 3)
        for c in range(1, cols): s.fill(g & (s.X == x + round(c * w / cols) - (w % 2 == 0 and c * 2 > cols)), frame, 3)
        for c in range(1, rows): s.fill(g & (s.Y == y + round(c * h / rows)), frame, 3)
        if key: s.b(x + w // 2 - 1, y - edge, x + (w - 1) // 2 + 1, y - 1, stone, max(0, t - 1)); s.vl(x + (w - 1) // 2 + 1, y - edge, y - 1, stone, t + 2)
        if sill: s.hl(x - edge, x + w + edge - 1, y + h, stone, 0); s.hl(x - edge, x + w + edge - 1, y + h + 1, stone, t + 3); s.sb(x - edge + 1, y + h + 2, x + w + edge, y + h + 2, 1)
    def balcony(s, x0, x1, y, h=7, stone='marble', t=1, drop=3, mat='iron', every=2):
        """an iron balcony on a stone shelf: y is the top of its rail.  What is painted behind shows through the bars"""
        s.sb(x0 + 1, y + h + 2, x1 + 2, y + h + 1 + drop, 2)
        for i, x in enumerate(range(x0, x1 + 1, every)): s.vl(x, y + 1, y + h - 1, mat, 4 if x < x1 - 4 else 5)
        for x in range(x0 + 2, x1 - 1, 6): s.dot(mat, 3, (x + 1, y + 2), (x + 1, y + h - 3), (x - 1, y + h // 2), (x + 3, y + h // 2))
        s.hl(x0, x1, y, mat, 2); s.hl(x0, x1, y + h - 1, mat, 5); s.b(x0 - 1, y + h, x1 + 1, y + h + 1, stone, t); s.hl(x0 - 1, x1 + 1, y + h, stone, 0); s.hl(x0 - 1, x1 + 1, y + h + 1, stone, t + 2); s.b(x1 - 1, y + h, x1 + 1, y + h + 1, stone, t + 3)
    def pilaster(s, x, y0, y1, w=5, stone='marble', t=1):
        """a flat column on a wall, with its head and its foot"""
        s.b(x, y0, x + w - 1, y1, stone, t); s.vl(x, y0, y1, stone, max(0, t - 1)); s.vl(x + w - 1, y0, y1, stone, t + 2); s.vl(x + w, y0 + 2, y1, stone, t + 3); s.b(x - 1, y0, x + w, y0 + 2, stone, max(0, t - 1)); s.hl(x - 1, x + w, y0 + 3, stone, t + 3); s.b(x - 1, y1 - 2, x + w, y1, stone, t); s.hl(x - 1, x + w, y1 - 2, stone, max(0, t - 1)); s.hl(x - 1, x + w, y1, stone, t + 3)
    def cornice(s, x0, x1, y, stone='marble', t=1, h=4, teeth=4):
        """the shelf at the top of a wall, with a row of teeth and the shadow it throws"""
        s.b(x0, y, x1, y + h - 1, stone, t); s.hl(x0, x1, y, stone, 0); s.hl(x0, x1, y + h - 2, stone, t + 1); s.hl(x0, x1, y + h - 1, stone, t + 3); s.b(x1 - 3, y, x1, y + h - 1, stone, t + 2)
        s.sb(x0 + 2, y + h, x1 - 2, y + h + 2, 2)
        if teeth: [s.b(x, y + h, x + 1, y + h, stone, t + 1) for x in range(x0 + 3, x1 - 3, teeth)]
    def tub(s, x, y, kind='ball', pot='terra', flower=None):
        """a small tree in a pot, 9 wide; y the foot of the pot.  kind: ball, cone, two (one ball over another)"""
        if kind == 'cone': m = s.poly((x + 4.5, y - 17), (x + 9.4, y - 5), (x - .4, y - 5))
        elif kind == 'two': m = s.disc(x + 4.5, y - 9, 4.2) | s.disc(x + 4.5, y - 16, 3)
        else: m = s.disc(x + 4.5, y - 11, 4.6, 5)
        if kind != 'cone': s.vl(x + 4, y - 8, y - 4, 'wood', 4)
        s.fill(m, 'leaf', 3); s.shade(m & (s.X + s.Y > x + y - 5), 1); s.shade(m & (hsh(s.X, s.Y, 5) < .22), -1); s.shade(s.edge(m, -1, 0) | s.edge(m, 0, -1), -1); s.shade(s.edge(m, 1, 0) | s.edge(m, 0, 1), 1)
        if flower: s.dot(flower, 1, (x + 2, y - 11), (x + 5, y - 13), (x + 6, y - 9), (x + 3, y - 8))
        s.b(x + 2, y - 4, x + 6, y, pot, 3); s.hl(x + 1, x + 7, y - 4, pot, 1); s.vl(x + 6, y - 3, y, pot, 5); s.hl(x + 2, x + 6, y, pot, 6)
    def cone(s, cx, r, tip, base, mat, bend=3, ch=4, tw=5, lit=1, flare=0, kind='slate'):
        """a pointed round roof: r at the foot, its courses bend round it, lit on the left, dark on the right"""
        h = base - tip; u = (s.Y + .5 - tip) / h; w = r * u + flare * np.clip(u - .7, 0, 1) / .3; z = np.where(w > 0, (s.X + .5 - cx) / np.maximum(w, .01), 9); y = s.Y - bend * np.sqrt(np.clip(1 - z * z, 0, 1)) * u; m = (abs(z) <= 1) & (y < base - bend) & (s.Y >= tip); m |= (abs(z) <= 1) & (s.Y < base - bend) & (s.Y >= tip)
        a = np.floor(np.arcsin(np.clip(z, -1, 1)) * r * 1.0).astype(int) + 200; t = np.where(z < -.72, lit + 1, np.where(z < -.2, lit, np.where(z < .3, lit + 2, np.where(z < .72, lit + 3, lit + 4)))); s.rows(m, a, np.floor(np.maximum(y - tip, 0)), mat, t, kind=kind, ch=ch, tw=tw, top=0, low=1); return m
    def dome(s, cx, r, base, h, mat, ribs=5, bend=2):
        """a round roof in sheet metal, its ribs running to the top"""
        u = np.clip((base - s.Y - .5) / h, 0, 1); w = r * np.sqrt(np.clip(1 - u * u, 0, 1)); z = np.where(w > 0, (s.X + .5 - cx) / np.maximum(w, .01), 9); m = (abs(z) <= 1) & (s.Y >= base - h) & (s.Y < base + np.floor(bend * np.sqrt(np.clip(1 - np.clip(z, -1, 1) ** 2, 0, 1))))
        t = np.where(z < -.75, 2, np.where(z < -.25, 1, np.where(z < .2, 2, np.where(z < .6, 3, 4)))); s.fill(m, mat, t); k = np.floor((np.arcsin(np.clip(z, -1, 1)) / np.pi + .5) * ribs * 2).astype(int); e = np.zeros_like(m); e[:, 1:] = k[:, 1:] != k[:, :-1]; s.shade(m & e, 1); g = m & (z > -.5) & (z < -.3) & (u > .25) & (u < .8); s.shade(g, -1); return m
    def drum(s, cx, r, y0, y1, mat, kind='plaster', t=2, bend=2, seed=3):
        """a round wall"""
        z = (s.X + .5 - cx) / r; m = (abs(z) <= 1) & (s.Y >= y0) & (s.Y <= y1 + np.floor(bend * np.sqrt(np.clip(1 - z * z, 0, 1)))); s.wall(m, mat, kind, t, seed, right=0, left=0)
        s.shade(m & (z > .35), 1); s.shade(m & (z > .7), 1); s.shade(m & (z < -.35) & (z > -.8), -1); return m
    def sag(s, x0, x1, y0, y1, by):
        """an old roof: the middle of it has gone down by `by` pixels.  Moves what is painted between y0 and y1"""
        for x in range(x0, x1 + 1):
            k = int(round(by * np.sin(np.pi * (x - x0) / (x1 - x0))))
            if k:
                for q in (s.m, s.t, s.on): c = q[y0:y1 + 1, x].copy(); q[y0 + k:y1 + 1, x] = c[:len(c) - k]
                s.on[y0:y0 + k, x] = False
    def rail(s, x0, x1, y, h=8, mat='iron', step=3, t=3):
        """an iron or timber railing in front of what is there"""
        for x in range(x0, x1 + 1, step): s.vl(x, y, y + h - 1, mat, t + 1)
        s.hl(x0, x1, y, mat, t - 1); s.hl(x0, x1, y + 1, mat, t + 2); s.hl(x0, x1, y + h - 1, mat, t + 1); s.vl(x0, y, y + h - 1, mat, t); s.vl(x1, y, y + h - 1, mat, t + 2)

    # ---- walls
    def wall(s, m, mat, kind='plaster', t=2, seed=0, right=5, left=1):
        """right: how wide the dark side of it is"""
        q = s.seed * 31 + seed; X, Y = s.X, s.Y; o = np.zeros_like(X); cols = np.where(m.any(0))[0]; x0, x1 = cols[0], cols[-1]
        if kind == 'plaster':
            v = hsh(X // 3, Y // 2, q); w = hsh(X // 9, Y // 7, q + 2); o = np.where((v < .06) & (w < .5), 1, np.where((v > .95) & (w > .5), -1, 0))
        elif kind == 'brick':
            k = Y // 3; e = (X + (k % 2) * 3) % 6; j = (X + (k % 2) * 3) // 6; v = hsh(k, j, q); show = hsh(X // 13, Y // 9, q + 4) < .62
            o = np.where(v < .10, -1, np.where(v > .87, 1, 0)); o = np.where((Y % 3 == 2) & show, 1, o); o = np.where((e == 0) & show & (Y % 3 != 2), 1, o)
        elif kind == 'stone':
            k = Y // 5; w = 8 + (hsh(k, q) * 4).astype(int); e = (X + (hsh(k, q + 1) * 9).astype(int)) % w; j = (X + (hsh(k, q + 1) * 9).astype(int)) // w; v = hsh(k, j, q); o = np.where(v < .22, -1, np.where(v > .8, 1, 0)); o = np.where((Y % 5 == 4) | (e == 0), 2, o); o = np.where((Y % 5 == 0) & (e != 0) & (v < .6), o - 1, o)
        elif kind == 'rubble':
            k = Y // 4; e = (X + (hsh(k, q + 1) * 7).astype(int)) % 6; j = (X + (hsh(k, q + 1) * 7).astype(int)) // 6; v = hsh(k, j, q); o = np.where(v < .3, -1, np.where(v > .72, 1, 0)); o = np.where((Y % 4 == 3) & (v < .85) | (e == 0) & (v > .2), 2, o)
        elif kind == 'board':
            k = Y // 4; v = hsh(k, X // 19, q); o = np.where(Y % 4 == 3, 1, np.where(Y % 4 == 0, -1, 0)); o = np.where((hsh(k, X, q) < .03) & (Y % 4 != 3), 1, o)
        elif kind == 'plank':
            k = X // 5; o = np.where(X % 5 == 4, 2, np.where(X % 5 == 0, -1, 0)); o = np.where((hsh(k, Y // 3, q) < .10) & (X % 5 == 2), 1, o)
        side = X > x1 - right + (hsh(Y // 4, q + 8) * 2).astype(int); s.fill(m, mat, np.clip(t + o + side, 0, 6)); s.shade(m & (X < x0 + left), -1)
    def foot(s, x0, x1, y0, y1, mat='stone', t=2, out=1):
        """a plinth that sticks out: a lit ledge, the face, dirt at the bottom of it"""
        s.b(x0 - out, y0, x1 + out, y1, mat, t + 1); s.hl(x0 - out, x1 + out, y0, mat, t - 1); s.hl(x0 - out, x1 + out, y1, mat, 5)
        for x in range(x0 + 5, x1, 11): s.dot(mat, t + 3, *[(x + int(hsh(x, s.seed) * 4), y) for y in range(y0 + 1, y1)])
        s.b(x1 - 3, y0 + 1, x1 + out, y1, mat, t + 2)
    def quoins(s, x, y0, y1, side, mat='stone', t=1, step=5, w=(5, 3)):
        """dressed stones up a corner, long and short"""
        for i, y in enumerate(range(y1, y0 - 1, -step)):
            k = w[i % 2]; a, b = (x, x + k - 1) if side < 0 else (x - k + 1, x); y2 = max(y0, y - step + 1); s.b(a, y2, b, y, mat, t + (side > 0) + (i % 3 == 1)); s.hl(a, b, y, mat, t + 3); s.hl(a, b, y2, mat, max(0, t - 1 + (side > 0)))
    def band(s, x0, x1, y, mat='stone', t=1, h=2, out=1):
        """a string course: light on top, its shadow under it"""
        s.b(x0 - out, y, x1 + out, y + h - 1, mat, t); s.hl(x0 - out, x1 + out, y + h - 1, mat, t + 2); s.sb(x0, y + h, x1, y + h, 2); s.b(x1 - 4, y, x1 + out, y + h - 1, mat, t + 2)
    def jetty(s, x0, x1, y, wood='oak', step=8, h=3, drop=3):
        """an upper floor that sticks out over the one below: a beam, the ends of its joists, and the dark under it"""
        s.b(x0, y, x1, y + h - 1, wood, 2); s.hl(x0, x1, y, wood, 1); s.hl(x0, x1, y + h - 1, wood, 5); s.sb(x0, y + h, x1, y + h + drop - 1, 2); s.sb(x0, y + h + drop, x1, y + h + drop, 1)
        for x in range(x0 + 3, x1 - 2, step): s.b(x, y + h, x + 2, y + h + 1, wood, 3); s.hl(x, x + 2, y + h + 1, wood, 6)
    def post(s, x, y0, y1, wood='oak', w=3, t=2): s.b(x, y0, x + w - 1, y1, wood, t); s.vl(x, y0, y1, wood, t - 1); s.vl(x + w - 1, y0, y1, wood, 5)
    def beam(s, x0, x1, y, wood='oak', h=2, t=2): s.b(x0, y, x1, y + h - 1, wood, t); s.hl(x0, x1, y, wood, t - 1); s.hl(x0, x1, y + h - 1, wood, 5)
    def brace(s, x0, y0, x1, y1, wood='oak', t=3, w=2): s.ln(x0, y0, x1, y1, wood, t, w); s.ln(x0, y0 + w, x1, y1 + w, wood, 5) if abs(x1 - x0) >= abs(y1 - y0) else s.ln(x0 + w, y0, x1 + w, y1, wood, 5)

    # ---- openings
    def win(s, x, y, w, h, cols=2, rows=2, frame='white', lit=False, sill='stone', arch=False, dead=False, lintel=None, blind=0, curtain=None):
        """w by h with its frame.  Set back: the top of the glass is in the shade of the wall"""
        g = 'lamp' if lit else 'glass'; f = 6 if frame in ('oak', 'wood') else 5; s.b(x, y, x + w - 1, y + h - 1, frame, f); s.b(x + 1, y + 1, x + w - 2, y + h - 1, frame, 2 if frame not in ('oak',) else 3); s.b(x + 2, y + 2, x + w - 3, y + h - 2, 'dark' if dead else g, 5 if dead else 2 if lit else 4)
        if not dead:
            for j in range(y + 2, y + h - 1):
                for i in range(x + 2, x + w - 2):
                    k = (i - x) + (j - y)
                    if lit: s.dot(g, 1 if j > y + h // 2 - 1 else 2, (i, j))
                    elif (k - 2) % 9 in (3, 4): s.dot(g, 2 if (k - 2) % 9 == 3 else 3, (i, j))
            s.hl(x + 2, x + w - 3, y + 2, g, 4 if lit else 6); s.vl(x + 2, y + 2, y + h - 2, g, 3 if lit else 5)
        if blind: s.b(x + 2, y + 2, x + w - 3, y + 1 + blind, 'cloth', 2); s.hl(x + 2, x + w - 3, y + 1 + blind, 'cloth', 4)
        if curtain: s.vl(x + 2, y + 2, y + h - 2, curtain, 2); s.vl(x + w - 3, y + 2, y + h - 2, curtain, 3); s.dot(curtain, 2, (x + 3, y + 3), (x + 3, y + 2)); s.dot(curtain, 3, (x + w - 4, y + 3), (x + w - 4, y + 2))
        for c in range(1, cols): s.vl(x + 1 + round(c * (w - 2) / cols) - (1 if (w - 2) % cols and c * 2 >= cols else 0), y + 2, y + h - 2, frame, 2 if frame != 'oak' else 3)
        for r in range(1, rows): s.hl(x + 2, x + w - 3, y + 1 + round(r * (h - 2) / rows), frame, 3)
        if arch:
            for i, c in ((0, 2), (1, 1)):
                pass
        if sill: s.hl(x - 1, x + w, y + h, sill, 1); s.hl(x - 1, x + w, y + h + 1, sill, 4); s.sb(x, y + h + 2, x + w, y + h + 2, 1)
        if lintel: s.b(x - 1, y - 2, x + w, y - 1, lintel, 2); s.hl(x - 1, x + w, y - 2, lintel, 1)
    def shutters(s, x, y, w, h, mat='fir', sw=4, left='open', right='open'):
        """a pair for the window at x, y, w by h.  open, half, gone, hung (off one hinge)"""
        for k, a, way in ((left, x - sw, -1), (right, x + w, 1)):
            if k == 'gone': s.dot('iron', 4, (x - 1 if way < 0 else x + w, y + 2), (x - 1 if way < 0 else x + w, y + h - 3)); continue
            ww = sw if k != 'half' else 2; a = a if way > 0 else x - ww; dy = 1 if k == 'hung' else 0; s.b(a, y + dy, a + ww - 1, y + h - 1 + dy, mat, 3); s.vl(a, y + dy, y + h - 1 + dy, mat, 2 if way < 0 else 3); s.vl(a + ww - 1, y + dy, y + h - 1 + dy, mat, 5)
            for j in range(y + 2 + dy, y + h - 2 + dy, 2): s.hl(a + 1, a + ww - 2, j, mat, 5)
            s.hl(a, a + ww - 1, y + dy, mat, 1); s.hl(a, a + ww - 1, y + h - 1 + dy, mat, 6); s.sb(a + 1, y + h + dy, a + ww, y + h + dy, 2)
            if way > 0: s.sb(a + ww, y + 1 + dy, a + ww, y + h + dy, 1)
    def flowers(s, x, w, y, *cols, wood='wood'):
        """a box of them under a window"""
        s.b(x, y + 1, x + w - 1, y + 3, wood, 3); s.hl(x, x + w - 1, y + 3, wood, 6); s.vl(x + w - 1, y + 1, y + 3, wood, 5); s.sb(x + 1, y + 4, x + w, y + 4, 2)
        for i in range(w):
            v = hsh(x + i, y, s.seed); s.dot('leaf', 3 if v < .5 else 4, (x + i, y + 1)); s.dot('leaf', 2 if v > .4 else 4, (x + i, y))
            if v > .62: s.dot('leaf', 3, (x + i, y + 2))
            if i % 3 == 1 or v > .8: s.dot(cols[(i // 2) % len(cols)], 1 if v < .6 else 2, (x + i, y - 1 if v > .35 else y))
    def door(s, x, y, w, h, mat='wood', arch=0, planks=True, knob=1, frame=None, light=0, step='stone', t=3):
        """x, y the corner of the hole; the foot of it is y + h - 1.  arch: how far the top corners come down"""
        m = s.box(x, y, x + w - 1, y + h - 1)
        for i in range(arch): c = int(np.ceil(arch - np.sqrt(max(0, arch * arch - (arch - i - .5) ** 2)))); m &= ~(s.box(x, y + i, x + c - 1, y + i) | s.box(x + w - c, y + i, x + w - 1, y + i))
        if frame:
            q = m.copy()
            for dx, dy in ((-1, 0), (1, 0), (0, -1), (-2, 0), (2, 0), (0, -2), (-1, -1), (1, -1)):
                z = np.zeros_like(m); H, W = m.shape; z[max(0, dy):H + min(0, dy), max(0, dx):W + min(0, dx)] = m[max(0, -dy):H - max(0, dy), max(0, -dx):W - max(0, dx)]; q |= z
            q &= s.Y <= y + h - 1; s.fill(q, frame, 2); s.fill(s.edge(q, 1, 0) | s.edge(q, 0, -1) & (s.X > x + w // 2), frame, 3); s.fill(s.edge(q, -1, 0) | s.edge(q, 0, -1) & (s.X <= x + w // 2), frame, 1); s.shade(s.edge(q, 1, 0), 1)
            for j in range(y + arch, y + h, 4): s.dot(frame, 4, (x - 2, j), (x - 1, j), (x + w, j), (x + w + 1, j))
        s.fill(m, mat, t); s.fill(s.edge(m, 0, -1) | s.edge(m, -1, 0), mat, 7); s.fill(s.edge(m, 1, 0), mat, 6)
        if planks:
            for i in range(x + 3, x + w - 2, 3): s.shade(m & (s.X == i), 2); s.shade(m & (s.X == i + 1) & (s.t < 6), -1)
        s.shade(m & (s.Y <= y + 2 + arch // 2) & (s.Y > y), 1)
        if light: s.b(x + 2, y + 2 + arch // 2, x + w - 3, y + 1 + arch // 2 + light, 'lamp', 1); s.hl(x + 2, x + w - 3, y + 2 + arch // 2, 'lamp', 3)
        if knob: s.dot('brass', 1, (x + w - 4 if knob > 0 else x + 3, y + h * 3 // 5)); s.dot('brass', 4, (x + w - 4 if knob > 0 else x + 3, y + h * 3 // 5 + 1))
        if step: s.b(x - 2, y + h - 2, x + w + 1, y + h - 1, step, 2); s.hl(x - 2, x + w + 1, y + h - 2, step, 0); s.hl(x - 2, x + w + 1, y + h - 1, step, 5)

    # ---- things on a house
    def stack(s, x, y, w, h, mat='brick', cap='stone', pots=0, fall=6, on=2):
        """a chimney: x, y its top left, h how much of the front of it shows.  You see down into it, its right side is dark, and it throws a shadow down the slope to its right"""
        s.shade(s.poly((x + w, y + 4), (x + w + fall, y + 4 + fall), (x + w + fall, y + h + fall - 1), (x + fall // 2, y + h + fall - 1), (x + 1, y + h)), on)
        s.b(x, y + 4, x + w - 1, y + h - 1, mat, 3)
        for j in range(y + 6, y + h - 1, 3):
            s.hl(x, x + w - 1, j, mat, 4)
            for i in range(x + (j // 3 % 2) * 2, x + w, 4): s.vl(i, j - 2, j - 1, mat, 4)
        s.vl(x, y + 4, y + h - 1, mat, 2); s.b(x + w - 2, y + 4, x + w - 1, y + h - 1, mat, 5); s.hl(x, x + w - 1, y + 5, mat, 5)
        s.b(x - 1, y, x + w, y + 4, cap, 1); s.b(x + 1, y + 1, x + w - 2, y + 2, 'dark', 6); s.hl(x - 1, x + w, y, cap, 0); s.hl(x - 1, x + w, y + 3, cap, 2); s.hl(x - 1, x + w, y + 4, cap, 5); s.vl(x + w, y, y + 4, cap, 4)
        s.hl(x, x + w - 1, y + h, mat, 7)
        for i in range(pots):
            px = x + 1 + i * 4; s.b(px, y - 4, px + 2, y + 1, 'terra', 3); s.vl(px, y - 4, y + 1, 'terra', 2); s.vl(px + 2, y - 4, y + 1, 'terra', 5); s.hl(px, px + 2, y - 4, 'terra', 1); s.dot('dark', 6, (px + 1, y - 4))
    def dormer(s, cx, y, w, h, mat, kind='slate', wall='cream', p=1.0, back=9, lit=True, frame='white', over=2, fall=5, cols=2):
        """a window that stands out of a slope under a little roof of its own.  cx its middle, y the point of its verge, w and h its face"""
        x0 = cx - w // 2; x1 = x0 + w - 1; eav = y + int(p * (w // 2 + over)); s.shade(s.poly((x1 + 1, eav), (x1 + 1 + fall, eav + fall), (x1 + 1 + fall, eav + h + 3), (x0 + 3, eav + h + 3), (x0 + 3, eav + h)), 2)
        d = np.where(s.X < cx, cx - 1 - s.X, s.X - cx); f = s.box(x0, y, x1, eav + h - 1) & (s.Y >= y + np.floor(p * d)); s.fill(f, wall, 2); s.fill(f & (s.X >= x1 - 1), wall, 4); s.fill(f & (s.X == x0), wall, 1)
        s.win(x0 + 2, eav - 1, w - 4, h - 1, cols, 2, frame, lit, sill=None); s.hl(x0 - 1, x1 + 1, eav + h - 1, wall, 1); s.hl(x0 - 1, x1 + 1, eav + h, wall, 6)
        s.gable(cx, w // 2 + over, y, p, back, mat, kind, 1, 4, 1, ch=3, tw=5, top=0, low=0)
    def ivy(s, m, seed=0, thick=.62):
        v = hsh(s.X // 2, s.Y // 2, s.seed + seed); w = hsh(s.X, s.Y, s.seed + seed + 1); m = m & (v < thick); s.fill(m, 'leaf', np.where(w < .22, 2, np.where(w < .62, 3, 4))); s.fill(s.edge(m, 0, 1), 'leaf', 5); s.shade(s.box(0, 0, 0, 0), 1)
    def barrel(s, x, y, mat='wood'):
        """x, y its top left; 9 by 11"""
        s.b(x, y + 1, x + 8, y + 9, mat, 3); s.b(x + 1, y, x + 7, y + 10, mat, 3); s.vl(x + 1, y + 1, y + 9, mat, 2); s.vl(x + 2, y + 2, y + 9, mat, 1); s.b(x + 6, y + 1, x + 8, y + 9, mat, 5); s.b(x + 1, y, x + 7, y + 1, mat, 1); s.hl(x + 2, x + 6, y + 1, mat, 4)
        for j in (y + 3, y + 8): s.hl(x, x + 8, j, 'iron', 3); s.dot('iron', 1, (x + 2, j))
        s.hl(x + 1, x + 7, y + 10, mat, 7); s.vl(x, y + 2, y + 8, mat, 6)
    def crate(s, x, y, w=10, h=9, mat='wood'):
        s.b(x, y, x + w - 1, y + h - 1, mat, 3); s.b(x, y, x + w - 1, y + 2, mat, 1); s.hl(x, x + w - 1, y + 3, mat, 5); s.vl(x, y, y + h - 1, mat, 6); s.vl(x + w - 1, y, y + h - 1, mat, 7); s.hl(x, x + w - 1, y + h - 1, mat, 7); s.ln(x + 2, y + 5, x + w - 3, y + h - 2, mat, 5); s.hl(x, x + w - 1, y, mat, 6)
    def pot(s, x, y, flower='red', mat='terra'):
        """6 by 9, a plant in it"""
        s.b(x + 1, y + 5, x + 5, y + 8, mat, 3); s.hl(x, x + 6, y + 5, mat, 1); s.vl(x + 5, y + 5, y + 8, mat, 5); s.hl(x + 1, x + 5, y + 8, mat, 6)
        for i, j, t in ((1, 4, 3), (2, 4, 4), (3, 4, 3), (4, 4, 4), (5, 4, 5), (0, 3, 2), (1, 3, 2), (2, 3, 3), (3, 3, 2), (4, 3, 4), (5, 3, 3), (6, 3, 5), (1, 2, 2), (2, 2, 3), (4, 2, 3), (5, 2, 4), (3, 1, 2)): s.dot('leaf', t, (x + i, y + j))
        for i, j, t in ((1, 2, 1), (4, 1, 1), (3, 3, 2), (5, 3, 2), (2, 0, 1)): s.dot(flower, t, (x + i, y + j))
    def lampion(s, x, y): s.b(x, y, x + 3, y + 5, 'iron', 5); s.b(x + 1, y + 1, x + 2, y + 4, 'lamp', 1); s.hl(x, x + 3, y, 'iron', 3); s.dot('iron', 4, (x + 1, y - 1), (x + 2, y - 1)); s.dot('lamp', 0, (x + 1, y + 2))

    def swap(s, **k):
        """the same house in other paint: swap(brick='sage')"""
        m = s.m.copy()
        for a, b in k.items(): s.m[m == MI[a]] = MI[b]
    def lean(s, by):
        """the whole house leans: its top is `by` dots over from its foot"""
        for y in range(s.H):
            k = int(round(by * (s.H - 1 - y) / s.H))
            for q in (s.m, s.t, s.on):
                r = np.roll(q[y], k); q[y] = r
                if k > 0: s.on[y, :k] = False
                elif k < 0: s.on[y, k:] = False
    def awning(s, x0, x1, y, h=6, a='red', b='cloth', step=4):
        """striped canvas over a shop window: it comes out towards you, so the front of it is the light part"""
        for i, x in enumerate(range(x0, x1 + 1)):
            c = a if (i // step) % 2 == 0 else b; s.vl(x, y, y + h - 1, c, 2); s.vl(x, y, y + 1, c, 3); s.vl(x, y + h - 2, y + h - 1, c, 1)
            if i % step not in (0, step - 1): s.dot(c, 3, (x, y + h))
            else: s.dot(c, 5, (x, y + h - 1))
        s.hl(x0, x1, y, 'iron', 4); s.shade(s.box(x1 - 2, y + 1, x1, y + h), 1); s.sb(x0 + 1, y + h + 1, x1, y + h + 3, 2)
    def steps(s, x0, x1, y0, y1, mat='stone', each=3):
        """a flight that comes straight out towards you"""
        for i, y in enumerate(range(y0, y1 + 1, each)): s.b(x0, y, x1, y, mat, 0); s.b(x0, y + 1, x1, min(y1, y + each - 2), mat, 2) if each > 2 else None; s.hl(x0, x1, min(y1, y + each - 1), mat, 4)
        s.vl(x1, y0, y1, mat, 5); s.vl(x0, y0, y1, mat, 1)
    def bird(s, x, y, body='wood', way=1):
        """a small one sitting: 5 by 5"""
        r = ['.aa..', '.aab.', 'caaa.', '.dda.', '..e..']; s.art(x, y, r, {'a': (body, 2), 'b': ('dark', 6), 'c': (body, 5), 'd': ('cream', 1), 'e': (body, 6)}, way < 0)
    def bench(s, x0, x1, y): s.b(x0, y, x1, y + 1, 'wood', 2); s.hl(x0, x1, y, 'wood', 1); s.hl(x0, x1, y + 2, 'wood', 6); s.b(x0 + 1, y + 2, x0 + 2, y + 5, 'wood', 5); s.b(x1 - 2, y + 2, x1 - 1, y + 5, 'wood', 5)
    def board(s, x, y, w, h, mat='wood', t=2): s.b(x, y, x + w - 1, y + h - 1, mat, t); s.hl(x, x + w - 1, y, mat, max(0, t - 2)); s.vl(x + w - 1, y, y + h - 1, mat, t + 3); s.hl(x, x + w - 1, y + h - 1, mat, 6); s.vl(x, y, y + h - 1, mat, t + 2); s.sb(x + 1, y + h, x + w, y + h, 1)

    def night(s, lights=('lamp', 'glow', 'ember', 'volt')):
        """the lights go out: every pane that was lit is black glass with a little of the sky in it, and whoever stood in it isn't there"""
        on = np.isin(s.m, [MI[k] for k in lights]) & s.on; who = (s.m == MI['dark']) & (s.t >= 3) & (s.t <= 5) & s.on; got = on.copy()
        for _ in range(9): n = got.copy(); n[1:] |= got[:-1]; n[:-1] |= got[1:]; n[:, 1:] |= got[:, :-1]; n[:, :-1] |= got[:, 1:]; got = n & (on | who)
        top = got & ~np.roll(got, 1, 0); s.fill(got, 'glass', np.where(top, 7, 6)); s.fill(got & ((s.X + s.Y) % 23 < 2) & ~top, 'glass', 5); hung = np.isin(s.m, [MI[k] for k in ('gold', 'red', 'violet', 'pink', 'cloth')]) & s.on; near = got.copy()
        for _ in range(5): n = near.copy(); n[1:] |= near[:-1]; n[:-1] |= near[1:]; n[:, 1:] |= near[:, :-1]; n[:, :-1] |= near[:, 1:]; near = n & (got | hung)
        s.shade(near & ~got, 3); return got                                                          # and the curtains have no light behind them

    # ---- done (the shadow on the ground isn't painted here: tools/art/hand_houses.py lays the same one round every building)
    def picture(s, scale=1):
        a = np.zeros((s.H, s.W, 4), np.uint8); a[s.on, :3] = TAB[s.m[s.on], s.t[s.on]]; a[s.on, 3] = 255; return a.repeat(scale, 0).repeat(scale, 1)
    def outline(s, n=5):
        """what stands against the sky or the ground gets a line in its own darkest colour, not black; the lit side a softer one"""
        p = np.pad(s.on, 1); q = p[1:-1, 1:-1]; e = q & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]); inside = (s.X > 0) & (s.X < s.W - 1) & (s.Y > 0)
        s.t[e & (s.t < n)] = n; r = q & ~p[1:-1, 2:] | q & ~p[2:, 1:-1]; s.t[r & (s.t < 7)] = np.maximum(s.t[r & (s.t < 7)], 6)
