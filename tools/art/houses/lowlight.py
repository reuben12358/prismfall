"""lowlight.py - the houses under Lumen, where the light is second-hand (Claude 2026-12-28).  One at a time, by hand.  Brick gone black, roofs tarred so often they've gone soft, and everything that won't go
indoors kept on top.  They're seen from above like all the others: you look down on the tar, over the parapet, and then at the front."""
from brush import *


def tarred(s, x0, x1, y0, y1, wall='ox', t=3, cap='ash', ct=1, face=6, teeth=6, wx=None):
    """a flat roof with a wall round it: y0 its back edge, y1 its front one, then `face` rows of the front of the parapet and the shadow under that"""
    m = s.box(x0, y0, x1, y1); s.fill(m, 'tar', 3); v = hsh(s.X // 8, s.Y // 5, s.seed); s.shade(m & (v < .2), 1); s.shade(m & (v > .84), -1); s.shade(m & (hsh(s.X, s.Y, s.seed + 1) < .05), 1); [s.shade(m & (s.X == x), 1) for x in range(x0 + 11, x1, 13)]
    s.b(x0, y0, x1, y0 + 1, cap, ct + 1); s.hl(x0, x1, y0 + 2, 'tar', 5); s.b(x0, y0, x0 + 2, y1, cap, ct); s.vl(x0 + 3, y0 + 2, y1, 'tar', 5); s.vl(x0 + 4, y0 + 2, y1, 'tar', 4); s.b(x1 - 2, y0, x1, y1, cap, ct + 2); s.vl(x1 - 2, y0 + 2, y1, cap, ct + 1)
    s.b(x0 - 1, y1 - 1, x1 + 1, y1 + 1, cap, ct); s.hl(x0 - 1, x1 + 1, y1 - 1, cap, max(0, ct - 1)); s.hl(x0 - 1, x1 + 1, y1 + 1, cap, ct + 3); a, b = wx or (x0 + 2, x1 - 2); s.wall(s.box(a, y1 + 2, b, y1 + 1 + face), wall, 'brick', t, right=4)
    if teeth: [(s.b(x, y1 + 2, x + 1, y1 + face, cap, ct + 1), s.dot(cap, 6, (x, y1 + face), (x + 1, y1 + face))) for x in range(a + 2, b - 2, teeth)]
    s.b(a, y1 + 1 + face, b, y1 + 1 + face, cap, ct + 2); s.sb(a, y1 + 2, b, y1 + 3, 1); s.sb(a, y1 + 2 + face, b, y1 + 4 + face, 1)


def sash(s, x, y, w=9, h=12, lit=True, head='ash', who=None, blind=0, curtain=None, dead=False):
    """a window with a stone over it and a sill under it, in a dark frame"""
    s.win(x, y, w, h, 2, 2, 'oak', lit=lit, sill=head, lintel=head, blind=blind, curtain=curtain, dead=dead); s.shade(s.box(x - 1, y - 2, x + w, y - 1) | s.box(x - 1, y + h, x + w, y + h + 1), 1)
    if who: s.b(x + 2 + who % 2, y + h - 5, x + 4 + who % 2, y + h - 2, 'dark', 4); s.dot('dark', 4, (x + 3 + who % 2, y + h - 7), (x + 3 + who % 2, y + h - 6), (x + 2 + who % 2, y + h - 6))


def escape(s, x0, x1, ys, foot=None, mat='iron'):
    """an iron stair on the front: a landing at each y, a flight from each down to the next, and the shadow of the lot on the bricks"""
    for i, y in enumerate(ys):
        s.sb(x0 + 1, y + 3, x1 + 2, y + 5, 2)
        if i + 1 < len(ys):
            a, b = (x0 + 3, x1 - 3) if i % 2 == 0 else (x1 - 3, x0 + 3); s.ln(a + 2, y + 4, b + 2, ys[i + 1] + 2, 'dark', 5); s.ln(a, y + 2, b, ys[i + 1], mat, 3, 2); s.ln(a, y - 2, b, ys[i + 1] - 4, mat, 2)
        [s.vl(x, y - 6, y, mat, 4) for x in range(x0, x1 + 1, 3)]; s.hl(x0, x1, y - 6, mat, 2); s.hl(x0, x1, y - 3, mat, 4); s.b(x0 - 1, y, x1 + 1, y + 1, mat, 3); s.hl(x0 - 1, x1 + 1, y, mat, 1); s.hl(x0 - 1, x1 + 1, y + 2, 'dark', 6)
    if foot: s.vl(x1 - 4, ys[-1] + 2, foot, mat, 3); s.vl(x1 - 1, ys[-1] + 2, foot, mat, 4); [s.hl(x1 - 4, x1 - 1, y, mat, 3) for y in range(ys[-1] + 4, foot, 3)]


def washing(s, x0, x1, y, cols, sag=2, seed=1):
    """a line of it: cols is what's on it, from left to right: (colour, width, length)"""
    x = x0 + 2
    for i in range(x0, x1 + 1): s.dot('cloth', 4, (i, y + int(round(sag * np.sin(np.pi * (i - x0) / (x1 - x0))))))
    for c, w, h in cols:
        k = y + 1 + int(round(sag * np.sin(np.pi * (x + w / 2 - x0) / (x1 - x0)))); s.sb(x + 1, k + 1, x + w, k + h, 1); s.b(x, k, x + w - 1, k + h - 1, c, 2); s.vl(x, k, k + h - 1, c, 1); s.vl(x + w - 1, k, k + h - 1, c, 4); s.hl(x, x + w - 1, k + h - 1, c, 4); x += w + 2


def cowl(s, x, y0, y1, way=1, hat=True):
    """a stove pipe that comes up through the tar and turns its back on the wind"""
    s.shade(s.poly((x + 3, y1 - 5), (x + 9, y1 - 1), (x + 9, y1 + 2), (x, y1 + 1)), 1); s.b(x, y0, x + 2, y1, 'iron', 3); s.vl(x, y0, y1, 'iron', 1); s.vl(x + 2, y0, y1, 'iron', 5)
    if hat: s.b(min(x, x + way * 3), y0, max(x + 2, x + 2 + way * 3), y0 + 2, 'iron', 2); s.hl(min(x, x + way * 3), max(x + 2, x + 2 + way * 3), y0, 'iron', 1); s.vl(x + 2 + way * 3 if way > 0 else x - 3, y0, y0 + 2, 'dark', 6)


def lb_l5a(there=True):
    """The noodle shop, and three floors of people who can't sleep for it.  She opens when the tram stops and shuts when the pot's empty.  The tin room hung on the front is where she keeps her husband's
    mother, who has the best view in the street and reports on it."""
    s = Board(5, 6, 601); s.wall(s.box(5, 28, 74, 95), 'ox', 'brick', 3, right=5)
    tarred(s, 3, 76, 9, 26, 'ox', 3)
    # on the tar: a skylight, the washing, the pipe off the big pot
    s.sb(46, 19, 60, 22, 1); s.b(44, 12, 58, 20, 'ash', 3); s.b(45, 13, 57, 18, 'ember', 2); s.hl(45, 57, 13, 'ember', 1); [s.vl(x, 13, 18, 'ash', 3) for x in (49, 53)]; s.hl(44, 58, 20, 'ash', 5)
    for x in (9, 39): s.vl(x, 3, 21, 'wood', 3); s.vl(x + 1, 3, 21, 'wood', 5); s.hl(x - 1, x + 2, 4, 'wood', 3)
    washing(s, 9, 40, 5, [('red', 5, 8), ('cloth', 7, 10), ('navyp', 4, 6), ('gold', 5, 9)])
    cowl(s, 65, 1, 21, 1); there and s.dot('cloth', 3, (72, 1), (73, 0), (74, 1), (75, 0))
    # the fire stair, on the left
    sash(s, 9, 38, 9, 11, lit=True, who=1); sash(s, 24, 38, 9, 11, lit=False); sash(s, 9, 57, 9, 11, lit=False, dead=False); sash(s, 24, 57, 9, 11, lit=True, curtain='red')
    sash(s, 37, 38, 8, 11, lit=True, blind=4); sash(s, 37, 57, 8, 11, lit=True); escape(s, 6, 33, (49, 69))
    # grandmother's room: tin, on two iron brackets, with its own bit of roof
    s.sb(72, 38, 74, 72, 1); s.sb(52, 66, 74, 70, 2); s.wall(s.box(50, 38, 71, 64), 'ash', 'plank', 2, right=3); s.rows(s.poly((47, 39), (51, 33), (70, 33), (74, 39)), s.X, s.Y - 33, 'tar', 2, kind='seam', ch=6, tw=4, top=0, low=0); s.hl(47, 73, 39, 'ash', 1); s.hl(47, 73, 40, 'dark', 6)
    s.win(53, 44, 16, 13, 4, 2, 'oak', lit=True, sill=None, curtain='violet'); there and (s.b(63, 50, 66, 55, 'dark', 4), s.b(64, 48, 65, 49, 'cloth', 2)); s.b(52, 58, 69, 59, 'ash', 1); s.hl(50, 71, 64, 'ash', 5); s.ln(52, 70, 57, 65, 'iron', 4, 2); s.ln(69, 70, 64, 65, 'iron', 4, 2); s.pot(52, 49, 'red') if 0 else None
    # the shop: a hatch on to the street on one side, stools and steam on the other
    s.b(4, 72, 75, 75, 'wine', 3); s.hl(4, 75, 72, 'wine', 1); s.hl(4, 75, 75, 'wine', 6); s.b(5, 76, 74, 95, 'low', 5); s.sb(5, 76, 74, 77, 1)
    s.b(8, 78, 29, 88, 'ember', 2); s.b(8, 78, 29, 79, 'ember', 4); there and (s.b(16, 80, 20, 82, 'rose', 1), s.b(15, 78, 21, 79, 'cloth', 0), s.b(15, 83, 21, 88, 'cloth', 1)); s.b(23, 84, 28, 88, 'iron', 2); s.hl(22, 29, 84, 'iron', 0); there and s.dot('cloth', 1, (24, 81), (26, 80), (25, 79), (27, 82), (24, 83)); s.b(6, 89, 31, 91, 'wood', 2); s.hl(6, 31, 89, 'wood', 1); s.hl(6, 31, 91, 'wood', 6); s.b(7, 92, 30, 95, 'wine', 4)
    for x in (9, 13): s.b(x, 87, x + 2, 88, 'cloth', 0); s.hl(x, x + 2, 86, 'gold', 1)
    s.door(34, 78, 12, 17, 'wood', arch=0, frame='ash', light=6, step='ash', t=4); s.b(33, 77, 47, 81, 'navyp', 2); [s.vl(x, 78, 82, 'navyp', 5) for x in (37, 42)]; s.dot('cloth', 1, (35, 79), (40, 79), (44, 79))
    s.win(50, 78, 23, 12, 4, 1, 'oak', lit=True, sill='ash'); [(s.b(x, 85, x + 3, 89, 'dark', 4), s.b(x + 1, 83, x + 2, 84, 'dark', 4)) for x in (54, 61, 67)]; s.foot(48, 74, 92, 95, 'ash', 3)
    for x in (6, 31, 48, 60, 72): m = s.disc(x + 1.5, 78.5, 2.6, 3); s.fill(m, 'red', 1); s.shade(m & (s.X > x + 1), 1); s.dot('gold', 1, (x + 1, 76), (x + 1, 81)); s.dot('lamp', 0, (x, 78))
    s.outline(); return s


def lb_l6b():
    """The Moon.  Beds by the hour, by the week or for good.  The lift hasn't gone since the war, so the cheap rooms are at the top and the people in them have beautiful legs.  Whoever's in number nine
    leaves the light on for somebody."""
    s = Board(6, 7, 607); s.wall(s.box(6, 40, 89, 111), 'low', 'brick', 4, right=6); s.quoins(6, 48, 84, -1, 'ash', 2)
    # a steep black roof with a flat top, one of its windows gone and a sheet of tin over the hole
    s.mansard(2, 93, 40, 23, 9, 'tar', dp=9, kind='slate', wx=(6, 89), gutter='ash', rib='ash', lit=1, face=3, dim=5)
    s.dormer(22, 24, 13, 11, 'tar', wall='low', frame='oak', lit=True, back=5); s.dormer(68, 24, 13, 11, 'tar', wall='low', frame='oak', lit=True, back=5); s.b(39, 26, 52, 37, 'rust', 2); [s.vl(x, 26, 37, 'rust', 4) for x in range(41, 52, 3)]; s.hl(39, 52, 26, 'rust', 1); s.hl(39, 52, 37, 'rust', 6); s.ln(38, 30, 53, 33, 'wood', 2, 2)
    # the tank
    s.shade(s.poly((62, 14), (70, 19), (70, 23), (40, 23)), 1)
    for x in (43, 50, 58): s.vl(x, 12, 21, 'iron', 3); s.vl(x + 1, 12, 21, 'iron', 5)
    s.ln(44, 20, 58, 13, 'iron', 4); s.drum(51, 10, 4, 13, 'wood', 'plank', 3, bend=2); [s.drum(51, 10.4, y, y, 'iron', 'plaster', 2, bend=2) for y in (7, 11)]; m = s.disc(51, 4, 10.6, 3); s.fill(m, 'wood', 2); s.shade(m & (s.X > 54), 2); s.fill(s.disc(51, 2.6, 5, 1.8), 'wood', 1); s.b(61, 8, 62, 34, 'iron', 4)
    cowl(s, 14, 5, 20, -1); s.stack(80, 6, 8, 18, 'ox', 'ash', pots=2, fall=3)
    # rooms, not two the same
    for x, y, k in ((12, 50, dict(lit=True, who=1)), (28, 50, dict(lit=False)), (44, 50, dict(lit=True, blind=5)), (60, 50, dict(lit=False, dead=True)), (12, 71, dict(lit=False, curtain='violet')), (28, 71, dict(lit=True, curtain='red')), (44, 71, dict(lit=True)), (60, 71, dict(lit=True, who=2))): sash(s, x, y, 9, 12, **k)
    s.ln(60, 52, 68, 60, 'wood', 3, 2); s.ln(60, 60, 68, 53, 'wood', 2, 2); s.band(6, 78, 66, 'ash', 3)
    escape(s, 25, 55, (63, 84)); washing(s, 26, 54, 88, [('cloth', 6, 4)]) if 0 else None
    # the sign, down the corner, with bulbs round it and one of them out
    s.sb(86, 48, 90, 90, 1); s.b(74, 45, 90, 86, 'navyp', 5); s.b(75, 46, 89, 85, 'navyp', 4); s.fill(s.disc(82, 55, 6), 'gold', 0); s.fill(s.disc(85, 53.4, 5), 'navyp', 4)
    for x, y in ((78, 66), (85, 69), (80, 74), (86, 79), (77, 80)): s.dot('gold', 0, (x, y)); s.dot('gold', 2, (x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))
    for y in range(46, 86, 4): s.dot('lamp', 0, (74, y)); s.dot('lamp', 0 if y != 62 else 6, (90, y))
    for x in range(78, 88, 4): s.dot('lamp', 0, (x, 45), (x, 86))
    s.b(70, 50, 73, 51, 'iron', 3); s.b(70, 80, 73, 81, 'iron', 3)
    # the desk, behind a lot of glass; the lodgers' bench
    s.b(4, 89, 91, 92, 'ash', 3); s.hl(4, 91, 89, 'ash', 1); s.hl(4, 91, 92, 'ash', 6); s.sb(6, 93, 89, 94, 1); s.awning(43, 68, 90, 5, 'navyp', 'cloth', 5)
    s.win(10, 95, 28, 12, 5, 1, 'oak', lit=True, sill='ash'); s.b(15, 101, 20, 106, 'dark', 4); s.b(16, 98, 19, 100, 'dark', 4); s.b(27, 97, 34, 101, 'wood', 3); [s.dot('brass', 0, (x, y)) for x in (28, 30, 32, 34) for y in (98, 100)]
    s.door(49, 95, 13, 16, 'navyp', arch=0, frame='ash', light=7, step='ash', t=3); sash(s, 72, 95, 11, 11, lit=True, curtain='red'); s.foot(6, 47, 107, 111, 'ash', 3); s.foot(66, 89, 107, 111, 'ash', 3)
    s.outline(); return s


def lb_l5b():
    """The tailor's.  Every floor's a table and every table's a family.  The cloth comes in at the top because the stairs are full of it.  They cut the Council's robes here; the Council thinks they come
    from abroad."""
    s = Board(5, 7, 613); P = bend((16, 9), (30, 30), (36, 44)); s.wall(s.below(40, 26, P, 7, 72, 111), 'low', 'brick', 3, right=5)
    s.gable(40, 38, 26, P, 22, 'tar', 'shake', 2, 4, 3, vm='oak', ch=4, tw=6, top=1, low=1)
    m = s.poly((50, 22), (62, 30), (64, 42), (52, 33)); s.fill(m & (s.m == MI['tar']), 'rust', 3); s.shade(m & (s.m == MI['rust']) & (s.X % 3 == 0), 1); s.stack(12, 14, 9, 22, 'ox', 'ash', pots=2, on=1); s.vl(62, 8, 26, 'iron', 3); s.hl(58, 66, 9, 'iron', 3); s.hl(59, 65, 12, 'iron', 4); s.dot('iron', 2, (58, 8), (66, 8))
    # the beam, the loft doors, a bolt of red on its way in
    s.b(38, 24, 41, 33, 'oak', 2); s.vl(41, 24, 33, 'oak', 5); s.b(32, 38, 48, 55, 'dark', 6); s.b(34, 45, 46, 55, 'ember', 3); s.wall(s.box(28, 38, 31, 55), 'fir', 'plank', 3, right=0); s.wall(s.box(49, 38, 52, 55), 'fir', 'plank', 4, right=0); s.b(30, 56, 50, 57, 'ash', 1); s.hl(30, 50, 58, 'ash', 5); s.sb(31, 59, 51, 60, 1)
    [s.dot('gold', 2 if y % 3 else 5, (40, y)) for y in range(34, 45)]; s.sb(38, 47, 48, 52, 1); s.b(34, 45, 46, 50, 'red', 2); s.hl(34, 46, 45, 'red', 1); s.hl(34, 46, 50, 'red', 5); s.b(45, 45, 46, 50, 'red', 4); s.dot('gold', 1, (39, 44), (41, 44)); s.fill(s.poly((36, 50), (41, 50), (42, 56), (37, 58)), 'red', 2); s.vl(38, 51, 56, 'red', 4)
    # two floors of long windows, a machine in every one
    for y in (64, 84 - 1):
        for x, w in ((11, 17), (32, 17), (53, 15)):
            s.win(x, y, w, 12, 3, 1, 'oak', lit=not (x == 53 and y > 70), sill='ash', lintel='ash')
            if not (x == 53 and y > 70): s.b(x + 4, y + 7, x + 10, y + 8, 'dark', 5); s.b(x + 9, y + 4, x + 10, y + 7, 'dark', 5); s.hl(x + 5, x + 10, y + 4, 'dark', 5); s.dot('dark', 5, (x + 5, y + 5)); s.hl(x + 2, x + 13, y + 10, ('violet', 'navyp', 'red', 'gold', 'cloth')[(x + y) % 5], 2)
    s.band(7, 72, 80, 'ash', 3); s.vl(69, 46, 104, 'iron', 3); s.vl(70, 46, 104, 'iron', 5)
    s.wall(s.box(7, 98, 72, 111), 'low', 'brick', 4, right=5, seed=2); s.b(5, 98, 74, 99, 'ash', 2); s.hl(5, 74, 100, 'ash', 6)
    s.door(33, 100, 13, 11, 'fir', arch=0, frame='ash', light=3, step='ash', t=3) if 0 else None
    s.sb(29, 101, 51, 102, 1); s.door(33, 95, 13, 16, 'fir', arch=0, frame='ash', light=6, step='ash', t=3); s.win(10, 102, 17, 8, 3, 1, 'oak', lit=True, sill=None); s.b(16, 104, 19, 109, 'cloth', 1); s.b(15, 105, 20, 107, 'cloth', 2); s.b(52, 101, 66, 110, 'wood', 4); s.hl(52, 66, 101, 'wood', 2); [s.b(x, 98 - x % 3, x + 2, 101, c, 2) for x, c in ((53, 'red'), (57, 'violet'), (60, 'gold'), (64, 'navyp'))]
    s.outline(); return s


def lb_l6a():
    """The pawnbroker's.  The right half came down in the fire and went up again in whatever brick there was, one floor less, so the pigeons moved into the difference.  He'll take anything.  There's a
    wedding dress in the window, and a leg."""
    s = Board(6, 6, 617); s.wall(s.box(5, 30, 50, 95), 'ox', 'brick', 3, right=0); s.wall(s.box(50, 46, 91, 95), 'low', 'brick', 3, right=5, seed=4)
    tarred(s, 49, 93, 27, 44, 'low', 3, wx=(50, 91)); tarred(s, 3, 52, 8, 26, 'ox', 3, wx=(5, 50), teeth=5); s.sb(53, 30, 58, 44, 1); s.b(51, 26, 52, 46, 'ox', 5)
    # the loft: wire in front, straw, eight tenants; a stair of crates up to it
    s.sb(82, 28, 87, 42, 2); s.b(60, 20, 81, 40, 'wood', 3); [s.vl(x, 20, 40, 'wood', 4) for x in range(63, 81, 4)]; s.vl(60, 20, 40, 'wood', 1); s.b(79, 20, 81, 40, 'wood', 5); s.rows(s.poly((57, 21), (61, 13), (80, 13), (85, 21)), s.X, s.Y - 13, 'rust', 2, kind='seam', ch=8, tw=3, top=0, low=0); s.hl(57, 84, 21, 'rust', 1); s.hl(57, 84, 22, 'dark', 6)
    s.b(62, 24, 78, 36, 'dark', 6); [s.hl(62, 78, y, 'wood', 2) for y in (29, 36)]
    for x, y, c, w in ((63, 25, 'cloth', 1), (69, 25, 'slate', -1), (74, 25, 'cloth', -1), (65, 32, 'slate', 1), (72, 32, 'moor', 1)): s.bird(x, y - 1, c, w)
    s.bird(83, 8, 'cloth', -1); s.bird(88, 36, 'slate', -1); s.b(86, 41, 89, 42, 'gold', 3)
    # on the other roof: a deckchair, a door out, the aerial
    s.sb(20, 12, 24, 24, 1); s.b(8, 4, 20, 21, 'ox', 2); s.vl(8, 4, 21, 'ox', 1); s.b(18, 4, 20, 21, 'ox', 4); s.b(6, 2, 22, 5, 'tar', 2); s.hl(6, 22, 2, 'tar', 1); s.hl(6, 22, 5, 'tar', 6); s.b(11, 9, 16, 21, 'fir', 3); s.vl(16, 9, 21, 'fir', 5); s.dot('brass', 1, (15, 15))
    s.ln(28, 21, 36, 13, 'wood', 1, 2); s.ln(28, 14, 37, 21, 'wood', 3); s.fill(s.poly((30, 18), (36, 12), (39, 14), (33, 21)), 'red', 2); s.fill(s.poly((32, 17), (36, 13), (37, 14), (33, 18)), 'cloth', 1); s.vl(45, 1, 20, 'iron', 3); [s.hl(45 - w, 45 + w, y, 'iron', 3) for w, y in ((4, 2), (3, 5), (4, 8))]
    # the old half: four rooms and the stair.  the new half: two
    for x, y, k in ((9, 40, dict(lit=True)), (23, 40, dict(lit=False)), (37, 40, dict(lit=True, curtain='gold')), (9, 58, dict(lit=False, curtain='cloth')), (23, 58, dict(lit=True, who=1)), (37, 58, dict(lit=True, blind=4))): sash(s, x, y, 9, 11, **k)
    escape(s, 20, 47, (51, 69)); sash(s, 58, 56, 11, 13, lit=True, who=2); sash(s, 76, 56, 11, 13, lit=True, curtain='red'); s.vl(52, 48, 90, 'iron', 3); s.vl(53, 48, 90, 'iron', 5)
    for x, y in ((66, 72), (70, 74), (84, 73)): s.dot('low', 1, (x, y), (x + 1, y), (x + 2, y))
    # the shop
    s.b(3, 73, 93, 77, 'fir', 4); s.hl(3, 93, 73, 'fir', 2); s.hl(3, 93, 77, 'fir', 6); s.b(5, 78, 91, 92, 'fir', 5); s.sb(5, 78, 91, 79, 1)
    s.win(8, 79, 36, 13, 6, 1, 'oak', lit=True, sill=None); s.win(68, 79, 21, 13, 3, 1, 'oak', lit=True, sill=None)
    s.fill(s.poly((14, 82), (16, 82), (19, 91), (11, 91)), 'cloth', 0); s.b(14, 80, 16, 81, 'cloth', 1); s.b(23, 85, 28, 91, 'brass', 2); s.fill(s.disc(25.5, 84, 3.4), 'brass', 1); s.fill(s.disc(25.5, 84, 2), 'cloth', 0); s.b(32, 81, 34, 88, 'rose', 1); s.b(32, 89, 36, 91, 'dark', 5); s.b(39, 86, 42, 91, 'wood', 3); s.ln(41, 80, 40, 86, 'wood', 2)
    s.fill(s.disc(74, 88, 3.4), 'gold', 2); s.b(76, 82, 86, 84, 'wood', 3); s.fill(s.poly((77, 85), (82, 85), (84, 91), (75, 91)), 'violet', 3); s.b(84, 86, 87, 91, 'iron', 2)
    s.door(49, 79, 13, 16, 'wood', arch=0, frame='ash', light=6, step='ash', t=4)
    s.vl(56, 66, 69, 'iron', 3) if 0 else None; s.hl(46, 66, 70, 'iron', 2); s.vl(56, 70, 71, 'iron', 3)
    for x, y in ((51, 74), (59, 74), (55, 79)): s.sb(x + 1, y + 1, x + 4, y + 4, 1); m = s.disc(x + 1.5, y, 2.8); s.fill(m, 'brass', 1); s.shade(m & (s.X + s.Y > x + y + 1), 2); s.dot('brass', 0, (x, y - 1))
    s.foot(5, 47, 92, 95, 'ash', 3); s.foot(65, 91, 92, 95, 'ash', 3)
    s.outline(); return s


def lb_l3a():
    """The key-cutter's.  Seven locks on his own door, and he's never been robbed, and he'll tell you it's the locks.  He's got a copy of everybody's.  Nobody's ever asked him why the top window is the
    one with the bars."""
    s = Board(3, 6, 631); s.wall(s.box(6, 38, 41, 95), 'ox', 'brick', 3, right=5); s.quoins(6, 48, 88, -1, 'ash', 3)
    s.mansard(1, 46, 39, 17, 9, 'tar', dp=9, wx=(6, 41), gutter='ash', rib='ash', lit=1, face=3, dim=5, curve=1.3); s.stack(5, 5, 9, 20, 'low', 'ash', pots=2, fall=4)
    s.dormer(26, 20, 15, 14, 'tar', wall='low', frame='oak', lit=True, back=8); [s.vl(x, 30, 38, 'iron', 2) for x in (22, 25, 28, 30)]; s.hl(21, 31, 34, 'iron', 3); s.vl(41, 4, 16, 'iron', 3); s.hl(37, 45, 5, 'iron', 3); s.hl(38, 44, 8, 'iron', 4)
    sash(s, 10, 48, 9, 12, lit=True, curtain='gold'); sash(s, 28, 48, 9, 12, lit=False); s.b(9, 60, 20, 63, 'wood', 3); s.hl(9, 20, 60, 'wood', 1); s.ivy(s.box(9, 58, 20, 61), 3, .8); s.band(6, 41, 66, 'ash', 3)
    for x, y in ((24, 47), (22, 56), (36, 64)): s.dot('low', 1, (x, y), (x + 1, y), (x + 2, y + 1))
    # the key, as long as a man
    s.b(33, 68, 44, 69, 'iron', 3); s.sb(38, 73, 43, 92, 1); m = s.disc(38.5, 75, 4.2) & ~s.disc(38.5, 75, 2); s.fill(m, 'brass', 1); s.shade(m & (s.X + s.Y > 115), 2); s.b(38, 79, 39, 91, 'brass', 1); s.vl(39, 79, 91, 'brass', 3); s.b(40, 86, 42, 87, 'brass', 2); s.b(40, 89, 43, 90, 'brass', 2); s.vl(38, 70, 71, 'iron', 4)
    # seven locks
    s.door(17, 74, 13, 21, 'wood', arch=0, frame='ash', light=4, step='ash', knob=0, t=4); [s.dot('brass', 0 if k % 2 else 1, (x, y)) or s.dot('brass', 4, (x, y + 1)) for k, (x, y) in enumerate(((27, 81), (26, 83), (27, 85), (27, 87), (26, 89), (27, 91), (20, 86)))]
    s.b(7, 77, 14, 89, 'oak', 5); s.b(8, 78, 13, 87, 'lamp', 2); [s.vl(x, 79, 81 + x % 3, 'brass', 4) for x in (9, 11, 13)]; s.hl(8, 13, 84, 'oak', 5); [s.vl(x, 85, 86, 'brass', 4) for x in (8, 10, 12)]; s.hl(6, 15, 90, 'ash', 2)
    s.foot(6, 41, 91, 95, 'ash', 3); s.b(16, 93, 31, 94, 'ash', 1); s.hl(16, 31, 95, 'ash', 5)
    s.outline(); return s


def lb_l4a():
    """The midwife's.  The white lamp's never out.  Half the Lowlight started here and comes back at New Year with something in a tin.  The balcony is for the washing, and at any one time it's all the
    same size."""
    s = Board(4, 6, 641)
    s.wall(s.box(5, 42, 30, 95), 'low', 'brick', 4, right=0, seed=2); s.front(s.poly((0, 43), (4, 22), (32, 22), (32, 43)), 22, 'tar', 3, kind='slate', ch=4, tw=6, top=1, low=1); s.ridge(4, 31, 19, 'tar', 1, 3, 7); s.ln(0, 42, 4, 22, 'tar', 1); s.eave(0, 30, 43, 'ash', 3, 4, wx0=5, wx1=30); s.stack(8, 9, 9, 19, 'ox', 'ash', pots=2)
    # the gable end stands forward
    s.wall(s.below(43, 22, 1.05, 26, 58, 95), 'low', 'brick', 3, right=5); s.sb(22, 46, 25, 92, 1); s.gable(43, 20, 22, 1.05, 19, 'tar', 'slate', 2, 5, 3, vm='ash', ch=4, tw=6, top=1, low=1); s.bird(41, 0, 'cloth', 1)
    s.fill(s.disc(43, 38, 5), 'ash', 2); s.fill(s.disc(43, 38, 3.6), 'lamp', 1); s.vl(42, 34, 41, 'oak', 3); s.hl(39, 46, 37, 'oak', 3)
    s.win(33, 49, 19, 14, 3, 2, 'oak', lit=True, sill='ash', lintel='ash', curtain='pink'); s.b(41, 58, 44, 61, 'dark', 4); s.b(42, 55, 43, 57, 'dark', 4); s.band(26, 58, 70, 'ash', 3)
    # the balcony
    sash(s, 9, 50, 14, 15, lit=True); s.sb(3, 72, 26, 75, 2); s.b(2, 69, 25, 71, 'wood', 3); s.hl(2, 25, 69, 'wood', 1); s.hl(2, 25, 71, 'wood', 6); s.rail(2, 25, 61, 9, 'wood', 3, 3); s.vl(2, 48, 70, 'wood', 3); s.vl(25, 48, 70, 'wood', 4)
    washing(s, 2, 25, 49, [('cloth', 3, 5), ('cloth', 3, 5), ('pink', 3, 5), ('cloth', 3, 5)], sag=1)
    # the street: the lamp, the step, the pram
    s.door(33, 75, 13, 20, 'wine', arch=0, frame='ash', light=6, step='ash', t=2); s.b(31, 72, 48, 73, 'ash', 1); s.hl(31, 48, 74, 'dark', 5)
    s.b(50, 76, 51, 77, 'iron', 3); m = s.disc(53.5, 80, 3); s.sb(51, 78, 58, 88, 0); s.fill(m, 'cloth', 0); s.dot('lamp', 0, (52, 79), (53, 78)); s.b(52, 76, 54, 77, 'iron', 3)
    m = s.poly((9, 81), (21, 81), (19, 88), (11, 88)); s.fill(m, 'navyp', 2); s.shade(m & (s.X > 17), 1); m = s.disc(18, 81, 5.4) & (s.Y < 81) & (s.X > 15); s.fill(m, 'navyp', 1); s.ln(9, 81, 6, 77, 'iron', 2)
    for x in (11, 19): s.fill(s.disc(x + .5, 90.5, 2.6), 'dark', 4); s.dot('iron', 0, (x, 90))
    s.foot(5, 25, 92, 95, 'ash', 3); s.foot(48, 58, 91, 95, 'ash', 3); s.outline(); return s


def lb_l5c():
    """The wireless-mender's.  He can get Skyreach on a wet night and somebody very far away on a dry one.  Every wire in the street goes through his front wall, and when he blows a fuse they all get
    up and come round."""
    s = Board(5, 6, 643); s.wall(s.box(5, 30, 74, 95), 'low', 'brick', 3, right=5); tarred(s, 3, 76, 12, 27, 'low', 3, teeth=8)
    # the masts
    s.b(33, 14, 46, 24, 'ash', 3); s.hl(33, 46, 14, 'ash', 1); s.b(33, 22, 46, 24, 'ash', 5); [s.dot('volt', 1 if x % 2 else 3, (x, 18)) for x in range(35, 45, 2)]; s.sb(47, 16, 50, 24, 1)
    for x, y, w in ((12, 1, 5), (24, 4, 3), (55, 0, 6), (68, 3, 4)):
        s.vl(x, y, 23, 'iron', 2); s.vl(x + 1, y + 2, 23, 'iron', 5)
        for k in range(3): s.hl(x - w + k, x + w - k, y + 1 + 3 * k, 'iron', 2 + (k > 0))
    m = s.disc(62, 14, 5, 6); s.fill(m, 'ash', 1); s.shade(m & (s.X + s.Y > 77), 2); s.fill(s.disc(61, 13, 2.6, 3.4), 'ash', 3); s.ln(61, 13, 65, 9, 'iron', 2); s.vl(62, 20, 23, 'iron', 3)
    for (a, b, c, d) in ((12, 3, 24, 6), (24, 6, 40, 14), (55, 3, 68, 6), (46, 15, 55, 5)): s.ln(a, b, c, d, 'dark', 4)
    # his windows: blue at the top, where he sits up; and the wires, coming down
    sash(s, 10, 40, 10, 12, lit=False); s.b(12, 42, 17, 50, 'volt', 2); s.b(12, 42, 17, 43, 'volt', 4); s.b(13, 46, 16, 50, 'dark', 4); s.b(14, 44, 15, 45, 'dark', 4); s.vl(14, 42, 43, 'oak', 3)
    sash(s, 26, 40, 9, 12, lit=True); sash(s, 58, 40, 9, 12, lit=True, blind=4); sash(s, 10, 58, 10, 11, lit=True, curtain='gold'); sash(s, 26, 58, 9, 11, lit=False); sash(s, 58, 58, 9, 11, lit=True, who=1)
    s.sb(42, 32, 55, 74, 1); s.b(40, 47, 51, 60, 'iron', 3); s.hl(40, 51, 47, 'iron', 1); s.vl(51, 47, 60, 'iron', 5); s.hl(40, 51, 60, 'iron', 6); s.b(42, 50, 45, 53, 'gold', 1); s.dot('dark', 5, (43, 51), (44, 51), (43, 52)); s.dot('volt', 0, (48, 51)); s.dot('red', 1, (48, 54)); s.dot('leaf', 1, (48, 57))
    for k, (x, t) in enumerate(((41, 'dark'), (43, 'red'), (45, 'dark'), (47, 'gold'), (49, 'dark'))): s.vl(x, 29, 46, t, 3 if t != 'dark' else 5); s.ln(x, 61, 38 + k * 5, 74, t, 3 if t != 'dark' else 5)
    s.ln(51, 50, 74, 46, 'dark', 5); s.ln(40, 50, 5, 44, 'dark', 5); s.ln(51, 56, 74, 54, 'dark', 5)
    # the shop, lit by what's in it
    s.b(4, 74, 75, 77, 'navyp', 4); s.hl(4, 75, 74, 'navyp', 2); s.hl(4, 75, 77, 'navyp', 6); s.b(5, 78, 74, 95, 'navyp', 5); s.sb(5, 78, 74, 79, 1); [s.b(x, 75, x + 1, 76, 'volt', 0) for x in (9, 13, 18, 22, 27)]
    s.b(8, 79, 30, 91, 'dark', 5)
    for x, y, w, h in ((9, 80, 7, 6), (18, 80, 5, 5), (25, 80, 5, 7), (10, 87, 5, 4), (17, 86, 7, 5), (25, 88, 5, 3)): s.b(x, y, x + w - 1, y + h - 1, 'wood', 3); s.b(x + 1, y + 1, x + w - 3, y + h - 2, 'volt', 1 + (x + y) % 2); s.dot('volt', 0, (x + 1, y + 1)); s.dot('gold', 1, (x + w - 1, y + 1))
    s.win(51, 79, 21, 13, 3, 1, 'oak', lit=True, sill=None); [s.b(x, 86 - h, x + 3, 91, 'wood', 3) or s.b(x + 1, 87 - h, x + 2, 89 - h, 'volt', 0) for x, h in ((54, 2), (60, 5), (66, 1))]
    s.door(34, 79, 12, 16, 'wood', arch=0, frame='ash', light=6, step='ash', t=4); s.foot(5, 32, 92, 95, 'ash', 3); s.foot(49, 74, 92, 95, 'ash', 3); s.outline(); return s


def lb_l5d():
    """The baths.  The only place in the Lowlight that's warm right through, and the only building anybody ever painted.  The boiler came out of a ship.  Men till six, women till ten, and after that it's
    whoever's cold."""
    s = Board(5, 6, 647)
    # the boiler's own chimney, behind, and the back wall of the wash-house
    s.wall(s.box(5, 40, 74, 95), 'ox', 'brick', 3, right=5)
    # a tin roof like half a barrel, with vents along the top of it
    V = lambda d: 16 - np.sqrt(np.maximum(0, 1 - (d / 38.0) ** 2)) * 16; d = np.where(s.X < 40, 39 - s.X, s.X - 40); m = (d < 38) & (s.Y >= 12 + np.floor(V(d))) & (s.Y < 28 + np.floor(V(d) * .85)); s.rows(m, s.Y + 0 * s.X, np.minimum(d, 37), 'ash', np.where(s.X < 16, 2, np.where(s.X < 36, 1, np.where(s.X < 56, 2, 4))), kind='seam', ch=9, tw=6, top=0, low=0)
    e = (d < 38) & (s.Y >= 28 + np.floor(V(d) * .85)) & (s.Y < 31 + np.floor(V(d) * .85)); s.fill(e, 'ash', np.where(s.X < 40, 1, 3)); s.wall((d < 35) & (s.Y >= 31 + np.floor(V(d) * .85)) & (s.Y < 56), 'ox', 'brick', 3, right=5, seed=3); s.shade((d < 35) & (s.Y >= 31 + np.floor(V(d) * .85)) & (s.Y < 34 + np.floor(V(d) * .85)), 2)
    for x, y in ((16, 9), (30, 6), (44, 6)): s.sb(x + 6, y + 6, x + 10, y + 12, 1); s.b(x, y + 3, x + 6, y + 11, 'iron', 3); s.vl(x, y + 3, y + 11, 'iron', 1); s.vl(x + 6, y + 3, y + 11, 'iron', 5); s.b(x - 1, y, x + 7, y + 3, 'iron', 2); s.hl(x - 1, x + 7, y, 'iron', 1); s.hl(x - 1, x + 7, y + 3, 'dark', 6)
    s.shade(s.poly((72, 14), (77, 18), (77, 44), (62, 44)), 1); s.drum(64, 6.4, 4, 44, 'low', 'brick', 3, bend=2); [s.drum(64, 7, y, y + 1, 'iron', 'plaster', 2, bend=2) for y in (4, 16, 30)]; s.fill(s.disc(64, 4, 7, 2.4), 'ash', 2); s.fill(s.disc(64, 4, 4.8, 1.4), 'dark', 6); s.b(56, 42, 72, 46, 'low', 4); s.hl(56, 72, 42, 'low', 2)
    s.fill(s.disc(34, 46, 8), 'ash', 2); s.fill(s.disc(34, 46, 6.4), 'lamp', 2); s.shade(s.disc(34, 46, 6.4) & (s.Y < 43), 1); [s.vl(x, 40, 52, 'oak', 3) for x in (30, 34, 38)]; s.hl(27, 41, 46, 'oak', 3); s.dot('cloth', 0, (28, 52), (39, 51))
    # the part that was painted: green tiles, a frieze of waves, steamed-up windows
    t = s.box(4, 58, 75, 91); s.fill(t, 'teal', 3); s.shade(t & (hsh(s.X // 4, s.Y // 4, 3) < .22), 1); s.shade(t & (hsh(s.X // 4, s.Y // 4, 3) > .84), -1); s.shade(t & ((s.X % 4 == 3) | (s.Y % 4 == 3)), 1); s.shade(t & (s.X > 70), 1); s.fill(s.poly((58, 80), (66, 78), (70, 84), (62, 88)) & t, 'low', 4); s.b(3, 56, 76, 58, 'cloth', 2); s.hl(3, 76, 56, 'cloth', 0); s.hl(3, 76, 58, 'cloth', 5); s.sb(4, 59, 75, 60, 2)
    for x in range(5, 75): y = 64 + int(round(1.6 * np.sin(x * .8))); s.dot('cloth', 1, (x, y)); s.dot('navyp', 2, (x, y + 1), (x, y + 2))
    for x in (9, 20, 54, 65): s.win(x, 70, 8, 12, 1, 2, 'cloth', lit=True, sill='ash'); s.b(x + 2, 77, x + 5, 80, 'cloth', 1)
    # the way in: a curtain with a drop on it, and a stack of towels
    s.b(30, 66, 49, 94, 'cloth', 3); s.hl(30, 49, 66, 'cloth', 0); s.b(33, 70, 46, 94, 'dark', 6); s.b(34, 71, 45, 94, 'ember', 3); s.b(33, 70, 46, 84, 'navyp', 2); [s.vl(x, 72, 85, 'navyp', 4) for x in (36, 40, 43)]; s.fill(s.disc(40, 78, 2.6), 'cloth', 0); s.dot('cloth', 0, (39, 75), (40, 75), (39, 74)); s.b(33, 84, 46, 85, 'navyp', 5); s.b(41, 88, 45, 92, 'cloth', 1); s.hl(41, 45, 90, 'cloth', 4)
    s.lampion(26, 68); s.lampion(50, 68); s.foot(4, 28, 91, 95, 'ash', 3); s.foot(51, 75, 91, 95, 'ash', 3); s.b(29, 94, 50, 95, 'ash', 1); s.outline()
    for x, y, r_ in ((19, 4, 3), (34, 2, 2.4), (22, 1, 2)): s.fill(s.disc(x, y, r_ + 1, r_), 'cloth', 2)
    return s


def lb_l4b():
    """Beans.  She grows them on the roof, under lamps, in a hothouse made of windows from everywhere: a tram, a school, somebody's front room.  It's the only green on the Row, and it's coming down the
    front to see what's going on."""
    s = Board(4, 6, 653); s.wall(s.box(5, 34, 58, 95), 'ox', 'brick', 3, right=5); tarred(s, 3, 60, 16, 31, 'ox', 3, teeth=7)
    # the hothouse
    s.sb(52, 14, 56, 28, 1); s.b(12, 11, 50, 27, 'violet', 2); g = s.box(13, 12, 49, 26); s.fill(g, 'pink', 1); s.shade(g & (s.Y < 15), 1); v = hsh(s.X // 2, s.Y // 3, 4); s.fill(g & (v < .5) & (s.Y > 15), 'leaf', 3); s.fill(g & (v < .22) & (s.Y > 17), 'leaf', 1); s.fill(g & (v > .9) & (s.Y > 17), 'red', 1)
    m = s.poly((9, 12), (15, 2), (47, 2), (53, 12)); s.fill(m, 'violet', 1); s.shade(m & ((s.X * 2 + s.Y) % 23 < 5), -1); s.shade(m & (s.X > 44), 2); s.shade(m & (s.Y > 9), 1)
    for x, c in ((12, 'wood'), (20, 'cloth'), (27, 'fir'), (35, 'wood'), (43, 'cloth'), (50, 'wood')): s.vl(x, 12, 27, c, 2); s.ln(x, 12, 31 + int((x - 31) * .84), 2, c, 2)
    for a, b, y, c in ((12, 20, 19, 'wood'), (20, 27, 16, 'cloth'), (27, 35, 20, 'fir'), (35, 43, 18, 'wood'), (43, 50, 21, 'cloth')): s.hl(a, b, y, c, 2)
    s.hl(14, 48, 1, 'wood', 1); s.hl(9, 53, 12, 'wood', 1); s.hl(9, 53, 13, 'wood', 4); s.b(12, 27, 50, 28, 'wood', 4); s.b(54, 21, 58, 28, 'wood', 3); s.ivy(s.box(53, 19, 59, 23), 5, .8)
    # her windows, and the green coming down
    sash(s, 10, 44, 10, 12, lit=True, curtain='violet'); sash(s, 27, 44, 10, 12, lit=False); sash(s, 43, 44, 10, 12, lit=True, who=1); sash(s, 27, 62, 10, 11, lit=True); s.band(5, 58, 59, 'ash', 3)
    s.ivy(s.poly((37, 30), (60, 30), (59, 42), (55, 56), (50, 74), (46, 82), (46, 62), (41, 48), (38, 38)), 7, .66); s.ivy(s.poly((4, 30), (12, 30), (9, 40), (8, 52), (5, 50)), 8, .7); [s.dot('red', 1, q) for q in ((42, 36), (52, 40), (49, 52), (56, 34), (50, 66), (7, 38))]; [s.vl(x, y, y + 3, 'leaf', 0) for x, y in ((46, 44), (54, 47), (48, 60), (40, 33), (52, 32))]
    # the street: the butts that feed it, the pump, the door
    s.sb(5, 74, 58, 75, 1); s.door(33, 75, 13, 20, 'fir', arch=0, frame='ash', light=6, step='ash', t=3); s.barrel(7, 82, 'umber'); s.barrel(17, 84, 'wood'); s.b(9, 78, 10, 82, 'iron', 2); s.vl(8, 52, 80, 'iron', 3); s.vl(9, 52, 80, 'iron', 5); s.b(51, 85, 57, 92, 'terra', 3); s.hl(50, 58, 85, 'terra', 1); s.fill(s.disc(54, 81, 4.4), 'leaf', 2); s.dot('red', 1, (52, 80), (56, 82), (54, 78))
    s.foot(5, 58, 92, 95, 'ash', 3); s.b(31, 93, 48, 94, 'ash', 1); s.outline(); return s


def lb_l3b():
    """The cousins'.  Three doors, one on top of the other, and everybody's related.  The stairs were put on when they stopped being able to agree about the hall.  The bench on the roof is neutral
    ground."""
    s = Board(3, 6, 659); s.wall(s.box(6, 32, 41, 95), 'low', 'brick', 4, right=5); tarred(s, 4, 43, 14, 29, 'low', 4, teeth=5)
    # neutral ground: a bench, a string of lights, a brazier
    s.vl(8, 3, 25, 'wood', 3); s.vl(39, 5, 25, 'wood', 4)
    s.bench(12, 27, 20); s.b(12, 16, 27, 17, 'wood', 3); s.b(31, 19, 36, 25, 'iron', 4); s.b(31, 17, 36, 19, 'ember', 1); s.dot('ember', 0, (33, 15), (34, 16)); s.dot('red', 1, (32, 16), (35, 16))
    # who lives where
    s.door(9, 42, 9, 14, 'navyp', arch=0, frame='ash', light=4, step=None, t=3); sash(s, 27, 39, 9, 10, lit=True, curtain='red'); s.door(29, 62, 9, 14, 'gold', arch=0, frame='ash', light=4, step=None, t=3); sash(s, 10, 62, 9, 10, lit=True, who=2)
    # and how they get there
    def landing(x0, x1, y): s.sb(x0, y + 3, x1 + 2, y + 6, 2); s.b(x0, y, x1, y + 2, 'wood', 3); s.hl(x0, x1, y, 'wood', 1); s.hl(x0, x1, y + 2, 'wood', 6); [s.vl(x, y - 6, y - 1, 'wood', 3) for x in range(x0, x1 + 1, 3)]; s.hl(x0, x1, y - 6, 'wood', 1)
    def flight(xa, ya, xb, yb):
        n = (yb - ya) // 3
        for i in range(n): x = int(round(xa + (xb - xa) * i / (n - 1))); y = ya + 3 * i; s.sb(x - 1, y + 3, x + 7, y + 4, 1); s.b(x - 3, y, x + 4, y + 1, 'wood', 2); s.hl(x - 3, x + 4, y + 2, 'wood', 6)
        s.ln(xa - 3, ya - 5, xb - 3, yb - 6, 'wood', 1); s.vl(xb - 3, yb - 6, yb - 1, 'wood', 3)
    landing(3, 22, 56); flight(22, 57, 32, 77); landing(24, 44, 76); flight(12, 77, 12, 77) if 0 else None
    [s.vl(x, 78, 93, 'wood', 4) for x in (25, 43)]; [s.hl(37, 43, y, 'wood', 2) or s.hl(37, 43, y + 1, 'wood', 5) for y in range(79, 93, 3)]; s.vl(36, 78, 93, 'wood', 3)
    s.vl(4, 59, 93, 'wood', 4)
    s.sb(6, 76, 41, 78, 1); s.door(17, 79, 12, 16, 'wine', arch=0, frame='ash', light=5, step='ash', t=3); sash(s, 7, 80, 7, 8, lit=True)
    s.foot(6, 41, 92, 95, 'ash', 3); s.outline()
    for x in range(8, 40): y = 5 + int(round(4 * np.sin(np.pi * (x - 8) / 31))); s.dot('dark', 4, (x, y)); s.dot(('red', 'gold', 'volt', 'pink')[x // 5 % 4], 1, (x, y + 1), (x + 1, y + 1), (x, y + 2), (x + 1, y + 2)) if x % 5 == 2 else None
    return s


def lb_l6c(there=True):
    """The practice rooms.  Six of them, let by the hour, and the walls are no thicker than anywhere else.  The one with the trumpet has been asked to do it on the roof.  He's getting better.  They say on
    the Row that when he gets to the end of it without stopping, something will happen, and there's money on what."""
    s = Board(6, 7, 641); s.wall(s.box(5, 34, 90, 111), 'ox', 'brick', 2, right=6); s.quoins(90, 48, 88, 1, 'ash', 2)
    # the tar, and in the middle of the front a gable that goes up in steps
    tarred(s, 3, 92, 14, 31, 'ox', 3, face=5, teeth=0)
    s.shade(s.poly((66, 12), (74, 20), (74, 30), (66, 30)), 1)
    for x0, x1, y in ((30, 65, 27), (34, 61, 20), (38, 57, 13), (42, 53, 7)): s.wall(s.box(x0, y, x1, 40), 'ox', 'brick', 2, right=3); s.b(x0 - 1, y - 1, x1 + 1, y, 'ash', 1); s.hl(x0 - 1, x1 + 1, y - 1, 'ash', 0); s.hl(x0 - 1, x1 + 1, y + 1, 'ash', 5)
    s.vl(47, 0, 6, 'iron', 2); s.vl(48, 0, 6, 'iron', 4); s.fill(s.disc(48, 3, 2.2), 'brass', 1)
    m = s.disc(48, 22, 6.6); s.fill(m, 'ash', 1); s.shade(m & (s.X + s.Y > 72), 2); s.fill(s.disc(48, 22, 4.9), 'glow', 1); s.shade(s.disc(48, 22, 4.9) & (s.Y < 20), 1); s.vl(47, 18, 22, 'dark', 5); s.vl(48, 19, 22, 'dark', 5); s.ln(48, 22, 45, 24, 'dark', 5)
    # himself, on a box, and what he keeps the rain off with
    s.shade(s.poly((12, 27), (24, 25), (28, 29), (14, 30)), 1); s.b(12, 24, 19, 29, 'wood', 2); s.hl(12, 19, 24, 'wood', 0); s.hl(12, 19, 29, 'wood', 5); s.vl(16, 25, 28, 'wood', 4)
    if there:
        s.b(13, 14, 18, 21, 'wine', 2); s.vl(13, 14, 21, 'wine', 1); s.vl(18, 14, 21, 'wine', 4); s.b(13, 22, 14, 24, 'dark', 3); s.b(17, 22, 18, 24, 'dark', 4); s.b(13, 9, 17, 13, 'rose', 1); s.vl(13, 9, 13, 'rose', 2); s.b(12, 7, 17, 9, 'dark', 3); s.hl(12, 17, 7, 'dark', 1); s.dot('dark', 5, (16, 11)); s.b(17, 15, 21, 16, 'wine', 1)
        s.b(18, 12, 25, 13, 'brass', 1); s.hl(18, 25, 13, 'brass', 3); s.b(26, 10, 27, 15, 'brass', 0); s.vl(27, 10, 15, 'brass', 2); s.b(20, 14, 23, 15, 'brass', 3); s.dot('brass', 0, (20, 11), (22, 11))
    else: s.b(12, 22, 20, 23, 'brass', 2); s.hl(12, 20, 22, 'brass', 1); s.b(19, 20, 20, 24, 'brass', 1); s.vl(20, 20, 24, 'brass', 3); s.b(14, 24, 17, 24, 'brass', 4)
    s.vl(6, 3, 26, 'wood', 3); s.vl(7, 3, 26, 'wood', 5); m = s.poly((-1, 9), (3, 3), (8, 1), (15, 2), (21, 7), (21, 9)); s.fill(m, 'teal', 2); s.shade(m & (s.X > 13), 2); s.shade(m & ((s.X == 4) | (s.X == 11)), 1); s.fill(m & s.box(8, 3, 11, 6), 'cloth', 2)
    # the other end of the roof: a piano nobody could get down the stairs, with a sheet over it, and the cat
    s.shade(s.poly((87, 22), (90, 24), (90, 29), (74, 29)), 1); s.b(71, 16, 86, 27, 'cloth', 3); s.hl(71, 86, 16, 'cloth', 1); s.b(71, 20, 88, 22, 'cloth', 2); s.hl(71, 88, 20, 'cloth', 0); s.hl(71, 88, 23, 'cloth', 5); [s.vl(x, 24, 27, 'cloth', 5) for x in (74, 79, 83)]; s.b(72, 27, 74, 29, 'oak', 4); s.b(84, 27, 86, 29, 'oak', 5)
    s.b(76, 12, 82, 15, 'soot', 4); s.b(81, 9, 84, 13, 'soot', 4); s.dot('soot', 4, (81, 8), (84, 8), (75, 14), (74, 13), (74, 12)); s.dot('gold', 0, (82, 11)); s.dot('gold', 1, (84, 11)); s.hl(76, 81, 12, 'soot', 2)
    # the stair, all the way up the middle: you can see who's going home
    s.b(39, 42, 56, 87, 'ash', 2); s.vl(39, 42, 87, 'ash', 1); s.vl(56, 42, 87, 'ash', 4); s.b(41, 44, 54, 86, 'lamp', 1); s.b(41, 44, 54, 46, 'lamp', 3); s.shade(s.box(51, 44, 54, 86), 1)
    for k, y in enumerate((56, 70, 84)): a, b = (41, 54) if k % 2 else (54, 41); s.ln(a, y, b, y - 11, 'oak', 5, 2); s.ln(a, y - 4, b, y - 15, 'oak', 4)
    for y in (57, 72): s.hl(41, 54, y, 'oak', 3)
    s.vl(47, 44, 86, 'oak', 4); s.b(43, 61, 45, 66, 'dark', 4); s.b(43, 59, 45, 60, 'dark', 4); s.b(45, 62, 46, 67, 'umber', 3)                                                                                                  # with a cello
    s.hl(38, 57, 41, 'ash', 0); s.hl(38, 57, 88, 'ash', 1); s.hl(38, 57, 89, 'ash', 6)
    # two bays in tin, two floors each, one instrument to a window
    for q, (x0, lit) in enumerate(((9, ((1, 1, 1), (0, 0, 0))), (63, ((1, 1, 0), (1, 1, 1))))):
        x1 = x0 + 22; s.shade(s.poly((x1 + 1, 48), (x1 + 4, 51), (x1 + 4, 88), (x0 + 4, 93), (x0 + 4, 88), (x1 + 1, 88)), 2); s.fill(s.poly((x0 - 1, 47), (x0 + 4, 41), (x1 - 3, 41), (x1 + 2, 47)), 'tar', 1); s.shade(s.poly((x1 - 6, 41), (x1 - 3, 41), (x1 + 2, 47), (x1 - 3, 47)), 2); s.hl(x0 + 4, x1 - 4, 41, 'ash', 0); s.hl(x0 - 1, x1 + 1, 47, 'ash', 1); s.hl(x0 - 1, x1 + 1, 48, 'dark', 6)
        mat = 'fir' if q else 'navyp'; s.b(x0, 49, x1, 87, mat, 3); s.b(x0, 49, x0 + 4, 87, mat, 2); s.b(x1 - 4, 49, x1, 87, mat, 5); s.hl(x0, x1, 66, mat, 1); s.hl(x0, x1, 67, mat, 6); s.hl(x0, x1, 85, mat, 1); s.b(x0 + 2, 88, x1 - 2, 90, mat, 5); s.b(x0 + 6, 91, x1 - 6, 91, mat, 6)
        for f, y in enumerate((51, 69)):
            for k, (a, w) in enumerate(((x0 + 1, 3), (x0 + 6, 11), (x1 - 3, 3))):
                on = lit[f][k]; s.b(a, y, a + w - 1, y + 12, 'glow' if on and q == 0 else 'lamp' if on else 'glass', 1 if on else 5); s.hl(a, a + w - 1, y, 'lamp' if on else 'glass', 3 if on else 6); w > 5 and s.vl(a + w // 2, y, y + 12, mat, 5); s.hl(a, a + w - 1, y + 5, mat, 5)
        s.sb(x0, 49, x1, 50, 1)
    s.b(17, 58, 19, 63, 'dark', 4); s.b(17, 56, 19, 57, 'dark', 4); s.ln(20, 60, 24, 56, 'umber', 3); s.b(20, 59, 22, 62, 'umber', 2)                                                      # a fiddle
    m = s.disc(73, 59, 3.4, 4); s.fill(m, 'red', 2); s.hl(70, 75, 57, 'cloth', 0); s.b(76, 58, 78, 63, 'dark', 4); s.b(76, 56, 78, 57, 'dark', 4)                                             # a drum
    s.b(70, 76, 73, 81, 'dark', 4); s.b(70, 74, 72, 75, 'dark', 4); s.ln(74, 77, 78, 80, 'brass', 1); s.fill(s.disc(78, 80, 2), 'brass', 1); s.b(16, 76, 24, 81, 'cloth', 3); s.dot('dark', 4, (17, 77), (20, 77), (23, 78), (18, 79), (21, 80))                     # a horn; and somebody has left the music in the window
    # the street door, under a brass horn as long as your arm
    s.b(4, 92, 91, 94, 'ash', 3); s.hl(4, 91, 92, 'ash', 1); s.hl(4, 91, 94, 'ash', 6); s.sb(5, 95, 90, 96, 1); s.door(49, 96, 13, 15, 'crimson', arch=0, frame='ash', light=6, step='ash', t=3)
    s.b(36, 96, 38, 97, 'iron', 3); s.vl(33, 96, 99, 'iron', 3); s.vl(42, 96, 99, 'iron', 3); s.b(31, 100, 41, 101, 'brass', 1); s.hl(31, 41, 102, 'brass', 3); s.fill(s.poly((41, 100), (45, 97), (45, 105), (41, 102)), 'brass', 0); s.vl(45, 97, 105, 'brass', 3); s.b(33, 103, 38, 105, 'brass', 3); s.hl(34, 37, 103, 'dark', 5); s.dot('brass', 0, (33, 99), (35, 99), (37, 99))
    s.win(9, 98, 19, 9, 4, 1, 'oak', lit=True, sill='ash'); s.b(13, 101, 15, 106, 'umber', 2); s.b(20, 100, 22, 106, 'brass', 2); s.dot('brass', 0, (20, 100), (23, 104)); s.win(68, 98, 17, 9, 3, 1, 'oak', lit=False, sill='ash', dead=False)
    s.foot(5, 47, 108, 111, 'ash', 3); s.foot(65, 90, 108, 111, 'ash', 3)
    s.outline(); there and s.dot('cloth', 0, (30, 9), (31, 9), (31, 8), (31, 7), (31, 6), (32, 6), (34, 4), (35, 4), (35, 3), (35, 2), (35, 1)); return s


# ---------------------------------------------------------------- the same houses on the night it stopped (608).  Nothing's moved.  The lights are out and there's nobody in the windows, and in each there's one
# thing that was in the middle of being done
def lb_l3a_d():
    """The key-cutter's.  There's one half cut, in the vice."""
    s = lb_l3a(); s.night(); return s
def lb_l3b_d():
    """The cousins'.  Somebody had lit the grill."""
    s = lb_l3b(); s.night(); s.shade(s.box(8, 5, 40, 14) & np.isin(s.m, [MI[k] for k in ('red', 'gold', 'pink', 'glass')]) & s.on, 3); return s
def lb_l4a_d():
    """The midwife's.  The white lamp's out."""
    s = lb_l4a(); s.night(); m = s.box(48, 72, 58, 88) & np.isin(s.m, [MI['cloth'], MI['white'], MI['snow']]) & s.on; s.shade(m, 4); return s
def lb_l4b_d():
    """Beans.  They need the lamps."""
    s = lb_l4b(); s.night(); m = s.box(0, 0, 63, 26) & s.on; s.fill(m & (s.m == MI['pink']), 'glass', 6); s.shade(m & (s.m == MI['violet']), 3); q = s.on & (s.m == MI['leaf']); s.fill(q, 'moss', np.clip(s.t + 1, 0, 6)); s.shade(m & (s.m == MI['red']), 3); return s
def lb_l5a_d():
    """The noodle shop.  The pot isn't empty.  She's never left it before."""
    s = lb_l5a(False); s.night(); m = s.box(0, 74, 79, 83) & (s.m == MI['red']); s.shade(m, 3); s.dot('red', 6, *[(x, 78) for x in (6, 31, 48, 60, 72)]); return s
def lb_l5c_d():
    """The wireless-mender's.  You'd think there'd be a hum."""
    s = lb_l5c(); s.night(); m = s.box(36, 46, 51, 63) & np.isin(s.m, [MI[k] for k in ('gold', 'red', 'leaf', 'cloth', 'brass')]) & s.on; s.fill(m, 'iron', 5); s.fill(s.box(0, 74, 79, 78) & (s.m == MI['cloth']), 'cloth', 4); return s
def lb_l5d_d():
    """The baths.  The water was still warm when they looked."""
    s = lb_l5d(); s.night(); s.on[:9, :52] &= ~(s.m[:9, :52] == MI['cloth']); return s
def lb_l6b_d():
    """The Moon.  Number nine, top right.  The light's off."""
    s = lb_l6b(); s.night(); m = s.box(74, 45, 90, 86) & s.on; s.fill(m & (s.m == MI['glass']), 'iron', 4); s.shade(m & (s.m == MI['gold']), 3); return s
def lb_l6c_d():
    """The practice rooms.  He got to the end of it."""
    s = lb_l6c(False); s.night(); m = s.disc(48, 22, 4.9); s.fill(m, 'cloth', 3); s.shade(m & (s.Y < 20), 1); s.vl(47, 18, 22, 'dark', 5); s.vl(48, 19, 22, 'dark', 5); s.ln(48, 22, 45, 24, 'dark', 5); return s


ALL = {k: v for k, v in list(globals().items()) if k.startswith('lb_')}
