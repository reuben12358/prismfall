"""sketch.py - a map drawn square by square (Claude 2026-12-28).  Two drawings, both by hand; nothing is placed that isn't in them.

LEVELS, how high the ground is:      "4-6| 5:28 4:30 3"         rows 4 to 6: height 5 up to column 28, 4 up to column 30, 3 from there on
COVER, what is on it, a letter a tile: "4-6| 0 #*26 31 _*5 40 hhf"    from column 0 twenty-six of #, from column 31 five of _, from column 40 h h f
A later line goes over an earlier one, so a big wood is laid first and its edge is cut afterwards, tile by tile.

    .    open ground            _ = +  the first, second and third road       #  deep wood: in the shade, shut, trees shoulder to shoulder
    ~    water                  "    tall grass                               ^  steps up the face they stand on
    `    grass, where the ground is something else
    %    the other water (a pond where ~ is the sea)     wood2={'&': [trees]}  a second kind of deep wood under its own letter
    ,    a tuft                 h    a bush, shut                             :  rock underfoot

Everything else is in the map's own KEY: a letter for a tree (its foot: the left cell of two, the middle of three), a stone, a flower bed.
A house goes down by its door: house('blue_cot', 14, 41)."""
from natural.land import *
import re
from natural.life import settle, DOES as _DOES
_M = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def _grid(txt, W, H, fill, levels=False):
    g = np.full((H, W), fill)
    for ln in txt.strip('\n').split('\n'):
        ln = ln.split('//')[0].rstrip()
        if not ln.strip(): continue
        a, b = ln.split('|', 1); a = [int(v) for v in a.strip().split('-')]; y0, y1 = a[0], a[-1]; t = b.split()
        if levels:
            x = 0
            for w in t:
                v, _, e = w.partition(':'); e = int(e) if e else W; g[y0:y1 + 1, x:e] = int(v); x = e
        else:
            for x, p in zip(t[::2], t[1::2]):
                x = int(x); m = re.fullmatch(r'(.)\*(\d+)', p); p = m[1] * int(m[2]) if m else p
                for i, c in enumerate(p):
                    if x + i < W: g[y0:y1 + 1, x + i] = c
    return g


