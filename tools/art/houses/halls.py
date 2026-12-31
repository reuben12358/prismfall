"""halls.py - the great hall and the office, which stand in a good many towns under different names (Claude 2026-12-28).  By hand."""
from brush import *


def pinnacle(s, x, y0, y1, mat='nave', t=1):
    """a buttress: it stands out from the wall, gets thinner as it goes up, and has a little spire on it"""
    s.sb(x + 7, y0 + 14, x + 10, y1, 1); s.b(x, y0 + 40, x + 7, y1, mat, t + 1); s.vl(x, y0 + 40, y1, mat, t); s.b(x + 6, y0 + 40, x + 7, y1, mat, t + 3); s.fill(s.poly((x - 1, y0 + 42), (x + 1, y0 + 36), (x + 7, y0 + 36), (x + 9, y0 + 42)), mat, t); s.hl(x - 1, x + 8, y0 + 42, mat, 6); s.b(x + 1, y0 + 12, x + 6, y0 + 36, mat, t + 1); s.vl(x + 1, y0 + 12, y0 + 36, mat, t); s.vl(x + 6, y0 + 12, y0 + 36, mat, t + 3)
    for y in range(y0 + 46, y1 - 6, 14): s.hl(x + 1, x + 6, y, mat, t + 3)
    s.b(x, y0 + 10, x + 7, y0 + 12, mat, t); s.hl(x, x + 7, y0 + 13, mat, 6); s.fill(s.poly((x + 1, y0 + 10), (x + 4, y0), (x + 7, y0 + 10)), mat, t); s.shade(s.poly((x + 4, y0), (x + 7, y0 + 10), (x + 4, y0 + 10)), 2); s.dot('lamp', 1, (x + 3, y0 + 7), (x + 4, y0 + 7)); s.b(x - 1, y1 - 7, x + 8, y1, mat, t + 1); s.hl(x - 1, x + 8, y1 - 7, mat, max(0, t - 1)); s.vl(x + 8, y1 - 7, y1, mat, 5); s.hl(x - 1, x + 8, y1, mat, 6)


