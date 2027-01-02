"""The Lumen Spire, the Director's Office (983).
WHO BUILT IT   The first chairman of the Directorate, to look down from.
WHAT IT'S FOR  That.  It's Orin Vey's now and he's hardly ever in it.  He's more use on a beach.
THE BIG THING  The window.  It's the whole of one wall, and all of Lumen's in it, lit up, and you're level with the roofs.
THE PLAN       One long room, all window, with a little one on the front of it where Calla sits.  A table for fourteen.  He uses the end with the kettle on.
WHAT HE'S DONE TO IT   He's put the bookcase in front of the window, because it was the only wall he had.  And when the swell throws things up on the stones at Saltmere, he brings them home.  There are two tubs, and they've both got somebody in.
WHAT STAYED    The desk's (8..11,7), and the floor each side of it; the picture on the pier (9,2); the model (16,8); columns 10 and 13, which is the way everybody walks.
The same house as 185, 186, 198, 940, 951, 952 and 199."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural.indoors import *
W, H = 21, 14
f = plan(W, H)
box(f, 'o', 2, 3, 18, 9); box(f, 'c', 6, 10, 14, 11); box(f, 'c', 9, 12, 11, 12); box(f, 'c', 10, 13, 10, 13)
h = Sketch(W, H, 59, rock('chalk'), "0-13| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_dark')); h.wild[:] = False
papered(h, f, dict(o=('mahogany', ['fl_dark'], 3), c=('mahogany', ['fl_navy'], 3)), 'wl_mahogany')
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def solid(*at): h.raws.extend((2, x, y, 505) for x, y in at)
# ================================ THE WINDOW.  Night, and then the town, as much of it as you can see from a chair: three rows of every tower
NIGHT = 7465; PANE = [x for x in range(2, 19) if x not in (8, 9)]                                            # the pier's between the two halves of it, and his picture's on that
h.raws += [q for x in PANE for y in (0, 1, 2) for q in ((0, x, y, NIGHT), (1, x, y, 0), (2, x, y, 505))]
def tower(name, x, y, rows, cols):
    """these rows of it, and these columns, with its top left corner here"""
    S = K.STAMPS[name]
    for j, r in enumerate(rows):
        for i, c in enumerate(cols):
            t = max(S['layers'][z][r][c] for z in range(3))
            if t and x + i in PANE: h.raws.append((1, x + i, y + j, t))
tower('glass_tower', 2, 0, (5, 6, 7), (0, 1, 2, 3, 4)); tower('neo_tower', 10, 0, (0, 1, 2), (1, 2, 3, 4, 5)); tower('ap_gold', 14, 0, (3, 4, 5), (0, 1, 2, 3, 4))
# ---- the frame of it, and the rail you lean on
def bar(x, t):
    for y in (0, 1): h.raws.append((2, x, y, t))
    h.raws.extend([(0, x, 2, next(q[3] for q in reversed(h.raws) if q[:3] == (1, x, 2) and q[3])), (1, x, 2, t), (2, x, 2, 505)])
bar(5, 4516); bar(12, 4516); bar(16, 4517); h.raws += [(1, x, 3, 4394) for x in PANE]
# ================================ THE TABLE.  The chairs on the left are for other people
def desk(x, t, on=0, under=False): h.raws.extend([(0, x, 7, t), (1, x, 7, on), (2, x, 7, 505)] if under else [(1, x, 7, t), (2, x, 7, on or 505)])
desk(6, 15723); desk(7, 15713); desk(8, 15723, 15714); desk(9, 15713); desk(10, 15723, 2861, True); desk(11, 15725, 4846)
T('mn_chair_down', (6, 6), (7, 6)); T('mn_chair_up', (6, 8), (7, 8)); T('mn_chairR_down', (9, 5))
# ================================ THE TUBS, and the bookcase with its back to the view
P(('mn_books2', 3, 3), ('hb_tubs', 2, 5)); T('mn_umbrella', (4, 9)); T('hb_rope', (2, 9)); T('mn_portL', (9, 2)); T('mn_sconce', (8, 1))
# ================================ THE OTHER END.  The model, and what he hasn't unpacked
def rug(k, x0, y0, x1, y1): h.raws.extend((1, x, y, P1('mn_rug%s_%s' % (k, {(0, 0): 'c'}.get((a, b), ('n' if b < 0 else 's' if b else '') + ('w' if a < 0 else 'e' if a else ''))))) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) for a, b in [((x == x1) - (x == x0), (y == y1) - (y == y0))])
rug('B', 14, 6, 18, 9)
P(('lm_case', 15, 7), ('lm_viewer', 18, 3), ('mn_coat', 5, 3), ('mn_palm_big', 17, 6)); T('mn_trunk', (15, 4)); T('mn_hatboxes', (17, 5))
# ================================ CALLA'S
P(('mn_sideboard2', 6, 10), ('lm_rack', 8, 9), ('lm_plant', 14, 10)); T('mn_chair_up', (7, 11)); T('mn_orchid', (6, 11))
# ================================ who's here
L('CORSOLA', 3, 5, 'flies', [(3, 6)], face='down', why="came off the stones at Saltmere with a bit missing.  He changes the water himself")
L('SHELLDER', 2, 7, 'flies', [(2, 7)], face='right', why="the same swell.  It's going home on Thursday, and it's been told")
L('CORPHISH', 3, 9, face='up', why="got better in March.  It gets out every night and he puts it back")
L('WINGULL', 11, 3, 'sleeps', face='down', why="came in to see what was in the tubs")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
