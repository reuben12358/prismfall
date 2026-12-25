#!/usr/bin/env python3
"""The item curve (Claude, 2026-12-25): what the hand-placed item balls, gifts and berry plants hold.

Reuben, 2026-12-25: "i think we are getting 'special' items very quickly compared to reborn/rejuv, please compare how
they are rewarding held items vs how we are rewarding them out and balance accordingly". Measured from BIGJRA's two
walkthroughs against every source in the built game (design/ITEM_CURVE.md): Leftovers at 4 badges (Reborn 13,
Rejuvenation 17), Eviolite at 3 (9 in a shop, 13), an Assault Vest at 8 (14, 13) and ten of them, thirteen Expert
Belts from 5 badges (13), the Amulet Coin in Chapter 1 (14, 15), and the Earthquake, Ice Beam, Thunderbolt, Scald,
U-turn and Volt Switch TMs seven to twelve badges ahead of both.

The rule (design/content/item_curve.yaml, checked by tools/audit/item_curve.py): an item's first free copy comes no
sooner than the chapter the earlier of those two games gives it, and there are only a few. Vex's five offers stay
where they are: being far ahead of the curve is what he is selling. Evolution items and the Wardens' own TMs are
left alone.

This layer changes what a ball or a gift HOLDS, on the built specs, and the item's name in the giver's line where the
line says it (stand-in wording for Gemini: REVIEW 51). Nothing moves, nothing is added or removed. Run it after any
layer that rebuilds one of these events; a second run changes nothing.

    python3 -I mapgen/layouts/story_zzz_item_curve.py && (cd mapgen && python3 -I build.py --no-preview <the maps it names>)
"""
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPECS = os.path.join(HERE, 'specs')

# map: [(old, new)]   an item ball ("item: X")
BALLS = {
    155: [('SCOPELENS', 'WHITEHERB')],                           # Chapter 1 (Rejuvenation: 4 badges, for a trade)
    527: [('SHELLBELL', 'PEARL')], 565: [('SHELLBELL', 'BIGPEARL')],   # Chapters 1 and 3 (Rejuvenation: 6)
    608: [('LEFTOVERS', 'MAGICALSEED'), ('TM24', 'TM57')],       # Chapter 5: Leftovers, and Thunderbolt (now Charge Beam)
    613: [('BRIGHTPOWDER', 'MENTALHERB')],
    323: [('HEAVYDUTYBOOTS', 'POWERHERB')],
    768: [('LIFEORB', 'HEAVYDUTYBOOTS')],                        # Chapter 13: the Boots' one copy (Rejuvenation: 12 badges)
    811: [('ASSAULTVEST', 'ROCKYHELMET')],                       # Chapter 15: the first Rocky Helmet (both games: 14 badges)
    700: [('EXPERTBELT', 'TM81')],                               # Chapter 10: X-Scissor's new home (Rejuvenation: 6 badges)
    756: [('EXPERTBELT', 'TM24')],                               # Chapter 12, hidden: Thunderbolt's new home (Rejuvenation: 12)
    868: [('EXPERTBELT', 'TM26')],                               # Chapter 18: Earthquake's (16 and 17 badges)
    888: [('ABILITYPATCH', 'BIGNUGGET')],
    742: [('WISEGLASSES', 'BRIGHTPOWDER')],
    838: [('WISEGLASSES', 'TM49')],                              # Chapter 16: Scald's (16 and 14)
    426: [('EXPERTBELT', 'TM80')],                               # Chapter 16: Rock Slide's (17 and 13)
    666: [('TM26', 'TM50')],                                     # the Caldera: Overheat where Earthquake was
    684: [('TM80', 'TM39')],                                     # Rock Tomb where Rock Slide was
    525: [('TM81', 'BUGGEM')],                                   # Cocoonfall Hollow's ball (map 548: its spec file is 525_deepwood_cocoonfall.yaml)
    588: [('TM49', 'TM03')],                                     # Water Pulse where Scald was
}
# map: [(old, new, [(the giver's words, the words now)])]   a scripted gift (pbReceiveItem)
GIFTS = {
    140: [('AMULETCOIN', 'NUGGET', [('this Amulet Coin', 'this Nugget')])],
    263: [('EXPERTBELT', 'FOCUSSASH', [])],
    273: [('EXPERTBELT', 'MENTALHERB', [])],
    630: [('EXPERTBELT', 'CHARCOAL', [('Expert Belt and Full Heal', 'Charcoal and Full Heal')])],
    688: [('EXPERTBELT', 'BLACKBELT', [('a pristine Expert Belt', 'a pristine Black Belt')])],
    692: [('ASSAULTVEST', 'EJECTBUTTON', [('an Assault Vest and an Iron Ball', 'an Eject Button and an Iron Ball')])],
    698: [('LEFTOVERS', 'SHELLBELL', [('this Cleanse Tag and Leftovers from our stores', 'this Cleanse Tag and a Shell Bell from our stores')])],
    703: [('LEFTOVERS', 'WEAKNESSPOLICY', [])],
    561: [('HEAVYDUTYBOOTS', 'PROTECTIVEPADS', [('these Heavy-Duty Boots for climbing loose shale', 'these Protective Pads so loose shale never scrapes bare knuckles')])],
    525: [('BRIGHTPOWDER', 'BUGGEM', [])],                       # Shelly gives a Silver Powder already
    566: [('QUICKCLAW', 'MENTALHERB', [])],
    800: [('WISEGLASSES', 'AMULETCOIN', [])],                    # Chapter 15: the Amulet Coin's one copy (14 and 15 badges)
    160: [('TM43', 'TM34', [('this Volt Switch TM', 'this Shock Wave TM')])],
    # the three bonus rooms behind a real puzzle keep a strong prize, one that fits its chapter (their layouts say the same:
    # mapgen/layouts/extra_puzzles.py): Chapter 4's Eviolite is a Scope Lens, Chapter 9's Leftovers the Eviolite, and
    # Chapter 14's Ability Patch the Leftovers
    940: [('EVIOLITE', 'SCOPELENS', [('you already claimed the Eviolite', 'you already claimed the Scope Lens')])],
    943: [('LEFTOVERS', 'EVIOLITE', [('you already claimed the Leftovers', 'you already claimed the Eviolite')])],
    944: [('ABILITYPATCH', 'LEFTOVERS', [('you already claimed the Ability Patch', 'you already claimed the Leftovers')])],
    552: [('TM89', 'TM40', [('a U-turn TM\u2014never know when a clean exit saves a whole match!', 'an Aerial Ace TM\u2014a clean pivot out and a strike that never misses!')])],
}
# map: [(old, new)]   a berry plant; Lum Berries grew back from Chapter 2 (Reborn sells them at 13 badges, Rejuvenation hides one at 10)
BERRIES = {552: [('LUMBERRY', 'CHESTOBERRY')], 566: [('LUMBERRY', 'RAWSTBERRY')], 925: [('ASPEARBERRY', 'LUMBERRY')]}
# words only: the hatch to the X6 room names its prize (the room's own lines are mapgen/layouts/extra_puzzles.py)
WORDS = {185: [('EVIOLITE VAULT', 'LENS VAULT')]}


