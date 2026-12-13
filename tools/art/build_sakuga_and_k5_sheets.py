#!/usr/bin/env python3
"""Generate crisp exact2x hard-alpha pixel art for:
1) Sakuga Combat VFX (speedlines, razor slashes, ground crater, aura flame pillar)
2) Kestrel Act 5 Overdrive VFX (6 glowing Poké Ball orbs)
3) Kestrel Unbound 8-frame acting sheet (act_k5_kestrel_unbound.png) derived pixel-exact from KESTREL.png

Triple-syncs every output (independent copies, nlink==1, identical SHA-256) to:
  - /home/antigravity/pf_wt/graphics/<subpath>
  - /home/antigravity/pf_wt/art/out/Graphics/<subpath>
  - /home/antigravity/pf_engine_run/game/Graphics/<subpath>
"""
import hashlib
import math
import os
import random
import shutil
import numpy as np
from PIL import Image, ImageDraw

REPO_GFX = "/home/antigravity/pf_wt/graphics"
ARTOUT_GFX = "/home/antigravity/pf_wt/art/out/Graphics"
ENGINE_GFX = "/home/antigravity/pf_engine_run/game/Graphics"
QA_DIR = "/tmp/sakuga_art_qa"
os.makedirs(QA_DIR, exist_ok=True)


def exact2x(native_img: Image.Image) -> Image.Image:
    w, h = native_img.size
    return native_img.resize((w * 2, h * 2), Image.NEAREST)


def verify_and_triple_sync(img: Image.Image, subpath: str):
    arr = np.array(img.convert("RGBA"))
    alpha = arr[..., 3]
    semi = int(np.sum((alpha > 0) & (alpha < 255)))
    assert semi == 0, f"{subpath} has {semi} semi-transparent pixels!"
    out_paths = [
        os.path.join(REPO_GFX, subpath),
        os.path.join(ARTOUT_GFX, subpath),
        os.path.join(ENGINE_GFX, subpath),
    ]
    for p in out_paths:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        if os.path.exists(p):
            os.remove(p)
    img.save(out_paths[0], format="PNG")
    shutil.copy2(out_paths[0], out_paths[1])
    shutil.copy2(out_paths[0], out_paths[2])
    shas = [hashlib.sha256(open(p, "rb").read()).hexdigest() for p in out_paths]
    assert len(set(shas)) == 1, f"SHA mismatch on {subpath}"
    for p in out_paths:
        assert os.stat(p).st_nlink == 1, f"Hardlink detected on {p}"
    print(f"SYNCED {subpath:46s} {img.size} semi=0 sha={shas[0][:10]}")


