#!/usr/bin/env python3
"""Which map specs in the work tree differ from HEAD in substance, and how.

usage: python3 -I tools/spec_drift.py [-v]

Meant for right after `bash tools/rerun_story_layers.sh`: that script lists the specs the layers changed, and this one
says which of those are formatting only (two YAML dump styles are in use) and which have events that really differ.
-v prints, per changed event, the message and script lines that are only in the committed spec (a hand edit or another
layer's work that the re-run overwrites) and the ones only in the re-run (a layer's work the committed spec lacks).
Exit status 1 when any spec differs in substance.
"""
import json
import os
import subprocess
import sys

import yaml

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def docs(text):
    return [d for d in yaml.safe_load_all(text) if isinstance(d, dict)]


def events(ds):
    out = {}
    for d in ds:
        for e in d.get('events') or []:
            if not isinstance(e, dict):
                continue
            key, n = (d.get('id'), e.get('name')), 0
            while key + (n,) in out:
                n += 1
            out[key + (n,)] = json.dumps(e, sort_keys=True, ensure_ascii=False)
    return out


def lines(blob):
    """Every message and script string of an event (its JSON dump), whatever command holds it."""
    out = set()

    def walk(v):
        if isinstance(v, str):
            if len(v) >= 12:
                out.add(v.replace('\n', ' / '))
        elif isinstance(v, list):
            for x in v:
                walk(x)
        elif isinstance(v, dict):
            for x in v.values():
                walk(x)
    walk(json.loads(blob))
    return out


def main():
    verbose = '-v' in sys.argv
    changed = subprocess.run(['git', '-C', REPO, 'status', '--porcelain', 'mapgen/specs'],
                             capture_output=True, text=True).stdout.splitlines()
    real = fmt = 0
    for row in changed:
        path = row[3:].strip().strip('"')
        if not path.endswith('.yaml') or row.startswith('??'):
            continue
        old = docs(subprocess.run(['git', '-C', REPO, 'show', 'HEAD:' + path], capture_output=True, text=True).stdout)
        new = docs(open(os.path.join(REPO, path), encoding='utf-8').read())
        a, b = events(old), events(new)
        gone = [k for k in a if k not in b]
        added = [k for k in b if k not in a]
        diff = [k for k in a if k in b and a[k] != b[k]]
        strip = lambda ds: [{k: v for k, v in d.items() if k != 'events'} for d in ds]
        other = strip(old) != strip(new)
        name = os.path.basename(path)
        if not (gone or added or diff or other):
            fmt += 1
            if verbose:
                print('%-54s formatting only' % name)
            continue
        real += 1
        print('%-54s events: %d gone, %d new, %d changed%s' % (name, len(gone), len(added), len(diff),
                                                               ', map settings changed' if other else ''))
        if not verbose:
            continue
        for k in gone:
            print('    gone after the re-run: %s' % (k[1],))
        for k in added:
            print('    new after the re-run : %s' % (k[1],))
        for k in diff:
            ea, eb = json.loads(a[k]), json.loads(b[k])
            pa, pb = ea.pop('at', None), eb.pop('at', None)
            if ea == eb:
                print('    moved: %s  %s -> %s (the layer does not place it the same way twice)' % (k[1], pa, pb))
                continue
            la, lb = lines(a[k]), lines(b[k])
            print('    changed: %s  (only in the committed spec: %d lines, only in the re-run: %d)'
                  % (k[1], len(la - lb), len(lb - la)))
            for s in sorted(la - lb)[:2]:
                print('        committed: %s' % s[:150])
            for s in sorted(lb - la)[:2]:
                print('        re-run   : %s' % s[:150])
    print('specs changed: %d in substance, %d in formatting only' % (real, fmt))
    return 1 if real else 0


if __name__ == '__main__':
    sys.exit(main())
