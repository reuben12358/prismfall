#!/usr/bin/env python3
"""doors.py --export's JSON as the two TSVs the in-engine door walk reads (011_DoorWalk.rb): arrive.tsv (map, x, y)
and doors.tsv (one row per strip: transfers that share a page's commands and a landing are one door)."""
import json, os, sys
src, out = sys.argv[1], sys.argv[2]
d = json.load(open(src)); os.makedirs(out, exist_ok=True)
with open(os.path.join(out, 'arrive.tsv'), 'w') as f:
    for k in sorted(d['arrive'], key=int): f.write('%s\t%d\t%d\n' % (k, d['arrive'][k][0], d['arrive'][k][1]))
groups = {}
for r in d['doors']:
    if r['kind'] not in ('walk', 'talk') or not r['built']: continue
    base = r['name'].split(' (wide ')[0].rstrip(' 0123456789')
    k = (r['map'], r['to'], r['x'], r['y'], r['kind'], r['page'], base)
    g = groups.setdefault(k, [r, 0]); g[1] += 1
    if g[0]['stand'] is None and r['stand'] is not None: g[0] = r
with open(os.path.join(out, 'doors.tsv'), 'w') as f:
    for k in sorted(groups, key=lambda k: (k[0], k[1], k[2], k[3])):
        r, n = groups[k]
        st = r['stand'] or ['', '']
        f.write('\t'.join(str(v) for v in (r['map'], r['ev'], r['page'], r['kind'], r['ex'], r['ey'], r['to'], r['x'], r['y'],
                                           st[0], st[1], n, r['name'].replace('\t', ' '))) + '\n')
print('%d maps, %d doors (of %d transfers)' % (len(d['arrive']), len(groups), len(d['doors'])))
