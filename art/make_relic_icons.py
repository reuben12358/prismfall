#!/usr/bin/env python3
"""
Craft all 18 Prismfall Imprint Relic item icons (pbs/items_relics.txt) plus SPLITRING.png
at native 24x24 -> exact2x 48x48 RGBA PNG (semi==0, crisp 1px dark colored outlines,
Gen 5 B2W2 item-icon shading) and dual-sync to graphics/Items/ & art/out/Graphics/Items/.
"""
import math
import os
from PIL import Image, ImageDraw

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DIRS = [
    os.path.join(ROOT, 'graphics', 'Items'),
    os.path.join(ROOT, 'art', 'out', 'Graphics', 'Items'),
]


def save_icon(img24: Image.Image, item_id: str):
    img48 = img24.resize((48, 48), Image.Resampling.NEAREST)
    for d in DIRS:
        os.makedirs(d, exist_ok=True)
        p = os.path.join(d, f'{item_id}.png')
        if os.path.exists(p):
            os.unlink(p)
        img48.save(p)


def add_outline(img: Image.Image, col=(24, 20, 30, 255)):
    w, h = img.size
    src = img.load()
    out = img.copy()
    dst = out.load()
    for y in range(h):
        for x in range(w):
            if src[x, y][3] == 0:
                for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < w and 0 <= ny < h and src[nx, ny][3] > 0:
                        dst[x, y] = col
                        break
    return out


def mk():
    return Image.new('RGBA', (24, 24), (0, 0, 0, 0))


