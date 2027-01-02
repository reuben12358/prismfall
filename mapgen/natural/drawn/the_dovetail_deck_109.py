"""The Dovetail, on deck (109).  The first place in the game.
WHOSE          Captain Edda's, and she'll tell you.
THIS MORNING   It's the last crossing there'll ever be, so everybody's brought everything.
THE SHAPE      It's the packet ferry you'll see alongside in a minute (map 100), and the same drawing of it: you're up on her top deck, with the saloon windows under your feet, her wheelhouse forward and her bow out past the end of the rail.
THE THING      Somebody's whole front room is on the foredeck, set out the way it was at home, rug and all, because that's how they know how to put it down.
ROUND THE REST The captain's chair and her knitting aft, where she can see who's leaving.  The lifeboat on its chocks, the hatch in front of it, and a Wattrel that's moved in behind it.  Luggage by the gate in the rail.
WHO ELSE       A Snubbull on the rug, whose rug it is.  A Lapras, keeping up.
Every square of her is off one real boat (TerribleJared's): her boards, rails, windows, wheelhouse and bow, laid out longer and wider."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 40, 24; P1 = K.P1
h = Sketch(W, H, 51, rock('chalk'), "0-23| 0", Canvas(W, H, '~').text(), {}, water=('auto', 'Ocean', 'rejuvenation'), ground=P1('deck_board'))
bit = lambda n, c, r: max(int(K.STAMPS[n]['layers'][z][r][c]) for z in range(3))
def ship(c, r, x, y, n='ferry'): h.raws.extend(((1, x, y, bit(n, c, r)), (2, x, y, 0)))
# ---- the rail along the top, and the one along the bottom
for x in range(4, 30):
    c = 6 + (x - 4) % 6; ship(c, 2, x, 4); ship(c, 3, x, 5); ship(c, 6, x, 15); ship(c, 7, x, 16)
# ---- the saloon under your feet, and her side: eleven squares of windows, twice, and four more
SALOON = [*range(6, 17), *range(6, 17), 6, 7, 8, 9]; SIDE = [*range(6, 17), *range(6, 17), 6, 7, 8, 8]
for i, x in enumerate(range(4, 30)):
    for r in (8, 9, 10): ship(SALOON[i], r, x, r + 9)
    for r in (11, 12): ship(SIDE[i], r, x, r + 9)
# ---- the stern: her own left-hand rail, and what you can see of the deck below
for r, y in ((2, 4), (3, 5), *((4, y) for y in range(6, 15)), (6, 15), (7, 16), (8, 17), (9, 18), (10, 19), (11, 20), (12, 21)): ship(5, r, 3, y)
for r, y in ((6, 15), (7, 16), (8, 17), (9, 18), (10, 19), (11, 20), (12, 21)): ship(0, r, 1, y); ship(1, 8 if r == 9 else r, 2, y)
# ---- forward: the right-hand rail, and the bow out beyond it
for r, y in ((0, 4), (1, 5), *((2, y) for y in range(6, 15)), (4, 15)): ship(0, r, 30, y, 'deck_e')
for r, y in ((7, 16), (8, 17), (9, 18), (10, 19), (11, 20), (12, 21)): ship(17, r, 30, y)
for c in range(18, 24):
    for r in range(5, 13): ship(c, r, c + 13, r + 9)
# ---- the deck itself, and the gate in the rail
h.raws += [(z, x, y, P1('deck_board') if z == 0 else 0) for x in range(4, 30) for y in range(6, 15) for z in (0, 1, 2)]
h.raws += [(0, 9, 15, P1('deck_board')), (1, 9, 15, 0)]; ship(4, 10, 9, 16)
h.wet[:] = True; h.wet[6:15, 4:30] = False; h.wet[15, 9] = False
def late(L, was=h.late):
    """what stands on her goes down after her"""
    was(L); sea = L[1, 0, 0]
    for z, x, y, t in h.raws:
        if z == 1 and h.wet[y, x] and (x, y) != (9, 15): L[0, y, x] = sea                               # the sea shows round the curve of her, not more deck
    for n, x, y in ON:
        S = K.STAMPS[n]
        for j in range(S['h']):
            for i in range(S['w']):
                t = bit(n, i, j)
                if t: z = 1 if not L[1, y + j, x + i] else 2; L[z, y + j, x + i] = t
h.late = late
ON = [('ferry_bridge', 20, 0),
      # the lifeboat and the hatch
      ('hb_boat1', 14, 8), ('mn_trap', 15, 10), ('hb_keg', 14, 10), ('hb_bollard1', 16, 10),
      # aft: the captain's
      ('mn_dch_right', 4, 8), ('mn_sideboard', 5, 7), ('hb_rope', 4, 6), ('hb_barrel2', 7, 6),
      # luggage
      ('mn_trunk', 4, 13), ('mn_hatboxes', 5, 13), ('mn_trunk', 5, 14), ('hb_washline', 8, 9), ('hb_boxes', 11, 13), ('wr_sacks', 4, 14), ('mn_trunk_open', 12, 14),
      # forward: the front room
      ('mn_rugG_nw', 19, 10), ('mn_rugG_n', 20, 10), ('mn_rugG_n', 21, 10), ('mn_rugG_ne', 22, 10), ('mn_rugG_sw', 19, 11), ('mn_rugG_s', 20, 11), ('mn_rugG_s', 21, 11), ('mn_rugG_se', 22, 11),
      ('mn_sofa', 20, 9), ('mn_books', 18, 9), ('mn_candelabra', 22, 8), ('mn_table_s', 22, 11), ('mn_chairR_left', 23, 10), ('lm_plant', 18, 11), ('mn_orchid', 20, 12),
      # the rest of it
      ('hb_rope', 27, 12), ('pf_logbench', 26, 6), ('hb_barrel2', 29, 13), ('lm_viewer', 29, 8), ('hb_bollard0', 28, 14)]
L = h.life
L('SNUBBULL', 20, 10, 'stands', [(21, 10)], face='down', why="is on its own rug, in front of its own sofa, and doesn't see what the fuss is about")
L('LAPRAS', 6, 2, 'swims', [(18, 2)], face='right', why='keeps up, for the company')
L('WINGULL', 26, 20, 'flies', [(33, 12)], face='right', why="has followed the chowder since Hollowmere")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
