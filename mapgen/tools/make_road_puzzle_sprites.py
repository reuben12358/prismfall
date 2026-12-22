#!/usr/bin/env python3
"""Generate crisp 32x32 (128x128 4x4 RPG Maker XP charset) pixel-art sprites
for the R1-R9 main-path road puzzles.

Every sprite is authored with clean dark outlines, readable silhouettes,
high-contrast state differentiation, and transparent backgrounds, then saved
to both graphics/Characters/ and art/out/Graphics/Characters/.
"""
import os
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT_DIRS = [
    os.path.join(ROOT, 'graphics', 'Characters'),
    os.path.join(ROOT, 'art', 'out', 'Graphics', 'Characters'),
]


def save_charset(name, draw_frame_fn):
    """Build a 128x128 (4 cols x 4 rows of 32x32 frames) RMXP charset PNG."""
    sheet = Image.new('RGBA', (128, 128), (0, 0, 0, 0))
    for row in range(4):
        for col in range(4):
            frame = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
            draw_frame_fn(frame, col, row)
            sheet.paste(frame, (col * 32, row * 32))
    for d in OUT_DIRS:
        os.makedirs(d, exist_ok=True)
        sheet.save(os.path.join(d, f'{name}.png'))
    print(f'wrote {name}.png (128x128)')


def draw_lantern(img, col, row, lit=True):
    """Matched stone-and-iron wayfarer lantern pedestal (lit vs unlit)."""
    d = ImageDraw.Draw(img)
    # Soft drop shadow on ground
    d.ellipse([6, 25, 25, 31], fill=(12, 14, 20, 120))
    # Warm golden glow halo ONLY when lit
    if lit:
        pulse = [0, 1, 0, -1][col % 4]
        d.ellipse([2 - pulse, 1 - pulse, 29 + pulse, 26 + pulse], fill=(255, 195, 65, 55))
        d.ellipse([5, 4, 26, 22], fill=(255, 220, 100, 95))

    # Stone pedestal base
    d.rectangle([8, 22, 23, 28], fill=(82, 86, 98, 255), outline=(26, 28, 36, 255))
    d.rectangle([9, 23, 22, 24], fill=(128, 134, 148, 255))
    d.rectangle([10, 20, 21, 22], fill=(64, 68, 80, 255), outline=(26, 28, 36, 255))

    # Iron lantern cage body (x=9..22, y=7..20)
    d.rectangle([9, 7, 22, 20], fill=(38, 42, 54, 255), outline=(20, 22, 30, 255))
    if lit:
        # Brilliant amber-gold lit glass + flickering white-hot flame core
        d.rectangle([11, 9, 20, 18], fill=(255, 168, 36, 255))
        d.rectangle([12, 10, 19, 17], fill=(255, 224, 92, 255))
        fx = 15 + [0, 1, 0, -1][col % 4]
        d.polygon([(fx, 9), (fx - 3, 15), (fx, 17), (fx + 3, 15)], fill=(255, 252, 220, 255))
        d.rectangle([fx - 1, 13, fx + 1, 16], fill=(255, 255, 255, 255))
    else:
        # Cold extinguished dark-indigo glass + dim metallic reflection
        d.rectangle([11, 9, 20, 18], fill=(42, 48, 66, 255))
        d.rectangle([12, 10, 15, 13], fill=(66, 76, 98, 255))
        d.rectangle([15, 15, 16, 18], fill=(28, 30, 38, 255))  # unlit wick

    # Vertical iron cage bars (identical silhouette lit & unlit)
    d.line([(10, 7), (10, 20)], fill=(30, 34, 44, 255))
    d.line([(21, 7), (21, 20)], fill=(30, 34, 44, 255))
    # Peaked iron roof cap + finial ring
    d.polygon([(7, 7), (15, 2), (16, 2), (24, 7)], fill=(58, 64, 78, 255), outline=(20, 22, 30, 255))
    d.line([(10, 6), (15, 3), (21, 6)], fill=(108, 116, 132, 255))
    d.rectangle([14, 0, 17, 2], fill=(210, 175, 92, 255) if lit else (88, 94, 108, 255), outline=(20, 22, 30, 255))


def draw_crate(img, col, row):
    """Sturdy banded timber-and-iron shipping/salt crate (32x32)."""
    d = ImageDraw.Draw(img)
    # Ground drop shadow
    d.rectangle([4, 27, 28, 31], fill=(14, 14, 20, 125))
    # Main wooden cube (top bevel + front face)
    d.rectangle([3, 4, 28, 28], fill=(166, 114, 62, 255), outline=(34, 22, 14, 255))
    # Bright top lid face
    d.rectangle([4, 5, 27, 12], fill=(204, 150, 88, 255))
    d.line([(4, 5), (27, 5)], fill=(232, 186, 124, 255))
    # Horizontal plank seams on front
    for y in (13, 18, 23):
        d.line([(4, y), (27, y)], fill=(116, 74, 38, 255))
    # Diagonal wooden cross brace on front
    d.line([(7, 14), (24, 26)], fill=(192, 138, 78, 255), width=2)
    d.line([(7, 26), (24, 14)], fill=(184, 130, 72, 255), width=2)
    # Dark iron corner brackets & vertical edge framing
    for bx, by in ((4, 5), (23, 5), (4, 23), (23, 23)):
        d.rectangle([bx, by, bx + 4, by + 4], fill=(64, 70, 82, 255), outline=(24, 26, 34, 255))
        img.putpixel((bx + 2, by + 2), (170, 180, 196, 255))  # bright rivet
    # Mid iron band dividing lid and front
    d.rectangle([3, 12, 28, 14], fill=(58, 64, 76, 255), outline=(24, 26, 34, 255))
    d.line([(4, 12), (27, 12)], fill=(122, 130, 148, 255))


