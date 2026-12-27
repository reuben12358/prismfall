"""natural/plan.py - every map the redraw looks after: its country, and what's special about it.

    python3 -I natural/plan.py [ids | all] [--write] [--out DIR] [--scale 0.5]

--write puts the new ground in mapgen/data/raw/NNN.npy, and the tileset in the map's spec if it changed (build.py does the rest); without it
you only get pictures. A map is always redrawn from the ground it had before the redraw, taken out of git (BEFORE), so it can be done as
often as you like. Once a map is drawn, its raw file is the truth: hand edits to it stay until somebody runs this again for that map."""
import argparse
import multiprocessing as mp
import os
import sys
import traceback

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for p in (HERE, os.path.join(HERE, 'layouts')):
    if p not in sys.path: sys.path.insert(0, p)

BEFORE = '1ed9fb4d'                                    # the last commit with the old ground


def base():
    """the old built maps, out of git"""
    import subprocess
    import tempfile
    d = os.path.join(tempfile.gettempdir(), 'prismfall_before_' + BEFORE)
    if not os.path.isdir(os.path.join(d, 'maps_out', 'Data')):
        os.makedirs(d, exist_ok=True); p = subprocess.Popen(['git', '-C', os.path.dirname(HERE), 'archive', BEFORE, 'maps_out'], stdout=subprocess.PIPE); subprocess.check_call(['tar', 'x', '-C', d], stdin=p.stdout)
    return os.path.join(d, 'maps_out')


F = dict(follow=True, open=1.35)                       # an early road: keep its bends, its river and its meadows
P = {
    # ---- Elowen and the coast
    520: ('meadow', dict(F, beach=True)), 521: ('meadow', F), 524: ('silk', dict(F, open=1.6)), 525: ('silk', dict(tidy=True, exact=True)), 529: ('silk', dict(F, open=1.5)),
    527: ('coast', dict(tidy=True)), 528: ('coast', dict(tidy=True)), 541: ('marsh', dict(tidy=True)), 540: ('meadow', F), 552: ('meadow', dict(F, plaza=[(33, 56, 44, 66)], join=[(11, 56, 13, 58)])), 566: ('oakwood', F),
    # ---- the north
    593: ('lamplit', dict(tidy=True)), 594: ('meadow', dict(tidy=True)), 100: ('coast', dict(tidy=True)), 120: ('oakwood', dict(tidy=True)),
    560: ('snow', F), 561: ('spruce', F), 562: ('spruce', dict(tidy=True, exact=True)), 563: ('spruce', dict(F, open=1.5)), 577: ('snow', F), 578: ('spruce', dict(F, open=1.2)), 579: ('spruce', F), 580: ('snow', F), 581: ('snow', F),
    592: ('snow', {}), 701: ('spruce', dict(keep=['elder'])), 712: ('snow', {}), 720: ('snow', {}), 721: ('snow', {}), 728: ('snow', {}),
    # ---- Lumen country
    595: ('oakwood', F),
    # ---- the dry south
    600: ('desert', dict(bank=0.4)), 601: ('desert', {}), 612: ('desert', dict(join=[(101, 42, 106, 43)], leaks=['West to Candle Down', 'East to The Brass Dunes'])), 613: ('desert', {}), 620: ('desert', {}), 628: ('desert', dict(keep=['^cr_'])), 
    632: ('autumn', dict(plaza=[(24, 16, 49, 40)], keep=['fw_stone', 'nr_col', 'roadstone'], clear=[(25, 17, 48, 38)])), 621: ('canyon', {}), 641: ('sallow', {}), 633: ('marsh', {}), 640: ('marsh', {}), 648: ('gloom', {}), 634: ('meadow', {}), 602: ('oakwood', {}), 603: ('oakwood', dict(open=1.5, plaza=[(50, 14, 78, 38)], keep=['fw_stone', 'nr_col', 'roadstone'], clear=[(54, 18, 74, 36)])),
    # ---- ash and fire
    652: ('ash', {}), 660: ('ash', {}), 661: ('sallow', {}), 662: ('ash', dict(two=['x_pine_glass', 'x_pine_ash'], cover=0.35)), 663: ('ash', {}), 666: ('lava', dict(bank=0.35)), 668: ('ash', {}), 673: ('ash', {}), 801: ('ash', {}), 811: ('ash', {}),
    # ---- the green middle
    658: ('isle', dict(join=[(10, 20, 19, 25)])), 672: ('slag', {}), 681: ('blossom', {}), 682: ('oakwood', {}), 688: ('purplewood', dict(tidy=True)), 692: ('slag', {}), 693: ('blossom', {}), 698: ('silk', dict(keep=['^pf_g_'])), 700: ('blossom', dict(plaza=[(54, 6, 81, 20)], clear=[(54, 6, 81, 20)])), 703: ('silk', dict(keep=['^pf_g_'])), 708: ('blossom', dict(keep=['^pf_g_'], bank=0.4)),
    741: ('silk', dict(lamp='lm_arclamp')), 742: ('bluewood', dict(bank=0.5, plaza=[(18, 18, 44, 40)], clear=[(24, 22, 38, 36)])), 743: ('bluewood', dict(join=[(73, 13, 74, 28)])), 752: ('gloom', {}), 756: ('lime', {}), 808: ('bluewood', {}),
    # ---- the air
    724: ('sky', {}), 726: ('sky', {}), 732: ('sky', {}), 740: ('sky', {}), 748: ('umbra', {}), 755: ('umbra', {}), 760: ('umbra', {}), 772: ('umbra', {}), 768: ('night', dict(plaza=[(18, 20, 50, 38)])),
    # ---- bone, and the dark side
    761: ('bone', {}), 773: ('bone', {}), 780: ('bone', {}), 781: ('night', {}), 788: ('bone', {}), 790: ('night', {}), 800: ('night', {}), 810: ('bone', {}),
    # ---- the last road
    821: ('isle', {}), 841: ('gloam', {}), 860: ('gloam', {}), 861: ('autumn', {}), 868: ('glass', dict(keep=['^cr_'])), 872: ('spruce', {}), 880: ('spruce', {}), 886: ('spruce', {}), 888: ('umbra', dict(keep=['^cr_'])), 892: ('alpine', {}), 893: ('blossom', dict(plaza=[(40, 0, 63, 53)], clear=[(40, 0, 63, 53)], keep=['lm_', 'pf_lantern', 'fw_brazier'])),
    900: ('isle', {}), 905: ('isle', {}), 970: ('isle', {}), 971: ('isle', {}), 972: ('isle', {}), 973: ('isle', {}),
}

