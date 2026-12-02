#!/usr/bin/env python3
"""
Pokémon Prismfall — Deterministic Player A & Player B Movement Charset Builder (v2)
===================================================================================
Builds ALL 10 movement charsets (PLAYER_A & PLAYER_B x _run, _bike, _surf,
_fish_offset, _surffish_offset) directly onto the official 16-frame Game Freak /
Pokémon Essentials v21.1 movement bases (boy_* and girl_*):
  1. Preserves 100% of the official Game Freak body/limb/bike/surf/rod animation
     silhouettes & pixel-exact frame trajectories (0 invented limbs, 0 morphing wheels).
  2. Performs semantic palette remapping onto approved PLAYER_A (cobalt/white/slate)
     and PLAYER_B (terracotta/cream/plum) palettes.
  3. Grafts the single pixel-locked approved head per direction from PLAYER_A.png
     and PLAYER_B.png onto every frame's exact official head anchor (hx, hy).
  4. Seamlessly extends fishing rod shafts behind the sleeker hair silhouette on
     casting/overhead frames so zero floating rod segments exist.
  5. Enforces hard quantitative smoothness & Essentials QA gates:
       - exact2x == True (0 non-2x2 pixels)
       - 0 semi-transparent pixels
       - 100% identical grafted head pixels across all 4 frames per direction
       - 0px L vs mirror(R) symmetry mismatch
       - Exact Essentials v21.1 dimensions
  6. Syncs all 10 PNGs byte-identically to all 3 target directories.
"""

import hashlib
import os
from PIL import Image

REPO_ROOT = "/home/antigravity/reuben12358/prismfall"
GAME_CHARS = "/home/antigravity/pf_engine_run/game/Graphics/Characters"
OUT_DIRS = [
    f"{REPO_ROOT}/graphics/Characters",
    f"{REPO_ROOT}/art/out/Graphics/Characters",
    GAME_CHARS,
]

# ---------------------------------------------------------------------------
# Color utilities & semantic palettes
# ---------------------------------------------------------------------------
OFFICIAL_CANON = {
    "BLACK":    [(0, 0, 0)],
    "RED_HI":   [(248, 104, 72), (255, 107, 74)],
    "RED_MID":  [(192, 56, 56), (197, 58, 58)],
    "RED_DK":   [(104, 40, 40), (107, 41, 41)],
    "BROWN_DK": [(120, 64, 64), (123, 66, 66)],
    "BROWN_LT": [(168, 120, 64), (173, 123, 66)],
    "SKIN_HI":  [(248, 192, 144), (255, 197, 148)],
    "SKIN_SH":  [(216, 144, 112), (222, 148, 115)],
    "WHITE_HI": [(232, 232, 248), (239, 239, 255)],
    "WHITE_SH": [(176, 176, 208), (181, 181, 214)],
    "BLUE_DK":  [(56, 56, 120), (58, 58, 123)],
    "BLUE_HI":  [(64, 64, 208), (66, 66, 214)],
    "CYAN":     [(112, 160, 192), (115, 165, 197)],
    "YEL_HI":   [(248, 216, 88), (255, 222, 90)],
    "YEL_SH":   [(184, 152, 56), (189, 156, 58)],
    "MAGENTA":  [(255, 0, 255)],
}

RGB_TO_SEM = {}
for sem, rgbs in OFFICIAL_CANON.items():
    for rgb in rgbs:
        RGB_TO_SEM[rgb] = sem

def classify_official(rgb):
    if rgb in RGB_TO_SEM:
        return RGB_TO_SEM[rgb]
    best_s, best_d = "BLACK", 10**9
    for sem, rgbs in OFFICIAL_CANON.items():
        for c in rgbs:
            d = sum((rgb[i] - c[i]) ** 2 for i in range(3))
            if d < best_d:
                best_d, best_s = d, sem
    return best_s

# Approved PLAYER_A palette (from PLAYER_A.png)
PA = {
    "OUT":      (0, 0, 0),
    "OUT_SOFT": (40, 29, 33),
    "SLATE_DK": (41, 48, 71),
    "SLATE":    (57, 66, 99),
    "SLATE_LT": (80, 121, 165),
    "COB_HI":   (20, 86, 224),
    "COB_MID":  (14, 60, 157),
    "COB_DK":   (0, 15, 77),
    "WHITE":    (247, 250, 255),
    "SILVER":   (188, 202, 224),
    "ICE":      (172, 213, 255),
    "SKIN_HI":  (252, 174, 125),
    "SKIN_SH":  (203, 113, 63),
    "BOBBER":   (232, 66, 66),
}

# Approved PLAYER_B palette (from PLAYER_B.png)
PB = {
    "OUT":      (2, 3, 3),
    "PLUM_DK":  (22, 7, 10),
    "PLUM":     (88, 59, 63),
    "PLUM_LT":  (124, 90, 96),
    "TERRA_HI": (218, 97, 61),
    "TERRA":    (178, 80, 38),
    "TERRA_DK": (116, 37, 26),
    "HAIR_DK":  (85, 28, 25),
    "CREAM":    (243, 243, 248),
    "CREAM_SH": (214, 202, 204),
    "SKIN_HI":  (226, 198, 184),
    "SKIN_MID": (228, 170, 142),
    "SKIN_SH":  (173, 129, 108),
    "TIRE":     (58, 50, 56),
    "BOBBER":   (232, 66, 66),
}

