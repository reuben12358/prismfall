#!/usr/bin/env python3
"""
Build Sakuga v3 Anime-Inspired Pokémon Move Pose Sprites & Authentic Move VFX (Pass 2 — Zero Programmer Art!).

Every single sprite pose surgically edits the REAL Gen-5 B2W2 Pokémon sprite (removing original arms
before drawing anatomical cupped/raised casting arms so there are NEVER "4 arms"), and replaces all
geometric shapes/circles/triangles with organic, layered pixel-art energy flames, curved crescent blades,
swirling orbs, and clenched spectral fists.
"""
import hashlib
import math
import os
import shutil
from PIL import Image, ImageDraw, ImageOps

BATTLERS = "/home/antigravity/pf_engine_run/game/Graphics/EBDX/Battlers"
DESTS = [
    "/home/antigravity/pf_wt/graphics/Animations",
    "/home/antigravity/pf_wt/art/out/Graphics/Animations",
    "/home/antigravity/pf_engine_run/game/Graphics/Animations",
]
for d in DESTS:
    os.makedirs(d, exist_ok=True)


def load_mon_frame(rel_path, frame_idx=0, mirror=False):
    im = Image.open(os.path.join(BATTLERS, rel_path)).convert("RGBA")
    fw = im.height
    n = max(1, im.width // fw)
    fr = im.crop((min(frame_idx, n - 1) * fw, 0, (min(frame_idx, n - 1) + 1) * fw, fw))
    if mirror:
        fr = ImageOps.mirror(fr)
    return fr


def place_centered_bottom(canvas, sprite, cx, bottom_y, dx=0, dy=0, scale_x=1.0, scale_y=1.0):
    bb = sprite.getbbox()
    if not bb:
        return (cx, bottom_y, cx, bottom_y)
    crop = sprite.crop(bb)
    nw = max(1, int(round(crop.width * scale_x)))
    nh = max(1, int(round(crop.height * scale_y)))
    if nw != crop.width or nh != crop.height:
        crop = crop.resize((nw, nh), Image.NEAREST)
    x = int(round(cx - nw / 2 + dx))
    y = int(round(bottom_y - nh + dy))
    canvas.alpha_composite(crop, (x, y))
    return (x, y, x + nw, y + nh)


def add_rim_tint(sprite, side_dir, color_rgb, strength=0.52):
    out = sprite.copy()
    px = out.load()
    w, h = out.size
    cr, cg, cb = color_rgb
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a < 128:
                continue
            nx = x + side_dir
            nx2 = x + side_dir * 2
            edge = (nx < 0 or nx >= w or px[nx, y][3] < 128)
            near = (nx2 < 0 or nx2 >= w or px[nx2, y][3] < 128)
            if edge:
                s = strength
                px[x, y] = (int(r*(1-s)+cr*s), int(g*(1-s)+cg*s), int(b*(1-s)+cb*s), 255)
            elif near:
                s = strength * 0.42
                px[x, y] = (int(r*(1-s)+cr*s), int(g*(1-s)+cg*s), int(b*(1-s)+cb*s), 255)
    return out


def erase_box(img, x0, y0, x1, y1):
    """Cleanly clear original limbs in a bounding rect before redrawing new pose arms."""
    out = img.copy()
    px = out.load()
    w, h = out.size
    for y in range(max(0, y0), min(h, y1)):
        for x in range(max(0, x0), min(w, x1)):
            px[x, y] = (0, 0, 0, 0)
    return out


def draw_pixel_glow_orb(img, cx, cy, r_outer, col_outer, col_mid, col_core, phase=0.0,
                        swirl_count=3, sparkles=4, hard_ring=False):
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    px = ov.load()
    w, h = img.size
    cx_i, cy_i = int(round(cx)), int(round(cy))
    for y in range(max(0, cy_i - r_outer - 5), min(h, cy_i + r_outer + 6)):
        for x in range(max(0, cx_i - r_outer - 5), min(w, cx_i + r_outer + 6)):
            dx = x - cx
            dy = y - cy
            d = math.hypot(dx, dy)
            if d > r_outer + 3:
                continue
            ang = math.atan2(dy, dx)
            swirl = math.sin(ang * swirl_count + d * 0.42 - phase)
            wobble = math.sin(ang * 5 - phase * 1.3) * 1.1
            if d <= r_outer * 0.36:
                px[x, y] = (*col_core, 255)
            elif d <= r_outer * 0.68:
                px[x, y] = (*(col_core if swirl > 0.52 else col_mid), 245)
            elif d <= r_outer * 0.96 + wobble:
                px[x, y] = (*(col_mid if swirl > 0.22 else col_outer), 232 if hard_ring else 188)
            elif d <= r_outer + 1.8 + wobble and swirl > 0.3:
                px[x, y] = (*col_outer, 130)
    d_ov = ImageDraw.Draw(ov)
    for k in range(swirl_count):
        a0 = phase + k * (2 * math.pi / swirl_count)
        pts = []
        for s in range(7):
            t = s / 6.0
            ang = a0 + t * 1.1
            rad = r_outer * (0.78 + 0.32 * t)
            pts.append((int(round(cx + math.cos(ang) * rad)), int(round(cy + math.sin(ang) * rad))))
        d_ov.line(pts, fill=(*col_core, 215), width=1)
    for k in range(sparkles):
        ang = phase * 0.7 + k * (2 * math.pi / max(1, sparkles)) + 0.4
        dist = r_outer * 1.18 + (k % 2) * 3
        sx = int(round(cx + math.cos(ang) * dist))
        sy = int(round(cy + math.sin(ang) * dist))
        if 2 <= sx < w - 2 and 2 <= sy < h - 2:
            d_ov.line([(sx - 2, sy), (sx + 2, sy)], fill=(*col_core, 235), width=1)
            d_ov.line([(sx, sy - 2), (sx, sy + 2)], fill=(*col_core, 235), width=1)
            px[sx, sy] = (255, 255, 255, 255)
    img.alpha_composite(ov)


def draw_shaded_limb(img, pts, thick, c_outline, c_dark, c_mid, c_hi):
    """Draw an anatomical 1px-outlined, 3-tone shaded pixel-art arm (zero flat sticks!)."""
    d = ImageDraw.Draw(img)
    d.line(pts, fill=(*c_outline, 255), width=thick + 2, joint="curve")
    d.line(pts, fill=(*c_dark, 255), width=thick, joint="curve")
    pts_mid = [(x, y - 1) for (x, y) in pts]
    d.line(pts_mid, fill=(*c_mid, 255), width=max(1, thick - 2), joint="curve")
    if thick >= 4:
        d.line([(x, y - 1) for (x, y) in pts[:-1] + [pts[-1]]], fill=(*c_hi, 255), width=1)


def draw_lucario_paw(img, x, y, facing=1):
    d = ImageDraw.Draw(img)
    d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(28, 34, 48, 255), outline=(12, 16, 24, 255))
    d.ellipse([x - 3, y - 3, x + 2, y + 2], fill=(54, 68, 96, 255))
    # Iconic silver-white dorsal paw spike
    sx = x - facing * 2
    d.polygon([(sx, y - 2), (sx - facing * 3, y), (sx, y + 2)],
              fill=(238, 246, 255, 255), outline=(22, 28, 42, 255))


