#!/usr/bin/env python3
"""The ways into the side caves (design/content/optional_areas.yaml; where and what each one is: mapgen/data/cave_doors.txt; Claude, 2026-12-20, 2027-01-02).

On each host map, "OA way in <area>" is the black of a real hole in the ground or the rock (natural/cave_doors.py draws it): you walk into it, like any cave, and come out at the cave's arrival facing north.  No badge on the
grass and no box that asks.  The cave's "OA way out" sets you back on the square below the way in, facing south; this writes that too, so a door that moves takes its way back with it.

    python3 mapgen/natural/cave_doors.py && python3 -I mapgen/layouts/story_zzz_optional_areas.py --maps && python3 -I mapgen/build.py <the hosts and the caves> --no-preview
"""
import glob
import os
import re
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import S, page, ev

TAG = 'optional_areas'
SRC = os.path.join(os.path.dirname(SL.HERE), 'design', 'content', 'optional_areas.yaml')


def way_in(a):
    ax, ay = a['arrive']
    rb = ('pbSEPlay("Door enter", 80, 100) rescue nil\n'
          'pbFadeOutIn do\n'
          '  $game_temp.player_new_map_id = %d\n'
          '  $game_temp.player_new_x = %d\n'
          '  $game_temp.player_new_y = %d\n'
          '  $game_temp.player_new_direction = 8\n'
          '  $scene.transfer_player\n'
          'end' % (a['id'], ax, ay))
    return ev('OA way in %s' % a['name'], a['door'], page([S(rb)], trigger='touch'))


def way_out(a):
    """the cave's own way out, back to the square below the door"""
    f = os.path.join(SL.HERE, 'specs', a['spec']); t = open(f, encoding='utf-8').read(); k = t.index('name: OA way out'); n = t.find('\n- type: ', k); n = len(t) if n < 0 else n; b = t[k:n]
    flat = re.sub(r'\\\n\s+(\\ )?', lambda m: ' ' if m.group(1) else '', b)                                    # a long line is folded, with a backslash at each end; put it back on one
    for what, v in (('map_id', a['host']), ('x', a['door'][0]), ('y', a['door'][1] + 1)):
        flat, c = re.subn(r'(player_new_%s = )\d+' % what, lambda m: m.group(1) + str(v), flat)
        if c != 1: raise SystemExit('story_zzz_optional_areas: the way out of %d says %s %d times' % (a['id'], what, c))
    if flat != b: open(f, 'w', encoding='utf-8').write(t[:k] + flat + t[n:])


def stale():
    out = set()
    for f in glob.glob(os.path.join(SL.HERE, 'specs', '*.yaml')):
        text = open(f, encoding='utf-8').read()
        if 'story: %s' % TAG not in text: continue
        for chunk in text.split('\n---\n'):
            m = re.search(r'^id: (\d+)', chunk, re.M)
            if m and 'story: %s' % TAG in chunk: out.add((int(m.group(1)), os.path.basename(f)))
    return out


def main():
    areas = (yaml.safe_load(open(SRC, encoding='utf-8')) or {}).get('areas') or []
    by = {}
    for a in areas:
        if not a.get('arrive'): raise SystemExit('story_zzz_optional_areas: %d has no arrival yet (run gen_optional_areas.py)' % a['id'])
        by.setdefault((a['host'], a['host_spec']), []).append(way_in(a)); way_out(a)
    for key in stale():
        by.setdefault(key, [])
    for (mid, spec), out in sorted(by.items()):
        SL.patch(spec, mid, out, tag=TAG)
    print('story_zzz_optional_areas: %d ways in on %d maps' % (len(areas), sum(1 for v in by.values() if v)))
    if '--maps' in sys.argv: print(' '.join(str(m) for m in sorted({m for m, _ in by} | {a['id'] for a in areas})))


if __name__ == '__main__':
    main()
