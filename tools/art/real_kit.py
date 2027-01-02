#!/usr/bin/env python3
"""real_kit.py : real buildings, cut off real sheets.  (Claude 2027-01-02)

Reuben: "no pixel art to be made by code... i need real art which is either created with existing assets or with new assets."  So this draws nothing.  It takes whole drawings off the artists' sheets in
research/reference_images/assets and puts them on the PF Rejuv sheet as they are: 16-dot art is doubled to our 32 (every dot becomes four, as every Pokemon tileset does), the paper colour round a drawing
is taken away, and that's all.  No colour is changed (but for a flat grey that means "shadow" on three sheets, which is made see-through as it's meant to be), nothing is stretched, mirrored, put together or given a shadow: the shadows you see are the artists' own.

    python3 -I tools/art/real_kit.py             put every piece of mapgen/data/real_kit.json on the sheet, on numbers of its own past the old end of it, as a stamp artists can use by name: P('dp30', x, y)
    python3 -I tools/art/real_kit.py --check     every piece on the sheet is still, dot for dot, what is on the artist's sheet
    python3 -I tools/art/real_kit.py --sheets    docs/real_kit/*.png: what there is, by country, with sizes and doors

mapgen/data/real_kit.json, a piece: sheet (SHEETS below; "=" is our own sheet, where the whole buildings of the game our ground and trees are from already are, with that game's own walk flags), box [x, y, w, h] in dots of our grid (or `join`, several boxes side by side, where a wide building lies on its sheet in two halves), at [x, y] where its
corner goes inside its tiles, size in tiles, door [column, row] or null, skip [[column, row]...] squares with a scrap of the next drawing in them, nowhite (true: what's pure white in it is paper), walk [a word a row] every square's own flag (see flags()) where the rule won't do, open [[column, row]...] squares you can walk through (a gap in a yard wall), land (whose architecture it is), what (a word or two), auto [path set, 0 to 47] in place of a box, onto (true: the picture goes on the numbers in ids, which a coded piece had), later (true: known, but not on the sheet yet; the sheet holds 32,767 tiles).
A number once given stays (`ids`).  After it: python3 -I mapgen/export_tilesets_rxdata.py.  Credits: docs/real_kit/CREDITS.md."""
import json, os, re, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ND
Image.MAX_IMAGE_PIXELS = None
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D = os.path.join(ROOT, 'mapgen', 'data'); A = os.path.join(ROOT, 'research', 'reference_images', 'assets')
OURS = [os.path.join(ROOT, *p, 'Tilesets', 'PF Rejuv.png') for p in (('graphics',), ('maps_out', 'Graphics'))]; REG = os.path.join(ROOT, 'maps_out', 'tilesets_prismfall.json'); KIT = os.path.join(D, 'real_kit.json')
FIRST, LAST = 28944, 32767                                                                            # past the end of the sheet as it was; a map keeps tile numbers in 16 bits
# sheet: (file, 2 if it's drawn on a 16-dot grid, the paper behind the drawings, who drew it)
SHEETS = {
    'dp': ('ee_wesleyfg_dppt/sheets/Wesley-FG-DPPt.png', 1, (), 'Diamond, Pearl and Platinum, ripped by WesleyFG'), 'hg': ('da_akizakura16/4th gen Outdoor Tileset.png', 1, (), 'HeartGold and SoulSilver style, AkizaKura16'),
    'ga': ('ee_gaia_compiled/sheets/GaiaCompiled.png', 1, (), 'Pokemon Gaia compilation'), 'mo': ('ee_moca_public_gen4/extracted/Gen 4 Pack/Tilesets/Custom Outside tileset.png', 1, ((255, 174, 201), (239, 228, 176)), 'Moca, public Gen 4 pack'),
    'tl': ('da_terriblejared/Log Cabin style Buildings.png', 2, (), 'TerribleJared'), 'td': ('da_terriblejared/Desert Town _w_ Gym and Pokemon Center_.png', 2, (), 'TerribleJared'), 'tk': ('da_terriblejared/_Tiles_ Dragon Keepers Mini Pack.png', 1, (), 'TerribleJared'),
    'tn': ('da_terriblejared/_Tiles_ Dragon Keepers _of the north_ Mini Pack.png', 1, (), 'TerribleJared'), 'tg': ('da_terriblejared/Graveyard and Mausoleum Tileset.png', 2, (), 'TerribleJared'), 'tq': ('da_terriblejared/Quay and Harbor Stuff.png', 2, (), 'TerribleJared'),
    'ms': ('da_magiscarf/Buildings Tiles w_ Snow.png', 2, ((221, 224, 195), (215, 236, 230)), 'Magiscarf'), 'mm': ('da_magiscarf/_Free_ New Tiles Mastersheet.png', 2, ((255, 255, 255), (229, 236, 232)), 'Magiscarf'), 'mz': ('da_magiscarf/Snow and Stone.png', 2, ((229, 206, 197), (255, 224, 240)), 'Magiscarf'),
    'ma': ('da_magiscarf/Art Deco Building.png', 2, (), 'Magiscarf'), 'ca': ('da_carchagui/Snow village tiles.png', 2, ((231, 223, 211), (255, 255, 255)), 'Carchagui'),
    'a1': ('da_pkmnalexandrite/Cathedral Tile.png', 1, (), 'PkmnAlexandrite'), 'a2': ('da_pkmnalexandrite/Town Hall Tile.png', 1, (), 'PkmnAlexandrite'), 'a4': ('da_pkmnalexandrite/Bank Tile.png', 1, (), 'PkmnAlexandrite'), 'a5': ('da_pkmnalexandrite/Clock Tower Tile.png', 1, (), 'PkmnAlexandrite'),
    'a6': ('da_pkmnalexandrite/Hotel Tile.png', 1, (), 'PkmnAlexandrite'), 'a7': ('da_pkmnalexandrite/Library Tile.png', 1, (), 'PkmnAlexandrite'), 'a8': ('da_pkmnalexandrite/Neocity Tiles.png', 2, ((200, 200, 200), (220, 220, 220)), 'PkmnAlexandrite'),
    'u1': ('da_ultimospriter/Black City Tiles.png', 2, ((111, 49, 152), (255, 255, 255)), 'UltimoSpriter'), 'u2': ('da_ultimospriter/Driftveil City Tileset.png', 2, ((111, 49, 152), (255, 255, 255)), 'UltimoSpriter'), 'u3': ('da_ultimospriter/Virbank City Tileset.png', 2, ((111, 49, 152), (255, 255, 255)), 'UltimoSpriter'),
    'pc': ('da_peekychew/Medieval Castle.png', 2, (), 'PeekyChew'), 'ph': ('da_phyromatical/DoT Day9 - BW2 Houses edites.png', 2, (), 'Phyromatical'),
    'cc': ('da_magiscarf/Crystal Caves Tiles.png', 2, ((255, 255, 255), (229, 236, 232)), 'Magiscarf'), 'us': ('../../../graphics/Tilesets/PF Rejuv.png', 1, (), 'the game our ground and trees are from'),
    'em': ('da_phyromatical/DoT Day24 - Evolina Mountains - Full Set.png', 2, (), 'Phyromatical'), 'mc': ('da_phyromatical/DoT Day19 - Mixed Cave-Tileset.png', 2, (), 'Phyromatical'), 'at': ('../../../graphics/Autotiles', 1, (), 'the path sets of the game our ground is from'),
    'dr': ('da_phyromatical/DoT Day18 - Dark Ruins tileset.png', 2, (), 'Phyromatical'), 'wd': ('da_phyromatical/DoT Day4 - Water Dungeon Tileset.png', 2, (), 'Phyromatical'),
    'in': ('da_akizakura16/4th gen Indoor Tileset.png', 1, (), 'HeartGold and SoulSilver style rooms, AkizaKura16'), 'ul': ('../../../art/tilesets/PF Landmarks.png', 2, (), 'Pokemon Uranium (our copy of it was at half size)'), 'jq': ('../../../art/tilesets/PF Houses.png', 1, (), 'community packs, docs/CREDITS.md'), 'tp': ('../../../art/tilesets/PF Town Props.png', 1, (), 'community packs, docs/CREDITS.md')}