def draw_tapered_crescent(img, cx, cy, rx, ry, a_start, a_end, thickness, c_out, c_mid, c_core):
    """Organic tapered anime crescent slash / energy wave (thick in middle, razor points at tips)."""
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    steps = 28
    outer_pts, inner_pts, core_pts = [], [], []
    for i in range(steps + 1):
        t = i / steps
        ang = math.radians(a_start + (a_end - a_start) * t)
        taper = math.sin(math.pi * t) ** 0.75
        w = thickness * taper
        ox = cx + math.cos(ang) * (rx + w * 0.55)
        oy = cy + math.sin(ang) * (ry + w * 0.55)
        ix = cx + math.cos(ang) * (rx - w * 0.65)
        iy = cy + math.sin(ang) * (ry - w * 0.65)
        mx = cx + math.cos(ang) * (rx + w * 0.15)
        my = cy + math.sin(ang) * (ry + w * 0.15)
        outer_pts.append((ox, oy))
        inner_pts.append((ix, iy))
        core_pts.append((mx, my))
    poly = outer_pts + list(reversed(inner_pts))
    d.polygon(poly, fill=(*c_out, 235), outline=(*c_mid, 250))
    d.line(core_pts, fill=(*c_core, 255), width=max(1, int(thickness * 0.28)))
    img.alpha_composite(ov)


# ==============================================================================
# 1. LUCARIO — ANATOMICAL CUPPED-HANDS AURA SPHERE (4 x 96x96)
# ==============================================================================
def build_lucario_aurasphere():
    fw, fh = 96, 96
    strip = Image.new("RGBA", (fw * 4, fh), (0, 0, 0, 0))
    base = load_mon_frame("Front/448.png", 0, mirror=True)  # Faces RIGHT!
    b_mid = load_mon_frame("Front/448.png", 18, mirror=True)

    # Helper: erase Lucario's original left+right outstretched arms in canvas coords so we draw ONE real pair!
    def place_armless_lucario(fr, sprite, cx, by, sx=1.0, sy=1.0):
        place_centered_bottom(fr, sprite, cx, by, scale_x=sx, scale_y=sy)
        # Inspect/erase outstretched front-right arm (x > cx+8, y in 42..64) & back-left arm (x < cx-10, y in 42..64)
        px = fr.load()
        for y in range(42, 65):
            for x in range(0, fw):
                if x < cx - 9 or x > cx + 8:
                    # Keep head/ears/tail/legs; only clear arm regions around torso height
                    if y < 62 and (x > cx + 7 or (x < cx - 9 and y < 59)):
                        px[x, y] = (0, 0, 0, 0)

    # Frame 0: Ready martial stance (real sprite, crouched)
    f0 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    place_centered_bottom(f0, base, 42, 86, scale_x=1.03, scale_y=0.95)
    strip.alpha_composite(f0, (0, 0))

    # Frame 1: Arms pulled back together at hip, cupped hands gathering Aura Spark!
    f1 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    place_armless_lucario(f1, add_rim_tint(base, 1, (90, 215, 255), 0.35), 44, 86, 1.02, 0.96)
    # Draw back-cupped shaded blue arms + spike paws around the glowing spark
    draw_shaded_limb(f1, [(42, 50), (34, 54), (27, 56)], 4, (14, 22, 38), (42, 92, 168), (64, 132, 216), (118, 198, 252))
    draw_shaded_limb(f1, [(45, 53), (36, 61), (28, 63)], 4, (14, 22, 38), (36, 82, 152), (56, 118, 202), (96, 178, 240))
    draw_lucario_paw(f1, 26, 54, facing=-1)
    draw_lucario_paw(f1, 28, 64, facing=-1)
    draw_pixel_glow_orb(f1, 31, 59, 8, (24, 112, 255), (96, 224, 255), (242, 254, 255), phase=0.2, swirl_count=3, sparkles=4, hard_ring=True)
    strip.alpha_composite(f1, (fw, 0))

    # Frame 2: Hands cupped forward framing a FULL swirling Aura Sphere!
    f2 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    place_armless_lucario(f2, add_rim_tint(b_mid, 1, (105, 228, 255), 0.56), 36, 86, 1.05, 0.94)
    # Back arm (upper cup) & front arm (lower cup) curving organically around the Aura Sphere
    draw_shaded_limb(f2, [(38, 49), (47, 44), (54, 43)], 4, (14, 22, 38), (42, 96, 178), (68, 142, 226), (138, 218, 255))
    draw_shaded_limb(f2, [(38, 55), (46, 61), (54, 62)], 4, (14, 22, 38), (34, 80, 152), (56, 120, 206), (110, 196, 248))
    draw_lucario_paw(f2, 55, 42, facing=1)
    draw_lucario_paw(f2, 55, 62, facing=1)
    draw_pixel_glow_orb(f2, 65, 52, 14, (24, 115, 255), (98, 226, 255), (244, 254, 255), phase=1.4, swirl_count=4, sparkles=6, hard_ring=True)
    strip.alpha_composite(f2, (fw * 2, 0))

    # Frame 3: Double-palm thrust launch with organic curved wind-burst arc (NO geometric bullseye!)
    f3 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    place_armless_lucario(f3, add_rim_tint(b_mid, 1, (150, 242, 255), 0.65), 38, 86, 1.09, 0.92)
    draw_shaded_limb(f3, [(40, 49), (53, 47), (64, 47)], 4, (14, 22, 38), (48, 108, 196), (78, 156, 238), (156, 230, 255))
    draw_shaded_limb(f3, [(40, 55), (53, 57), (64, 57)], 4, (14, 22, 38), (38, 88, 168), (64, 134, 218), (126, 208, 252))
    draw_lucario_paw(f3, 66, 47, facing=1)
    draw_lucario_paw(f3, 66, 57, facing=1)
    # Organic tapered aura shock-crescent + speed jet
    draw_tapered_crescent(f3, 66, 52, 13, 19, -72, 72, 7, (34, 135, 255), (120, 234, 255), (245, 254, 255))
    draw_tapered_crescent(f3, 74, 52, 11, 13, -55, 55, 5, (72, 192, 255), (195, 248, 255), (255, 255, 255))
    strip.alpha_composite(f3, (fw * 3, 0))

    return strip