class Sketch(Land):
    def __init__(self, W, H, tid, rock, levels, cover, key=None, wood=None, seed=1, water=None, floor=None, shade='g', roads=(), steps='wood', tall=4838, rocky=(), pitch=(3, 2), lean=(0, 1), at=(0, 0), sand='Sand shore_2', pond=None, ease=True, hedge=None, ground=None, wood2=None):
        super().__init__(W, H, tid, rock, seed, water); self.floor = floor; self.hedge = [K.P1(t) if isinstance(t, str) else t for t in (themes.TINT['hedge_' + hedge] if isinstance(hedge, str) else hedge or (4852, 4853, 4854))]
        if ground: self.ground = [[ground] * 2] * 2 if isinstance(ground, int) else ground
        self.key = dict(key or {}); self.shadeset = shade; self.tallid = tall
        self.ht = _grid(levels, W, H, 0, True).astype(int); ease and self.settle(); c = self.c = _grid(cover, W, H, '.')
        self.wet |= (c == '~') | (c == '%'); self.green |= c == '%'; self.other = RC.vauto(pond[2], pond[1], 0) if pond else None; self.wild = c == '#'; self.others = [(c == k, v) for k, v in (wood2 or {}).items()]; self.noplant = np.zeros((H, W), bool); self.cleared = self.noplant.copy(); self.tall |= c == '"'
        for ch, spec in zip('_=+', roads): self.road(spec, c == ch)
        for y, x in np.argwhere(c == ','): self.tile('gr_tuft%d' % self.rng.randint(3), (x, y))
        for y, x in np.argwhere(c == 'h'): self.tile(self.hedge[1 if 0 < x < W - 1 and c[y, x - 1] == c[y, x + 1] == 'h' else 2 if x and c[y, x - 1] == 'h' else 0], (x, y))
        lab, n = ND.label(c == '^')
        for s in ND.find_objects(lab): self.flight(s[1].start, s[0].start, s[1].stop - s[1].start, s[0].stop - s[0].start, steps)
        self.sand = c == 's'; self.sandset = sand; self.boards = []; self.raws = []; self.after = []
        self.rocky |= (c == ':') | np.isin(self.ht, rocky)
        self.woods = (wood, pitch, lean, at) if wood else None
        for y, x in np.argwhere(np.isin(c, list(self.key))): self.mark(self.key[c[y, x]], int(x), int(y))

    def deepwood(self, names, pitch, lean, at, where=None):
        """trees shoulder to shoulder on one grid, wherever all of a tree's feet are in the wood"""
        wild = self.wild if where is None else where
        for j, y in enumerate(range(at[1], self.H + 2, pitch[1])):
            for x in range(at[0] - pitch[0] + lean[j % len(lean)], self.W + 2, pitch[0]):
                n = names[(j * 7 + x * 3) % len(names)] if len(names) > 1 else names[0]; w = 2 if 'pine' in n else 3
                f = [(x + i, y - j) for i in range(w) for j in range(2)]
                if all(not (0 <= a < self.W) or b >= self.H or b < 0 or wild[b, a] and not self.noplant[b, a] for a, b in f) and any(0 <= a < self.W for a, b in f): self.lattice.add(len(self.items)); self.tree(n, x, y - 1)

    TREES = ('tree', 'pine', 'round', 'dark', 'lime', 'olive', 'teal', 'blossom', 'oak', 'conifer', 'dead')
    def mark(self, v, x, y):
        if isinstance(v, (list, tuple)): v = v[int(self.rng.randint(len(v)))]
        if isinstance(v, int): self.tile(v, (x, y)); return
        if v.startswith('sp:') or (K.STAMPS[v]['h'] >= 3 and v.split('_')[0] in ('nt', 'tr', 'x') and any(w in v for w in self.TREES)):
            w = 3 if v.startswith('sp:') else K.STAMPS[v]['w']; self.tree(v, x - (w == 3), y - 1); return
        S = K.STAMPS[v]
        if S['w'] == S['h'] == 1: self.tile(v, (x, y))
        else: self.put(v, x, y - S['h'] + 1)

    def keep(self, mid, *boxes):
        """a puzzle's room, or anything else that has to stay tile for tile: (x0, y0, x1, y1) as it was on the old map"""
        import io, subprocess
        d = subprocess.run(['git', '-C', _M, 'show', '08be95f2:mapgen/data/raw/%d.npy' % mid], capture_output=True).stdout; import house_swap; self.old = house_swap.renew(np.load(io.BytesIO(d))); self.kept = getattr(self, 'kept', []) + list(boxes)
        for x0, y0, x1, y1 in boxes: self.wild[y0:y1 + 1, x0:x1 + 1] = False; self.cleared[y0:y1 + 1, x0:x1 + 1] = True; self.noplant[y0:y1 + 1, x0:x1 + 1] = False
    def put(self, name, x, y, base=None):
        S = K.STAMPS[name]
        if 'tree' in name and S['w'] >= 4: self.noplant[max(0, y):y + S['h'], max(0, x):x + S['w']] = True             # a giant stands in the wood; nothing else does where it stands
        elif S['w'] >= 4 and S['h'] >= 4: self.wild[max(0, y):y + S['h'], max(0, x):x + S['w']] = False; self.cleared[max(0, y):y + S['h'], max(0, x):x + S['w']] = True            # no wood grows through a house
        super().put(name, x, y, base)
    def paint(self):
        grass = {K.P1(v) for v in self.key.values() if isinstance(v, str) and v.startswith('tg_')}; deck = {(x, y) for x0, y0, x1, y1, _ in self.boards for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)}
        self.singles = [t for t in self.singles if not (t[0] in grass and (t[1], t[2]) in deck)]           # nothing grows through a deck
        if self.woods:
            self.deepwood(*self.woods); pitch, lean, at = self.woods[1:]
            for m, names in self.others: self.deepwood(names, pitch, lean, at, m & ~self.cleared); self.wild |= m & ~self.cleared      # a second kind of wood, further up or further in
            self.woods = None
        super().paint()
        for x0, y0, x1, y1 in getattr(self, 'kept', []): self.out[:, y0:y1 + 1, x0:x1 + 1] = self.old[:, y0:y1 + 1, x0:x1 + 1]
        for x0, y0, x1, y1, skip in getattr(self, 'laid', []):
            for y in range(y0, y1 + 1):
                for x in range(x0, x1 + 1):
                    for z in (1, 2):
                        t = int(self.old[z, y, x])
                        if t >= 384 and t not in skip: self.out[z, y, x] = t
        for x, y, t in getattr(self, 'last', []): self.out[1, y, x], self.out[2, y, x] = 0, t            # steps up a house's own porch, and the like
        return self.out

    def dye(self, L):
        """colour in the water: self.dyes = {'r': mask, 'b': mask, 'y': mask}"""
        deck = np.zeros((self.H, self.W), bool)
        for x0, y0, x1, y1, _ in self.boards: deck[max(0, y0):y1 + 1, max(0, x0):x1 + 1] = True
        for k, m in self.dyes.items():
            p = np.pad(m, 1, mode='edge'); v = p[:-1, :-1] & p[1:, :-1] & p[:-1, 1:] & p[1:, 1:]            # a corner is dyed when all four tiles round it are
            for y, x in np.argwhere(self.wet & ~self.fell & ~deck):
                c = v[y, x] * 8 + v[y, x + 1] * 4 + v[y + 1, x] * 2 + v[y + 1, x + 1]
                if c and not L[2, y, x]: L[2, y, x] = K.P1('dy_%s%d' % (k, c))
                elif c and self.full(L[1, y, x]): L[0, y, x], L[1, y, x] = L[1, y, x], K.P1('dy_%s%d' % (k, c))

    def lay(self, mid, x0, y0, x1, y1, skip=(), only=None):
        """only what stood on the ground there: a wreck, a stage.  only=[stamps]: just these"""
        self.keep(mid)
        if only: skip = set(range(384, 65536)) - {v for n in only for l in K.STAMPS[n]['layers'] for r in l for v in r}
        self.laid = getattr(self, 'laid', []) + [(x0, y0, x1, y1, set(skip))]

    def porch(self, x, y, w, n, kind='red'):
        """steps laid over a house's front: n rows of them, w wide"""
        t = STEPS.get(kind) or tuple(K.P1('st_%s%d' % (kind, i)) for i in range(3)); self.last = getattr(self, 'last', []) + [(x + i, y + j, t[0 if i == 0 else 2 if i == w - 1 else 1]) for i in range(w) for j in range(n)]

    def coast(self, top, *runs):
        """a sea cliff: runs (x0, x1, y), the last row of the ground on top; under it one line for every step down to the water, each a tile further out"""
        for n in range(top, 0, -1): self.level(n, *[(max(0, a - (top - n)), min(self.W - 1, b + top - n), y + top - n) for a, b, y in runs])

    def house(self, name, x, y):
        a, b = K.STAMPS[name]['door']; self.put(name, x - a, y - b); self.__dict__.setdefault('doorways', []).append((x, y))
    def bit(self, name, c, r, *at):
        """one square of a piece, column c, row r, set down at each of `at`: how you run a real wall as long as you need it"""
        S = K.STAMPS[name]; t = max(S['layers'][z][r][c] for z in range(3)); assert t, (name, c, r); self.tile(t, *at)
    def wall(self, x0, x1, y, tone='w', ends=(False, False)):
        """a stone wall across, three rows from its coping at y to its foot, in white ('w') or tan ('t').  ends: a proper end on the left, on the right"""
        for x in range(x0, x1 + 1):
            n = 'wall_w' if x == x0 and ends[0] else 'wall_e' if x == x1 and ends[1] else 'wall_m'
            for r in range(3): self.bit('st%s_%s' % (tone, n), 0, r, (x, y + r))
    def wall_away(self, x, y0, y1, tone='w', side='w'):
        """the same wall running away from you: you see its coping, and its face only at the near end.  side: which half of the square it stands in, 'w' or 'e'"""
        n = 'st%s_%s' % (tone, 'wall_v2' if side == 'w' else 'wall_v')
        for y in range(y0, y1 + 1): self.bit(n, 0, 0 if y < y1 - 1 else 1 if y == y1 - 1 else 2, (x, y))

    def planks(self, x0, y0, x1, y1, open_=()):
        """a timber quay or pier: planks on the ground itself, so things and people stand on it; the last row has the edge of the boards but for the columns in open_"""
        self.boards.append((x0, y0, x1, y1, open_)); self.clear(x0, y0, x1, y1)
    def clear(self, x0, y0, x1, y1): b = self.box(max(0, x0), max(0, y0), x1, y1); self.wild[b] = False; self.cleared |= b; self.others = [(m & ~b, v) for m, v in self.others]
    DOES = _DOES
    def life(self, who, x, y, does='stands', path=(), face='down', why='', shy=3, turns=True):
        """a Pokemon that lives here.  who: its internal name (Followers/NAME.png).  does: stands (on the spot), walks (path: squares it goes to, one after another, and back round), grazes (wanders a
        step or two from home), sleeps, bolts (gone when you come within `shy`), swims (path, on water), flies (path, over everything).  why: what it's doing there, for whoever reads this next; the
        player never sees it.  held: stopped where it is, like the people on Stillwater: it doesn't step, turn, breathe or answer, it's half there (175 of 255), and you walk through it.
        sits: on top of something, and that something may be as solid as it likes: a sofa, a shelf, a rail, a post.
        turns=False: it never looks round at you, not when you pass and not when you speak to it; you hear its cry and that's all.
        Never in a doorway, on a sign, or where the way is one tile wide."""
        assert does in self.DOES, does; assert why, 'say why %s is there' % who
        if not hasattr(self, 'alive'): self.alive = []
        self.alive.append(settle(dict(who=who, at=(x, y), does=does, path=[tuple(q) for q in path], face=face, why=why, shy=shy, turns=bool(turns), top=does == 'sits')))
    def flight(self, x, y, w=2, n=1, kind='red'): super().flight(x, y, w, n, kind); self.clear(x, y, x + w - 1, y + n - 1); self.meet(x, y, w, n)
    def meet(self, x, y, w, n, reach=2):
        """a road comes to its steps exactly as wide as they are, and square on: the last rows above and below take the steps' own columns"""
        grass = {K.P1(v) for v in self.key.values() if isinstance(v, str) and v.startswith('tg_')}
        for spec, m in self.roads:
            for rows in (range(y - 1, y - reach - 2, -1), range(y + n, y + n + reach + 1)):
                for k, r in enumerate(rows):
                    if not 0 <= r < self.H or not m[r, x:x + w].any(): break
                    i = x + int(np.argmax(m[r, x:x + w])); a = b = i
                    while a > 0 and m[r, a - 1]: a -= 1
                    while b < self.W - 1 and m[r, b + 1]: b += 1
                    if b - a + 1 > w + 4: break                                                       # a square or a crossing, not a road coming in
                    if k == reach and (min(b, x + w - 1) - max(a, x) >= min(w, 2) - 1 or self.wet[r, x:x + w].any()): break
                    if k < reach:
                        for q in range(a, b + 1):
                            if not x <= q < x + w: m[r, q] = False; self.c[r, q] = '.'
                    for q in range(x, min(self.W, x + w)):
                        if not self.wet[r, q] and not self.wild[r, q]: m[r, q] = True; self.c[r, q] = '_'
                    self.singles = [t for t in self.singles if not (t[0] in grass and t[2] == r and x <= t[1] < x + w)]
    def late(self, L):
        super().late(L); top, body, end = (7964, 7965, 7966), (7972, 7973, 7974), (7980, 7981, 7982)
        for x0, y0, x1, y1, op in self.boards:
            for y in range(max(0, y0), min(self.H, y1 + 1)):
                for x in range(x0, x1 + 1):
                    r = top if y == y0 and x0 > -1 and not op == 'pier' else end if y == y1 and op != 'pier' and x not in op else body; L[0, y, x] = r[0 if x == x0 else 2 if x == x1 else 1]; L[1, y, x] = L[2, y, x] = 0
        for z, x, y, t in self.raws:
            if 0 <= x < self.W and 0 <= y < self.H: L[z, y, x] = t

    def under(self, L):
        """the floor of the wood"""
        for y, x in np.argwhere(self.c == '`'): L[0, y, x] = K.SH_GRASS[y % 2][x % 2]
        if self.sand.any():                                                                              # sand runs on under whatever meets it, and only the sea has an edge
            s3 = shapes(~self.wet)
            for y, x in np.argwhere(self.sand & ~self.wet): L[0, y, x] = RC.vauto('rejuvenation', self.sandset, 0) + s3[y, x]
        m = self.two(self.wild & ~self.cl) & ~self.wet; s2 = shapes(m)
        for y, x in np.argwhere(m): L[0, y, x] = K.P1('wf_%s%02d' % (self.shadeset, s2[y, x]))

    def brush(self, L, ts):
        """a bush wherever the wood has no trunk: what you can't walk on is never blank"""
        for x, y in getattr(self, 'knock', ()):
            if L[2, y, x] != 505 and L[2, y, x] and L[1, y, x]: L[0, y, x] = L[1, y, x]       # a door two sheets deep: the lower one goes under
            if L[2, y, x] != 505: L[1, y, x] = L[2, y, x] or L[1, y, x]; L[2, y, x] = 505     # h.knock = [(x, y)...]: doors with nothing behind them, drawn and shut, so nobody stands in them (Fern)
        P = ts['passages']; solid = lambda y, x: any(0 < t < len(P) and P[t] & 15 == 15 for t in (int(L[z, y, x]) for z in range(3)))
        b = np.array([[self.wild[y, x] and not solid(y, x) and not self.wet[y, x] and not self.fell[y, x] for x in range(self.W)] for y in range(self.H)])
        for y, x in np.argwhere(b):
            if L[1, y, x] and L[2, y, x]: continue
            t = self.hedge[1 if 0 < x < self.W - 1 and b[y, x - 1] and b[y, x + 1] else 2 if x and b[y, x - 1] else 0]
            a = int(L[1, y, x]); up = 0 < a < len(P) and ts['priorities'][a] > 0
            if a and not up: L[2, y, x] = t                                                          # over what lies there; under a crown
            else: L[2, y, x], L[1, y, x] = a or L[2, y, x], t


