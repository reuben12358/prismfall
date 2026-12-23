"""Every rival's Festival match is fought past against present (Claude, 2026-12-19).

Reuben, later the same day: "i feel like all rivals need a proper past vs present fight". Juno, Tessa and Mila in
the rounds are swapped too (Mila has no earlier fight yet, so hers stays plain until one exists).

Reuben: "i want the concept of the special past vs present kestrel fight we made for the old story to be repurposed
for our new story, find a good avenue/usage for it and please link it in". Kestrel is not in the reboot; its rival
match is the Festival semifinal on the Altar Stage (491): Reid, or Roman when he kept his deal clean. This layer swaps
those two calls in the built ring events, in place:

    TrainerBattle.start(:RIVAL_REID, "Reid", 95)     ->   Prismfall::RivalMemory.duel(:RIVAL_REID, "Reid", 95)
    TrainerBattle.start(:RIVAL_ROMAN, "Roman", 95)   ->   Prismfall::RivalMemory.duel(:RIVAL_ROMAN, "Roman", 95)

Both return true on a win, so the rounds around them are untouched (plugins/Prismfall Bosses/123_Boss_RivalMemory.rb
has the fight). Safe to run again; it runs after the chapter layer. Since 2026-12-23 the web picks who you meet, and
story_zzz_festival_web.py puts one call in place of each round: Prismfall::FestivalWeb.fight sends its rivals through the same
duel, so there is nothing left here to swap once it has run.

    python3 -I layouts/story_zzz_rival_memory.py && python3 -I build.py 491 --no-preview
"""
import glob
import os
import re
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL

MAP = 491
OLD = re.compile(r'TrainerBattle\.start\((:RIVAL_(?:REID|ROMAN|JUNO|TESSA|MILA), "(?:Reid|Roman|Juno|Tessa|Mila)", 95)\)')
NEW = r'Prismfall::RivalMemory.duel(\1)'


def swap(cmds):
    n = 0
    for c in cmds:
        if not isinstance(c, dict): continue
        for key in ('if', 'script'):
            if isinstance(c.get(key), str) and OLD.search(c[key]):
                c[key] = OLD.sub(NEW, c[key]); n += 1
        for k in ('then', 'else'):
            if isinstance(c.get(k), list): n += swap(c[k])
        for b in c.get('branches') or []:
            if isinstance(b, list): n += swap(b)
    return n


def main():
    path = sorted(glob.glob(os.path.join(SL.HERE, 'specs', '%03d_*.yaml' % MAP)))[0]
    chunks = open(path, encoding='utf-8').read().split('\n---\n')
    total = left = 0
    for ci, chunk in enumerate(chunks):
        doc = yaml.safe_load(chunk)
        if not isinstance(doc, dict) or doc.get('id') != MAP: continue
        evs = [e for e in (doc.get('events') or [])]
        n = 0
        for e in evs:
            if not str(e.get('name', '')).startswith('RB '): continue
            for p in e.get('pages') or []: n += swap(p.get('commands') or [])
        left = sum(str(e).count('RivalMemory.duel') for e in evs)
        if n:
            lines = chunk.split('\n')
            at = max(k for k, l in enumerate(lines) if l.startswith('events:'))
            chunks[ci] = SL._events_chunk(lines, at, evs, ci == len(chunks) - 1)
            total += n
    if total: open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
    web = any('FestivalWeb.round(' in chunk for chunk in chunks)      # the web has taken the rounds over (082): its rivals go through duel there
    if not total and not left and not web: raise SystemExit('rival_memory: map %d has no semifinal call to swap' % MAP)
    print('%d: %d call(s) swapped, %d in place' % (MAP, total, left))


if __name__ == '__main__':
    main()
