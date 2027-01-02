"""The Weavers' Guildhall (123), Briarwick.
WHOSE          The guild's.  Hett's minding it.  Old Mother Loom ran it for forty years, and she's dead.
THIS MORNING   Hett swept round it.
WHAT THEY'D RATHER YOU DIDN'T SEE   There's nobody in charge.
THE SHAPE      The inside of a big tree: fat at the roots, and the door's between two of them.  The Warden's loft is up where it forks.
THE THING      The cloth.  Only the head of the guild cuts the cloth.  There isn't one, so nobody has.  It's come off the loom, down the hall, round the corner, and it's started on the stairs.
UPSTAIRS       Her gran's desk, with the ledger on it.  Hers is a packing case.  She's never unpacked.
WHO ELSE       The ones who do the work, and two cocoons that weren't counted, because nobody's been up to look."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural.indoors import *
W, H = 41, 18
WAIVE = ((17, 12),)                                                                          # the loft manager: a thing with no picture that looks after Tamsin.  It sits in the wall
f = plan(W, H)
# ---- the hall: a row at a time, because a tree isn't square
for y, a, b in ((5, 6, 13), (6, 3, 17), (7, 3, 17), (8, 3, 18), (9, 2, 18), (10, 2, 18), (11, 2, 18), (12, 2, 17), (13, 3, 6), (13, 8, 13), (13, 14, 16), (14, 4, 5), (14, 8, 12)): f[y, a:b + 1] = 'h'
# ---- the loft, where the tree forks
for y, a, b in ((5, 28, 31), (6, 26, 32), (7, 26, 33), (8, 26, 33), (9, 24, 32), (10, 24, 30), (11, 27, 29)): f[y, a:b + 1] = 'l'
def bark(x, j, n, left, right): return (4952 if not left else 4954 if not right else 4953) if j == 0 else (4936 if not left else 4938 if not right else 4937) if j == n - 1 else (4944 if not left else 4946 if not right else 4945)
h = Sketch(W, H, 59, rock('chalk'), "0-17| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_oak')); h.wild[:] = False
papered(h, f, dict(h=(bark, ['fl_oak'], 4), l=(bark, ['fl_plank'], 3)), 'wl_mahogany')
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def cloth(*at):
    """a piece of it: which bit of the weave goes on which square"""
    for k, x, y in at: h.raws.append((1, x, y, P1('mn_rugB_' + k)))
bit3 = lambda n, c, r: max(int(K.STAMPS[n]['layers'][z][r][c]) for z in range(3))
# ================================ the stairs, and the way down at the other end of them
for j in range(4):
    for i in range(3): h.raws.append((0, 15 + i, 2 + j, bit3('pf_stairs_plank', i, j)))
for j in (0, 1): h.raws += [(0, 24, 9 + j, bit3('pf_stairs_plank', 0, j)), (0, 25, 9 + j, bit3('pf_stairs_plank', 2, j))]
# ================================ THE CLOTH.  Off her loom, down the hall, round the corner, and up
P(('pf_p_loom', 9, 4))
cloth(('w', 9, 6), ('e', 10, 6), ('w', 9, 7), ('e', 10, 7), ('w', 9, 8), ('c', 10, 8), ('sw', 9, 9), ('s', 10, 9))
cloth(*[('n', x, 8) for x in (11, 12, 13, 14)], *[('s', x, 9) for x in (11, 12, 13, 14)], ('c', 15, 8), ('e', 16, 8), ('s', 15, 9), ('se', 16, 9), ('w', 15, 7), ('e', 16, 7), ('w', 15, 6), ('e', 16, 6))
cloth(('w', 15, 5), ('e', 16, 5), ('nw', 15, 4), ('ne', 16, 4))
# ================================ the rest of the work
P(('wr_tally', 3, 4)); P(('mn_rail', 2, 10)); P(('mn_rail', 3, 7)); P(('pf_p_loom', 5, 9)); P(('pf_p_loom', 12, 4)); P(('pf_p_loom', 14, 11))
T(5147, (7, 11), (15, 13)); T('pf_p_vat_y', (16, 13)); T('pf_p_vat_b', (18, 11)); T('pf_p_vat_r', (18, 10)); P(('hb_boxes2', 12, 12)); P(('pf_p_silk', 4, 13)); T('pf_p_silk1', (5, 14))
T('mn_sconce', (8, 3), (11, 3)); T('cv_window', (7, 2), (12, 2)); T('cv_shelf', (18, 8)); T('cv_fung0', (17, 12)); T('cv_fung1', (3, 13))
# ================================ THE LOFT.  Hers is the packing case
P(('mn_window', 29, 3)); [T(bit('mn_console', i, 0), (27 + i, 6)) for i in (0, 1)]; T(2869, (27, 6)); T('mn_chair_down', (26, 6))
T('lm_junk3', (31, 6)); T('mn_dt_cand', (31, 6)); P(('sh_crates', 32, 7)); T('mn_trunk', (29, 11)); P(('pf_p_strand_w', 31, 4)); P(('pf_p_strand_w', 28, 4))
# ================================ who's here
L('SEWADDLE', 16, 4, 'flies', [(16, 4)], face='down', why="has had a bit off the end.  It's the only one who's dared")
L('SWADLOON', 13, 8, 'sleeps', face='left', why="it's silk, and it's the length of the room, and nobody's using it")
L('LEAVANNY', 7, 9, face='left', why="has gone on weaving.  Nobody's told it to stop, and nobody's told it what for")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
