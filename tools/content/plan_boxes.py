#!/usr/bin/env python3
"""Plan the puzzle boxes (mapgen/puzzles/boxes.py): where each goes, its parameters, its texts, its reward (Claude, 2026-12-20).

The quotas close the side-puzzle and puzzle-gated-Pokemon gaps that tools/audit/content_by_chapter.py measured on
2026-12-20 (design/CONTENT_BY_CHAPTER.md): BOXES[ch] boxes in Chapter ch, GIFTS[ch] of them holding a Pokemon.
Writes mapgen/puzzles/boxes_plan.json (the one source) and plugins/Prismfall Trials/144_EventMons_Boxes.rb (the
Pokemon). Re-running keeps every box already planned (same id, map, cells) and only adds what a quota still lacks.

Placement: maps of the chapter's segment (design/maps.json; no gyms, interiors, puzzle rooms), on cells a reboot save
walks to in that chapter and later (tools/audit/hub_spots.py's reach), the devices in a row two apart with room to
stand below each, clear of other events and arrivals, and not one of them a choke point.
Pokemon: base forms with their line floor (design/line_floors.json) at or under the badges held, no legendary,
mythical, Ultra Beast, Paradox or pseudo-legend line, no starter, none already an event Pokemon, none of Wardens
1-4's answers inside the gift horizon (design/warden_gates.json), preferring lines the game has nowhere else and the
types of the kingdom the box stands in.

    python3 -I tools/content/plan_boxes.py
"""
import glob
import json
import os
import random
import re
import subprocess
import sys
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'mapgen'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'audit'))
import hub_spots as H            # noqa: E402
from puzzles import boxes as B   # noqa: E402

RC, R, M = H.RC, H.R, H.M
PLAN = B.PLAN
MONS_RB = os.path.join(ROOT, 'plugins', 'Prismfall Trials', '144_EventMons_Boxes.rb')
#            ch:  1  2  3  4  5  6   7  8  9 10 11  12 13 14 15 16  17 18
BOXES = dict(zip(range(1, 19), [2, 3, 2, 3, 3, 4, 18, 9, 9, 7, 6, 10, 7, 9, 8, 7, 10, 4]))
GIFTS = dict(zip(range(1, 19), [2, 3, 2, 2, 3, 4, 4, 9, 2, 3, 2, 10, 7, 6, 5, 1, 6, 2]))
CAPS = [25, 30, 35, 40, 44, 48, 52, 55, 59, 63, 67, 70, 74, 78, 82, 85, 88, 90]
SKIP_KINDS = {'gym', 'interior'}
GENERATED = set(range(150, 155)) | {130, 131, 872} | set(range(940, 946))   # specs a generator rewrites on build; puzzle rooms
SPRITES = {'dials': 'Object rock', 'sequence': 'pf_g14_bell', 'levers': 'Object rock', 'swaps': 'Object boulder',
           'logic': 'Object boulder', 'riddle': 'pf_veil_shrine'}
PLAQUE = 'Object rock'