# ---- under the ground, by the mood of the place; the gyms, the locks and the rooms with a proof are left alone
C = {
    'c_salt': [545], 'c_grey': [564, 565, 684, 685, 725, 884, 885, 723], 'c_earth': [604, 605, 614, 615, 618, 619], 'c_rust': [598, 599, 722, 735, 736, 738, 747, 749],
    'c_sand': [783, 208, 609, 617, 622, 624, 625, 626, 627, 636, 637, 657, 674, 727, 757, 758, 759, 762, 763, 766, 767, 769, 775, 776, 777, 779, 786, 787, 789, 791, 792, 793, 794, 795, 797, 798, 799, 802, 807, 809, 812, 813, 815],
    'c_root': [515, 516, 517, 519, 532, 533, 534, 537, 539, 543, 551, 554, 555, 556, 559, 677, 678, 679, 680, 689, 694, 695, 696, 697, 702, 737, 739, 734, 854, 858, 866, 873, 875],
    'c_slate': [149, 155, 156, 157, 265, 518, 535, 536, 538, 549, 550, 553, 583, 586, 587, 597, 607, 616, 623, 629, 638, 642, 647, 655, 656, 840, 853, 857, 863],
    'c_ice': [557, 558, 567, 589, 704, 705, 706, 707, 709, 713, 714], 'c_dark': [784, 785, 844, 845, 852, 817, 829, 837, 847],
    'c_crystal': [719, 729, 764, 765, 774, 778, 782, 796, 803, 814, 816, 818, 819, 823, 827, 833, 834, 835, 836, 839, 842, 843, 846],
    'c_mire': [639, 643, 644, 645, 646, 649, 653, 654, 683, 686, 687, 849, 855, 856, 859, 862, 867], 'c_sea': [822, 901],
    'c_fire': [659, 664, 665, 667, 669, 675, 676, 864, 865, 869, 874, 876],
}
for _t, _ids in C.items():
    for _i in _ids: P[_i] = (_t, {})
P[723] = ('c_grey', dict(walk=[(28, 14, 32, 14)]))
P[680] = ('c_root', dict(keep=['^pf_g_']))
P[544] = ('c_salt', dict(tidy=True))

