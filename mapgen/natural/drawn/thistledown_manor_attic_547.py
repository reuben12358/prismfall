"""Thistledown Manor, the Attic (547).  The house below it is 546: the play's still on.
WHOSE          The company's.  Dame Rosamund's, if you ask her.
THIS MORNING   The second act.
WHAT SHE'D RATHER YOU DIDN'T SEE   It's the same audience.
THE SHAPE      The inside of the roof: one long gable, a short one across it where the stage is, and the hatch in the corner.
THE THING      A full house.  Every dust sheet in the attic's been sat in rows, facing the front.  There's a couple.  There's a family.  There's a tall one, in front, and nobody's sat behind him.  There's one who's come on his own, with a
               table and a candle, to write it up.  And one of them, at the back, wags.
WHO ELSE       The third footlight from the left's a Litwick."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural.indoors import *
W, H = 24, 16
f = plan(W, H)
box(f, 's', 12, 4, 20, 6)                                                                   # the stage
box(f, 'a', 7, 7, 21, 12); box(f, 'a', 2, 8, 6, 12); box(f, 'a', 3, 13, 5, 14)               # the house, and the hatch
def boards(x, j, n, left, right): return (4952 if not left else 4954 if not right else 4953) if j == 0 else (4936 if not left else 4938 if not right else 4937) if j == n - 1 else (4944 if not left else 4946 if not right else 4945)
h = Sketch(W, H, 59, rock('chalk'), "0-15| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_mauve')); h.wild[:] = False
papered(h, f, dict(s=('velvet', ['fl_oak'], 3), a=(boards, ['fl_mauve'], 3)), 'wl_frost')
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ================================ THE STAGE: packing-case boards, a curtain, and lights
T('mn_dt_cand', (12, 7), (13, 7), (15, 7), (18, 7), (20, 7)); T('mn_chairR_left', (20, 5)); T('mn_plinth', (14, 4))
# ================================ THE HOUSE.  You see them from behind: a chair, and who's in it
def sits(*at):
    """somebody in a seat: the back of the chair's on this square, and the rest of them's over it"""
    for x, y in at: T('mn_dch_up', (x, y)); T(24181, (x, y - 1))
sits((13, 9), (14, 9), (18, 9), (19, 9)); P(('mn_sheet_tall', 16, 7)); T('mn_dch_up', (16, 9))     # the couple, and the tall one
sits((12, 11), (13, 11), (18, 11), (19, 11), (20, 11)); T('mn_dch_up', (16, 11), (14, 11))         # the family; and nobody behind him
sits((7, 11)); T('mn_table_s', (8, 11)); T('mn_dt_cand', (8, 11))                 # the one who's come to write it up
# ================================ the band, which is a piano; the wardrobe, in the other gable; and the tea things
P(('mn_sheet_piano', 8, 7)); P(('mn_rail', 2, 7), ('mn_rail', 4, 7)); T('mn_trunk_open', (2, 10)); T('mn_trunk', (2, 11), (21, 8)); T('mn_hatboxes', (2, 9), (21, 9)); P(('mn_oculus', 8, 4)); T('mn_web_l', (7, 4), (2, 5)); T('mn_web_r', (21, 4), (20, 1)); P(('mn_books', 11, 5))
# ================================ who's here
L('LITWICK', 14, 7, 'flies', [(14, 7)], face='up', why="is the third footlight from the left.  It's been in the run for sixty years, and nobody's noticed")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