THEMES = {
    'Elowen':     {'types': ['GRASS', 'BUG', 'FAIRY', 'NORMAL'], 'lamp': 'lantern-cocoons', 'sprite': 'pf_lantern_cocoon',
                   'symbols': ['Leaf', 'Bloom', 'Seed', 'Root'], 'tokens': ['acorn', 'feather', 'pebble', 'shell', 'pinecone'],
                   'place': 'wayshrine'},
    'Isenmar':    {'types': ['ICE', 'WATER'], 'lamp': 'rune-lamps', 'sprite': 'Object rock',
                   'symbols': ['Ice', 'Wave', 'Whale', 'Star'], 'tokens': ['tusk', 'net-float', 'rune', 'harpoon tip', 'whetstone'],
                   'place': 'rune-cairn'},
    'Zenith':     {'types': ['ELECTRIC', 'STEEL'], 'lamp': 'relay lamps', 'sprite': 'pf_g13_lamp',
                   'symbols': ['Bolt', 'Gear', 'Spark', 'Coil'], 'tokens': ['fuse', 'valve', 'cog', 'diode', 'spring'],
                   'place': 'junction box'},
    'Ossaria':    {'types': ['GROUND', 'PSYCHIC', 'ROCK'], 'lamp': 'glyph-lamps', 'sprite': 'Object rock',
                   'symbols': ['Sun', 'Eye', 'Bone', 'Dune'], 'tokens': ['scarab', 'shard', 'scroll', 'amber', 'tablet'],
                   'place': 'obelisk'},
    'Ashkaar':    {'types': ['FIRE', 'FIGHTING'], 'lamp': 'braziers', 'sprite': 'pf_suncourt_lamp',
                   'symbols': ['Flame', 'Ember', 'Ash', 'Blade'], 'tokens': ['ingot', 'tooth', 'brand', 'coal', 'horn'],
                   'place': 'war-shrine'},
    'Nadir':      {'types': ['POISON', 'DARK'], 'lamp': 'gutter-lamps', 'sprite': 'pf_g14_bell',
                   'symbols': ['Coin', 'Key', 'Rat', 'Lamp'], 'tokens': ['button', 'bottle cap', 'key', 'coin', 'marble'],
                   'place': 'sump-gate'},
    'Antumbra':   {'types': ['GHOST', 'PSYCHIC', 'DARK'], 'lamp': 'mirror-lamps', 'sprite': 'pf_veil_shrine',
                   'symbols': ['Moon', 'Veil', 'Eye', 'Star'], 'tokens': ['mask', 'candle', 'mirror', 'bell', 'thread'],
                   'place': 'mirror-shrine'},
    'Crownhaven': {'types': ['FAIRY', 'DRAGON', 'NORMAL'], 'lamp': 'crown-lamps', 'sprite': 'pf_g14_bell',
                   'symbols': ['Crown', 'Rose', 'Shield', 'Star'], 'tokens': ['crown', 'rose', 'seal', 'ribbon', 'medal'],
                   'place': 'herald-stone'},
}
ANSWERS = {1: ['FIGHTING', 'GHOST'], 2: ['FIRE', 'FLYING', 'ROCK'], 3: ['ELECTRIC', 'GRASS'], 4: ['GROUND']}
EXCLUDE = set('''TYPENULL SILVALLY COSMOG COSMOEM KUBFU URSHIFU PHIONE MANAPHY MELTAN MELMETAL POIPOLE NAGANADEL NIHILEGO
BUZZWOLE PHEROMOSA XURKITREE CELESTEELA KARTANA GUZZLORD STAKATAKA BLACEPHALON ZYGARDE GREATTUSK SCREAMTAIL BRUTEBONNET
FLUTTERMANE SLITHERWING SANDYSHOCKS IRONTREADS IRONBUNDLE IRONHANDS IRONJUGULIS IRONMOTH IRONTHORNS ROARINGMOON
IRONVALIANT WALKINGWAKE IRONLEAVES GOUGINGFIRE RAGINGBOLT IRONBOULDER IRONCROWN WOCHIEN CHIENPAO TINGLU CHIYU OKIDOGI
MUNKIDORI FEZANDIPITI OGERPON TERAPAGOS PECHARUNT KORAIDON MIRAIDON UNOWN SMEARGLE DITTO SHEDINJA'''.split())
# What a side cave or an item box holds besides its one extra (2026-12-25, the item curve: design/content/item_curve.yaml).
# Until then every cave and box from Chapter 6 on held a PP Up, a PP Max or an Ability Capsule (Chapter 18: an Ability Patch):
# 57 Capsules, 35 PP Max and 38 PP Ups from the caves alone, where Reborn and Rejuvenation hand out about a dozen of each in a
# whole game. Now: Ethers and Elixirs, Revives, one Heart Scale, and a PP Up from Chapter 16.
ITEMS = {1: [['GREATBALL', 3], ['SUPERPOTION', 2]], 2: [['GREATBALL', 3], ['EXPCANDYS', 2]], 3: [['EXPCANDYS', 3], ['ETHER', 1]],
         4: [['ULTRABALL', 2], ['EXPCANDYM', 2]], 5: [['EXPCANDYM', 2], ['HEARTSCALE', 1]], 6: [['ULTRABALL', 3], ['ETHER', 1]],
         7: [['EXPCANDYM', 3], ['HEARTSCALE', 1]], 8: [['EXPCANDYM', 3], ['ELIXIR', 1]], 9: [['EXPCANDYL', 2], ['HEARTSCALE', 1]],
         10: [['EXPCANDYL', 2], ['MAXETHER', 1]], 11: [['EXPCANDYL', 3], ['REVIVE', 2]], 12: [['EXPCANDYL', 3], ['MAXETHER', 1]],
         13: [['EXPCANDYL', 3], ['MAXELIXIR', 1]], 14: [['EXPCANDYXL', 1], ['MAXETHER', 1]], 15: [['EXPCANDYXL', 2], ['MAXELIXIR', 1]],
         16: [['EXPCANDYXL', 2], ['PPUP', 1]], 17: [['EXPCANDYXL', 2], ['MAXREVIVE', 1]], 18: [['EXPCANDYXL', 3], ['PPUP', 1]]}
