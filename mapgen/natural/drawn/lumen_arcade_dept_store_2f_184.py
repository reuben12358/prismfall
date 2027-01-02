"""The Lumen Arcade, 2F (184).
WHOSE          The shop girls', really.  The manager never comes up.
THIS MORNING   Sold four hundred dolls before noon.
WHAT THEY'D RATHER YOU DIDN'T SEE   There's one left.  It's on the middle shelf, and everybody's pretending they haven't noticed.
THE SHAPE      A big floor with a corner of it walled off for the cafe, because that's the corner with the view.
THE THING      The cafe's chairs.  They were bolted down facing the shop, so you'd look at the shop.  Somebody's unbolted them.  Now they're all up against the window, and the tables are where they were, with nobody at them.
WHO ELSE       A Skwovet who does the crumbs.  A Wynaut somebody bought this morning and has put down for a minute."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 21, 15
f = plan(W, H)
box(f, 's', 1, 2, 19, 5); box(f, 's', 19, 1, 19, 1); box(f, 's', 1, 6, 11, 7); box(f, 's', 9, 8, 11, 12)                # the shop
box(f, 'd', 2, 8, 8, 12)                                                                    # the dolls
box(f, 'k', 12, 9, 19, 13)                                                                  # the cafe
h = Inside(W, H); h.room(f, dict(s=(WHITEPANEL, 498), d=(WHITEPANEL, 518), k=(BLUEPANEL, 512, 3)), SLATE)
# ================================ THE WEST COUNTER: what you put in a case, or in a bag, or in a hurry
h.lay(7224, 4, 3, 3, 2); h.rows(1, 0, (7080, 7081), (7088, 7089), (7096, 7097)); h.lay(2776, 3, 2, 8, 4); h.rows(4, 0, (2024, 2025, 2026), (2032, 2033, 2034))
# ================================ THE BOARD
h.lay(5795, 3, 2, 9, 0)
# ================================ THE EAST COUNTER: what you give it if it's poorly
h.lay(7224, 4, 3, 14, 2); h.lay(2748, 2, 3, 12, 0); h.lay(2758, 2, 2, 7, 0)
h.rows(19, 0, (7423,), (7431,), (7439,))
# ================================ THE DOLLS.  Or the shelves, anyway
for x in (2, 4, 6): h.lay(4048, 2, 3, x, 8)
h.rows(5, 8, (4414,), (4422,))
h.at(2276, (2, 12)); h.at(2277, (3, 12))
# ================================ THE CAFE
h.lay(5816, 3, 2, 14, 7); h.lay(5816, 3, 2, 17, 7)
h.rows(13, 10, (7227,), (7235,), (7243,)); h.rows(11, 9, (2763,), (2771,), (2779,), (2787,))
h.at(3410, *[(x, 9) for x in (14, 15, 16, 17, 18, 19)], (15, 10), (16, 10), (18, 10))
for x in (15, 18): h.rows(x, 11, (2689, 2690), (2697, 2698))
h.at(4541, (15, 11))
h.life('SKWOVET', 19, 13, face='left', why="does the crumbs.  It's hardly had to move since they shifted the chairs")
h.life('WYNAUT', 9, 9, face='down', why="was bought at ten past nine and put down for a minute")
if __name__ == '__main__': done(h)
