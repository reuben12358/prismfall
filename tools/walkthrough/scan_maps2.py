#!/usr/bin/env python3
"""Scan all compiled maps in maps_out/Data/Map*.rxdata into map_events.json."""
import glob
import json
import re
import sys
from paths import repo, tmp

sys.path.insert(0, repo('mapgen'))
import rmarshal as M


def main():
    out = {}
    pat = re.compile(r'.')
    paths = sorted(glob.glob(repo('maps_out', 'Data', 'Map[0-9]*.rxdata')))
    for p in paths:
        mid = int(re.search(r'Map(\d+)', p).group(1))
        m = M.load_file(p)
        evs = m.ivars.get('events', {})
        rec = []
        for eid, ev in sorted(evs.items()):
            name = str(ev.ivars.get('name', ''))
            x, y = ev.ivars.get('x'), ev.ivars.get('y')
            pages = ev.ivars.get('pages', [])
            g = ''
            if pages:
                gr = pages[0].ivars.get('graphic')
                if gr is not None:
                    g = str(gr.ivars.get('character_name', '')) + (
                        '#tile%s' % gr.ivars.get('tile_id') if gr.ivars.get('tile_id') else ''
                    )
            scripts = []
            texts = []
            for pg in pages:
                for cmd in pg.ivars.get('list', []):
                    code = cmd.ivars.get('code')
                    params = cmd.ivars.get('parameters', [])
                    if code in (355, 655, 111, 108, 408) and params:
                        s = params[-1] if code == 111 else params[0]
                        if isinstance(s, str) and pat.search(s):
                            scripts.append(s.strip())
                    elif code in (101, 401) and params and isinstance(params[0], str):
                        if any(w in params[0] for w in ('Received', 'received', 'obtained')):
                            texts.append(params[0])
            rec.append({'id': eid, 'name': name, 'at': [x, y], 'g': g, 'scripts': scripts, 'texts': texts})
        out[mid] = rec
    json.dump(out, open(tmp('map_events.json'), 'w', encoding='utf-8'), indent=1, default=str)
    print('map_events.json: scanned', len(out), 'maps')


if __name__ == '__main__':
    main()