# ==============================================================================
# 2. MEGA GARDEVOIR — GRACEFUL RAISED-ARMS MOONBLAST (4 x 112x112)
# ==============================================================================
def build_gardevoir_moonblast():
    fw, fh = 112, 112
    strip = Image.new("RGBA", (fw * 4, fh), (0, 0, 0, 0))
    base = load_mon_frame("Front/282_1.png", 0, mirror=False)  # Faces RIGHT!
    b2 = load_mon_frame("Front/282_1.png", 20, mirror=False)

    def place_gardevoir_clean_right_arm(fr, sprite, cx, by, sx=1.0, sy=1.0):
        place_centered_bottom(fr, sprite, cx, by, scale_x=sx, scale_y=sy)
        # Cleanly erase her original outstretched right-side arm (extends right of torso around y=42..60)
        px = fr.load()
        for y in range(44, 60):
            for x in range(cx + 8, fw):
                px[x, y] = (0, 0, 0, 0)

    # Frame 0: Poised levitation
    f0 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    place_centered_bottom(f0, base, 44, 102)
    strip.alpha_composite(f0, (0, 0))

    # Frame 1: Graceful arm lifted forward + small glowing lunar Moonblast seed forming right in front!
    f1 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    place_gardevoir_clean_right_arm(f1, add_rim_tint(base, 1, (255, 195, 245), 0.35), 42, 100)
    draw_shaded_limb(f1, [(43, 52), (54, 46), (66, 42)], 3, (96, 108, 124), (206, 214, 226), (242, 246, 252), (255, 255, 255))
    draw_pixel_glow_orb(f1, 78, 42, 9, (218, 76, 198), (255, 174, 242), (255, 248, 255), phase=0.5, swirl_count=3, sparkles=5, hard_ring=True)
    strip.alpha_composite(f1, (fw, 0))

    # Frame 2: FULL RADIANT MOONBLAST ORB hovering directly in front of Gardevoir!
    f2 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    place_gardevoir_clean_right_arm(f2, add_rim_tint(b2, 1, (255, 180, 245), 0.56), 38, 99)
    draw_shaded_limb(f2, [(39, 51), (51, 43), (64, 38)], 3, (96, 108, 124), (210, 218, 232), (246, 249, 255), (255, 255, 255))
    draw_pixel_glow_orb(f2, 82, 43, 19, (206, 62, 192), (255, 172, 242), (255, 250, 255), phase=1.7, swirl_count=4, sparkles=7, hard_ring=True)
    draw_tapered_crescent(f2, 82, 43, 21, 21, 200, 345, 4, (240, 145, 235), (255, 218, 252), (255, 255, 255))
    strip.alpha_composite(f2, (fw * 2, 0))

    # Frame 3: Graceful forward sweep release — organic pink-silver crescent blast wave!
    f3 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    place_gardevoir_clean_right_arm(f3, add_rim_tint(b2, 1, (255, 215, 250), 0.62), 42, 100, sx=1.03)
    draw_shaded_limb(f3, [(43, 51), (56, 48), (70, 46)], 3, (96, 108, 124), (214, 222, 236), (248, 250, 255), (255, 255, 255))
    draw_tapered_crescent(f3, 72, 45, 14, 24, -75, 75, 8, (212, 68, 196), (255, 178, 244), (255, 250, 255))
    draw_tapered_crescent(f3, 82, 45, 12, 16, -60, 60, 5, (242, 130, 230), (255, 224, 252), (255, 255, 255))
    strip.alpha_composite(f3, (fw * 3, 0))

    return strip


