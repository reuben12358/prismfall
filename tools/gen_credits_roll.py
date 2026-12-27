#!/usr/bin/env python3
"""The credits the game rolls after the epilogue (PF-67; Gemini, REVIEW 74), from docs/CREDITS.md, "The roll".

    python3 -I tools/gen_credits_roll.py            writes plugins/Prismfall Core/103_CreditsText.rb
    python3 -I tools/gen_credits_roll.py --check    exit 1 if that file isn't what CREDITS.md says now, or a name fell out of the roll

Names are wrapped here, at WIDTH characters, so the game only has to draw them. The check also reads the rest of CREDITS.md: everybody it
names in bold as an artist or a musician has to be somewhere in the roll."""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'docs', 'CREDITS.md')
OUT = os.path.join(ROOT, 'plugins', 'Prismfall Core', '103_CreditsText.rb')
WIDTH = 50
# bold in CREDITS.md, and not somebody to thank: headings of ours, games already there under their team's name, and things we didn't use
NOT_NAMES = re.compile(r'^(PF |Prismfall|Rival |Curated|Web Playable|Pokémon (Showdown|Rejuvenation|Reborn|Desolation|Tectonic|Uranium|Infinite Fusion|Gaia)|the (Rejuvenation|Reborn|Desolation) Team|Vetrom|carchagui \()')


def wrap(line):
    out, row = [], ''
    if len(line) > WIDTH and ', by ' in line:                   # a thing, and under it whose it is
        what, who = line.split(', by ', 1)
        yield from wrap(what)
        yield from wrap('by ' + who)
        return
    parts = [p.strip() for p in line.split(', ')]
    for i, p in enumerate(parts):
        p += ',' if i < len(parts) - 1 else ''
        if row and len(row) + 1 + len(p) > WIDTH:
            out.append(row.rstrip(',')); row = p
        else:
            row = (row + ' ' + p).strip()
    for r in out + [row]:
        while len(r) > WIDTH:                                   # one long line that isn't a list
            at = r.rfind(' ', 0, WIDTH)
            yield r[:at]; r = r[at + 1:]
        yield r


def build():
    text = open(SRC, encoding='utf-8').read()
    body = text.split('<!-- roll:begin -->')[1].split('<!-- roll:end -->')[0].strip()
    parts, now = [], None
    for line in body.split('\n'):
        line = line.strip()
        if not line: continue
        if line.startswith('# '):
            now = [line[2:], []]; parts.append(now)
        else:
            now[1] += list(wrap(line))
    esc = lambda t: '"%s"' % t.replace('\\', '\\\\').replace('"', '\\"').replace('#', '\\#')
    rows = ['      [%s, [%s]]' % (esc(h), ', '.join(esc(r) for r in rs)) for h, rs in parts]
    ruby = ('#===============================================================================\n# Prismfall Core - 103 The words of the credits roll. GENERATED from docs/CREDITS.md\n'
            '# ("The roll") by tools/gen_credits_roll.py: change it there. The roll itself is 102.\n'
            '#===============================================================================\nmodule Prismfall\n  module CreditsRoll\n    PARTS = [\n'
            + ',\n'.join(rows) + '\n    ].freeze\n  end\nend\n')
    return text, body, parts, ruby


def main(argv):
    text, body, parts, ruby = build()
    said = body.lower()
    above = re.sub(r'<!-- backdrops:begin.*?<!-- backdrops:end -->', '', text.split('## The roll')[0], flags=re.S)
    names = {n for b in re.findall(r'\*\*([^*\n]+)\*\*', above) for n in [re.sub(r"\s*\(.*|'s$", '', b).strip(' .:')] if n and not NOT_NAMES.match(b)}
    missing = sorted(n for n in names if n.lower().split(' /')[0] not in said)
    if missing:
        print('gen_credits_roll: FAIL: in CREDITS.md and not in the roll: %s' % ', '.join(missing))
        return 1
    if '--check' in argv:
        if not os.path.exists(OUT) or open(OUT, encoding='utf-8').read() != ruby:
            print('gen_credits_roll: OUT OF DATE: run python3 -I tools/gen_credits_roll.py')
            return 1
        print('gen_credits_roll: ok (%d headings, %d lines)' % (len(parts), sum(len(r) for _h, r in parts)))
        return 0
    open(OUT, 'w', encoding='utf-8').write(ruby)
    print('gen_credits_roll: %d headings, %d lines -> %s' % (len(parts), sum(len(r) for _h, r in parts), os.path.relpath(OUT, ROOT)))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