def draw_plate(img, col, row):
    """Recessed floor pressure plate with bright brass rim and glowing rune."""
    d = ImageDraw.Draw(img)
    # Dark recessed floor bevel
    d.rectangle([2, 2, 29, 29], fill=(42, 44, 54, 235), outline=(18, 20, 28, 255))
    # Bright brass/gold octagonal frame
    d.rectangle([4, 4, 27, 27], fill=(196, 152, 62, 255), outline=(74, 50, 20, 255))
    d.rectangle([5, 5, 26, 26], outline=(244, 212, 122, 255))
    # Inner stone pad
    d.rectangle([7, 7, 24, 24], fill=(82, 88, 102, 255), outline=(44, 46, 56, 255))
    # Glowing amber-gold target diamond in center
    d.polygon([(15, 9), (22, 15), (15, 22), (9, 15)], fill=(250, 204, 82, 255), outline=(120, 76, 20, 255))
    d.polygon([(15, 12), (19, 15), (15, 19), (12, 15)], fill=(255, 246, 196, 255))
    # Corner bolts
    for cx, cy in ((5, 5), (25, 5), (5, 25), (25, 25)):
        d.rectangle([cx, cy, cx + 1, cy + 1], fill=(255, 235, 165, 255))


def draw_pit(img, col, row, filled=False):
    """Deep dark bog/glacial sinkhole vs crate-bridged filled pit."""
    d = ImageDraw.Draw(img)
    if not filled:
        # Cracked earthy/stone rim
        d.ellipse([1, 2, 30, 29], fill=(86, 76, 68, 255), outline=(28, 24, 22, 255))
        d.ellipse([3, 4, 28, 27], fill=(56, 48, 44, 255))
        # Inner jagged dark abyss
        d.polygon([(6, 9), (12, 6), (20, 6), (26, 10), (27, 18), (23, 25), (14, 26), (6, 22), (4, 15)],
                  fill=(14, 16, 24, 255), outline=(34, 30, 32, 255))
        # Deepest void shadow
        d.ellipse([8, 10, 23, 23], fill=(6, 7, 12, 255))
        # Subtle rim highlight on bottom lip for depth
        d.arc([3, 4, 28, 27], start=20, end=160, fill=(134, 122, 110, 255))
        # Tiny bog/water glint lines inside chasm
        d.line([(11, 18), (15, 18)], fill=(48, 72, 84, 180))
        d.line([(17, 20), (20, 20)], fill=(48, 72, 84, 160))
    else:
        # Filled sinkhole: flush walkable timber crate top embedded in pit rim
        d.ellipse([1, 2, 30, 29], fill=(72, 64, 58, 230), outline=(26, 22, 20, 255))
        d.rectangle([4, 4, 27, 27], fill=(156, 112, 64, 255), outline=(36, 24, 14, 255))
        for y in (9, 14, 19, 24):
            d.line([(5, y), (26, y)], fill=(112, 76, 40, 255))
        d.rectangle([5, 5, 26, 6], fill=(192, 144, 88, 255))
        for bx, by in ((5, 5), (23, 5), (5, 23), (23, 23)):
            d.rectangle([bx, by, bx + 3, by + 3], fill=(70, 76, 86, 255))


def draw_gate_stone(img, col, row):
    """Ornate carved stone-and-iron portcullis gate with warm gold lock crest."""
    d = ImageDraw.Draw(img)
    d.rectangle([1, 27, 30, 31], fill=(14, 14, 20, 120))
    # Heavy stone side piers
    d.rectangle([1, 2, 7, 29], fill=(148, 144, 138, 255), outline=(30, 30, 38, 255))
    d.rectangle([24, 2, 30, 29], fill=(148, 144, 138, 255), outline=(30, 30, 38, 255))
    d.line([(2, 3), (2, 28)], fill=(198, 194, 186, 255))
    d.line([(25, 3), (25, 28)], fill=(198, 194, 186, 255))
    # Iron portcullis crossbars between piers
    d.rectangle([7, 4, 24, 28], fill=(42, 46, 58, 230), outline=(22, 24, 32, 255))
    for x in (10, 15, 20):
        d.rectangle([x, 5, x + 2, 27], fill=(88, 96, 114, 255), outline=(24, 26, 36, 255))
    for y in (8, 16, 24):
        d.rectangle([7, y, 24, y + 2], fill=(72, 78, 94, 255), outline=(24, 26, 36, 255))
    # Gold seal emblem in center
    d.polygon([(15, 11), (20, 16), (15, 21), (11, 16)], fill=(238, 192, 74, 255), outline=(74, 48, 14, 255))
    d.rectangle([14, 15, 17, 17], fill=(255, 244, 188, 255))