def lancet(s, x, y, w, h, mat='nave', lit=True, t=1, cols=2):
    """a pointed window: two arcs that meet, a stone edge, tracery in the head of it"""
    c = x + w / 2; m = s.box(x, y + w // 2 + 1, x + w - 1, y + h - 1) | s.disc(x + w, y + w * .85, w) & s.disc(x, y + w * .85, w) & (s.Y <= y + w // 2 + 1) & (s.Y >= y); q = s.swell(m, 2) & (s.Y < y + h); s.fill(q, mat, t); s.shade(s.edge(q, -1, 0) | s.edge(q, 0, -1), -1); s.shade(s.edge(q, 1, 0), 2); s.fill(m, 'lamp' if lit else 'glass', np.where(s.Y < y + 4, 3, np.where(s.Y < y + h * .45, 2, 1)) if lit else 4); s.shade(s.edge(m, -1, 0) | s.edge(m, 0, -1), 2)
    for i in range(1, cols): s.fill(m & (s.X == int(x + round(i * w / cols))) & (s.Y > y + w * .7), mat, 5)
    for k in range(int(y + w), y + h - 2, 7): s.fill(m & (s.Y == k), mat, 5)
    s.fill(m & (abs(np.hypot(s.X + .5 - c, s.Y - (y + w * .62)) - w * .24) < .6), mat, 5) if w > 6 else None; s.hl(x - 2, x + w + 1, y + h, mat, max(0, t - 1)); s.hl(x - 2, x + w + 1, y + h + 1, mat, 6)


def cv_lantern():
    """The hall.  For the Pageant they light every window of it, four hundred and six, and it takes two people with poles from five o'clock till seven.  The rest of the year there's just the one lit, up
    in the little spire, so you can find your way home by it."""
    s = Board(12, 9, 821)
    # the long roof, with a rib over every buttress; the ends of it come in
    s.wall(s.box(9, 44, 182, 143), 'nave', 'stone', 3, right=8); F = s.poly((3, 47), (12, 15), (179, 15), (188, 47)); s.front(F, 15, 'nave', 4, kind='slate', ch=4, tw=6, top=2, low=1); s.fill(s.poly((3, 47), (12, 15), (15, 15), (7, 47)), 'nave', 2); s.fill(s.poly((188, 47), (179, 15), (176, 15), (184, 47)), 'nave', 6)
    s.b(12, 11, 179, 15, 'nave', 2); s.hl(12, 179, 11, 'nave', 1); s.hl(12, 179, 15, 'nave', 6); [s.b(x, 7, x + 1, 11, 'nave', 1 if x % 12 else 2) for x in range(14, 180, 6)]; [s.dot('gold', 1, (x, 6), (x + 1, 6)) for x in range(14, 180, 12)]
    # the little spire, and the light
    s.shade(s.poly((52, 16), (62, 26), (62, 34), (38, 34)), 1); s.b(39, 14, 52, 25, 'nave', 2); s.vl(39, 14, 25, 'nave', 0); s.b(50, 14, 52, 25, 'nave', 4); s.b(41, 15, 49, 24, 'lamp', 1); s.b(43, 17, 47, 23, 'lamp', 0); s.vl(45, 15, 24, 'nave', 5); s.hl(37, 54, 25, 'nave', 1); s.hl(37, 54, 26, 'nave', 6); s.fill(s.poly((36, 15), (45.5, -2), (55, 15)), 'nave', 2); s.shade(s.poly((46, -2), (55, 15), (46, 15)), 2); s.hl(37, 54, 14, 'gold', 2); s.hl(37, 54, 15, 'nave', 6)
    # dormers in the slates, small, one of them open for the bats
    for x, l in ((22, True), (66, True), (140, True), (160, False)): s.dormer(x, 25, 11, 9, 'nave', wall='nave', frame='oak', lit=l, back=5, fall=3)
    # the parapet
    s.b(5, 46, 186, 49, 'nave', 1); s.hl(5, 186, 46, 'nave', 0); s.hl(5, 186, 49, 'nave', 5); [s.fill(s.disc(x, 54, 2.2), 'dark', 5) for x in range(14, 184, 8)]; s.b(7, 50, 184, 50, 'nave', 2); s.sb(9, 57, 182, 60, 1); s.hl(8, 183, 57, 'nave', 1); s.hl(8, 183, 58, 'nave', 6)
    # two rows of lights
    for x, l in ((17, True), (41, True), (62, True), (140, True), (164, True)): lancet(s, x, 64, 12, 30, lit=l)
    s.b(8, 99, 183, 101, 'nave', 1); s.hl(8, 183, 99, 'nave', 0); s.hl(8, 183, 102, 'nave', 6); s.sb(9, 103, 182, 105, 1)
    for x, l in ((18, True), (42, False), (63, True), (141, True), (165, True)): lancet(s, x, 108, 10, 22, lit=l, t=2)
    for x in (7, 31, 55, 153, 177): pinnacle(s, x, 34, 143)
    # the front of it, standing out: gable, rose, porch
    s.sb(134, 60, 140, 143, 2); s.wall(s.below(104, 21, 1.02, 76, 131, 143), 'nave', 'stone', 2, right=6, seed=5); s.gable(104, 31, 20, 1.02, 17, 'nave', 'slate', 3, 5, 4, vm='nave', ch=4, tw=6, top=1, low=1)
    for k in range(4, 27, 5): [s.dot('nave', 0 if w < 0 else 2, (int(103.5 + w * k), 19 + k), (int(103.5 + w * k), 18 + k)) for w in (-1, 1)]
    s.b(102, 6, 105, 20, 'nave', 1); s.vl(105, 6, 20, 'nave', 4); s.hl(100, 107, 10, 'nave', 1); s.fill(s.disc(104, 5, 2.4), 'gold', 1)
    m = s.disc(104, 63, 15.5); s.fill(m, 'nave', 0); s.shade(m & (s.X + s.Y > 178), 2); g = s.disc(104, 63, 13); s.fill(g, 'lamp', 1); an = (np.arctan2(s.Y + .5 - 63, s.X + .5 - 104) + np.pi) / (2 * np.pi) * 12; rr = np.hypot(s.X + .5 - 104, s.Y + .5 - 63)
    for i, c in enumerate(('red', 'gold', 'violet', 'gold', 'navyp', 'gold', 'red', 'gold', 'violet', 'gold', 'navyp', 'gold')): s.fill(g & (np.floor(an) == i) & (rr > 5) & (rr < 11.4), c if c != 'gold' else 'lamp', 1)
    s.fill(g & (abs(an - np.round(an)) * rr * .52 < .62) & (rr > 4.4), 'nave', 5); s.fill(g & (abs(rr - 5) < .7) | g & (rr > 11.4) & (rr < 12.2), 'nave', 5); s.shade(g & (s.X + s.Y < 154) & (rr > 9), 1); s.fill(s.disc(104, 63, 2.4), 'lamp', 0)
    s.b(76, 82, 131, 84, 'nave', 1); s.hl(76, 131, 82, 'nave', 0); s.hl(76, 131, 85, 'nave', 6); [s.b(x, 88, x + 3, 95, 'nave', 4) or s.b(x + 1, 89, x + 2, 95, 'nave', 1) or s.dot('rose', 1, (x + 1, 88), (x + 2, 88)) for x in (80, 86, 118, 124)]
    # the porch goes back in four steps
    for k, t in enumerate((0, 3, 1, 4)):
        w = 40 - k * 7; x = 104 - w / 2; m = s.box(int(x), 112, int(x + w - 1), 143) | s.disc(x + w, 113, w * .98) & s.disc(x, 113, w * .98) & (s.Y < 113) & (s.Y >= 86 + k * 4); s.fill(m, 'nave', t); s.shade(m & (s.X > 104 + w * .3), 1)
    m = s.box(97, 114, 110, 143) | s.disc(111, 114, 14) & s.disc(97, 114, 14) & (s.Y < 114); s.fill(m, 'oak', 3); s.shade(m & (s.X % 4 == 0), 2); s.fill(m & (s.Y < 113), 'lamp', 2); s.fill(m & ((s.Y == 113) | (s.Y == 114)), 'nave', 3); s.vl(103, 106, 143, 'oak', 6); s.vl(104, 106, 143, 'oak', 5); [s.hl(98, 109, y, 'iron', 3) for y in (120, 133)]; s.dot('brass', 1, (101, 128), (106, 128))
    s.b(86, 136, 96, 143, 'nave', 1); s.b(111, 136, 121, 143, 'nave', 2); s.hl(86, 96, 136, 'nave', 0); s.hl(111, 121, 136, 'nave', 0); s.hl(86, 121, 143, 'nave', 5)
    for x in (82, 122): s.vl(x + 1, 100, 106, 'iron', 3); s.b(x - 1, 106, x + 4, 115, 'iron', 4); s.b(x, 107, x + 3, 113, 'lamp', 1); s.b(x + 1, 108, x + 2, 112, 'lamp', 0); s.fill(s.poly((x - 2, 106), (x + 1.5, 102), (x + 5.5, 106)), 'iron', 3)
    s.foot(12, 74, 136, 143, 'nave', 2); s.foot(133, 180, 136, 143, 'nave', 2); s.outline(); return s


def cv_customs():
    """The office.  A hundred and nine rooms and a form for each of them.  The window on the top floor that's bricked up was a tax once; they've forgotten which, but it's still being paid.  Everyone
    goes in by the middle and comes out by the side, older."""
    s = Board(10, 8, 823)
    s.wall(s.box(6, 44, 153, 127), 'moor', 'stone', 1, right=7); s.quoins(6, 54, 118, -1, 'stone', 1); s.quoins(153, 54, 118, 1, 'stone', 1)
    s.mansard(1, 158, 44, 24, 11, 'slate', dp=11, wx=(6, 153), gutter='stone', rib='iron', crest=5, lit=1, face=2, dim=4)
    # four stacks for a hundred and nine fireplaces
    for x, h in ((20, 21), (44, 18), (128, 19)): s.stack(x, 3 if h > 19 else 6, 13, h, 'moor', 'stone', pots=3, fall=4)
    for x, l in ((36, False), (128, True), (145, False)): s.dormer(x, 26, 13, 12, 'slate', wall='stone', frame='white', lit=l, back=5)
    s.dormer(16, 26, 13, 12, 'slate', wall='stone', frame='white', lit=True, back=5)
    # the storeys of the two wings
    for y, h, up in ((54, 15, 0), (78, 15, 1), (102, 13, 2)):
        for k, x in enumerate((13, 30, 47, 118, 135)):
            lit = (k * 5 + up * 3) % 7 < 3
            if up == 0 and k == 1: s.wall(s.box(x, y, x + 8, y + h - 1), 'rust', 'brick', 3, right=0); s.hl(x - 1, x + 9, y - 1, 'stone', 1); s.hl(x - 1, x + 9, y + h, 'stone', 1); s.hl(x, x + 8, y, 'moor', 5); continue
            s.win(x, y, 9, h, 2, 3 if up < 2 else 2, 'white', lit=lit, sill='stone', lintel='stone', curtain='cloth' if lit and k % 2 else None, blind=5 if not lit and (k + up) % 3 == 0 else 0)
    s.band(6, 153, 73, 'stone', 2); s.band(6, 153, 97, 'stone', 2); s.vl(26, 48, 120, 'iron', 3) if 0 else None; s.vl(148, 49, 120, 'iron', 3); s.vl(149, 49, 120, 'iron', 5)
    # the middle comes forward and goes up: its own roof, a clock, and the balcony the notices are read from
    s.sb(115, 50, 120, 127, 2); s.wall(s.box(62, 36, 114, 127), 'stone', 'stone', 1, right=5, seed=4); s.quoins(62, 44, 92, -1, 'stone', 0); s.quoins(114, 44, 92, 1, 'stone', 1)
    s.mansard(57, 119, 36, 15, 13, 'slate', dp=8, wx=(62, 114), gutter='stone', rib='iron', crest=5, lit=0, face=2, dim=4); s.shade(s.poly((119, 30), (124, 35), (124, 44), (117, 44)), 1)
    m = s.disc(88, 30, 10.4); s.shade(s.disc(90, 32, 10.4) & ~m, 2); s.fill(m, 'stone', 0); s.shade(m & (s.X + s.Y > 124), 3); s.fill(s.disc(88, 30, 8), 'cloth', 0); s.shade(s.disc(88, 30, 8) & (s.Y < 25), 1); s.vl(87, 25, 30, 'dark', 5); s.vl(88, 25, 30, 'dark', 5); s.ln(88, 30, 92, 32, 'dark', 5); [s.dot('dark', 3, (int(87.5 + 6.4 * np.cos(a)), int(29.5 + 6.4 * np.sin(a)))) for a in np.arange(0, 6.28, .5236)]; s.vl(87, 0, 6, 'iron', 2); s.vl(88, 0, 6, 'iron', 4); s.dot('brass', 0, (87, 0), (88, 0)); s.sb(62, 39, 114, 42, 1)
    for x, l in ((67, True), (102, True)): s.win(x, 50, 9, 16, 2, 3, 'white', lit=l, sill='stone', lintel='stone')
    s.arched(82, 47, 13, 20, lit=True, stone='stone', frame='oak', t=1, cols=2, rows=3, light='lamp')
    s.band(62, 114, 73, 'stone', 1); s.arched(67, 78, 9, 13, lit=True, stone='stone', frame='oak', light='lamp', curtain='red'); s.arched(101, 78, 9, 13, lit=False, stone='stone', frame='oak'); s.door(81, 76, 15, 18, 'oak', arch=0, frame='stone', step=None, light=9, t=3); s.vl(88, 77, 93, 'oak', 6)
    s.balcony(72, 104, 86, 8, stone='stone', t=1, drop=4); s.b(74, 96, 77, 100, 'stone', 2); s.b(99, 96, 102, 100, 'stone', 3)
    # the way in: glass over it, a man's height of brass either side, three steps
    s.sb(66, 98, 110, 100, 1); s.b(77, 100, 100, 125, 'stone', 3); s.door(81, 104, 14, 22, 'oak', arch=0, frame='stone', step=None, light=6, t=2); s.vl(88, 105, 125, 'oak', 6); s.dot('brass', 0, (86, 116), (90, 116)); s.pilaster(73, 97, 122, 5, 'stone', 1); s.pilaster(99, 97, 122, 5, 'stone', 1)
    s.lampion(66, 104); s.lampion(108, 104); s.b(64, 113, 70, 121, 'brass', 2); s.hl(64, 70, 113, 'brass', 0); s.hl(64, 70, 121, 'brass', 5); [s.hl(65, 69, y, 'brass', 4) for y in (115, 117, 119)]; s.b(107, 113, 113, 122, 'cloth', 1); s.hl(107, 113, 122, 'cloth', 4); [s.hl(108, 112 - y % 3, y, 'dark', 3) for y in (115, 117, 119)]; s.dot('red', 1, (112, 120))
    # and out
    s.door(47, 103, 9, 20, 'fir', arch=0, frame='stone', step='stone', t=4)
    s.foot(6, 45, 120, 127, 'stone', 2); s.foot(59, 60, 120, 127, 'stone', 2); s.foot(116, 153, 120, 127, 'stone', 2); s.b(60, 121, 116, 127, 'stone', 2); s.steps(73, 104, 121, 127, 'stone', 2); s.b(60, 119, 72, 127, 'stone', 2); s.hl(60, 72, 119, 'stone', 0); s.b(105, 119, 116, 127, 'stone', 3); s.hl(105, 116, 119, 'stone', 1); s.hl(60, 116, 127, 'stone', 5); s.hl(46, 58, 125, 'stone', 1); s.hl(46, 58, 126, 'stone', 4); s.hl(46, 58, 127, 'stone', 5)
    s.outline(); return s


ALL = dict(cv_lantern=cv_lantern, cv_customs=cv_customs)