def flex(words):
    """the words as a spec may hold them: a space can be a folded line"""
    return re.compile(r'(?: |\\\n[ \t]*\\ |\n[ \t]+)'.join(re.escape(w) for w in words.split(' ')))


def main():
    changed = []; faults = []
    for mid in sorted(set(BALLS) | set(GIFTS) | set(BERRIES) | set(WORDS)):
        fs = glob.glob(os.path.join(SPECS, '%03d_*.yaml' % mid))
        if not fs: faults.append('%d: no spec' % mid); continue
        # a map built from two spec files (525): the pair is read as one text and written back in two
        parts = [open(f, encoding='utf-8').read() for f in fs]
        SEP = '\n#--- next spec file ---#\n'
        s = SEP.join(parts); o = s
        for old, new in BALLS.get(mid, []):
            s, n = re.subn(r'(\bitem: )%s\b' % old, r'\g<1>%s' % new, s)
            if n == 0 and not re.search(r'\bitem: %s\b' % new, s): faults.append('%d: no ball holds %s or %s' % (mid, old, new))
        for old, new, words in GIFTS.get(mid, []):
            s, n = re.subn(r'(pbReceiveItem\(:)%s\b' % old, r'\g<1>%s' % new, s)
            if n == 0 and not re.search(r'pbReceiveItem\(:%s\b' % new, s): faults.append('%d: no gift of %s or %s' % (mid, old, new))
            for a, b in words:
                s, n = flex(a).subn(b.replace('\\', '\\\\'), s)
                if n == 0 and not flex(b).search(s): faults.append('%d: neither "%s" nor "%s"' % (mid, a, b))
        for old, new in BERRIES.get(mid, []):
            s, n = re.subn(r'(\bberry: )%s\b' % old, r'\g<1>%s' % new, s)
            if n == 0 and not re.search(r'\bberry: %s\b' % new, s): faults.append('%d: no %s or %s plant' % (mid, old, new))
        for a, b in WORDS.get(mid, []):
            s, n = flex(a).subn(b, s)
            if n == 0 and not flex(b).search(s): faults.append('%d: neither "%s" nor "%s"' % (mid, a, b))
        if s != o:
            for f, part in zip(fs, s.split(SEP)): open(f, 'w', encoding='utf-8').write(part)
            changed.append(mid)
    for f in faults: print('FAULT', f)
    print('item curve: %d map(s) changed%s' % (len(changed), (': ' + ' '.join(str(m) for m in changed)) if changed else ''))
    return 1 if faults else 0


if __name__ == '__main__':
    sys.exit(main())
