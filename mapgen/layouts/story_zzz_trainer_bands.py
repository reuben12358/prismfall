"""Trainer bands: each route and gym-floor trainer fights at its own map's cap (2026-12-15).

Reuben, 2026-12-15: "everything related to the games balance is upto u to fix, make sure its appropriately handled".

A trainer family ([CLASS, Name, version] in pbs/trainers.txt) is built for the cap of the map it was written for. In
Acts IV and V, 41 trainer events reuse an Act III family 10-30 levels under the map's cap (the Underveil and Gloaming
gym floors had 50-69 in front of Wardens at 84-91). Others reuse an Act V family on an earlier map: the Blind Road and
the Dry Tide had 93-95 at caps of 88 and 78. Shifting those families would break the map they were written for, so each
map gets its own version (81, or 82 for the second map of the same family). The version is the family's own team moved
to the band design/LEVEL_CURVE.md sets ("Trainer bands"):
- route trainers raised to cap - 5;
- gym floors raised to cap - 4;
- anything over the cap brought down to cap - 2.

Hard is v+100 and Casual v+200, as everywhere. This layer only adds the version number to those events' battle calls:
- `trainer: [CLASS, Name]` becomes `[CLASS, Name, V]`;
- the block form gets a `- V` line;
- a script's battle call (the TrainerBattle start with the class and name) gets `, V` before its closing bracket.

Nothing else in the spec changes. It runs last (story_zzz_*), so it applies after any layout regenerates these maps.
A second run changes nothing.

    python3 -I layouts/story_zzz_trainer_bands.py && python3 -I build.py <maps> --no-preview
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL

# map -> [(class, name, version)]
BANDS = {
    411: [('ENGINEER', 'Brace', 81), ('SUPERNERD', 'Garrod', 81)],
    412: [('SCIENTIST', 'Thora', 81), ('SUPERNERD', 'Nim', 81), ('COOLTRAINER_M', 'Galen', 81)],
    426: [('PSYCHIC_M', 'Thaddeus', 81), ('BURGLAR', 'Soot', 81)],
    431: [('BURGLAR', 'Tully', 81), ('BURGLAR', 'Latch', 81), ('GAMBLER', 'Jeb', 81)],
    432: [('ROCKER', 'Bragi', 81), ('LADY', 'Rosamund', 81), ('COOLTRAINER_F', 'Lucasta', 81)],
    451: [('LADY', 'Rosamund', 82), ('TWINS', 'Hans & Gretl', 81)],
    452: [('LADY', 'Arabella', 81), ('BEAUTY', 'Celandine', 81)],
    773: [('ENGINEER', 'Brace', 82), ('HIKER', 'Anselm', 81)],
    783: [('SUPERNERD', 'Lorimer', 81), ('ENGINEER', 'Halden', 81)],
    810: [('WELL_KEEPER', 'Nasim', 81), ('EMBALMER', 'Thessaly', 81)],
    820: [('BLACKBELT', 'Baz', 81), ('CRUSHGIRL', 'Zia', 81), ('POKEMONRANGER_F', 'Ivy', 81)],
    821: [('FISHERMAN', 'Aegir', 81), ('SAILOR', 'Rolf', 81)],
    822: [('SWIMMER_M', 'Havard', 81), ('SWIMMER_F', 'Marit', 81)],
    828: [('PAINTER', 'Odilon', 81)],
    832: [('BIRDKEEPER', 'Skye', 81), ('PSYCHIC_F', 'Astra', 81)],
    840: [('LAMP_RUNNER', 'Tansy', 81), ('WARDGUARD', 'Aldous', 81)],
    841: [('THORNWATCH', 'Brome', 81)],
    848: [('CANTOR', 'Anselm', 81)],
    850: [('BUGCATCHER', 'Jasper', 81), ('PICNICKER', 'Hattie', 81)],
    852: [('MOON_BROKER', 'Silas', 81), ('LANTERN_ACOLYTE', 'Osric', 81)],
    # 2026-12-19, the last road before Gym 18. These five families are also Gym 18's floor trainers and the old war
    # lines, at the cap with three and four fully evolved dragons, and on the Wyrmspine they fight in the Dragon's Den
    # (Dragon x1.5). Against the typical team at the cap the road won 16% (the Captain) to 80%; every other road of
    # Acts IV-V is 93-100%. The road versions are two levels down; the Captain's is three Pokemon with no Drought and
    # no Dragon attack on his Garchomp: 80-100% (design/ACTS45_DIFFICULTY.md).
    872: [('ASHKAAR_OFFICER', 'Captain', 81), ('ASHKAAR_EMBER_RIDER', 'Vharn', 81), ('ASHKAAR_EMBER_RIDER', 'Ashild', 81),
          ('ASHKAAR_EMBER_RIDER', 'Kessa', 81)],
    864: [('COOLCOUPLE', 'Hjal & Ama', 81)],
}


def spec_path(mid):
    d = os.path.join(SL.HERE, 'specs')
    return os.path.join(d, next(f for f in sorted(os.listdir(d)) if f.startswith('%d_' % mid) and f.endswith('.yaml')))


def apply(text, cls, name, ver):
    """Return (text, hits): the family's battle calls in this spec, pointed at version ver."""
    hits = 0
    n = re.escape(name)
    # flow form: trainer: [CLASS, Name] / [CLASS, Name, old]
    flow = re.compile(r'(trainer:\s*\[\s*%s\s*,\s*%s\s*)(?:,\s*\d+\s*)?\]' % (cls, n))
    text, k = flow.subn(lambda m: '%s, %d]' % (m.group(1).rstrip(), ver), text)
    hits += k
    # block form: trainer:\n  - CLASS\n  - Name\n(  - old\n)?
    block = re.compile(r'(\n(\s*)trainer:\n\s*- %s\n\s*- %s\n)(\s*- \d+\n)?' % (cls, n))
    def blk(m):
        return m.group(1) + '%s- %d\n' % (m.group(2), ver)
    text, k = block.subn(blk, text)
    hits += k
    # scripts: the battle call with the class and name (and an old version, if any), quotes escaped (\") or plain
    for q in (r'\\"', '"'):
        call = re.compile(r'(TrainerBattle\.start\(\s*:%s\s*,\s*%s%s%s)(?:\s*,\s*\d+)?\s*\)' % (cls, q, n, q))
        text, k = call.subn(lambda m: '%s, %d)' % (m.group(1), ver), text)
        hits += k
    return text, hits


def main():
    changed, missing = [], []
    for mid, fams in sorted(BANDS.items()):
        path = spec_path(mid)
        old = open(path, encoding='utf-8').read()
        text = old
        for cls, name, ver in fams:
            text, hits = apply(text, cls, name, ver)
            if not hits: missing.append('%d %s %s' % (mid, cls, name))
        if text != old:
            open(path, 'w', encoding='utf-8').write(text)
            changed.append(mid)
    for m in missing: print('story_zzz_trainer_bands: no battle call for %s - check by hand' % m)
    print('story_zzz_trainer_bands: %d spec(s) changed %s' % (len(changed), changed))


if __name__ == '__main__':
    main()