def draw_signal_gate(img, col, row, color='red', shut=True):
    """Unmistakable Red / Blue Ironway Signal Gate (shut barrier vs open floor rail)."""
    d = ImageDraw.Draw(img)
    if color == 'red':
        hi = (255, 92, 92, 255)
        mid = (218, 42, 48, 255)
        dk = (118, 18, 26, 255)
        glow = (255, 210, 190, 255)
    else:
        hi = (88, 210, 255, 255)
        mid = (36, 128, 236, 255)
        dk = (18, 56, 128, 255)
        glow = (205, 244, 255, 255)

    if shut:
        # Solid upright signal barricade with glowing energy bars & diamond core
        d.rectangle([1, 27, 30, 31], fill=(12, 12, 18, 130))
        d.rectangle([1, 2, 30, 28], fill=(38, 42, 52, 255), outline=(16, 18, 24, 255))
        # Colored armored side posts
        d.rectangle([2, 3, 7, 27], fill=mid, outline=dk)
        d.rectangle([24, 3, 29, 27], fill=mid, outline=dk)
        d.line([(3, 4), (3, 26)], fill=hi)
        d.line([(25, 4), (25, 26)], fill=hi)
        # Glowing horizontal energy beams
        for y in (6, 13, 20):
            d.rectangle([7, y, 24, y + 4], fill=mid, outline=dk)
            d.line([(8, y + 1), (23, y + 1)], fill=hi)
            d.line([(8, y + 2), (23, y + 2)], fill=glow)
        # Center signal crystal
        d.polygon([(15, 9), (21, 15), (15, 21), (10, 15)], fill=hi, outline=dk)
        d.rectangle([14, 14, 17, 16], fill=(255, 255, 255, 255))
    else:
        # Open state: flat recessed floor rail slot with colored side markers (through=True!)
        d.rectangle([2, 11, 29, 21], fill=(34, 38, 46, 200), outline=(18, 20, 26, 220))
        d.rectangle([3, 13, 28, 19], fill=(22, 24, 32, 210))
        # Colored left & right recessed socket caps so player always sees Red vs Blue slot!
        d.rectangle([2, 10, 7, 22], fill=mid, outline=dk)
        d.rectangle([24, 10, 29, 22], fill=mid, outline=dk)
        d.rectangle([3, 12, 5, 20], fill=hi)
        d.rectangle([26, 12, 28, 20], fill=hi)
        # Faint center dashed line matching gate color
        for x in (10, 15, 20):
            d.rectangle([x, 15, x + 2, 17], fill=mid)


def draw_signal_switch(img, col, row):
    """Split Red / Blue floor signal switch pad."""
    d = ImageDraw.Draw(img)
    d.rectangle([2, 2, 29, 29], fill=(36, 40, 50, 245), outline=(16, 18, 24, 255))
    # Left half: vivid Red
    d.rectangle([4, 4, 15, 27], fill=(218, 42, 48, 255), outline=(112, 18, 24, 255))
    d.rectangle([5, 5, 14, 10], fill=(255, 104, 104, 255))
    # Right half: vivid Blue
    d.rectangle([16, 4, 27, 27], fill=(36, 128, 236, 255), outline=(18, 54, 122, 255))
    d.rectangle([17, 5, 26, 10], fill=(104, 212, 255, 255))
    # Bright center split bar + arrows
    d.rectangle([14, 3, 17, 28], fill=(250, 240, 190, 255), outline=(42, 36, 24, 255))
    d.polygon([(7, 16), (12, 12), (12, 20)], fill=(255, 236, 224, 255))
    d.polygon([(24, 16), (19, 12), (19, 20)], fill=(224, 248, 255, 255))


if __name__ == '__main__':
    save_charset('pf_road_lantern_lit', lambda im, c, r: draw_lantern(im, c, r, lit=True))
    save_charset('pf_road_lantern_off', lambda im, c, r: draw_lantern(im, c, r, lit=False))
    save_charset('pf_road_crate', draw_crate)
    save_charset('pf_road_plate', draw_plate)
    save_charset('pf_road_pit', lambda im, c, r: draw_pit(im, c, r, filled=False))
    save_charset('pf_road_pit_filled', lambda im, c, r: draw_pit(im, c, r, filled=True))
    save_charset('pf_road_gate_stone', draw_gate_stone)
    save_charset('pf_road_gate_red_shut', lambda im, c, r: draw_signal_gate(im, c, r, 'red', True))
    save_charset('pf_road_gate_red_open', lambda im, c, r: draw_signal_gate(im, c, r, 'red', False))
    save_charset('pf_road_gate_blue_shut', lambda im, c, r: draw_signal_gate(im, c, r, 'blue', True))
    save_charset('pf_road_gate_blue_open', lambda im, c, r: draw_signal_gate(im, c, r, 'blue', False))
    save_charset('pf_road_switch', draw_signal_switch)