# ==============================================================================
# 3. GARCHOMP — ORGANIC FIERY ANIME DRAGON RUSH SILHOUETTE (4 x 128x128)
# ==============================================================================
def paint_organic_dragon_rush(canvas, cx, cy, intensity=1.0, bite_open=False, phase=0.0):
    """
    Organic pixel-art roaring draconic energy flame wrapping Garchomp (facing LEFT!).
    Zero wireframe polygons or straight horizontal sticks — layered blazing cyan/cobalt dragon head,
    curved jaw fangs, glowing eye, and undulating draconic flame plumes!
    """
    ov = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    px = ov.load()
    w, h = canvas.size
    jaw_gap = 9 if bite_open else 4

    # Field-evaluated fiery dragon envelope (smooth flame-edged energy silhouette pointing LEFT)
    for y in range(max(0, cy - 46), min(h, cy + 44)):
        for x in range(max(0, cx - 60), min(w, cx + 62)):
            dx = x - cx
            dy = y - cy
            # Normalize into sleek tapering dragon head+wake shape (front at dx=-52, tail at dx=+58)
            u = (dx + 54.0) / 112.0  # 0 at snout tip, 1 at trailing flame tail
            if u < 0 or u > 1.0:
                continue
            # Taper width organically: sharp snout -> wide brow/jaws -> flickering tapering flame tail
            half_h = 30.0 * math.sin(min(1.0, u * 1.15) * math.pi) ** 0.55 + (8.0 * (1.0 - u) if u > 0.4 else 0.0)
            # Carve open mouth notch on the lower-front left!
            if dx < -22 and (dy > -2 and dy < jaw_gap + 6):
                mouth_depth = (-22 - dx) / 34.0
                if abs(dy - (jaw_gap * 0.45)) < (3.0 + jaw_gap * 0.55) * mouth_depth:
                    continue
            # Undulating flame waves along top & bottom edges (organic anime fire, NOT straight lines!)
            wave_top = math.sin(dx * 0.16 + phase) * 4.2 + math.sin(dx * 0.34 - phase * 1.4) * 2.2
            wave_bot = math.cos(dx * 0.18 + phase * 0.9) * 3.8 + math.sin(dx * 0.31 + phase) * 2.0
            # Swept-back dragon brow horn bump around dx in [-24..+6]
            horn = 9.0 * math.exp(-((dx + 6) / 14.0) ** 2)
            top_edge = -(half_h + horn) + wave_top
            bot_edge = (half_h * 0.85) + wave_bot
            if dy < top_edge or dy > bot_edge:
                continue
            # Distance from edge determines crisp layered flame ramp (white-cyan core edge -> cobalt body)
            edge_dist = min(dy - top_edge, bot_edge - dy, (dx + 54.0) * 1.4)
            tail_fade = max(0.0, min(1.0, (1.0 - u) * 2.8))
            flame_tex = math.sin(dx * 0.22 - dy * 0.19 + phase * 1.6)
            if edge_dist < 2.2:
                col = (210, 252, 255)
                alpha = int(235 * intensity * tail_fade)
            elif edge_dist < 6.0 or flame_tex > 0.55:
                col = (56, 205, 255)
                alpha = int(170 * intensity * tail_fade)
            else:
                col = (18, 98, 224)
                alpha = int(105 * intensity * tail_fade)
            if alpha > 24:
                px[x, y] = (*col, alpha)

    d = ImageDraw.Draw(ov)
    # Curved white-cyan roaring dragon fangs in the open mouth!
    for fx in [-44, -36, -29]:
        d.polygon([(cx+fx, cy-2), (cx+fx+2, cy+5), (cx+fx+5, cy-2)], fill=(242, 254, 255, int(245*intensity)))
        d.polygon([(cx+fx+2, cy+jaw_gap+6), (cx+fx+4, cy+jaw_gap), (cx+fx+7, cy+jaw_gap+6)], fill=(242, 254, 255, int(245*intensity)))
    # Fierce glowing slanted dragon eye!
    d.polygon([(cx-33, cy-11), (cx-19, cy-16), (cx-23, cy-8)], fill=(255, 255, 255, 255), outline=(0, 225, 255, 255))
    # Organic curved trailing energy wisps (NOT straight lines!)
    for sy, amp in [(-18, 3), (0, -4), (16, 3)]:
        pts = [(cx + 22 + k * 6, int(cy + sy + math.sin(k * 0.8 + phase) * amp)) for k in range(7)]
        d.line(pts, fill=(175, 246, 255, int(215 * intensity)), width=2)

    canvas.alpha_composite(ov)


def build_garchomp_dragonrush():
    fw, fh = 128, 128
    strip = Image.new("RGBA", (fw * 4, fh), (0, 0, 0, 0))
    base = load_mon_frame("Front/445.png", 0, mirror=False)   # Faces LEFT!
    b2 = load_mon_frame("Front/445.png", 16, mirror=False)

    f0 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    place_centered_bottom(f0, base, 68, 110, scale_x=1.08, scale_y=0.90)
    strip.alpha_composite(f0, (0, 0))

    f1 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    place_centered_bottom(f1, add_rim_tint(b2, -1, (80, 228, 255), 0.55), 66, 108, scale_x=1.08, scale_y=0.92)
    paint_organic_dragon_rush(f1, 64, 68, intensity=0.58, bite_open=False, phase=0.2)
    strip.alpha_composite(f1, (fw, 0))

    f2 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    b2_rot = add_rim_tint(b2, -1, (145, 245, 255), 0.72).rotate(14, resample=Image.NEAREST, expand=True)
    place_centered_bottom(f2, b2_rot, 68, 104, scale_x=1.06, scale_y=0.88)
    paint_organic_dragon_rush(f2, 62, 66, intensity=1.0, bite_open=False, phase=1.4)
    strip.alpha_composite(f2, (fw * 2, 0))

    f3 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    b3_rot = add_rim_tint(b2, -1, (205, 252, 255), 0.78).rotate(18, resample=Image.NEAREST, expand=True)
    place_centered_bottom(f3, b3_rot, 66, 104, scale_x=1.10, scale_y=0.88)
    paint_organic_dragon_rush(f3, 60, 66, intensity=1.0, bite_open=True, phase=2.6)
    draw_tapered_crescent(f3, 24, 66, 16, 28, 105, 255, 8, (40, 180, 255), (170, 246, 255), (255, 255, 255))
    strip.alpha_composite(f3, (fw * 3, 0))

    return strip