SHADOW = {'mm': (177, 191, 195), 'mz': (111, 117, 120), 'u1': (120, 120, 120), 'u2': (120, 120, 120), 'u3': (127, 127, 127)}
_C = {}


def sheet(k):
    """an artist's sheet, as it came"""
    if k not in _C:
        f, z, paper, _ = SHEETS[k]; a = np.array(Image.open(os.path.join(A, f)).convert('RGBA'))
        if paper:
            m = np.zeros(a.shape[:2], bool)
            for c in paper: m |= (a[..., :3] == c).all(2)
            lab, n = ND.label(m); size = ND.sum(m, lab, range(n + 1)); edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])).tolist())
            a[m & np.isin(lab, [i for i in range(1, n + 1) if i in edge or size[i] >= 120])] = 0                # a white window in a house is smaller than a square of the paper, and never touches the edge
        if k in SHADOW:                                                                                 # three artists leave the shadow as one flat colour for whoever lays the tiles to see through; the others made theirs see-through already
            lab, n = ND.label((a[..., :3] == SHADOW[k]).all(2) & (a[..., 3] > 0)); size = ND.sum(lab > 0, lab, range(n + 1)); a[(lab > 0) & (size >= 24)[lab]] = (0, 0, 0, 72)
        a[a[..., 3] == 0] = 0; _C[k] = a.repeat(z, 0).repeat(z, 1) if z > 1 else a
    return _C[k]