def build_all():
    # 1. NIGHTWATCHFEATHER (Noctowl — bronze-brown owl feather with glowing golden crescent eye-spot)
    im = mk(); d = ImageDraw.Draw(im)
    d.polygon([(5, 19), (7, 13), (12, 6), (18, 4), (19, 9), (14, 15), (9, 18)], fill=(142, 96, 56, 255))
    d.polygon([(9, 14), (13, 8), (17, 6), (17, 9), (13, 13)], fill=(198, 146, 88, 255))
    d.line([(4, 20), (16, 7)], fill=(238, 214, 158, 255), width=1)
    d.ellipse([12, 7, 16, 11], fill=(252, 224, 96, 255))
    d.point((14, 9), fill=(48, 32, 68, 255))
    save_icon(add_outline(im, (36, 22, 16, 255)), 'NIGHTWATCHFEATHER')

    # 2. IMPRINTANTLER (Sawsbuck — branching warm stag antler crowned with emerald/blossom buds)
    im = mk(); d = ImageDraw.Draw(im)
    d.line([(7, 20), (9, 14), (11, 9), (15, 5)], fill=(168, 124, 78, 255), width=2)
    d.line([(9, 14), (5, 9)], fill=(146, 102, 62, 255), width=2)
    d.line([(11, 12), (17, 11)], fill=(168, 124, 78, 255), width=2)
    d.line([(12, 9), (10, 4)], fill=(196, 154, 104, 255), width=2)
    for bx, by, c in [(5, 8, (112, 214, 104, 255)), (10, 4, (248, 156, 188, 255)),
                      (16, 5, (246, 198, 86, 255)), (18, 11, (148, 224, 248, 255))]:
        d.ellipse([bx - 1, by - 1, bx + 1, by + 1], fill=c)
    save_icon(add_outline(im, (40, 26, 18, 255)), 'IMPRINTANTLER')

    # 3. SPINNERSSPOOL (Ariados — crimson-obsidian wooden bobbin wound with luminous toxic-violet silk)
    im = mk(); d = ImageDraw.Draw(im)
    d.rectangle([6, 4, 17, 6], fill=(168, 52, 64, 255))
    d.rectangle([6, 17, 17, 19], fill=(134, 38, 52, 255))
    d.rectangle([8, 7, 15, 16], fill=(182, 118, 232, 255))
    for y in (8, 11, 14):
        d.line([(8, y), (15, y)], fill=(236, 214, 255, 255))
    d.line([(15, 15), (19, 19)], fill=(224, 196, 255, 255))
    save_icon(add_outline(im, (36, 14, 40, 255)), 'SPINNERSSPOOL')

    # 4. FIDDLEBOW (Kricketune — lacquered crimson-mahogany violin bow with taut ivory horsehair)
    im = mk(); d = ImageDraw.Draw(im)
    d.line([(4, 19), (19, 4)], fill=(176, 44, 52, 255), width=2)
    d.line([(5, 18), (18, 5)], fill=(236, 108, 84, 255), width=1)
    d.line([(6, 20), (20, 6)], fill=(246, 240, 224, 255), width=1)
    d.rectangle([4, 18, 7, 20], fill=(232, 188, 72, 255))
    save_icon(add_outline(im, (42, 14, 18, 255)), 'FIDDLEBOW')

    # 5. STARGLOVE (Ledian — heroic scarlet-and-cream boxing/gauntlet glove stamped with a golden star)
    im = mk(); d = ImageDraw.Draw(im)
    d.rounded_rectangle([5, 5, 18, 16], radius=4, fill=(218, 56, 62, 255))
    d.rectangle([7, 15, 16, 19], fill=(244, 236, 214, 255))
    d.ellipse([6, 6, 12, 11], fill=(248, 118, 104, 255))
    for px, py in [(12, 8), (12, 10), (12, 12), (10, 10), (14, 10)]:
        im.putpixel((px, py), (255, 234, 104, 255))
    save_icon(add_outline(im, (46, 14, 20, 255)), 'STARGLOVE')

    # 6. NEONFIN (Lumineon — twin butterfly-shaped midnight-navy fin glowing with neon aqua veins)
    im = mk(); d = ImageDraw.Draw(im)
    d.polygon([(4, 14), (9, 5), (19, 6), (17, 15), (10, 19)], fill=(24, 46, 108, 255))
    d.polygon([(7, 13), (11, 7), (17, 8), (15, 13)], fill=(54, 224, 255, 255))
    d.line([(6, 15), (16, 9)], fill=(224, 252, 255, 255), width=1)
    d.line([(9, 17), (16, 13)], fill=(124, 240, 255, 255), width=1)
    save_icon(add_outline(im, (12, 22, 54, 255)), 'NEONFIN')

    # 7. QUAKEWHISKER (Whiscash — long sinuous golden-amber catfish barbel crackling with earth-gold sparks)
    im = mk(); d = ImageDraw.Draw(im)
    pts = [(4, 17), (8, 12), (12, 14), (16, 8), (20, 6)]
    d.line(pts, fill=(232, 172, 46, 255), width=3)
    d.line(pts, fill=(255, 234, 132, 255), width=1)
    d.ellipse([3, 15, 7, 19], fill=(72, 118, 186, 255))
    save_icon(add_outline(im, (44, 30, 12, 255)), 'QUAKEWHISKER')

    # 8. OLDWORLDSCALE (Relicanth — ancient mossy stone fish-scale inscribed with a red seabed rune)
    im = mk(); d = ImageDraw.Draw(im)
    d.polygon([(12, 4), (19, 9), (17, 18), (12, 20), (7, 18), (5, 9)], fill=(138, 122, 98, 255))
    d.polygon([(12, 6), (17, 10), (15, 16), (12, 18), (9, 16), (7, 10)], fill=(176, 158, 128, 255))
    d.ellipse([10, 10, 14, 14], fill=(214, 62, 58, 255))
    save_icon(add_outline(im, (38, 32, 24, 255)), 'OLDWORLDSCALE')

    # 9. FALLSHORN (Seaking — spiraled ivory-and-coral drill horn gleaming with waterfall foam)
    im = mk(); d = ImageDraw.Draw(im)
    d.polygon([(5, 19), (10, 9), (19, 4), (15, 14)], fill=(238, 228, 206, 255))
    d.line([(7, 16), (13, 13)], fill=(182, 164, 136, 255), width=1)
    d.line([(10, 12), (15, 10)], fill=(182, 164, 136, 255), width=1)
    d.line([(13, 8), (17, 7)], fill=(96, 204, 252, 255), width=1)
    d.ellipse([4, 16, 8, 20], fill=(224, 92, 58, 255))
    save_icon(add_outline(im, (42, 24, 22, 255)), 'FALLSHORN')

    # 10. GLOWCAP (Shiinotic — bioluminescent violet-and-cream domed toadstool glowing softly)
    im = mk(); d = ImageDraw.Draw(im)
    d.rectangle([10, 13, 13, 19], fill=(236, 228, 206, 255))
    d.chord([4, 5, 19, 18], 180, 360, fill=(186, 98, 228, 255))
    d.ellipse([7, 7, 10, 10], fill=(255, 244, 178, 255))
    d.ellipse([13, 8, 16, 11], fill=(246, 208, 255, 255))
    d.line([(6, 12), (17, 12)], fill=(244, 226, 255, 255))
    save_icon(add_outline(im, (44, 18, 56, 255)), 'GLOWCAP')

    # 11. SANDCASTLESHELL (Palossand — golden-sand turret shell topped with a miniature crimson shovel crest)
    im = mk(); d = ImageDraw.Draw(im)
    d.rectangle([6, 10, 17, 19], fill=(214, 178, 112, 255))
    for bx in (6, 10, 14):
        d.rectangle([bx, 7, bx + 2, 10], fill=(234, 204, 140, 255))
    d.rectangle([10, 13, 13, 19], fill=(56, 42, 34, 255))
    d.line([(11, 4), (11, 9)], fill=(218, 62, 68, 255), width=2)
    save_icon(add_outline(im, (46, 34, 20, 255)), 'SANDCASTLESHELL')

    # 12. SUNSCALE (Druddigon — jagged cobalt-and-crimson dragon scale radiating solar gold heat)
    im = mk(); d = ImageDraw.Draw(im)
    d.polygon([(12, 3), (19, 10), (16, 19), (8, 19), (5, 10)], fill=(44, 96, 184, 255))
    d.polygon([(12, 5), (16, 11), (14, 17), (10, 17), (8, 11)], fill=(218, 56, 52, 255))
    d.polygon([(12, 8), (14, 12), (12, 15), (10, 12)], fill=(255, 224, 98, 255))
    save_icon(add_outline(im, (24, 20, 46, 255)), 'SUNSCALE')

    # 13. EMBERSHELL (Magcargo — coiled volcanic basalt snail shell glowing with molten orange cracks)
    im = mk(); d = ImageDraw.Draw(im)
    d.ellipse([4, 5, 19, 19], fill=(116, 98, 96, 255))
    d.ellipse([7, 8, 16, 16], fill=(148, 126, 120, 255))
    d.arc([6, 7, 17, 17], 20, 290, fill=(255, 128, 36, 255), width=2)
    d.ellipse([10, 11, 13, 13], fill=(255, 230, 104, 255))
    save_icon(add_outline(im, (42, 20, 18, 255)), 'EMBERSHELL')

    # 14. OLDPENDULUM (Hypno — antique silver ring pendant dangling from a taut gold cord)
    im = mk(); d = ImageDraw.Draw(im)
    d.line([(12, 3), (12, 11)], fill=(218, 184, 88, 255), width=1)
    d.ellipse([7, 11, 17, 20], fill=(228, 232, 242, 255))
    d.ellipse([10, 14, 14, 17], fill=(0, 0, 0, 0))
    d.point((9, 13), fill=(255, 255, 255, 255))
    save_icon(add_outline(im, (32, 28, 44, 255)), 'OLDPENDULUM')

    # 15. CRYSTALSILK (Galvantula — shimmering prism-yellow electric silk skein sparking cyan)
    im = mk(); d = ImageDraw.Draw(im)
    d.polygon([(6, 16), (9, 6), (17, 7), (18, 16), (12, 19)], fill=(242, 212, 58, 255))
    d.polygon([(8, 14), (10, 8), (15, 9), (15, 14)], fill=(255, 246, 164, 255))
    d.line([(6, 10), (18, 13)], fill=(78, 220, 255, 255), width=1)
    d.line([(9, 17), (16, 7)], fill=(78, 220, 255, 255), width=1)
    save_icon(add_outline(im, (44, 34, 12, 255)), 'CRYSTALSILK')

    # 16. FLOEPEARL (Dewgong — luminous glacial-white sea pearl cradled in frost-blue ice shards)
    im = mk(); d = ImageDraw.Draw(im)
    d.polygon([(4, 15), (9, 18), (15, 18), (20, 15), (16, 12), (8, 12)], fill=(124, 206, 248, 255))
    d.ellipse([7, 6, 16, 15], fill=(238, 248, 255, 255))
    d.ellipse([9, 8, 12, 11], fill=(255, 255, 255, 255))
    d.arc([7, 6, 16, 15], 15, 150, fill=(166, 212, 242, 255), width=1)
    save_icon(add_outline(im, (20, 38, 66, 255)), 'FLOEPEARL')

    # 17. STENCHGLAND (Skuntank — stoppered deep-plum apothecary vial fuming pale toxic-amber mist)
    im = mk(); d = ImageDraw.Draw(im)
    d.ellipse([6, 9, 17, 19], fill=(126, 54, 152, 255))
    d.ellipse([8, 11, 14, 16], fill=(184, 96, 214, 255))
    d.rectangle([10, 6, 13, 9], fill=(196, 172, 128, 255))
    d.ellipse([14, 4, 18, 7], fill=(198, 232, 108, 255))
    save_icon(add_outline(im, (36, 14, 44, 255)), 'STENCHGLAND')

    # 18. SUMOBELT (Hariyama — thick navy-and-gold champion mawashi belt with hanging ceremonial tassels)
    im = mk(); d = ImageDraw.Draw(im)
    d.rounded_rectangle([4, 7, 19, 13], radius=2, fill=(38, 68, 148, 255))
    d.rectangle([5, 9, 18, 11], fill=(242, 196, 62, 255))
    for tx in (6, 10, 14, 17):
        d.line([(tx, 13), (tx, 18)], fill=(236, 186, 54, 255), width=2)
    d.ellipse([9, 8, 14, 12], fill=(224, 72, 62, 255))
    save_icon(add_outline(im, (18, 24, 48, 255)), 'SUMOBELT')

    print('Crafted & dual-synced all 18 Imprint Relic icons (48x48 exact2x, semi=0)!')


if __name__ == '__main__':
    build_all()
