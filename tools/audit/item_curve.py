#!/usr/bin/env python3
"""item_curve.py - the strong held items and TMs against the chapter they may first turn up in (Claude, 2026-12-25).

Reuben, 2026-12-25: "we are getting 'special' items very quickly compared to reborn/rejuv". design/content/item_curve.yaml
says, for each, the first chapter a free copy may be in and how many the main story may hold; this reads every source
the game has (design/benchmarks/road_kit.json: item balls, gifts, quest and rank rewards, puzzle boxes, berry plants)
and fails on a copy that comes too soon or on one too many. A map counts once (a prize with three ways to win it is one
prize). Marts, the Ruin route's contracts and the post-game are not counted; Vex's offers are not in the file at all.

    python3 -I tools/audit/item_curve.py [--all]
"""
import collections, json, os, sys
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def main():
    curve = yaml.safe_load(open(os.path.join(ROOT, 'design', 'content', 'item_curve.yaml'), encoding='utf-8'))
    src = json.load(open(os.path.join(ROOT, 'design', 'benchmarks', 'road_kit.json'), encoding='utf-8'))['sources']
    by = collections.defaultdict(dict)   # id -> {where: chapter}
    for s in src:
        w = s['where']
        if '(mart)' in w or w.startswith('quest RUIN_CT_') or s['ch'] > 19: continue
        if s.get('gym') and s['kind'] == 'tm': continue          # a Warden's own TM
        by[s['id']][w] = min(s['ch'], by[s['id']].get(w, 99))
    bad = 0
    for kind in ('items', 'moves'):
        for iid, rule in (curve.get(kind) or {}).items():
            got = sorted(by.get(iid, {}).items(), key=lambda kv: kv[1])
            early = [(w, c) for w, c in got if c < rule['from']]
            over = len(got) - rule['copies'] if 'copies' in rule else 0
            if early:
                bad += 1; print('EARLY   %-15s from Chapter %d: %s' % (iid, rule['from'], '; '.join('Ch%d %s' % (c, w) for w, c in early)))
            if over > 0:
                bad += 1; print('SURPLUS %-15s %d copies, %d allowed: %s' % (iid, len(got), rule['copies'], '; '.join('Ch%d %s' % (c, w[:28]) for w, c in got)))
            if '--all' in sys.argv:
                print('        %-15s from Ch%-2d %s' % (iid, rule['from'], '; '.join('Ch%d %s' % (c, w[:26]) for w, c in got) or '(only in a Mart)'))
    n = len(curve.get('items') or {}) + len(curve.get('moves') or {})
    print('item_curve: %d items and TMs, %d off the curve' % (n, bad))
    return 0


if __name__ == '__main__':
    sys.exit(main())