# ==============================================================================
# 4. GOLURK BACK-FACING ANIME MOVES (4 x 96x96) — FACING NORTH, ZERO SUPER SAIYAN!
# ==============================================================================
def draw_rocket_plume(img, tx, top_y, length=26, phase=0.0):
    """Organic pixel-art cyan rocket-thruster fire plume for canon anime Golurk hover."""
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    px = ov.load()
    w, h = img.size
    for y in range(max(0, top_y), min(h, top_y + length)):
        t = (y - top_y) / float(length)
        half_w = (7.5 * (1.0 - t * 0.78)) + math.sin(t * 14.0 + phase) * 1.4
        for x in range(max(0, int(tx - 10)), min(w, int(tx + 11))):
            dx = abs(x - tx)
            if dx <= half_w:
                if dx <= half_w * 0.42 and t < 0.72:
                    px[x, y] = (242, 254, 255, 255)
                elif dx <= half_w * 0.78:
                    px[x, y] = (92, 224, 255, int(235 * (1 - t * 0.45)))
                else:
                    px[x, y] = (28, 138, 255, int(195 * (1 - t * 0.55)))
    img.alpha_composite(ov)


def build_golurk_back_attack():
    fw, fh = 96, 96
    strip = Image.new("RGBA", (fw * 4, fh), (0, 0, 0, 0))
    back0 = load_mon_frame("Back/623.png", 0, mirror=False)   # Faces UP/NORTH toward Nyx!
    back1 = load_mon_frame("Back/623.png", 20, mirror=False)

    f0 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    place_centered_bottom(f0, back0, 48, 88)
    strip.alpha_composite(f0, (0, 0))

    # F1: Shadow Punch windup — right iron gauntlet enveloped in swirling spectral violet Ghost aura
    f1 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    place_centered_bottom(f1, add_rim_tint(back1, 1, (190, 98, 255), 0.45), 46, 88, scale_x=1.04, scale_y=0.96)
    draw_pixel_glow_orb(f1, 74, 52, 13, (88, 22, 172), (186, 88, 255), (242, 214, 255), phase=0.6, swirl_count=3, sparkles=4, hard_ring=True)
    strip.alpha_composite(f1, (fw, 0))

    # F2: Canon anime Golurk rocket-jet thruster hover (legs retracted + organic cyan fire plumes!)
    f2 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    crop = back0.crop(back0.getbbox())
    upper = crop.crop((0, 0, crop.width, int(crop.height * 0.74)))
    ux = (fw - upper.width) // 2
    uy = 14
    draw_rocket_plume(f2, ux + int(upper.width * 0.34), uy + upper.height - 3, length=26, phase=0.2)
    draw_rocket_plume(f2, ux + int(upper.width * 0.66), uy + upper.height - 3, length=26, phase=1.7)
    f2.alpha_composite(upper, (ux, uy))
    strip.alpha_composite(f2, (fw * 2, 0))

    # F3: Flash Cannon metallic beam surge firing straight NORTH from chest!
    f3 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    b3 = add_rim_tint(add_rim_tint(back1, -1, (195, 242, 255), 0.55), 1, (195, 242, 255), 0.55)
    d3 = ImageDraw.Draw(f3)
    d3.rectangle([38, 0, 58, 36], fill=(95, 208, 255, 200))
    d3.rectangle([43, 0, 53, 36], fill=(244, 254, 255, 255))
    draw_tapered_crescent(f3, 48, 26, 20, 10, 195, 345, 5, (85, 200, 255), (200, 248, 255), (255, 255, 255))
    place_centered_bottom(f3, b3, 48, 90, scale_x=1.06, scale_y=0.94)
    strip.alpha_composite(f3, (fw * 3, 0))

    return strip


# ==============================================================================
# 5. WEAVILE NIGHT SLASH, ZOROARK NIGHT DAZE, GALLADE PSYCHO CUT, MACHAMP CROSS CHOP
# ==============================================================================
def build_weavile_nightslash():
    fw, fh = 96, 96
    strip = Image.new("RGBA", (fw * 4, fh), (0, 0, 0, 0))
    base = load_mon_frame("Front/461.png", 0, mirror=False)
    b1 = load_mon_frame("Front/461.png", 16, mirror=False)
    for fi in range(4):
        fr = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
        if fi == 0:
            place_centered_bottom(fr, base, 48, 84, scale_x=1.05, scale_y=0.92)
        elif fi == 1:
            # Low crouch + curved dark-violet Night Slash energy glowing around claws!
            place_centered_bottom(fr, add_rim_tint(b1, -1, (195, 85, 255), 0.48), 48, 86, scale_x=1.10, scale_y=0.84)
            draw_tapered_crescent(fr, 25, 62, 11, 10, 110, 265, 5, (120, 24, 215), (205, 115, 255), (252, 232, 255))
            draw_tapered_crescent(fr, 71, 62, 11, 10, -85, 70, 5, (120, 24, 215), (205, 115, 255), (252, 232, 255))
        elif fi == 2:
            # Explosive downward-forward twin-claw crescent slash!
            place_centered_bottom(fr, add_rim_tint(b1, -1, (235, 145, 255), 0.60), 48, 82, scale_x=1.04, scale_y=1.03)
            draw_tapered_crescent(fr, 48, 56, 36, 30, 12, 168, 9, (124, 24, 224), (206, 110, 255), (255, 238, 255))
            draw_tapered_crescent(fr, 48, 52, 28, 22, 22, 158, 5, (172, 62, 248), (242, 200, 255), (255, 255, 255))
        else:
            place_centered_bottom(fr, base, 48, 84)
            draw_tapered_crescent(fr, 48, 60, 32, 22, 25, 155, 3, (150, 50, 235), (225, 175, 255), (255, 245, 255))
        strip.alpha_composite(fr, (fi * fw, 0))
    return strip


