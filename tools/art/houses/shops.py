"""shops.py - places with something in the window (Claude 2026-12-28).  One at a time, by hand."""
from brush import *


def sp_fish():
    """The fishmonger's.  The Magikarp on the roof is wood and as long as a cart.  It was a carnival float, it won, and nobody could think where else to put it.  Everything on the slab is fresher."""
    s = Board(4, 6, 241)
    s.wall(s.box(5, 40, 60, 95), 'sky', 'board', 2, right=4)
    s.hip(0, 63, 40, 22, 17, 11, 'slate', 'slate', ch=4, tw=6, top=1, low=1); s.eave(0, 63, 40, 'slate', 3, 4, wx0=5, wx1=60)
    # the smoke-house vent
    s.stack(50, 4, 8, 16, 'rust', 'stone', pots=0); s.dot('cloth', 2, (54, 1), (55, 0), (53, 2)); s.dot('cloth', 1, (56, 1), (52, 1))
    # the float
    s.shade(s.poly((12, 26), (46, 24), (50, 32), (18, 35)), 2)
    m = s.disc(25, 18, 13.5, 8.5); s.fill(m, 'red', 2); s.shade(m & (s.Y > 21), 1); s.shade(m & (s.Y > 24), 1); s.shade(m & ((s.X - 21) ** 2 / 60 + (s.Y - 13) ** 2 / 9 < 1), -1)
    k = m & ((s.X + (s.Y // 3 % 2) * 2) % 4 == 0) & (s.Y % 3 == 2) & (s.X > 19); s.shade(k, 2)
    s.fill(s.poly((37, 18), (47, 9), (48, 14), (44, 18), (48, 23), (46, 28)), 'red', 2); s.shade(s.poly((37, 18), (48, 23), (46, 28)), 1); s.ln(40, 18, 46, 12, 'red', 4); s.ln(40, 19, 45, 25, 'red', 4)
    s.fill(s.poly((19, 11), (20, 3), (23, 7), (25, 2), (28, 7), (31, 4), (31, 12)), 'gold', 1); s.ln(20, 4, 21, 10, 'gold', 4); s.ln(25, 3, 25, 10, 'gold', 4); s.ln(30, 5, 29, 11, 'gold', 4)
    s.fill(s.poly((22, 26), (30, 26), (28, 32), (24, 30)), 'gold', 2); s.fill(s.disc(17.5, 16, 3), 'cloth', 0); s.b(17, 15, 18, 17, 'dark', 6); s.fill(s.poly((10, 18), (15, 18), (14, 23), (10, 22)), 'rose', 1); s.b(10, 19, 12, 21, 'dark', 5); s.ln(13, 24, 9, 29, 'cream', 1); s.ln(15, 25, 13, 31, 'cream', 1)
    s.fill(s.poly((27, 17), (34, 15), (33, 23)), 'red', 3); s.ln(28, 18, 33, 18, 'red', 5); s.ln(28, 19, 32, 21, 'red', 5); s.vl(20, 27, 35, 'wood', 4); s.vl(33, 25, 34, 'wood', 4)
    # the slab, out under the canvas
    s.b(7, 50, 46, 80, 'dark', 5); s.b(8, 60, 45, 72, 'lamp', 4); s.b(10, 62, 14, 66, 'lamp', 2); s.b(37, 62, 41, 66, 'lamp', 2)
    s.b(23, 67, 29, 73, 'cloth', 1); s.vl(29, 67, 73, 'cloth', 4); s.b(24, 62, 28, 66, 'rose', 1); s.vl(28, 62, 66, 'rose', 3); s.b(24, 60, 28, 62, 'cloth', 0); s.dot('dark', 6, (25, 64), (27, 64)); s.b(24, 69, 28, 73, 'navyp', 2)            # him
    s.awning(5, 48, 47, 9, 'navyp', 'cloth', 5)
    m = s.poly((9, 73), (45, 73), (49, 82), (5, 82)); s.fill(m, 'glass', 1); s.shade(m & (hsh(s.X // 2, s.Y // 2, 4) < .3), 1); s.shade(m & (hsh(s.X, s.Y, 5) < .15), -1); s.b(5, 82, 49, 88, 'white', 2); s.hl(5, 49, 82, 'white', 0); s.hl(5, 49, 88, 'white', 5); s.vl(49, 83, 88, 'white', 4)
    fish = ['.aaa..a', 'aeaabaa', '.bbb..b']
    for x, y, c, f in ((10, 74, 'slate', 0), (19, 75, 'red', 0), (28, 74, 'gold', 1), (37, 75, 'slate', 0), (8, 78, 'pink', 1), (16, 79, 'slate', 0), (25, 78, 'grey', 0), (34, 79, 'red', 1), (41, 78, 'slate', 0)): s.art(x, y, fish, {'a': (c, 1), 'b': (c, 3), 'e': ('dark', 6)}, bool(f))
    s.b(8, 89, 10, 95, 'wood', 4); s.b(44, 89, 46, 95, 'wood', 5); s.sb(5, 89, 49, 91, 2); s.crate(16, 88, 11, 8); s.crate(29, 88, 10, 8); s.hl(17, 25, 89, 'glass', 2); s.hl(30, 37, 89, 'pink', 2)
    s.foot(50, 60, 91, 95, 'stone', 2); s.door(51, 68, 10, 26, 'navyp', arch=0, frame='white', step='stone', light=6, t=3); s.win(12, 45, 0, 0) if 0 else None
    s.outline(); return s


def sp_bake():
    """The baker's.  It smells of it as far as the corner.  The oven's round the back and comes through the wall; the Pidgey on the chimney has worked out what time the trays come out."""
    s = Board(4, 7, 251)
    s.wall(s.box(2, 42, 50, 111), 'ochre', 'plaster', 2, right=0)
    F = s.poly((0, 42), (3, 14), (46, 14), (54, 42)); s.front(F, 14, 'terra', 3, kind='pan', ch=5, tw=4, top=2, low=1); s.ln(1, 41, 4, 14, 'terra', 1); s.ln(53, 41, 46, 14, 'terra', 5); s.ridge(3, 46, 11, 'terra', 1, 3, 6); s.eave(0, 54, 42, 'terra', 3, 4, tails=6, wx0=2, wx1=50)
    # the oven's own stack: it starts at the ground and gets thinner
    s.wall(s.poly((49, 62), (62, 62), (62, 111), (47, 111)), 'brick', 'brick', 2, right=3); s.fill(s.poly((47, 63), (51, 55), (60, 55), (63, 63)), 'stone', 2); s.hl(47, 62, 63, 'stone', 5); s.sb(47, 64, 62, 65, 2); s.wall(s.box(51, 14, 60, 55), 'brick', 'brick', 2, right=3); s.b(50, 9, 61, 13, 'stone', 1); s.b(52, 10, 59, 11, 'dark', 6); s.hl(50, 61, 13, 'stone', 5); s.vl(61, 9, 13, 'stone', 4); s.hl(50, 61, 9, 'stone', 0); s.bird(53, 4, 'wood', -1); s.sb(46, 64, 48, 104, 1)
    s.vl(50, 16, 60, 'brick', 6)
    for x, l in ((8, True), (28, False)): s.win(x, 52, 11, 13, 2, 2, 'white', lit=l, curtain='gold' if l else 'cloth'); s.shutters(x, 52, 11, 13, 'fir', sw=3); s.flowers(x - 1, 13, 66, 'red', 'gold')
    # the shop: green paint, a window full of it, a canvas gone pale
    s.b(1, 76, 47, 107, 'fir', 3); s.vl(1, 76, 107, 'fir', 1); s.vl(47, 76, 107, 'fir', 5); s.b(0, 74, 48, 77, 'fir', 2); s.hl(0, 48, 74, 'fir', 0); s.hl(0, 48, 77, 'fir', 6); s.sb(1, 78, 47, 79, 1)
    s.win(18, 82, 27, 20, 4, 1, 'fir', lit=True, sill=None); s.awning(17, 47, 78, 6, 'fir', 'cream', 4)
    s.hl(20, 42, 94, 'wood', 2); s.hl(20, 42, 101, 'wood', 2)
    for x, y, k in ((20, 91, 0), (26, 92, 1), (32, 91, 0), (38, 92, 1), (21, 98, 1), (27, 97, 2), (34, 98, 1), (39, 97, 0)):
        if k == 0: s.b(x, y, x + 4, y + 2, 'gold', 2); s.hl(x + 1, x + 3, y, 'gold', 0); s.hl(x, x + 4, y + 2, 'gold', 4); s.dot('gold', 4, (x + 1, y + 1), (x + 3, y + 1))
        elif k == 1: s.b(x, y, x + 5, y + 1, 'wood', 1); s.hl(x, x + 5, y + 1, 'wood', 3); s.dot('gold', 0, (x + 1, y), (x + 3, y))
        else: s.b(x, y - 2, x + 5, y + 3, 'cloth', 1); s.hl(x, x + 5, y + 3, 'cloth', 4); s.hl(x, x + 5, y, 'pink', 1); s.dot('red', 1, (x + 2, y - 3), (x + 3, y - 3))
    s.foot(1, 62, 107, 111, 'stone', 2)
    s.door(3, 84, 10, 24, 'fir', arch=0, frame='cream', light=8, step='stone', t=2); s.vl(8, 87, 95, 'fir', 4)
    # the sign: a loaf as big as a dog
    s.b(39, 68, 47, 69, 'iron', 4); m = s.disc(42.5, 74, 7, 4.4); s.fill(m, 'gold', 2); s.shade(m & (s.Y > 75), 2); s.shade(m & (s.Y < 72), -1); [s.ln(x, 72, x + 2, 75, 'gold', 5) for x in (38, 42, 46)]
    # flour that came this morning
    m = s.disc(56, 103, 5.5, 6) & (s.Y < 111); s.fill(m, 'cream', 2); s.shade(m & (s.X > 57), 2); s.fill(s.edge(m, 1, 0), 'cream', 5); s.hl(54, 58, 97, 'wood', 3); s.b(54, 95, 58, 96, 'cream', 1); s.hl(54, 57, 103, 'wood', 3); s.hl(54, 56, 105, 'wood', 3)
    s.outline(); return s


def sp_cloth():
    """The draper's.  The bolts hang from the gallery to the awning, new ones on the left.  You can tell what's in fashion from the end of the street, and what was from the other end."""
    s = Board(5, 8, 257)
    s.wall(s.below(40, 24, .95, 6, 77, 127), 'amber', 'plaster', 2, right=5)
    s.gable(40, 38, 24, .95, 23, 'crimson', 'pan', 2, 4, 3, vm='fir', left=39, right=39, ch=4, tw=4, top=1, low=1)
    s.stack(60, 14, 10, 25, 'brick', 'stone', pots=2)
    s.fill(s.poly((36, 40), (40.5, 34), (45, 40)), 'fir', 2); s.b(34, 41, 46, 53, 'fir', 4); s.win(35, 41, 11, 12, 2, 2, 'white', lit=True, sill=None); s.hl(33, 47, 40, 'fir', 1); s.hl(33, 47, 54, 'fir', 1)
    # the gallery under the gable
    s.sb(6, 60, 77, 63, 1); s.b(3, 64, 78, 67, 'fir', 2); s.hl(3, 78, 64, 'fir', 0); s.hl(3, 78, 67, 'fir', 6); s.rail(3, 78, 56, 9, 'fir', 4, 2); s.sb(6, 68, 77, 71, 2)
    for x in (10, 60): s.win(x, 47, 9, 9, 2, 1, 'white', lit=x < 30, sill=None)
    # the bolts
    L = [(7, 9, 32, 'violet', 0), (18, 8, 38, 'red', 1), (28, 10, 30, 'gold', 2), (40, 8, 36, 'navyp', 0), (50, 9, 28, 'cloth', 1), (61, 7, 24, 'leaf', 2), (70, 6, 34, 'pink', 0)]
    for x, w, h, c, k in L:
        s.sb(x + 2, 68, x + w + 1, 68 + h + 1, 2); s.b(x, 65, x + w - 1, 67 + h, c, 2); s.hl(x, x + w - 1, 65, c, 0); s.vl(x, 65, 67 + h, c, 1); s.vl(x + w - 1, 65, 67 + h, c, 4); s.vl(x + w // 2, 69, 66 + h, c, 3); s.vl(x + w // 2 - 1, 69, 66 + h, c, 1); s.hl(x, x + w - 1, 67 + h, c, 5)
        for y in range(71, 66 + h, 5):
            if k == 1: s.hl(x + 1, x + w - 2, y, c, 0)
            if k == 2: s.dot(c, 5, (x + 2, y), (x + w - 3, y + 2))
    # the shop
    s.b(6, 101, 77, 122, 'fir', 4); s.win(8, 106, 24, 17, 4, 1, 'fir', lit=True, sill=None); s.win(37, 106, 24, 17, 4, 1, 'fir', lit=True, sill=None); s.b(6, 99, 77, 102, 'fir', 2); s.hl(6, 77, 99, 'fir', 0); s.hl(6, 77, 102, 'fir', 6)
    for x, c in ((12, 'violet'), (22, 'red'), (41, 'gold'), (51, 'navyp')): s.b(x, 113, x + 5, 121, c, 2); s.b(x + 1, 110, x + 4, 113, c, 1); s.vl(x + 5, 113, 121, c, 4); s.dot('cream', 1, (x + 2, 109), (x + 3, 109))
    s.awning(5, 63, 102, 6, 'fir', 'cream', 4)
    s.foot(6, 77, 123, 127, 'stone', 2)
    s.door(67, 104, 10, 21, 'fir', arch=0, frame='cream', light=6, step='stone', t=2); s.sb(66, 103, 77, 104, 1)
    s.outline(); return s


def sp_pots():
    """The potter's.  The kiln was here first and it's still the tallest thing in the lane.  When it's firing the whole house is warm and the cat goes out.  The green is her own recipe and she'll take
    it with her."""
    s = Board(4, 6, 263)
    # the house, small, up against the warm side
    s.wall(s.box(2, 38, 40, 95), 'cream', 'plaster', 2, right=0)
    s.front(s.poly((0, 38), (3, 14), (34, 14), (43, 38)), 14, 'umber', 3, kind='slate', ch=4, tw=6, top=2, low=1); s.ridge(3, 34, 11, 'umber', 1, 3, 6); s.ln(1, 37, 4, 14, 'umber', 0); s.eave(0, 43, 38, 'umber', 3, 3, wx0=2, wx1=40)
    s.dormer(16, 16, 11, 9, 'umber', wall='cream', frame='oak', lit=True, back=7)
    for x in (2, 20): s.post(x, 42, 68, 'oak', 3, 3)
    s.win(8, 47, 10, 13, 2, 2, 'oak', lit=True); s.win(26, 47, 9, 13, 2, 2, 'oak', lit=False); s.beam(2, 40, 66, 'oak', 3, 2); s.sb(2, 69, 40, 70, 1); s.sb(33, 41, 40, 68, 1)
    # the kiln: a brick bottle
    for y in range(4, 82):
        u = (y - 4) / 78.0; w = 5.2 + 9.3 * np.clip((u - .16) / .46, 0, 1) ** 1.25; row = (s.Y == y) & (abs(s.X + .5 - 48.5) <= w); z = (s.X + .5 - 48.5) / w; s.wall(row, 'brick', 'brick', 2, right=0, left=0); s.shade(row & (z < -.35) & (z > -.85), -1); s.shade(row & (z > .25), 1); s.shade(row & (z > .65), 1)
    s.b(42, 1, 54, 4, 'soot', 3); s.b(43, 1, 53, 2, 'dark', 6); s.hl(42, 54, 4, 'soot', 5); s.vl(54, 1, 4, 'soot', 5)
    for y in (18, 34, 50): k = s.box(33, y, 63, y) & (s.m == MI['brick']); s.fill(k, 'iron', 3); s.shade(s.box(33, y + 1, 63, y + 1) & (s.m == MI['brick']), 2); s.fill(k & (s.X > 40) & (s.X < 44), 'iron', 1)
    s.dot('soot', 4, (44, 6), (47, 8), (51, 6), (46, 10), (52, 9), (49, 12)); s.b(46, 38, 50, 41, 'dark', 6); s.b(47, 39, 49, 41, 'lamp', 2); s.hl(45, 51, 37, 'stone', 2); s.b(45, 58, 52, 67, 'soot', 5); s.b(46, 60, 51, 67, 'lamp', 3); s.b(47, 63, 50, 67, 'lamp', 1); s.hl(44, 53, 57, 'stone', 2)
    # the shelves outside, and what's on them
    s.wall(s.box(17, 71, 58, 91), 'oak', 'plank', 4, right=3); s.b(16, 70, 60, 71, 'umber', 2); s.hl(16, 60, 70, 'umber', 1); s.hl(16, 60, 72, 'oak', 7)
    for y in (81, 91): s.b(17, y, 59, y + 1, 'wood', 2); s.hl(17, 59, y, 'wood', 1); s.hl(17, 59, y + 2, 'wood', 6)
    jug = ['.aa..', 'abb.c', 'abbbc', 'abbcc', '.bbc.']; jar = ['.aab.', 'aabbc', 'aabbc', 'abbcc', 'abbcc', '.bcc.']; bowl = ['abbbc', '.bbc.']; vase = ['ab', 'bc', 'ab', 'bc', 'bc', 'bc']
    for x, y, sh, c in ((19, 76, jug, 'fir'), (26, 75, jar, 'terra'), (33, 79, bowl, 'fir'), (33, 77, bowl, 'cream'), (40, 75, jar, 'leaf'), (47, 76, jug, 'navyp'), (54, 75, vase, 'wine'), (19, 85, jar, 'leaf'), (26, 86, jug, 'cream'), (33, 85, jar, 'fir'), (40, 89, bowl, 'terra'), (40, 87, bowl, 'leaf'), (47, 85, jar, 'terra'), (54, 85, vase, 'fir')): s.art(x, y, sh, {'a': (c, 0), 'b': (c, 2), 'c': (c, 4)})
    s.foot(2, 59, 92, 95, 'stone', 2)
    s.door(3, 73, 10, 21, 'fir', arch=0, frame='oak', step='stone', light=4, t=2)
    s.outline(); return s


def sp_books():
    """The bookshop.  When the slates went he had it roofed the way he'd always wanted: like something left face down so as not to lose the place.  There's a chair by the upstairs window and it's taken."""
    s = Board(3, 8, 269)
    s.wall(s.below(24, 32, 1.05, 6, 43, 127), 'sage', 'plaster', 2, right=4)
    # the roof is a book: boards outside, pages inside
    d = np.where(s.X < 24, 23 - s.X, s.X - 24); y = 24 + np.floor(1.05 * d); inn = d < 20; p = inn & (s.Y >= y) & (s.Y < y + 9); s.fill(p, 'cream', np.where((s.Y - y) % 2 == 0, 1, 3)); s.shade(p & (s.X >= 24), 1); s.fill(inn & (s.Y == y + 9), 'cream', 6); s.shade(inn & (s.Y > y + 9) & (s.Y < y + 13), 2)
    s.gable(24, 24, 22, 1.05, 21, 'slate', 'plank', 2, 4, 3, vm='slate', ch=20, tw=40, top=0, low=0, ridge=False)
    m = s.box(19, 0, 28, 26) & s.on; s.shade(m & (s.X < 24), -1); s.shade(m & (s.X == 18), 2); s.shade(s.on & ((s.X == 17) | (s.X == 30)) & (s.Y < 30) & (s.m == MI['slate']), 2)          # its spine
    for q in (6, 9, 17): s.fill(s.on & (s.m == MI['slate']) & (s.Y == q + np.floor(1.05 * d)) & (d < 6), 'gold', 2)
    e = s.on & (s.m == MI['slate']) & (d == 19) & (s.t < 6); s.fill(e, 'gold', np.where(s.X < 24, 2, 4))                                                                                 # gilt along the edge of the board
    # the chair by the window
    s.win(15, 48, 18, 17, 3, 2, 'white', lit=True, curtain='wine'); s.b(17, 58, 22, 63, 'wine', 3); s.b(19, 55, 21, 58, 'rose', 1); s.b(18, 53, 21, 54, 'wood', 4); s.b(22, 59, 26, 61, 'navyp', 2); s.hl(22, 26, 59, 'cloth', 0); s.b(28, 58, 31, 63, 'wood', 3)
    s.band(6, 43, 70, 'stone', 1)
    # books in the other window, all the way up
    s.win(10, 77, 11, 14, 1, 1, 'white', lit=True); s.win(27, 77, 11, 14, 1, 1, 'white', lit=True)
    for x0 in (12, 29):
        for j, y in enumerate((87, 84, 81)):
            for i, x in enumerate(range(x0, x0 + 7)): s.vl(x, y - (i * 3 + j) % 3 // 2, y + 2, ('red', 'fir', 'navyp', 'gold', 'wine', 'violet', 'cream')[(i * 2 + j * 3 + x0) % 7], 2 + (i % 2) * 2)
            s.hl(x0, x0 + 6, y + 3, 'wood', 4) if j else None
    # the shop front, bowed, the lamp over it, the step
    s.b(5, 97, 44, 99, 'navyp', 2); s.hl(5, 44, 97, 'navyp', 0); s.hl(5, 44, 99, 'navyp', 6); [s.dot('gold', 1, (x, 98)) for x in (10, 11, 13, 15, 16, 18, 20, 21, 23)]; s.sb(6, 100, 43, 101, 2)
    s.b(6, 101, 31, 121, 'navyp', 3); s.win(8, 102, 22, 16, 4, 3, 'white', lit=True, sill=None); s.hl(6, 31, 119, 'navyp', 1); s.hl(6, 31, 122, 'navyp', 6)
    for i, x in enumerate(range(10, 28)): s.vl(x, 113 - (i * 5 % 3), 116, ('red', 'fir', 'gold', 'wine', 'navyp', 'violet')[i // 2 % 6], 2 + i % 2 * 2) if (i + 1) % 6 else None
    s.foot(6, 43, 123, 127, 'stone', 2)
    s.door(35, 102, 10, 23, 'navyp', arch=0, frame='white', light=8, step='stone', t=2)
    # the box of ones nobody wants
    s.b(12, 118, 25, 126, 'wood', 3); s.hl(12, 25, 118, 'wood', 1); s.hl(12, 25, 126, 'wood', 7); s.vl(25, 118, 126, 'wood', 6); s.vl(12, 118, 126, 'wood', 5); [s.vl(x, 115 + (x % 3), 118, ('red', 'cream', 'fir', 'wine', 'gold')[x % 5], 2) for x in range(13, 25)]
    s.outline(); return s


def sp_masks():
    """The mask-maker's.  The big one over the door has a face on each side: that one laughs.  You see the other on the way out.  The roof curls because the first owner had seen a picture."""
    s = Board(4, 7, 271)
    s.wall(s.box(6, 44, 59, 111), 'white', 'plaster', 2, right=5)
    # a roof that turns up at the corners
    for x in range(0, 64):
        e = 46 - int(round(7 * max(0, (abs(x + .5 - 32) - 20) / 12.0) ** 2)); t0 = 12 + int(round(1.5 * max(0, abs(x + .5 - 32) - 18) ** 1.12)); col = (s.X == x) & (s.Y >= t0) & (s.Y <= e)
        s.rows(col, s.X, s.Y - 12, 'crimson', 3 if 10 <= x < 53 else 2 if x < 10 else 4, kind='pan', ch=5, tw=4, top=0, low=0); s.dot('crimson', 1, (x, e)); s.dot('gold', 2 if x < 32 else 3, (x, e + 1)); s.dot('gold', 5, (x, e + 2)); s.dot('oak', 7, (x, e + 3)) if 5 < x < 60 else None
        if 6 <= x < 60: s.sb(x, e + 3, x, e + 7, 2); s.sb(x, e + 8, x, e + 8, 1)
    s.b(13, 9, 50, 12, 'crimson', 1); s.hl(13, 50, 9, 'crimson', 0); s.hl(13, 50, 12, 'crimson', 5); s.hl(13, 50, 13, 'crimson', 5); [s.vl(x, 9, 12, 'crimson', 3) for x in range(18, 50, 6)]
    for x, w in ((13, 1), (50, -1)): s.dot('gold', 1, (x, 8), (x - w, 7), (x - w, 8), (x - w, 6)); s.dot('gold', 3, (x, 9), (x - w, 9))
    for x, w in ((0, 1), (63, -1)): s.dot('gold', 1, (x, 38), (x, 37)); s.dot('gold', 3, (x + w, 39))
    # paper lamps under the corners
    for x in (4, 58): s.vl(x + 1, 44, 47, 'dark', 4); m = s.disc(x + 1.5, 52, 3.4, 4); s.fill(m, 'red', 1); s.shade(m & (s.X > x + 1), 1); s.hl(x, x + 2, 48, 'gold', 2); s.hl(x, x + 2, 55, 'gold', 3); s.dot('lamp', 0, (x, 51), (x, 52))
    # the big one: half of it white, half of it gold
    s.sb(20, 58, 47, 80, 2); m = s.disc(32, 62, 12, 13) & (s.Y > 51); s.fill(m, 'cloth', 1); s.fill(m & (s.X >= 32), 'gold', 1); s.shade(m & (s.X > 39), 1); s.shade(m & (s.Y > 70), 1); s.fill(s.edge(m, 1, 0) | s.edge(m, 0, 1), 'gold', 4); s.fill(s.edge(m, -1, 0) & (s.X < 32), 'cloth', 4)
    for x in (23, 34): s.fill(s.poly((x, 60), (x + 3, 57), (x + 7, 58), (x + 7, 61), (x + 3, 62)), 'dark', 6); 
    s.fill(s.poly((25, 66), (39, 66), (36, 71), (32, 73), (28, 71)), 'dark', 6); s.hl(26, 38, 66, 'red', 2); s.vl(31, 60, 65, 'cloth', 3); s.vl(32, 60, 65, 'gold', 3); s.fill(s.disc(24.5, 65, 1.6), 'pink', 1); s.fill(s.disc(40, 65, 1.6), 'red', 1); s.hl(22, 41, 52, 'violet', 1); s.hl(20, 43, 53, 'violet', 3)
    s.ln(20, 58, 14, 74, 'violet', 1, 2); s.ln(44, 58, 50, 74, 'violet', 3, 2); s.dot('violet', 2, (13, 75), (12, 76), (51, 75), (52, 76)); s.dot('gold', 1, (31, 55), (32, 55), (31, 54), (32, 54))
    # the shop, purple
    s.b(6, 78, 59, 107, 'violet', 5); s.b(5, 76, 60, 79, 'violet', 3); s.hl(5, 60, 76, 'violet', 1); s.hl(5, 60, 79, 'violet', 6)
    s.win(8, 84, 37, 20, 5, 1, 'violet', lit=True, sill=None); s.awning(6, 47, 80, 6, 'violet', 'cloth', 4)
    glad = ['.aaaaa.', 'aeeaeea', 'aaaaaaa', 'aeaaaea', 'aaeeeaa', '.aaaaa.']; low = ['.aaaaa.', 'aaaaaaa', 'aeeaeea', 'aabaaaa', 'aaeeeaa', '.eaaae.']; fox = ['a.....a', 'aa...aa', 'aaaaaaa', 'aeaaaea', '.bbabb.', '..bab..', '...e...']
    for x, y, f, c in ((10, 89, glad, 'cloth'), (19, 88, fox, 'red'), (28, 89, low, 'navyp'), (36, 89, glad, 'gold'), (14, 97, low, 'pink'), (23, 97, glad, 'leaf'), (32, 96, fox, 'cloth')): s.art(x, y, f, {'a': (c, 1), 'b': (c, 3) if c != 'cloth' else ('red', 1), 'e': ('dark', 6)})
    s.foot(6, 59, 107, 111, 'stone', 2)
    s.door(51, 84, 10, 24, 'violet', arch=0, frame='gold', light=5, step='stone', t=4)
    s.outline(); return s


def sp_inn():
    """The Moon and Mudbray.  It has a bed for anyone and a stall for anything.  They've built on whenever there was money, so no two chimneys match and no two floors are quite the same height; mind
    your head in number four."""
    s = Board(6, 8, 277)
    # the long side, a step back, with its gallery
    s.wall(s.box(50, 48, 91, 121), 'cream', 'plaster', 2, right=5)
    s.front(s.poly((44, 48), (44, 20), (88, 20), (95, 48)), 20, 'orange', 3, kind='shake', ch=5, tw=7, top=2, low=1); s.ridge(46, 88, 17, 'orange', 1, 3, 7); s.ln(94, 47, 88, 20, 'orange', 5); s.eave(50, 95, 48, 'orange', 3, 4, wx0=54, wx1=91)
    s.stack(76, 2, 11, 24, 'brick', 'stone', pots=3); s.stack(58, 6, 8, 18, 'moor', 'stone', pots=1)
    s.dormer(70, 24, 13, 11, 'orange', 'shake', wall='cream', frame='oak', lit=True)
    for x in (54, 88): s.post(x, 52, 120, 'oak', 3, 3)
    for x, l in ((59, True), (75, False)): s.win(x, 56, 10, 14, 2, 3, 'oak', lit=l, sill=None, curtain='red' if l else None)
    s.sb(54, 52, 91, 56, 1); s.b(52, 77, 93, 80, 'oak', 2); s.hl(52, 93, 77, 'oak', 1); s.hl(52, 93, 80, 'oak', 6); s.rail(52, 93, 68, 10, 'oak', 4, 2)
    for x in (52, 72, 92): s.post(x, 50, 78, 'oak', 2, 2)
    # under it, the yard: a lit window, a table, whatever's staying the night
    s.wall(s.box(54, 81, 91, 121), 'moor', 'rubble', 3, right=5, seed=2); s.sb(54, 81, 91, 86, 2); s.win(60, 92, 13, 12, 3, 2, 'oak', lit=True); s.b(78, 94, 89, 121, 'dark', 6); s.b(77, 92, 90, 93, 'oak', 2); s.wall(s.box(78, 108, 89, 121), 'wood', 'plank', 3, right=0); s.hl(78, 89, 108, 'wood', 1)
    s.art(79, 98, ['b....b.', 'bb..bb.', '.bmmb..', '.mbbbb.', 'mmbeebb', 'mbbbbbb', 'mmbcccc', '.mbceec', '..bcccc', '.bbbb..'], {'b': ('umber', 2), 'm': ('umber', 5), 'e': ('dark', 6), 'c': ('cream', 2)})
    for x in (52, 91): s.post(x, 81, 121, 'oak', 2, 2)
    s.foot(54, 91, 117, 121, 'moor', 2); s.barrel(56, 111); s.barrel(65, 112)
    # the old house, standing forward
    s.wall(s.below(28, 34, 1.0, 5, 52, 88), 'cream', 'plaster', 1, right=5, seed=3)
    s.gable(28, 28, 34, 1.0, 28, 'orange', 'shake', 1, 4, 3, vm='oak', ch=5, tw=7, top=1, low=1)
    s.stack(9, 12, 10, 26, 'brick', 'stone', pots=2)
    s.b(27, 37, 29, 56, 'oak', 3); s.vl(29, 37, 56, 'oak', 5); s.beam(11, 45, 54, 'oak', 3, 3); s.brace(17, 53, 25, 43, 'oak', 3); s.brace(39, 53, 31, 43, 'oak', 4)
    for x in (5, 20, 35, 50): s.post(x, 58, 88, 'oak', 3, 3)
    s.beam(5, 52, 74, 'oak', 2, 3); s.win(9, 59, 10, 13, 2, 2, 'oak', lit=True, curtain='red'); s.win(24, 59, 10, 13, 2, 2, 'oak', lit=True, curtain='red'); s.win(39, 59, 10, 13, 2, 2, 'oak', lit=False)
    for a, b in ((9, 18), (24, 33), (39, 48)): s.brace(a, 86, a + 4, 77, 'oak', 3); s.brace(b, 86, b - 4, 77, 'oak', 4)
    s.wall(s.box(8, 90, 49, 127), 'moor', 'rubble', 2, right=5); s.jetty(3, 54, 87, 'oak', 8, 4, 4); s.sb(53, 60, 57, 121, 1)
    s.win(11, 100, 16, 14, 4, 2, 'oak', lit=True); s.b(10, 97, 27, 98, 'oak', 2); s.hl(10, 27, 97, 'oak', 1); s.foot(8, 49, 122, 127, 'moor', 2)
    s.door(33, 99, 14, 26, 'wood', arch=6, frame='stone', step='stone', t=3); s.b(37, 103, 43, 106, 'lamp', 1); s.vl(40, 103, 106, 'wood', 5); s.hl(34, 45, 112, 'iron', 3); s.hl(34, 45, 119, 'iron', 3); s.lampion(29, 101)
    # the moon
    s.b(50, 93, 60, 94, 'iron', 3); s.vl(52, 95, 96, 'iron', 4); s.vl(60, 95, 96, 'iron', 4); s.b(50, 97, 62, 109, 'navyp', 4); s.hl(50, 62, 97, 'gold', 2); s.hl(50, 62, 109, 'gold', 4); s.vl(50, 97, 109, 'gold', 2); s.vl(62, 97, 109, 'gold', 4); s.fill(s.disc(56, 103, 4.4) & ~s.disc(58, 102, 3.6), 'gold', 1); s.dot('cloth', 0, (59, 101), (58, 105)); s.sb(52, 110, 63, 111, 1)
    s.outline(); return s


def sp_tav():
    """The tavern with a ship on it.  When the old ship was broken up the landlord bought the back end of her and built a tavern on to it.  The upstairs bar is the captain's cabin.  It still creaks on a spring tide, half
    a mile inland."""
    s = Board(5, 7, 281)
    s.wall(s.box(10, 40, 70, 111), 'moor', 'rubble', 2, right=5)
    s.hip(7, 73, 34, 20, 15, 11, 'blue', 'slate', ch=4, tw=6, top=1, low=1); s.stack(54, 3, 10, 19, 'brick', 'stone', pots=2)
    # the stern: it widens as it goes up and it curves
    Y0, Y1 = 33, 76
    for y in range(Y0, Y1 + 1):
        u = (y - Y0) / (Y1 - Y0); w = 38.5 - 7.5 * u ** 1.5; row = (s.Y == y) & (abs(s.X + .5 - 40) <= w); z = (s.X + .5 - 40) / w; s.wall(row, 'wood', 'board', 3, right=0, left=0); s.shade(row & (z > .55), 1); s.shade(row & (z > .82), 1); s.shade(row & (z < -.5) & (z > -.9), -1)
    def across(y, h, mat, t, sag=2):
        for x in range(0, 80):
            u = (y - Y0) / (Y1 - Y0); w = 38.5 - 7.5 * max(0, u) ** 1.5 + 1
            if abs(x + .5 - 40) <= w: k = y + int(round(sag * (1 - ((x + .5 - 40) / w) ** 2))); s.vl(x, k, k + h - 1, mat, t + (1 if x > 58 else 0)); s.dot(mat, max(0, t - 2), (x, k)); s.dot(mat, 6, (x, k + h)); s.sb(x, k + h + 1, x, k + h + 1, 1)
    across(33, 3, 'gold', 2); across(42, 2, 'gold', 2); across(62, 2, 'gold', 2); across(74, 3, 'oak', 2)
    for i, x in enumerate((7, 18, 29, 42, 53, 64)):
        y = 46 + (0, 1, 2, 2, 1, 0)[i]; s.win(x, y, 9, 14, 2, 3, 'gold', lit=i not in (4,), sill=None, curtain='red' if i in (0, 5) else None); s.vl(x + 9, y + 1, y + 13, 'wood', 6)
    # what's left of the carving: a star, and a wave rolling away from it each side
    s.art(36, 67, ['...aa...', '...aa...', 'aaaaaaaa', '.aabbaa.', '..abba..', '.aa..aa.', '.a....a.'], {'a': ('gold', 0), 'b': ('gold', 2)})
    for x in (14, 24): s.art(x, 67, ['..aaa...', '.a...a..', '.a.a.a..', '.a.aa...', '..a.....', '...aaaaa'], {'a': ('gold', 1)}, x < 0)
    for x in (48, 58): s.art(x, 67, ['..aaa...', '.a...a..', '.a.a.a..', '.a.aa...', '..a.....', '...aaaaa'], {'a': ('gold', 2)}, True)
    for x in (3, 72): s.b(x, 24, x + 5, 32, 'gold', 3); s.b(x + 1, 25, x + 4, 31, 'lamp', 1); s.hl(x, x + 5, 24, 'gold', 1); s.hl(x + 1, x + 4, 23, 'gold', 2); s.vl(x + 5, 24, 32, 'gold', 5); s.vl(x + 2, 25, 31, 'gold', 3)
    s.sb(10, 79, 70, 84, 2); s.sb(10, 85, 70, 85, 1)
    # the ground floor
    s.win(38, 88, 26, 15, 6, 2, 'oak', lit=True); s.b(36, 85, 65, 87, 'oak', 3); s.hl(36, 65, 85, 'oak', 1); s.foot(10, 70, 106, 111, 'moor', 2)
    s.door(17, 86, 14, 24, 'wood', arch=6, frame='stone', step='stone', t=3); s.fill(s.disc(24, 94, 3.4), 'brass', 3); s.fill(s.disc(24, 94, 2.4), 'lamp', 1); s.vl(23, 92, 95, 'brass', 3); s.lampion(34, 88)
    # out front: a barrel for a table, two for standing by, a rope
    s.barrel(66, 99); s.barrel(56, 100, 'umber'); s.b(57, 97, 59, 99, 'gold', 1); s.hl(57, 59, 97, 'cloth', 0); s.dot('gold', 3, (60, 98)); s.fill(s.disc(12, 105, 5, 3.2) & ~s.disc(12, 105, 2, 1), 'cream', 3); s.fill(s.disc(12, 104, 4, 2) & ~s.disc(12, 104, 2, 1), 'cream', 2); s.fill(s.edge(s.disc(12, 105, 5, 3.2), 0, 1), 'cream', 5)
    s.outline(); return s


def sp_cafe():
    """The cafe.  He knocked the top floor off the right-hand side to get the sun in and it's been the best-looking mistake in the street.  Tables upstairs go to people he likes."""
    s = Board(5, 6, 283)
    # the left half, whole
    s.wall(s.box(5, 32, 42, 95), 'cream', 'plaster', 2, right=3)
    s.hip(1, 46, 32, 20, 14, 10, 'crimson', 'pan', ch=4, tw=4, top=1, low=1); s.eave(1, 46, 32, 'crimson', 3, 4, tails=6, wx0=5, wx1=42)
    s.stack(8, 2, 9, 14, 'brick', 'stone', pots=1)
    for x, l in ((10, True), (26, True)): s.win(x, 42, 10, 13, 2, 2, 'white', lit=l, curtain='red'); s.shutters(x, 42, 10, 13, 'red', sw=3); s.flowers(x - 1, 12, 56, 'red', 'pink', 'white')
    # the right half: a terrace, seen from above
    s.b(43, 34, 77, 50, 'wood', 2)
    for y in range(34, 51, 3): s.hl(43, 77, y, 'wood', 4)
    s.sb(43, 34, 47, 50, 2); s.vl(43, 30, 50, 'cream', 5)
    for x in (47, 76): s.vl(x, 14, 44, 'iron', 3); s.vl(x + 1, 14, 44, 'iron', 5)
    for x in range(47, 77):
        y = 15 + int(round(5 * np.sin(np.pi * (x - 47) / 29))); s.dot('dark', 4, (x, y))
        if (x - 47) % 4 == 2: s.dot('lamp', 0, (x, y + 1)); s.dot('gold', 1, (x, y + 2))
    # two parasols from on top, a table each
    for cx, cy, c in ((56, 32, 'red'), (70, 36, 'navyp')):
        s.sb(cx - 4, cy + 7, cx + 7, cy + 10, 2); s.vl(cx, cy + 4, cy + 11, 'wood', 4); m = s.disc(cx + .5, cy, 7.4, 5.4); a = np.arctan2((s.Y + .5 - cy) * 1.35, s.X - cx); k = np.floor((a + np.pi) / (np.pi / 4)).astype(int); s.fill(m & (k % 2 == 0), c, 2); s.fill(m & (k % 2 == 1), 'cloth', 1); s.shade(m & (s.X > cx + 2), 1); s.shade(m & (s.X + s.Y > cx + cy + 5), 1); s.dot(c, 0, (cx, cy)); s.fill(s.edge(m, 0, 1), c, 5)
        s.b(cx - 3, cy + 8, cx + 3, cy + 9, 'cloth', 1); s.hl(cx - 3, cx + 3, cy + 10, 'cloth', 4)
    s.wall(s.box(42, 53, 74, 95), 'cream', 'plaster', 2, right=5, seed=2); s.b(41, 49, 78, 53, 'cream', 1); s.hl(41, 78, 49, 'cream', 0); s.hl(41, 78, 53, 'cream', 5); s.b(73, 49, 78, 53, 'cream', 3); s.sb(42, 54, 74, 56, 2); s.rail(44, 77, 43, 7, 'iron', 3, 3)
    for x in (45, 54, 63, 71): s.dot('leaf', 2, (x, 47), (x + 1, 46), (x + 2, 47), (x + 3, 48)); s.dot('leaf', 4, (x + 1, 48), (x, 49), (x + 2, 49)); s.dot(('pink', 'red', 'cloth', 'gold')[x % 4], 1, (x + 1, 47), (x + 3, 47), (x, 50))
    # the front: red and white the whole way along
    s.band(5, 42, 61, 'red', 2)
    s.win(37, 70, 34, 18, 6, 2, 'red', lit=True, sill='stone', curtain=None); s.hl(39, 68, 71, 'lamp', 3)
    for x in (42, 53, 63): s.b(x, 78, x + 3, 86, 'umber', 5); s.b(x, 75, x + 3, 77, 'rose', 2)                    # who's in
    s.awning(34, 75, 62, 7, 'red', 'cloth', 4); s.b(7, 63, 14, 86, 'red', 5); s.win(7, 68, 8, 18, 1, 3, 'red', lit=True)
    s.foot(5, 74, 91, 95, 'stone', 2)
    s.door(18, 69, 12, 24, 'red', arch=5, frame='cream', step='stone', t=2); s.b(21, 74, 26, 82, 'lamp', 1); s.vl(24, 74, 82, 'red', 4); s.hl(21, 26, 78, 'red', 4)
    # tables on the pavement
    for x in (43, 60): s.b(x, 85, x + 9, 86, 'cloth', 1); s.hl(x, x + 9, 87, 'cloth', 4); s.b(x + 4, 88, x + 5, 93, 'iron', 4); s.hl(x + 2, x + 7, 94, 'iron', 5); s.b(x - 4, 86, x - 1, 87, 'red', 2); s.vl(x - 4, 81, 93, 'red', 3); s.vl(x - 1, 88, 93, 'red', 5); s.b(x + 11, 86, x + 14, 87, 'red', 3); s.vl(x + 14, 81, 93, 'red', 4); s.vl(x + 11, 88, 93, 'red', 5); s.dot('cloth', 0, (x + 2, 84)); s.dot('umber', 4, (x + 7, 84))
    s.outline(); return s


def sp_salt():
    """The salt merchant's.  It comes in at the top and goes out at the bottom and in between it's nobody's business.  Boards last for ever here; nails don't.  The heap's never been the same size
    twice."""
    s = Board(4, 6, 293)
    s.wall(s.below(24, 18, 1.05, 2, 44, 95), 'white', 'board', 2, right=0)
    s.gable(24, 24, 18, 1.05, 17, 'blue', 'slate', 1, 4, 3, vm='white', left=24, right=24, ch=4, tw=6, top=1, low=1)
    # the lean-to on the right, for the bin
    s.b(44, 62, 60, 92, 'dark', 6); s.front(s.poly((44, 60), (44, 44), (57, 44), (63, 60)), 44, 'blue', 3, kind='slate', ch=4, tw=6, top=1, low=1); s.hl(44, 57, 43, 'blue', 0); s.eave(44, 63, 60, 'blue', 3, 3, wx0=44, wx1=60); s.post(59, 62, 92, 'white', 3, 3); s.sb(41, 40, 44, 92, 1)
    # rust from the nails
    for x, y, h in ((8, 58, 6), (15, 66, 8), (33, 56, 9), (40, 72, 6), (27, 60, 5)): s.vl(x, y, y + h, 'rust', 1); s.dot('rust', 4, (x, y))
    # the loft: a hatch, and the chute out of it over the roof
    s.b(18, 34, 29, 50, 'dark', 6); s.wall(s.box(13, 34, 17, 50), 'navyp', 'plank', 2, right=0); s.b(17, 32, 30, 33, 'white', 1); s.hl(17, 30, 51, 'white', 1); s.hl(17, 30, 52, 'white', 5); s.b(23, 23, 25, 27, 'oak', 2); s.vl(25, 23, 27, 'oak', 5); s.vl(24, 28, 40, 'gold', 4); s.b(22, 41, 27, 47, 'cloth', 1); s.vl(27, 41, 47, 'cloth', 4); s.hl(22, 27, 47, 'cloth', 5); s.hl(23, 25, 40, 'cloth', 3)
    s.sb(31, 53, 60, 60, 1); m = s.poly((27, 44), (30, 42), (55, 62), (55, 70), (50, 70)); s.fill(m, 'wood', 2); s.fill(s.edge(m, 0, -1), 'wood', 0); s.fill(s.edge(m, 0, 1) | s.edge(m, -1, 0), 'wood', 5); s.ln(31, 45, 54, 64, 'cloth', 0, 2); s.b(50, 70, 55, 71, 'wood', 6)
    # the heap
    m = s.poly((44, 92), (47, 82), (51, 74), (54, 73), (58, 80), (61, 92)); s.fill(m, 'cloth', 1); s.shade(m & (s.X > 53) & (s.Y > 76), 1); s.shade(m & (s.X > 57), 1); s.shade(m & (hsh(s.X, s.Y, 9) < .12), 1); s.shade(m & (hsh(s.X, s.Y, 11) < .10), -1); s.b(43, 86, 62, 94, 'wood', 3); s.hl(43, 62, 86, 'wood', 1); s.hl(43, 62, 90, 'wood', 5); s.hl(43, 62, 94, 'wood', 7); [s.vl(x, 87, 93, 'wood', 5) for x in (43, 52, 62)]; s.dot('cloth', 1, (45, 86), (48, 86), (54, 86), (58, 86))
    s.ln(56, 72, 59, 84, 'wood', 4); s.b(58, 82, 61, 85, 'iron', 2)
    # the shop part
    s.win(18, 62, 11, 11, 2, 2, 'navyp', lit=True, sill='white'); s.b(17, 78, 40, 79, 'navyp', 2); s.hl(17, 40, 78, 'navyp', 0); s.hl(17, 40, 80, 'navyp', 6); s.win(18, 81, 21, 9, 4, 1, 'navyp', lit=True, sill=None); s.foot(2, 42, 91, 95, 'stone', 2)
    for x, y in ((17, 86), (25, 87), (33, 86)): m = s.disc(x + 3.5, y + 4.5, 4, 5); s.fill(m, 'cream', 1); s.shade(m & (s.X > x + 4), 1); s.shade(m & (s.X > x + 6), 2); s.b(x + 2, y - 1, x + 5, y, 'cloth', 0); s.hl(x + 2, x + 5, y + 1, 'wood', 4); s.fill(s.edge(m, 0, 1), 'cream', 6)
    s.door(3, 70, 10, 24, 'navyp', arch=0, frame='white', light=5, step='stone', t=3)
    s.outline(); return s


def sp_chand():
    """The ship's chandler.  Rope, tar, lamps, paint, biscuit, anchors.  The top floor's a sail loft with no posts in it, which is why the roof looks like that, and the lady on the corner is off a boat
    he couldn't save."""
    s = Board(6, 7, 307)
    s.wall(s.box(6, 46, 88, 84), 'cream', 'plaster', 2, right=5)
    F = s.poly((0, 48), (0, 34), (8, 14), (86, 14), (95, 34), (95, 48)); s.front(F, 14, 'umber', 3, kind='shake', ch=5, tw=7, top=2, low=1); s.fill(s.poly((0, 34), (8, 14), (11, 14), (4, 34)), 'umber', 1); s.fill(s.poly((95, 34), (86, 14), (83, 14), (91, 34)), 'umber', 5); s.ridge(8, 86, 11, 'umber', 1, 3, 7); s.eave(0, 95, 48, 'umber', 3, 4, tails=7, wx0=6, wx1=88)
    s.stack(72, 1, 10, 20, 'brick', 'stone', pots=1)
    # the loft doors, right up into the roof, and a sail over the beam to dry
    s.shade(s.poly((60, 26), (66, 32), (66, 48), (60, 48)), 2); s.wall(s.below(44, 12, .8, 28, 59, 84), 'cream', 'plaster', 1, right=3, seed=3); s.gable(44, 21, 12, .8, 11, 'umber', 'shake', 1, 4, 3, vm='oak', ch=4, tw=6, top=0, low=0)
    s.b(33, 28, 54, 56, 'dark', 6); s.b(35, 40, 52, 56, 'lamp', 4); s.b(38, 30, 49, 38, 'dark', 5); s.wall(s.box(28, 28, 32, 56), 'oak', 'plank', 2, right=0); s.wall(s.box(55, 28, 59, 56), 'oak', 'plank', 3, right=0); s.b(42, 14, 45, 24, 'oak', 2); s.vl(45, 14, 24, 'oak', 5)
    m = s.poly((36, 26), (54, 27), (58, 74), (47, 71), (31, 77)); s.sb(33, 60, 61, 80, 1); s.fill(m, 'cloth', 1); s.fill(m & ((s.X + s.Y // 6) % 7 == 0), 'cloth', 3); s.shade(m & (s.X > 50), 1); s.fill(s.edge(m, 1, 0) | s.edge(m, 0, 1), 'cloth', 4); s.fill(s.poly((40, 36), (50, 37), (49, 47), (41, 46)), 'red', 1); s.shade(s.poly((46, 36), (50, 37), (49, 47), (46, 47)), 1); s.b(33, 25, 57, 27, 'wood', 2); s.hl(33, 57, 25, 'wood', 0); s.hl(33, 57, 27, 'wood', 5)
    for x in (6, 24, 62, 86): s.post(x, 52, 84, 'oak', 3, 3)
    s.beam(6, 28, 68, 'oak', 2, 3); s.beam(60, 88, 68, 'oak', 2, 3); s.win(11, 54, 11, 13, 2, 2, 'oak', lit=False); s.win(67, 54, 16, 13, 3, 2, 'oak', lit=True); s.brace(10, 82, 15, 71, 'oak', 3); s.brace(23, 82, 18, 71, 'oak', 4); s.brace(66, 82, 71, 71, 'oak', 3); s.brace(85, 82, 80, 71, 'oak', 4)
    s.wall(s.box(8, 84, 86, 111), 'moor', 'rubble', 2, right=5); s.jetty(4, 90, 82, 'oak', 9, 4, 4)
    # the lady off the boat
    s.art(3, 68, ['..gg..', '.gggg.', '.ggff.', 'gggff.', 'gg.ff.', 'g.nnnn', '..nncn', '.nnnnn', '.nnnn.', '.nnnn.', '..nnn.', '..nnb.', '..bbb.', '...bb.'], {'g': ('gold', 1), 'f': ('rose', 0), 'n': ('navyp', 2), 'c': ('cloth', 0), 'b': ('gold', 3)})
    # the shop: a long window full of brass
    s.b(36, 91, 82, 108, 'umber', 4); s.win(38, 92, 43, 14, 7, 1, 'oak', lit=True, sill=None); s.b(35, 88, 83, 91, 'umber', 2); s.hl(35, 83, 88, 'umber', 0); s.hl(35, 83, 91, 'umber', 6)
    for x, k in ((41, 0), (47, 1), (53, 2), (60, 0), (66, 3), (73, 1)):
        if k == 0: s.b(x, 97, x + 3, 104, 'brass', 2); s.b(x + 1, 99, x + 2, 102, 'lamp', 0); s.hl(x, x + 3, 97, 'brass', 0); s.dot('brass', 3, (x + 1, 95), (x + 2, 95), (x + 1, 96))
        elif k == 1: s.fill(s.disc(x + 2.5, 101, 3) & ~s.disc(x + 2.5, 101, 1.4), 'cream', 3)
        elif k == 2: s.fill(s.disc(x + 2.5, 100.5, 3.2), 'brass', 2); s.fill(s.disc(x + 2.5, 100.5, 2), 'cloth', 0); s.dot('red', 2, (x + 2, 100), (x + 3, 99))
        else: s.b(x, 101, x + 4, 104, 'red', 2); s.b(x, 98, x + 4, 100, 'navyp', 2); s.hl(x, x + 4, 101, 'red', 0)
    s.foot(8, 86, 107, 111, 'moor', 2)
    s.door(18, 88, 13, 22, 'wood', arch=0, frame='oak', light=5, step='stone', t=3)
    # the anchor, floats on a line, rope
    s.vl(88, 88, 107, 'iron', 2); s.vl(89, 88, 107, 'iron', 4); s.hl(85, 92, 91, 'iron', 3); s.ln(82, 101, 86, 107, 'iron', 3, 2); s.ln(94, 101, 90, 107, 'iron', 4, 2); s.b(85, 107, 92, 108, 'iron', 4); s.fill(s.disc(89, 86, 2.4) & ~s.disc(89, 86, 1.1), 'iron', 2)
    s.ln(62, 86, 88, 88, 'cream', 4)
    for x, c in ((64, 'red'), (70, 'gold'), (76, 'cloth'), (82, 'leaf')): s.fill(s.disc(x + 1.5, 85.5, 2.4), c, 1); s.dot(c, 4, (x + 2, 87), (x + 3, 86))
    for y, r_ in ((108, 4.6), (106, 4.2), (104, 3.8)): s.fill(s.disc(12.5, y, r_, 2.2), 'cream', 3); s.fill(s.edge(s.disc(12.5, y, r_, 2.2), 0, 1), 'cream', 5)
    s.fill(s.disc(12.5, 103.6, 1.6, .9), 'dark', 5)
    s.outline(); return s


def sp_cost():
    """The costumier's.  Everyone in the Festival has stood on that balcony being pinned.  The top hat's the chimney; it was a joke, and then it drew better than the old one."""
    s = Board(4, 8, 311)
    w = s.box(6, 46, 57, 127); s.wall(w, 'lilac', 'plaster', 2, right=0)
    s.shade(w & ((s.X - 6) // 5 % 2 == 0), 1); s.shade(w & (s.X > 52), 1); s.shade(w & (s.X < 8), -1)
    s.hip(1, 62, 44, 26, 18, 12, 'crimson', 'scale', ch=4, tw=6, top=1, low=1)
    # scallops along the eave, like the edge of a curtain
    s.hl(1, 62, 44, 'gold', 1); s.hl(1, 62, 45, 'gold', 4)
    for x in range(2, 62): d = (x - 2) % 6; h = (1, 3, 4, 4, 3, 1)[d]; s.vl(x, 46, 45 + h, 'red', 2 if d < 3 else 3); s.dot('gold', 2, (x, 46 + h)); s.sb(x, 47 + h, x, 49 + h, 2) if 5 < x < 58 else None
    # the hat
    s.shade(s.poly((26, 14), (33, 21), (33, 30), (14, 30), (10, 25)), 2); s.b(11, 6, 24, 23, 'dark', 3); s.vl(11, 6, 23, 'dark', 1); s.vl(12, 7, 23, 'dark', 2); s.b(21, 6, 24, 23, 'dark', 5); s.b(11, 18, 24, 20, 'red', 2); s.b(21, 18, 24, 20, 'red', 4); m = s.disc(18, 6, 7, 3); s.fill(m, 'dark', 1); s.fill(s.disc(18, 6, 5, 1.8), 'dark', 6); m = s.disc(18, 24, 11, 3); s.fill(m & (s.Y > 23), 'dark', 2); s.fill(m & (s.Y > 24) & (s.X > 19), 'dark', 4); s.fill(s.edge(m, 0, 1), 'dark', 6); s.dot('cloth', 1, (30, 4), (33, 2)) if 0 else None
    s.dormer(42, 20, 13, 11, 'crimson', 'scale', wall='cream', lit=True)
    # the fitting room: a curtain each side and somebody half made
    s.b(14, 56, 49, 87, 'gold', 3); s.b(15, 57, 48, 87, 'lamp', 2); s.b(15, 57, 48, 60, 'lamp', 4)
    for a, b, way in ((15, 23, 1), (40, 48, -1)):
        for x in range(a, b + 1):
            k = (x - a) if way > 0 else (b - x); h = 87 - max(0, k - 3) * 4 if k > 3 else 87; s.vl(x, 57, h, 'red', (1, 2, 3, 4)[k % 4]); s.dot('gold', 1, (x, h))
    s.b(15, 57, 48, 60, 'red', 2); [s.dot('gold', 1, (x, 61)) for x in range(15, 49)]; [s.vl(x, 57, 60, 'red', 4) for x in range(17, 49, 4)]
    s.vl(31, 81, 86, 'wood', 4); s.vl(32, 81, 86, 'wood', 5); s.fill(s.poly((28, 68), (36, 68), (34, 74), (41, 83), (23, 83), (30, 74)), 'navyp', 2); s.shade(s.poly((33, 68), (36, 68), (34, 74), (41, 83), (33, 83)), 2); s.b(30, 63, 33, 67, 'cream', 1); s.vl(33, 63, 67, 'cream', 4); s.dot('gold', 1, (29, 70), (31, 72), (28, 79), (34, 80), (37, 82), (25, 82), (32, 77)); s.b(29, 66, 34, 67, 'cloth', 0)
    # the balcony with a feather boa on it
    s.sb(12, 92, 53, 96, 2); s.b(10, 88, 53, 91, 'cream', 1); s.hl(10, 53, 88, 'cream', 0); s.hl(10, 53, 91, 'cream', 5); s.b(49, 88, 53, 91, 'cream', 3); s.rail(10, 53, 80, 9, 'gold', 4, 2)
    for x in range(11, 53): y = 81 + int(round(2.4 * abs(np.sin((x - 11) * np.pi / 14)))); s.b(x, y, x, y + 2, 'pink', 1 + (x * 7 + y) % 3); s.dot('pink', 0, (x, y - (x % 2)))
    for x in (16, 45): s.b(x, 92, x + 2, 95, 'cream', 3); s.hl(x, x + 2, 95, 'cream', 6)
    # the shop
    s.b(6, 97, 57, 123, 'wine', 4); s.b(5, 96, 58, 99, 'wine', 2); s.hl(5, 58, 96, 'wine', 0); s.hl(5, 58, 99, 'gold', 3); s.win(9, 104, 36, 18, 5, 1, 'wine', lit=True, sill=None); s.awning(7, 47, 100, 6, 'pink', 'cloth', 4)
    for x, c, k in ((12, 'red', 0), (19, 'gold', 1), (26, 'fir', 0), (33, 'navyp', 1), (39, 'violet', 0)):
        if k: s.b(x + 1, 111, x + 4, 113, c, 2); s.hl(x, x + 5, 114, c, 1); s.dot('cloth', 0, (x + 5, 110), (x + 6, 109)); s.b(x + 2, 115, x + 3, 120, 'wood', 4)
        else: s.b(x + 1, 109, x + 3, 112, 'cream', 1); s.fill(s.poly((x, 113), (x + 5, 113), (x + 6, 121), (x - 1, 121)), c, 2); s.vl(x + 4, 113, 120, c, 4)
    s.foot(6, 57, 123, 127, 'stone', 2)
    s.door(51, 102, 10, 23, 'wine', arch=0, frame='gold', light=7, step='stone', t=2) if 0 else s.door(50, 102, 11, 23, 'wine', arch=0, frame='gold', light=7, step='stone', t=2)
    s.outline(); return s


ALL = dict(sp_fish=sp_fish, sp_bake=sp_bake, sp_cloth=sp_cloth, sp_pots=sp_pots, sp_books=sp_books, sp_masks=sp_masks, sp_inn=sp_inn, sp_tav=sp_tav, sp_cafe=sp_cafe, sp_salt=sp_salt, sp_chand=sp_chand,
           sp_cost=sp_cost)
