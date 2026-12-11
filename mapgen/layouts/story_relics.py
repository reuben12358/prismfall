"""The Imprint Relics on the map (design/IMPRINT_RELICS.md; Reuben, 2026-12-11: "u can start work on it right now").

Each relic is found where its line lives. This layer turns one ordinary item on a map the species lives on (a
Potion, a Poke Ball, a spare Max Revive) into that species' relic, at the same spot, so the place is one the map's
own layout already made reachable, without touching the layouts. A hidden item stays hidden.

Re-runnable (tools/rerun_story_layers.sh); a second run changes nothing. If the item it looks for is gone from that
spot, it stops and says which map, so a layout change is noticed and not silently dropped.
"""
import glob
import os
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL

# map id: (x, y, the item the layout put there, the relic, a name for the event)
RELICS = {
    562: (8, 34, 'GREATBALL', 'NIGHTWATCHFEATHER', 'Relic Night-Watch Feather'),    # The Rimewood: owls at night
    682: (73, 49, 'ULTRABALL', 'IMPRINTANTLER', 'Relic Imprint Antler'),             # The Royal Chase: the old hunt
    566: (60, 91, 'POTION', 'SPINNERSSPOOL', "Relic Spinner's Spool"),               # Spinners' Rise
    540: (4, 34, 'POKEBALL', 'FIDDLEBOW', 'Relic Fiddle Bow'),                       # Thistledown Lea: the meadow
    525: (3, 5, 'GREATBALL', 'STARGLOVE', 'Relic Star Glove'),                       # Gossamer Deepwood
    901: (24, 38, 'PEARLSTRING', 'NEONFIN', 'Relic Neon Fin'),                       # Hallow Strait Seabed (hidden)
    628: (28, 9, 'SOFTSAND', 'QUAKEWHISKER', 'Relic Quake Whisker'),                 # Sinkfield: the ground gives way
    824: (44, 46, 'MAXREVIVE', 'OLDWORLDSCALE', 'Relic Old-World Scale'),            # Aurelia, the Drowned Spires (hidden)
    681: (114, 63, 'MAXPOTION', 'FALLSHORN', 'Relic Falls Horn'),                    # Prism Falls
    860: (16, 48, 'MAXREVIVE', 'GLOWCAP', 'Relic Glowcap'),                          # The Gloamwood
    528: (8, 64, 'POTION', 'SANDCASTLESHELL', 'Relic Sandcastle Shell'),             # Marram Down: the dunes
    666: (16, 23, 'STARPIECE', 'SUNSCALE', 'Relic Sunscale'),                        # The Cinderhorn Caldera
    662: (53, 32, 'HYPERPOTION', 'EMBERSHELL', 'Relic Ember Shell'),                 # The Cinderglass Barrens
    768: (19, 13, 'MAXELIXIR', 'OLDPENDULUM', 'Relic Old Pendulum'),                 # The Dreaming Quarter (hidden)
    703: (58, 17, 'NETBALL', 'CRYSTALSILK', 'Relic Crystal Silk'),                   # Gossamer Heartwood
    565: (16, 16, 'DIVEBALL', 'FLOEPEARL', 'Relic Floe Pearl'),                      # Gullcry Caves B1F
    640: (49, 41, 'NETBALL', 'STENCHGLAND', 'Relic Stench Gland'),                   # Leechman's Walk
    684: (46, 33, 'DUSKBALL', 'SUMOBELT', 'Relic Sumo Belt'),                        # Grudgestone Quarry
}


def spec_of(mid):
    for f in sorted(glob.glob(os.path.join(SL.HERE, 'specs', '*.yaml'))):
        txt = open(f, encoding='utf-8').read()
        if ('\nid: %d\n' % mid) in ('\n' + txt) or ('id: %d\n' % mid) in txt:
            for chunk in txt.split('\n---\n'):
                doc = yaml.safe_load(chunk)
                if doc and doc.get('id') == mid:
                    return f
    raise SystemExit('story_relics: no spec for map %d' % mid)


def place(mid, x, y, old, relic, name):
    path = spec_of(mid)
    chunks = open(path, encoding='utf-8').read().split('\n---\n')
    for i, chunk in enumerate(chunks):
        doc = yaml.safe_load(chunk)
        if not doc or doc.get('id') != mid:
            continue
        evs = doc.get('events') or []
        ev = next((e for e in evs if e.get('type') == 'item' and list(e.get('at') or []) == [x, y]), None)
        if ev is None or ev.get('item') not in (old, relic):
            raise SystemExit('story_relics: map %d has no %s at (%d, %d) any more; read the map and update this '
                             'layer' % (mid, old, x, y))
        if ev.get('item') == relic and ev.get('name') == name:
            return 0
        ev['item'] = relic
        ev['name'] = name
        ev['story'] = 'relics'
        lines = chunk.split('\n')
        k = max(n for n, l in enumerate(lines) if l.startswith('events:'))
        chunks[i] = SL._events_chunk(lines, k, evs, i == len(chunks) - 1)
        open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
        return 1
    raise SystemExit('story_relics: no map %d in %s' % (mid, path))


def main():
    n = 0
    for mid, (x, y, old, relic, name) in sorted(RELICS.items()):
        n += place(mid, x, y, old, relic, name)
    print('story_relics: %d relic(s) placed this run, %d on the map in all' % (n, len(RELICS)))


if __name__ == '__main__':
    main()