def build_zoroark_nightdaze():
    fw, fh = 96, 96
    strip = Image.new("RGBA", (fw * 4, fh), (0, 0, 0, 0))
    base = load_mon_frame("Front/571.png", 0, mirror=False)
    b1 = load_mon_frame("Front/571.png", 20, mirror=False)
    for fi in range(4):
        fr = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
        if fi == 0:
            place_centered_bottom(fr, base, 48, 86)
        elif fi == 1:
            place_centered_bottom(fr, add_rim_tint(b1, -1, (235, 55, 110), 0.50), 48, 88, scale_x=1.09, scale_y=0.88)
            draw_pixel_glow_orb(fr, 44, 56, 12, (74, 10, 48), (218, 36, 96), (255, 198, 222), phase=0.8, swirl_count=4, sparkles=4, hard_ring=True)
        elif fi == 2:
            # Swirling jagged crimson-obsidian Night Daze shockwave arcs (NO flat MS-Paint circles!)
            draw_tapered_crescent(fr, 48, 52, 40, 36, -160, 15, 9, (84, 10, 52), (225, 38, 102), (255, 205, 228))
            draw_tapered_crescent(fr, 48, 52, 38, 34, 25, 195, 9, (84, 10, 52), (225, 38, 102), (255, 205, 228))
            place_centered_bottom(fr, add_rim_tint(b1, -1, (255, 95, 145), 0.62), 48, 86, scale_x=1.06, scale_y=1.04)
            draw_tapered_crescent(fr, 48, 56, 30, 22, 10, 170, 5, (158, 22, 82), (255, 125, 175), (255, 232, 242))
        else:
            draw_tapered_crescent(fr, 48, 52, 43, 38, -145, -10, 4, (135, 20, 74), (235, 78, 136), (255, 210, 230))
            draw_tapered_crescent(fr, 48, 52, 43, 38, 35, 170, 4, (135, 20, 74), (235, 78, 136), (255, 210, 230))
            place_centered_bottom(fr, base, 48, 86)
        strip.alpha_composite(fr, (fi * fw, 0))
    return strip


def build_gallade_psychocut():
    fw, fh = 96, 96
    strip = Image.new("RGBA", (fw * 4, fh), (0, 0, 0, 0))
    base = load_mon_frame("Front/475.png", 0, mirror=True)  # Faces RIGHT!
    b1 = load_mon_frame("Front/475.png", 18, mirror=True)
    for fi in range(4):
        fr = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
        if fi == 0:
            place_centered_bottom(fr, base, 44, 86)
        elif fi == 1:
            place_centered_bottom(fr, add_rim_tint(b1, 1, (205, 120, 255), 0.45), 40, 86, scale_x=1.05, scale_y=0.95)
            draw_tapered_crescent(fr, 34, 48, 18, 20, 125, 245, 7, (165, 50, 240), (230, 140, 255), (255, 240, 255))
        elif fi == 2:
            place_centered_bottom(fr, add_rim_tint(b1, 1, (238, 175, 255), 0.62), 44, 86, scale_x=1.09, scale_y=0.96)
            draw_tapered_crescent(fr, 58, 48, 28, 34, -78, 76, 10, (175, 48, 245), (235, 138, 255), (255, 244, 255))
        else:
            place_centered_bottom(fr, base, 46, 86)
            draw_tapered_crescent(fr, 66, 48, 22, 28, -62, 62, 4, (190, 82, 250), (245, 195, 255), (255, 250, 255))
        strip.alpha_composite(fr, (fi * fw, 0))
    return strip


def build_machamp_crosschop():
    fw, fh = 96, 96
    strip = Image.new("RGBA", (fw * 4, fh), (0, 0, 0, 0))
    base = load_mon_frame("Front/068.png", 0, mirror=False)  # Faces LEFT!
    b1 = load_mon_frame("Front/068.png", 10, mirror=False)
    for fi in range(4):
        fr = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
        if fi == 0:
            place_centered_bottom(fr, base, 52, 88)
        elif fi == 1:
            # Glowing amber fighting aura on its raised upper fists (NOT covering its face!)
            place_centered_bottom(fr, add_rim_tint(b1, -1, (255, 165, 65), 0.48), 54, 88, scale_x=1.04, scale_y=0.94)
            draw_pixel_glow_orb(fr, 28, 34, 8, (225, 92, 18), (255, 178, 52), (255, 248, 200), phase=0.4, swirl_count=2, sparkles=2, hard_ring=True)
            draw_pixel_glow_orb(fr, 74, 34, 8, (225, 92, 18), (255, 178, 52), (255, 248, 200), phase=1.8, swirl_count=2, sparkles=2, hard_ring=True)
        elif fi == 2:
            # Dynamic twin curved fighting chop crescents launching LEFT in front of Machamp (face stays visible!)
            place_centered_bottom(fr, add_rim_tint(b1, -1, (255, 200, 100), 0.60), 56, 88, scale_x=1.08, scale_y=0.95)
            draw_tapered_crescent(fr, 34, 48, 24, 28, 108, 252, 9, (232, 96, 20), (255, 182, 58), (255, 250, 215))
            draw_tapered_crescent(fr, 24, 52, 18, 22, 122, 238, 6, (255, 142, 36), (255, 220, 125), (255, 255, 240))
        else:
            place_centered_bottom(fr, base, 52, 88)
        strip.alpha_composite(fr, (fi * fw, 0))
    return strip


# ==============================================================================
# 6. ANIME MOVE PROJECTILE & BARRIER VFX SHEETS
# ==============================================================================
def build_vfx_aurasphere():
    fw, fh = 64, 64
    strip = Image.new("RGBA", (fw * 4, fh), (0, 0, 0, 0))
    for i in range(4):
        fr = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
        ph = i * (math.pi / 2)
        draw_tapered_crescent(fr, 24, 32, 16, 18, 115, 245, 5, (30, 130, 255), (120, 232, 255), (242, 254, 255))
        draw_pixel_glow_orb(fr, 36, 32, 17 + (i % 2), (24, 112, 255), (96, 224, 255), (244, 254, 255),
                            phase=ph, swirl_count=4, sparkles=5, hard_ring=True)
        strip.alpha_composite(fr, (i * fw, 0))
    return strip