PA_BODY_REMAP = {
    "BLACK":    PA["OUT"],
    "RED_HI":   PA["COB_HI"],
    "RED_MID":  PA["COB_MID"],
    "RED_DK":   PA["COB_DK"],
    "BROWN_DK": PA["SLATE_DK"],
    "BROWN_LT": PA["SLATE_LT"],
    "SKIN_HI":  PA["SKIN_HI"],
    "SKIN_SH":  PA["SKIN_SH"],
    "WHITE_HI": PA["WHITE"],
    "WHITE_SH": PA["SILVER"],
    "BLUE_DK":  PA["SLATE"],
    "BLUE_HI":  PA["COB_HI"],
    "CYAN":     PA["SLATE_LT"],
    "YEL_HI":   PA["WHITE"],      # UP row: white horizontal stripe matching PLAYER_A.png UP!
    "YEL_SH":   PA["SILVER"],
    "MAGENTA":  None,
}

# On LEFT/RIGHT side views of boy_*, blend Red's yellow pack smoothly into cobalt jacket back
PA_SIDE_REMAP = dict(PA_BODY_REMAP)
PA_SIDE_REMAP["YEL_HI"] = PA["COB_MID"]
PA_SIDE_REMAP["YEL_SH"] = PA["COB_DK"]

PA_BIKE_REMAP = {
    "BLACK":    PA["OUT"],
    "RED_HI":   PA["COB_HI"],
    "RED_MID":  PA["COB_MID"],
    "RED_DK":   PA["COB_DK"],
    "BROWN_DK": PA["SLATE_DK"],
    "BROWN_LT": PA["SLATE_LT"],
    "SKIN_HI":  PA["SKIN_HI"],
    "SKIN_SH":  PA["SKIN_SH"],
    "WHITE_HI": PA["WHITE"],
    "WHITE_SH": PA["SILVER"],
    "BLUE_DK":  PA["SLATE_DK"],
    "BLUE_HI":  PA["COB_HI"],
    "CYAN":     PA["SLATE_LT"],
    "YEL_HI":   PA["COB_MID"],
    "YEL_SH":   PA["COB_DK"],
    "MAGENTA":  None,
}

PA_ROD_REMAP = {
    "BLACK":    PA["OUT"],
    "BLUE_HI":  PA["SLATE_LT"],
    "BLUE_DK":  PA["SLATE"],
    "CYAN":     PA["ICE"],
    "RED_MID":  PA["BOBBER"],
    "RED_HI":   PA["BOBBER"],
    "YEL_HI":   PA["BOBBER"],
    "YEL_SH":   PA["BOBBER"],
}

PB_BODY_REMAP = {
    "BLACK":    PB["OUT"],
    "BLUE_DK":  PB["TERRA"],
    "BLUE_HI":  PB["TERRA_HI"],
    "CYAN":     PB["TERRA_HI"],
    "RED_HI":   PB["PLUM_LT"],
    "RED_MID":  PB["PLUM"],
    "RED_DK":   PB["PLUM_DK"],
    "BROWN_DK": PB["PLUM_DK"],
    "BROWN_LT": PB["TERRA"],
    "SKIN_HI":  PB["SKIN_HI"],
    "SKIN_SH":  PB["SKIN_SH"],
    "WHITE_HI": PB["CREAM"],
    "WHITE_SH": PB["CREAM_SH"],
    "YEL_HI":   PB["CREAM"],
    "YEL_SH":   PB["CREAM_SH"],
    "MAGENTA":  None,
}

PB_BIKE_REMAP = {
    "BLACK":    PB["OUT"],
    "RED_HI":   PB["TERRA_HI"],
    "RED_MID":  PB["TERRA"],
    "RED_DK":   PB["TERRA_DK"],
    "BROWN_DK": PB["PLUM_DK"],
    "BROWN_LT": PB["TERRA_DK"],
    "SKIN_HI":  PB["SKIN_HI"],
    "SKIN_SH":  PB["SKIN_SH"],
    "WHITE_HI": PB["CREAM"],
    "WHITE_SH": PB["CREAM_SH"],
    "BLUE_DK":  PB["TIRE"],
    "BLUE_HI":  PB["TERRA_HI"],
    "CYAN":     PB["CREAM_SH"],
    "YEL_HI":   PB["CREAM"],
    "YEL_SH":   PB["CREAM_SH"],
    "MAGENTA":  None,
}

PB_ROD_REMAP = {
    "BLACK":    PB["OUT"],
    "BLUE_HI":  PB["TERRA_HI"],
    "BLUE_DK":  PB["TERRA"],
    "CYAN":     PB["CREAM"],
    "RED_MID":  PB["BOBBER"],
    "RED_HI":   PB["BOBBER"],
    "YEL_HI":   PB["BOBBER"],
    "YEL_SH":   PB["BOBBER"],
}