def valley(h, n, ground, base=0):
    """rock that closes round the ground you drew: every line of it one tile further from where you can walk, n lines high"""
    d = ND.distance_transform_cdt(~np.pad(ground, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; h.ht = np.maximum(h.ht, base + np.minimum(d, n))


def dune(h, cx, cy, r, base, n=2, flat=0.62):
    """a dune the way wind builds one: a long back to the north-west, the horns and the steep side to the south-east"""
    Y, X = np.mgrid[0:h.H, 0:h.W]
    for i in range(n):
        q = r - i * 1.6; m = ((X - cx) / q) ** 2 + ((Y - cy) / (q * flat)) ** 2 <= 1; m &= ~(((X - cx - q * .55) / (q * .8)) ** 2 + ((Y - cy - q * flat * .75) / (q * flat * .8)) ** 2 <= 1)
        h.raise_(base + 1 + i, ND.binary_opening(np.pad(m, 4, mode='edge'), np.ones((3, 3)))[4:-4, 4:-4])


# ---------------------------------------------------------------- maps with nothing under them (Claude 2026-12-28)
def isles(h, sky="'", n=3, higher=()):
    """Every piece of ground hangs in the open: n lines of rock round the outside of it, each a tile further out and a line lower, then nothing.  `higher` are boxes that stand a step up."""
    g = h.c != sky; far = lambda m: ND.distance_transform_cdt(np.pad(~m, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; h.ht = np.clip(n + 1 - far(g), 0, n); h.ridges = True
    for b in higher: u = g & h.box(*b); h.ht = np.maximum(h.ht, np.where(g & ~u, 0, np.clip(n + 2 - far(u), 0, n + 1))); h.ht[u] = n + 1
    gone = h.ht == 0; h.raws += [(z, int(x), int(y), 505 if z == 1 else 0) for y, x in np.argwhere(gone) for z in (0, 1, 2)]
    h.raws += [(0, int(x), int(y), 0) for y, x in np.argwhere(~gone & ND.binary_dilation(gone, np.ones((3, 3))))]                       # so that the sky shows behind the outermost rim


def grate(h, x0, x1, y0, y1, rail=True):
    """An iron walk with nothing under it."""
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.raws += [(0, x, y, 0), (1, x, y, K.P1('lm_grate')), (2, x, y, 0)]
    if rail and x1 - x0 > y1 - y0: h.raws += [(2, x, y, K.P1('lm_railing_m')) for x in range(x0 + 3, x1 - 2) for y in (y0 - 1, y1 + 1)]


def adrift(h, name, x, y):
    """Something that floats out there: painted last, over nothing."""
    S = K.STAMPS[name]
    for j in range(S['h']):
        for i in range(S['w']):
            t = [int(S['layers'][z][j][i]) for z in range(3)]; t = [v for v in t if v]
            if t: h.raws.append((2, x + i, y + j, t[-1])); len(t) > 1 and h.raws.append((1, x + i, y + j, t[-2]))


# ---------------------------------------------------------------- the brush (Claude 2026-12-28).  Emerald's woods, rivers and long grass are big shapes with a slant to them, fitted against each other.
# Ours came out as boxes because a row of letters is a box by nature.  Here you give the corners of a shape, by hand, and get the letters.  It adds nothing and moves nothing.
class Canvas:
    """a drawing in letters.  area(letter, corners...) fills a shape; run(letter, width, points...) is a stroke along points; on= says which letters it may go over (default: all).
    A shape's edge can only turn on whole tiles and never leaves a one-tile spike, because nothing in the tileset can draw one."""
    def __init__(self, W, H, fill='#'): self.W, self.H = W, H; self.g = np.full((H, W), fill)
    def _put(self, ch, m, on, off):
        two = np.ones((2, 2), bool); m = ND.binary_opening(np.pad(m, 3, mode='edge'), two)[3:-3, 3:-3]
        if on: m &= np.isin(self.g, list(on))
        if off: m &= ~np.isin(self.g, list(off))
        self.g[m] = ch; return m
    def area(self, ch, *pts, on=None, off=None):
        from PIL import Image, ImageDraw
        k = 8; im = Image.new('L', ((self.W + 16) * k, (self.H + 16) * k)); ImageDraw.Draw(im).polygon([((x + 8) * k, (y + 8) * k) for x, y in pts], fill=1)
        a = np.array(im).reshape(self.H + 16, k, self.W + 16, k).mean((1, 3))[8:-8, 8:-8]; return self._put(ch, a >= .5, on, off)
    def run(self, ch, w, *pts, on=None, off=None):
        m = np.zeros((self.H, self.W), bool); Y, X = np.mgrid[0:self.H, 0:self.W]
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 1
            for t in np.linspace(0, 1, n + 1):
                x, y = x0 + (x1 - x0) * t - w / 2, y0 + (y1 - y0) * t - w / 2; i, j = int(np.floor(x + .5)), int(np.floor(y + .5)); m[max(0, j):max(0, j + w), max(0, i):max(0, i + w)] = True
        return self._put(ch, m, on, off)
    def text(self):
        out = []
        for y, r in enumerate(self.g):
            x = 0; t = []
            while x < self.W:
                e = x
                while e < self.W and r[e] == r[x]: e += 1
                t.append('%d %s*%d' % (x, r[x], e - x)); x = e
            out.append('%d| %s' % (y, ' '.join(t)))
        return '\n'.join(out)


def edge(h, top, *steps):
    """one line of a cliff, drawn from west to east: (x, y) = from column x on, the last row of the high ground is y.  Each line of a cliff gets its own, so they can part and make a shelf."""
    xs = [s[0] for s in steps] + [h.W]; h.level(top, *[(xs[i], xs[i + 1] - 1, steps[i][1]) for i in range(len(steps))])


def mass(h, base, n, *pts):
    """a body of rock standing on ground of height `base`: its outline by hand, n lines up from the outline inward.  Draw a big one, then a smaller one on top of it off to one side, and there's a shelf between."""
    d = Canvas(h.W, h.H, '.'); m = d.area('#', *pts); far = ND.distance_transform_cdt(np.pad(m, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; h.ht = np.where(m, np.maximum(h.ht, base + np.minimum(far, n)), h.ht); return m


# ---- brushes for places that are not plain ground (Fern, 2026-12-28): 740, 755, 772 are Hung, 840 is Rooted, 420 and 425 are Lit.  They decide nothing: the map says which squares.
class Dyed(Sketch):
    """Rock that's another colour where the map says so, in the same pieces.      h.dyed = [(mask, 'bone'), (mask, 'brown')]"""
    dyed = ()
    def recolour(self, L):
        a = self.F['rock']['nw']
        for m, kind in self.dyed:
            b = rock(kind)['rock']['nw']
            for y, x in np.argwhere(m):
                for z in (0, 1):
                    if a <= L[z, y, x] < a + 48: L[z, y, x] += b - a
    def rock(self, L, wet): R, fl = super().rock(L, wet); self.recolour(L); return R, fl


class Rooted(Dyed):
    """Roots.  h.root: every square of them.  h.over: the ones that hang down over the wall, drawn as one long thing and not cut up by the wall's own lines; h.flat: how high those stand by themselves (0, 1, 2)."""
    over = None
    def rock(self, L, wet):
        self.dyed = [(self.root, 'brown')]; R, fl = super().rock(L, wet)
        if self.over is None: return R, fl
        keep = self.ht, self.bad; self.ht = self.flat; F = rock('brown')['rock']
        for (x, y), k in self.roles().items():
            if self.over[y, x]: L[1, y, x] = F[k]
        self.ht, self.bad = keep
        for y, x in np.argwhere(self.over & (self.flat > 1)): L[0, y, x] = F['c']
        return R, fl


class Hung(Dyed):
    """Rock with nothing under it.  Where a stone meets the sky it has one line, however high it is there, so it can be thin at the back and deep at the front and come to a point.
    h.sky: the squares with nothing in them.  h.iron: [(layer, x, y, tile)] laid last of all, over the drop: spans, rails, things that float.  Make it with ease=False, set h.ht yourself, then h.settle()."""
    iron = ()
    def roles(self):
        S = self.sky; T = self.ht; R = {}; self.bad = []; at = lambda x, y: (min(max(x, 0), self.W - 1), min(max(y, 0), self.H - 1))
        for y, x in np.argwhere(~S):
            v = T[y, x]; low = {}
            for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0), (1, 1), (-1, 1), (1, -1), (-1, -1)):
                a, b = at(x + dx, y + dy); low[dx, dy] = S[b, a] or T[b, a] < v
                if not S[b, a] and v - T[b, a] > 1: self.bad.append((int(x), int(y), int(v - T[b, a])))
            N, Z, A, E = low[0, -1], low[0, 1], low[-1, 0], low[1, 0]
            k = ('sw' if Z and A else 'se' if Z and E else 's' if Z else 'nw' if N and A else 'ne' if N and E else 'n' if N else 'w' if A else 'e' if E
                 else 'ise' if low[1, 1] else 'isw' if low[-1, 1] else 'ine' if low[1, -1] else 'inw' if low[-1, -1] else None)
            if k: R[(int(x), int(y))] = k
        return R
    def settle(self):
        S = self.sky
        while True:
            p = np.pad(np.where(S, 99, self.ht), 1, constant_values=99); m = ND.minimum_filter(p, size=3)[1:-1, 1:-1] + 1
            if (self.ht <= m)[~S].all(): return
            self.ht = np.where(S, self.ht, np.minimum(self.ht, m))
    def rock(self, L, wet):
        R, fl = Sketch.rock(self, L, wet); near = ND.binary_dilation(self.sky, np.ones((3, 3))); F = self.F['rock']
        for (x, y), k in R.items():
            if near[y, x] and (self.rocky[y, x] or k not in ('n', 's', 'ise', 'isw', 'ine', 'inw')): L[0, y, x], L[1, y, x] = 0, F[k]          # the sky shows round a corner, not grass
        self.recolour(L); return R, fl
    def brush(self, L, ts):
        super().brush(L, ts); span = {(x, y) for z, x, y, v in self.iron if z == 1}
        for y, x in np.argwhere(self.rocky & (L[2] == 0)):
            if (x, y) not in span: L[2, y, x] = 505                                                      # nobody steps off a span onto the underside of a stone
    def late(self, L):
        super().late(L)
        for y, x in np.argwhere(self.sky): L[:, y, x] = 0, 505, 0
        for z, x, y, t in self.iron: L[z, y, x] = t


class Lit(Dyed):
    """One patch of light on a dark map.  h.lit: where it falls.  In it the rock's pale, dusk paving's warm, bare ground is dust at the edge and grass in the middle, and the light goes down into the water."""
    pale = 'bone'
    def rock(self, L, wet): self.dyed = [(self.lit, self.pale)]; return super().rock(L, wet)
    def under(self, L):
        super().under(L); flat = self.two(self.lit & ~self.cl & ~self.wet & ~self.rocky); near = ND.binary_dilation(~self.lit, np.ones((3, 3)))
        green = self.two(flat & ~near); dust = flat & ~green; s = shapes(dust | self.cl | self.wet | self.rocky); by = ND.binary_dilation(green, np.ones((3, 3)))
        for y, x in np.argwhere(flat):
            if by[y, x]: L[0, y, x] = K.SH_GRASS[y % 2][x % 2]
            if dust[y, x]: L[1, y, x] = L[1, y, x] or K.P1('S_floorpatch_%02d' % s[y, x])
    def brush(self, L, ts):
        super().brush(L, ts); a, b = themes.TINT['street_dusk'][0], themes.TINT['street_warm'][0]
        for z, y, x in np.argwhere((L >= a) & (L < a + 51)):
            if self.lit[y, x]: L[z, y, x] = b + min(int(L[z, y, x]) - a, 48)
        for z, y, x in np.argwhere(L == self.water):                                                     # only out in the middle, where there's no bank to match
            if self.lit[y, x]: L[z, y, x] = RC.vauto('rejuvenation', 'Still water', 0)


def part(h, name, x, y, rows):
    """some rows of a tall thing, one under another: a tower with more floors, or one that's lost the bottom of itself in the water.   part(h, 'gt_tower', 51, 25, [0, 1, 2, 3, 4, 3, 4, 5])"""
    S = K.STAMPS[name]
    for j, q in enumerate(rows):
        for i in range(S['w']):
            t = [int(S['layers'][z][q][i]) for z in range(3)]; t = [v for v in t if v]
            if t: h.raws.append((2, x + i, y + j, t[-1])); len(t) > 1 and h.raws.append((1, x + i, y + j, t[-2]))