# ---- towns: the houses, stalls and statues stand where they stood; the ground, the roads and the green round them are laid afresh
SCRAP = '^lm_(inlay|deep|nadir|roof[TS]|wear|void)|^lmw_'
TW = dict(town=True, open=2.4, grass=0.0, light='pf_lantern', drop=[SCRAP])
CT = dict(TW, width=3, light='lm_arclamp')
def _st(c): return ('street', c)
P.update({
    530: ('meadow', TW), 570: ('snow', TW), 588: ('gloam', TW), 590: ('snow', TW), 610: ('desert', dict(TW, lane=_st('warm'))), 630: ('sallow', TW), 650: ('meadow', TW), 670: ('slag', dict(TW, lane=_st('iron'))), 690: ('lime', TW),
    710: ('spruce', TW), 730: ('spruce', TW), 750: ('blossom', TW), 753: ('bluewood', TW), 770: ('purplewood', TW), 850: ('lime', TW), 870: ('spruce', TW), 890: ('spruce', TW), 921: ('snow', TW), 922: ('snow', TW),
    160: ('snow', TW), 200: ('desert', dict(TW, lane=_st('warm'), width=3, walk=[(46, 5, 47, 12)], shut=[(46, 4, 47, 4)])), 240: ('slag', dict(TW, lane=_st('iron'), width=3)), 280: ('oakwood', TW), 300: ('snow', TW), 360: ('canyon', dict(TW, lane=_st('warm'), width=3)),
    380: ('gloom', dict(CT, lane=_st('dusk'), woods=True, keep=['^mn_grave'], bank=0.3)), 400: ('oakwood', dict(CT, lane=_st('iron'), woods=True)), 440: ('blossom', TW), 460: ('spruce', TW), 480: ('blossom', dict(CT, lane=_st('pale'))),
    # the outer wards of the cities go with the city
    **{i: ('snow', TW) for i in (167, 303, 304, 305, 309, 314)}, 204: ('desert', dict(TW, lane=_st('warm'), width=3, shut=[(0, 21, 1, 35), (0, 33, 16, 35), (0, 11, 0, 12)], walk=[(0, 0, 1, 10)])), 205: ('desert', dict(TW, lane=_st('warm'), width=3, join=[(2, 18, 2, 30), (37, 17, 37, 30)], shut=[(22, 32, 39, 33)], walk=[(0, 32, 16, 33)])), **{i: ('slag', dict(TW, lane=_st('iron'), width=3)) for i in (243, 245, 248, 249)},
    **{i: ('oakwood', TW) for i in (283, 284, 296)}, **{i: ('under', dict(CT, lane=_st('dusk'))) for i in (420, 423, 425)}, 424: ('under', dict(CT, lane=_st('dusk'), follow=True, plaza=[(9, 21, 38, 33)])), **{i: ('blossom', dict(CT, lane=_st('pale'))) for i in (482, 483, 486, 489, 495, 496, 497, 498, 499)},
    203: ('desert', dict(TW, lane=_st('warm'), width=3, join=[(4, 3, 4, 16), (34, 5, 34, 16)], shut=[(0, 0, 17, 1), (22, 0, 39, 1)])),
    214: ('desert', dict(TW, lane=_st('warm'), width=3, join=[(2, 4, 3, 26), (35, 4, 35, 24)], shut=[(0, 0, 17, 1)], walk=[(23, 0, 39, 1)])),
    294: ('oakwood', dict(TW, follow=True)),
    820: ('umbra', dict(CT, lane=_st('dusk'))), 828: ('umbra', dict(CT, lane=_st('dusk'))), 830: ('umbra', dict(CT, lane=_st('dusk'))), 832: ('umbra', dict(CT, lane=_st('dusk'))),
})


def one(job):
    mid, o = job
    from natural import anchors, recover, route, tidy, town
    from natural.show import draw
    if o.base: recover.DATA = os.path.join(o.base, 'Data'); anchors.reach(o.base)
    th, cfg = P[mid]; cfg = dict(cfg); seed = cfg.pop('seed', 1)
    try:
        r = (tidy.Tidy if cfg.pop('tidy', False) else town.Town if cfg.get('town', False) else route.Route)(mid, th, seed, **cfg); r.run()
        import passguard
        passguard.guard(r.out, r.tid, [(e.x, e.y) for e in r.b.events], 'map %d' % mid); bad, new = r.check()
        if o.out: draw(r.out, r.tid, o.scale, mid=mid, events=list(r.b.m.events.values())).save(os.path.join(o.out, '%d.png' % mid))
        if o.write and not bad and not new and not r.wetfeet:
            import glob
            import re
            import numpy as np
            f = glob.glob(os.path.join(HERE, 'specs', '%03d_*.yaml' % mid))[0]; s = open(f, encoding='utf-8').read(); raw = os.path.join(HERE, re.search(r'^raw: (\S+)', s, re.M).group(1))
            np.save(raw, r.out.astype(np.load(raw).dtype)); s2 = re.sub(r'^tileset: \d+', 'tileset: %d' % r.tid, s, count=1, flags=re.M)
            if s2 != s: open(f, 'w', encoding='utf-8').write(s2)
        return '%s%d %s open %d of %d; %s%s%s' % ('' if not bad and not new else '** ', mid, th, r.O.sum(), r.old.sum(), '; '.join(r.log), ' LOST %s' % bad[:5] if bad else '', ' NEW %s' % sorted(new)[:5] if new else '') + (' SWIM %s' % r.wetfeet[:9] if r.wetfeet else '')
    except BaseException as e:
        return '!! %d %s %s' % (mid, th, traceback.format_exc()[-600:])


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('ids', nargs='+'); ap.add_argument('--write', action='store_true'); ap.add_argument('--out', default='/tmp/nat'); ap.add_argument('--scale', type=float, default=0.5); ap.add_argument('--base')
    o = ap.parse_args(); os.makedirs(o.out, exist_ok=True); o.base = o.base or base()
    ids = sorted(P) if o.ids == ['all'] else [int(i) for i in o.ids]
    with mp.Pool(2, maxtasksperchild=60) as pool:       # the tile pictures pile up
        for line in pool.imap_unordered(one, [(i, o) for i in ids]): print(line, flush=True)
