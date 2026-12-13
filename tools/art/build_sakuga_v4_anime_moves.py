#!/usr/bin/env python3
"""
Build Sakuga v4 Anime-Inspired Pokémon Move Pose Sprites & Authentic Move VFX.

Key Sakuga v4 Fixes & Upgrades:
1. ZERO 3-Hand / Extra-Limb Bugs:
   - Lucario (`pf_pose_lucario_aurasphere.png`, 384x96, 4f RIGHT): Surgical unscaled
     pixel-level removal of BOTH original resting arms/paws on the 46x63 crop before
     drawing EXACTLY TWO anatomical blue/black shaded arms with white dorsal spikes
     (Ash/Riley/Cynthia anime Aura Sphere stance -> side cup -> full orb -> palm thrust).
   - Mega Gardevoir (`pf_pose_gardevoir_moonblast.png`, 448x112, 4f RIGHT): Surgical
     unscaled pixel-level removal of BOTH original hanging arms (left trailing AND
     right leading!) cleanly into her white ballgown outline before drawing EXACTLY TWO
     slender raised white-gloved arms framing the luminous pink-pearl Moonblast.
2. 100% Type-Chart Respect:
   - Garchomp (`pf_pose_garchomp_ironhead.png`, 512x128, 4f LEFT): Gleaming metallic
     chrome-silver Steel-type IRON HEAD coating hammerhead crest & scythe-fins
     (2x SUPER EFFECTIVE vs Fairy Mega Gardevoir!).
   - Gallade (`pf_pose_gallade_twinblades.png`, 384x96, 4f RIGHT): Dual-blade
     NIGHT SLASH (violet Dark, 2x SE vs Ghost Chandelure) + SACRED SWORD
     (golden-cyan Fighting, 2x SE vs Dark Houndoom).
3. New Story Sakuga Assets (Ch09 Rowan Unmasking & Ch11 Kyogre Harbor):
   - Trevenant (`pf_pose_trevenant_woodhammer.png`, 448x112, 4f): Wood Hammer &
     rooted Protect emerald barrier.
   - `pf_vfx_sakuga_v4_moves.png` (256x256, 4x4 grid): Sacred Sword + Night Slash
     right-sweeping blades, Origin Pulse azure hydro orbs, Mirror Coat prism shield,
     and Freeze-Dry sub-zero frost-star bursts.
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
                px[x, y] = (int(r * (1 - s) + cr * s), int(g * (1 - s) + cg * s), int(b * (1 - s) + cb * s), 255)
            elif near:
                s = strength * 0.42
                px[x, y] = (int(r * (1 - s) + cr * s), int(g * (1 - s) + cg * s), int(b * (1 - s) + cb * s), 255)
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


def draw_pixel_limb(img, pts, thick, c_outline, c_dark, c_mid, c_hi, round_ends=True):
    """Crisp 1px-outlined, 3-tone shaded pixel-art limb with smooth rounded joints."""
    d = ImageDraw.Draw(img)
    r_out = thick // 2 + 1
    r_in = max(1, thick // 2)
    # 1) Outer dark silhouette
    d.line(pts, fill=(*c_outline, 255), width=thick + 2, joint="curve")
    if round_ends:
        for (px, py) in pts:
            d.ellipse([px - r_out, py - r_out, px + r_out, py + r_out], fill=(*c_outline, 255))
    # 2) Dark base fill
    d.line(pts, fill=(*c_dark, 255), width=thick, joint="curve")
    if round_ends:
        for (px, py) in pts:
            d.ellipse([px - r_in, py - r_in, px + r_in, py + r_in], fill=(*c_dark, 255))
    # 3) Mid-tone shifted slightly up-left for top lighting
    pts_mid = [(x, y - 1) for (x, y) in pts]
    d.line(pts_mid, fill=(*c_mid, 255), width=max(1, thick - 2), joint="curve")
    # 4) Top specular highlight
    if thick >= 3:
        d.line([(x, y - 1) for (x, y) in pts], fill=(*c_hi, 255), width=1)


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


def draw_star_glint(img, cx, cy, arm_len, col_outer, col_core=(255, 255, 255)):
    """Crisp 4-point anime metallic/star glint."""
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    al = arm_len
    w2 = max(2, al // 4)
    # Diamond-star outer
    poly = [
        (cx, cy - al), (cx + w2, cy - w2), (cx + al, cy), (cx + w2, cy + w2),
        (cx, cy + al), (cx - w2, cy + w2), (cx - al, cy), (cx - w2, cy - w2),
    ]
    d.polygon(poly, fill=(*col_outer, 235))
    al_in = max(2, int(al * 0.65))
    w_in = max(1, w2 - 1)
    poly_in = [
        (cx, cy - al_in), (cx + w_in, cy - w_in), (cx + al_in, cy), (cx + w_in, cy + w_in),
        (cx, cy + al_in), (cx - w_in, cy + w_in), (cx - al_in, cy), (cx - w_in, cy - w_in),
    ]
    d.polygon(poly_in, fill=(*col_core, 255))
    img.alpha_composite(ov)


# ==============================================================================
# 1. LUCARIO — 100% CLEAN 2-ARM ANIME AURA SPHERE (384x96, 4f facing RIGHT)
# ==============================================================================
def make_armless_lucario_crop():
    """
    Surgically strip BOTH original arms & paws from Lucario's 46x63 right-facing crop
    verified pixel-by-pixel against micro_lucario.png (ZERO leftover arm/fist pixels!).
    """
    raw = load_mon_frame("Front/448.png", 0, mirror=True)
    crop = raw.crop(raw.getbbox()).copy()  # Exactly 46x63
    px = crop.load()
    w, h = crop.size  # 46, 63

    # 1) Erase LEFT (back) arm + fist completely: x in [0..19], y in [25..37]
    #    (Head aura sensor ends at y=24; blue tail starts at y=38!)
    for y in range(25, 38):
        for x in range(0, 20):
            px[x, y] = (0, 0, 0, 0)
    # Also clear the narrow blue upper-arm attachment stubs on x=20..21 at y=30..34
    for y in range(30, 35):
        for x in range(19, 22):
            if px[x, y][2] > px[x, y][0] + 25:  # blue arm pixel only, keep yellow chest
                px[x, y] = (0, 0, 0, 0)

    # 2) Erase RIGHT (front) arm + fist completely:
    #    - Entire fist & forearm: x in [35..45], y in [23..38]
    #    - Blue upper arm & elbow: x in [30..35], y in [26..38]
    #    - Shoulder nub outside yellow chest/spike: x in [31..35], y in [25..28]
    for y in range(23, 39):
        for x in range(35, w):
            px[x, y] = (0, 0, 0, 0)
    for y in range(26, 39):
        for x in range(30, 36):
            px[x, y] = (0, 0, 0, 0)
    # Clear any remaining detached dark outline pixels below chin on right side (x>=30, y=25)
    for x in range(31, 36):
        px[x, 25] = (0, 0, 0, 0)

    # 3) Cleanly seal 1px dark outline along left & right torso edges where arms detached
    outline = (18, 22, 30, 255)
    for y in range(26, 39):
        # Left edge of torso
        for x in range(18, 26):
            if px[x, y][3] >= 128:
                if x > 0 and px[x - 1, y][3] < 128:
                    px[x - 1, y] = outline
                break
        # Right edge of torso
        for x in range(31, 22, -1):
            if px[x, y][3] >= 128:
                if x + 1 < w and px[x + 1, y][3] < 128:
                    px[x + 1, y] = outline
                break

    return crop  # 46x63 completely armless Lucario!


def draw_lucario_arm_and_paw(img, shoulder, elbow, wrist, paw_dir=(1, 0), back_arm=False):
    """
    Draw ONE anatomical Lucario arm (blue upper arm + black forearm + cupped paw + white spike)
    matching Lucario's exact Gen-5 B2W2 pixel palette.
    """
    c_out = (16, 20, 28)
    if back_arm:
        # Slightly darker shading for the far/back arm for instant 3D depth separation!
        b_dark, b_mid, b_hi = (24, 60, 118), (40, 102, 174), (68, 148, 214)
        f_dark, f_mid, f_hi = (28, 32, 42), (54, 58, 68), (86, 92, 104)
    else:
        b_dark, b_mid, b_hi = (30, 78, 146), (52, 130, 206), (92, 182, 244)
        f_dark, f_mid, f_hi = (36, 40, 50), (70, 74, 86), (114, 120, 132)

    # Upper arm (Lucario's blue bicep)
    draw_pixel_limb(img, [shoulder, elbow], 4, c_out, b_dark, b_mid, b_hi)
    # Forearm (Lucario's black martial-arts wrist-guard)
    draw_pixel_limb(img, [elbow, wrist], 4, c_out, f_dark, f_mid, f_hi)

    # Cupped black paw + iconic white dorsal paw spike
    d = ImageDraw.Draw(img)
    wx, wy = wrist
    d.ellipse([wx - 4, wy - 3, wx + 4, wy + 4], fill=(*f_dark, 255), outline=(*c_out, 255))
    d.ellipse([wx - 2, wy - 2, wx + 2, wy + 2], fill=(*f_mid, 255))
    d.point((wx - 1, wy - 1), fill=(*f_hi, 255))
    # Small crisp white dorsal spike pointing back from the wrist
    pdx, pdy = paw_dir
    sx = int(round(wx - pdx * 2))
    sy = int(round(wy - pdy * 2))
    d.polygon([
        (sx, sy - 1),
        (int(round(sx - pdx * 3)), int(round(sy - pdy * 3))),
        (sx + 1, sy + 1),
    ], fill=(246, 250, 255, 255), outline=(*c_out, 255))


def build_lucario_aurasphere():
    fw, fh = 96, 96
    strip = Image.new("RGBA", (fw * 4, fh), (0, 0, 0, 0))
    armless = make_armless_lucario_crop()  # 46x63

    # Helper to place armless Lucario at exact top-left (ox, oy) so shoulder coordinates are exact!
    # In 46x63 crop: back shoulder = (21, 27), front shoulder = (28, 28)
    # Bottom of feet = y=63, so bottom_y = 86 -> oy = 23!

    # Frame 0: Wide martial-arts ready stance — BOTH arms pulled cleanly back toward right/rear hip!
    f0 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    ox, oy = 22, 24  # slightly crouched (oy=24 -> feet at 87)
    f0_body = armless.resize((48, 61), Image.NEAREST)  # subtle wide martial-arts crouch
    # Draw back arm behind torso first
    draw_lucario_arm_and_paw(f0, (ox + 21, oy + 26), (ox + 13, oy + 31), (ox + 16, oy + 37), paw_dir=(0, 1), back_arm=True)
    f0.alpha_composite(f0_body, (ox, oy))
    # Draw front arm in front of torso pulling cleanly back to hip
    draw_lucario_arm_and_paw(f0, (ox + 29, oy + 27), (ox + 23, oy + 34), (ox + 18, oy + 39), paw_dir=(-1, 0), back_arm=False)
    strip.alpha_composite(f0, (0, 0))

    # Frame 1: Anime side-hip Aura gather — EXACTLY TWO bent cupped arms at its rear side holding cyan Aura spark!
    f1 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    ox, oy = 24, 24
    f1_body = add_rim_tint(armless, -1, (80, 212, 255), 0.38)
    # Back/upper cupped arm bent organically behind torso
    draw_lucario_arm_and_paw(f1, (ox + 20, oy + 26), (ox + 12, oy + 24), (ox + 7, oy + 29), paw_dir=(-1, 0), back_arm=True)
    f1.alpha_composite(f1_body, (ox, oy))
    # Front/lower cupped arm bent cleanly across waist to cup under the spark
    draw_lucario_arm_and_paw(f1, (ox + 28, oy + 28), (ox + 18, oy + 36), (ox + 8, oy + 39), paw_dir=(-1, 0), back_arm=False)
    draw_pixel_glow_orb(f1, ox + 4, oy + 34, 8, (22, 110, 255), (96, 226, 255), (245, 255, 255),
                        phase=0.3, swirl_count=3, sparkles=4, hard_ring=True)
    strip.alpha_composite(f1, (fw, 0))

    # Frame 2: EXACTLY TWO cupped arms forward holding a FULL swirling crackling Aura Sphere!
    f2 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    ox, oy = 15, 24
    f2_body = add_rim_tint(armless, 1, (105, 228, 255), 0.58)
    # Back/upper arm behind torso curving over the top of the Aura Sphere
    draw_lucario_arm_and_paw(f2, (ox + 21, oy + 26), (ox + 32, oy + 21), (ox + 41, oy + 20), paw_dir=(1, -0.3), back_arm=True)
    f2.alpha_composite(f2_body, (ox, oy))
    # Front/lower arm curving under the Aura Sphere
    draw_lucario_arm_and_paw(f2, (ox + 28, oy + 28), (ox + 34, oy + 35), (ox + 42, oy + 36), paw_dir=(1, 0.2), back_arm=False)
    # Swirling full-size Aura Sphere directly between the two cupped palms!
    draw_pixel_glow_orb(f2, ox + 53, oy + 28, 14, (24, 115, 255), (98, 228, 255), (246, 255, 255),
                        phase=1.4, swirl_count=4, sparkles=6, hard_ring=True)
    strip.alpha_composite(f2, (fw * 2, 0))

    # Frame 3: EXACTLY TWO arms thrust forward palms-out (canonical arm length!) + crisp shockwave arc!
    f3 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    ox, oy = 16, 24
    f3_body = add_rim_tint(armless, 1, (150, 244, 255), 0.66)
    # Back/upper arm thrust straight right (canonical ~22px length)
    draw_lucario_arm_and_paw(f3, (ox + 21, oy + 26), (ox + 33, oy + 24), (ox + 43, oy + 24), paw_dir=(1, 0), back_arm=True)
    f3.alpha_composite(f3_body, (ox, oy))
    # Front/lower arm thrust straight right (canonical ~22px length)
    draw_lucario_arm_and_paw(f3, (ox + 28, oy + 28), (ox + 37, oy + 31), (ox + 45, oy + 31), paw_dir=(1, 0), back_arm=False)
    # Crisp blue-white launch shockwave arcs
    draw_tapered_crescent(f3, ox + 50, oy + 28, 12, 18, -72, 72, 7, (28, 130, 255), (122, 236, 255), (248, 255, 255))
    draw_tapered_crescent(f3, ox + 58, oy + 28, 10, 12, -58, 58, 4, (74, 198, 255), (204, 250, 255), (255, 255, 255))
    strip.alpha_composite(f3, (fw * 3, 0))

    return strip


# ==============================================================================
# 2. MEGA GARDEVOIR — 100% CLEAN 2-ARM ANIME MOONBLAST (448x112, 4f facing RIGHT)
# ==============================================================================
def make_armless_gardevoir_crop():
    """
    Surgically erase BOTH of Mega Gardevoir's original hanging arms (trailing left AND
    leading right!) cleanly into her white ballgown silhouette (verified on 8x micro_gardevoir.png).
    ZERO 3rd-arm remnants!
    """
    raw = load_mon_frame("Front/282_1.png", 0, mirror=False)
    crop = raw.crop(raw.getbbox()).copy()  # Exactly 88x81
    px = crop.load()
    w, h = crop.size  # 88, 81

    # 1) Erase LEFT (trailing/back) hanging arm completely: x in [0..16], y in [26..35]
    #    (Gown upper-left edge starts at x=17, y=34 curving down-left through (13,36) -> (10,40)!)
    for y in range(25, 36):
        for x in range(0, 17):
            # Keep the diagonal top-left rim of the ballgown below y = 34 + (17 - x)*0.55
            gown_top_y = 33.5 + max(0, 17 - x) * 0.58
            if y < gown_top_y:
                px[x, y] = (0, 0, 0, 0)
    # Erase the tiny white arm wedge at x=16..18, y=28..31 right behind her red chest crest
    for y in range(28, 32):
        for x in range(16, 19):
            r, g, b, a = px[x, y]
            if a >= 128 and not (r > 150 and g < 110):  # preserve red chest horn!
                px[x, y] = (0, 0, 0, 0)

    # 2) Erase RIGHT (leading/front) hanging arm completely: x in [29..54], y in [22..38]
    #    Above the ballgown's clean top-right curve: y_gown(x) = 31.2 + (x - 28)*0.68
    for y in range(22, 39):
        for x in range(29, 55):
            # Preserve green hair curl at y <= 21
            gown_top_y = 31.0 + max(0, x - 28) * 0.68
            if y < gown_top_y:
                px[x, y] = (0, 0, 0, 0)

    # 3) Restore crisp 1px dark outline along the newly exposed top shoulder-rim of the white gown
    outline = (24, 28, 38, 255)
    for x in range(10, 44):
        for y in range(29, 44):
            if px[x, y][3] >= 128:
                # If pixel above is empty and this pixel is bright gown white (not outline/red), seal top edge!
                r, g, b, _ = px[x, y]
                if y > 0 and px[x, y - 1][3] < 128 and (r > 120 and b > 120):
                    px[x, y - 1] = outline
                break

    return crop  # 88x81 completely armless Mega Gardevoir!


def draw_gardevoir_arm(img, shoulder, elbow, hand, back_arm=False):
    """Draw ONE slender graceful Mega Gardevoir opera-gloved arm matching her exact sprite palette."""
    c_out = (24, 28, 40)
    if back_arm:
        c_dark, c_mid, c_hi = (158, 168, 198), (212, 218, 236), (242, 246, 255)
    else:
        c_dark, c_mid, c_hi = (176, 186, 214), (234, 240, 252), (255, 255, 255)
    draw_pixel_limb(img, [shoulder, elbow, hand], 3, c_out, c_dark, c_mid, c_hi, round_ends=True)
    # Delicate upturned slender fingertips
    d = ImageDraw.Draw(img)
    hx, hy = hand
    d.line([(hx, hy), (hx + 3, hy - 2)], fill=(*c_out, 255), width=3)
    d.line([(hx, hy), (hx + 3, hy - 2)], fill=(*c_hi, 255), width=1)
    d.line([(hx, hy + 1), (hx + 3, hy + 1)], fill=(*c_out, 255), width=2)
    d.point((hx + 2, hy + 1), fill=(*c_mid, 255))


def build_gardevoir_moonblast():
    fw, fh = 112, 112
    strip = Image.new("RGBA", (fw * 4, fh), (0, 0, 0, 0))
    base_raw = load_mon_frame("Front/282_1.png", 0, mirror=False)  # Natural 2-arm idle
    armless = make_armless_gardevoir_crop()  # 88x81

    # Frame 0: Poised untouched Mega Gardevoir (clean 2-arm idle!)
    f0 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    place_centered_bottom(f0, base_raw, 48, 102)
    strip.alpha_composite(f0, (0, 0))

    # Placement helper for 88x81 armless crop: top-left (ox, oy) -> feet at oy + 81
    # Canonical arm length is ~22-24px with graceful balletic elbow lift!

    # Frame 1: BOTH slender arms raised gracefully forward-and-upward + glowing Moonblast spark!
    f1 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    ox, oy = 10, 20
    f1_body = add_rim_tint(armless, 1, (255, 195, 245), 0.36)
    # Back/upper slender arm rising gracefully with soft elbow bend (~22px)
    draw_gardevoir_arm(f1, (ox + 29, oy + 25), (ox + 40, oy + 22), (ox + 49, oy + 15), back_arm=True)
    f1.alpha_composite(f1_body, (ox, oy))
    # Front/lower slender arm sweeping softly upward-forward (~23px)
    draw_gardevoir_arm(f1, (ox + 23, oy + 28), (ox + 35, oy + 29), (ox + 46, oy + 23), back_arm=False)
    draw_pixel_glow_orb(f1, ox + 59, oy + 18, 9, (218, 76, 198), (255, 174, 242), (255, 250, 255),
                        phase=0.5, swirl_count=3, sparkles=5, hard_ring=True)
    strip.alpha_composite(f1, (fw, 0))

    # Frame 2: BOTH raised arms framing a luminous FULL-SIZE pink-white Moonblast orb!
    f2 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    ox, oy = 8, 19
    f2_body = add_rim_tint(armless, 1, (255, 180, 245), 0.56)
    # Back/upper arm raised high cradling top-left of Moonblast (~23px)
    draw_gardevoir_arm(f2, (ox + 29, oy + 25), (ox + 39, oy + 17), (ox + 49, oy + 11), back_arm=True)
    f2.alpha_composite(f2_body, (ox, oy))
    # Front/lower arm sweeping gracefully underneath cradling bottom-left of Moonblast (~24px)
    draw_gardevoir_arm(f2, (ox + 23, oy + 28), (ox + 36, oy + 33), (ox + 48, oy + 32), back_arm=False)
    draw_pixel_glow_orb(f2, ox + 69, oy + 21, 18, (206, 62, 192), (255, 172, 242), (255, 250, 255),
                        phase=1.7, swirl_count=4, sparkles=7, hard_ring=True)
    draw_tapered_crescent(f2, ox + 69, oy + 21, 20, 20, 200, 345, 4, (240, 145, 235), (255, 218, 252), (255, 255, 255))
    strip.alpha_composite(f2, (fw * 2, 0))

    # Frame 3: BOTH arms sweeping gracefully forward releasing Moonblast crescent waves!
    f3 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    ox, oy = 10, 20
    f3_body = add_rim_tint(armless, 1, (255, 215, 250), 0.62)
    draw_gardevoir_arm(f3, (ox + 29, oy + 25), (ox + 41, oy + 20), (ox + 52, oy + 18), back_arm=True)
    f3.alpha_composite(f3_body, (ox, oy))
    draw_gardevoir_arm(f3, (ox + 23, oy + 28), (ox + 38, oy + 27), (ox + 51, oy + 24), back_arm=False)
    draw_tapered_crescent(f3, ox + 59, oy + 21, 14, 24, -75, 75, 8, (212, 68, 196), (255, 178, 244), (255, 250, 255))
    draw_tapered_crescent(f3, ox + 69, oy + 21, 11, 16, -60, 60, 5, (242, 130, 230), (255, 224, 252), (255, 255, 255))
    strip.alpha_composite(f3, (fw * 3, 0))

    return strip


# ==============================================================================
# 3. GARCHOMP — STEEL-TYPE IRON HEAD (512x128, 4f facing LEFT — 2x SE vs FAIRY!)
# ==============================================================================
def coat_garchomp_iron_head(sprite, coverage=0.58, strength=0.88):
    """
    Coat Garchomp's leading hammerhead crest, snout, & scythe-fins in gleaming
    liquid chrome-silver Steel-type metallic sheen (preserving crisp 1px dark outlines!).
    """
    out = sprite.copy()
    px = out.load()
    w, h = out.size
    bb = out.getbbox()
    if not bb:
        return out
    x0, y0, x1, y1 = bb
    bw = max(1, x1 - x0)
    bh = max(1, y1 - y0)

    for y in range(y0, y1):
        for x in range(x0, x1):
            r, g, b, a = px[x, y]
            if a < 128:
                continue
            lum = (0.299 * r + 0.587 * g + 0.114 * b)
            # Keep crisp black ink outlines crisp dark steel
            if lum < 36:
                continue
            # Leading left zone (hammerhead + snout + front scythe-fins)
            u_x = (x - x0) / float(bw)  # 0 = far left leading tip, 1 = rear tail
            u_y = (y - y0) / float(bh)  # 0 = top crest, 1 = feet
            # Full gleaming hammerhead crest (upper 42% of sprite) + leading front scythe-fin!
            head_w = max(0.0, 1.0 - (u_x / max(0.1, coverage)))
            if u_y < 0.42 and u_x < 0.72:
                head_w = max(head_w, 0.96 * (1.0 - max(0.0, u_x - 0.12) / 0.65))
            if head_w <= 0.05:
                continue
            s = min(1.0, head_w * strength)
            # Chrome metallic banding (high-contrast silver specular reflection!)
            band = math.sin((x * 0.28 + y * 0.22)) * 0.5 + 0.5
            if lum > 130 or band > 0.72:
                mr, mg, mb = 246, 250, 255  # bright chrome white-silver
            elif lum > 80 or band > 0.38:
                mr, mg, mb = 186, 202, 222  # polished steel silver
            else:
                mr, mg, mb = 104, 120, 144  # gunmetal steel shadow
            px[x, y] = (
                int(r * (1 - s) + mr * s),
                int(g * (1 - s) + mg * s),
                int(b * (1 - s) + mb * s),
                255,
            )
    return out


def paint_iron_head_aura(canvas, cx, cy, intensity=1.0, phase=0.0):
    """Sleek metallic chrome-silver aerodynamic Steel-type Iron Head envelope & sparks (facing LEFT)."""
    ov = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    # Tapered chrome-silver aerodynamic bow-shock cone sweeping right from leading hammerhead
    draw_tapered_crescent(ov, cx - 8, cy - 4, 34, 28, 118, 242, int(10 * intensity),
                          (102, 124, 152), (206, 224, 242), (255, 255, 255))
    draw_tapered_crescent(ov, cx - 2, cy - 4, 26, 20, 128, 232, int(6 * intensity),
                          (148, 174, 206), (235, 245, 255), (255, 255, 255))
    # Swept-back silver metallic motion streams
    for sy, length, col in [
        (-24, 48, (224, 238, 255)),
        (-10, 56, (255, 255, 255)),
        (6, 52, (198, 218, 240)),
        (20, 40, (164, 188, 216)),
    ]:
        pts = [
            (cx - 22 + k * (length // 6), int(cy + sy + math.sin(k * 0.7 + phase) * 2.0))
            for k in range(7)
        ]
        d.line(pts, fill=(*col, int(215 * intensity)), width=2)
    # Crisp 4-point chrome specular glints
    draw_star_glint(ov, cx - 28, cy - 12, int(10 * intensity), (170, 210, 250))
    draw_star_glint(ov, cx - 10, cy + 12, int(7 * intensity), (195, 225, 255))
    canvas.alpha_composite(ov)


def build_garchomp_ironhead():
    fw, fh = 128, 128
    strip = Image.new("RGBA", (fw * 4, fh), (0, 0, 0, 0))
    base = load_mon_frame("Front/445.png", 0, mirror=False)   # Faces LEFT!
    b2 = load_mon_frame("Front/445.png", 16, mirror=False)

    # F0: Low predatory crouch preparing to lunge
    f0 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    place_centered_bottom(f0, base, 68, 110, scale_x=1.08, scale_y=0.90)
    strip.alpha_composite(f0, (0, 0))

    # F1: Steel-type Iron Head metallic flash ignition on hammerhead & scythe-fins!
    f1 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    m1 = add_rim_tint(coat_garchomp_iron_head(b2, coverage=0.58, strength=0.86), -1, (225, 240, 255), 0.55)
    place_centered_bottom(f1, m1, 66, 108, scale_x=1.08, scale_y=0.92)
    draw_star_glint(f1, 44, 48, 13, (168, 208, 248))
    draw_star_glint(f1, 32, 68, 8, (195, 224, 255))
    strip.alpha_composite(f1, (fw, 0))

    # F2: Full gleaming chrome-silver Iron Head head-first meteor charge!
    f2 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    m2 = add_rim_tint(coat_garchomp_iron_head(b2, coverage=0.72, strength=0.92), -1, (240, 248, 255), 0.68)
    m2_rot = m2.rotate(16, resample=Image.NEAREST, expand=True)
    place_centered_bottom(f2, m2_rot, 66, 104, scale_x=1.08, scale_y=0.88)
    paint_iron_head_aura(f2, 54, 64, intensity=0.92, phase=0.8)
    strip.alpha_composite(f2, (fw * 2, 0))

    # F3: Full-impact metallic Iron Head ramming clash with steel shockwave crescent!
    f3 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    m3 = add_rim_tint(coat_garchomp_iron_head(b2, coverage=0.80, strength=0.96), -1, (255, 255, 255), 0.75)
    m3_rot = m3.rotate(20, resample=Image.NEAREST, expand=True)
    place_centered_bottom(f3, m3_rot, 62, 104, scale_x=1.10, scale_y=0.88)
    paint_iron_head_aura(f3, 48, 64, intensity=1.0, phase=2.0)
    draw_tapered_crescent(f3, 24, 64, 18, 30, 105, 255, 9, (124, 148, 178), (218, 234, 250), (255, 255, 255))
    draw_star_glint(f3, 18, 56, 12, (205, 232, 255))
    strip.alpha_composite(f3, (fw * 3, 0))

    return strip


# ==============================================================================
# 4. GALLADE — NIGHT SLASH (VIOLET) + SACRED SWORD (GOLD-CYAN) TWIN BLADES (384x96)
#    (100% Type-Chart Respect: Dark 2x SE vs Chandelure + Fighting 2x SE vs Houndoom!)
# ==============================================================================
def build_gallade_twinblades():
    fw, fh = 96, 96
    strip = Image.new("RGBA", (fw * 4, fh), (0, 0, 0, 0))
    base = load_mon_frame("Front/475.png", 0, mirror=True)  # Faces RIGHT!
    b1 = load_mon_frame("Front/475.png", 18, mirror=True)

    # F0: Poised swordsman stance
    f0 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    place_centered_bottom(f0, base, 44, 86)
    strip.alpha_composite(f0, (0, 0))

    # F1: Twin-blade ignition — Violet NIGHT SLASH (back/upper blade) + Golden-Cyan SACRED SWORD (front/lower blade)!
    f1 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    place_centered_bottom(f1, add_rim_tint(b1, 1, (225, 215, 255), 0.45), 40, 86, scale_x=1.05, scale_y=0.95)
    # Violet Night Slash charging on left/rear elbow-blade
    draw_tapered_crescent(f1, 28, 48, 16, 18, 125, 245, 7, (118, 24, 218), (206, 112, 255), (252, 235, 255))
    # Golden-Cyan Sacred Sword igniting on right/front elbow-blade
    draw_tapered_crescent(f1, 58, 52, 16, 16, -65, 65, 7, (230, 162, 28), (112, 244, 255), (255, 254, 235))
    draw_star_glint(f1, 64, 52, 7, (255, 224, 108))
    strip.alpha_composite(f1, (fw, 0))

    # F2: Explosive twin-arc cross slash (High violet Night Slash + Low golden-cyan Sacred Sword!)
    f2 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    place_centered_bottom(f2, add_rim_tint(b1, 1, (250, 242, 210), 0.58), 44, 86, scale_x=1.09, scale_y=0.96)
    # Upper sweeping Violet Night Slash (targets Chandelure!)
    draw_tapered_crescent(f2, 54, 38, 30, 26, -85, 38, 10, (120, 24, 224), (212, 116, 255), (255, 242, 255))
    # Lower sweeping Golden-Cyan Sacred Sword (targets Houndoom!)
    draw_tapered_crescent(f2, 56, 58, 30, 26, -38, 85, 10, (224, 154, 24), (96, 242, 255), (255, 252, 228))
    draw_star_glint(f2, 76, 48, 9, (255, 235, 145))
    strip.alpha_composite(f2, (fw * 2, 0))

    # F3: Follow-through settle with dual lingering sparks
    f3 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    place_centered_bottom(f3, base, 46, 86)
    draw_tapered_crescent(f3, 64, 40, 20, 18, -68, 32, 4, (148, 52, 238), (228, 175, 255), (255, 248, 255))
    draw_tapered_crescent(f3, 64, 56, 20, 18, -32, 68, 4, (235, 178, 52), (145, 248, 255), (255, 254, 240))
    strip.alpha_composite(f3, (fw * 3, 0))

    return strip


# ==============================================================================
# 5. TREVENANT — WOOD HAMMER + ROOTED PROTECT SHIELD (448x112, 4f for Ch09!)
# ==============================================================================
def build_trevenant_woodhammer():
    fw, fh = 112, 112
    strip = Image.new("RGBA", (fw * 4, fh), (0, 0, 0, 0))
    base = load_mon_frame("Front/709.png", 0, mirror=False)
    b1 = load_mon_frame("Front/709.png", 16, mirror=False)

    # F0: Looming sentinel stance
    f0 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    place_centered_bottom(f0, base, 56, 104)
    strip.alpha_composite(f0, (0, 0))

    # F1: Wood Hammer charge — blazing emerald-amber forest energy wrapping BOTH massive clawed limbs!
    f1 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    place_centered_bottom(f1, add_rim_tint(b1, -1, (118, 242, 130), 0.45), 56, 104, scale_x=1.06, scale_y=0.94)
    draw_pixel_glow_orb(f1, 24, 62, 13, (34, 152, 54), (118, 236, 98), (242, 255, 212), phase=0.4, swirl_count=3, sparkles=4, hard_ring=True)
    draw_pixel_glow_orb(f1, 88, 62, 13, (34, 152, 54), (118, 236, 98), (242, 255, 212), phase=1.9, swirl_count=3, sparkles=4, hard_ring=True)
    strip.alpha_composite(f1, (fw, 0))

    # F2: Wood Hammer ground slam + emerald-gold shockwave arc!
    f2 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    place_centered_bottom(f2, add_rim_tint(add_rim_tint(b1, -1, (158, 255, 148), 0.55), 1, (158, 255, 148), 0.55),
                          56, 106, scale_x=1.12, scale_y=0.90)
    draw_tapered_crescent(f2, 56, 70, 44, 28, -165, -15, 10, (36, 168, 62), (138, 248, 112), (246, 255, 224))
    draw_tapered_crescent(f2, 56, 86, 46, 16, 15, 165, 7, (196, 148, 42), (168, 252, 128), (255, 255, 235))
    strip.alpha_composite(f2, (fw * 2, 0))

    # F3: Rooted Protect dome — shimmering emerald-cyan hexagonal barrier arching overhead!
    f3 = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    place_centered_bottom(f3, add_rim_tint(base, 1, (130, 255, 215), 0.42), 56, 104)
    draw_tapered_crescent(f3, 56, 56, 48, 44, 195, 345, 7, (44, 206, 168), (156, 255, 224), (245, 255, 252))
    draw_tapered_crescent(f3, 56, 56, 44, 40, 210, 330, 3, (112, 242, 206), (225, 255, 248), (255, 255, 255))
    strip.alpha_composite(f3, (fw * 3, 0))

    return strip


# ==============================================================================
# 6. SAKUGA V4 MOVE VFX ATLAS (256x256, 4x4 grid of 64x64 cells)
#    Row 0: Sacred Sword (gold-cyan, 0..1) + Night Slash right-sweep (violet, 2..3)
#    Row 1: Origin Pulse (Kyogre deep-azure hydro orb, 4..7)
#    Row 2: Mirror Coat (Milotic iridescent diamond prism shield, 8..11)
#    Row 3: Freeze-Dry (Lapras sub-zero frost-star 2x SE vs Water, 12..15)
# ==============================================================================
def build_vfx_sakuga_v4_moves():
    cw, ch = 64, 64
    atlas = Image.new("RGBA", (cw * 4, ch * 4), (0, 0, 0, 0))

    # Row 0: Sacred Sword (0..1) & Night Slash right-sweeping blades (2..3)
    for col in range(2):
        fr = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        draw_tapered_crescent(fr, 30 + col * 4, 32, 22, 25, -78, 78, 10 - col * 2,
                              (224, 152, 22), (96, 242, 255), (255, 252, 225))
        draw_star_glint(fr, 44, 32, 8 - col * 2, (255, 232, 130))
        atlas.alpha_composite(fr, (col * cw, 0))
    for col in range(2):
        fr = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        draw_tapered_crescent(fr, 30 + col * 4, 32, 22, 25, -78, 78, 10 - col * 2,
                              (116, 22, 222), (206, 112, 255), (255, 238, 255))
        atlas.alpha_composite(fr, ((col + 2) * cw, 0))

    # Row 1: Origin Pulse — massive swirling azure hydro orb with luminous sea-cyan rings!
    for i in range(4):
        fr = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        ph = i * (math.pi / 2)
        draw_pixel_glow_orb(fr, 32, 32, 18 + (i % 2) * 2, (12, 74, 212), (48, 198, 255), (232, 254, 255),
                            phase=ph, swirl_count=4, sparkles=5, hard_ring=True)
        a0 = i * 90
        draw_tapered_crescent(fr, 32, 32, 24, 24, a0, a0 + 135, 4, (24, 132, 255), (145, 242, 255), (255, 255, 255))
        atlas.alpha_composite(fr, (i * cw, ch))

    # Row 2: Mirror Coat — shimmering iridescent diamond-prism barrier (Milotic!)
    for i in range(4):
        fr = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        d = ImageDraw.Draw(fr)
        sc = [0.72, 0.96, 1.0, 0.94][i]
        rx, ry = int(26 * sc), int(24 * sc)
        # Octagonal prism crystal outline
        oct_pts = [
            (32, 32 - ry), (32 + int(rx * 0.72), 32 - int(ry * 0.72)),
            (32 + rx, 32), (32 + int(rx * 0.72), 32 + int(ry * 0.72)),
            (32, 32 + ry), (32 - int(rx * 0.72), 32 + int(ry * 0.72)),
            (32 - rx, 32), (32 - int(rx * 0.72), 32 - int(ry * 0.72)),
        ]
        d.polygon(oct_pts, fill=(195, 118, 255, 78 + i * 16), outline=(245, 232, 255, 250))
        # Iridescent inner diamond facets (cyan + magenta + gold)
        d.polygon([(32, 32 - ry + 4), (32 + rx - 6, 32), (32, 32), (32 - rx + 6, 32)],
                  fill=(120, 244, 255, 120), outline=(255, 255, 255, 220))
        d.polygon([(32, 32), (32 + rx - 6, 32), (32, 32 + ry - 4), (32 - rx + 6, 32)],
                  fill=(255, 142, 232, 115), outline=(255, 240, 255, 220))
        draw_star_glint(fr, 32 + (i - 1) * 5, 24, 7, (255, 195, 252))
        atlas.alpha_composite(fr, (i * cw, ch * 2))

    # Row 3: Freeze-Dry — sub-zero hexagonal frost-star & shattering ice-nova (Lapras 2x SE vs Water!)
    for i in range(4):
        fr = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        d = ImageDraw.Draw(fr)
        r_arm = 16 + i * 4
        # 6-spoke crystalline snowflake star
        for k in range(6):
            ang = math.radians(k * 60 + i * 12)
            x2 = int(round(32 + math.cos(ang) * r_arm))
            y2 = int(round(32 + math.sin(ang) * r_arm))
            d.line([(32, 32), (x2, y2)], fill=(72, 206, 255, 235), width=4)
            d.line([(32, 32), (x2, y2)], fill=(235, 254, 255, 255), width=2)
            # Side crystal barbs
            bx = 32 + math.cos(ang) * (r_arm * 0.62)
            by = 32 + math.sin(ang) * (r_arm * 0.62)
            for sgn in (-1, 1):
                ba = ang + sgn * 0.72
                d.line([(int(bx), int(by)), (int(bx + math.cos(ba) * 6), int(by + math.sin(ba) * 6))],
                       fill=(195, 248, 255, 240), width=1)
        # Central frost diamond core
        d.polygon([(32, 24), (40, 32), (32, 40), (24, 32)], fill=(242, 254, 255, 255), outline=(85, 215, 255, 255))
        if i >= 2:
            draw_tapered_crescent(fr, 32, 32, 25, 25, i * 40, i * 40 + 150, 4, (78, 205, 255), (205, 250, 255), (255, 255, 255))
        atlas.alpha_composite(fr, (i * cw, ch * 3))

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
    print(f"  [SYNC OK] {filename:34s} {img.size[0]}x{img.size[1]} sha={h}")
    return img


def main():
    # Also save armless proof crops for zero-3rd-arm pixel inspection!
    make_armless_lucario_crop().resize((46 * 4, 63 * 4), Image.NEAREST).save("/tmp/armless_lucario_4x.png")
    make_armless_gardevoir_crop().resize((88 * 4, 81 * 4), Image.NEAREST).save("/tmp/armless_gardevoir_4x.png")

    outputs = [
        ("pf_pose_lucario_aurasphere.png", build_lucario_aurasphere()),
        ("pf_pose_gardevoir_moonblast.png", build_gardevoir_moonblast()),
        ("pf_pose_garchomp_ironhead.png", build_garchomp_ironhead()),
        ("pf_pose_gallade_twinblades.png", build_gallade_twinblades()),
        ("pf_pose_trevenant_woodhammer.png", build_trevenant_woodhammer()),
        ("pf_vfx_sakuga_v4_moves.png", build_vfx_sakuga_v4_moves()),
    ]
    saved = {name: save_triple_sync(img, name) for name, img in outputs}

    # Build 4x zoomed QA inspection sheets for ALL pose sheets (split <=1380px wide!)
    all_pose_names = [
        "pf_pose_lucario_aurasphere.png",
        "pf_pose_gardevoir_moonblast.png",
        "pf_pose_garchomp_ironhead.png",
        "pf_pose_gallade_twinblades.png",
        "pf_pose_trevenant_woodhammer.png",
        "pf_pose_golurk_back_attack.png",
        "pf_pose_weavile_nightslash.png",
        "pf_pose_zoroark_nightdaze.png",
        "pf_pose_machamp_crosschop.png",
    ]

    def load_pose(nm):
        if nm in saved:
            return saved[nm]
        return Image.open(os.path.join(DESTS[0], nm)).convert("RGBA")

    # 1) Focused 4x zoom QA sheet specifically for Lucario & Mega Gardevoir (top priority!)
    #    Each 4-frame sheet is split 2 frames per row at 4x zoom (width <= 960px!)
    qa_w = 980
    qa_rows = []
    for nm in ["pf_pose_lucario_aurasphere.png", "pf_pose_gardevoir_moonblast.png",
               "pf_pose_garchomp_ironhead.png", "pf_pose_gallade_twinblades.png",
               "pf_pose_trevenant_woodhammer.png"]:
        im = load_pose(nm)
        fw = im.width // 4
        fh = im.height
        sc = 4 if fw <= 112 else 3
        # 2x2 grid of the 4 frames at 4x (or 3x for 128px) zoom!
        card_h = fh * sc * 2 + 44
        qa_rows.append((nm, im, fw, fh, sc, card_h))

    # Split into Part 1 (Lucario + Gardevoir — 4x!) and Part 2 (Garchomp Iron Head + Gallade Twin Blades + Trevenant)
    for part_idx, subset in enumerate([qa_rows[:2], qa_rows[2:]], start=1):
        tot_h = sum(r[5] + 12 for r in subset) + 20
        canvas = Image.new("RGBA", (qa_w, tot_h), (18, 22, 34, 255))
        dr = ImageDraw.Draw(canvas)
        yc = 10
        for nm, im, fw, fh, sc, card_h in subset:
            dr.rectangle([10, yc, qa_w - 10, yc + card_h], fill=(32, 38, 54, 255), outline=(88, 102, 136, 255))
            dr.text((20, yc + 6), f"{nm}  ({im.width}x{im.height}, 4 frames @{sc}x zoom - ZERO 3-HAND QA)", fill=(255, 226, 130, 255))
            for fi in range(4):
                fr = im.crop((fi * fw, 0, (fi + 1) * fw, fh))
                z = fr.resize((fw * sc, fh * sc), Image.NEAREST)
                gx = 24 + (fi % 2) * (fw * sc + 16)
                gy = yc + 28 + (fi // 2) * (fh * sc + 8)
                dr.rectangle([gx - 1, gy - 1, gx + fw * sc, gy + fh * sc], fill=(44, 52, 74, 255), outline=(105, 120, 155, 255))
                canvas.alpha_composite(z, (gx, gy))
                dr.text((gx + 4, gy + 3), f"F{fi}", fill=(255, 240, 160, 255))
            yc += card_h + 12
        out_p = f"/tmp/v13_anime_poses_qa_part{part_idx}.png"
        canvas.save(out_p)
        print(f"Saved {out_p} ({canvas.size})")

    # Combined compact QA sheet at /tmp/v13_anime_poses_qa.png (all 9 poses @2x + v4 VFX @2x)
    sh_w = 1120
    items = [(nm, load_pose(nm), 2) for nm in all_pose_names] + [("pf_vfx_sakuga_v4_moves.png", saved["pf_vfx_sakuga_v4_moves.png"], 2)]
    tot_h = sum(im.height * sc + 32 for _, im, sc in items) + 30
    comb = Image.new("RGBA", (sh_w, tot_h), (18, 22, 34, 255))
    dc = ImageDraw.Draw(comb)
    yc = 14
    for nm, im, sc in items:
        rh = im.height * sc + 26
        dc.rectangle([12, yc, sh_w - 12, yc + rh], fill=(32, 38, 54, 255), outline=(82, 96, 130, 255))
        dc.text((22, yc + 5), f"{nm}  ({im.width}x{im.height} @{sc}x)", fill=(255, 224, 130, 255))
        comb.alpha_composite(im.resize((im.width * sc, im.height * sc), Image.NEAREST), (22, yc + 22))
        yc += rh + 8
    comb.save("/tmp/v13_anime_poses_qa.png")
    print(f"Saved /tmp/v13_anime_poses_qa.png ({comb.size})")

    # Clean web showcase plate for parent previews directory!
    showcase_dir = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/35a0eb5b-dca3-4ebf-8927-6f6312c8e5f0/previews"
    os.makedirs(showcase_dir, exist_ok=True)
    showcase_items = [
        ("Lucario - Aura Sphere (2-Arm Anime Cup & Thrust, ZERO 3-Hand!)", saved["pf_pose_lucario_aurasphere.png"], 2),
        ("Mega Gardevoir - Moonblast (2-Arm Raised Lunar Orb, ZERO 3-Hand!)", saved["pf_pose_gardevoir_moonblast.png"], 2),
        ("Garchomp - Iron Head (Steel 2x SE vs Fairy Mega Gardevoir!)", saved["pf_pose_garchomp_ironhead.png"], 2),
        ("Gallade - Night Slash + Sacred Sword (2x SE vs Chandelure & Houndoom!)", saved["pf_pose_gallade_twinblades.png"], 2),
        ("Trevenant - Wood Hammer & Protect (Ch09 Rowan Unmasking)", saved["pf_pose_trevenant_woodhammer.png"], 2),
        ("Sakuga v4 Move VFX (Sacred Sword / Night Slash / Origin Pulse / Mirror Coat / Freeze-Dry)", saved["pf_vfx_sakuga_v4_moves.png"], 2),
    ]
    sw = 1120
    sh = 64 + sum(im.height * sc + 38 for _, im, sc in showcase_items) + 16
    plate = Image.new("RGBA", (sw, sh), (14, 18, 30, 255))
    dp = ImageDraw.Draw(plate)
    dp.rectangle([0, 0, sw, 52], fill=(24, 30, 48, 255))
    dp.line([(0, 52), (sw, 52)], fill=(96, 178, 255, 255), width=2)
    dp.text((22, 16), "POKEMON PRISMFALL - SAKUGA v4 ANIME MOVE POSES & TYPE-CHART VERIFIED VFX SHOWCASE", fill=(255, 232, 148, 255))
    yc = 64
    for title, im, sc in showcase_items:
        rh = im.height * sc + 30
        dp.rectangle([16, yc, sw - 16, yc + rh], fill=(28, 34, 52, 255), outline=(76, 94, 132, 255))
        dp.text((28, yc + 6), title, fill=(215, 236, 255, 255))
        plate.alpha_composite(im.resize((im.width * sc, im.height * sc), Image.NEAREST), (28, yc + 24))
        yc += rh + 8
    showcase_path = os.path.join(showcase_dir, "v13_anime_moves_showcase.png")
    plate.save(showcase_path)
    print(f"Saved showcase plate: {showcase_path} ({plate.size})")


if __name__ == "__main__":
    main()