def build_speedlines():
    """2x2 grid of 512x384 (native 256x192) crisp pixel anime radial speedlines."""
    nw, nh = 256, 192
    sheet = Image.new("RGBA", (nw * 2, nh * 2), (0, 0, 0, 0))
    rng = random.Random(20261212)
    for fi in range(4):
        cell = Image.new("RGBA", (nw, nh), (0, 0, 0, 0))
        px = cell.load()
        cx, cy = nw / 2.0, nh / 2.0
        # 58 sharp radial wedge streaks pointing inward from screen edges
        n_rays = 58
        for i in range(n_rays):
            ang = (2.0 * math.pi * i / n_rays) + fi * 0.042 + rng.uniform(-0.018, 0.018)
            r_in = rng.uniform(54.0, 92.0)
            r_out = 175.0
            thick = rng.choice([1, 1, 2])
            col = (245, 250, 255, 255) if (i + fi) % 3 != 0 else (180, 215, 255, 255)
            ca, sa = math.cos(ang), math.sin(ang)
            pa, pb = -sa, ca
            steps = int(r_out - r_in)
            for s in range(steps):
                r = r_in + s
                # Taper width smoothly from 1px at tip to thick+1 at edge
                w_rad = 0 if s < 14 else (1 if s < 42 else thick)
                for off in range(-w_rad, w_rad + 1):
                    x = int(round(cx + ca * r + pa * off))
                    y = int(round(cy + sa * r + pb * off))
                    if 0 <= x < nw and 0 <= y < nh:
                        px[x, y] = col
        gx, gy = (fi % 2) * nw, (fi // 2) * nh
        sheet.paste(cell, (gx, gy))
    full = exact2x(sheet)
    verify_and_triple_sync(full, "Animations/pf_vfx_sakuga_speedlines.png")
    return full


def build_slashes():
    """4x2 grid of 128x128 (native 64x64) razor anime crescent slashes + X-impact flash."""
    cw, ch = 64, 64
    sheet = Image.new("RGBA", (cw * 4, ch * 2), (0, 0, 0, 0))
    pal_ice = [(255, 255, 255, 255), (170, 240, 255, 255), (75, 165, 255, 255), (28, 52, 130, 255)]
    pal_red = [(255, 255, 245, 255), (255, 155, 120, 255), (225, 42, 68, 255), (90, 12, 32, 255)]

    for row, pal in enumerate([pal_ice, pal_red]):
        for col_idx in range(4):
            cell = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
            px = cell.load()
            cx, cy = 32.0, 32.0
            if col_idx < 3:
                # Sweeping diagonal crescent arc expanding across frames 0..2
                start_a = -2.35 + col_idx * 0.45
                end_a = start_a + (1.65 - col_idx * 0.25)
                rad = 18.0 + col_idx * 4.5
                for y in range(ch):
                    for x in range(cw):
                        dx, dy = x - cx, y - cy
                        r = math.hypot(dx, dy)
                        a = math.atan2(dy, dx)
                        if start_a <= a <= end_a:
                            u = (a - start_a) / max(0.001, (end_a - start_a))
                            # Crescent thickness peaks in middle, tapers sharp at ends
                            thick = math.sin(u * math.pi) * (7.5 - col_idx * 1.4)
                            d = abs(r - rad)
                            if d <= thick:
                                if d <= thick * 0.32:
                                    px[x, y] = pal[0]
                                elif d <= thick * 0.65:
                                    px[x, y] = pal[1]
                                elif d <= thick * 0.88:
                                    px[x, y] = pal[2]
                                else:
                                    px[x, y] = pal[3]
            else:
                # Frame 3: Crisp 4-point anime X-slash parry spark burst
                for y in range(ch):
                    for x in range(cw):
                        dx, dy = x - cx, y - cy
                        r = math.hypot(dx, dy)
                        # Two sharp diagonal blades + inner diamond
                        d1 = abs(dx - dy) * 0.707
                        d2 = abs(dx + dy) * 0.707
                        m = min(d1, d2)
                        t = max(0.0, 4.5 - r * 0.14)
                        if (m <= t and r <= 29) or r <= 6.5:
                            if r <= 4.0 or m <= t * 0.35:
                                px[x, y] = pal[0]
                            elif m <= t * 0.7 or r <= 6.5:
                                px[x, y] = pal[1]
                            else:
                                px[x, y] = pal[2]
            sheet.paste(cell, (col_idx * cw, row * ch))
    full = exact2x(sheet)
    verify_and_triple_sync(full, "Animations/pf_vfx_sakuga_slash.png")
    return full


def build_crater():
    """2x1 grid of 128x128 (native 64x64) cracked-stone impact craters stamped on floor."""
    cw, ch = 64, 64
    sheet = Image.new("RGBA", (cw * 2, ch), (0, 0, 0, 0))
    c_void = (14, 12, 22, 255)
    c_dark = (34, 30, 48, 255)
    c_mid  = (62, 58, 82, 255)
    c_hi   = (106, 102, 132, 255)
    c_glow = (230, 72, 92, 255)

    for variant in range(2):
        cell = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        px = cell.load()
        cx, cy = 32.0, 34.0
        rng = random.Random(900 + variant * 17)
        # Elliptical smashed pit (isometric top-down squash 1.0 x 0.62)
        for y in range(ch):
            for x in range(cw):
                dx = (x - cx)
                dy = (y - cy) / 0.62
                r = math.hypot(dx, dy)
                ang = math.atan2(dy, dx)
                jag = 2.4 * math.sin(ang * 7 + variant) + 1.5 * math.cos(ang * 13)
                rr = r + jag
                if rr < 11.5:
                    px[x, y] = c_void if (variant == 0 or rr < 7.0) else c_glow
                elif rr < 16.5:
                    px[x, y] = c_dark
                elif rr < 19.2:
                    px[x, y] = c_hi if dy > 0 else c_mid
        # 10 jagged radial fracture lines
        for i in range(10):
            ang = (2 * math.pi * i / 10.0) + rng.uniform(-0.18, 0.18)
            length = rng.uniform(21.0, 29.0)
            x, y = cx + math.cos(ang) * 14.0, cy + math.sin(ang) * 9.0
            for step in range(int(length - 14)):
                x += math.cos(ang) + rng.uniform(-0.35, 0.35)
                y += math.sin(ang) * 0.62 + rng.uniform(-0.25, 0.25)
                ix, iy = int(round(x)), int(round(y))
                if 1 <= ix < cw - 1 and 1 <= iy < ch - 1:
                    px[ix, iy] = c_void
                    if step < 7:
                        px[ix, iy + 1] = c_hi
                    elif variant == 1 and step < 4:
                        px[ix, iy] = c_glow
        sheet.paste(cell, (variant * cw, 0))
    full = exact2x(sheet)
    verify_and_triple_sync(full, "Animations/pf_vfx_sakuga_crater.png")
    return full


def build_aura():
    """4x2 grid of 128x128 (native 64x64) surging pixel anime aura pillars (row0 cyan/violet, row1 crimson/gold)."""
    cw, ch = 64, 64
    sheet = Image.new("RGBA", (cw * 4, ch * 2), (0, 0, 0, 0))
    pals = [
        [(245, 252, 255, 255), (140, 220, 255, 255), (96, 82, 235, 255), (42, 24, 110, 255)],
        [(255, 250, 225, 255), (255, 195, 78, 255), (235, 52, 76, 255), (110, 14, 34, 255)],
    ]
    for r_idx, pal in enumerate(pals):
        for f_idx in range(4):
            cell = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
            px = cell.load()
            phase = f_idx * (math.pi / 2.0)
            for y in range(6, ch - 4):
                ny = (ch - 4 - y) / float(ch - 10)  # 0 at base, 1 at tip
                base_w = (1.0 - ny * 0.72) * 19.0
                for x in range(8, cw - 8):
                    dx = x - 32.0
                    # Rising flickering tongue distortion
                    wobble = (
                        3.4 * math.sin(ny * 8.5 - phase + dx * 0.16)
                        + 2.2 * math.cos(ny * 14.0 - phase * 2.0 - dx * 0.24)
                    )
                    # Hollow-core ring at bottom + rising spires
                    dist = abs(dx) - wobble * 0.45
                    if dist < base_w:
                        # Cut some sharp vertical flame notches at top
                        tip_cut = ny + 0.14 * math.sin(dx * 0.55 + phase)
                        if tip_cut < 0.96:
                            u = dist / max(1.0, base_w)
                            if u < 0.30 and ny < 0.55:
                                px[x, y] = pal[0]
                            elif u < 0.62:
                                px[x, y] = pal[1]
                            elif u < 0.86:
                                px[x, y] = pal[2]
                            else:
                                px[x, y] = pal[3]
            sheet.paste(cell, (f_idx * cw, r_idx * ch))
    full = exact2x(sheet)
    verify_and_triple_sync(full, "Animations/pf_vfx_sakuga_aura.png")
    return full


def build_k5_orbs():
    """4x1 grid of 64x64 (native 32x32) crisp pixel Poké Ball energy orbs (violet->gold pulse)."""
    cw, ch = 32, 32
    sheet = Image.new("RGBA", (cw * 4, ch), (0, 0, 0, 0))
    palettes = [
        ((255, 255, 255, 255), (210, 175, 255, 255), (145, 78, 240, 255), (56, 22, 118, 255)),
        ((255, 255, 245, 255), (255, 224, 150, 255), (230, 145, 58, 255), (112, 46, 20, 255)),
        ((255, 255, 255, 255), (255, 244, 188, 255), (255, 196, 72, 255), (145, 72, 24, 255)),
        ((255, 255, 255, 255), (232, 196, 255, 255), (195, 108, 255, 255), (84, 30, 148, 255)),
    ]
    for fi, (c0, c1, c2, c3) in enumerate(palettes):
        cell = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        px = cell.load()
        cx, cy = 15.5, 15.5
        rad = 6.2 + (0.8 if fi in (1, 2) else 0.0)
        # Pixel Poké Ball core + crisp 4-point star glint
        for y in range(ch):
            for x in range(cw):
                dx, dy = x - cx, y - cy
                r = math.hypot(dx, dy)
                if r <= rad:
                    if abs(dy) < 0.9 and r > 2.2:
                        px[x, y] = c3  # equatorial Poké Ball band
                    elif r <= 1.9:
                        px[x, y] = c0  # center button
                    elif r <= 2.9:
                        px[x, y] = c3
                    elif dy < 0:
                        px[x, y] = c1 if r < rad - 1.2 else c2
                    else:
                        px[x, y] = c0 if r < rad - 1.8 else c1
                elif r <= rad + 1.1:
                    px[x, y] = c3
        # Crisp cardinal pixel sparkle rays
        ray_len = 3 if fi % 2 == 0 else 5
        for k in range(1, ray_len + 1):
            col = c0 if k <= 2 else c1
            for rx, ry in [(15 + int(rad) + k, 15), (15 - int(rad) - k, 15), (15, 15 + int(rad) + k), (15, 15 - int(rad) - k)]:
                if 0 <= rx < cw and 0 <= ry < ch:
                    px[rx, ry] = col
        sheet.paste(cell, (fi * cw, 0))
    full = exact2x(sheet)
    verify_and_triple_sync(full, "Animations/pf_vfx_k5_orbs.png")
    return full


def build_kestrel_unbound_sheet():
    """4x2 grid of 64x64 (native 32x32) Kestrel Unbound acting sheet built strictly from KESTREL.png native pixels."""
    k_img = Image.open(os.path.join(ENGINE_GFX, "Characters/KESTREL.png")).convert("RGBA")
    # Down-idle frame is top-left 32x48 -> downsample 2x nearest to native 16x24
    idle_2x = k_img.crop((0, 0, 32, 48))
    idle_nat = idle_2x.resize((16, 24), Image.NEAREST)
    # Also grab pointing frame from pose_KESTREL.png (cell 1 of 4: x=32..64, y=0..48)
    pose_img = Image.open(os.path.join(ENGINE_GFX, "Characters/pose_KESTREL.png")).convert("RGBA")
    point_nat = pose_img.crop((32, 0, 64, 48)).resize((16, 24), Image.NEAREST)

    # Exact Kestrel native palette
    OUT1 = (1, 1, 9, 255)
    OUT2 = (7, 8, 22, 255)
    HAIR_M = (53, 64, 105, 255)
    HAIR_D = (23, 35, 66, 255)
    HAIR_H = (101, 132, 185, 255)
    COAT_M = (51, 49, 68, 255)
    COAT_D = (30, 28, 48, 255)
    COAT_H = (79, 82, 113, 255)
    SKIN = (219, 175, 149, 255)
    SKIN_D = (209, 138, 105, 255)
    SCARF_M = (209, 54, 68, 255)
    SCARF_D = (150, 26, 43, 255)
    # Gauntlet iron + overload violet + unbound gold
    IRON_D = (68, 72, 86, 255)
    IRON_L = (138, 146, 168, 255)
    VIO_M  = (178, 92, 255, 255)
    VIO_H  = (242, 218, 255, 255)
    GOLD_M = (255, 198, 76, 255)
    GOLD_H = (255, 248, 212, 255)

    cw, ch = 32, 32
    sheet = Image.new("RGBA", (cw * 4, ch * 2), (0, 0, 0, 0))

    def place_base(src_16x24, dy=0):
        c = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        # Center 16px inside 32px -> x=8..24; feet at native row 30 (matching idle row 22 + 8 -> 30)
        c.paste(src_16x24, (8, 7 + dy))
        return c

    # Frame 0: Exact idle front
    f0 = place_base(idle_nat, dy=0)

    # Frame 1: Head bowed slightly (shift head rows 0..10 down 1px), eyes shut (dark lids)
    f1 = place_base(idle_nat, dy=0)
    p1 = f1.load()
    # Copy head down 1px
    head_crop = idle_nat.crop((0, 0, 16, 11))
    f1.paste(head_crop, (8, 8), head_crop)
    # Darken eyes (native rows ~15..16 in cell -> shut lids)
    for ex in (12, 13, 18, 19):
        if p1[ex, 16][3] > 0:
            p1[ex, 16] = OUT1

    # Frame 2: Gauntlet fist clenched at chest (blended cleanly into coat sleeve)
    f2 = place_base(idle_nat, dy=0)
    p2 = f2.load()
    # Forearm across chest (x=12..17, y=19..22)
    for xx in range(13, 18):
        p2[xx, 19] = OUT1
        p2[xx, 20] = IRON_L if xx == 15 else IRON_D
        p2[xx, 21] = VIO_M if xx == 16 else IRON_D
        p2[xx, 22] = OUT1
    p2[16, 20] = VIO_H
    p2[12, 20] = OUT1; p2[12, 21] = OUT1
    p2[18, 20] = OUT1; p2[18, 21] = OUT1

    # Frame 3: Right arm raised naturally to head height (chibi proportion, angled slightly out)
    f3 = place_base(idle_nat, dy=0)
    p3 = f3.load()
    # Erase lower-left hanging arm pixels so the arm actually lifts up
    for yy in range(20, 25):
        for xx in range(9, 12):
            p3[xx, yy] = (0, 0, 0, 0)
    # Shoulder & angled upper arm going up-left (x=7..11, y=13..19)
    for xx, yy, col in [
        (10, 18, COAT_M), (11, 18, COAT_D), (9, 18, OUT1),
        (9, 17, COAT_H), (10, 17, COAT_M), (8, 17, OUT1),
        (8, 16, COAT_H), (9, 16, COAT_M), (7, 16, OUT1), (10, 16, OUT1),
        (8, 15, IRON_D), (9, 15, IRON_L), (7, 15, OUT1), (10, 15, OUT1),
        (7, 14, IRON_D), (8, 14, VIO_H),  (9, 14, IRON_L), (6, 14, OUT1), (10, 14, OUT1),
        (7, 13, IRON_L), (8, 13, VIO_M),  (9, 13, IRON_D), (6, 13, OUT1), (10, 13, OUT1),
        (7, 12, OUT1),   (8, 12, OUT1),   (9, 12, OUT1),
    ]:
        p3[xx, yy] = col
    # Subtle violet sparks right around the raised gauntlet fist
    for sx, sy, col in [(5, 13, VIO_H), (8, 11, GOLD_H), (6, 11, VIO_M), (10, 11, VIO_M)]:
        p3[sx, sy] = col

    # Frame 4: Tremble + blazing overload cracks + wind-whipped scarf
    f4 = f3.copy()
    p4 = f4.load()
    p4[7, 14] = VIO_M; p4[8, 14] = GOLD_H; p4[9, 14] = VIO_H
    p4[7, 13] = GOLD_H; p4[8, 13] = VIO_H; p4[9, 13] = GOLD_M
    for sx, sy, col in [(5, 12, GOLD_H), (5, 15, VIO_H), (8, 10, GOLD_H), (6, 10, VIO_H), (10, 10, GOLD_M)]:
        p4[sx, sy] = col
    # Wind-whipped red scarf streaming right
    for xx, yy, col in [
        (21, 18, OUT1), (22, 18, SCARF_M), (23, 18, SCARF_M), (24, 17, SCARF_M), (25, 17, SCARF_D), (26, 17, OUT1),
        (22, 19, SCARF_D), (23, 19, SCARF_D), (24, 18, SCARF_D), (22, 17, OUT1), (23, 17, OUT1), (24, 16, OUT1),
    ]:
        p4[xx, yy] = col

    # Frame 5: Dynamic 45-degree diagonal recoil (arms angled down-out, coat & scarf flaring!)
    f5 = place_base(idle_nat, dy=0)
    p5 = f5.load()
    # Left arm (viewer-left, Kestrel's right) thrown outward & slightly down-diagonal
    for xx, yy, col in [
        (9, 18, COAT_H), (8, 19, COAT_M), (7, 20, IRON_D), (6, 21, GOLD_H),
        (9, 19, COAT_D), (8, 20, COAT_D), (7, 21, IRON_L), (6, 20, IRON_D),
        (8, 18, OUT1), (7, 19, OUT1), (6, 19, OUT1), (5, 20, OUT1), (5, 21, OUT1), (6, 22, OUT1), (7, 22, OUT1),
    ]:
        p5[xx, yy] = col
    # Right arm (viewer-right, Kestrel's left) braced outward-down
    for xx, yy, col in [
        (22, 18, COAT_H), (23, 19, COAT_M), (24, 20, COAT_D), (25, 21, SKIN),
        (22, 19, COAT_D), (23, 20, COAT_D), (24, 21, COAT_D),
        (23, 18, OUT1), (24, 19, OUT1), (25, 20, OUT1), (26, 21, OUT1), (25, 22, OUT1), (24, 22, OUT1),
    ]:
        p5[xx, yy] = col
    # Flared coat hems
    for yy in range(23, 28):
        spread = (yy - 22) // 2
        p5[9 - spread, yy] = OUT1; p5[10 - spread, yy] = COAT_M; p5[11 - spread, yy] = COAT_D
        p5[22 + spread, yy] = OUT1; p5[21 + spread, yy] = COAT_M; p5[20 + spread, yy] = COAT_D
    # Billowing red scarf wings
    for xx, yy in [(6, 16), (7, 16), (8, 17), (23, 17), (24, 16), (25, 16), (26, 15)]:
        p5[xx, yy] = SCARF_M
        p5[xx, yy + 1] = SCARF_D
    # Shattering gauntlet shards bursting off right hand
    for sx, sy, col in [(4, 18, IRON_L), (3, 21, GOLD_H), (5, 23, VIO_H), (8, 14, GOLD_M)]:
        p5[sx, sy] = col

    # Frame 6: Gauntlet shattered — bare right hand glowing warm gold, coat billowing
    f6 = f5.copy()
    p6 = f6.load()
    for sx, sy in [(4, 18), (3, 21), (5, 23), (8, 14)]:
        p6[sx, sy] = (0, 0, 0, 0)
    # Bare hand + crisp warm gold glow
    p6[7, 20] = COAT_M; p6[7, 21] = SKIN_D; p6[6, 21] = SKIN; p6[6, 20] = SKIN
    for gx, gy, col in [(5, 21, GOLD_H), (6, 22, GOLD_M), (5, 20, GOLD_M), (4, 21, GOLD_M), (6, 19, GOLD_H)]:
        p6[gx, gy] = col

    # Frame 7: Unbound battle stance (built from pose_KESTREL pointing frame + gold aura + wind scarf!)
    f7 = place_base(point_nat, dy=0)
    p7 = f7.load()
    for xx, yy, col in [(22, 17, SCARF_M), (23, 17, SCARF_M), (24, 16, SCARF_M), (25, 16, SCARF_D), (26, 15, SCARF_D),
                        (22, 18, SCARF_D), (23, 18, SCARF_D)]:
        p7[xx, yy] = col
    # Subtle golden glint on extended hand
    for gx, gy, col in [(7, 18, GOLD_H), (8, 17, GOLD_M), (6, 19, GOLD_M)]:
        if p7[gx, gy][3] == 0:
            p7[gx, gy] = col

    frames = [f0, f1, f2, f3, f4, f5, f6, f7]
    for i, fr in enumerate(frames):
        sheet.paste(fr, ((i % 4) * cw, (i // 4) * ch))

    full = exact2x(sheet)
    verify_and_triple_sync(full, "Characters/act_k5_kestrel_unbound.png")
    return full


def main():
    s_spd = build_speedlines()
    s_sls = build_slashes()
    s_crt = build_crater()
    s_aur = build_aura()
    s_orb = build_k5_orbs()
    s_kes = build_kestrel_unbound_sheet()

    # Build a crisp dark-background QA proof contact sheet
    proof = Image.new("RGBA", (1024, 620), (16, 18, 28, 255))
    d = ImageDraw.Draw(proof)
    # Top left: Kestrel Unbound 8 frames at 2x (512x256)
    proof.paste(s_kes.resize((512, 256), Image.NEAREST), (16, 26), s_kes.resize((512, 256), Image.NEAREST))
    d.text((16, 8), "act_k5_kestrel_unbound.png (4x2, 64x64 cells, shown 2x)", fill=(245, 240, 200))
    # Top right: K5 Orbs + Crater
    proof.paste(s_orb.resize((460, 115), Image.NEAREST), (544, 26), s_orb.resize((460, 115), Image.NEAREST))
    d.text((544, 8), "pf_vfx_k5_orbs.png (4x1, 64x64)", fill=(245, 240, 200))
    proof.paste(s_crt, (544, 166), s_crt)
    d.text((544, 148), "pf_vfx_sakuga_crater.png (2x1, 128x128)", fill=(245, 240, 200))
    # Bottom left: Slashes
    proof.paste(s_sls.resize((460, 230), Image.NEAREST), (16, 310), s_sls.resize((460, 230), Image.NEAREST))
    d.text((16, 292), "pf_vfx_sakuga_slash.png (4x2, 128x128)", fill=(245, 240, 200))
    # Bottom middle: Aura
    proof.paste(s_aur.resize((320, 160), Image.NEAREST), (496, 310), s_aur.resize((320, 160), Image.NEAREST))
    d.text((496, 292), "pf_vfx_sakuga_aura.png (4x2)", fill=(245, 240, 200))
    # Bottom right: Speedlines cell 0
    spd0 = s_spd.crop((0, 0, 512, 384)).resize((180, 135), Image.NEAREST)
    proof.paste(spd0, (828, 310), spd0)
    d.text((828, 292), "speedlines f0", fill=(245, 240, 200))

    qa_path = os.path.join(QA_DIR, "sakuga_and_k5_art_proof.png")
    proof.convert("RGB").save(qa_path)
    print(f"QA PROOF: {qa_path}")


if __name__ == "__main__":
    main()
