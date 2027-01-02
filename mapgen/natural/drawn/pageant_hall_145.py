"""Pageant Hall (145), Saltmere.
WHOSE          Everybody's, from eight till eleven.  The back of it's the company's, all day.
THIS MORNING   Dress rehearsal.  The forest was still wet.
WHAT THEY'D RATHER YOU DIDN'T SEE   Whose city that is.  It was another play's. 
THE SHAPE      A stage, and the seats coming round it, and two rooms behind that nobody's ever tidied.  The band's got the corner by the steps, so there's less of that side.
THE THING      The set.  They've got three scenes and one stage, so every flat's up at once: the wood, the old capital on fire, and the throne room.  You can walk out of the fire into the trees.  The Mourner walks in through the city's own front door.
WHO ELSE       A Smeargle, who's doing the trees, and has the wrong green; an Aipom on the ropes; a Misdreavus who has the box for the season; and a Skwovet, who does the rows.
What the scene needs (play_ch2_lantern_pageant_dc): the boards clear from 15 to 21, rows 6 to 9, the way through the middle of the backdrop over 18, and the top of the middle aisle clear."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 38, 26
# the theatre's own sheet, tileset 54, and which square of its dark ring goes where
VELVET = {17: 2116, 1: 2132, 8: 2125, 10: 2123, 0: 2118, 2: 2119, 16: 2126, 18: 2127, 13: 2133, 11: 2131, 5: 2117, 3: 2115, 9: 2124, 14: 2124, 6: 2116, 15: 2132, 7: 2124, 22: 2124}
f = plan(W, H)
box(f, 's', 11, 6, 26, 9); box(f, 'w', 1, 3, 8, 9); box(f, 'w', 9, 7, 10, 8); box(f, 'e', 29, 3, 36, 7); box(f, 'e', 27, 7, 28, 8); box(f, 'e', 29, 8, 31, 9)
box(f, 't', 18, 10, 19, 10); box(f, 'a', 11, 11, 26, 12); box(f, 'a', 1, 13, 36, 23); box(f, 'a', 17, 24, 20, 24)
boards = lambda x, y: 673 + (x + 2 * y) % 3
def brick(x, y, j, n): return (2429, 2413)[j] + x % 2
def black(x, y, j, n): return (2672, 2664, 2664, 2656)[j] + x % 3
def house(x, y, j, n): return 2105 if 11 <= x <= 26 else (2148, 2140)[j]
h = Inside(W, H, 54, 1920); h.room(f, dict(s=(black, boards, 4), w=(brick, boards), e=(brick, boards), a=(house, 2597), t=(house, 2071)), VELVET)

# ================================ THE SET
# ---- the wood
h.rows(11, 2, (1728, 1729, 1730), (1736, 1737, 1738), (1744, 1745, 1746), (0, 1753, 0)); h.rows(13, 3, (1978, 1979, 1980), (1986, 1987, 1988), (1994, 1995, 1996))
h.rows(15, 3, (1973, 1974), (1981, 1982), (1989, 1990))
# ---- the city.  It was another play's: they've left the bit with the name on in the van
h.rows(17, 2, (2331, 2332, 2333, 2334), (2339, 2340, 2341, 2342), (2347, 2348, 2349, 2350), (2363, 2364, 2365, 2366))
# ---- the throne room
for i, x in enumerate((22, 23, 24)): h.floor(2605 + i, (x, 2)); h.floor(2613 + i, (x, 3)); h.floor(2621 + i, (x, 4))
h.rows(23, 4, (2667,), (2675,)); h.rows(25, 3, (2776, 2777), (2784, 2785), (2792, 2793))
# ---- the curtain, up; and tied back
h.rows(11, 2, (2704, 2705, 2706, 2704, 2705, 2706, 2704, 2705, 2706, 2704, 2705, 2706, 2704, 2705, 2706, 2706))

# ================================ THE HOUSE
def seats(y, a, b, back=False):
    """a row, from a to b, seen from behind"""
    h.at(2307 + y % 2, *[(x, y) for x in range(a, b + 1)]); h.at(2299, *[(x, y) for x in range(a, b + 1)])
    if back: h.at(2299, *[(x, y - 1) for x in range(a, b + 1)])
seats(14, 6, 15, True); seats(15, 4, 15); seats(16, 3, 15); seats(17, 3, 15)
seats(14, 22, 27, True); seats(15, 22, 28); seats(16, 22, 29); seats(17, 22, 30)
seats(19, 3, 15, True); seats(20, 3, 7); seats(20, 9, 15); h.at(1903, (8, 20)); seats(21, 3, 15); seats(22, 3, 15)
seats(19, 22, 34, True); seats(20, 22, 34); seats(21, 22, 34); seats(22, 22, 34)
for y in range(13, 25): h.rows(17, y, (2605, 2606, 2606, 2607) if y == 13 else (2621, 2622, 2622, 2623) if y == 24 else (2613, 2614, 2614, 2615))
# (the pot's where the roof comes in.  They've sold it twice as a seat)
# ---- the band, what there is of it
h.lay(2896, 3, 3, 32, 13); h.at(2827, (35, 15)); h.rows(31, 17, (2800, 2801, 2802)); h.shut((31, 17), (32, 17), (33, 17)); h.rows(36, 13, (464,), (472,))
# ---- the chandelier, which is new.  The rope isn't.  Nobody's sitting near it
h.at(2611, (18, 16), (18, 17), (18, 18)); h.rows(17, 19, (2608, 2619, 2610), (2616, 2617, 2618))
# ---- the box, and the bills
h.rows(2, 10, (2680, 0, 2682), (2688, 2689, 2690), (2696, 2697, 2698)); h.rows(8, 11, (2611,), (2619,)); h.rows(36, 11, (2611,), (2619,))
h.lay(2250, 3, 3, 27, 10); h.lay(2320, 3, 3, 32, 10)

# ================================ ROUND THE BACK, LEFT: props
h.lay(662, 2, 4, 2, 2); h.lay(1904, 3, 2, 4, 2)
h.lay(1286, 2, 3, 1, 7); h.at(1310, (3, 7), (5, 7)); h.rows(5, 8, (1712, 1713, 1714), (1720, 1721, 1722))
# ================================ ROUND THE BACK, RIGHT: his mirror, his couch; and Marguerite's, where the torn one is: a wood down one side and a throne room down the other
h.rows(30, 1, (1891, 1892), (1899, 1900), (1907, 1908)); h.lay(1915, 3, 2, 29, 5)
h.rows(33, 2, (1979, 1980), (1987, 1988), (1995, 1996))
for x, t in ((35, 2606), (36, 2607)): h.floor(t, (x, 2)); h.at(t + 8, (x, 3)); h.at(t + 16, (x, 4))
h.shut((33, 3), (34, 3), (35, 3), (36, 3), (33, 4), (34, 4), (35, 4), (36, 4)); h.at(2962, (35, 6)); h.at(2963, (36, 6)); h.at(2975, (36, 5))
# ================================ who's here
L = h.life
L('SMEARGLE', 14, 6, face='up', turns=False, why="doing the trees.  It's been told about the green")
L('AIPOM', 25, 2, 'flies', [(25, 2)], face='down', why="on the ropes.  It's pulled the wrong one twice and it's enjoying this")
L('MISDREAVUS', 3, 10, 'flies', [(3, 10)], face='right', why="has the box for the season.  Nobody's seen it pay")
L('SKWOVET', 30, 18, 'walks', [(23, 18)], face='left', why="does the rows, between the acts.  You'd be surprised what people drop")
if __name__ == '__main__': done(h)
