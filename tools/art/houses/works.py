"""works.py - warehouses, barns and yards (Claude 2026-12-28).  One at a time, by hand."""
from brush import *


def gates(s, x, y, w, h, mat='oak', arch=8, frame='grey', t=3, open_=0):
    """a pair of cart doors in a stone arch, strapped with iron.  open_: how much of a gap somebody left"""
    s.door(x, y, w, h, mat, arch=arch, frame=frame, knob=0, step=None, t=t); c = x + w // 2
    if open_: s.b(c - open_ // 2, y + 3, c + (open_ + 1) // 2 - 1, y + h - 1, 'dark', 6); s.vl(c - open_ // 2 - 1, y + 3, y + h - 1, mat, 1); s.vl(c + (open_ + 1) // 2, y + 3, y + h - 1, mat, 5)
    else: s.vl(c, y + 1, y + h - 1, mat, 7)
    for j in (y + arch + 2, y + h - 6):
        for a, b in ((x + 1, c - open_ // 2 - 3), (c + open_ // 2 + 2, x + w - 2)): s.hl(a, b, j, 'iron', 3); s.hl(a, b, j + 1, mat, 6); s.dot('iron', 1, (a, j), (b, j))


def wh_a():
    """The bonded warehouse.  Goods come in by the arch and go up by the rope; a clerk in the lean-to writes down which.  The hood over the hoist has been hit from below more than once.  The iron
    plates are the ends of rods that hold the front on."""
    s = Board(6, 9, 71)
    # the counting-house, a step back, one floor and a slate lid
    s.wall(s.box(4, 88, 27, 139), 'rust', 'brick', 2, right=0, seed=3); s.sb(22, 88, 27, 139, 1)
    # the big front
    w = s.poly((25, 52), (57, 20), (90, 52), (90, 144), (25, 144)); s.wall(w, 'brick', 'brick', 2, right=8)
    s.gable(57, 35, 23, 0.95, 22, 'blue', 'slate', 2, 4, 3, ch=4, tw=7, top=1, low=1)
    s.dot('blue', 0, (38, 33), (39, 33), (40, 33), (72, 20), (73, 20), (74, 20)); s.dot('blue', 5, (38, 34), (39, 34), (72, 21), (73, 21))
    # brick piers that carry the front, and what the wall does between them
    for x in (25, 84): s.b(x, 60, x + 6, 139, 'brick', 2 if x < 50 else 4); s.vl(x, 60, 139, 'brick', 1 if x < 50 else 3); s.vl(x + 6, 60, 139, 'brick', 5); s.b(x - 1, 57, x + 7, 59, 'stone', 1 if x < 50 else 3); s.hl(x - 1, x + 7, 59, 'stone', 4)
    for x in (25, 84):
        for y in range(63, 138, 6): s.hl(x + 1, x + 5, y, 'brick', 3 if x < 50 else 5)
    s.sb(32, 60, 34, 139, 1)
    # loading doors, one over another, each with a sill to land things on
    for y, m in ((50, 'fir'), (77, 'fir')):
        s.door(50, y, 14, 18, m, arch=3, knob=0, frame='stone', step=None, t=3); s.vl(57, y + 1, y + 17, m, 7); s.hl(51, 62, y + 6, 'iron', 4); s.hl(51, 62, y + 14, 'iron', 4); s.b(47, y + 18, 66, y + 19, 'stone', 1); s.hl(47, 66, y + 20, 'stone', 5); s.sb(48, y + 21, 67, y + 22, 2)
    s.b(51, 78, 56, 94, 'dark', 6); s.b(52, 88, 55, 94, 'wood', 4); s.hl(52, 55, 88, 'wood', 1); s.dot('wood', 5, (53, 91), (54, 91)); s.vl(50, 78, 94, 'fir', 1)                       # one stands open, with a crate waiting
    # the hood of the hoist
    s.sb(66, 36, 69, 54, 2); s.wall(s.box(49, 34, 65, 44), 'oak', 'plank', 2, right=3); s.b(51, 40, 63, 44, 'dark', 6); s.hl(49, 65, 45, 'oak', 6); s.sb(50, 46, 66, 48, 2)
    s.gable(57, 11, 27, 0.7, 10, 'blue', 'slate', 1, 4, 2, ch=3, tw=5, top=0, low=0)
    s.b(56, 41, 58, 44, 'iron', 2); s.dot('iron', 5, (58, 43), (58, 44))
    for y in range(45, 104): s.dot('gold', 2 if y % 3 else 5, (57, y))
    s.sb(62, 105, 69, 112, 2); s.b(51, 104, 63, 112, 'cream', 3); s.b(52, 103, 62, 111, 'cream', 2); s.b(60, 104, 63, 112, 'cream', 4); s.hl(52, 62, 113, 'cream', 6); s.vl(57, 103, 113, 'gold', 4); s.hl(51, 63, 108, 'gold', 4); s.dot('cream', 0, (53, 105), (54, 105)); s.dot('gold', 1, (56, 102), (57, 102), (58, 102))      # a bale on its way up
    # tie plates, small windows with bars
    for x, y in ((40, 72), (74, 72), (40, 99), (74, 99)): s.b(x - 1, y - 2, x + 1, y + 2, 'iron', 4); s.b(x - 2, y - 1, x + 2, y + 1, 'iron', 4); s.dot('iron', 1, (x, y)); s.dot('iron', 2, (x - 1, y - 1)); s.dot('brick', 5, (x + 1, y + 3), (x + 2, y + 3))
    for x, y in ((35, 80), (71, 80), (71, 54)): s.win(x, y, 9, 11, 2, 2, 'grey', lit=False, sill='stone'); s.b(x - 1, y - 2, x + 9, y - 1, 'rust', 3); s.hl(x - 1, x + 9, y - 2, 'rust', 1)
    s.win(35, 54, 9, 11, 2, 2, 'grey', dead=True); s.ln(35, 56, 43, 63, 'wood', 3, 2); s.ln(35, 63, 43, 57, 'wood', 2, 2); s.b(34, 52, 44, 53, 'rust', 3)      # boarded
    # the arch
    s.foot(25, 90, 133, 143, 'grey', 2); gates(s, 42, 113, 28, 31, 'oak', arch=11, frame='grey', open_=0); s.hl(40, 71, 143, 'grey', 5)
    s.b(55, 111, 58, 114, 'grey', 0); s.vl(58, 111, 114, 'grey', 4)
    for x in (37, 73): s.b(x, 134, x + 3, 143, 'grey', 1); s.vl(x + 3, 134, 143, 'grey', 5); s.hl(x, x + 3, 134, 'grey', 0)                 # stones to keep the wheels off
    # the lean-to
    s.shade(s.poly((28, 80), (28, 88), (33, 92), (33, 84)), 1); s.stack(6, 66, 7, 14, 'rust', 'stone', pots=0, fall=4)
    f = s.poly((1, 95), (4, 76), (30, 76), (30, 95)); s.front(f, 76, 'blue', 3, kind='slate', ch=4, tw=6, top=1, low=1); s.hl(4, 30, 75, 'blue', 0); s.ln(1, 94, 4, 76, 'blue', 1); s.b(28, 77, 30, 94, 'blue', 5); s.eave(1, 30, 95, 'blue', 3, 3, wx0=4, wx1=24)
    s.win(8, 104, 13, 14, 3, 2, 'white', lit=True, sill='stone', curtain=None); s.b(10, 113, 13, 116, 'soot', 5); s.b(11, 110, 12, 112, 'soot', 5)     # the clerk
    s.foot(4, 25, 134, 139, 'grey', 2); s.b(2, 140, 25, 143, 'grey', 3); s.hl(2, 25, 140, 'grey', 1); s.hl(2, 25, 143, 'grey', 5)
    s.barrel(5, 130); s.crate(14, 127, 11, 9); s.crate(15, 134, 10, 8)
    s.outline(); return s


def wh_b():
    """The cooperage.  A timber barn with a wagon porch, so a cart can stand in the dry while it's loaded.  The open bay on the right is where he works on a fine day.  The vent on the ridge lets out the
    steam he bends the staves with."""
    s = Board(7, 8, 83)
    s.wall(s.box(6, 56, 80, 118), 'amber', 'plaster', 2, right=0)
    # the bay with no front: posts, dark behind, his work in it
    s.b(80, 56, 106, 121, 'dark', 6); s.b(84, 74, 102, 80, 'dark', 5)
    # roof: the ends clipped, the ridge gone a little hollow
    F = s.poly((1, 58), (1, 40), (14, 17), (98, 17), (111, 40), (111, 58)); s.front(F, 17, 'orange', 3, kind='shake', ch=5, tw=7, top=2, low=2)
    for m, t in ((s.poly((1, 40), (14, 17), (14, 23), (6, 40)), 1), (s.poly((98, 17), (111, 40), (105, 40), (98, 23)), 5)): s.fill(m, 'orange', t)
    s.ln(6, 40, 14, 23, 'orange', 5); s.hl(1, 6, 40, 'orange', 5); s.hl(105, 111, 40, 'orange', 6); s.b(1, 41, 3, 57, 'orange', 2); s.b(108, 41, 111, 57, 'orange', 5)
    s.ridge(14, 98, 14, 'orange', 1, 3, 7); s.sag(14, 98, 13, 57, 2)
    m = s.poly((74, 34), (94, 34), (94, 49), (74, 49)); s.rows(m, s.X, s.Y - 34, 'terra', 3, kind='shake', ch=5, tw=7, seed=5, top=0, low=0)                            # a newer patch
    s.b(1, 57, 111, 59, 'orange', 1); s.hl(1, 111, 57, 'orange', 0); s.hl(1, 111, 59, 'orange', 5); s.hl(1, 111, 60, 'oak', 7); s.sb(6, 61, 106, 65, 2); s.sb(6, 66, 106, 66, 1)
    # the vent, breathing
    s.shade(s.poly((33, 16), (40, 23), (40, 28), (22, 28), (20, 22)), 2); s.b(20, 6, 32, 21, 'oak', 3); s.vl(20, 6, 21, 'oak', 1); s.b(30, 6, 32, 21, 'oak', 5)
    for y in (12, 15, 18): s.hl(21, 31, y, 'oak', 6); s.hl(21, 29, y + 1, 'oak', 2)
    s.gable(26, 10, 4, 0.6, 4, 'orange', 'shake', 1, 4, 2, ch=3, tw=5, top=0, low=0)
    # frame of the house: posts, rails, braces
    for x in (6, 24, 78): s.post(x, 62, 118, 'oak', 3, 3)
    s.beam(6, 80, 90, 'oak', 3, 3); s.sb(6, 93, 36, 94, 1); s.beam(6, 80, 70, 'oak', 2, 4)
    s.brace(9, 88, 22, 73, 'oak', 3); s.vl(15, 93, 118, 'oak', 5); s.vl(14, 93, 118, 'oak', 3)
    s.win(11, 76, 9, 11, 2, 2, 'oak', lit=False); s.win(68, 76, 9, 11, 2, 2, 'oak', lit=True); s.shutters(68, 76, 9, 11, 'oak', sw=3)
    s.win(10, 98, 12, 13, 2, 2, 'oak', lit=True); s.shutters(10, 98, 12, 13, 'oak', sw=3, right='hung')
    # the open bay
    s.post(80, 66, 121, 'oak', 4, 2); s.post(103, 66, 121, 'oak', 4, 3); s.beam(80, 106, 66, 'oak', 4, 2); s.brace(84, 80, 91, 71, 'oak', 3); s.brace(102, 80, 95, 71, 'oak', 4)
    for x, y, h in ((86, 88, 12), (90, 86, 14), (94, 90, 10)): s.b(x, y, x + 2, y + h, 'wood', 4); s.vl(x, y, y + h, 'wood', 3)
    s.b(84, 101, 102, 103, 'wood', 3); s.hl(84, 102, 101, 'wood', 1); s.b(85, 104, 86, 112, 'wood', 5); s.b(100, 104, 101, 112, 'wood', 5); s.b(95, 98, 99, 100, 'iron', 3); s.dot('iron', 1, (95, 98)); s.dot('wood', 2, (97, 96), (97, 97))
    s.barrel(85, 109); s.barrel(94, 110)
    # the wagon porch, standing forward, with a loft jettied over the doors
    s.sb(80, 74, 84, 124, 1)
    w = s.poly((33, 74), (56, 50), (79, 74), (79, 125), (33, 125)); s.wall(w, 'amber', 'plaster', 1, right=5, seed=4)
    s.gable(56, 27, 41, 1.0, 27, 'orange', 'shake', 1, 4, 3, vm='oak', ch=5, tw=7, top=1, low=1)
    s.b(55, 45, 57, 60, 'oak', 3); s.beam(41, 71, 62, 'oak', 2, 3); s.brace(47, 61, 53, 53, 'oak', 3); s.brace(65, 61, 59, 53, 'oak', 4); s.fill(s.disc(56.5, 58, 4.2), 'oak', 5); s.fill(s.disc(56.5, 58, 3), 'lamp', 2); s.vl(56, 55, 60, 'oak', 5)
    for x in (33, 45, 65, 76): s.post(x, 72, 88, 'oak', 3, 3)
    s.beam(33, 78, 72, 'oak', 2, 3); s.win(50, 75, 13, 11, 3, 2, 'oak', lit=True, sill=None); s.brace(36, 86, 43, 76, 'oak', 3); s.brace(75, 86, 69, 76, 'oak', 4)
    s.jetty(31, 81, 87, 'oak', 8, 4, 4)
    s.wall(s.box(34, 96, 79, 127), 'moor', 'rubble', 2, right=5); s.sb(34, 95, 79, 97, 2)
    s.foot(6, 33, 114, 121, 'moor', 2); s.b(4, 122, 33, 127, 'moor', 3); s.hl(4, 33, 122, 'moor', 1); s.hl(4, 33, 127, 'moor', 5)
    gates(s, 42, 99, 28, 29, 'oak', arch=9, frame='stone', t=3); s.lampion(35, 101); s.lampion(74, 101)
    s.foot(80, 106, 121, 127, 'moor', 2)
    s.barrel(6, 113); s.barrel(16, 115); s.barrel(11, 107, 'umber')
    s.outline(); return s


def wh_c():
    """The old barn.  Older than whatever it stands in.  The ridge has gone, the far door hasn't shut since the flood year, and the shingles on the patch were for somebody else's roof.  Dry inside, mind."""
    s = Board(6, 7, 97)
    s.wall(s.box(6, 58, 90, 106), 'amber', 'plaster', 2, right=6)
    # the cat-slide on the left comes down almost to the ground, over the woodstore
    s.b(3, 80, 24, 108, 'dark', 6)
    F = s.poly((8, 14), (86, 14), (94, 54), (1, 54)); s.front(F, 14, 'bark', 3, kind='shake', ch=5, tw=7, top=2, low=2, wild=1.4)
    for m, t in ((s.poly((8, 14), (13, 14), (4, 54), (1, 54)), 2), (s.poly((86, 14), (82, 14), (89, 54), (94, 54)), 5)): s.fill(m, 'bark', t)
    s.ln(13, 14, 4, 53, 'bark', 5); s.ln(82, 14, 89, 53, 'bark', 6)
    s.ridge(8, 86, 10, 'bark', 1, 4, 9)
    m = s.poly((56, 26), (75, 26), (78, 44), (58, 44)); s.rows(m, s.X, s.Y - 24, 'umber', 2, kind='shake', ch=5, tw=7, seed=9, top=0, low=0); s.ln(56, 26, 58, 43, 'bark', 6); s.hl(58, 78, 44, 'bark', 6)
    for x, y, w in ((22, 38, 6), (24, 39, 7), (16, 46, 5), (34, 22, 4), (15, 47, 8), (45, 50, 7), (47, 49, 4)): s.hl(x, x + w, y, 'moss', 3); s.hl(x + 1, x + w + 1, y + 1, 'moss', 5)
    s.b(39, 31, 42, 32, 'dark', 6); s.hl(40, 41, 33, 'dark', 6); s.hl(38, 42, 30, 'bark', 6); s.dot('bark', 1, (39, 33), (42, 33), (40, 34))                                           # a hole somebody can see the stars through
    s.sag(8, 86, 8, 53, 4)
    s.b(1, 54, 94, 55, 'bark', 1); s.hl(1, 94, 56, 'bark', 5); s.hl(1, 94, 57, 'oak', 7); s.sb(6, 58, 90, 62, 2); s.sb(6, 63, 90, 63, 1)
    s.front(s.poly((1, 57), (26, 57), (26, 82), (-2, 82)), 57, 'bark', 3, kind='shake', ch=5, tw=7, top=0, low=2, seed=3); s.b(24, 57, 26, 81, 'bark', 5); s.vl(27, 58, 82, 'bark', 7); s.sb(28, 60, 31, 104, 1); s.hl(0, 26, 82, 'bark', 1); s.hl(0, 26, 83, 'oak', 7)
    s.b(2, 84, 24, 86, 'dark', 6); s.post(3, 84, 108, 'oak', 3, 3); s.post(22, 84, 108, 'oak', 3, 4)
    # his wood, stacked end on
    for j, y in enumerate(range(90, 108, 5)):
        for i, x in enumerate(range(6 + j % 2 * 2, 20, 5)): s.fill(s.disc(x + 2.5, y + 2.5, 2.6), 'wood', 5); s.fill(s.disc(x + 2.2, y + 2.2, 1.7), 'wood', 1 if (i + j) % 3 else 2); s.dot('wood', 4, (x + 2, y + 2))
    # the frame
    for x in (28, 52, 87): s.post(x, 58, 106, 'oak', 3, 3)
    s.beam(28, 90, 72, 'oak', 3, 3); s.brace(55, 71, 64, 62, 'oak', 3); s.brace(86, 71, 77, 62, 'oak', 4); s.brace(56, 101, 66, 76, 'oak', 3); s.vl(71, 75, 106, 'oak', 5); s.vl(70, 75, 106, 'oak', 3)
    s.win(74, 80, 10, 11, 2, 2, 'oak', lit=False); s.shutters(74, 80, 10, 11, 'oak', sw=3, right='hung')
    s.b(58, 86, 66, 94, 'rust', 2); s.hl(58, 66, 89, 'rust', 4); s.hl(58, 66, 92, 'rust', 4); s.dot('rust', 4, (60, 87), (64, 88), (62, 90), (59, 91), (65, 91), (61, 93)); s.ln(57, 85, 66, 85, 'amber', 4); s.vl(67, 86, 95, 'amber', 4)      # where the plaster's off
    s.foot(25, 90, 104, 111, 'moor', 3); s.foot(3, 23, 108, 111, 'moor', 3)
    # the doors: under a pentice, one of them off the latch
    s.b(29, 74, 53, 76, 'bark', 2); s.hl(29, 53, 74, 'bark', 1); s.hl(28, 54, 77, 'bark', 6); s.sb(30, 78, 53, 80, 2)
    s.b(32, 80, 49, 111, 'dark', 6); s.b(31, 79, 50, 80, 'oak', 2); s.vl(31, 80, 111, 'oak', 2); s.vl(50, 80, 111, 'oak', 5)
    s.wall(s.box(32, 81, 39, 110), 'oak', 'plank', 2, right=0); s.hl(32, 39, 86, 'iron', 3); s.hl(32, 39, 103, 'iron', 3); s.vl(39, 81, 110, 'oak', 6)
    m = s.poly((45, 80), (54, 84), (54, 112), (45, 110)); s.wall(m, 'oak', 'plank', 1, right=0); s.hl(46, 54, 88, 'iron', 3); s.hl(46, 54, 104, 'iron', 3); s.vl(45, 81, 110, 'oak', 1); s.vl(54, 84, 111, 'oak', 6); s.sb(55, 86, 58, 111, 2)
    s.b(40, 105, 44, 111, 'gold', 4); s.dot('gold', 2, (41, 105), (43, 106), (40, 108), (44, 109), (42, 110))         # straw
    # a ladder to nowhere, and a trough
    for y in range(52, 109, 5): s.hl(67 + (109 - y) // 14, 72 + (109 - y) // 14, y, 'wood', 2)
    s.ln(70, 50, 66, 110, 'wood', 2); s.ln(76, 50, 72, 110, 'wood', 4)
    s.b(76, 102, 89, 110, 'oak', 3); s.b(77, 102, 88, 103, 'glass', 2); s.hl(76, 89, 101, 'oak', 1); s.hl(76, 89, 104, 'oak', 5); s.hl(76, 89, 110, 'oak', 7); s.vl(89, 101, 110, 'oak', 6)
    s.outline(); return s


def wh_d():
    """The wool hall.  Fleeces come in under the arches and go up through the floor; the buyers walk about upstairs and pretend not to want them.  Somebody's best ewe has got in at the side, where it's
    cool, and she isn't for sale."""
    s = Board(7, 9, 313)
    s.wall(s.box(6, 60, 105, 98), 'amber', 'plaster', 2, right=6)
    s.hip(1, 110, 60, 34, 25, 15, 'orange', 'shake', ch=5, tw=7, top=2, low=1); s.eave(1, 110, 60, 'orange', 3, 4, tails=7, wx0=6, wx1=105)
    # the lantern on the ridge, open to let the warm air out
    s.sb(66, 14, 72, 24, 2); s.b(47, 8, 65, 24, 'cream', 2); s.vl(47, 8, 24, 'cream', 0); s.b(62, 8, 65, 24, 'cream', 4); s.b(50, 12, 55, 22, 'dark', 6); s.b(58, 12, 62, 22, 'dark', 6); s.hl(45, 67, 24, 'cream', 1); s.hl(45, 67, 25, 'cream', 5); [s.hl(50, 62, y, 'cream', 3) for y in (15, 18, 21)]; s.vl(56, 12, 22, 'cream', 1); s.vl(57, 12, 22, 'cream', 4)
    s.hip(45, 67, 9, 7, 3, 7, 'teal', 'seam', ch=3, tw=4); s.hl(45, 67, 9, 'teal', 1); s.hl(45, 67, 10, 'teal', 6); s.b(55, 0, 57, 2, 'brass', 1); s.vl(57, 0, 2, 'brass', 4)
    s.stack(14, 10, 10, 21, 'brick', 'stone', pots=1)
    # two little gables and the one with the hoist
    s.dormer(26, 34, 14, 12, 'orange', 'shake', wall='amber', frame='oak', lit=False, back=8); s.dormer(88, 34, 14, 12, 'orange', 'shake', wall='amber', frame='oak', lit=True, back=8)
    s.shade(s.poly((72, 48), (79, 55), (79, 60), (72, 60)), 2); s.wall(s.below(56, 30, .95, 40, 71, 78), 'amber', 'plaster', 1, right=4, seed=4); s.gable(56, 20, 30, .95, 14, 'orange', 'shake', 1, 4, 3, vm='oak', ch=5, tw=6, top=0, low=0)
    s.b(54, 28, 57, 36, 'oak', 2); s.vl(57, 28, 36, 'oak', 5); s.door(48, 45, 16, 24, 'oak', arch=0, knob=0, frame='wood', step=None, t=3); s.vl(56, 46, 68, 'oak', 7); s.hl(49, 62, 51, 'iron', 3); s.hl(49, 62, 63, 'iron', 3); s.b(46, 69, 65, 70, 'wood', 1); s.hl(46, 65, 71, 'wood', 5); [s.dot('gold', 3 if y % 3 else 5, (55, y)) for y in range(37, 46)]
    # the upstairs: a row of lights, all braces
    for x in (6, 22, 38, 72, 88, 103): s.post(x, 64, 96, 'oak', 3, 3)
    s.beam(6, 40, 82, 'oak', 2, 3); s.beam(72, 105, 82, 'oak', 2, 3); s.beam(40, 72, 82, 'oak', 2, 3)
    for x, l in ((10, True), (26, True), (76, False), (92, True)): s.win(x, 67, 11, 14, 2, 3, 'oak', lit=l, sill=None)
    for a, b in ((9, 21), (25, 37), (75, 87), (91, 102)): s.brace(a, 95, a + 5, 85, 'oak', 3); s.brace(b, 95, b - 5, 85, 'oak', 4)
    for x in (47, 56, 65): s.b(x, 85, x + 1, 95, 'oak', 3)
    # stone below, open to the weather
    s.wall(s.box(8, 98, 103, 143), 'moor', 'stone', 2, right=6); s.jetty(3, 108, 95, 'oak', 9, 4, 4)
    for x0 in (13, 78):
        m = s.box(x0, 116, x0 + 20, 139) | s.disc(x0 + 10.5, 117, 10.5, 9.5) & (s.Y < 117); q = np.zeros_like(m)
        for dx, dy in ((-2, 0), (2, 0), (0, -2), (-1, -1), (1, -1)): z = np.zeros_like(m); H, W = m.shape; z[max(0, dy):H + min(0, dy), max(0, dx):W + min(0, dx)] = m[max(0, -dy):H - max(0, dy), max(0, -dx):W - max(0, dx)]; q |= z
        s.fill(q | m, 'stone', 2); s.fill(s.edge(q | m, -1, 0) | s.edge(q | m, 0, -1) & (s.X < x0 + 10), 'stone', 1); s.fill(m, 'dark', 6); s.shade(m & (s.Y > 132), -1)
    def bale(x, y): s.b(x, y, x + 8, y + 7, 'cream', 2); s.hl(x + 1, x + 7, y, 'cream', 0); s.vl(x + 8, y + 1, y + 7, 'cream', 4); s.hl(x, x + 8, y + 7, 'cream', 5); s.vl(x + 3, y, y + 6, 'wood', 3); s.dot('cream', 1, (x + 1, y + 3), (x + 6, y + 2)); s.dot('cream', 4, (x + 5, y + 5))
    bale(79, 132); bale(89, 132); bale(84, 124); bale(14, 132) if 0 else None
    s.art(15, 123, ['..yy....yyyy....', '.nnyy.yyyyyyyy..', 'nnnnyyyywyyyywy.', 'nennyywyyyywyyyy', 'nnnnyyyyyywyyyyyo', '.nnyyywyyyyyyyyoo', '..yyyyyyyywyyyy..', '..yyywyyyyyyyyy..', '...yyyyyywyyyy...', '...nn.nn..nn.nn..', '...nn.nn..nn.nn..', '...dd.dd..dd.dd..'], {'y': ('cream', 1), 'w': ('gold', 0), 'n': ('navyp', 2), 'e': ('dark', 6), 'd': ('navyp', 5), 'o': ('gold', 1)})
    s.foot(8, 103, 137, 143, 'moor', 2); gates(s, 42, 112, 28, 32, 'oak', arch=11, frame='stone', t=3); s.lampion(36, 114); s.lampion(73, 114); s.hl(40, 71, 143, 'stone', 5)
    s.outline(); return s


def wh_e():
    """The engine works.  The glass in the roof faces the harbour because that's where the morning is.  They mend anything that turns.  The chimney was meant to be taller, and the man who wanted it
    taller was meant to be paying."""
    s = Board(8, 8, 317)
    s.wall(s.box(5, 58, 120, 127), 'brick', 'brick', 2, right=8)
    # three ridges, one behind another: glass in front, slates falling away behind
    s.b(4, 10, 104, 60, 'dark', 6)
    for i, y in enumerate((10, 26, 42)):
        s.rows(s.box(5, y, 103, y + 7), s.X, s.Y - y, 'blue', 2, kind='slate', ch=4, tw=7, seed=i, top=0, low=0); s.hl(5, 103, y + 7, 'grey', 1)
        s.b(5, y + 8, 103, y + 15, 'glass', 3)
        for x in range(5, 104):
            k = (x + i * 5) % 33; s.dot('glass', 1 if k < 2 else 2, *[(x - q // 2, y + 8 + q) for q in range(8) if 5 <= x - q // 2]) if k < 5 else None
        for x in range(5, 104, 7): s.vl(x, y + 8, y + 15, 'iron', 3)
        s.hl(5, 103, y + 12, 'iron', 3); s.hl(5, 103, y + 8, 'glass', 5); s.hl(5, 103, y + 15, 'grey', 4)
    s.b(40, 35, 46, 37, 'dark', 6); s.b(61, 51, 67, 53, 'wood', 2)                                       # a pane out, and a pane that's a board
    for x, t in ((1, 1), (103, 3)):                                                                      # the walls at each end go up and down with it
        for y in (10, 26, 42): m = s.poly((x, y + 16), (x, y + 1), (x + 5, y), (x + 5, y + 16)); s.wall(m, 'brick', 'brick', 1 + t, right=0, left=0); s.hl(x, x + 4, y, 'stone', t - 1); s.hl(x, x + 4, y + 1, 'stone', t + 1)
    s.b(1, 58, 107, 61, 'stone', 2); s.hl(1, 107, 58, 'stone', 0); s.hl(1, 107, 61, 'stone', 5); s.sb(5, 62, 107, 65, 2); s.sb(5, 66, 107, 66, 1)
    # piers, arches of glass between them
    for x in (5, 30, 76, 98): s.b(x, 62, x + 5, 122, 'brick', 2 if x < 60 else 3); s.vl(x, 62, 122, 'brick', 1); s.vl(x + 5, 62, 122, 'brick', 5); s.b(x - 1, 74, x + 6, 75, 'stone', 1); s.hl(x - 1, x + 6, 76, 'stone', 5)
    def arch(x, w, y, h, lit):
        r_ = w / 2; m = s.box(x, y + int(r_), x + w - 1, y + h) | s.disc(x + r_, y + r_, r_) & (s.Y < y + r_); q = np.zeros_like(m); q[:-2] |= m[2:]; q[:, :-1] |= m[:, 1:]; q[:, 1:] |= m[:, :-1]; q |= m; s.fill(q, 'stone', 2); s.fill(m, 'lamp' if lit else 'glass', 2 if lit else 4); s.shade(m & (s.Y < y + 4), 1); s.shade(m & ((s.X + s.Y) % 11 < 3) & ~lit, -1) if not lit else None
        for k in range(x + 4, x + w - 1, 5): s.fill(m & (s.X == k), 'iron', 4)
        for k in range(y + 6, y + h, 6): s.fill(m & (s.Y == k), 'iron', 4)
        s.hl(x - 2, x + w + 1, y + h + 1, 'stone', 1); s.hl(x - 2, x + w + 1, y + h + 2, 'stone', 5)
    arch(12, 17, 80, 30, True); arch(83, 14, 80, 30, True)
    # vents along the ridges, each turned a little differently
    for x, y in ((18, 5), (88, 3), (24, 21), (82, 20)):
        s.shade(s.poly((x + 6, y + 6), (x + 10, y + 10), (x + 10, y + 13), (x + 2, y + 13)), 1); s.b(x, y + 3, x + 5, y + 11, 'grey', 2); s.vl(x, y + 3, y + 11, 'grey', 1); s.vl(x + 5, y + 3, y + 11, 'grey', 5); s.b(x - 1, y, x + 6, y + 3, 'grey', 1); s.b(x + 1, y + 1, x + 4, y + 2, 'dark', 6); s.hl(x - 1, x + 6, y + 3, 'grey', 5)
    # the front of the middle bay goes up past the gutter in steps, and throws its shadow across the glass
    s.shade(s.poly((79, 44), (88, 53), (88, 62), (79, 62)), 2); s.shade(s.poly((67, 34), (74, 41), (79, 44), (79, 52), (67, 52)), 1)
    for a, b, y in ((34, 78, 48), (40, 72, 38), (46, 66, 29)): s.wall(s.box(a, y, b, 78), 'brick', 'brick', 2, right=3, seed=6); s.b(a - 1, y - 3, b + 1, y - 1, 'stone', 1); s.hl(a - 1, b + 1, y - 3, 'stone', 0); s.hl(a - 1, b + 1, y - 1, 'stone', 4); s.b(b - 3, y - 3, b + 1, y - 1, 'stone', 3); s.sb(a, y, b, y + 1, 1)
    s.b(54, 18, 58, 25, 'stone', 1); s.vl(58, 18, 25, 'stone', 4); s.vl(54, 18, 25, 'stone', 0); s.hl(53, 59, 18, 'stone', 0); s.vl(56, 10, 17, 'iron', 2); s.hl(53, 60, 12, 'iron', 2); s.dot('iron', 1, (61, 11), (61, 13), (60, 12), (53, 11), (53, 13)); s.dot('brass', 1, (56, 9))
    # the wheel, up where the harbour can see it, and the name under it
    m = s.disc(56.5, 47, 10); t_ = np.floor((np.arctan2(s.Y + .5 - 47, s.X + .5 - 56.5) + np.pi) / (np.pi / 8)) % 2 == 0; s.shade(s.disc(58.5, 49.5, 9), 2); s.fill(m & (s.disc(56.5, 47, 8.2) | t_), 'brass', 2); s.shade(m & (s.m == MI['brass']) & (s.X + s.Y > 108), 1); s.shade(m & (s.m == MI['brass']) & (s.X + s.Y < 98), -1); s.fill(s.disc(56.5, 47, 5.4), 'lamp', 2); s.vl(56, 42, 51, 'brass', 3); s.hl(52, 60, 47, 'brass', 3); s.fill(s.disc(56.5, 47, 1.9), 'brass', 1)
    s.b(40, 63, 73, 70, 'fir', 4); s.hl(40, 73, 63, 'brass', 1); s.hl(40, 73, 70, 'brass', 4); [s.b(x, 65, x + 1 + (x % 3 == 0), 68, 'brass', 1) for x in (43, 46, 50, 53, 57, 60, 64, 67, 70)]; s.sb(41, 71, 74, 72, 1)
    s.foot(5, 104, 121, 127, 'grey', 2); gates(s, 38, 88, 36, 40, 'fir', arch=13, frame='grey', open_=8)
    s.b(53, 112, 59, 119, 'lamp', 3); s.dot('lamp', 0, (55, 114), (57, 116)); s.dot('gold', 1, (54, 108), (58, 110), (56, 105))                                 # sparks
    for x in (50, 61): s.vl(x, 122, 127, 'iron', 1); s.vl(x + 1, 122, 127, 'iron', 5)
    # the chimney, and the shed at its foot
    s.wall(s.box(104, 84, 122, 121), 'rust', 'brick', 3, right=5, seed=3); s.sb(104, 84, 107, 121, 1)
    s.drum(114, 8.5, 14, 92, 'brick', 'brick', 2, bend=2)
    for y, r_ in ((14, 10), (18, 9.5), (40, 9), (66, 9)): s.drum(114, r_, y, y + 2, 'stone', 'plaster', 1, bend=2)
    s.fill(s.disc(114, 14, 10, 3.6), 'stone', 1); s.fill(s.disc(114, 14, 7.4, 2.3), 'dark', 6); s.shade(s.disc(114, 14, 10, 3.6) & (s.X > 119), 1); s.fill(s.box(106, 20, 122, 26) & (s.m == MI['brick']) & (hsh(s.X, s.Y, 3) < .4), 'soot', 4)
    for y in range(24, 90, 4): s.hl(109, 111, y, 'iron', 3)
    s.front(s.poly((102, 92), (105, 82), (123, 82), (126, 92)), 82, 'blue', 3, kind='slate', ch=3, tw=6, top=0, low=0); s.hl(102, 125, 92, 'blue', 1); s.hl(102, 125, 93, 'oak', 7); s.sb(104, 94, 122, 96, 2); s.wall(s.box(109, 98, 119, 121), 'oak', 'plank', 3, right=1); s.b(108, 96, 120, 97, 'stone', 2)
    m = s.poly((104, 124), (108, 114), (112, 116), (116, 112), (122, 120), (125, 127), (102, 127)); s.fill(m, 'soot', 5); s.shade(m & (hsh(s.X // 2, s.Y // 2, 7) < .3), -2); s.shade(m & (hsh(s.X // 2, s.Y // 2, 8) < .2), 1)
    s.outline(); return s


def wh_f():
    """The hop kiln.  The white cowl swings with its back to the wind and draws the heat up through the hops.  You can smell the place in September before you can see it, and nobody who lives by it
    can sleep, or can stay awake."""
    s = Board(5, 9, 331)
    # the barn
    s.wall(s.below(31, 36, 1.05, 5, 57, 104), 'amber', 'plaster', 2, right=0)
    s.gable(31, 30, 36, 1.05, 28, 'orange', 'shake', 2, 4, 3, vm='oak', left=30, right=29, ch=5, tw=7, top=1, low=1)
    m = s.poly((12, 40), (20, 32), (20, 44), (12, 52)); s.rows(m, s.Y + (s.X - 12), 31 - s.X, 'terra', 2, kind='shake', ch=5, tw=7, seed=8, top=0, low=0)
    s.b(29, 28, 32, 42, 'oak', 2); s.vl(32, 28, 42, 'oak', 5)
    for y in range(43, 66): s.dot('gold', 3 if y % 3 else 5, (31, y))
    s.beam(14, 48, 57, 'oak', 2, 3); s.door(24, 60, 14, 17, 'oak', arch=0, knob=0, frame=None, step=None, t=3); s.vl(31, 61, 76, 'oak', 7); s.b(22, 77, 40, 78, 'wood', 1); s.hl(22, 40, 79, 'wood', 5); s.b(22, 58, 40, 59, 'oak', 2)
    s.b(27, 66, 36, 76, 'cream', 3); s.b(28, 65, 35, 75, 'cream', 1); s.b(33, 66, 36, 76, 'cream', 4); s.hl(29, 34, 64, 'wood', 3); s.b(30, 70, 32, 72, 'leaf', 2)                     # a pocket of hops, going up
    for x in (5, 44, 55): s.post(x, 68, 104, 'oak', 3, 3)
    s.brace(9, 82, 20, 62, 'oak', 3); s.beam(5, 57, 84, 'oak', 2, 3); s.win(11, 88, 10, 11, 2, 2, 'oak', lit=True); s.win(29, 88, 10, 11, 2, 2, 'oak', lit=False); s.shutters(29, 88, 10, 11, 'oak', sw=3, left='hung'); s.vl(24, 86, 104, 'oak', 3); s.vl(25, 86, 104, 'oak', 5)
    s.wall(s.box(8, 104, 57, 143), 'moor', 'rubble', 2, right=0); s.jetty(3, 57, 102, 'oak', 8, 4, 4); s.sb(50, 60, 57, 143, 1)
    s.foot(8, 57, 138, 143, 'moor', 2); gates(s, 30, 114, 21, 30, 'oak', arch=8, frame='stone', t=3); s.lampion(24, 114)
    # bines on a string, up the corner
    s.vl(11, 106, 140, 'gold', 4); s.ivy(s.poly((9, 104), (14, 104), (16, 122), (14, 140), (8, 140), (8, 120)), 6, .7); s.dot('leaf', 0, (10, 110), (13, 116), (11, 122), (14, 128), (10, 134), (12, 107), (9, 118))
    for x, y in ((14, 130), (20, 132)): m = s.disc(x + 3, y + 6, 4, 6); s.fill(m, 'cream', 2); s.shade(m & (s.X > x + 3), 1); s.fill(s.edge(m, 0, 1) | s.edge(m, 1, 0), 'cream', 5); s.hl(x + 1, x + 5, y, 'wood', 3); s.dot('leaf', 2, (x + 2, y - 1), (x + 4, y - 1))
    # the kiln
    s.drum(64, 13, 78, 139, 'brick', 'brick', 2, bend=3); s.drum(64, 13.5, 136, 139, 'stone', 'plaster', 3, bend=3)
    s.cone(64, 16, 22, 82, 'orange', bend=4, ch=4, tw=5, kind='slate')
    for x in range(48, 80):
        z = (x + .5 - 64) / 16.0; y = 78 + int(round(4 * np.sqrt(max(0, 1 - z * z)))); s.dot('orange', 1 if z < .2 else 4, (x, y - 1)); s.dot('oak', 7, (x, y)); s.sb(x, y + 1, x, y + 4, 2) if abs(z) < .8 else None; s.sb(x, y + 5, x, y + 5, 1) if abs(z) < .8 else None
    # the cowl, tipped back out of the wind, and the fly that turns it
    s.fill(s.poly((59, 32), (69, 32), (75, 10), (68, 8)), 'white', 1); s.shade(s.poly((65, 32), (69, 32), (75, 10), (72, 9)), 2); s.fill(s.poly((59, 32), (62, 32), (66, 12), (64, 20)), 'dark', 6); s.ln(59, 32, 68, 8, 'white', 0); s.ln(69, 32, 75, 10, 'white', 5); s.hl(58, 70, 33, 'white', 0); s.hl(58, 70, 34, 'white', 5); s.b(56, 9, 68, 10, 'oak', 3); s.hl(56, 68, 9, 'oak', 1); s.fill(s.poly((52, 5), (57, 8), (57, 12), (52, 15)), 'red', 2)
    s.win(60, 96, 9, 10, 2, 2, 'grey', lit=True, sill='stone'); s.b(59, 94, 69, 95, 'rust', 3); s.b(59, 122, 69, 136, 'dark', 6); s.b(60, 128, 68, 136, 'lamp', 4); s.b(61, 131, 67, 136, 'lamp', 2); s.dot('lamp', 0, (63, 132), (65, 133)); s.hl(58, 70, 121, 'stone', 1); s.hl(58, 70, 122, 'stone', 5)
    s.outline(); return s


ALL = dict(wh_a=wh_a, wh_b=wh_b, wh_c=wh_c, wh_d=wh_d, wh_e=wh_e, wh_f=wh_f)
