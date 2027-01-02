"""The Lumen Apartment (189).
WHOSE          A retired airship pilot's.  Forty years on the Skyreach run, and then they gave him a flat.
THIS MORNING   Up at four.  Checked the gauges.  They say what they said yesterday.
WHAT HE'D RATHER YOU DIDN'T SEE   He's got another room.
THE SHAPE      A good flat, with nothing in it.
THE THING      He lives in one corner, as long and as wide as the gondola was: bunk, stove, chair, window, all in reach.  He's put the rail up.  It's the real one; he bought it when they broke her up.
WHO ELSE       His navigator, who's a Noctowl, and has been on the rail since they landed."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 19, 12
f = plan(W, H)
box(f, 'b', 2, 4, 11, 9); box(f, 'b', 12, 6, 12, 6); box(f, 'b', 13, 4, 16, 9)               # the room, a doorway, and the other room
h = Inside(W, H); h.room(f, dict(b=(BEIGE, 505)), BEIGE)
# ================================ THE GONDOLA
for x in range(2, 10):
    for y in (4, 5): h.floor(512, (x, y))
h.lay(4142, 2, 3, 2, 3)                                                                     # the bunk
h.rows(5, 3, (2470,), (2478,)); h.at(2028, (4, 2)); h.at(2029, (5, 2)); h.at(3222, (3, 2))      # the stove, and the gauges
h.lay(2107, 5, 2, 6, 2); h.lay(2512, 2, 2, 7, 3); h.at(3016, (8, 4)); h.rows(7, 4, (2554,), (2562,)); h.rows(9, 3, (3295,), (3303,))    # the window, the wheel, the chair, the charts
h.at(3091, (2, 6)); h.at(3092, (3, 6)); h.at(3094, (4, 6)); h.at(3091, (6, 6)); h.at(3092, (7, 6)); h.at(3093, (8, 6)); h.at(3094, (9, 6)); h.at(3086, (9, 5))    # the rail, and the way out
# ================================ THE REST OF IT
h.lay(408, 3, 1, 5, 9); h.at(7501, (4, 9)); h.at(2276, (15, 4)); h.at(2277, (16, 4)); h.at(2254, (13, 4))
h.life('NOCTOWL', 8, 6, 'flies', [(8, 6)], face='up', turns=False, why="is the navigator.  It's been on that rail since they landed, and it's still looking where they're going")
if __name__ == '__main__': done(h)
