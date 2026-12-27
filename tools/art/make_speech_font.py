#!/usr/bin/env python3
"""Prismfall Speech: Power Green Narrow with the letters that four dots are too few for (w m v W M N V Y & @ % # *) taken from Power Green, which
has five, and a space a dot wider. Narrow's w reads as a u and its m as an n: "worse weather" came out "uorse ueather". Same size, same baseline.
Both fonts are Marin H.'s (tweaked by Maruno) and ship with Pokemon Essentials; docs/CREDITS.md.

    python3 -I tools/art/make_speech_font.py /home/claude/ref/ebdx_renovation/Fonts     writes fonts/prismfall speech.ttf
    python3 -I tools/art/make_speech_font.py DIR --sample out.png                       and a picture of the two side by side

The game asks for "Prismfall Speech" and falls back on Power Green Narrow (Cutscenes 013). tools/package.sh ships fonts/ as Fonts/."""
import os
import sys

from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WIDE = 'wmvWMNVY&@%#*'
NAME = 'Prismfall Speech'


def make(folder):
    narrow, wide = TTFont(os.path.join(folder, 'power green narrow.ttf')), TTFont(os.path.join(folder, 'power green.ttf'))
    assert narrow['head'].unitsPerEm == wide['head'].unitsPerEm and narrow['hhea'].ascent == wide['hhea'].ascent
    a, b = narrow.getBestCmap(), wide.getBestCmap()
    for c in WIDE:
        to, frm = a[ord(c)], b[ord(c)]
        g = wide['glyf'][frm]
        assert not g.isComposite(), c
        narrow['glyf'][to] = g
        narrow['hmtx'][to] = wide['hmtx'][frm]
    space = a[32]
    narrow['hmtx'][space] = (narrow['hmtx'][space][0] + 64, narrow['hmtx'][space][1])
    for rec in narrow['name'].names:
        if rec.nameID in (1, 3, 4, 6, 16):
            text = NAME.replace(' ', '') if rec.nameID == 6 else NAME
            rec.string = text.encode(rec.getEncoding())
    out = os.path.join(ROOT, 'fonts', 'prismfall speech.ttf')
    narrow.save(out)
    return out


if __name__ == '__main__':
    path = make(sys.argv[1])
    print('wrote', os.path.relpath(path, ROOT))
    if '--sample' in sys.argv:
        from PIL import Image, ImageDraw, ImageFont
        words = ["I have stood on that pier in worse weather than this,", "and nobody ever came. You came. WARDEN MARISOL NVY", "The Mammoth of Woolwich swam home & won 50% #1"]
        im = Image.new('RGB', (560, 32 * 7), (248, 248, 248))
        d = ImageDraw.Draw(im)
        for i, f in enumerate((os.path.join(sys.argv[1], 'power green narrow.ttf'), path)):
            font = ImageFont.truetype(f, 24, layout_engine=ImageFont.Layout.BASIC)
            d.fontmode = '1'
            for j, t in enumerate(words):
                d.text((8, 6 + (i * 112) + (j * 32)), t, font=font, fill=(80, 80, 88))
        im.resize((1680, 672), 0).save(sys.argv[sys.argv.index('--sample') + 1])