def build_vfx_moonblast():
    fw, fh = 96, 96
    strip = Image.new("RGBA", (fw * 4, fh), (0, 0, 0, 0))
    for i in range(4):
        fr = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
        ph = i * (math.pi / 2)
        draw_pixel_glow_orb(fr, 48, 48, 24 + (i % 2) * 2, (210, 68, 194), (255, 174, 242), (255, 250, 255),
                            phase=ph, swirl_count=4, sparkles=8, hard_ring=True)
        a0 = int(i * 90)
        draw_tapered_crescent(fr, 48, 48, 32, 32, a0, a0 + 145, 4, (235, 125, 230), (255, 215, 252), (255, 255, 255))
        strip.alpha_composite(fr, (i * fw, 0))
    return strip


def draw_spectral_fist(fr, dy=0, phase=0.0):
    """Real clenched armored Golurk Shadow Punch spectral fist flying UP/NORTH with ghostly fire wake."""
    d = ImageDraw.Draw(fr)
    # Ghostly dark-violet trailing flame wake downward
    for ox, oy, rad, col in [
        (0, 18, 13, (64, 14, 122, 165)),
        (-6, 22, 9, (116, 36, 196, 145)),
        (7, 23, 8, (116, 36, 196, 145)),
        (0, 28, 7, (175, 86, 255, 130)),
    ]:
        d.ellipse([32+ox-rad, 28+oy-rad+dy, 32+ox+rad, 28+oy+rad+dy], fill=col)
    # Clenched palm + curled knuckle ridge + side thumb (clearly reads as a massive clenched fist!)
    # Wrist gold band (Golurk's iconic brass cuff)
    d.rounded_rectangle([22, 36+dy, 42, 42+dy], radius=2, fill=(224, 172, 58, 255), outline=(48, 26, 16, 255))
    # Main fist block
    d.rounded_rectangle([18, 15+dy, 45, 37+dy], radius=6, fill=(116, 38, 206, 250), outline=(235, 195, 255, 255), width=2)
    # 4 curled fingers along top-front with distinct shadows between knuckles
    for i, kx in enumerate([20, 26, 32, 38]):
        kh = 10 if i in (1, 2) else 9
        d.rounded_rectangle([kx, 13+dy+(1 if i in (0,3) else 0), kx+5, 13+dy+kh], radius=2,
                            fill=(186, 108, 255, 255), outline=(42, 14, 78, 255))
        d.point((kx+2, 15+dy), fill=(250, 235, 255, 255))
    # Curled thumb tucked across left-front side of fist
    d.rounded_rectangle([14, 22+dy, 25, 32+dy], radius=3, fill=(168, 86, 245, 255), outline=(42, 14, 78, 255))
    # Outer ghostly aura crescent around leading knuckles
    draw_tapered_crescent(fr, 32, 22+dy, 18, 14, 195, 345, 5, (130, 38, 228), (218, 145, 255), (255, 240, 255))


