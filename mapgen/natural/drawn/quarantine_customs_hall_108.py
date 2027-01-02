"""The Quarantine Customs Hall (108), Ferrow's Landing.
WHOSE          Half of it's a customs man's, who's stopped bothering.  The other half's the Directorate's, since the spring, and they had that half scrubbed.
THIS MORNING   He opened a drawer, looked in it, and shut it again.
WHAT HE'D RATHER YOU DIDN'T SEE   The desk.  He knows it's under there.
THE SHAPE      A brick shed on the quay.  You can see exactly where the scrubbing stopped.
THE THING      The queue.  There's rope out for two hundred people, back and forth, the way the book says.  There's nobody in it.  There's a shelf for what people declare, as well.
WHO ELSE       A Porygon the Directorate sent to count the queue.  (The two mice, and whoever's in the crate, are the story's.)"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 25, 19
WAIVE = ((6, 5), (7, 6))                                                                    # the crate and the grant machine: one square each of a bigger thing.  Both stand here whole, whether their page is on or not, and you can get at both
f = plan(W, H)
box(f, 'c', 3, 5, 13, 15); box(f, 'd', 14, 6, 20, 12)                                       # customs; the Directorate
h = Inside(W, H); h.room(f, dict(c=(REDBRICK, 497), d=(WHITEPANEL, 483)), REDBRICK)
def rope(y, *posts):
    """a rope from post to post along row y; you can walk behind the tops of them"""
    for a, b in zip(posts, posts[1:]):
        h.at(3964, (a, y)); h.at(3965, (b, y)); h.at(3962, *[(x, y) for x in range(a + 1, b)])
    h.at(3952, *[(x, y - 1) for x in posts])
# ---- the queue
rope(13, 3, 5, 7, 9, 11)
rope(11, 5, 7, 9, 11)
h.lay(408, 3, 1, 11, 15)
# ---- the crate nobody's come for, and the machine that came with the grant.  Both are drawn here whole; the story lays its own square over one square of each
h.lay(4160, 2, 3, 6, 4); h.lay(4779, 3, 2, 7, 5)
# ---- his desk, and where he puts things.  The queue comes out at the overflow
h.lay(5795, 3, 2, 3, 3); h.lay(4640, 2, 2, 3, 5); h.lay(5694, 2, 2, 3, 7); h.lay(3958, 2, 2, 3, 7); h.lay(3958, 2, 2, 3, 9)
h.rows(10, 4, (6326, 6326), (6334, 6334))
h.lay(4056, 2, 2, 12, 4); h.lay(2195, 2, 1, 12, 3)                                          # Declared Goods
# ---- the scrubbed half
h.lay(3720, 3, 2, 15, 4); h.lay(2792, 2, 2, 18, 5); h.rows(20, 4, (2795,), (2803,), (2811,))
h.lay(7520, 3, 4, 18, 8); h.lay(2808, 2, 2, 15, 11); h.at(3174, (15, 12)); h.at(3175, (16, 12))
h.life('PORYGON', 13, 10, face='left', turns=False, why="was sent to count the queue.  It's on nought.  It's been right every day")
if __name__ == '__main__': done(h)
