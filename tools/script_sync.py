#!/usr/bin/env python3
"""How much of each chapter script's spoken dialogue is in the built game.

usage: python3 -I tools/script_sync.py [-v] [GIT_REV]

For every story/NN_SCRIPT_*.md, takes the spoken lines (the text after `[name: X]`, `[portrait: X, mood]` or
`[bubble: X, ...]`) and looks each one up in everything the game can show: the map specs (mapgen/specs/*.yaml),
the plugins (plugins/*/*.rb) and the map scripts (mapgen/ruby/*.rb). Text is compared with punctuation, case,
message codes and whitespace removed, on the first 60 characters of a line, so a reworded ending still counts.

With GIT_REV the scripts are read as they were at that commit and compared with the game as it is now, which
answers "how much of the OLD story is still in the game". With -v, up to five lines per script that are not in
the game are printed.

This is a measure, not a pass/fail check: it always exits 0. A chapter is wired when its figure is high AND it
has been walked in the engine; a low figure means the maps play something other than the script.
"""
import glob
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LINE = re.compile(r'^\s*\[(?:name|portrait|bubble):\s*([^\],]+)[^\]]*\]\s*(.+)$')


def norm(s):
    s = s.replace('\\\\PN', 'PN').replace('\\PN', 'PN')
    s = re.sub(r'\\\\?[a-zA-Z]+\[[^\]]*\]', '', s)          # \pf[..], \se[..], \c[..]
    s = re.sub(r'[*_`"“”‘’\'.,!?;:…—–\-()\[\]]', '', s)
    return re.sub(r'\s+', ' ', s).strip().lower()


def game_text():
    parts = []
    for pat in ('mapgen/specs/*.yaml', 'plugins/*/*.rb', 'mapgen/ruby/*.rb'):
        for f in glob.glob(os.path.join(ROOT, pat)):
            parts.append(open(f, encoding='utf-8', errors='replace').read())
    return norm(' '.join(parts).replace('\\n', ' ').replace('\n', ' '))


def main(argv):
    verbose = '-v' in argv
    revs = [a for a in argv if not a.startswith('-')]
    rev = revs[0] if revs else None
    hay = game_text()
    if rev:
        names = subprocess.run(['git', '-C', ROOT, 'ls-tree', '--name-only', rev, 'story/'],
                               capture_output=True, text=True).stdout.split('\n')
        names = sorted(os.path.basename(n) for n in names if n)
    else:
        names = sorted(os.path.basename(f) for f in glob.glob(os.path.join(ROOT, 'story', '*.md')))
    hit_all = n_all = 0
    for b in names:
        if '_SCRIPT_' not in b:
            continue
        if rev:
            text = subprocess.run(['git', '-C', ROOT, 'show', '%s:story/%s' % (rev, b)],
                                  capture_output=True, text=True).stdout
        else:
            text = open(os.path.join(ROOT, 'story', b), encoding='utf-8').read()
        lines = []
        for raw in text.split('\n'):
            m = LINE.match(raw)
            if not m:
                continue
            t = norm(re.sub(r'^\([^)]*\)\s*', '', m.group(2)))        # drop a leading (stage direction)
            if len(t) >= 18:
                lines.append((t, raw.strip()))
        if not lines:
            print('%-28s no spoken lines found' % b[:28])
            continue
        missing = [raw for t, raw in lines if t[:60] not in hay]
        hit = len(lines) - len(missing)
        hit_all += hit
        n_all += len(lines)
        print('%-28s %4d spoken lines, %4d in the game (%3d%%)' % (b[:28], len(lines), hit, 100 * hit // len(lines)))
        if verbose:
            for raw in missing[:5]:
                print('      not in the game: %s' % raw[:140])
    print('TOTAL %d / %d (%d%%)%s' % (hit_all, n_all, 100 * hit_all // max(1, n_all),
                                      ' of the scripts at %s' % rev if rev else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
