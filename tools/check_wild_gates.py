#!/usr/bin/env python3
"""Wild battles whose RESULT gates something, with nothing to stop "ran away" counting as a win.

WildBattle.start returns true for a win, a catch and a successful escape (false only for a loss or a draw), and never
the outcome number. A script that does `if WildBattle.start(...)` / `won = WildBattle.start(...)` must also forbid
running (setBattleRule("cannotRun")), read the outcome (Game Variable 1, or its own outcomeVar), or go through
Prismfall::Bosses (cannotRun by default). Usage: python3 -I tools/check_wild_gates.py   (exit 1 if any)."""
import glob, json, os, re, sys
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GATE = re.compile(r'\b(if|unless|elsif)\b[^\n]*WildBattle\.start|\b\w+\s*=\s*\(?\s*WildBattle\.start')
SAFE = re.compile(r'cannotRun|\.decision|game_variables\[1\]|outcomeVar')


def texts(cmds):
    """(kind, text) for every script and every script condition, at any depth"""
    prev = ''                                  # the Script command just before a branch sets its battle rules
    for c in cmds or []:
        if not isinstance(c, dict): prev = ''; continue
        if isinstance(c.get('script'), str): yield 'script', c['script']
        if isinstance(c.get('if'), str): yield 'if', prev + '\n' + c['if']
        prev = c['script'] if isinstance(c.get('script'), str) else ''
        for k in ('then', 'else'): yield from texts(c.get(k))
        for b in c.get('branches') or []: yield from texts(b)


bad = []
for f in sorted(glob.glob(os.path.join(ROOT, 'mapgen', 'specs', '*.yaml'))):
    for doc in yaml.safe_load_all(open(f, encoding='utf-8')):
        if not doc: continue
        for e in doc.get('events') or []:
            for i, p in enumerate(e.get('pages') or []):
                for kind, t in texts(p.get('commands')):
                    if 'WildBattle.start' not in t or SAFE.search(t): continue
                    if kind == 'if' or GATE.search(t):
                        bad.append('map %s "%s" page %d' % (doc.get('id'), e.get('name'), i + 1)); break
for b in bad: print('RUN-AS-WIN', b)
print('%d wild battle(s) whose result gates something without a guard against running' % len(bad))
sys.exit(1 if bad else 0)