def ours():
    if '=' not in _C: _C['='] = np.array(Image.open(OURS[0]).convert('RGBA'))
    return _C['=']


def picture(p):
    """the drawing, in its tiles"""
    w, h = p['size']; out = np.zeros((h * 32, w * 32, 4), np.uint8); x, y = p['at']
    if p['sheet'] == '=':                                                                               # a whole building of the game our ground is from, already on the sheet
        for r, row in enumerate(p['ids']):
            for c, t in enumerate(row):
                if t: out[r * 32:r * 32 + 32, c * 32:c * 32 + 32] = ours()[(t - 384) // 8 * 32:(t - 384) // 8 * 32 + 32, (t - 384) % 8 * 32:(t - 384) % 8 * 32 + 32]
        return out
    if p.get('auto'):                                                                                   # one of the 48 shapes of a real path set, unfolded the way the engine unfolds it
        sys.path.insert(0, os.path.join(ROOT, 'mapgen')); import render as RD
        f, k = p['auto']; a = np.array(Image.open(next(q for q in (os.path.join(ROOT, *d, 'Autotiles', f + '.png') for d in (('maps_out', 'Graphics'), ('graphics',))) if os.path.exists(q))).convert('RGBA'))
        for i, q in enumerate(RD.AUTOTILE_PATTERNS[k >> 3][k & 7]): q -= 1; out[i // 2 * 16:i // 2 * 16 + 16, i % 2 * 16:i % 2 * 16 + 16] = a[q // 6 * 16:q // 6 * 16 + 16, q % 6 * 16:q % 6 * 16 + 16]
        return out
    for bx, by, bw, bh in p.get('join') or [p['box']]:
        c = sheet(p['sheet'])[by:by + bh, bx:bx + bw]; c = c[:out.shape[0] - y, :out.shape[1] - x]; out[y:y + c.shape[0], x:x + c.shape[1]] = c; x += bw
    if p.get('nowhite'): out[(out[..., :3] == 255).all(2)] = 0                                          # paper the artist left shut in between two drawings
    for c, r in p.get('skip') or (): out[r * 32:r * 32 + 32, c * 32:c * 32 + 32] = 0                     # a scrap of the drawing next door
    return out


def flags(p, a):
    """layer, walk flags, height and terrain of every square, None where there's nothing.  A wall is where the drawing covers a third of the square or more.  A square with only the drawing's shadow on it, or the lip of its
    foundation, lies on the ground: you walk on it, and the ground under it still says whether it's grass or water (Neutral, 13)"""
    w, h = p['size']; out = []; on = a[..., 3] > 200; some = a[..., 3] > 0; cover = lambda r, c: on[r * 32:r * 32 + 32, c * 32:c * 32 + 32].mean(); opens = {tuple(q) for q in p.get('open') or ()}
    foot = p['door'][1] if p.get('door') else max(r for r in range(h) if any(cover(r, c) >= .3 for c in range(w)))
    WALK = {'#': [1, 15, 0, 0], '.': [1, 0, 0, 0], '^': [2, 0, 1, 0], '%': [2, 15, 1, 0], ',': [1, 0, 0, 13]}         # walk: said by hand.  # wall  . floor  ^ over your head  % wall that hides who stands behind it  , only its shadow
    for r in range(h):
        row = []
        for c in range(w):
            if not some[r * 32:r * 32 + 32, c * 32:c * 32 + 32].any(): row.append(None); continue
            if p.get('walk'): row.append(list(WALK[p['walk'][r][c]])); continue
            k = cover(r, c); wall = (k >= (.3 if r <= foot else .5) or p.get('door') == [c, r]) and (c, r) not in opens; first = not any(cover(q, c) >= .3 for q in range(r))
            if p.get('door') == [c, r] or [c, r] in (p.get('doors') or ()): row.append([1, 0, 0, 0]); continue        # you step into a doorway; put.py shuts the ones with nothing behind them
            if not wall: row.append([2, 0, 1, 0] if k and r <= foot - 3 and (c, r) not in opens else [1, 0, 0, 13])
            elif first and r <= foot - 3: row.append([2, 0, 1, 0])
            else: row.append([2, 15, 1, 0] if r <= foot - 4 else [1, 15, 0, 0])
        out.append(row)
    return out


def numbers(kit):
    """tile numbers nobody has: past the end of the sheet as it was, then the ones the code-made house fronts had that no map holds any more"""
    used = {t for p in kit.values() for r in p.get('ids') or [] for t in r if t}
    for t in range(FIRST, LAST + 1):
        if t not in used: yield t
    T = json.load(open(os.path.join(D, 'house_tiles.json'))); gone = {t for s in ('old', 'new') for g in T[s].values() for r in g for t in r if t}; held = set(); R = os.path.join(D, 'raw')
    for f in os.listdir(R):
        if f.endswith('.npy'): held |= set(np.unique(np.load(os.path.join(R, f))).tolist())
    S = json.load(open(os.path.join(D, 'stamps_rjc.json'))); held |= {t for n, s in S.items() if n not in kit and 'layers' in s for L in s['layers'] for r in L for t in r if t}
    used |= set(range(FIRST, LAST + 1))
    for t in sorted(gone - held - used): used.add(t); yield t
    said = set()                                                                                          # then the blank squares of the sheet that no map, piece, script or spec names
    for top in ('mapgen', 'tools', 'plugins', 'pbs'):
        for d, _, fs in os.walk(os.path.join(ROOT, top)):
            if 'raw' in d.split(os.sep) or '__pycache__' in d: continue
            for f in fs:
                if f.endswith(('.py', '.json', '.yaml', '.rb', '.txt')) and f not in ('stamps_rjc.json', 'real_kit.json', 'house_tiles.json', 'house_shade.json'): said |= {int(m) for m in re.findall(r'(?<!\d)\d{3,5}(?!\d)', open(os.path.join(d, f), encoding='utf-8', errors='ignore').read())}
    a = np.array(Image.open(OURS[0]).convert('RGBA'))[:, :, 3]; n = min(FIRST, 384 + len(a) // 32 * 8)
    for t in range(384 + 8, n):
        if t not in held | used | said and not a[(t - 384) // 8 * 32:(t - 384) // 8 * 32 + 32, (t - 384) % 8 * 32:(t - 384) % 8 * 32 + 32].any(): yield t


def main():
    kit = json.load(open(KIT, encoding='utf-8')); reg = json.load(open(REG)); sets = [t for t in reg if t['tileset_name'] == 'PF Rejuv']; im = np.array(Image.open(OURS[0]).convert('RGBA')); stamps = json.load(open(os.path.join(D, 'stamps_rjc.json')))
    held = {int(t) for f in os.listdir(os.path.join(D, 'raw')) if f.endswith('.npy') for t in np.unique(np.load(os.path.join(D, 'raw', f)))}; have = {}; pool = numbers(kit); todo = {}; own = {}; over = {}                                                           # the same square with the same walk flags is one tile, whoever's house it's on
    for n in [n for n, s in stamps.items() if isinstance(s, dict) and (s.get('src') or [''])[0] == 'real' and n not in kit]: del stamps[n]
    for p in sorted(kit.values(), key=lambda p: not p.get('ids')):
        if p.get('later'): continue
        if p['sheet'] == '=':                                                                           # that game's own walk flags; a building it drew and never used has none, and gets them by the rule
            P, Q, T = (sets[0][k] for k in ('passages', 'priorities', 'terrain_tags')); G = flags(p, picture(p)); bare = all(not P[t] for row in p['ids'] for t in row if t); p['F'] = G if bare or p.get('bare') else [[[2 if Q[t] else 1, P[t], Q[t], T[t]] if t else None for t in row] for row in p['ids']]
            if p.get('door') and p['door'][1] < p['size'][1]:                                                # the doorway opens, unless the sheet has it shut and a map already stands on that
                c, r = p['door']; t = p['ids'][r][c]
                if P[t] & 15 and t not in held: p['F'][r][c] = [1, 0, 0, 0]; own[t] = [0, 0, 0]
            if bare or p.get('bare'): p['bare'] = True; own.update({t: f[1:] for row, g in zip(p['ids'], G) for t, f in zip(row, g) if t})
            continue
        if p.get('onto'):                                                                              # a real picture on the number a coded one had: every map that has it changes, and its walk flags stay
            a = picture(p); [over.__setitem__(t, a[r * 32:r * 32 + 32, c * 32:c * 32 + 32]) for r, row in enumerate(p['ids']) for c, t in enumerate(row) if t]; continue
        a = picture(p); F = p['F'] = flags(p, a); w, h = p['size']; ids = p.get('ids') or [[0] * w for _ in range(h)]
        for r in range(h):
            for c in range(w):
                if F[r][c] is None: ids[r][c] = 0; continue
                b = a[r * 32:r * 32 + 32, c * 32:c * 32 + 32]; k = (b.tobytes(), *F[r][c][1:])
                if not ids[r][c]: ids[r][c] = have.get(k) or next(pool)
                have.setdefault(k, ids[r][c]); assert todo.get(ids[r][c], k) == k, 'two pictures on %d' % ids[r][c]; todo[ids[r][c]] = k
        p['ids'] = ids
    for n, p in kit.items():
        if p.get('later'): stamps.pop(n, None); p.pop('ids', None); continue
        if p.get('onto'): continue
        F = p.pop('F'); ids = p['ids']; w, h = p['size']; L = [[[ids[r][c] if F[r][c] and F[r][c][0] == z else 0 for c in range(w)] for r in range(h)] for z in range(3)]
        stamps[n] = dict(w=w, h=h, layers=L, door=p.get('door'), soft=[[c, r] for r in range(h) for c in range(w) if F[r][c] and F[r][c][3] == 13], src=['real', p['sheet'], p['what']])
    N = max(len(im) // 32 * 8 + 384, max(todo) // 8 * 8 + 8); im = np.concatenate([im, np.zeros(((N - 384) // 8 * 32 - len(im), 256, 4), np.uint8)])
    for s in sets:
        for k in ('passages', 'priorities', 'terrain_tags'): s[k] = s[k][:N] + [0] * (N - len(s[k]))
        s['n_tiles'] = N
    for t, (b, *f) in todo.items():
        y, x = (t - 384) // 8 * 32, (t - 384) % 8 * 32; im[y:y + 32, x:x + 32] = np.frombuffer(b, np.uint8).reshape(32, 32, 4)
        for s in sets: s['passages'][t], s['priorities'][t], s['terrain_tags'][t] = f
    for t, b in over.items(): y, x = (t - 384) // 8 * 32, (t - 384) % 8 * 32; im[y:y + 32, x:x + 32] = b
    for t, f in own.items():
        for s in sets: s['passages'][t], s['priorities'][t], s['terrain_tags'][t] = f
    o = Image.fromarray(im); [(o.save(f + '.new', 'PNG'), os.replace(f + '.new', f)) for f in OURS]                              # the old file stands till the new one is whole: others are reading
    for f, text in ((REG, json.dumps(reg)), (os.path.join(D, 'stamps_rjc.json'), json.dumps(stamps))): open(f + '.new', 'w').write(text); os.replace(f + '.new', f)
    with open(KIT, 'w', encoding='utf-8') as f: f.write('{\n' + ',\n'.join('%s: %s' % (json.dumps(n), json.dumps(p, separators=(',', ':'), ensure_ascii=False)) for n, p in kit.items()) + '\n}\n')
    print('%d real pieces (%d more wait for room) on %d tiles; the sheet ends at %d, %d numbers left' % (sum(not p.get('later') for p in kit.values()), sum(bool(p.get('later')) for p in kit.values()), len(todo), N, sum(1 for _ in pool)))


def check():
    kit = json.load(open(KIT, encoding='utf-8')); im = np.array(Image.open(OURS[0]).convert('RGBA')); bad = 0; same = open(OURS[0], 'rb').read() == open(OURS[1], 'rb').read()
    for n, p in kit.items():
        if p['sheet'] == '=': continue
        a = picture(p)
        for r, row in enumerate(p.get('ids') or []):
            for c, t in enumerate(row):
                b = a[r * 32:r * 32 + 32, c * 32:c * 32 + 32]; y, x = (t - 384) // 8 * 32, (t - 384) % 8 * 32
                if t and (im[y:y + 32, x:x + 32] != b).any() or not t and b[..., 3].any(): bad += 1; print('  %s: square %d,%d is not what the artist drew' % (n, c, r)); break
    print('real_kit: %s (%d pieces, %d squares differ%s)' % ('ok' if not bad and same else 'FAIL', len(kit), bad, '' if same else '; the two copies of the sheet differ')); return not bad and same


def sheets():
    kit = json.load(open(KIT, encoding='utf-8')); out = os.path.join(ROOT, 'docs', 'real_kit'); os.makedirs(out, exist_ok=True); lands = {}
    for n, p in kit.items():
        for l in p['land'].split(): lands.setdefault(l, []).append(n)
    for l, L in lands.items():
        x = y = hh = 0; W = 1900; pos = []
        for n in L:
            w, h = kit[n]['size'][0] * 32 + 16, kit[n]['size'][1] * 32 + 30
            if x + w > W: x = 0; y += hh; hh = 0
            pos.append((n, x, y)); x += w; hh = max(hh, h)
        o = Image.new('RGB', (W, y + hh), (104, 140, 98)); d = ImageDraw.Draw(o)
        for n, x, y in pos:
            p = kit[n]; im = Image.fromarray(picture(p)); o.paste(im, (x, y + 14), im); d.text((x, y), '%s  %dx%d  %s' % (n, *p['size'], p['what']), fill=(255, 255, 120))
            if p.get('door'): c, r = p['door']; d.rectangle((x + c * 32, y + 14 + r * 32, x + c * 32 + 31, y + 14 + r * 32 + 31), outline=(255, 0, 0))
            for c in range(p['size'][0] + 1): d.line((x + c * 32, y + 14 + p['size'][1] * 32, x + c * 32, y + 20 + p['size'][1] * 32), fill=(255, 255, 255))
        o.save(os.path.join(out, l + '.png'))
    with open(os.path.join(out, 'CREDITS.md'), 'w', encoding='utf-8') as f: f.write('# Who drew the real buildings\n\nEvery piece of `mapgen/data/real_kit.json` is a whole drawing off one of these sheets, unchanged.\n\n' + '\n'.join('- **%s**: %s (`%s`): %s' % (k, SHEETS[k][3], SHEETS[k][0], ', '.join(n for n, p in kit.items() if p['sheet'] == k)) for k in SHEETS if any(p['sheet'] == k for p in kit.values())) + '\n')
    print('sheets:', ', '.join('%s %d' % (l, len(L)) for l, L in lands.items()))


if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(0 if check() else 1)
    sheets() if '--sheets' in sys.argv else main()
