"""Lower Crownhaven, the Pilgrims' Quarter (497).
What it is: the hole in the city wall.  The stone ran out before they got round to this corner, and people moved into the gap; and on the night the glass came down they hung lanterns in it, so that anybody outside could find
the way home, and they've hung them out every night since.
The big thing: that gap.  The great white wall comes in from the north and just stops, five courses high, with the last blocks lying where they were put down; it starts again along the bottom; and in between there's a ledge,
some grass, and nothing at all to stop the wind.
Who lives here: whoever came for one night ten years ago and stayed.  They feed anybody.
What it's built of: the wall.  That's where the rest of it went.  Every pale stone in the quarter (mz) was cut for the gap and carried a hundred yards the wrong way, and nobody at the Chancery has ever been told; what they
couldn't do in stone they did in whatever came (dp).  It's why the houses are so much better than the people in them can afford.
Its one building: the Pilgrim Aid House with the big blue roof (sh_hospital), which is the only one the city paid for.
The small places: the soup queue, out of the door, along the street and down the steps; the candles at the end of the ledge; the tents of those the hostels had no room for; the washing.
Heights: 0 outside, 4 the court and the ledge, 6 the street along the top, 9 the city."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
class Town(Sketch):
    """the paving goes on under whatever stands on it, instead of turf"""
    def late(self, L):
        a = themes.TINT['street_pale'][0]
        for y, x in np.argwhere(self.c == '_'):
            if L[1, y, x] == a or L[1, y, x] >= a + 48 and L[1, y, x] < a + 51: L[1, y, x], L[0, y, x] = 0, L[1, y, x]
            elif L[0, y, x] < 28400: L[0, y, x] = a
        cob = RC.vauto('pf', 'Saltmere Cobbles', 0)
        for y, x in np.argwhere((self.c == '+') | (self.c == '_') & (L[0] >= 384) & (L[0] < 28400)):
            if self.c[y, x] == '+': L[0, y, x] = cob
            if cob <= L[1, y, x] < cob + 48: L[1, y, x] = 0
        super().late(L)
d = Canvas(44, 32, '+')
# ---- the ledge: turf, and the way people have worn across it
d.area('.', (-1, 16), (4, 16), (4, 23), (9, 24), (13, 25), (15, 27), (15, 29), (14, 32), (-1, 32)); d.run('=', 2, (12, 23), (11, 26), (8, 27), (6, 27))
# ---- the way in from the strangers' street, as far as the well; and the top street
d.run('_', 3, (47, 16), (38, 16), (33, 17), (27, 17), (23, 16)); d.run('_', 2, (47, 11), (29, 11), (24, 12), (14, 12), (12, 11), (5, 11))
d.area('.', (38, 20), (44, 20), (44, 23), (43, 27), (38, 27), (37, 23))                                       # the annex's beans
COVER = d.text() + '''
22| 39 hhhhh
24| 39 hhhh
'''
h = Town(44, 32, 55, rock('chalk'), "0-31| 0", COVER, {}, water=('auto', 'Ocean', 'rejuvenation'), roads=[('street', 'pale'), ('auto', 'DirtDark', 'rejuvenation'), ('auto', 'Saltmere Cobbles', 'pf')], steps='chalk')
# ---- the ledge, and how it ends
edge(h, 4, (0, 16), (1, 17), (2, 19), (3, 26), (4, 29), (14, 31)); edge(h, 3, (0, 17), (1, 19), (2, 26), (3, 29), (4, 30), (13, 31)); edge(h, 2, (0, 19), (1, 26), (2, 29), (3, 30), (4, 31)); edge(h, 1, (0, 26), (1, 29), (2, 30), (3, 31))
# ---- the top street, and the city over it
edge(h, 6, (0, 12), (18, 13), (27, 12), (39, 13)); edge(h, 5, (0, 13), (17, 14), (28, 13), (38, 14))
edge(h, 9, (0, 1), (13, 0), (31, 1)); edge(h, 8, (0, 2), (14, 1), (30, 2)); edge(h, 7, (0, 3), (15, 2), (29, 3))
h.ridges = True; h.settle()
for x, y, w, n in ((21, 13, 3, 2), (12, 12, 2, 2), (36, 12, 2, 2)): h.flight(x, y, w, n, 'chalk')
h.c[(h.c == '.') & (d.g != '.') & (d.g != '=')] = '+'                                                            # a road that's been squared up to its steps leaves cobbles, not turf
P1, PALE = K.P1, themes.TINT['street_pale'][0]; h.raws += [(0, x, y, PALE) for (x, y), k in h.roles().items() if h.ht[y, x] > 4]
# ---- the wall: you look down on the walk along the top of it; its edge on the town side; and how high it is where it stops, five courses, in two goes
h.raws += [(0, x, y, PALE) for x in range(5) for y in range(0, 12)]
for y in range(0, 11): h.bit('stw_wall_v', 0, 0, (4, y))
def course(x0, x1, y, rows=(0, 1, 1, 1, 2)):
    for x in range(x0, x1 + 1):
        for j, r in enumerate(rows): h.raws += [(0, x, y + j, PALE), (1, x, y + j, max(K.STAMPS['stw_wall_e' if x == x1 else 'stw_wall_m']['layers'][z][r][0] for z in range(3))), (2, x, y + j, 0)]
course(2, 4, 11); course(0, 1, 12)
for x in range(15, 44): h.raws += [(0, x, 31, PALE)]; h.bit('stw_wall_w' if x == 15 else 'stw_wall_m', 0, 0, (x, 31))
# ---- the houses, each by its door: a terrace along the top with its back to the city, and the ones in the court
def street(*who):
    for n, x, y in who: h.house(n, x, y)
street(('mz2', 7, 9), ('mz5', 13, 9), ('dp68', 18, 9), ('mz0', 25, 9), ('dp63', 31, 9), ('sh_hospital', 37, 9), ('mz3', 42, 9))      # the boarding house, the lantern-mender, the kitchen; the masons' row; the weavers; the Aid House
street(('mz3', 6, 23), ('dp88', 11, 22), ('dp82', 33, 26), ('mz5', 18, 28), ('mz8', 25, 28), ('mz3', 41, 28))                       # the one with the paper star, the cobbler; the hostel; the cottage, the washhouse, the annex
SIGNS = {'Pilgrim Boarding House': (7, 9), 'Lantern-Mender Flat': (13, 9), 'Pilgrim Shelter and Soup Kitchen': (18, 9), 'Weaver Lodging': (31, 9), 'Pilgrim Aid House': (37, 9), 'Cobbler Cottage': (11, 22), 'Pilgrim Hostel E': (33, 26), 'Lantern Hall Annex': (41, 28)}
h.knock = [(25, 9), (6, 23), (18, 28), (25, 28), *SIGNS.values()]                                   # a door with only its plate to read is a shut door
def put(*t):
    for n, x, y in t: h.put(n, x, y)
# ---- what was left over: one course of the next length, set out on the ground, and the last of the blocks.  One's by the well, and the mason has it to lean on
put(('stw_wall_ruin', 5, 14), ('stw_rubble', 4, 16), ('stw_post_square', 25, 19), ('stw_rubble', 9, 15), ('stw_rubble', 14, 29))
# ---- the lanterns in the gap: seven of them, along the edge, and nothing past them
put(*(('pf_lantern', x, y - 2) for x, y in ((2, 10), (3, 16), (4, 18), (5, 25), (10, 28), (12, 28), (14, 28))))
# ---- the shrine at the end of the ledge, and everybody's candle
put(('pf_shrine', 5, 26)); h.tile('cr_yellow_c', (6, 25), (7, 25), (8, 26), (9, 28), (11, 28))
# ---- the kitchen, the vegetables, the well
put(('hb_tables', 26, 10), ('pf_well', 21, 18), ('gl_lamp', 20, 14), ('gl_lamp', 24, 14), ('gl_lamp', 38, 13), ('gl_lamp', 15, 26), ('fw_wood', 11, 10), ('hb_crates4', 33, 10), ('gl_lamp', 32, 18))
# ---- those the hostels had no room for
put(('wr_tent_r', 15, 15), ('wr_tent_w', 18, 19), ('wr_tent_b', 28, 18), ('wr_tent_bone', 13, 24), ('wr_firering', 16, 22), ('pf_logbench', 16, 24), ('hb_tables', 26, 22), ('hb_tables', 29, 22), ('hb_keg', 27, 21), ('hb_boxes', 30, 18), ('hb_barrel2', 31, 18))
# ---- the washhouse, its yard, and what's strung from one window to the next
put(('hb_washline', 21, 22), ('hb_washline', 28, 24), ('hb_washline', 20, 29), ('hb_barrel2', 22, 26), ('hb_barrels', 29, 27), ('pf_signpost', 36, 18), ('hb_crates4', 40, 13), ('pf_wagon', 36, 28), ('hb_barrel2', 38, 24), ('hb_washline', 39, 20), ('hb_shed', 42, 20)); h.put('pf_p_laundry', 21, 6, base=90); h.put('pf_p_laundry', 28, 7, base=90)
for n, x, y in (('pf_lstring0', 11, 8), ('pf_lstring1', 29, 19)): h.put(n, x, y, base=90)
# ---- who's here
L = h.life
for who, x, y, f, w in (('SWINUB', 20, 11, 'left', "is next: came down with the Isenmar people, and it's the smell"), ('NUMEL', 21, 12, 'left', 'came with an Ashkaar family; it could walk past the Swinub and has not thought of it'), ('BUNNELBY', 21, 13, 'up', 'is from Elowen, and is holding a place for six'),
                        ('CROAGUNK', 21, 14, 'up', 'is from Nadir, and has its own bowl'), ('TRAPINCH', 21, 15, 'up', "is from Ossaria, and will have it cold if they've got it"), ('PACHIRISU', 20, 16, 'right', 'is from Zenith, and this is its second time round'), ('SLAKOTH', 19, 16, 'right', 'is last, and does not mind')): L(who, x, y, 'stands', face=f, why=w)
L('KRABBY', 30, 11, 'stands', face='left', why='chops the carrots; nobody taught it'); L('VULPIX', 11, 27, 'stands', face='left', why='goes along and lights the ones the wind has had'); L('EEVEE', 5, 24, 'stands', face='right', why="was the granddaughter's, and sits on her step at the time she used to come in", turns=False)
L('GOLETT', 7, 16, 'stands', face='left', why='was laying the wall; it is still waiting for somebody to pass it the next block', turns=False); L('NOCTOWL', 3, 9, 'stands', face='left', why='sits by the first lantern and looks out for people, all night')
L('QUAXWELL', 21, 24, 'stands', face='down', why='does the sheets, very fast and extremely well, and hopes it is being watched'); L('KOMALA', 34, 29, 'sleeps', why='has the cot by the door of the annex; it has had it ten years and nobody has ever seen it awake')
L('SKITTY', 18, 22, 'sleeps', why='sleeps by whichever tent has the fire'); L('MUDBRAY', 41, 11, 'stands', face='left', why='brings the blankets round to the Aid House, and has one on')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
