#!/usr/bin/env python3
"""The puzzle boxes on the maps (mapgen/puzzles/boxes.py; the engine is Puzzles 009; Claude, 2026-12-20).

Each box in mapgen/puzzles/boxes_plan.json (tools/content/plan_boxes.py chose its map and cells) becomes a row of
events: "Box <id> plaque" (its rule and the board) and "Box <id> <n>" for each device. They appear from the box's
chapter on a story-reboot save (STORY_CHAPTER, V102) and stay: an empty first page hides them before that. The cells
are open on every chapter's reboot save from then on, off every choke point and clear of events and arrivals.

    python3 -I layouts/story_zzz_puzzle_boxes.py && python3 -I build.py <the plan's maps> --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import storylayer as SL
from story_reboot_ch1 import S, page, ev
from puzzles.boxes import load_plan

TAG = 'puzzle_boxes'


def events(b):
    cond = {'var': ['STORY_CHAPTER', b['chapter']]}
    (px, py), devs = b['cells'][0], b['cells'][1:]
    out = [ev('Box %s plaque' % b['id'], (px, py), page([]),
              page([S('pf_box_plaque(:%s)' % b['id'])], b.get('plaque_sprite', 'Object rock'), 'down', cond=cond))]
    for n, (x, y) in enumerate(devs):
        out.append(ev('Box %s %d' % (b['id'], n), (x, y), page([]),
                      page([S('pf_box(:%s, %d)' % (b['id'], n))], b['sprite'], 'down', cond=cond)))
    return out


def stale():
    """maps that carry this layer's events but no longer have a box (patched with none, so the events go)"""
    import glob
    import re
    out = set()
    for f in glob.glob(os.path.join(SL.HERE, 'specs', '*.yaml')):
        text = open(f, encoding='utf-8').read()
        if 'story: %s' % TAG not in text: continue
        for chunk in text.split('\n---\n'):
            m = re.search(r'^id: (\d+)', chunk, re.M)
            if m and 'story: %s' % TAG in chunk: out.add((int(m.group(1)), os.path.basename(f)))
    return out


def main():
    by = {}
    for b in load_plan():
        by.setdefault((b['map'], b['spec']), []).extend(events(b))
    for key in stale():
        by.setdefault(key, [])
    for (mid, spec), evs in sorted(by.items()):
        SL.patch(spec, mid, evs, tag=TAG)
    print('story_zzz_puzzle_boxes: %d boxes on %d maps' % (len(load_plan()), sum(1 for v in by.values() if v)))
    if '--maps' in sys.argv: print(' '.join(str(m) for m, _ in sorted(by)))


if __name__ == '__main__':
    main()
