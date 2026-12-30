"""castle.py - towers and gates, one sort for each kingdom (Claude 2026-12-28).  By hand.  The old ones were one grey castle that stood in five countries.  They keep its size, and a gate is open the whole
way between its towers, because that's where people walk.

    gt_tower   Saltmere and the Free Coast: grey stone, blue slates        gt_tower_n   Isenmar: a timber gallery, snow on everything        gt_tower_e   Ashkaar: basalt, horns, a fire on top
    gt_tower_l Elowen: a tree has come up through it                        gt_tower_c   Crownhaven: white, a gold band, a navy cap           gt_tower_r   nobody's any more
    gt_tower_o Ashkaar's with the fire out                                 gt_wall_*   what goes between; gt_post_l a tower for it; gt_sluice_e where a brook goes under
    gt_gate4, gt_gate6 the same, but for the ruin"""
from brush import *


# ---------------------------------------------------------------- what they all have
def shaft(s, cx, r, y0, y1, mat, t=2, seed=3):
    """the round of a tower: stone, a wider foot, light from the left"""
    s.drum(cx, r, y0, y1, mat, 'stone', t, bend=3, seed=seed)
    for i in range(5): s.drum(cx, r + 1 + i // 2, y1 - 8 + i * 2, y1 - 7 + i * 2, mat, 'stone', t, bend=3, seed=seed)
def ring(s, cx, r, y, h, mat, t, bend=3): s.drum(cx, r, y, y + h - 1, mat, 'plaster', t, bend=bend); arc(s, cx, r, y + h, bend, mat, 6)
def arc(s, cx, r, y, bend, mat, t, n=1):
    for x in range(int(cx - r), int(cx + r)): z = (x + .5 - cx) / r; k = y + int(np.floor(bend * np.sqrt(max(0, 1 - z * z)))); [s.dot(mat, t, (x, k + i)) for i in range(n)]
def under(s, cx, r, y, bend, n=3):
    for x in range(int(cx - r), int(cx + r)): z = (x + .5 - cx) / r; k = y + int(np.floor(bend * np.sqrt(max(0, 1 - z * z)))); s.sb(x, k, x, k + n - 1, 2); s.sb(x, k + n, x, k + n, 1)
def corbels(s, cx, r, y, mat, t=2, bend=3, every=5):
    """the row of stones a parapet stands out on, going round"""
    for a in np.arange(-80, 81, every * 57.3 / r * 1.0): z = np.sin(a * np.pi / 180); x = int(cx + z * r); k = y + int(np.floor(bend * np.cos(a * np.pi / 180))); u = t + (z > .3) + (z > .7); s.b(x - 1, k, x + 1, k + 2, mat, u); s.hl(x - 1, x + 1, k + 3, mat, 6); s.vl(x - 1, k, k + 2, mat, max(0, u - 1))
def merlons(s, cx, r, y, mat, t=1, bend=3, h=6, n=7):
    """the teeth along the top of a round wall, and between them a look at the floor behind"""
    for i in range(n):
        a = (-78 + 156 * (i + .5) / n) * np.pi / 180; z = np.sin(a); w = max(1, int(round(r * np.cos(a) * 156 / n * np.pi / 180 * .62))); x = int(round(cx + z * r - w / 2)); k = y + int(np.floor(bend * np.cos(a))); u = t + (z > .25) + (z > .65); s.b(x, k - h, x + w - 1, k, mat, u); s.hl(x, x + w - 1, k - h, mat, 0 if z < .4 else 1); s.vl(x + w - 1, k - h, k, mat, min(6, u + 2)); s.vl(x, k - h, k, mat, max(0, u - 1))
def slit(s, x, y, h=8, mat='keep'): s.b(x - 1, y - 1, x + 2, y + h, mat, 3); s.vl(x - 1, y - 1, y + h, mat, 1); s.b(x, y, x + 1, y + h - 1, 'dark', 6); s.b(x - 1, y + h // 2 - 1, x + 2, y + h // 2, 'dark', 6)
def lit(s, x, y, mat='keep', w=6, h=9): s.arched(x, y, w, h, lit=True, frame='oak', stone=mat, t=2, cols=1, rows=2, key=False, light='lamp', edge=1)


# ---------------------------------------------------------------- the top of a tower, kingdom by kingdom.  y is where its parapet meets the shaft, tip the highest it may go
def top_coast(s, cx, r, y, tip):
    ring(s, cx, r + 3, y - 6, 6, 'keep', 1); corbels(s, cx, r + 2, y, 'keep'); under(s, cx, r + 1, y + 4, 3); merlons(s, cx, r + 3, y - 6, 'keep', 1, h=5)
    s.sb(cx - r, y - 14, cx + r, y - 11, 1); s.cone(cx, r + 1, tip + 4, y - 8, 'blue', bend=4, ch=4, tw=5, lit=1, flare=2)
    s.vl(cx - 1, tip, tip + 7, 'iron', 2); s.vl(cx, tip, tip + 7, 'iron', 4); s.b(cx, tip + 1, cx + 5, tip + 2, 'brass', 1); s.dot('brass', 3, (cx + 6, tip + 1), (cx - 3, tip + 1), (cx - 2, tip + 1))
def top_north(s, cx, r, y, tip):
    # a gallery of planks, wider than the wall, on beams you can see the ends of
    under(s, cx, r + 1, y + 1, 3, 4); s.drum(cx, r + 4, y - 13, y - 1, 'bark', 'plank', 2, bend=3); ring(s, cx, r + 4.6, y - 14, 2, 'wood', 2); ring(s, cx, r + 4.6, y - 2, 2, 'wood', 3)
    for a in (-60, -32, 0, 32, 60): z = np.sin(a * np.pi / 180); x = int(cx + z * (r + 3)); k = y + int(3 * np.cos(a * np.pi / 180)); s.b(x - 1, k, x + 1, k + 2, 'oak', 2 + (z > .3)); s.hl(x - 1, x + 1, k + 3, 'oak', 6); s.b(x - 1, k - 10, x + 1, k - 6, 'dark', 6)
    s.cone(cx, r + 5, tip + 4, y - 11, 'bark', bend=4, ch=4, tw=6, kind='shake', lit=2, flare=2)
    m = (s.m == MI['bark']) & (s.Y < y - 13) & s.on; v = hsh(s.X // 3, s.Y // 4, s.seed); s.fill(m & (s.X < cx + 2 - (s.Y - tip) * .05) & (v < .86), 'snow', np.where(s.X < cx - (s.Y - tip) * .32, 1, 0)); s.fill(m & (s.X >= cx + 2) & (v < .4) & (s.X < cx + (s.Y - tip) * .3), 'snow', 3)
    for x in range(int(cx - r - 5), int(cx + r + 5)):
        z = (x + .5 - cx) / (r + 5); k = y - 15 + int(4 * np.sqrt(max(0, 1 - z * z))); u = 1 if z < 0 else 2 if z < .6 else 3; s.b(x, k - 1, x, k + 1, 'snow', u); h = int(hsh(x // 2, s.seed) * 6) if hsh(x // 2, s.seed + 3) < .6 else 0
        if h: s.vl(x, k + 2, k + 1 + h, 'snow', 2 if x % 2 else 1)
    s.ln(cx - 1, tip + 5, cx - 4, tip, 'wood', 1); s.ln(cx, tip + 5, cx + 3, tip, 'wood', 3); s.dot('snow', 0, (cx - 1, tip + 4), (cx, tip + 4))                                # horns on the roof, as on every hall up there
def top_ash(s, cx, r, y, tip, fire=True):
    # no roof: they want you to see the fire
    ring(s, cx, r + 3, y - 5, 5, 'soot', 2); corbels(s, cx, r + 2, y, 'soot', 2, every=6); under(s, cx, r + 1, y + 4, 3); s.fill(s.disc(cx, y - 5, r + 3, 6), 'soot', 5); s.fill(s.disc(cx, y - 5, r, 4), 'soot', 6); merlons(s, cx, r + 3, y - 5, 'soot', 1, h=6, n=7)
    for x, w, t in ((cx - r - 3, -1, 1), (cx - r // 2 - 2, -1, 2), (cx + r // 2 + 1, 1, 3), (cx + r + 1, 1, 4)):                                                                    # horns of black glass, leaning out
        k = y - 9 + (3 if abs(x - cx) < r * .8 else 0); h = 17 if abs(x - cx) > r * .8 else 13
        for i in range(h): u = 1 - i / h; xx = int(x + w * 3.4 * (i / h) ** 1.8); s.b(xx, k - i, xx + max(0, int(3 * u)), k - i, 'violet' if i > h - 4 else 'soot', 4 if i > h - 4 else t); s.dot('soot', 0, (xx, k - i)) if i % 5 == 1 and w < 0 else None
    s.b(cx - 6, y - 16, cx + 5, y - 9, 'rust', 4); s.hl(cx - 7, cx + 6, y - 16, 'rust', 1); s.hl(cx - 6, cx + 5, y - 9, 'rust', 6); [s.vl(x, y - 15, y - 9, 'rust', 6) for x in range(cx - 4, cx + 5, 3)]; s.b(cx - 1, y - 9, cx, y - 5, 'iron', 4)
    b = max(tip, y - 34)
    if not fire: s.b(cx - 5, y - 17, cx + 4, y - 16, 'soot', 5); s.dot('ash', 1, (cx - 3, y - 18), (cx - 2, y - 18), (cx + 1, y - 18)); return
    for i in range(y - 17 - b):
        u = i / (y - 17 - b); w = 5.6 * (1 - u) ** .8 * (1 + .25 * np.sin(i * 1.3)); c = cx + 1.6 * np.sin(i * .7); m = (s.Y == y - 17 - i) & (abs(s.X + .5 - c) <= w); s.fill(m, 'ember', 3 if u < .75 else 4); s.fill(m & (abs(s.X + .5 - c) <= w * .6) & (u < .7), 'ember', 1); s.fill(m & (abs(s.X + .5 - c) <= w * .3) & (u < .45), 'ember', 0)
def top_wood(s, cx, r, y, tip):
    ring(s, cx, r + 3, y - 6, 6, 'stone', 2); corbels(s, cx, r + 2, y, 'stone', 3); under(s, cx, r + 1, y + 4, 3); merlons(s, cx, r + 3, y - 6, 'stone', 2, h=5)
    # what's left of a copper cap, and the oak that lifted it
    s.cone(cx, r + 1, y - 32, y - 8, 'green', bend=4, ch=4, tw=5, lit=1, flare=2); m = s.disc(cx + 4, y - 26, 9, 12) & (s.m == MI['green']); s.fill(m, 'oak', 4); s.fill(s.poly((cx + 1, y - 14), (cx + 6, y - 14), (cx + 4, y - 32), (cx + 1, y - 32)), 'wood', 4); s.vl(cx + 1, y - 32, y - 15, 'wood', 2)
    b = max(tip, y - 58)
    for px, py, q in ((cx + 1, y - 38, 10), (cx - 7, y - 33, 7), (cx + 9, y - 32, 7.5), (cx + 2, b + 9, 7), (cx - 3, y - 44, 7)) if y > 50 else ((cx, y - 22, 11), (cx - 8, y - 18, 6.5), (cx + 9, y - 17, 6.5), (cx, 9, 8), (cx + 3, y - 20, 6)):
        if py - q < tip: py = tip + q
        w = min(q, 7.8 if py < 16 else 99); m = s.disc(px, py, w, q); v = hsh(s.X // 2, s.Y // 2, s.seed + int(px)); s.fill(m, 'leaf', np.where(s.X + s.Y < px + py - q * .5, 2, np.where(s.X + s.Y < px + py + q * .5, 3, 4))); s.shade(m & (v < .18), -1); s.shade(m & (v > .82), 1); s.shade(s.edge(m, 0, 1), 1)
    s.dot('pink', 1, (cx - 6, y - 35), (cx + 7, y - 36), (cx + 2, y - 44), (cx + 11, y - 30), (cx - 2, y - 40)); s.ivy(s.poly((cx - r - 3, y - 8), (cx - 4, y - 6), (cx - 7, y + 10), (cx - 9, y + 26), (cx - r + 1, y + 22), (cx - r - 2, y + 6)), 4, .72); s.dot('pink', 1, (cx - 12, y + 2), (cx - 10, y + 12), (cx - 8, y - 2), (cx - 13, y + 18))
def top_crown(s, cx, r, y, tip):
    ring(s, cx, r + 3, y - 7, 7, 'white', 1); ring(s, cx, r + 3.4, y - 3, 2, 'gold', 1); corbels(s, cx, r + 2, y, 'white', 2); under(s, cx, r + 1, y + 4, 3)
    for a in (-66, -40, -14, 14, 40, 66): z = np.sin(a * np.pi / 180); x = int(cx + z * (r + 1)); k = y - 9 + int(3 * np.cos(a * np.pi / 180)); s.b(x - 1, k - 6, x + 1, k, 'white', 1 + (z > .2) + (z > .6)); s.b(x - 1, k - 5, x - 1, k, 'white', 0) if z < .2 else None; s.dot('gold', 1, (x, k - 7)); s.dot('gold', 2, (x, k - 6))
    s.drum(cx, r - 2, y - 20, y - 9, 'white', 'plaster', 2, bend=2); [s.b(cx + q, y - 18, cx + q + 2, y - 9, 'navyp', 5) for q in (-8, -2, 5)]
    s.cone(cx, r + 1, tip + 8, y - 17, 'navyp', bend=3, ch=4, tw=5, lit=1, flare=3); arc(s, cx, r + 3, y - 20, 3, 'gold', 1); arc(s, cx, r + 3, y - 19, 3, 'gold', 4); s.b(cx - 1, tip + 3, cx, tip + 10, 'gold', 2); s.fill(s.disc(cx, tip + 4, 2.8), 'gold', 1); s.dot('gold', 0, (cx - 1, tip + 3)); s.vl(cx, tip, tip + 1, 'gold', 1)
def top_gone(s, cx, r, y, tip):
    # the wall as far as it still goes, and what's moved in
    s.fill(s.disc(cx, y - 2, r - 1, 5), 'keep', 6)
    for x in range(cx - r, cx + r):
        z = (x + .5 - cx) / r; h = int(1 + 13 * hsh(min(7, (x - int(cx - r)) // 4), s.seed + 2) * (1 if z < 0 else .5) - 6 * (z > .1) * (z < .75)); k = y + int(3 * np.sqrt(max(0, 1 - z * z))); s.b(x, k - max(0, h), x, k + 1, 'keep', 2 + (z > .3) + (z > .7)); s.dot('keep', 0 if z < .3 else 2, (x, k - max(0, h)))
    m = s.disc(cx + 3, y - 12, 9, 8) | s.disc(cx - 5, y - 8, 6, 5) | s.disc(cx + 5, y - 20, 6, 6); v = hsh(s.X // 2, s.Y // 2, 8); s.vl(cx + 3, y - 14, y - 2, 'wood', 4); s.fill(m, 'leaf', np.where(s.X + s.Y < cx + y - 12, 2, np.where(s.X + s.Y < cx + y + 1, 3, 4))); s.shade(m & (v < .2), -1); s.shade(m & (v > .8), 1); s.shade(s.edge(m, 0, 1), 1)
    s.ivy(s.poly((cx + 4, y - 2), (cx + r, y - 2), (cx + r, y + 30), (cx + r - 5, y + 18), (cx + 9, y + 26), (cx + 6, y + 8)), 5, .7)
    for x, w in ((cx - r - 2, 6), (cx + r - 5, 7), (cx - 4, 5)): s.b(x, s.H - 5, x + w, s.H - 1, 'keep', 2); s.hl(x, x + w, s.H - 5, 'keep', 1); s.vl(x + w, s.H - 5, s.H - 1, 'keep', 5); s.hl(x, x + w, s.H - 1, 'keep', 6)


STONE = dict(out='soot', coast='keep', north='keep', ash='soot', wood='stone', crown='white', gone='keep'); TOP = dict(out=lambda *a: top_ash(*a, False), coast=top_coast, north=top_north, ash=top_ash, wood=top_wood, crown=top_crown, gone=top_gone)


def trim(s, *cxs):
    """the top row of a tower has a tile only over the point of it"""
    s.on[:16] &= np.any([(s.X[:16] >= cx - 8) & (s.X[:16] < cx + 8) for cx in cxs], 0)


def tower(kind, seed, extra=None):
    s = Board(3, 6, seed); m = STONE[kind]; shaft(s, 24, 17, 36 if kind != 'gone' else 46, 92, m, 2); TOP[kind](s, 24, 17, 42, 1); extra(s); trim(s, 24); s.outline(); trim(s, 24); return s


def gt_tower():
    """The harbour's.  There's a man in it for the tides, and he's got a kettle."""
    def f(s): lit(s, 20, 52); slit(s, 31, 70); s.band(8, 40, 64, 'keep', 1); s.drum(24, 17.6, 63, 64, 'keep', 'plaster', 1, bend=3); s.dot('dark', 4, (22, 58), (23, 58), (22, 57)); s.b(12, 73, 16, 79, 'keep', 1); s.hl(12, 16, 79, 'keep', 5)
    return tower('coast', 701, f)
def gt_tower_n():
    """The north's.  You go up to it by a ladder and pull the ladder up.  In February they pass the soup up on a string."""
    def f(s): slit(s, 23, 56); slit(s, 32, 66); s.fill(s.box(4, 86, 44, 95) & (s.m == MI['keep']) & (hsh(s.X // 3, s.Y // 2, 4) < .5) & (s.Y > 88), 'snow', 1); [s.hl(12, 16, y, 'wood', 2) for y in range(48, 92, 4)]; s.vl(11, 46, 93, 'wood', 3); s.vl(17, 46, 93, 'wood', 4)
    return tower('north', 703, f)
def gt_tower_e():
    """The ash country's.  Every tower lights its fire off the one before, and they can say 'war' from one sea to the other in nine minutes.  They've never needed a word for anything else."""
    def f(s): s.b(21, 54, 27, 66, 'ember', 3); s.b(22, 55, 26, 66, 'ember', 1); s.hl(20, 28, 53, 'soot', 1); s.vl(24, 54, 66, 'rust', 4); s.hl(20, 28, 67, 'soot', 1); s.b(12, 72, 14, 80, 'ember', 4); [s.ln(a, b, c, d, 'ember', 3) for a, b, c, d in ((33, 48, 31, 56), (31, 56, 34, 62), (34, 62, 32, 70), (14, 86, 18, 80), (18, 80, 17, 76))]
    return tower('ash', 709, f)
def gt_tower_o():
    """The same, after.  Nobody put it out.  There was just nobody whose turn it was."""
    def f(s): s.b(21, 54, 27, 66, 'dark', 6); s.hl(20, 28, 53, 'soot', 1); s.vl(24, 54, 66, 'rust', 5); s.hl(20, 28, 67, 'soot', 1); s.b(12, 72, 14, 80, 'dark', 6); [s.ln(a, b, c, d, 'dark', 5) for a, b, c, d in ((33, 48, 31, 56), (31, 56, 34, 62), (34, 62, 32, 70), (14, 86, 18, 80), (18, 80, 17, 76))]
    return tower('out', 709, f)
def gt_tower_l():
    """The forest's.  An acorn got into the gutter in somebody's grandmother's time.  They asked the Queen whether to cut it down, and she asked which."""
    def f(s): lit(s, 23, 54, 'stone'); slit(s, 32, 70, mat='stone'); s.fill(s.box(4, 84, 44, 95) & (s.m == MI['stone']) & (hsh(s.X // 3, s.Y // 2, 4) < .5), 'moss', 3)
    return tower('wood', 719, f)
def gt_tower_c():
    """The crown's.  It's never been attacked.  Its job is to be white."""
    def f(s):
        s.arched(20, 54, 8, 12, lit=True, frame='gold', stone='white', t=1, cols=2, rows=2, light='glow', edge=1); s.drum(24, 17.6, 70, 71, 'gold', 'plaster', 2, bend=3); s.fill(s.poly((21, 75), (27, 75), (27, 82), (24, 86), (21, 82)), 'navyp', 2); s.dot('gold', 1, (24, 78), (23, 79), (25, 79), (24, 80), (24, 79))
    return tower('crown', 727, f)
def gt_tower_r():
    """It was somebody's.  There's a Pidgeotto in it now, and she doesn't pay either."""
    def f(s): s.b(20, 56, 27, 66, 'dark', 6); s.hl(19, 28, 55, 'keep', 1); s.hl(19, 28, 67, 'keep', 1); s.bird(21, 61, 'wood', 1); [s.dot('keep', 6, q) for q in ((14, 60), (15, 61), (15, 62), (16, 63), (15, 64), (30, 74), (31, 75), (31, 76), (32, 77))]; s.b(9, 70, 15, 74, 'keep', 5); s.hl(9, 15, 74, 'keep', 6)
    return tower('gone', 733, f)


# ---------------------------------------------------------------- gates
def way(s, x0, x1, top, spring, mat, t=2, teeth='iron', far='sky', far_t=4):
    """the way through: an arch the whole width of it, the vault going back into the dark, the other end a long way off, and the floor coming out at you"""
    c = (x0 + x1 + 1) / 2; m = s.box(x0, spring, x1, 127) | s.disc(c, spring, (x1 - x0 + 1) / 2, spring - top) & (s.Y < spring); q = s.swell(m, 3) & (s.Y < 96); s.fill(q & ~m, mat, t - 1); an = np.floor(np.arctan2(spring + 6 - s.Y, s.X + .5 - c) * 9); s.shade(q & ~m & (an != np.roll(an, 1, 1)), 2); s.shade(s.edge(q, 0, -1), -1); s.shade(q & ~m & (s.X > c + (x1 - x0) * .3), 1)
    s.fill(m, 'dark', 6); f = 10; s.fill(m & s.poly((x0, spring - 4), (c - f, 90), (c - f, 107), (x0, 128)), mat, 6); s.fill(m & s.poly((x0, spring + 2), (c - f, 94), (c - f, 107), (x0, 128)) & ((s.X - x0) % 9 < 7), mat, 5); s.fill(m & s.poly((x1 + 1, spring - 4), (c + f, 90), (c + f, 107), (x1 + 1, 128)) & (s.X % 11 == 0), mat, 6)
    fl = s.poly((c - f, 106), (c + f, 106), (x1 + 1, 124), (x1 + 1, 128), (x0, 128), (x0, 124)) & m; k = np.floor((s.Y - 104) ** 1.0 / 4).astype(int); s.fill(fl, 'grey', np.where(s.Y > 121, 3, np.where(s.Y > 114, 4, 5))); s.shade(fl & ((s.Y % 4 == 3) | ((s.X + (k % 2) * 5) % 10 == 0)), 1); s.fill(s.poly((c - 7, 106), (c + 7, 106), (c + 15, 124), (c - 15, 124)) & fl & (s.Y % 4 != 3), 'grey', np.where(s.Y > 114, 3, 4))
    o = s.box(int(c - 7), 95, int(c + 6), 105) | s.disc(c, 95, 7, 5) & (s.Y < 95); s.fill(o, far, far_t); s.shade(o & (s.Y > 101), -1); s.shade(s.edge(o, 1, 0), 1)
    if teeth:
        for x in range(x0 + 3, x1 - 1, 6): u = 1 - ((x + 1 - c) / ((x1 - x0) / 2)) ** 2; y = int(spring - (spring - top) * np.sqrt(max(0, u))); s.b(x, y, x + 1, y + 12, teeth, 3); s.vl(x, y, y + 12, teeth, 1); s.dot(teeth, 2, (x, y + 13)); s.sb(x + 2, y, x + 2, y + 2, 0)
        for d in (4, 9): [s.dot(teeth, 3, (x, int(spring - (spring - top) * np.sqrt(max(0, 1 - ((x + .5 - c) / ((x1 - x0 + 2) / 2)) ** 2))) + d)) for x in range(x0 + 1, x1)]
    s.shade(m & (s.Y < spring + 2) & (s.m != MI['dark']) & (s.m != MI[teeth or 'iron']), 1); return m
def walk(s, x0, x1, y, mat, t=1, step=11):
    """the top of the wall between: you look down on the walk, over the teeth in front of it"""
    s.b(x0, y, x1, y + 2, mat, t + 1); s.hl(x0, x1, y, mat, t - 1); s.hl(x0, x1, y + 2, mat, 6); s.b(x0, y + 3, x1, y + 11, mat, 4); [s.vl(x, y + 3, y + 11, mat, 5) for x in range(x0 + 5, x1, 9)]; s.sb(x0, y + 3, x1, y + 4, 1)
    s.b(x0, y + 11, x1, y + 15, mat, t + 1); s.hl(x0, x1, y + 11, mat, t); n = max(2, (x1 - x0 + 1) // step); w = (x1 - x0 + 1) / n
    for i in range(n): a = int(round(x0 + w * i + 2)); b = int(round(x0 + w * (i + 1) - 3)); s.b(a, y + 6, b, y + 15, mat, t + 1); s.b(a, y + 6, b, y + 8, mat, max(0, t - 1)); s.hl(a, b, y + 9, mat, t + 2); s.vl(b, y + 6, y + 15, mat, t + 3); s.vl(a, y + 9, y + 15, mat, t)
    s.b(x0, y + 16, x1, y + 17, mat, t); s.hl(x0, x1, y + 16, mat, max(0, t - 1)); s.hl(x0, x1, y + 18, mat, 6)


def gate(kind, wide, seed, seen=None, after=None):
    """seen: what's on the wall and in the arch; after: what no outline should touch"""
    n = 12 if wide else 10; s = Board(n, 8, seed); m = STONE[kind]; x0, x1 = 48, 48 + (96 if wide else 64) - 1; A, B = 24, n * 16 - 24
    s.wall(s.box(x0 - 10, 62, x0 + 3, 127) | s.box(x1 - 3, 62, x1 + 10, 127), m, 'stone', 3, right=0, seed=5); s.sb(x0 - 7, 62, x0 - 4, 127, 1); s.wall(s.box(x0 - 4, 62, x1 + 4, 95), m, 'stone', 2, right=0); walk(s, x0 - 2, x1 + 2, 48, m); s.sb(x0, 67, x1, 68, 1); way(s, x0, x1, 74 if wide else 73, 91 if wide else 90, m); s.sb(x0, 66, x0 + 6, 95, 1)
    if seen: seen(s, x0, x1)
    for cx, sd in ((A, 3), (B, 9)): shaft(s, cx, 17, 56, 124, m, 2, seed=sd); TOP[kind](s, cx, 17, 62, 1)
    for cx, k in ((A, 0), (B, 1)):
        if kind == 'crown': s.arched(cx - 4, 76, 8, 13, lit=True, frame='gold', stone='white', t=1, cols=2, rows=2, light='glow', edge=1); s.drum(cx, 17.6, 96, 97, 'gold', 'plaster', 2, bend=3)
        elif kind == 'ash': s.b(cx - 3, 76, cx + 3, 90, 'ember', 3); s.b(cx - 2, 77, cx + 2, 90, 'ember', 1); s.vl(cx, 76, 90, 'rust', 4); s.hl(cx - 4, cx + 4, 75, 'soot', 1); s.hl(cx - 4, cx + 4, 91, 'soot', 1)
        else: lit(s, cx - 4 + 3 * k, 76, m); slit(s, cx + 6 - 14 * k, 100, mat=m); s.drum(cx, 17.6, 94, 95, m, 'plaster', 1, bend=3)
    trim(s, A, B); s.outline(); trim(s, A, B); after and after(s, x0, x1); return s


def hung(s, x, y, light='lamp'): s.vl(x + 1, y - 6, y, 'iron', 3); s.b(x - 1, y, x + 4, y + 7, 'iron', 4); s.b(x, y + 1, x + 3, y + 6, light, 1); s.b(x + 1, y + 2, x + 2, y + 5, light, 0); s.hl(x - 2, x + 5, y, 'iron', 2); s.hl(x, x + 3, y + 8, 'iron', 5)


# ---------------------------------------------------------------- a wall to go between.  Four squares of it, and the next four go on from there; a buttress where they meet
def curtain(kind, seed, extra):
    """five high: the walk and the teeth, the row they stand on, two of face, the foot.  A wall that's lower leaves out one of the middle ones, a parapet has only the first and the last"""
    s = Board(4, 5, seed); m = STONE[kind]; s.wall(s.box(0, 14, 63, 79), m, 'stone', 2, right=0, left=0); walk(s, 0, 63, 0, m); s.hl(0, 63, 0, m, 5); s.hl(0, 63, 1, m, 0); s.sb(0, 19, 63, 21, 1)
    for x in range(3, 64, 8): s.b(x, 18, x + 2, 21, m, 2); s.hl(x, x + 2, 22, m, 6); s.vl(x, 18, 21, m, 1)
    s.b(0, 30, 63, 31, m, 1); s.hl(0, 63, 32, m, 5)
    s.sb(10, 34, 14, 79, 1); s.b(0, 34, 9, 79, m, 2); s.fill(s.box(0, 34, 9, 79) & (s.Y % 8 == 7), m, 4); s.fill(s.box(0, 34, 9, 79) & (s.Y % 16 < 7) & (s.X == 5), m, 4); s.vl(0, 34, 79, m, 1); s.b(8, 34, 9, 79, m, 4); s.fill(s.poly((0, 34), (2, 29), (8, 29), (10, 34)), m, 1); s.hl(0, 9, 34, m, 5)
    s.b(0, 72, 63, 79, m, 2); s.hl(0, 63, 72, m, 0); s.hl(0, 63, 73, m, 1); s.hl(0, 63, 79, m, 6); [s.vl(x, 74, 78, m, 4) for x in (12, 25, 37, 50, 63)]; s.sb(0, 77, 63, 78, 1); extra(s); return s
def gt_wall_l(ivy=False):
    """The Queen's wall.  It's been climbed twice in four hundred years, both times by people going out."""
    def f(s, ivy=False):
        if ivy: s.ivy(s.poly((22, 6), (52, 8), (50, 16), (46, 30), (42, 44), (36, 40), (32, 24), (24, 18)), 6, .6); s.dot('pink', 1, (30, 14), (38, 22), (44, 16), (40, 34))
        s.fill(s.box(0, 66, 63, 78) & (s.m == MI['stone']) & (hsh(s.X // 3, s.Y // 2, 4) < .22), 'moss', 3); slit(s, 26, 44, mat='stone')
    return curtain('wood', 779, f if not ivy else lambda s: f(s, True))
def gt_wall_l2():
    """The same, where they used the ivy."""
    return gt_wall_l(True)
def gt_wall_e():
    """The Dominar's.  The spikes are on the inside as well."""
    def f(s):
        for x in (13, 27, 41, 55): s.b(x - 1, 23, x + 1, 25, 'soot', 1); [s.b(x - (2 - i // 3), 26 + i, x + (1 - i // 3), 26 + i, 'soot', 2 if i < 4 else 3) for i in range(6)]
        s.b(34, 44, 38, 56, 'ember', 3); s.b(35, 45, 37, 56, 'ember', 1); s.hl(33, 39, 43, 'soot', 1); s.hl(33, 39, 57, 'soot', 1); s.vl(36, 45, 56, 'rust', 4)
    return curtain('ash', 787, f)
def gt_sluice_e():
    """Where the brook goes under it.  The bars go down to the bed, and it's somebody's job to take the leaves off."""
    a = curtain('ash', 787, lambda s: None); s = Board(4, 4, 787)
    for r, q in enumerate((0, 1, 3, 4)):
        for k in ('m', 't', 'on'): getattr(s, k)[r * 16:r * 16 + 16] = getattr(a, k)[q * 16:q * 16 + 16]
    m = s.disc(32, 50, 27, 17) & (s.Y < 50) | s.box(5, 50, 58, 63); q = s.swell(m, 3); s.fill(q & ~m, 'soot', 1); s.shade(q & ~m & ((np.floor(np.arctan2(56 - s.Y, s.X + .5 - 32) * 8)).astype(int) % 2 == 0), 1); s.shade(q & ~m & (s.X > 40), 1); s.fill(m, 'dark', 6); s.on[48:64] &= ~m[48:64]; s.b(5, 48, 58, 50, 'dark', 6)
    for x in range(8, 58, 6): y = int(50 - 17 * np.sqrt(max(0, 1 - ((x + 1 - 32) / 27) ** 2))); s.b(x, y, x + 1, 62, 'iron', 3); s.vl(x, y, 62, 'iron', 1)
    s.b(5, 45, 58, 46, 'iron', 3); s.hl(5, 58, 45, 'iron', 2); s.b(5, 57, 58, 58, 'iron', 3); s.hl(5, 58, 57, 'iron', 2); s.dot('leaf', 1, (22, 60), (23, 61), (24, 60), (41, 61)); s.dot('rust', 1, (30, 61), (31, 60), (43, 60)); return s
def gt_post_l():
    """A tower for the Queen's wall that nothing's come up through yet.  They check the gutters every spring now."""
    s = Board(3, 8, 797); cx = 24; shaft(s, cx, 17, 56, 124, 'stone', 2, seed=5); y = 62; r = 17
    ring(s, cx, r + 3, y - 6, 6, 'stone', 2); corbels(s, cx, r + 2, y, 'stone', 3); under(s, cx, r + 1, y + 4, 3); merlons(s, cx, r + 3, y - 6, 'stone', 2, h=5); s.sb(cx - r, y - 14, cx + r, y - 11, 1); s.cone(cx, r + 1, 9, y - 8, 'verdi', bend=4, ch=4, tw=5, lit=1, flare=2)
    s.vl(cx - 1, 2, 11, 'bronze', 1); s.vl(cx, 2, 11, 'bronze', 4); s.fill(s.poly((cx + 1, 3), (cx + 7, 1), (cx + 9, 4), (cx + 5, 7), (cx + 1, 6)), 'bronze', 1); s.dot('bronze', 4, (cx + 2, 5), (cx + 4, 4), (cx + 6, 3))                                                   # a leaf, for the wind
    lit(s, cx - 1, 76, 'stone'); slit(s, cx - 8, 100, mat='stone'); s.drum(cx, 17.6, 94, 95, 'stone', 'plaster', 1, bend=3); s.ivy(s.poly((30, 126), (32, 100), (36, 84), (41, 80), (41, 126)), 4, .66); s.dot('pink', 1, (36, 92), (39, 104), (35, 114)); trim(s, cx); s.outline(); trim(s, cx); return s


def gt_gate4():
    """The porter's.  He lives over the arch in a wooden box, with a stove.  He's let in three kings and a very great many cows, and he says you can't tell till they speak."""
    def f(s, a, b):
        s.sb(64, 66, 100, 75, 1); s.wall(s.box(62, 58, 97, 72), 'wood', 'plank', 3, right=4); s.hl(60, 99, 73, 'oak', 6); [s.b(x, 73, x + 2, 76, 'oak', 3) for x in (64, 78, 92)]; s.front(s.poly((57, 60), (62, 49), (97, 49), (102, 60)), 49, 'terra', 3, kind='slate', ch=4, tw=6, top=1, low=1); s.hl(57, 101, 60, 'terra', 1); s.hl(57, 101, 61, 'oak', 7)
        s.win(68, 63, 10, 8, 2, 1, 'oak', lit=True, sill=None); s.win(83, 63, 10, 8, 2, 1, 'oak', lit=True, sill=None, curtain='red'); s.b(88, 48, 91, 55, 'iron', 3) ; s.vl(88, 48, 55, 'iron', 1); s.hl(87, 92, 48, 'iron', 2)
    return gate('coast', False, 739, f, lambda s, a, b: hung(s, 78, 84))
def gt_gate6():
    """The town's.  The watch is one old Growlithe, who sleeps on the wall above the arch with one eye open.  It isn't always the same eye."""
    def f(s, a, b): m = s.poly((88, 68), (103, 68), (103, 74), (88, 74)); s.fill(s.disc(96, 72, 9, 6) & (s.Y < 76), 'keep', 1); s.fill(s.disc(96, 72, 7, 4.4), 'copper', 3); s.fill(s.disc(96, 71.5, 4, 2.6), 'copper', 1); s.art(110, 53, ['........yy..', '..oooo.yoo..', '.odoodooooo.', 'yoooooooeoon', 'yyodoooyooo.', '.yyoooyyyy..'], {'o': ('fire', 1), 'd': ('dark', 5), 'y': ('cream', 1), 'e': ('dark', 6), 'n': ('dark', 6)})
    return gate('coast', True, 743, f, lambda s, a, b: (hung(s, 66, 88), hung(s, 122, 88)))


def _snowed(s, a, b):
    m = s.box(a, 50, b, 66) & (s.m == MI['keep']); s.fill(m & (s.t <= 1), 'snow', 1); s.fill(m & s.box(a, 51, b, 58) & (hsh(s.X // 4, s.Y // 3, 6) < .7) & (s.t >= 4), 'snow', 3)
    for x in range(a, b + 1): s.dot('snow', 0, (x, 48)); s.dot('snow', 1, (x, 64)); h = int(hsh(x // 2, 5) * 6) if hsh(x // 2, 9) < .45 else 0; s.vl(x, 65, 65 + h, 'snow', 1 + x % 2) if h else None
def gt_gate4_n():
    """The ice gate.  The horn over it is a Mamoswine's.  You blow it if you want to come in, and they send somebody down to hear why."""
    def f(s, a, b): _snowed(s, a, b); s.b(a + 8, 68, b - 8, 70, 'wood', 2); s.hl(a + 8, b - 8, 70, 'wood', 6); s.vl(70, 70, 74, 'iron', 3); s.vl(90, 70, 72, 'iron', 3); [s.fill(s.disc(66 + i, 80 - 6 * np.sin(np.pi * i / 30) * .6 - i * .12, 1.2 + i * .09), 'cream', 1 if i % 7 else 3) for i in range(28)]
    return gate('north', False, 751, f, lambda s, a, b: hung(s, 60, 84))
def gt_gate6_n():
    """The Thane's.  Two carved dragons look out from over the arch, older than the wall.  The story is they'll turn round if the lake ever thaws, and people do check."""
    def f(s, a, b):
        _snowed(s, a, b); s.b(a + 6, 67, b - 6, 71, 'bark', 2); s.hl(a + 6, b - 6, 67, 'snow', 0); s.hl(a + 6, b - 6, 71, 'bark', 6); [s.b(x, 68, x + 1, 70, 'wood', 1) for x in range(a + 12, b - 10, 8)]
        head = ['.......oo..', '......oww..', '..h..owww..', '.wwwowwwwk.', 'wwewwwwwwk.', 'wwwwwwwwkk.', 'kkwwwwwkk..', '...kkwwwk..', '.....wwwk..', '....owwwkk.', '....wwwwwk.', '...owwwwwk.', '...wwwwwkk.', '...wwwwwkk.']
        s.sb(a + 17, 62, a + 21, 76, 1); s.art(a + 7, 58, head, {'w': ('wood', 1), 'o': ('wood', 0), 'e': ('dark', 6), 'k': ('wood', 4), 'h': ('cream', 0)}); s.art(b - 18, 58, head, {'w': ('wood', 2), 'o': ('wood', 1), 'e': ('dark', 6), 'k': ('wood', 5), 'h': ('cream', 1)}, True)
    return gate('north', True, 757, f, lambda s, a, b: (hung(s, 78, 86), hung(s, 110, 86)))
def _hot(s, a, b, every):
    for x in range(a + 7, b - 6, every): s.b(x, 57, x + 5, 60, 'rust', 3); s.hl(x - 1, x + 6, 57, 'rust', 1); s.b(x + 1, 53, x + 4, 56, 'ember', 2); s.dot('ember', 0, (x + 2, 54), (x + 3, 55)); s.dot('ember', 3, (x + 2, 52), (x + 3, 51), (x + 1, 52))
def gt_gate4_e():
    """The forge gate.  The doors go up instead of open, on two chains, and it takes four men or one Machamp.  He gets a man's wage.  He gets four men's wages, he's pointed out, if you count properly."""
    def f(s, a, b):
        _hot(s, a, b, 26); D = s.box(a + 6, 70, b - 6, 86) & (s.m != MI['soot']); s.fill(s.box(a + 6, 74, b - 6, 88), 'rust', 3); s.shade(s.box(a + 6, 74, b - 6, 88) & (s.X % 7 == 0), 2); [s.hl(a + 6, b - 6, y, 'iron', 3) for y in (77, 84)]; [s.dot('iron', 0, (x, y)) for x in range(a + 9, b - 6, 7) for y in (77, 84)]; [s.fill(s.poly((x, 89), (x + 5, 89), (x + 2.5, 95)), 'iron', 3) for x in range(a + 7, b - 9, 7)]
        for x in (a + 12, b - 13): [s.b(x, y, x + 1, y + 1, 'iron', 1 if y % 4 else 4) for y in range(64, 75, 2)]
    return gate('ash', False, 761, f)
def gt_gate6_e():
    """The Dominar's.  There's a Salamence's skull over it, and the light behind the eyes is a boy with a lantern, who's on till ten."""
    def f(s, a, b):
        _hot(s, a, b, 27); sk = ['h..........................h', 'hh........................hh', '.hhh....cccccccccc.....hhh.', '..hhhh.cccccccccccc.hhhhh..', '....hhcccccccccccccchhh....', '......ccccccccccccck.......', '......cceeccccceeck........', '.......ceeckcckeek.........', '.......cccckcckcck.........', '........ccccccckk..........', '........c.cc.cc.k..........', '........c..c..c.k..........']
        s.sb(84, 66, 113, 78, 1); s.art(82, 63, sk, {'c': ('cream', 1), 'k': ('cream', 4), 'h': ('cream', 3), 'e': ('ember', 1)})
    return gate('ash', True, 769, f, lambda s, a, b: (hung(s, 62, 88, 'ember'), hung(s, 126, 88, 'ember')))
def _grown(s, a, b, k):
    s.ivy(s.poly((a, 58), (b, 56), (b, 70), (b - 14, 76), (a + 46, 70), (a + 20, 78), (a + 8, 90), (a, 92)), k, .6); [s.dot(c, 1, (a + 4 + (i * 23) % (b - a - 6), 60 + (i * 7) % 13)) for i, c in enumerate(('pink', 'cloth', 'gold', 'pink', 'violet', 'cloth', 'pink', 'gold'))]
def gt_gate4_l():
    """The postern.  Two willows were planted either side for shade and they've met.  Nobody shuts it now, because it would mean cutting the bow."""
    def f(s, a, b):
        _grown(s, a, b, 3)
        for k, x in enumerate(range(a + 2, b - 1, 3)):                                                    # the bow, hanging in the arch: long at the sides, short in the middle where people's hats are
            u = abs(x - (a + b) / 2) / ((b - a) / 2); y = int(90 - 17 * np.sqrt(max(0, 1 - u * u))); h = int(6 + 15 * u ** 2 + 5 * hsh(x, 3)); [s.dot('leaf', 1 if (q + k) % 4 == 0 else 2 if x < 80 else 3, (x + (q // 5 + k) % 2, y - 3 + q)) for q in range(h)]
    return gate('wood', False, 773, f, lambda s, a, b: hung(s, 78, 84, 'glow'))
def gt_gate6_l():
    """Kingsgate.  The flowers over the arch are Florges' doing.  They change with the news, and people who can read them walk a bit faster some mornings."""
    def f(s, a, b):
        _grown(s, a, b, 5)
        for x, y, c in ((70, 72, 'pink'), (82, 68, 'gold'), (95, 66, 'violet'), (108, 68, 'pink'), (120, 72, 'cloth')): s.fill(s.disc(x + .5, y + .5, 4.6), c, 2); s.fill(s.disc(x, y, 3.4), c, 1); s.fill(s.disc(x + .5, y + .5, 1.6), 'gold' if c != 'gold' else 'cloth', 0)
    return gate('wood', True, 787, f, lambda s, a, b: (hung(s, 64, 90, 'glow'), hung(s, 124, 90, 'glow')))
def gt_gate4_c():
    """The pilgrims'.  Over it there's a sun with a face, and he's smiling, and it took the Accord eleven sittings to agree that he should be."""
    def f(s, a, b): [s.ln(80, 66, int(80 + 13 * np.cos(q)), int(66 + 9 * np.sin(q)), 'gold', 2) for q in np.arange(0, 6.28, .524)]; m = s.disc(80, 66, 7.4); s.fill(m, 'gold', 1); s.shade(m & (s.X + s.Y > 149), 1); s.shade(s.edge(m, 1, 0) | s.edge(m, 0, 1), 2); s.dot('gold', 5, (77, 64), (82, 64), (77, 68), (78, 69), (79, 69), (80, 69), (81, 69), (82, 68))
    return gate('crown', False, 797, f, lambda s, a, b: (hung(s, 62, 86, 'glow'), hung(s, 94, 86, 'glow')))
def gt_gate6_c():
    """The Eighteen Gates have eighteen lights over every arch, one for each kingdom that signed.  The lamplighter does them in the order they did."""
    def f(s, a, b):
        s.b(a + 4, 66, b - 4, 72, 'white', 1); s.hl(a + 4, b - 4, 66, 'gold', 1); s.hl(a + 4, b - 4, 72, 'gold', 3)
        for i in range(18): x = a + 6 + int(i * 4.8); c = ('cloth', 'red', 'navyp', 'leaf', 'gold', 'volt', 'wine', 'violet', 'umber', 'sky', 'pink', 'moss', 'stone', 'plum', 'fire', 'dark', 'grey', 'rose')[i]; s.b(x, 68, x + 2, 70, c, 1); s.dot(c, 0, (x, 68)); s.dot(c, 3, (x + 2, 70))
        s.b(92, 58, 99, 63, 'gold', 1) if 0 else None
    return gate('crown', True, 809, f, lambda s, a, b: (hung(s, 66, 88, 'glow'), hung(s, 122, 88, 'glow')))


ALL = {k: v for k, v in list(globals().items()) if k.startswith('gt_')}
