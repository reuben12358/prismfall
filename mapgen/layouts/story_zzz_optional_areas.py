#!/usr/bin/env python3
"""The ways into the optional areas (design/content/optional_areas.yaml; the caves are gen_optional_areas.py; Claude, 2026-12-20).

On each host map, "OA way in <area>" (Gemini's portal pattern from story_reboot_extra_puzzles.py) shows from the area's
chapter on a story-reboot save (STORY_CHAPTER, V102) and, when you choose to go in, sets you down at the cave's arrival
facing north. The cave's "OA way out" sets you back on the cell below the way in, facing south.

    python3 -I layouts/story_zzz_optional_areas.py && python3 -I build.py <the hosts> --no-preview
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
LOOK = {'Elowen': 'a root-choked opening in the bank', 'Isenmar': 'a frost-rimed crack in the rock',
        'Zenith': 'a cable-cut tunnel mouth', 'Ossaria': 'a sand-drifted doorway cut into the stone',
        'Ashkaar': 'a warm, ash-dusted cleft', 'Nadir': 'a grated drain big enough to walk into',
        'Antumbra': 'a dark hollow that does not reflect your light', 'Crownhaven': 'an old herald\'s stair going down'}


def way_in(a):
    king = next((k for k in LOOK if k in (a.get('kingdom') or '')), 'Elowen')
    ax, ay = a['arrive']
    rb = ('if pbConfirmMessage(_INTL("%s: %s. Go in?"))\n'
          '  pbSEPlay("Door enter", 80, 100) rescue nil\n'
          '  pbFadeOutIn do\n'
          '    $game_temp.player_new_map_id = %d\n'
          '    $game_temp.player_new_x = %d\n'
          '    $game_temp.player_new_y = %d\n'
          '    $game_temp.player_new_direction = 8\n'
          '    $scene.transfer_player\n'
          '  end\n'
          'end' % (a['name'].replace('"', "'"), LOOK[king], a['id'], ax, ay))
    return ev('OA way in %s' % a['name'], a['door'], page([]),
              page([S(rb)], 'pf_oa_' + king.lower(), 'down', cond={'var': ['STORY_CHAPTER', a['chapter']]}))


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
        by.setdefault((a['host'], a['host_spec']), []).append(way_in(a))
    for key in stale():
        by.setdefault(key, [])
    for (mid, spec), out in sorted(by.items()):
        SL.patch(spec, mid, out, tag=TAG)
    print('story_zzz_optional_areas: %d ways in on %d maps' % (len(areas), sum(1 for v in by.values() if v)))
    if '--maps' in sys.argv: print(' '.join(str(m) for m, _ in sorted(by)))


if __name__ == '__main__':
    main()
