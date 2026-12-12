"""Familiar Faces: ten later Wardens, unnamed, out in the world in Act I (design/FAMILIAR_FACES.md).

Reuben, 2026-12-11: "have we thought about cameo-ing certain later characters earlier in the story as some sort of
hidden quest? I dont want it to seem like every chapter is the introduction of a new character that is relevant for
that chapter only". Each one stands on an open, reachable tile of an Act I map (picked from the built map: a
walkable 3x3 in the main walkable area, two tiles clear of any other event). Their words come from
plugins/Prismfall Trials/018_Trials_FamiliarFaces.rb (CAMEOS), read here, so the map and the Warden's line at the
gym say the same things. Talking to one starts the hidden quest and marks them met.
Re-runnable (tools/rerun_story_layers.sh).
"""
import glob
import os
import re
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL

TAG = 'familiar_faces'
RUBY = os.path.join(SL.HERE, '..', 'plugins', 'Prismfall Trials', '018_Trials_FamiliarFaces.rb')

# id: (x, y, sprite, facing)
SPOTS = {
    'celestine': (44, 39, 'CELESTINE', 'down'),   # 100 Ferrow's Landing
    'sigrun':    (44, 43, 'SIGRUN', 'left'),      # 140 Saltmere
    'anja':      (46, 35, 'ANJA', 'down'),        # 146 Saltmere Harbour
    'ysolde':    (42, 36, 'YSOLDE', 'up'),        # 147 Saltmere Old Town
    'bastian':   (33, 32, 'BASTIAN', 'down'),     # 120 Briarwick
    'odessa':    (33, 29, 'ODESSA', 'right'),     # 160 Ebbmouth
    'sahar':     (15, 14, 'SAHAR', 'up'),         # 167 Ebbmouth Mill Quay
    'ilsa':      (52, 36, 'ILSA', 'down'),        # 180 Lumen Concourse
    'nyx':       (30, 24, 'NYX', 'left'),         # 181 Lumen Lowlight
    'magnus':    (22, 24, 'MAGNUS', 'down'),      # 195 Lumen Spire District
}


def ruby_string(s):
    return s.encode('utf-8').decode('unicode_escape').encode('latin-1').decode('utf-8') if '\\' in s else s


def cameos():
    src = open(RUBY, encoding='utf-8').read()
    out = {}
    for m in re.finditer(r':(\w+)\s*=> \{ :trainer => .*?:map => (\d+), :npc => "([^"]+)",\s*'
                         r':first => \[(.*?)\],\s*:again => "((?:[^"\\]|\\.)*)"', src, re.S):
        first = [ruby_string(x) for x in re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(4))]
        out[m.group(1)] = dict(map=int(m.group(2)), npc=m.group(3), first=first, again=ruby_string(m.group(5)))
    return out


def spec_of(mid):
    for f in sorted(glob.glob(os.path.join(SL.HERE, 'specs', '*.yaml'))):
        for chunk in open(f, encoding='utf-8').read().split('\n---\n'):
            if ('id: %d\n' % mid) not in chunk + '\n':
                continue
            doc = yaml.safe_load(chunk)
            if isinstance(doc, dict) and doc.get('id') == mid:
                return os.path.basename(f)
    raise SystemExit('story_familiar_faces: no spec for map %d' % mid)


def main():
    cs = cameos()
    if set(cs) != set(SPOTS):
        raise SystemExit('story_familiar_faces: CAMEOS and SPOTS differ: %s / %s' % (sorted(cs), sorted(SPOTS)))
    for cid, c in sorted(cs.items()):
        x, y, sprite, facing = SPOTS[cid]
        who = c['npc']
        ev = {'type': 'npc', 'name': 'Familiar Face %s' % cid, 'at': [x, y], 'sprite': sprite, 'dir': facing,
              'commands': [{'if': 'Prismfall::FamiliarFaces.met?(:%s)' % cid,
                            'then': ['%s: %s' % (who, c['again'])],
                            'else': ['%s: %s' % (who, line) for line in c['first']] +
                                    [{'script': 'Prismfall::FamiliarFaces.meet(:%s)' % cid}]}]}
        SL.patch(spec_of(c['map']), c['map'], [ev], tag=TAG + '_' + cid)
    print('story_familiar_faces: %d faces placed' % len(cs))


if __name__ == '__main__':
    main()
