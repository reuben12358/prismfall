#!/usr/bin/env python3
"""built_tables.py : do the tables a build writes say what the specs say?  (Claude 2027-01-02)

mapgen/build.py writes every map's name, tint and fog into two files of their own, and for a week the old ones were put back before each commit: the game showed names that had changed and was missing 192 fogs.
  maps_out/PBS/map_metadata_prismfall.txt                     the name on the plate, for every map
  maps_out/Plugins/Prismfall Maps/005_MapAtmosphere.rb        its tint and its fog
Also: every fog has a picture, and every outdoor map has a kind of plate (plugins/Prismfall Core/108_PlacePlates.rb).   python3 -I tools/audit/built_tables.py   (prints "FAIL" and why)"""
import glob, os, re, sys
import yaml
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); bad = []
read = lambda p: open(os.path.join(R, p), encoding='utf-8').read()
meta = read('maps_out/PBS/map_metadata_prismfall.txt'); N = {int(i): n for i, n in re.findall(r'(?m)^\[(\d+)\].*\nName = (.+)$', meta)}; out = {int(b.split(']')[0]) for b in re.split(r'(?m)^\[', meta)[1:] if 'Outdoor = true' in b}
atm = read('maps_out/Plugins/Prismfall Maps/005_MapAtmosphere.rb'); cut = atm.index('MAP_FOGS'); T = {int(i): v for i, v in re.findall(r'(?m)^ +(\d+) => \[([-\d, ]+)\]', atm[:cut])}; F = {int(i): v for i, v in re.findall(r'(?m)^ +(\d+) => \["(\w+)"', atm[cut:])}
K = {int(x) for l in re.findall(r'=> +\[([\d,\s]+)\]', read('plugins/Prismfall Core/108_PlacePlates.rb')) for x in re.findall(r'\d+', l)}; n = 0
for f in sorted(glob.glob(os.path.join(R, 'mapgen', 'specs', '*.yaml'))):
    for c in open(f, encoding='utf-8').read().split('\n---\n'):
        head = re.split(r'(?m)^(?:events|placements|terrain|rows|stamps|legend|layers):', c)[0]; i = re.search(r'(?m)^id: (\d+)', c)
        if not i or not os.path.exists(os.path.join(R, 'maps_out', 'Data', 'Map%03d.rxdata' % int(i[1]))): continue
        i = int(i[1]); n += 1; g = lambda k: (re.search(r'(?m)^%s: *(.+(?:\n  .+)*)' % k, c) or [None, None])[1]
        try: name, tone, fog = (yaml.safe_load(g(k)) if g(k) else None for k in ('name', 'tone', 'fog')); own = re.search(r'(?m)^metadata:(?: *\{|(?:\n  .*)*?\n  )Name: *(.+?)(?:, [A-Z]\w+:|\}?$)', c); name = str(yaml.safe_load(own[1])) if own else name
        except yaml.YAMLError as e: bad.append('%d: %s' % (i, e)); continue
        if str(name) != N.get(i): bad.append('%d: the plate says "%s" and the map is "%s"' % (i, N.get(i), name))
        if tone and ', '.join(str(int(v)) for v in tone) != T.get(i): bad.append('%d: tint %s, built %s' % (i, tone, T.get(i)))
        if fog and fog['name'] != F.get(i): bad.append('%d: fog %s, built %s' % (i, fog['name'], F.get(i)))
for i, f in sorted(F.items()):
    if not any(os.path.exists(os.path.join(R, p, 'Fogs', f + '.png')) for p in ('graphics', 'maps_out/Graphics')): bad.append('%d: no picture of the fog "%s"' % (i, f))
bad += ['%d %s: no kind of plate' % (i, N[i]) for i in sorted(out - K)]
for b in bad[:40]: print('   ', b)
print('built_tables: %s (%d maps, %d tints, %d fogs)' % ('FAIL, %d' % len(bad) if bad else 'ok', n, len(T), len(F))); sys.exit(bool(bad))
