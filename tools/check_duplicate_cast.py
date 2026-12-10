#!/usr/bin/env python3
"""Two of the same named character on one map at the same time.

usage: python3 -I tools/check_duplicate_cast.py [-v] [map ids ...]

A named character is an event graphic that is a cast sheet (KAITO, JUNO, trainer_LEADER_CELESTINE ...), not a
generic one (NPC 14, Followers/SAWK, an object). For every map spec the script looks at which events show each
named character and on which pages:

  DOUBLE    two events that BOTH show the character on every page they have, so both are on screen whenever the
            map is. That is always a mistake (a quest giver dropped beside the Warden he is a copy of).
  POSSIBLE  one event always shows the character and another shows them on some page. They are doubled whenever
            that page is active, unless the first one's story makes that impossible. Listed with -v for a person
            to judge; staged scenes legitimately keep one character in two events for two different moments.

Exit status 1 when there is any DOUBLE. The usual fix is to fold the copy into the existing event as a page, or
to give it a page condition and a tile of its own.
"""
import glob
import os
import re
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GENERIC = re.compile(r'^(NPC|PLAYER|BOY|GIRL|trainer_(?!LEADER_|RIVAL_|CHAMPION_))|/|\s|\d|^pf_|^Object', re.I)


def character(page):
    g = page.get('graphic')
    s = g.get('sprite') if isinstance(g, dict) else None
    if not s or not isinstance(s, str):
        return None
    s2 = re.sub(r'^trainer_(LEADER|RIVAL|CHAMPION)_', '', s)
    if GENERIC.search(s) and s2 == s:
        return None
    return s2 if re.match(r'^[A-Z][A-Z_]+$', s2) else None


def main(argv):
    verbose = '-v' in argv
    only = {int(a) for a in argv if a.isdigit()}
    doubles, possibles = [], []
    for fp in sorted(glob.glob(os.path.join(ROOT, 'mapgen', 'specs', '[0-9]*.yaml'))):
        for d in yaml.safe_load_all(open(fp, encoding='utf-8')):
            if not isinstance(d, dict) or (only and d.get('id') not in only):
                continue
            shows = {}                                   # character -> [(event name, at, always?)]
            for e in d.get('events') or []:
                if not isinstance(e, dict):
                    continue
                pages = [p for p in (e.get('pages') or []) if isinstance(p, dict)]
                if not pages:
                    continue
                chars = [character(p) for p in pages]
                for c in {c for c in chars if c}:
                    shows.setdefault(c, []).append((str(e.get('name')), e.get('at'), all(x == c for x in chars)))
            for c, evs in sorted(shows.items()):
                always = [x for x in evs if x[2]]
                some = [x for x in evs if not x[2]]
                for i in range(len(always)):
                    for j in range(i + 1, len(always)):
                        doubles.append((d.get('id'), d.get('name', ''), c, always[i], always[j]))
                for a in always:
                    for s in some:
                        possibles.append((d.get('id'), d.get('name', ''), c, a, s))
    for mid, mname, c, a, b in doubles:
        print('DOUBLE   map %3d %-30s %-10s "%s" at %s and "%s" at %s' % (mid, str(mname)[:30], c, a[0], a[1], b[0], b[1]))
    if verbose:
        for mid, mname, c, a, b in possibles:
            print('POSSIBLE map %3d %-30s %-10s "%s" at %s (always) and "%s" at %s (on some page)'
                  % (mid, str(mname)[:30], c, a[0], a[1], b[0], b[1]))
    print('%d double(s), %d possible (listed with -v)' % (len(doubles), len(possibles)))
    return 1 if doubles else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