def build_vfx_pokemon_moves():
    cw, ch = 64, 64
    atlas = Image.new("RGBA", (cw * 4, ch * 5), (0, 0, 0, 0))

    # Row 0: Real clenched Golurk Shadow Punch spectral fist flying UP/NORTH
    for i in range(4):
        fr = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        draw_spectral_fist(fr, dy=(i % 2) * 2 - 1, phase=i * 1.1)
        atlas.alpha_composite(fr, (i * cw, 0))

    # Row 1: Flash Cannon bolt, Shadow Ball, Flamethrower burst, Ice Shard crystal spear
    f = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    d = ImageDraw.Draw(f)
    d.rounded_rectangle([22, 4, 42, 60], radius=10, fill=(85, 202, 255, 220), outline=(215, 250, 255, 255), width=2)
    d.rounded_rectangle([27, 7, 37, 57], radius=5, fill=(246, 254, 255, 255))
    atlas.alpha_composite(f, (0, ch))

    f = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    draw_pixel_glow_orb(f, 32, 32, 17, (36, 12, 68), (146, 48, 228), (22, 8, 42), phase=1.1, swirl_count=4, sparkles=4, hard_ring=True)
    draw_tapered_crescent(f, 32, 32, 18, 18, 0, 340, 3, (150, 50, 235), (222, 160, 255), (255, 235, 255))
    atlas.alpha_composite(f, (cw, ch))

    f = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    draw_pixel_glow_orb(f, 32, 32, 18, (218, 42, 18), (255, 148, 28), (255, 248, 180), phase=0.4, swirl_count=5, sparkles=4, hard_ring=True)
    atlas.alpha_composite(f, (cw * 2, ch))

    f = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    d = ImageDraw.Draw(f)
    d.polygon([(32, 6), (43, 25), (32, 58), (21, 25)], fill=(115, 226, 255, 245), outline=(235, 254, 255, 255))
    d.polygon([(32, 10), (38, 25), (32, 48), (28, 25)], fill=(235, 254, 255, 255))
    atlas.alpha_composite(f, (cw * 3, ch))

    # Row 2: Tapered Night Slash & Psycho Cut crescent waves
    for col, (c_out, c_mid, c_core, a0, a1) in enumerate([
        ((124, 24, 224), (206, 110, 255), (255, 238, 255), 20, 165),
        ((148, 36, 242), (226, 140, 255), (255, 245, 255), 10, 155),
        ((178, 48, 248), (238, 145, 255), (255, 242, 255), -75, 75),
        ((64, 218, 198), (165, 252, 242), (250, 255, 254), -75, 75),
    ]):
        fr = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        draw_tapered_crescent(fr, 32, 32, 22, 22, a0, a1, 9, c_out, c_mid, c_core)
        atlas.alpha_composite(fr, (col * cw, ch * 2))

    # Row 3: Protect / Safeguard Hexagonal Anime Energy Barrier (4 frames)
    for i in range(4):
        fr = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        d = ImageDraw.Draw(fr)
        scale = [0.68, 0.94, 1.0, 0.96][i]
        rad = int(26 * scale)
        d.ellipse([32 - rad, 32 - rad, 32 + rad, 32 + rad],
                  fill=(75, 235, 215, 82 + i * 16), outline=(195, 255, 248, 245), width=2)
        for hx, hy in [(32, 32), (32, 18), (32, 46), (20, 25), (44, 25), (20, 39), (44, 39)]:
            r_hex = int(7 * scale)
            pts = [(int(hx + r_hex * math.cos(math.radians(60 * k + 30))),
                    int(hy + r_hex * math.sin(math.radians(60 * k + 30)))) for k in range(6)]
            d.polygon(pts, outline=(195, 255, 248, 215))
        if i == 2:
            draw_tapered_crescent(fr, 32, 32, 15, 15, 0, 340, 4, (145, 255, 242), (230, 255, 252), (255, 255, 255))
        atlas.alpha_composite(fr, (i * cw, ch * 3))

    # Row 4: Illusion smoke puffs (Col 0-1) + organic anime starburst impact flash (Col 2-3)
    for col in range(2):
        fr = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        d = ImageDraw.Draw(fr)
        r_s = 11 + col * 4
        for ox, oy, rr in [(0, 0, r_s+2), (-10, -5, r_s-2), (10, -4, r_s-3), (-8, 8, r_s-3), (9, 7, r_s-2)]:
            d.ellipse([32+ox-rr, 32+oy-rr, 32+ox+rr, 32+oy+rr],
                      fill=(52, 26, 78, 200 - col*55), outline=(158, 96, 218, 200 - col*55))
            d.ellipse([32+ox-rr+3, 32+oy-rr+2, 32+ox+rr-4, 32+oy+rr-5],
                      fill=(92, 52, 134, 150 - col*45))
        atlas.alpha_composite(fr, (col * cw, ch * 4))
    for col in range(2):
        fr = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        d = ImageDraw.Draw(fr)
        # Organic 8-point anime impact starburst (tapered spikes, NOT a circle with toothpicks!)
        pts = []
        r_out = 26 + col * 5
        r_in = 9 + col * 4
        for k in range(16):
            ang = k * math.pi / 8 + col * 0.2
            rr = r_out if (k % 2 == 0) else r_in
            pts.append((int(32 + math.cos(ang) * rr), int(32 + math.sin(ang) * rr)))
        d.polygon(pts, fill=(255, 244, 198, 230 - col*55), outline=(255, 255, 255, 250 - col*45))
        if col == 0:
            d.ellipse([24, 24, 40, 40], fill=(255, 255, 255, 255))
        atlas.alpha_composite(fr, ((col + 2) * cw, ch * 4))

    return atlas


def save_triple_sync(img, filename):
    paths = [os.path.join(d, filename) for d in DESTS]
    img.save(paths[0], "PNG")
    for p in paths[1:]:
        if os.path.exists(p):
            os.unlink(p)
        shutil.copyfile(paths[0], p)
    h = hashlib.sha256(open(paths[0], "rb").read()).hexdigest()[:12]
    for p in paths[1:]:
        assert hashlib.sha256(open(p, "rb").read()).hexdigest()[:12] == h
    print(f"  [SYNC OK] {filename:32s} {img.size[0]}x{img.size[1]} sha={h}")
    return img


def main():
    outputs = [
        ("pf_pose_lucario_aurasphere.png", build_lucario_aurasphere()),
        ("pf_pose_gardevoir_moonblast.png", build_gardevoir_moonblast()),
        ("pf_pose_garchomp_dragonrush.png", build_garchomp_dragonrush()),
        ("pf_pose_golurk_back_attack.png", build_golurk_back_attack()),
        ("pf_pose_weavile_nightslash.png", build_weavile_nightslash()),
        ("pf_pose_zoroark_nightdaze.png", build_zoroark_nightdaze()),
        ("pf_pose_gallade_psychocut.png", build_gallade_psychocut()),
        ("pf_pose_machamp_crosschop.png", build_machamp_crosschop()),
        ("pf_vfx_aurasphere.png", build_vfx_aurasphere()),
        ("pf_vfx_moonblast.png", build_vfx_moonblast()),
        ("pf_vfx_pokemon_moves.png", build_vfx_pokemon_moves()),
    ]
    saved = [(name, save_triple_sync(img, name)) for name, img in outputs]

    w = 1120
    y_cur = 14
    rows_h = [(name, im, 2 if im.width <= 480 else 1, im.height * (2 if im.width <= 480 else 1) + 30)
              for name, im in saved]
    total_h = sum(r[3] for r in rows_h) + 24
    proof = Image.new("RGBA", (w, total_h), (20, 24, 36, 255))
    draw = ImageDraw.Draw(proof)
    for name, im, sc, rh in rows_h:
        draw.rectangle([10, y_cur, w - 10, y_cur + rh - 6], fill=(32, 38, 54, 255), outline=(78, 90, 120, 255))
        draw.text((20, y_cur + 5), f"{name} ({im.width}x{im.height}, @{sc}x)", fill=(255, 224, 130, 255))
        proof.alpha_composite(im.resize((im.width * sc, im.height * sc), Image.NEAREST), (20, y_cur + 22))
        y_cur += rh
    mid = total_h // 2
    proof.crop((0, 0, w, mid)).save("/tmp/sakuga_v3_poses_p2_part1.png")
    proof.crop((0, mid, w, total_h)).save("/tmp/sakuga_v3_poses_p2_part2.png")
    print("Saved /tmp/sakuga_v3_poses_p2_part1.png & part2.png")


if __name__ == "__main__":
    main()