# The extra. Nine strong held items came out of it the same day (Eviolite, Rocky Helmet, Weakness Policy, Muscle Band, Wise Glasses,
# Scope Lens, Quick Claw, Shell Bell, and the Ability Capsule): each is placed by hand where the curve allows it. In their places,
# at the same positions so no other cave changes: field seeds, the one-use herbs, a Max Ether and a Big Nugget.
EXTRA_ITEMS = ['MIRACLESEED', 'CHARCOAL', 'MYSTICWATER', 'MAGNET', 'NEVERMELTICE', 'BLACKBELT', 'POISONBARB', 'SOFTSAND',
               'SHARPBEAK', 'TWISTEDSPOON', 'SILVERPOWDER', 'HARDSTONE', 'SPELLTAG', 'DRAGONFANG', 'BLACKGLASSES', 'METALCOAT',
               'SILKSCARF', 'FIRESTONE', 'WATERSTONE', 'THUNDERSTONE', 'LEAFSTONE', 'MOONSTONE', 'SUNSTONE', 'DUSKSTONE',
               'SHINYSTONE', 'DAWNSTONE', 'ICESTONE', 'ELEMENTALSEED', 'MAGICALSEED', 'TELLURICSEED', 'SYNTHETICSEED', 'WIDELENS',
               'MENTALHERB', 'POWERHERB', 'MAXETHER', 'BIGNUGGET', 'WHITEHERB']

RIDDLES = [
    ("I copy whatever stands in front of me and have no face of my own.", ["Ditto", "Mimikyu", "Zoroark", "Kecleon"], 0),
    ("I wear a rag-doll cloak so I will be loved, and no one has seen what is under it.", ["Mimikyu", "Banette", "Sableye", "Duskull"], 0),
    ("My tail is a brush, and every wall I pass becomes a page.", ["Smeargle", "Aipom", "Kecleon", "Sentret"], 0),
    ("I point north whatever you do, and I sulk if you turn me.", ["Nosepass", "Magnemite", "Bronzor", "Baltoy"], 0),
    ("I sing a lullaby, and when you wake there is ink on your face.", ["Jigglypuff", "Meloetta", "Chatot", "Swablu"], 0),
    ("One stone or another and I become something new; seven times over I could.", ["Eevee", "Pikachu", "Gloom", "Tyrogue"], 0),
    ("Three of me, held together by our own pull, make one.", ["Magneton", "Dugtrio", "Exeggcute", "Combee"], 0),
    ("I carve a house out of a stone and carry it on my back.", ["Dwebble", "Shuckle", "Slowbro", "Torkoal"], 0),
    ("Water puts me out, I burn grass, and rock is my bane.", ["Fire", "Ice", "Bug", "Steel"], 0),
    ("Ghosts pass through me and I through them, and fighting is my fear.", ["Normal", "Psychic", "Dark", "Fairy"], 0),
    ("The ground cannot touch me, and lightning is my match.", ["Flying", "Water", "Bug", "Grass"], 0),
    ("Poison cannot harm me, and I cannot be poisoned.", ["Steel", "Rock", "Fairy", "Ghost"], 0),
    ("Dragons cannot harm me at all.", ["Fairy", "Ice", "Steel", "Dragon"], 0),
    ("The only type the Psychic cannot touch.", ["Dark", "Ghost", "Steel", "Psychic"], 0),
    ("The more of me you take, the more of me you leave behind.", ["Footsteps", "Breath", "Time", "Holes"], 0),
    ("I have a mouth and never eat, a bed and never sleep.", ["A river", "A cave", "A Snorlax", "A road"], 0),
    ("I have keys, and I open no lock.", ["A piano", "A gaol", "A map", "A door"], 0),
    ("I speak without a mouth and answer only what you say.", ["An echo", "A Chatot", "A letter", "A ghost"], 0),
    ("Say my name and you break me.", ["Silence", "A promise", "A spell", "Glass"], 0),
    ("I have hands and no fingers, a face and no eyes.", ["A clock", "A statue", "A glove", "A Golett"], 0),
    ("I grow wetter the more I dry.", ["A towel", "A sponge", "A river", "Rain"], 0),
    ("I have one eye and cannot see.", ["A needle", "A storm", "A Staryu", "A potato"], 0),
    ("I travel the whole world and never leave my corner.", ["A stamp", "The moon", "A shadow", "A Wingull"], 0),
    ("Light as a feather, and the strongest Machamp can't hold me for long.", ["Breath", "A Pidgey", "Smoke", "A thought"], 0),
]


def spec_index():
    out = {}
    for f in glob.glob(os.path.join(ROOT, 'mapgen', 'specs', '*.yaml')):
        for m in re.finditer(r'^id: (\d+)', open(f, encoding='utf-8').read(), re.M):
            out.setdefault(int(m.group(1)), os.path.basename(f))
    return out


def maps_json():
    return {m['id']: m for m in json.load(open(os.path.join(ROOT, 'design', 'maps.json'), encoding='utf-8'))['maps']}


def theme_of(m):
    k = m.get('kingdom') or 'Elowen'
    for name in THEMES:
        if name in k: return name
    return 'Elowen'


# ---- placement --------------------------------------------------------------------------------------------------
_maps = {}


