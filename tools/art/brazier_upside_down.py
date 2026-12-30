#!/usr/bin/env python3
"""graphics/Characters/pf_brazier_down.png: Gravenmoor's brazier with its flame hanging straight down off the rim (Claude, 2026-12-30).

Juno points at it on the cathedral steps in Chapter 14 (PF-78, SCRIPTBOOK 1). It's the stone brazier the maps already use (tileset 60, tiles 19229 and
19230), its own flame turned over and hung under the rim, swaying a pixel either way. Four frames, the same in every direction.

    python3 -I tools/art/brazier_upside_down.py
"""
import os
import sys

from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
sys.path.insert(0, os.path.join(ROOT, 'mapgen'))
os.chdir(os.path.join(ROOT, 'mapgen'))
import render  # noqa: E402

FLAME, STONE, SET = 19229, 19230, 60
W, H, RIM = 32, 64, 27                                 # RIM: the underside of the bowl, where the flame hangs from


def burning(p): return p[3] > 0 and p[0] > 110 and p[0] - p[2] > 60          # fire, and not stone or iron


def main():
    tiles = render.TileCache(render.tilesets()[SET])
    top, stone = tiles.tile(FLAME).convert('RGBA'), tiles.tile(STONE).convert('RGBA')
    fire, bowl = Image.new('RGBA', (W, W)), top.copy()
    for y in range(W):
        for x in range(W):
            if y < 24 and burning(top.getpixel((x, y))): fire.putpixel((x, y), top.getpixel((x, y))); bowl.putpixel((x, y), (0, 0, 0, 0))
    dark = top.getpixel((7, 24))                                                                   # the inside of the bowl, with nothing standing in it
    for x in range(5, 25): bowl.putpixel((x, 22), dark); bowl.putpixel((x, 23), dark)
    down = fire.crop(fire.getbbox()).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    out = Image.new('RGBA', (W * 4, H * 4))
    for i in range(4):
        f = Image.new('RGBA', (W, H))
        f.alpha_composite(stone, (0, 32)); f.alpha_composite(bowl, (0, 0))
        lick = down if i % 2 == 0 else down.transpose(Image.Transpose.FLIP_LEFT_RIGHT).resize((down.width, down.height + 2 * (i - 2)), Image.Resampling.NEAREST)
        f.alpha_composite(lick, (15 - lick.width // 2, RIM))
        for d in range(4): out.alpha_composite(f, (i * W, d * H))
    path = os.path.join('..', 'graphics', 'Characters', 'pf_brazier_down.png')
    out.save(path)
    print(os.path.basename(path), out.size)


if __name__ == '__main__':
    main()
