"""The Eighteen takes Arceus's place in the reboot's finale (Claude, 2026-12-19).

Reuben: "an arceus boss fight where u fight 3 teams of 6 arceus forms each ... not sure where this would slot in but
make sure it slots in appropriately". It is the reboot's last fight: on the Altar Stage (491), after Orin (and after
the last gauntlet of the Ruin Route), Chapter 20's layer starts the old story's Arceus, :ARCEUS_FINALE, whose bars
are the old Wardens' locks. This layer swaps that one call for the new fight in the built events, in place:

    Prismfall::Bosses.wild_battle(:ARCEUS_FINALE)   ->   Prismfall::Eighteen.battle

Both return true on a win, so everything around the call (the tableau, the ending choice, the Ruin card) is
untouched. Safe to run again; it runs after the chapter layer.

    python3 -I layouts/story_zzz_eighteen.py && python3 -I build.py 491 --no-preview
"""
import glob
import os
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL

OLD = 'Prismfall::Bosses.wild_battle(:ARCEUS_FINALE)'
NEW = 'Prismfall::Eighteen.battle'
MAP = 491


def swap(cmds):
    n = 0
    for c in cmds:
        if not isinstance(c, dict): continue
        if isinstance(c.get('if'), str) and OLD in c['if']:
            c['if'] = c['if'].replace(OLD, NEW); n += 1
        if isinstance(c.get('script'), str) and OLD in c['script']:
            c['script'] = c['script'].replace(OLD, NEW); n += 1
        for k in ('then', 'else'):
            if isinstance(c.get(k), list): n += swap(c[k])
        for b in c.get('branches') or []:
            if isinstance(b, list): n += swap(b)
    return n


def main():
    path = sorted(glob.glob(os.path.join(SL.HERE, 'specs', '%03d_*.yaml' % MAP)))[0]
    chunks = open(path, encoding='utf-8').read().split('\n---\n')
    total = 0
    left = 0
    for ci, chunk in enumerate(chunks):
        doc = yaml.safe_load(chunk)
        if not isinstance(doc, dict) or doc.get('id') != MAP: continue
        evs = doc.get('events') or []
        n = 0
        for e in evs:
            if not str(e.get('name', '')).startswith('RB '): continue
            for p in e.get('pages') or []: n += swap(p.get('commands') or [])
        left = sum(str(e).count(NEW) for e in evs if str(e.get('name', '')).startswith('RB '))
        if n:
            lines = chunk.split('\n')
            at = max(k for k, l in enumerate(lines) if l.startswith('events:'))
            chunks[ci] = SL._events_chunk(lines, at, evs, ci == len(chunks) - 1)
            total += n
    if total: open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
    if not total and not left: raise SystemExit('eighteen: map %d has no Arceus call to swap' % MAP)
    print('%d: %d call(s) swapped, %d in place' % (MAP, total, left))


if __name__ == '__main__':
    main()
