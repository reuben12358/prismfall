"""The Dovetail, on deck (109).
WHOSE          Captain Morrow's.  Thirty-one years.  She'll tell you about the rail.
THIS MORNING   It's the last crossing there'll be, so everybody's brought everything.
WHAT SHE'D RATHER YOU DIDN'T SEE   The knitting.
THE SHAPE      A boat: blunt at the back, where she stands, and sharp at the front, where you'd look from.  There's a deckhouse in the middle to walk round.
THE THING      Somebody's kitchen.  All of it, set down on the foredeck the way it stood at home, with the kettle on, and the sea going past the sink.
WHO ELSE       A Lapras, alongside.  They like the company."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 34, 22
SEA = 48
f = plan(W, H)
for y, a, b in ((6, 4, 21), (7, 4, 24), (8, 3, 26), (9, 3, 28), (10, 3, 29), (11, 3, 28), (12, 3, 28), (13, 4, 26), (14, 4, 22)): box(f, 'd', a, y, b, y)
h = Inside(W, H); h.f = f; h.open = f != ' '; h.base[0] = SEA; h.base[0][h.open] = 512
# ---- the rail, which goes where the deck stops, and the side of her under it
RAIL = {(0, 1, 0, 0): 4337, (1, 0, 0, 0): 4353, (0, 0, 0, 1): 4267, (0, 0, 1, 0): 4269, (0, 1, 0, 1): 4339, (0, 1, 1, 0): 4341, (1, 0, 0, 1): 4331, (1, 0, 1, 0): 4333}
TURN = ((1, 1, 4312), (-1, 1, 4362), (1, -1, 4304), (-1, -1, 4381))
on = lambda x, y: 0 <= x < W and 0 <= y < H and bool(h.open[y, x])
for y in range(3, 17):
    for x in range(1, 32):
        if on(x, y): continue
        side = (int(on(x, y - 1)), int(on(x, y + 1)), int(on(x - 1, y)), int(on(x + 1, y)))
        t = RAIL.get(side) or next((t for a, b, t in TURN if on(x + a, y + b)), None)
        if t: h.at(t, (x, y))
        if on(x, y - 1): h.base[0, y, x] = BOARDS + 20
        elif y > 1 and on(x, y - 2) and not on(x, y - 1): h.base[0, y, x] = BOARDS + 28
# ---- the gangway: a gap in the rail, and four boards
h.ops = [o for o in h.ops if o[:2] not in ((8, 15), (9, 15), (10, 15))]; h.open[15, 9] = True
h.rows(8, 15, (4267, 4268, 4269), (4267, 4268, 4269), (4283, 4284, 4285)); h.lay(2195, 2, 1, 14, 16)
# ---- the deckhouse, with the way down in it
for i in range(3): h.at(WHITEPANEL + 3 + i, (14 + i, 7)); h.at(WHITEPANEL + 11 + i, (14 + i, 8)); h.at(WHITEPANEL + 19 + i, (14 + i, 9))
h.at(WHITEPANEL + 27, (14, 10)); h.at(WHITEPANEL + 29, (16, 10)); h.floor(472, (15, 10))
h.rows(14, 9, (2075, 2076, 2077), (2083, 0, 2085))
# ---- the mast
h.rows(9, 1, (3726,), (3726,), (3726,), (3726,), (3726,), (3726,), (3726,)); h.rows(9, 7, (3667,), (3675,)); h.rows(8, 2, (4443, 4444, 4445)); h.at(3664, (8, 8), (9, 6)); h.shut((9, 6))
# ---- hers: the wheel, the chair, and that isn't rope, it's wool
h.rows(5, 8, (4492,), (4500,)); h.at(3016, (5, 8)); h.rows(4, 8, (3508,), (3516,)); h.at(3664, (3, 9))
h.at(4790, (12, 5)); h.open[2, 9] = True                                            # the yard's on the mast there, three things deep, and nobody climbs it
# ---- the kitchen
h.lay(3504, 4, 2, 19, 11); h.at(2483, (20, 11)); h.lay(3466, 2, 2, 20, 13); h.rows(19, 13, (3508,), (3516,)); h.lay(3632, 2, 3, 23, 10); h.rows(18, 11, (2287,), (2295,))
# ---- what everybody else has brought
h.lay(7486, 2, 2, 17, 9); h.at(5580, (13, 10), (19, 10)); h.lay(4826, 2, 2, 4, 13); h.rows(6, 13, (4822,), (4830,)); h.at(5580, (25, 12))
h.lay(7875, 3, 2, 11, 13); h.shut((11, 14), (12, 14), (13, 14)); h.lay(7875, 3, 2, 19, 5); h.shut((19, 6), (20, 6), (21, 6))
h.at(3664, (27, 12), (28, 9)); h.lay(4118, 2, 2, 22, 6)
h.life('LAPRAS', 7, 3, 'swims', [(17, 3)], face='right', why="alongside.  They like the company.  This one's come every crossing for thirty-one years")
h.life('WINGULL', 2, 15, 'flies', [(1, 11), (2, 17), (6, 19), (2, 15)], face='right', why="after the galley slops")
if __name__ == '__main__': done(h)
