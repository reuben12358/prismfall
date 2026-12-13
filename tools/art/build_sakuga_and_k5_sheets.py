#!/usr/bin/env python3
"""Generate crisp exact2x hard-alpha Gen-5 B2W2 / Rejuvenation V14 pixel art for:
1) pf_vfx_sakuga_speedlines.png  (1024x768 = 2x2 of 512x384, thin outer-border-only anime speedlines)
2) pf_vfx_sakuga_slash.png       (512x256 = 4x2 of 128x128, full-cell cel-shaded sweeping crescents + X-star)
3) pf_vfx_sakuga_crater.png      (256x128 = 2x1 of 128x128, top-lit RPG Maker stone impact craters + rubble)
4) pf_vfx_sakuga_aura.png        (512x256 = 4x2 of 128x128, hollow-core layered rising energy wisps + ground ring)
5) pf_vfx_k5_orbs.png            (256x64  = 4x1 of 64x64, crisp Mega-Resonance Poke Ball energy orbs)
6) act_k5_kestrel_unbound.png    (256x128 = 4x2 of 64x64, pixel-matched from KESTREL.png & pose_KESTREL.png)

Triple-syncs every output (independent copies, nlink==1, identical SHA-256, semi==0) to:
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
QA_DIR = "/tmp/sakuga_v2_qa"
os.makedirs(QA_DIR, exist_ok=True)


def exact2x(native_img: Image.Image) -> Image.Image:
    w, h = native_img.size
    return native_img.resize((w * 2, h * 2), Image.NEAREST)


def verify_and_triple_sync(img: Image.Image, subpath: str):
    arr = np.array(img.convert("RGBA"))
    alpha = arr[..., 3]
    semi = int(np.sum((alpha > 0) & (alpha < 255)))
    assert semi == 0, f"{subpath} has {semi} semi-transparent pixels!"
    # Verify exact2x pixel-doubling integrity
    dx = int(np.sum(arr[:, 0::2] != arr[:, 1::2]))
    dy = int(np.sum(arr[0::2, :] != arr[1::2, :]))
    assert dx == 0 and dy == 0, f"{subpath} failed exact2x check (dx={dx}, dy={dy})!"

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
    print(f"SYNCED {subpath:46s} {img.size} exact2x=OK semi=0 sha={shas[0][:10]}")


def build_speedlines():
    """2x2 grid of 512x384 (native 256x192): sleek thin 1px anime speedlines strictly around outer ~24% border!"""
    nw, nh = 256, 192
    sheet = Image.new("RGBA", (nw * 2, nh * 2), (0, 0, 0, 0))
    rng = random.Random(20261213)
    cx, cy = nw / 2.0, nh / 2.0

    for fi in range(4):
        cell = Image.new("RGBA", (nw, nh), (0, 0, 0, 0))
        px = cell.load()
        # 76 razor-thin radial needles framing ONLY the outer perimeter (center 74% stays crystal clear!)
        n_rays = 76
        for i in range(n_rays):
            ang = (2.0 * math.pi * i / n_rays) + fi * 0.028 + rng.uniform(-0.012, 0.012)
            ca, sa = math.cos(ang), math.sin(ang)
            # Elliptical clear zone matching 4:3 screen aspect so top/bottom & left/right borders feel balanced
            # Radius to screen border along this angle:
            r_edge_x = (nw * 0.52) / max(abs(ca), 1e-4)
            r_edge_y = (nh * 0.52) / max(abs(sa), 1e-4)
            r_edge = min(r_edge_x, r_edge_y) + 6.0
            # Inner start strictly in outer 18%..30% ring
            frac_in = rng.uniform(0.70, 0.85)
            r_in = r_edge * frac_in
            is_accent = ((i + fi) % 4 == 0)
            col_tip = (195, 225, 255, 255) if not is_accent else (150, 175, 240, 255)
            col_core = (242, 248, 255, 255) if not is_accent else (210, 228, 255, 255)
            steps = max(4, int((r_edge - r_in) * 1.4))
            for s in range(steps):
                u = s / float(max(steps - 1, 1))
                r = r_in + (r_edge - r_in) * u
                x = int(round(cx + ca * r))
                y = int(round(cy + sa * r))
                if 0 <= x < nw and 0 <= y < nh:
                    px[x, y] = col_tip if u < 0.35 else col_core
                    # Only widen to 2px at the very outermost 20% of the screen edge for sleek taper
                    if u > 0.78 and (i % 2 == 0):
                        nx = int(round(cx + ca * r - sa))
                        ny = int(round(cy + sa * r + ca))
                        if 0 <= nx < nw and 0 <= ny < nh:
                            px[nx, ny] = col_tip
        gx, gy = (fi % 2) * nw, (fi // 2) * nh
        sheet.paste(cell, (gx, gy))
    full = exact2x(sheet)
    verify_and_triple_sync(full, "Animations/pf_vfx_sakuga_speedlines.png")
    return full


def build_slashes():
    """4x2 grid of 128x128 (native 64x64): crisp cel-shaded sweeping anime crescent slashes + X-impact burst."""
    cw, ch = 64, 64
    sheet = Image.new("RGBA", (cw * 4, ch * 2), (0, 0, 0, 0))
    # Row 0: Ice-Cyan / Shadow-Violet (Weavile)
    pal_ice = [
        (255, 255, 255, 255),  # white-hot core
        (168, 244, 255, 255),  # electric ice cyan
        (82, 148, 255, 255),   # vivid azure-violet
        (36, 38, 118, 255),    # crisp dark ink edge
    ]
    # Row 1: Crimson / Gold-Rose (Zoroark / Overclock / Kestrel)
    pal_red = [
        (255, 252, 236, 255),  # white-gold core
        (255, 168, 120, 255),  # bright ember-rose
        (232, 46, 86, 255),    # deep crimson-magenta
        (84, 14, 42, 255),     # crisp dark ink edge
    ]

    for row, pal in enumerate([pal_ice, pal_red]):
        for col_idx in range(4):
            cell = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
            px = cell.load()
            if col_idx < 3:
                # Offset arc center so the sweeping crescent slashes BOLDLY across the center of the 64x64 cell!
                # Sweeps diagonally from top-left to bottom-right
                cx_a = 18.0 + col_idx * 2.0
                cy_a = 46.0 - col_idx * 2.0
                rad = 26.0 + col_idx * 3.5
                ang_start = -1.65 + col_idx * 0.25
                ang_end = 0.22 + col_idx * 0.12
                peak_w = [5.2, 7.2, 4.0][col_idx]

                for y in range(ch):
                    for x in range(cw):
                        dx, dy = x - cx_a, y - cy_a
                        r = math.hypot(dx, dy)
                        a = math.atan2(dy, dx)
                        if ang_start <= a <= ang_end:
                            u = (a - ang_start) / max(0.001, (ang_end - ang_start))
                            # Asymmetric blade profile: sharper leading tip, sleek tapered tail
                            blade_t = (math.sin(u * math.pi) ** 0.75) * peak_w
                            # Inner crescent curve shifted slightly for authentic katana smear
                            d = r - rad
                            if -blade_t * 0.85 <= d <= blade_t * 0.55:
                                # Distance from bright leading edge (d ~ +0.18 * blade_t)
                                core_d = abs(d - blade_t * 0.15)
                                if core_d <= blade_t * 0.22:
                                    px[x, y] = pal[0]
                                elif core_d <= blade_t * 0.48:
                                    px[x, y] = pal[1]
                                elif -blade_t * 0.72 <= d <= blade_t * 0.46:
                                    px[x, y] = pal[2]
                                else:
                                    px[x, y] = pal[3]

                # Add a sleek parallel secondary claw-echo streak on frames 1 & 2
                if col_idx in (1, 2):
                    rad2 = rad - 7.5
                    for y in range(ch):
                        for x in range(cw):
                            if px[x, y][3] > 0:
                                continue
                            dx, dy = x - cx_a, y - cy_a
                            r = math.hypot(dx, dy)
                            a = math.atan2(dy, dx)
                            if (ang_start + 0.18) <= a <= (ang_end - 0.12):
                                u = (a - (ang_start + 0.18)) / max(0.001, (ang_end - ang_start - 0.30))
                                w2 = math.sin(u * math.pi) * (2.4 if col_idx == 1 else 1.6)
                                if abs(r - rad2) <= w2:
                                    px[x, y] = pal[0] if abs(r - rad2) <= w2 * 0.4 else pal[1]

                # Add crisp 4-pixel diamond sparks trailing off frame 2
                if col_idx == 2:
                    for sx, sy, sc in [(14, 16, pal[0]), (48, 42, pal[0]), (38, 18, pal[1]), (24, 28, pal[1]), (52, 28, pal[0])]:
                        px[sx, sy] = sc
                        for ox, oy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                            if 0 <= sx + ox < cw and 0 <= sy + oy < ch and px[sx + ox, sy + oy][3] == 0:
                                px[sx + ox, sy + oy] = pal[2]
            else:
                # Frame 3: Crisp anime X-cross slash star with sleek razor needles
                cx, cy = 31.5, 31.5
                for y in range(ch):
                    for x in range(cw):
                        dx, dy = x - cx, y - cy
                        r = math.hypot(dx, dy)
                        # Diagonal X needles
                        d1 = abs(dx - dy) * 0.7071
                        d2 = abs(dx + dy) * 0.7071
                        # Subtle horizontal glint needle
                        d3 = abs(dy)
                        t_diag = max(0.0, 3.8 * (1.0 - r / 30.0))
                        t_horz = max(0.0, 2.0 * (1.0 - r / 26.0))
                        in_d = min(d1, d2) <= t_diag and r <= 30.0
                        in_h = d3 <= t_horz and r <= 24.0
                        in_c = r <= 5.5
                        if in_d or in_h or in_c:
                            m = min(d1, d2)
                            if r <= 3.5 or (in_d and m <= t_diag * 0.35) or (in_h and d3 <= 0.7):
                                px[x, y] = pal[0]
                            elif r <= 5.0 or (in_d and m <= t_diag * 0.68):
                                px[x, y] = pal[1]
                            elif (in_d and m <= t_diag * 0.88) or in_h:
                                px[x, y] = pal[2]
                            else:
                                px[x, y] = pal[3]
            sheet.paste(cell, (col_idx * cw, row * ch))

    full = exact2x(sheet)
    verify_and_triple_sync(full, "Animations/pf_vfx_sakuga_slash.png")
    return full


def build_crater():
    """2x1 grid of 128x128 (native 64x64): sculpted RPG Maker top-down stone floor impact craters + rubble."""
    cw, ch = 64, 64
    sheet = Image.new("RGBA", (cw * 2, ch), (0, 0, 0, 0))
    # Sculpted stone shading matching Underveil / Reflection Vault dark-slate masonry
    c_ink  = (14, 14, 24, 255)
    c_pit  = (24, 24, 38, 255)
    c_shd  = (42, 42, 62, 255)
    c_mid  = (68, 70, 96, 255)
    c_hi   = (114, 118, 150, 255)
    c_rim  = (156, 160, 192, 255)
    c_glow = (242, 118, 78, 255)
    c_hot  = (255, 220, 148, 255)

    for variant in range(2):
        cell = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        px = cell.load()
        cx, cy = 32.0, 34.0
        rng = random.Random(2026 + variant * 31)
        # Subtle isometric impact bowl (top-down RPG lighting: north inner wall dark, south inner bevel lit!)
        pit_r = 12.5 if variant == 0 else 15.0
        for y in range(ch):
            for x in range(cw):
                dx = x - cx
                dy = (y - cy) / 0.56
                r = math.hypot(dx, dy)
                ang = math.atan2(dy, dx)
                jag = 1.6 * math.sin(ang * 5 + variant * 1.2) + 1.1 * math.cos(ang * 9 - variant)
                rr = r + jag
                if rr < pit_r * 0.58:
                    px[x, y] = c_ink
                elif rr < pit_r * 0.85:
                    # Inner bowl shading: north side deeper shadow, south side catches top light
                    px[x, y] = c_pit if dy < 1.5 else c_shd
                elif rr < pit_r:
                    # Broken rim bevel: south lip bright highlight, north lip mid-dark
                    px[x, y] = c_hi if dy > 2.5 else (c_shd if dy < -2.0 else c_mid)
                elif rr < pit_r + 1.6:
                    px[x, y] = c_ink if dy < 0 else c_rim

        # 11 clean hairline fracture cracks radiating across the stone floor (1px ink + 1px highlight)
        n_cracks = 9 if variant == 0 else 12
        for i in range(n_cracks):
            ang = (2.0 * math.pi * i / n_cracks) + rng.uniform(-0.16, 0.16)
            length = rng.uniform(19.0, 27.5 if variant == 1 else 24.5)
            x = cx + math.cos(ang) * (pit_r * 0.72)
            y = cy + math.sin(ang) * (pit_r * 0.72 * 0.56)
            steps = int(length - pit_r * 0.65)
            for st in range(steps):
                x += math.cos(ang) + rng.uniform(-0.28, 0.28)
                y += math.sin(ang) * 0.56 + rng.uniform(-0.18, 0.18)
                ix, iy = int(round(x)), int(round(y))
                if 2 <= ix < cw - 2 and 2 <= iy < ch - 2:
                    if variant == 1 and st < 5 and (i % 2 == 0):
                        px[ix, iy] = c_hot if st < 2 else c_glow
                    else:
                        px[ix, iy] = c_ink
                    if st < steps - 3 and px[ix, iy + 1][3] == 0:
                        px[ix, iy + 1] = c_hi if st < 6 else c_mid

        # Small crisp dislodged stone rubble chips around the rim
        rubble_pts = [
            (cx - 17, cy + 5), (cx + 18, cy + 3), (cx - 12, cy - 10),
            (cx + 13, cy - 9), (cx - 4, cy + 12), (cx + 9, cy + 11),
        ]
        if variant == 1:
            rubble_pts += [(cx - 21, cy - 2), (cx + 22, cy - 4)]
        for rx, ry in rubble_pts:
            ix, iy = int(round(rx)), int(round(ry))
            if 2 <= ix < cw - 3 and 2 <= iy < ch - 3:
                px[ix, iy] = c_hi
                px[ix + 1, iy] = c_mid
                px[ix, iy + 1] = c_shd
                px[ix + 1, iy + 1] = c_ink

        sheet.paste(cell, (variant * cw, 0))

    full = exact2x(sheet)
    verify_and_triple_sync(full, "Animations/pf_vfx_sakuga_crater.png")
    return full


def build_aura():
    """4x2 grid of 128x128 (native 64x64): sleek hollow-core rising energy wisps & ground pressure ring!
    NEVER obscures the actor in the center with a solid triangular blob!"""
    cw, ch = 64, 64
    sheet = Image.new("RGBA", (cw * 4, ch * 2), (0, 0, 0, 0))
    pals = [
        # Row 0: Cool Ice-Cyan / Shadow-Violet (Weavile / Nyx / Kestrel charge)
        [(245, 252, 255, 255), (146, 224, 255, 255), (118, 92, 245, 255), (48, 28, 128, 255)],
        # Row 1: Blazing Sovereign Gold / Crimson (Golurk Overclock / Kestrel Unbound)
        [(255, 252, 228, 255), (255, 204, 92, 255), (232, 62, 86, 255), (110, 20, 44, 255)],
    ]

    for r_idx, pal in enumerate(pals):
        for f_idx in range(4):
            cell = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
            px = cell.load()
            phase = f_idx * (math.pi * 0.5)

            # 1) Ground elliptical pressure ring around the actor's feet (y ~ 53)
            cx, gy = 31.5, 53.5
            rx = 18.0 + 1.5 * math.sin(phase)
            ry = 6.2 + 0.5 * math.sin(phase)
            for y in range(44, 63):
                for x in range(8, 56):
                    nx = (x - cx) / rx
                    ny = (y - gy) / ry
                    rr = math.hypot(nx, ny)
                    # Crisp 1.5px thin elliptical energy ring
                    if 0.84 <= rr <= 1.06:
                        if 0.92 <= rr <= 0.99:
                            px[x, y] = pal[0]
                        elif 0.88 <= rr <= 1.03:
                            px[x, y] = pal[1]
                        else:
                            px[x, y] = pal[2]

            # 2) Slender curling energy wisps rising strictly along the LEFT and RIGHT flanks (hollow center!)
            wisp_specs = [
                (-14.5, 52.0, 34.0, 0.0, 1.0),
                ( 14.5, 52.0, 34.0, 1.6, -1.0),
                (-19.5, 50.0, 24.0, 2.8, 1.0),
                ( 19.5, 50.0, 24.0, 4.2, -1.0),
                (-10.0, 48.0, 28.0, 3.6, 1.0),
                ( 10.0, 48.0, 28.0, 5.1, -1.0),
            ]
            for bx, by, h_wisp, ph_off, side in wisp_specs:
                # Cycle each wisp vertically across frames
                t_shift = ((f_idx * 0.25 + ph_off / (2 * math.pi)) % 1.0)
                steps = int(h_wisp * 1.4)
                for s in range(steps):
                    u = s / float(max(steps - 1, 1))
                    # Wisp fades/tapers at bottom and top
                    y = by - u * h_wisp - t_shift * 5.0
                    # Gentle inward-then-outward S-curve around actor silhouette
                    sway = math.sin(u * 4.8 - phase + ph_off) * 2.4 + side * (u * 2.5)
                    x = 31.5 + bx + sway
                    thick = math.sin(u * math.pi) * 2.1
                    if thick < 0.35:
                        continue
                    ix, iy = int(round(x)), int(round(y))
                    r_int = int(math.ceil(thick))
                    for ox in range(-r_int, r_int + 1):
                        if abs(ox) <= thick:
                            xx, yy = ix + ox, iy
                            if 2 <= xx < cw - 2 and 4 <= yy < ch - 2:
                                if abs(ox) <= thick * 0.35 and u < 0.72:
                                    px[xx, yy] = pal[0]
                                elif abs(ox) <= thick * 0.72:
                                    px[xx, yy] = pal[1]
                                else:
                                    px[xx, yy] = pal[2]

            # 3) Floating crisp rising energy motes (1-2px pixels)
            motes = [
                (14, 16, 0), (49, 20, 1), (11, 30, 2), (52, 34, 3),
                (18, 10, 2), (45, 13, 0), (22, 22, 3), (42, 24, 1),
            ]
            for mx, my, mp in motes:
                yy = my - ((f_idx + mp) % 4) * 3
                if 3 <= yy < ch - 6:
                    px[mx, yy] = pal[0]
                    if yy + 1 < ch - 4:
                        px[mx, yy + 1] = pal[1]

            sheet.paste(cell, (f_idx * cw, r_idx * ch))

    full = exact2x(sheet)
    verify_and_triple_sync(full, "Animations/pf_vfx_sakuga_aura.png")
    return full


def build_k5_orbs():
    """4x1 grid of 64x64 (native 32x32): crisp pixel Mega-Resonance Poke Ball energy orbs."""
    cw, ch = 32, 32
    sheet = Image.new("RGBA", (cw * 4, ch), (0, 0, 0, 0))
    palettes = [
        # (core white, upper shell hi, upper shell mid, outline/band)
        ((255, 255, 255, 255), (218, 186, 255, 255), (146, 78, 244, 255), (42, 18, 92, 255)),
        ((255, 255, 248, 255), (255, 226, 152, 255), (236, 146, 56, 255), (88, 34, 16, 255)),
        ((255, 255, 255, 255), (255, 246, 194, 255), (255, 198, 72, 255), (108, 48, 18, 255)),
        ((255, 255, 255, 255), (192, 232, 255, 255), (120, 140, 255, 255), (36, 26, 102, 255)),
    ]
    for fi, (c0, c1, c2, c3) in enumerate(palettes):
        cell = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        px = cell.load()
        cx, cy = 15.5, 15.5
        rad = 5.6 + (0.4 if fi in (1, 2) else 0.0)
        for y in range(ch):
            for x in range(cw):
                dx, dy = x - cx, y - cy
                r = math.hypot(dx, dy)
                if r <= rad:
                    if abs(dy) < 0.85 and r > 2.0:
                        px[x, y] = c3
                    elif r <= 1.65:
                        px[x, y] = c0
                    elif r <= 2.55:
                        px[x, y] = c3
                    elif dy < 0:
                        # Top shell with crisp specular glint upper-left
                        if math.hypot(dx + 1.8, dy + 2.2) <= 1.5:
                            px[x, y] = c0
                        else:
                            px[x, y] = c1 if r < rad - 1.2 else c2
                    else:
                        px[x, y] = c0 if r < rad - 1.5 else c1
                elif r <= rad + 1.0:
                    px[x, y] = c3
        # Sleek 1px diamond star twinkle on cardinal tips
        tip_len = 3 if fi % 2 == 0 else 4
        for k in range(1, tip_len + 1):
            col = c0 if k <= 1 else c1
            d_off = int(rad + 1) + k
            for rx, ry in [(15 + d_off, 15), (15 - d_off, 15), (15, 15 + d_off), (15, 15 - d_off)]:
                if 0 <= rx < cw and 0 <= ry < ch:
                    px[rx, ry] = col
        sheet.paste(cell, (fi * cw, 0))
    full = exact2x(sheet)
    verify_and_triple_sync(full, "Animations/pf_vfx_k5_orbs.png")
    return full


def build_kestrel_unbound_sheet():
    """4x2 grid of 64x64 (native 32x32) built 100% from authentic Gen-5 B2W2 KESTREL.png & pose_KESTREL.png!
    ZERO crude stick-arms — every frame preserves exact Gen-5 B2W2 head, hair, coat & body silhouette."""
    k_img = Image.open(os.path.join(ENGINE_GFX, "Characters/KESTREL.png")).convert("RGBA")
    p_img = Image.open(os.path.join(ENGINE_GFX, "Characters/pose_KESTREL.png")).convert("RGBA")

    # Both KESTREL.png and pose_KESTREL.png are exact2x (16x24 native doubled to 32x48)
    idle_nat = k_img.crop((0, 0, 32, 48)).resize((16, 24), Image.NEAREST)
    pose0_nat = p_img.crop((0, 0, 32, 48)).resize((16, 24), Image.NEAREST)    # Arms crossed stoic
    pose1_nat = p_img.crop((32, 0, 64, 48)).resize((16, 24), Image.NEAREST)   # Right arm raised gesturing!
    pose2_nat = p_img.crop((64, 0, 96, 48)).resize((16, 24), Image.NEAREST)   # Head bowed, hair shadowing eyes, arms braced wide!
    pose3_nat = p_img.crop((96, 0, 128, 48)).resize((16, 24), Image.NEAREST)  # Right hand raised near brow/chest!

    OUT1 = (1, 1, 9, 255)
    SCARF_M = (209, 54, 68, 255)
    SCARF_D = (150, 26, 43, 255)
    IRON_D = (74, 78, 96, 255)
    IRON_L = (146, 154, 178, 255)
    VIO_M  = (176, 92, 255, 255)
    VIO_H  = (244, 222, 255, 255)
    GOLD_M = (255, 198, 76, 255)
    GOLD_H = (255, 248, 214, 255)
    SKIN   = (219, 175, 149, 255)

    cw, ch = 32, 32
    sheet = Image.new("RGBA", (cw * 4, ch * 2), (0, 0, 0, 0))

    def place_base(src_16x24, dy=0):
        c = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        c.paste(src_16x24, (8, 7 + dy))
        return c

    def add_scarf_flutter(img, strength=1):
        px = img.load()
        if strength == 1:
            pts = [
                (22, 17, SCARF_M), (23, 17, SCARF_M), (24, 16, SCARF_D),
                (22, 18, SCARF_D), (23, 18, SCARF_D),
                (23, 16, OUT1), (25, 16, OUT1), (24, 17, OUT1),
            ]
        else:
            pts = [
                (22, 17, SCARF_M), (23, 17, SCARF_M), (24, 16, SCARF_M), (25, 16, SCARF_D), (26, 15, SCARF_D),
                (22, 18, SCARF_D), (23, 18, SCARF_D), (24, 17, SCARF_D), (25, 17, OUT1),
                (23, 16, OUT1), (24, 15, OUT1), (26, 14, OUT1), (27, 15, OUT1),
                # Subtle left-side scarf flutter too
                (8, 17, SCARF_M), (7, 16, SCARF_D), (6, 16, OUT1), (7, 17, OUT1),
            ]
        for xx, yy, col in pts:
            if 0 <= xx < cw and 0 <= yy < ch and px[xx, yy][3] == 0:
                px[xx, yy] = col

    # Frame 0: Exact KESTREL.png down-idle (100% seamless handoff from live map event!)
    f0 = place_base(idle_nat, dy=0)

    # Frame 1: Arms crossed stoic focus (pose_KESTREL cell 0)
    f1 = place_base(pose0_nat, dy=0)

    # Frame 2: Right hand raised to chest/brow, gauntlet crackling with violet resonance (pose_KESTREL cell 3)
    f2 = place_base(pose3_nat, dy=0)
    p2 = f2.load()
    # Subtle metallic-violet spark glints beside existing raised right hand (viewer-left x=7..9, y=15..18)
    for sx, sy, col in [(7, 16, VIO_H), (6, 17, VIO_M), (8, 14, VIO_M)]:
        if p2[sx, sy][3] == 0:
            p2[sx, sy] = col

    # Frame 3: Commanding raised right arm (pose_KESTREL cell 1) + gauntlet surge!
    f3 = place_base(pose1_nat, dy=0)
    p3 = f3.load()
    # Accentuate Kestrel's real raised right hand (viewer-left x=8..10, y=18..20) with iron gauntlet + violet core
    for xx, yy in [(8, 18), (9, 18), (8, 19), (9, 19)]:
        if p3[xx, yy][3] > 0:
            p3[xx, yy] = VIO_H if (xx == 8 and yy == 18) else IRON_L
    for sx, sy, col in [(7, 17, VIO_H), (6, 18, VIO_M), (8, 16, GOLD_H), (7, 20, VIO_M)]:
        if p3[sx, sy][3] == 0:
            p3[sx, sy] = col
    add_scarf_flutter(f3, strength=1)

    # Frame 4: Peak Overload! Head bowed, eyes shadowed, arms braced wide (pose_KESTREL cell 2) + surging cracks + scarf!
    f4 = place_base(pose2_nat, dy=0)
    p4 = f4.load()
    # Right gauntlet forearm (viewer-left x=8..10, y=22..24) crackling violet-gold!
    for xx, yy, col in [(8, 22, IRON_L), (9, 22, VIO_H), (8, 23, GOLD_H), (9, 23, VIO_M)]:
        if p4[xx, yy][3] > 0:
            p4[xx, yy] = col
    for sx, sy, col in [(6, 21, VIO_H), (5, 23, GOLD_H), (7, 25, VIO_M), (10, 14, VIO_H), (24, 21, VIO_M)]:
        if p4[sx, sy][3] == 0:
            p4[sx, sy] = col
    add_scarf_flutter(f4, strength=2)

    # Frame 5: Gauntlet Shatter! Same braced pose_KESTREL cell 2 dropped 1px on impact + iron/gold shards bursting!
    f5 = place_base(pose2_nat, dy=1)
    p5 = f5.load()
    for sx, sy, col in [
        (5, 20, IRON_L), (4, 23, GOLD_H), (6, 26, IRON_D), (7, 19, GOLD_H),
        (5, 25, VIO_H), (25, 20, GOLD_M), (26, 23, GOLD_H),
    ]:
        if p5[sx, sy][3] == 0:
            p5[sx, sy] = col
    add_scarf_flutter(f5, strength=2)

    # Frame 6: Bare hand unbound — warm golden glow around bare right hand (pose_KESTREL cell 2 settled)
    f6 = place_base(pose2_nat, dy=0)
    p6 = f6.load()
    for xx, yy in [(8, 23), (9, 23)]:
        if p6[xx, yy][3] > 0:
            p6[xx, yy] = SKIN
    for sx, sy, col in [(7, 23, GOLD_H), (6, 24, GOLD_M), (7, 25, GOLD_M), (8, 25, GOLD_H)]:
        if p6[sx, sy][3] == 0:
            p6[sx, sy] = col
    add_scarf_flutter(f6, strength=1)

    # Frame 7: Unbound Blade Stance! Commanding pose_KESTREL cell 1 with wind-swept red scarf + golden bare hand!
    f7 = place_base(pose1_nat, dy=0)
    p7 = f7.load()
    for sx, sy, col in [(7, 17, GOLD_H), (6, 18, GOLD_M), (8, 16, GOLD_H), (7, 19, GOLD_M)]:
        if p7[sx, sy][3] == 0:
            p7[sx, sy] = col
    add_scarf_flutter(f7, strength=2)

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

    # Build dark-background QA proof contact sheet for visual verification
    proof = Image.new("RGBA", (1120, 680), (18, 20, 30, 255))
    d = ImageDraw.Draw(proof)
    # Top left: Kestrel Unbound 8 frames at 2x (512x256)
    kes2 = s_kes.resize((512, 256), Image.NEAREST)
    proof.paste(kes2, (16, 26), kes2)
    d.text((16, 8), "act_k5_kestrel_unbound.png v2 (from KESTREL.png & pose_KESTREL.png)", fill=(255, 240, 190))

    # Top right: Orbs + Craters
    orb2 = s_orb.resize((440, 110), Image.NEAREST)
    proof.paste(orb2, (560, 26), orb2)
    d.text((560, 8), "pf_vfx_k5_orbs.png v2", fill=(255, 240, 190))
    proof.paste(s_crt, (560, 162), s_crt)
    d.text((560, 144), "pf_vfx_sakuga_crater.png v2 (top-lit stone + rubble)", fill=(255, 240, 190))

    # Bottom left: Slashes
    sls2 = s_sls.resize((460, 230), Image.NEAREST)
    proof.paste(sls2, (16, 320), sls2)
    d.text((16, 302), "pf_vfx_sakuga_slash.png v2 (full-cell sweeping crescents + X-star)", fill=(255, 240, 190))

    # Bottom middle: Hollow-core Aura
    aur2 = s_aur.resize((340, 170), Image.NEAREST)
    proof.paste(aur2, (496, 320), aur2)
    d.text((496, 302), "pf_vfx_sakuga_aura.png v2 (hollow-core wisps + ring)", fill=(255, 240, 190))

    # Bottom right: Speedlines cell 0 (showing clean center!)
    spd0 = s_spd.crop((0, 0, 512, 384)).resize((240, 180), Image.NEAREST)
    # Draw subtle dark border box around speedlines preview
    d.rectangle([854, 318, 1098, 502], fill=(28, 32, 48, 255), outline=(90, 100, 130, 255))
    proof.paste(spd0, (856, 320), spd0)
    d.text((854, 302), "speedlines v2 f0 (outer 24% only)", fill=(255, 240, 190))

    qa_path = os.path.join(QA_DIR, "sakuga_v2_art_proof.png")
    proof.convert("RGB").save(qa_path)
    print(f"QA PROOF: {qa_path}")


if __name__ == "__main__":
    main()