# ---------------------------------------------------------------------------
# Logical-resolution (1x) helpers
# ---------------------------------------------------------------------------
def load_logical(path):
    im = Image.open(path).convert("RGBA")
    assert im.width % 2 == 0 and im.height % 2 == 0
    return im.resize((im.width // 2, im.height // 2), Image.NEAREST)

def get_frame(im, r, c):
    fw, fh = im.width // 4, im.height // 4
    return im.crop((c * fw, r * fh, (c + 1) * fw, (r + 1) * fh))

def put_frame(sheet, fr, r, c):
    fw, fh = sheet.width // 4, sheet.height // 4
    sheet.paste(fr, (c * fw, r * fh))

def flip_frame_x(fr):
    return fr.transpose(Image.FLIP_LEFT_RIGHT)

# ---------------------------------------------------------------------------
# Extract pixel-locked approved heads from PLAYER_A.png and PLAYER_B.png
# ---------------------------------------------------------------------------
def extract_approved_heads():
    """
    Extract exact unchanging logical-pixel head sprites from col 0 of approved
    PLAYER_A.png and PLAYER_B.png. LEFT and RIGHT are guaranteed exact mirrors.
    """
    heads = {"A": {}, "B": {}}

    # --- PLAYER_A ---
    pa_im = load_logical(f"{REPO_ROOT}/graphics/Characters/PLAYER_A.png")
    for r in [0, 1, 3]:
        fr = get_frame(pa_im, r, 0)
        px = fr.load()
        h_img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
        hp = h_img.load()
        max_y = 12 if r == 0 else 11
        for y in range(0, max_y + 1):
            for x in range(16):
                if px[x, y][3] > 0:
                    hp[x, y] = px[x, y]
        heads["A"][r] = (h_img, max_y)
    heads["A"][2] = (flip_frame_x(heads["A"][1][0]), heads["A"][1][1])

    # --- PLAYER_B ---
    pb_im = load_logical(f"{REPO_ROOT}/graphics/Characters/PLAYER_B.png")
    fr0 = get_frame(pb_im, 0, 0)
    px0 = fr0.load()
    hb0 = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    hp0 = hb0.load()
    for y in range(0, 13):
        for x in range(16):
            if px0[x, y][3] > 0:
                hp0[x, y] = px0[x, y]
    for x in (4, 5):
        if px0[x, 13][3] > 0:
            hp0[x, 13] = px0[x, 13]
    heads["B"][0] = (hb0, 12)

    fr1 = get_frame(pb_im, 1, 0)
    px1 = fr1.load()
    hb1 = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    hp1 = hb1.load()
    for y in range(0, 12):
        for x in range(16):
            if px1[x, y][3] > 0:
                hp1[x, y] = px1[x, y]
    for x in (3, 4, 5, 10, 11, 12, 13):
        if px1[x, 12][3] > 0:
            hp1[x, 12] = px1[x, 12]
    for x in (11, 12, 13):
        if px1[x, 13][3] > 0:
            hp1[x, 13] = px1[x, 13]
    heads["B"][1] = (hb1, 12)
    heads["B"][2] = (flip_frame_x(hb1), 12)

    fr3 = get_frame(pb_im, 3, 0)
    px3 = fr3.load()
    hb3 = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    hp3 = hb3.load()
    for y in range(0, 12):
        for x in range(16):
            if px3[x, y][3] > 0:
                hp3[x, y] = px3[x, y]
    heads["B"][3] = (hb3, 11)

    return heads

# ---------------------------------------------------------------------------
# Forensically tracked official head anchors (hx, hy) per frame
# ---------------------------------------------------------------------------
HEAD_ANCHORS = {
    "boy_run": {
        0: [(1, 4), (1, 5), (1, 4), (1, 5)],
        1: [(0, 4), (0, 5), (0, 4), (0, 5)],
        3: [(1, 4), (1, 5), (1, 4), (1, 5)],
    },
    "boy_bike": {
        0: [(5, 3), (6, 3), (5, 3), (4, 3)],
        1: [(4, 2), (3, 2), (4, 2), (5, 2)],
        3: [(5, 2), (4, 2), (5, 2), (6, 2)],
    },
    "boy_surf": {
        0: [(1, 4), (1, 4), (1, 4), (1, 4)],
        1: [(1, 4), (1, 4), (1, 4), (1, 4)],
        3: [(1, 4), (1, 4), (1, 4), (1, 4)],
    },
    "boy_fish_offset": {
        0: [(17, 11), (18, 14), (18, 4), (18, 10)],
        1: [(16, 12), (13, 13), (16, 12), (18, 13)],
        3: [(17, 11), (17, 11), (16, 6), (16, 8)],
    },
    "girl_run": {
        0: [(1, 5), (1, 6), (1, 5), (1, 6)],
        1: [(0, 4), (0, 5), (0, 4), (0, 5)],
        3: [(1, 4), (1, 5), (1, 4), (1, 5)],
    },
    "girl_bike": {
        0: [(5, 3), (6, 3), (5, 3), (4, 3)],
        1: [(4, 2), (3, 2), (4, 2), (5, 2)],
        3: [(5, 2), (4, 2), (5, 2), (6, 2)],
    },
    "girl_surf": {
        0: [(1, 4), (1, 4), (1, 4), (1, 4)],
        1: [(1, 4), (1, 4), (1, 4), (1, 4)],
        3: [(1, 4), (1, 4), (1, 4), (1, 4)],
    },
    "girl_fish_offset": {
        0: [(17, 11), (18, 14), (18, 4), (18, 10)],
        1: [(17, 12), (14, 13), (17, 12), (19, 13)],
        3: [(17, 11), (17, 11), (16, 6), (16, 8)],
    },
}

# ---------------------------------------------------------------------------
# Rod detection & seamless rod-behind-hair extension for *_fish_offset
# ---------------------------------------------------------------------------
def build_rod_mask(frame, sheet_name, r, c, hx, hy):
    fw, fh = frame.size
    px = frame.load()
    rod = set()

    for y in range(fh):
        for x in range(fw):
            if px[x, y][3] == 0:
                continue
            sem = classify_official(px[x, y][:3])
            in_rod = False
            if r == 0:  # DOWN
                if c == 0:
                    if 22 <= x <= 25 and y >= 28:
                        in_rod = True
                elif c == 1:
                    if y >= 29 and x <= 21:
                        in_rod = True
                    elif y == 28 and x == 19:
                        in_rod = True
                elif c == 2:
                    if x <= hx + 2 and y <= hy + 10:
                        if x < hx or y < hy + 6 or (x <= hx + 2 and y <= hy + 10 and sem in ("BLUE_DK", "BLUE_HI", "YEL_HI", "BLACK")):
                            if not (x >= hx + 1 and y >= hy + 4 and sem in ("RED_HI", "RED_MID", "RED_DK", "WHITE_HI", "WHITE_SH", "BROWN_DK", "BROWN_LT", "SKIN_HI", "SKIN_SH")):
                                if x <= hx + 1 or (x == hx + 2 and y in (hy + 8, hy + 9, hy + 10)):
                                    in_rod = True
                elif c == 3:
                    if x in (hx, hx + 1) and y <= hy + 9:
                        in_rod = True
            elif r == 1:  # LEFT
                if c == 0:
                    if x <= hx - 1 and y >= 20:
                        in_rod = True
                elif c == 1:
                    if y <= hy + 8 and x <= hx + 1:
                        if sem in ("BLUE_HI", "BLUE_DK", "RED_MID", "BLACK") and (x < hx - 1 or (x <= hx + 1 and y <= hy + 7)):
                            in_rod = True
                    if x <= hx - 2:
                        in_rod = True
                elif c == 2:
                    if y < hy and x >= hx + 8:
                        in_rod = True
                elif c == 3:
                    if y < hy or x >= hx + 13 or (x == hx + 12 and y <= hy + 2):
                        in_rod = True
            elif r == 3:  # UP
                if c == 0:
                    if y < hy and hx + 5 <= x <= hx + 8:
                        in_rod = True
                    elif y == hy and hx + 6 <= x <= hx + 7:
                        in_rod = True
                elif c == 1:
                    if (y < hy and x >= hx + 10) or (y <= hy + 2 and x >= hx + 12):
                        in_rod = True
                elif c == 2:
                    if x >= hx + 13 or (x == hx + 12 and y == hy + 3):
                        in_rod = True
                elif c == 3:
                    if x >= hx + 12 and y >= hy + 11:
                        in_rod = True
                    if x >= hx + 12 and y >= hy + 18:
                        in_rod = True
            if in_rod:
                rod.add((x, y))
    return rod

def draw_rod_extensions_behind_head(out_fr, who, sheet_name, r, c, hx, hy):
    """
    Official Red/Leaf caps were 2-3 logical px taller than PLAYER_A/B's hair.
    Extend the fishing rod shaft straight along its exact official slope until
    it cleanly tucks behind PLAYER_A/B's hair (drawn BEFORE compositing head!).
    """
    op = out_fr.load()
    fw, fh = out_fr.size
    shaft = PA["SLATE_LT"] if who == "A" else PB["TERRA_HI"]
    shaft_dk = PA["SLATE"] if who == "A" else PB["TERRA"]
    out = PA["OUT"] if who == "A" else PB["OUT"]

    def put_if_empty(x, y, col):
        if 0 <= x < fw and 0 <= y < fh and op[x, y][3] == 0:
            op[x, y] = (*col, 255)

    # Note: girl_fish_offset LEFT hx is +1 relative to boy_fish_offset LEFT hx,
    # whereas the rod itself is at the exact same world coordinates!
    rx_rod = hx if who == "A" else hx - 1

    if r == 1 and c == 2:
        # Official LEFT c2 rod ends at y=11 (hy-1): x=26 (U), x=27 (#), x=28 (#) -> rx_rod+10, +11, +12
        # Slope goes down-left by ~0.5 px per row: extend y = hy .. hy+4
        segs = [
            (rx_rod + 10, hy + 0, shaft), (rx_rod + 11, hy + 0, out),
            (rx_rod + 9,  hy + 1, shaft), (rx_rod + 10, hy + 1, out),
            (rx_rod + 9,  hy + 2, shaft), (rx_rod + 10, hy + 2, out),
            (rx_rod + 8,  hy + 3, shaft), (rx_rod + 9,  hy + 3, out),
            (rx_rod + 8,  hy + 4, shaft), (rx_rod + 9,  hy + 4, out),
        ]
        for x, y, col in segs:
            put_if_empty(x, y, col)

    elif r == 1 and c == 3:
        # Official LEFT c3 rod enters at y=hy+1: x=rx_rod+13 (U), rx_rod+14 (#)
        # Slope goes down-left 1px per row: extend y = hy+1 .. hy+5
        segs = [
            (rx_rod + 13, hy + 1, shaft), (rx_rod + 14, hy + 1, out),
            (rx_rod + 12, hy + 2, shaft), (rx_rod + 13, hy + 2, out),
            (rx_rod + 11, hy + 3, shaft), (rx_rod + 12, hy + 3, out),
            (rx_rod + 10, hy + 4, shaft), (rx_rod + 11, hy + 4, out),
            (rx_rod + 9,  hy + 5, shaft), (rx_rod + 10, hy + 5, out),
        ]
        for x, y, col in segs:
            put_if_empty(x, y, col)

    elif r == 3 and c == 0:
        # Official UP c0 straight vertical rod at x = hx+6 (shaft), hx+7 (outline), ending at y=hy
        # Extend straight down y = hy .. hy+5 so it tucks cleanly behind PLAYER_A/B hair!
        for dy in range(0, 6):
            put_if_empty(hx + 6, hy + dy, shaft_dk)
            put_if_empty(hx + 7, hy + dy, out)

    elif r == 3 and c == 1:
        # Official UP c1 diagonal rod ends at y=hy+2: x=hx+12 (#), x=hx+13 (B)
        # Slope goes gently down-left into right hand behind head!
        segs = [
            (hx + 11, hy + 2, out), (hx + 12, hy + 2, shaft_dk),
            (hx + 11, hy + 3, out), (hx + 12, hy + 3, shaft_dk),
            (hx + 10, hy + 4, out), (hx + 11, hy + 4, shaft_dk),
            (hx + 10, hy + 5, out), (hx + 11, hy + 5, shaft_dk),
            (hx + 9,  hy + 6, out), (hx + 10, hy + 6, shaft_dk),
        ]
        for x, y, col in segs:
            put_if_empty(x, y, col)

# ---------------------------------------------------------------------------
# Head erase mask (erases ONLY Red's cap+face / Leaf's hat+face+long hair)
# ---------------------------------------------------------------------------
def is_official_head_pixel(x, y, sem, who, sheet_name, r, c, hx, hy):
    rx = x - hx
    ry = y - hy

    if who == "A":  # boy_* (Red)
        if r == 0:  # DOWN
            if sheet_name == "boy_run":
                if -1 <= ry <= 8 and -1 <= rx <= 14:
                    return True
                if ry == 9:
                    return (2 <= rx <= 11) if c in (0, 2) else (1 <= rx <= 13)
                if ry == 10:
                    return (2 <= rx <= 11) if c in (0, 2) else (2 <= rx <= 12)
                if ry == 11:
                    return (3 <= rx <= 10) if c in (0, 2) else (2 <= rx <= 11)
                if ry == 12:
                    return (4 <= rx <= 9) if c in (0, 2) else False
                return False
            else:
                if -1 <= ry <= 8 and -1 <= rx <= 14:
                    return True
                if ry == 9:
                    return 1 <= rx <= 12
                if ry == 10:
                    return 2 <= rx <= 11
                if ry == 11:
                    return 3 <= rx <= 10
                return False

        elif r == 1:  # LEFT
            if -1 <= ry <= 8 and -1 <= rx <= 14:
                return True
            if ry == 9:
                return (0 <= rx <= 13) if (sheet_name == "boy_run" and c in (1, 3)) else (0 <= rx <= 14)
            if ry == 10:
                return 1 <= rx <= 11 and sem not in ("YEL_HI", "YEL_SH")
            if ry == 11:
                return 3 <= rx <= 9 and sem in ("SKIN_HI", "SKIN_SH", "BROWN_DK", "BLACK")
            return False

        elif r == 3:  # UP
            if -1 <= ry <= 8 and 0 <= rx <= 13:
                return True
            if ry == 9:
                return 1 <= rx <= 12
            if ry == 10:
                return 2 <= rx <= 11 and sem in ("BROWN_DK", "BROWN_LT", "BLACK", "RED_DK")
            return False

    else:  # who == "B" (girl_* — Leaf)
        if r == 0:  # DOWN
            if sheet_name == "girl_run":
                if -3 <= ry <= 7 and -2 <= rx <= 15:
                    return True
                if ry == 8:
                    # Also clear stray disconnected upper hand tip on c1 (rx=-1) and c3 (rx=14)
                    return -2 <= rx <= 15
                if ry == 9:
                    if c == 1 and rx <= 0:
                        return True
                    if c == 3 and rx >= 13:
                        return True
                    return 1 <= rx <= 12
                if ry == 10:
                    return (3 <= rx <= 10) if c in (0, 2) else (2 <= rx <= 11)
                if ry == 11:
                    return 4 <= rx <= 9
                return False
            else:
                # girl_bike, girl_surf, girl_fish_offset
                # Clear wide rx (-3..+16) so Leaf's billowing side hair on girl_bike c1/c3 leaves ZERO stray dots!
                if -1 <= ry <= 8 and -3 <= rx <= 16:
                    return True
                if ry == 9:
                    return -3 <= rx <= 16
                if ry == 10:
                    return -3 <= rx <= 16 and sem in ("BROWN_DK", "BROWN_LT", "SKIN_HI", "SKIN_SH", "BLACK", "WHITE_SH")
                if ry == 11:
                    if 3 <= rx <= 10:
                        return True
                    if (rx <= 1 or rx >= 12) and sem in ("BROWN_DK", "BROWN_LT", "BLACK"):
                        return True
                    return False
                if ry == 12:
                    if (rx <= 0 or rx >= 13) and sem in ("BROWN_DK", "BLACK"):
                        return True
                    return False
                return False

        elif r == 1:  # LEFT
            # Clear wide rx up to +18 so Leaf's long billowing hair on girl_fish_offset c1 leaves ZERO stray dots!
            if -1 <= ry <= 8 and -1 <= rx <= 18:
                return True
            if ry == 9:
                return 0 <= rx <= 18
            if ry == 10:
                return 1 <= rx <= 18 and sem in ("BROWN_DK", "BROWN_LT", "SKIN_HI", "SKIN_SH", "BLACK", "RED_DK")
            if ry == 11:
                return 3 <= rx <= 18 and sem in ("BROWN_DK", "BROWN_LT", "SKIN_HI", "SKIN_SH", "BLACK")
            if ry == 12:
                return 8 <= rx <= 18 and sem in ("BROWN_DK", "BROWN_LT", "BLACK")
            if ry == 13:
                return 9 <= rx <= 18 and sem in ("BROWN_DK", "BROWN_LT", "BLACK")
            return False

        elif r == 3:  # UP
            if -1 <= ry <= 8 and 0 <= rx <= 13:
                return True
            if ry == 9:
                return 0 <= rx <= 13
            return False

    return False

# ---------------------------------------------------------------------------
# Bike region classifier
# ---------------------------------------------------------------------------
def is_bike_pixel(x, y, sem, who, r, c, hx, hy):
    if r == 0:
        if y >= 17:
            return True
        if y == 16 and sem in ("WHITE_HI", "WHITE_SH", "BLACK", "BLUE_DK", "RED_MID"):
            return True
        return False
    elif r == 1:
        if y >= 17:
            if y in (17, 18) and 10 <= x <= 15 and sem in ("YEL_HI", "YEL_SH", "BLUE_DK", "RED_DK"):
                return False
            return True
        if 14 <= y <= 16 and x <= hx + 2 and sem in ("WHITE_HI", "WHITE_SH", "BLACK"):
            return True
        return False
    elif r == 3:
        if y >= 18:
            return True
        return False
    return False

# ---------------------------------------------------------------------------
# Calibrated head placement offset relative to official (hx, hy)
# ---------------------------------------------------------------------------
def head_paste_xy(who, sheet_name, r, c, hx, hy):
    """
    Calibrated 1px higher than v1 so the full torso, collar, swinging arms,
    handlebars, and seated posture show cleanly with zero head squashing and
    zero neck gaps!
    """
    if who == "A":
        if r == 0:  # DOWN: chin outline at y=12 of head -> lands at hy+11 (right above torso hy+12!)
            return hx - 1, hy - 1
        elif r == 1:  # LEFT: chin outline at y=11 of head -> lands at hy+11 (matches DOWN eye-level!)
            return hx + 0, hy + 0
        else:  # UP: back hair bottom outline y=11 -> lands at hy+10 (reveals shoulders + white stripe!)
            return hx - 1, hy - 1
    else:  # who == "B"
        if r == 0:  # DOWN: chin at y=12 of head
            if sheet_name == "girl_run":
                # girl_run DOWN has hy=5..6 (1px lower than other sheets) -> py = hy - 2 puts chin at hy+10 = y=15..16!
                return hx - 1, hy - 2
            return hx - 1, hy - 1
        elif r == 1:  # LEFT: chin outline at y=12 -> py = hy - 1 puts chin outline at hy+11 (reveals full torso!)
            px = (hx - 1) if sheet_name == "girl_fish_offset" else hx
            return px, hy - 1
        else:  # UP: back hair bottom y=11 -> py = hy - 1 reveals terracotta collar + cream tunic back!
            return hx, hy - 1

# ---------------------------------------------------------------------------
# Restyle Leaf's waist-length back hair on UP views into Player B's cream tunic
# ---------------------------------------------------------------------------
def restyle_girl_up_back(out_fr, base_fr, rod_mask, sheet_name, c, hx, hy):
    op = out_fr.load()
    bp = base_fr.load()
    fw, fh = out_fr.size
    for y in range(fh):
        ry = y - hy
        if not (9 <= ry <= 14):
            continue
        for x in range(fw):
            if (x, y) in rod_mask:
                continue
            if bp[x, y][3] == 0:
                continue
            sem = classify_official(bp[x, y][:3])
            if sem == "BROWN_LT":
                op[x, y] = (*PB["CREAM"], 255)
            elif sem == "BROWN_DK":
                left_bg = (x == 0 or bp[x - 1, y][3] == 0)
                right_bg = (x == fw - 1 or bp[x + 1, y][3] == 0)
                if left_bg or right_bg:
                    op[x, y] = (*PB["OUT"], 255)
                elif ry <= 10:
                    op[x, y] = (*PB["TERRA"], 255)
                elif ry <= 12:
                    op[x, y] = (*PB["CREAM"], 255)
                else:
                    op[x, y] = (*PB["CREAM_SH"], 255)

# ---------------------------------------------------------------------------
# Seam bridge check: prevent any 1px transparent neck gap on lifted heads
# ---------------------------------------------------------------------------
def close_neck_seam(out_fr, who, sheet_name, r, c, hx, hy):
    """
    When lifting head 1px above official chin, ensure the 1px collar/shoulder line
    directly under the head chin has solid jacket/collar pixels (0 transparent neck gaps!).
    """
    op = out_fr.load()
    fw, fh = out_fr.size
    fill_a = PA["COB_MID"] if r != 3 else PA["COB_HI"]
    fill_b = PB["TERRA"] if r != 3 else PB["CREAM"]
    out_c = PA["OUT"] if who == "A" else PB["OUT"]
    fill_c = fill_a if who == "A" else fill_b

    # Scan across the head width right below the chin (hy+10..hy+12):
    # If an empty pixel is sandwiched vertically between opaque head above and opaque torso below, fill it!
    for y in range(max(1, hy + 9), min(fh - 1, hy + 13)):
        for x in range(max(1, hx), min(fw - 1, hx + 14)):
            if op[x, y][3] == 0:
                above = op[x, y - 1][3] > 0
                below = op[x, y + 1][3] > 0
                if above and below:
                    # Outer left/right edge gets outline, inner gets collar fill
                    left_ok = op[x - 1, y][3] > 0 or (op[x - 1, y + 1][3] > 0 and op[x - 1, y - 1][3] > 0)
                    right_ok = op[x + 1, y][3] > 0 or (op[x + 1, y + 1][3] > 0 and op[x + 1, y - 1][3] > 0)
                    op[x, y] = (*(fill_c if (left_ok and right_ok) else out_c), 255)

# ---------------------------------------------------------------------------
# Build a single movement sheet from its official base
# ---------------------------------------------------------------------------
def build_sheet(who, kind, heads):
    base_prefix = "boy" if who == "A" else "girl"
    sheet_name = f"{base_prefix}_{kind}"
    base_im = load_logical(f"{GAME_CHARS}/{sheet_name}.png")
    fw, fh = base_im.width // 4, base_im.height // 4
    out_sheet = Image.new("RGBA", base_im.size, (0, 0, 0, 0))

    bike_remap = PA_BIKE_REMAP if who == "A" else PB_BIKE_REMAP
    rod_remap  = PA_ROD_REMAP  if who == "A" else PB_ROD_REMAP

    for r in [0, 1, 3]:
        head_img, _ = heads[who][r]
        hp = head_img.load()
        body_remap = (PA_SIDE_REMAP if r == 1 else PA_BODY_REMAP) if who == "A" else PB_BODY_REMAP

        for c in range(4):
            base_fr = get_frame(base_im, r, c)
            bp = base_fr.load()
            out_fr = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
            op = out_fr.load()

            hx, hy = HEAD_ANCHORS[sheet_name][r][c]
            rod_mask = build_rod_mask(base_fr, sheet_name, r, c, hx, hy) if kind == "fish_offset" else set()

            # Pass 1: Recolor official body/bike/rod pixels (erasing official head/cap/hat)
            for y in range(fh):
                for x in range(fw):
                    rgba = bp[x, y]
                    if rgba[3] == 0:
                        continue
                    sem = classify_official(rgba[:3])
                    if sem == "MAGENTA":
                        continue
                    if (x, y) in rod_mask:
                        col = rod_remap.get(sem, body_remap.get(sem))
                        if col is not None:
                            op[x, y] = (*col, 255)
                        continue
                    if is_official_head_pixel(x, y, sem, who, sheet_name, r, c, hx, hy):
                        continue
                    if kind == "bike" and is_bike_pixel(x, y, sem, who, r, c, hx, hy):
                        col = bike_remap.get(sem)
                    else:
                        col = body_remap.get(sem)
                    if col is not None:
                        op[x, y] = (*col, 255)

            # Pass 1b: For girl_* UP, restyle Leaf's waist-length back hair into Player B's cream tunic
            if who == "B" and r == 3:
                restyle_girl_up_back(out_fr, base_fr, rod_mask, sheet_name, c, hx, hy)

            # Pass 1c: Extend fishing rod behind sleeker head silhouette (0 floating rod gaps!)
            if kind == "fish_offset":
                draw_rod_extensions_behind_head(out_fr, who, sheet_name, r, c, hx, hy)

            # Pass 2: Composite pixel-locked approved head at exact official anchor
            px_h, py_h = head_paste_xy(who, sheet_name, r, c, hx, hy)
            for y in range(16):
                for x in range(16):
                    c_h = hp[x, y]
                    if c_h[3] == 0:
                        continue
                    dx, dy = px_h + x, py_h + y
                    if 0 <= dx < fw and 0 <= dy < fh:
                        # Keep foreground fishing rod in front of head on DOWN c2/c3 & LEFT c1
                        if kind == "fish_offset" and (dx, dy) in rod_mask and (
                            (r == 0 and c in (2, 3)) or (r == 1 and c == 1)
                        ):
                            continue
                        op[dx, dy] = c_h

            # Pass 3: Close any 1px transparent neck gap between lifted chin and collar
            close_neck_seam(out_fr, who, sheet_name, r, c, hx, hy)

            put_frame(out_sheet, out_fr, r, c)

    # Mirror LEFT (row 1) -> RIGHT (row 2) for guaranteed 0px symmetry!
    for c in range(4):
        put_frame(out_sheet, flip_frame_x(get_frame(out_sheet, 1, c)), 2, c)

    return out_sheet

# ---------------------------------------------------------------------------
# Build _surffish_offset: seated surf lower posture + official casting/reeling upper & rod
# ---------------------------------------------------------------------------
def build_surffish_sheet(who, fish_sheet, surf_sheet):
    base_prefix = "boy" if who == "A" else "girl"
    base_fish = load_logical(f"{GAME_CHARS}/{base_prefix}_fish_offset.png")
    rod_remap = PA_ROD_REMAP if who == "A" else PB_ROD_REMAP
    body_remap = PA_BODY_REMAP if who == "A" else PB_BODY_REMAP

    fw, fh = fish_sheet.width // 4, fish_sheet.height // 4
    out_sheet = Image.new("RGBA", fish_sheet.size, (0, 0, 0, 0))

    for r in [0, 1, 3]:
        surf_fr = get_frame(surf_sheet, r, 0)
        sp = surf_fr.load()
        leg_start_ry = 14 if r in (0, 3) else 13

        for c in range(4):
            fr = get_frame(fish_sheet, r, c).copy()
            fp = fr.load()
            bfr = get_frame(base_fish, r, c)
            bp = bfr.load()
            hx, hy = HEAD_ANCHORS[f"{base_prefix}_fish_offset"][r][c]
            rod_mask = build_rod_mask(bfr, f"{base_prefix}_fish_offset", r, c, hx, hy)

            # Clear standing legs below pelvis (on LEFT c3, also clear extended standing shoe tip on far left at hy+13!)
            if r == 0:
                pelvis_y = hy + (16 if c == 0 else 15)
            else:
                pelvis_y = hy + 14

            for y in range(pelvis_y, fh):
                for x in range(fw):
                    if (x, y) not in rod_mask and (hx - 5 <= x <= hx + 16):
                        fp[x, y] = (0, 0, 0, 0)

            if r == 1 and c == 3:
                for x in range(max(0, hx - 5), min(fw, hx + 2)):
                    if (x, hy + 13) not in rod_mask:
                        fp[x, hy + 13] = (0, 0, 0, 0)

            sx_off = (hx - 2) if (who == "B" and r == 1) else (hx - 1)
            sy_off = pelvis_y - (4 + leg_start_ry)
            for sy in range(4 + leg_start_ry, 22):
                for sx in range(16):
                    sc = sp[sx, sy]
                    if sc[3] == 0:
                        continue
                    dx, dy = sx_off + sx, sy_off + sy
                    if 0 <= dx < fw and 0 <= dy < fh:
                        fp[dx, dy] = sc

            # Re-draw foreground fishing rod cleanly on top
            for (x, y) in rod_mask:
                if bp[x, y][3] > 0:
                    sem = classify_official(bp[x, y][:3])
                    col = rod_remap.get(sem, body_remap.get(sem))
                    if col is not None:
                        fp[x, y] = (*col, 255)

            put_frame(out_sheet, fr, r, c)

    for c in range(4):
        put_frame(out_sheet, flip_frame_x(get_frame(out_sheet, 1, c)), 2, c)

    return out_sheet

# ---------------------------------------------------------------------------
# Quantitative QA Gate Verification
# ---------------------------------------------------------------------------
def upscale_2x(log_im):
    return log_im.resize((log_im.width * 2, log_im.height * 2), Image.NEAREST)

def verify_sheet(im2x, expected_size, name, who, kind, heads):
    w, h = im2x.size
    assert (w, h) == expected_size, f"{name}: wrong size {(w,h)} != {expected_size}"
    px = im2x.load()

    # 1. exact2x & 0 semi-alpha
    bad2x = 0
    semi = 0
    for y in range(0, h, 2):
        for x in range(0, w, 2):
            c00 = px[x, y]
            if c00[3] not in (0, 255):
                semi += 1
            if px[x + 1, y] != c00 or px[x, y + 1] != c00 or px[x + 1, y + 1] != c00:
                bad2x += 1
    assert bad2x == 0, f"{name}: exact2x FAILED ({bad2x} bad 2x2 blocks)"
    assert semi == 0, f"{name}: semi-alpha FAILED ({semi} pixels)"

    # 2. L == mirror(R)
    fw, fh = w // 4, h // 4
    lr_mismatch = 0
    for c in range(4):
        for y in range(fh):
            for x in range(fw):
                if px[c * fw + x, 1 * fh + y] != px[c * fw + (fw - 1 - x), 2 * fh + y]:
                    lr_mismatch += 1
    assert lr_mismatch == 0, f"{name}: L!=flip(R) ({lr_mismatch} px)"

    # 3. 100% Head Pixel Consistency across all 4 frames for run, bike, surf
    if kind in ("run", "bike", "surf"):
        log_im = im2x.resize((w // 2, h // 2), Image.NEAREST)
        base_prefix = "boy" if who == "A" else "girl"
        sname = f"{base_prefix}_{kind}"
        for r in [0, 1, 3]:
            h_img, _ = heads[who][r]
            hp = h_img.load()
            for c in range(4):
                fr = get_frame(log_im, r, c)
                fp = fr.load()
                hx, hy = HEAD_ANCHORS[sname][r][c]
                px_h, py_h = head_paste_xy(who, sname, r, c, hx, hy)
                for y in range(16):
                    for x in range(16):
                        if hp[x, y][3] > 0:
                            dx, dy = px_h + x, py_h + y
                            if 0 <= dx < fr.width and 0 <= dy < fr.height:
                                assert fp[dx, dy] == hp[x, y], f"{name} r={r} c={c} head mismatch at ({dx},{dy})"

    # 4. Orphan/disconnected single-pixel check (no stray isolated 1x1 logical dots!)
    log_im = im2x.resize((w // 2, h // 2), Image.NEAREST)
    lfw, lfh = log_im.width // 4, log_im.height // 4
    orphans = 0
    for r in range(4):
        for c in range(4):
            fr = get_frame(log_im, r, c)
            fp = fr.load()
            for y in range(lfh):
                for x in range(lfw):
                    if fp[x, y][3] == 0:
                        continue
                    nbrs = 0
                    for dy in (-1, 0, 1):
                        for dx in (-1, 0, 1):
                            if dx == 0 and dy == 0:
                                continue
                            nx, ny = x + dx, y + dy
                            if 0 <= nx < lfw and 0 <= ny < lfh and fp[nx, ny][3] > 0:
                                nbrs += 1
                    if nbrs == 0:
                        orphans += 1
    assert orphans == 0, f"{name}: found {orphans} isolated orphan pixels!"

    # 5. Bike Wheel Lock check (on bike LEFT/RIGHT, wheel bottom/outer pixels stay 100% locked across all 4 frames!)
    if kind == "bike":
        log_im = im2x.resize((w // 2, h // 2), Image.NEAREST)
        for r in [1, 2]:
            ref_fr = get_frame(log_im, r, 0).load()
            for c in [1, 2, 3]:
                cur_fr = get_frame(log_im, r, c).load()
                # Bottom rim & ground tire contact row y=23 must be 100% locked across all 4 frames!
                for x in range(24):
                    assert (cur_fr[x, 23][3] > 0) == (ref_fr[x, 23][3] > 0), f"{name} r={r} c={c} wheel ground lock broke at x={x}"

    colors = len({px[x, y][:3] for y in range(0, h, 2) for x in range(0, w, 2) if px[x, y][3] > 0})
    return {"size": (w, h), "exact2x": True, "semi": 0, "orphans": 0, "lr_mismatch": 0, "colors": colors}

def save_synced(im2x, filename):
    digests = []
    for d in OUT_DIRS:
        os.makedirs(d, exist_ok=True)
        path = os.path.join(d, filename)
        im2x.save(path, format="PNG", optimize=True)
        with open(path, "rb") as f:
            digests.append(hashlib.sha256(f.read()).hexdigest())
    assert len(set(digests)) == 1, f"Sync mismatch for {filename}!"
    return digests[0]

def main():
    heads = extract_approved_heads()
    expected = {
        "run": (128, 192),
        "bike": (192, 192),
        "surf": (128, 192),
        "fish_offset": (384, 320),
        "surffish_offset": (384, 320),
    }

    built = {}
    print("=== Building ALL 10 Player A & B Movement Charsets from Official Bases (v2) ===")
    for who in ["A", "B"]:
        for kind in ["run", "bike", "surf", "fish_offset"]:
            log_sheet = build_sheet(who, kind, heads)
            built[(who, kind)] = log_sheet
            im2x = upscale_2x(log_sheet)
            fname = f"PLAYER_{who}_{kind}.png"
            qa = verify_sheet(im2x, expected[kind], fname, who, kind, heads)
            sha = save_synced(im2x, fname)
            print(f"  [PASS] {fname:28s} {qa['size'][0]:3d}x{qa['size'][1]:<3d} colors={qa['colors']:2d} exact2x=True orphans=0 L==flip(R) sha={sha[:12]}")

        sf_log = build_surffish_sheet(who, built[(who, "fish_offset")], built[(who, "surf")])
        built[(who, "surffish_offset")] = sf_log
        sf_2x = upscale_2x(sf_log)
        fname = f"PLAYER_{who}_surffish_offset.png"
        qa = verify_sheet(sf_2x, expected["surffish_offset"], fname, who, "surffish_offset", heads)
        sha = save_synced(sf_2x, fname)
        print(f"  [PASS] {fname:28s} {qa['size'][0]:3d}x{qa['size'][1]:<3d} colors={qa['colors']:2d} exact2x=True orphans=0 L==flip(R) sha={sha[:12]}")

    print("\nALL 10 SHEETS PASSED 100% QUANTITATIVE QA GATES AND SYNCED TO ALL 3 DIRECTORIES!")

if __name__ == "__main__":
    main()