def load_all():
    if not _maps:
        for f in glob.glob(os.path.join(ROOT, 'maps_out', 'Data', 'Map[0-9]*.rxdata')):
            _maps[int(re.search(r'Map(\d+)', f).group(1))] = M.load_file(f)
    return _maps


_RC = []


def build_reach(mid):
    """the build's own reach (mapgen/reach.py: arrivals, connected edges, Fly spots) - what its REACH check tests"""
    if not _RC:
        import yaml
        import reach as RCm
        specs = []
        for f in sorted(glob.glob(os.path.join(ROOT, 'mapgen', 'specs', '*.yaml'))):
            for sp in yaml.safe_load_all(open(f, encoding='utf-8')):
                if sp: specs.append(sp)
        _RC.append(RCm.Reach(specs))
    try:
        seen, _start = _RC[0].solve(mid)
    except Exception:
        return set()
    return set(seen)


def open_cells(mid, ch, gone):
    maps = load_all()
    m = maps[mid]
    arr = H.arrivals(maps, mid)
    common = build_reach(mid)
    sides = _RC[0].sides.get(mid, set())
    V0 = RC.MapView(mid, m, R.tilesets()[m.tileset_id])
    edge = [(x, y) for x in range(m.width) for y in range(m.height)
            if ((x == 0 and 'W' in sides) or (x == m.width - 1 and 'E' in sides) or (y == 0 and 'N' in sides)
                or (y == m.height - 1 and 'S' in sides)) and V0.steps(x, y)]
    for c in sorted({ch, (ch + 20) // 2, 20}):
        _V, seen = H.reach_at(mid, m, gone, c, arr + edge)
        common &= seen
    return m, arr, common


def find_row(m, arr, common, taken, k):
    evcells = {(ev.x, ev.y) for ev in m.events.values()} | taken
    base = H.pieces(common)
    cand = []
    for (x, y) in sorted(common):
        cells = [(x + 2 * i, y) for i in range(k)]
        if not all(c in common and (c[0], c[1] + 1) in common for c in cells): continue
        if any(cx < 2 or cy < 2 or cx > m.width - 3 or cy > m.height - 3 for cx, cy in cells): continue
        if any(abs(ex - cx) <= 2 and abs(ey - cy) <= 2 for ex, ey in evcells for cx, cy in cells): continue
        if any(abs(sx - cx) + abs(sy - cy) <= 5 for sx, sy in arr for cx, cy in cells): continue
        cand.append(cells)
    random.Random(hash((m.width, m.height, k, len(common)))).shuffle(cand)
    for cells in cand[:400]:
        if H.pieces(common - set(cells)) == base: return cells
    return None


# ---- parameters -------------------------------------------------------------------------------------------------
def band(ch):
    return {1: (3, 4), 2: (3, 5), 3: (3, 5), 4: (4, 6)}.get(ch, (4, 7) if ch <= 8 else (5, 9) if ch <= 12 else (6, 11) if ch <= 16 else (7, 13))


def families(ch):
    fam = ['toggle', 'dials', 'sequence', 'riddle']
    if ch >= 3: fam += ['logic', 'swaps']
    if ch >= 5: fam += ['levers']
    return fam


RIDDLES_LEFT = []
USED = set()


def make_params(fam, ch, rng, th):
    lo, hi = band(ch)
    if fam == 'levers': lo, hi = (4, 8) if ch <= 12 else (5, 9)   # each lever adds at most one to its bars: depth comes from jams
    if fam == 'swaps': lo = min(lo, 6)
    if fam == 'toggle': lo = min(lo, 3 if ch <= 3 else 4 if ch <= 8 else 5)                            # a lamp is never worth touching twice: depth is at most the lamps
    for _ in range(20000):
        if fam == 'toggle':
            n = rng.randint(3, 4 if ch <= 3 else 5 if ch <= 8 else 6 if ch <= 12 else 7)
            pat = rng.choice(['line', 'ring'] if ch < 8 else ['line', 'ring', 'skip'])
            links = []
            for i in range(n):
                if pat == 'line': l = [j for j in (i - 1, i, i + 1) if 0 <= j < n]
                elif pat == 'ring': l = sorted({(i - 1) % n, i, (i + 1) % n})
                else: l = sorted({i, (i + 2) % n})
                links.append(l)
            p = {'links': links, 'pattern': pat, 'start': [rng.randint(0, 1) for _ in range(n)]}
        elif fam == 'dials':
            n = rng.randint(3, 4 if ch <= 6 else 5)
            k = 3 if ch <= 6 else rng.choice([3, 4])
            pat = rng.choice(['right', 'both'])
            links = [sorted({i, i + 1}) if i + 1 < n else [i] for i in range(n)] if pat == 'right' else \
                    [sorted(j for j in (i - 1, i, i + 1) if 0 <= j < n) for i in range(n)]
            p = {'links': links, 'pattern': pat, 'k': k, 'symbols': th['symbols'][:k],
                 'start': [rng.randrange(k) for _ in range(n)], 'target': [rng.randrange(k) for _ in range(n)]}
        elif fam == 'sequence':
            n = rng.randint(3, 4 if ch <= 4 else 5 if ch <= 10 else 6)
            notch = rng.sample(range(1, 10), n)
            asc = rng.random() < 0.5
            order = sorted(range(n), key=lambda i: notch[i], reverse=not asc)
            if order in (list(range(n)), list(range(n))[::-1]): continue      # never simply left to right (or back)
            p = {'notches': notch, 'order': order, 'asc': asc, 'start': [0],
                 'looks': ['A bell with %s notch%s filed into its rim.' % (w(v), '' if v == 1 else 'es') for v in notch]}
            p['moves'] = n
            return p
        elif fam == 'levers':
            nb = rng.randint(2, 3 if ch <= 10 else 4)
            nl = rng.randint(nb + 1, nb + 2 if ch <= 12 else nb + 3)
            top = 3 if ch <= 8 else 4 if ch <= 14 else 5
            links = [sorted(rng.sample(range(nb), rng.randint(1, min(2, nb)))) for _ in range(nl)]
            start = [rng.randint(0, top - 2) for _ in range(nb)]
            p = {'links': links, 'top': top, 'target': [top] * nb, 'start': start + [0] * nl,
                 'bars': [th['symbols'][j] + '-bar' for j in range(nb)]}
        elif fam == 'swaps':
            n = rng.randint(3, 4 if ch <= 10 else 6)
            want = rng.randint(2, 3 if ch <= 8 else 4)
            pairs = []
            while len(pairs) < min(want, n * (n - 1) // 2):
                a, c = sorted(rng.sample(range(n), 2))
                if [a, c] not in pairs: pairs.append([a, c])
            perm = list(range(n)); rng.shuffle(perm)
            p = {'pairs': pairs, 'tokens': th['tokens'][:n], 'start': perm}
        elif fam == 'logic':
            n = 3 if ch <= 8 else rng.choice([3, 4])
            rule = rng.choice(['one_truth', 'one_lie'])
            sts = []
            for i in range(n):
                kind = rng.choice(['me', 'not_me', 'is', 'not'])
                x = i if kind in ('me', 'not_me') else rng.choice([j for j in range(n) if j != i])
                sts.append([kind, x])
            if len({tuple(x) for x in sts}) < n: continue                      # no two statues say the same thing
            p = {'statements': sts, 'rule': rule}
            ans = B.logic_answers(p)
            if len(ans) != 1: continue
            p['answer'] = ans[0]
            p['says'] = ['Statue %d: "%s"' % (i + 1, say(st)) for i, st in enumerate(sts)]
            return p
        elif fam == 'riddle':
            if not RIDDLES_LEFT: RIDDLES_LEFT.extend(rng.sample(RIDDLES, len(RIDDLES)))
            q, choices, ans = RIDDLES_LEFT.pop()
            order = list(range(len(choices))); rng.shuffle(order)
            return {'question': q, 'choices': [choices[i] for i in order], 'answer': order.index(ans)}
        trial = {'family': fam, 'params': p, 'id': 'x', 'map': 0}
        sig = (fam, json.dumps(p, sort_keys=True))
        if sig in USED and _ < 15000: continue                                 # no two boxes alike while there is room
        if naive_solves(trial): continue                                      # touching every device once, in a row, is not the answer
        n_moves = B.shortest(trial)
        if n_moves is None or not lo <= n_moves <= hi: continue
        p['moves'] = n_moves
        USED.add(sig)
        return p
    raise SystemExit('plan_boxes: no %s parameters for Chapter %d' % (fam, ch))


def naive_solves(b):
    act, goal = B.actions(b)
    s = tuple(b['params']['start'])
    for i in range(len(act(s)) if b['family'] != 'levers' else len(b['params']['links'])):
        moves = act(s)
        lab = {'toggle': 'lamp', 'dials': 'dial', 'swaps': 'lever'}.get(b['family'], 'lever')
        nxt = [t for l, t in moves if l.split()[0] == lab and int(l.split()[1]) == i + 1]
        if not nxt: return False
        s = nxt[0]
        if goal(s): return True
    return False


def an(word): return ('an ' if word[0] in 'aeiou' else 'a ') + word


WORDS = 'zero one two three four five six seven eight nine'.split()


def w(v): return WORDS[v]


def say(st):
    kind, x = st
    return {'me': 'The key is under me.', 'not_me': 'The key is not under me.',
            'is': 'The key is under Statue %d.' % (x + 1), 'not': 'The key is not under Statue %d.' % (x + 1)}[kind]


def texts(fam, p, th, name):
    lamp = th['lamp']
    t = {'solved_plaque': '%s has given up its prize.' % name, 'solved_device': 'It is quiet now. The puzzle is solved.'}
    if fam == 'toggle':
        rule = {'line': 'touching one switches it and the ones beside it',
                'ring': 'touching one switches it and the ones beside it, and the two ends count as neighbours',
                'skip': 'touching one switches it and the one two along (the count wraps round)'}[p['pattern']]
        t.update(plaque=['%s: %d %s, wired so that %s.' % (name, len(p['links']), lamp, rule), 'Light them all.'],
                 device='%s {1} of %d: {2}' % (lamp.capitalize().rstrip('s'), len(p['links'])), ask='Touch it?',
                 win='Every one of the %s burns at once, and something clicks open.' % lamp)
    elif fam == 'dials':
        rule = 'turning a dial turns the one to its right as well' if p['pattern'] == 'right' else \
               'turning a dial turns the ones on either side as well'
        t.update(plaque=['%s: %d dials, each showing %s; %s.' % (name, len(p['links']), ', '.join(p['symbols']), rule),
                         'Carved beneath: %s.' % ' · '.join(p['symbols'][v] for v in p['target'])],
                 device='Dial {1} shows {2}.', ask='Turn it?', win='The dials lock into place with a heavy clunk.')
    elif fam == 'sequence':
        t.update(plaque=['%s: %d bells on a beam.' % (name, len(p['order'])),
                         '"Ring us from the %s to the %s."' % (('fewest notches', 'most') if p['asc'] else ('most notches', 'fewest'))],
                 ask='Ring it?', right='It rings true. ({1} of {2})', wrong='A sour note. The bells go still: start again.',
                 win='The last bell rings, and the beam lowers something into reach.')
    elif fam == 'levers':
        chains = '; '.join('lever %d to the %s' % (i + 1, ' and the '.join(p['bars'][j] for j in l)) for i, l in enumerate(p['links']))
        t.update(plaque=['%s: %d bars, each at a notch from 0 to %d.' % (name, len(p['target']), p['top']),
                         'Chains run from %s.' % chains,
                         'Pulling a lever down raises the bars it is chained to by one; pushing it back up lowers them.',
                         'Bring every bar to %d.' % p['top']],
                 device='Lever {1} is {2}.', up='up', down='down', ask='Move it?',
                 jam="It won't move: one of its bars is already at its limit.", win='Every bar reaches the mark together.')
    elif fam == 'swaps':
        t.update(plaque=['%s: %d pedestals, each holding a keepsake.' % (name, len(p['tokens'])),
                         'Each lever swaps two pedestals. Set them in this order: %s.' % ', '.join(sorted(p['tokens'], key=p['tokens'].index))],
                 device='Lever {1} swaps pedestals {2} and {3}.', ask='Pull it?', win='The pedestals sink a little: the order is right.')
    elif fam == 'logic':
        rule = 'Exactly one of us tells the truth.' if p['rule'] == 'one_truth' else 'Exactly one of us lies.'
        t.update(plaque=['%s: %d statues guard one key.' % (name, len(p['statements'])), '"%s"' % rule],
                 ask='Search under this statue?', wrong='Nothing here, and the stone bites back: your team is hurt.',
                 win="There it is, under the honest stone.")
    elif fam == 'riddle':
        t.update(plaque=['%s: %s with a riddle cut into it.' % (name, an(th['place']))], riddle=[p['question']],
                 ask='What is the answer?', wrong="Wrong. The %s's light flares and stings your team." % th['place'],
                 win='The %s glows, and opens.' % th['place'])
    return t


# ---- Pokemon ----------------------------------------------------------------------------------------------------
def species_data():
    env = dict(os.environ, PRISM_RUN_DIR=os.environ.get('PRISM_RUN_DIR', '/home/claude/run_trhA'))
    out = subprocess.run(['ruby', 'tools/content/species_dump.rb'], cwd=ROOT, capture_output=True, text=True, env=env, timeout=600)
    line = [l for l in out.stdout.splitlines() if l.startswith('{')]
    if not line: raise SystemExit('plan_boxes: species_dump.rb failed: %s' % out.stderr[-400:])
    return json.loads(line[-1])


_CT = None


def counters_ahead(s, b):
    """s's line completely counters a Warden within counter_horizon of b badges (Reuben 2026-12-21; the rule and the
    test are tools/validate_encounters.py's counters(), for gifts the same as for the wild)"""
    global _CT
    if _CT is None:
        sys.path.insert(0, os.path.join(ROOT, 'tools'))
        import validate_encounters as V
        g = json.load(open(os.path.join(ROOT, 'design', 'warden_gates.json'), encoding='utf-8'))
        _CT = (V, V.apply_velmora(V.parse_species('/home/claude/ref/ebdx_renovation/PBS')[0]), g['wardens'], g['rules'])
    V, sp, ws, r = _CT
    hz, last = r.get('counter_horizon', 0), r.get('counter_last_gym', 18)
    return s in sp and any(w['n'] - hz <= b < w['n'] and w['n'] <= last and V.counters(sp, s, w, V.SE_ON) for w in ws)


def gift_pool(b, theme, used, sd, floors, have, starters):
    """base forms whose whole line is within its floor at b badges and answers no Warden still ahead (the 12-19 slate's
    guard, run_break_guards.rb, applies the same rules; a line with no floor is all D band, open from the start). Lines
    the game has nowhere else come first, then the strongest band open at b badges, then the kingdom's types."""
    pseudo = set(json.load(open(os.path.join(ROOT, 'design', 'warden_gates.json')))['rules']['pseudo_legend_roots'])
    bad_flags = {'Legendary', 'Mythical', 'UltraBeast', 'Paradox'}
    pool = []
    for s, d in sd.items():
        if d['prev'] or s in EXCLUDE or s in used or s in starters or s in pseudo: continue
        line = [x for x in d['family'] if x in sd]
        if any(x in EXCLUDE or x in used or bad_flags & set(sd[x]['flags']) or sd[x]['bst'] >= 570 for x in line): continue
        if max(floors.get(x, 0) for x in line) > b: continue
        types = {t for x in line for t in sd[x]['types']}
        if any(set(ANSWERS[n]) & types for n in range(b + 1, 5)): continue
        if counters_ahead(s, b): continue
        top = max(floors.get(x, 0) for x in line)
        score = (0 if s not in have else 1, -top, 0 if set(THEMES[theme]['types']) & set(d['types']) else 1, s)
        pool.append((score, s))
    pool.sort()
    return [s for _sc, s in pool]


def main():
    by = maps_json()
    gone = H.retired()
    specs = spec_index()
    plan = B.load_plan()
    names = {b['name'] for b in plan}
    kept = {b['id']: b for b in plan}
    docs = json.loads(subprocess.run(['ruby', 'tools/trials_docs.rb', '--json'], cwd=ROOT, capture_output=True, text=True).stdout)
    em_species = {m['species'] for m in docs['mons'] if not m['id'].startswith('BOX_')}
    cfg = open(os.path.join(ROOT, 'plugins', 'Prismfall Core', '001_Config.rb'), encoding='utf-8').read()
    starters = set(re.findall(r':([A-Z0-9_]+)', cfg[cfg.index('STARTER_LINES'):cfg.index('STARTER_LINES') + 5000]))
    have = {row.split(',')[1] for row in open(os.path.join(ROOT, 'design', 'pokemon_by_badge.csv'), encoding='utf-8').read().splitlines()[1:] if row}
    floors = json.load(open(os.path.join(ROOT, 'design', 'line_floors.json')))
    sd = species_data()
    used = set(em_species) | {b['mon_species'] for b in plan if b.get('mon_species')}
    for b in plan:      # a kept box whose Pokemon now completely counters a Warden ahead gets another (2026-12-21)
        if b.get('mon_species') and counters_ahead(b['mon_species'], b['chapter'] - 1):
            pool = gift_pool(b['chapter'] - 1, b['theme'], used, sd, floors, have, starters)
            if not pool: raise SystemExit('plan_boxes: no species for %s' % b['id'])
            print('re-picked %s: %s -> %s' % (b['id'], b['mon_species'], pool[0]))
            b['mon_species'] = pool[0]; used.add(pool[0])
    taken = {}
    for b in plan:
        taken.setdefault(b['map'], set()).update(tuple(c) for c in b['cells'])
    rng = random.Random(20261220)
    new = []
    for ch in range(1, 19):
        have_ch = [b for b in plan if b['chapter'] == ch]
        need = BOXES[ch] - len(have_ch)
        gifts_have = sum(1 for b in have_ch if b.get('mon'))
        if need <= 0: continue
        cands = sorted(mid for mid, m in by.items() if m.get('segment') == ch - 1 and m.get('kind') not in SKIP_KINDS
                       and mid not in GENERATED and mid in specs and os.path.exists(os.path.join(ROOT, 'maps_out', 'Data', 'Map%03d.rxdata' % mid)))
        rng.shuffle(cands)
        per_map = {mid: sum(1 for b in plan + new if b['map'] == mid) for mid in cands}
        cache = {}
        fams = families(ch)
        i = 0
        while need > 0:
            fam = fams[(len(have_ch) + i) % len(fams)]
            params = make_params(fam, ch, rng, THEMES['Elowen'])
            k = {'toggle': len(params.get('links', [])), 'dials': len(params.get('links', [])),
                 'sequence': len(params.get('order', [])), 'levers': len(params.get('links', [])),
                 'swaps': len(params.get('pairs', [])), 'logic': len(params.get('statements', [])), 'riddle': 1}[fam] + 1
            placed = None
            for mid in sorted(cands, key=lambda x: per_map[x]):
                th = THEMES[theme_of(by[mid])]
                if fam == 'dials': params['symbols'] = th['symbols'][:params['k']]
                if fam == 'swaps': params['tokens'] = th['tokens'][:len(params['start'])]
                if fam == 'levers': params['bars'] = [th['symbols'][j] + '-bar' for j in range(len(params['target']))]
                if mid not in cache: cache[mid] = open_cells(mid, ch, gone.get(mid, set()))
                m, arr, common = cache[mid]
                cells = find_row(m, arr, common, taken.get(mid, set()), k)
                if cells:
                    placed = (mid, th, params, cells); break
            if not placed: raise SystemExit('plan_boxes: no room for a %s box in Chapter %d' % (fam, ch))
            mid, th, params, cells = placed
            bid = 'c%02d_%s_%d' % (ch, fam[:3], len(have_ch) + i + 1)
            tname = theme_of(by[mid])
            name = 'The %s %s' % (by[mid]['name'].split(' - ')[0].replace('The ', ''), {'toggle': 'Lamps', 'dials': 'Dials', 'sequence': 'Bells',
                    'levers': 'Levers', 'swaps': 'Pedestals', 'logic': 'Statues', 'riddle': 'Riddle Stone'}[fam])
            base, n2 = name, 2
            while name in names:
                name = '%s %s' % (base, ['', '', 'II', 'III', 'IV', 'V'][n2]); n2 += 1
            names.add(name)
            box = {'id': bid, 'chapter': ch, 'family': fam, 'map': mid, 'spec': specs[mid], 'theme': tname, 'name': name, 'params': params,
                   'sprite': th['sprite'] if fam == 'toggle' else SPRITES[fam], 'plaque_sprite': PLAQUE,
                   'cells': [list(c) for c in cells], 'texts': texts(fam, params, th, name)}
            items = [list(x) for x in ITEMS[ch]]
            if rng.random() < 0.5: items.append([rng.choice(EXTRA_ITEMS), 1])
            reward = {'items': items}
            if gifts_have < GIFTS[ch]:
                pool = gift_pool(ch - 1, tname, used, sd, floors, have, starters)
                if pool:
                    sp = pool[0]; used.add(sp); gifts_have += 1
                    box['mon'] = 'BOX_%s' % bid.upper(); box['mon_species'] = sp
                    reward = {'items': items[:1], 'mon': box['mon']}
            box['reward'] = reward
            taken.setdefault(mid, set()).update(tuple(c) for c in cells)
            per_map[mid] += 1
            new.append(box); need -= 1; i += 1
            print('ch%d %s on %d (%s)%s' % (ch, bid, mid, by[mid]['name'], (' + ' + box['mon_species']) if box.get('mon') else ''))
    allb = plan + new
    for b in allb: b['solution'] = B.solve_path(b)
    json.dump({'about': 'mapgen/puzzles/boxes.py (plan written by tools/content/plan_boxes.py)', 'boxes': allb},
              open(PLAN, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    write_mons(allb, by)
    print('plan_boxes: %d boxes (%d new), %d with a Pokemon' % (len(allb), len(new), sum(1 for b in allb if b.get('mon'))))


NATURES = ['HARDY', 'BOLD', 'MODEST', 'CALM', 'TIMID', 'JOLLY', 'ADAMANT', 'CAREFUL', 'IMPISH', 'NAIVE']


def write_mons(allb, by):
    L = ['#===============================================================================',
         '# Prismfall Trials - 144 The puzzle boxes\' Pokemon (GENERATED by tools/content/plan_boxes.py; do not edit)',
         '#-------------------------------------------------------------------------------',
         '# One Pokemon in each box that holds one (mapgen/puzzles/boxes_plan.json; the engine is Puzzles 009). Base forms,',
         '# line floor at or under the badges held, no legendary / mythical / Ultra Beast / Paradox / pseudo-legend line, no',
         '# starter, none of Wardens 1-4\'s answers inside the gift horizon. Levels are floored to the band (006).',
         '#===============================================================================',
         'em = Prismfall::EventMons']
    for b in allb:
        if not b.get('mon'): continue
        bd = b['chapter'] - 1
        lv = max(5, CAPS[bd - 1] - 3) if bd > 0 else 8
        L.append('em.register(:%s, { :kind => :gift, :species => :%s, :level => %d, :ivs => 20, :nature => :%s, :badges => %d,'
                 % (b['mon'], b['mon_species'], lv, NATURES[zlib.crc32(b['id'].encode()) % len(NATURES)], bd))
        L.append('  :map => %d, :chapter => %d, :puzzle => :%s, :where => "%s",' % (b['map'], b['chapter'], b['id'],
                 b['name'].replace('"', "'") + ', ' + by[b['map']]['name'].replace('"', "'")))
        L.append('  :why => "the reward of a puzzle box; the line\'s floor is at or under %d badges" })' % bd)
    open(MONS_RB, 'w', encoding='utf-8').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    main()
