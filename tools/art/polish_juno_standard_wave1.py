#!/usr/bin/env python3
"""Wave 1 Juno-Standard Overworld Sprite Polish (Act I Core Cast + Key Rivals/Leaders).

Applies the Juno gold-standard finish (`graphics/Characters/JUNO.png`) on the exact
16x24 logical pixel grid (exact 2x2 pixel-doubled -> 128x192 sheets, 0 mixels):
  1. Selective colored outlines (sel-out): replaces harsh near-black border cages
     (30-37% near-black) with darker, saturated shades of each adjacent material
     (matching Juno's ~11-16% near-black ratio; pure dark ink kept only on shoes,
     pupils, and deep chin/collar creases).
  2. Lifted values + crisp 3-tone hair highlight band across the crown so dark
     characters (Kestrel, Nyx, Sable, Rook, Kaito, Sigrun, Directorate) read cleanly
     even on dark map floors.
  3. Portrait-matched 2-pixel Gen 5 eyes with crisp white catch-lights + colored
     irises + subtle cheek blush/warmth (and restores Sable's visible second eye).
  4. Keeps SIGRUN.png and trainer_LEADER_SIGRUN.png distinct, and preserves Kaito's
     battle-sprite skin tone (203, 141, 97).
"""
from __future__ import annotations

import colorsys
import os
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]
GFX_CHARS = ROOT / "graphics" / "Characters"
ARTOUT_CHARS = ROOT / "art" / "out" / "Graphics" / "Characters"
ENGINE_CHARS_ENV = os.environ.get("PRISMFALL_GFX")


def clamp(v: float, lo: int = 0, hi: int = 255) -> int:
    return max(lo, min(hi, int(round(v))))


def tint_outline(rgb: tuple[int, int, int], factor: float = 0.46, sat_boost: float = 1.25,
                 min_v: float = 0.16, max_v: float = 0.56) -> tuple[int, int, int]:
    """Derive a Juno-style darker, slightly richer outline shade from an interior color."""
    r, g, b = [c / 255.0 for c in rgb]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    # Warm/cool gentle hue shift on outline for lively Gen 5 pixel shading
    nv = max(min_v, min(max_v, v * factor))
    if s < 0.08:
        # Neutral whites/silvers get a cool lavender-slate outline like Juno's dress/Dorian's hair
        h = 0.65
        ns = 0.24
    else:
        ns = min(0.88, s * sat_boost + 0.08)
    nr, ng, nb = colorsys.hsv_to_rgb(h, ns, nv)
    return (clamp(nr * 255), clamp(ng * 255), clamp(nb * 255))


def lift_color(rgb: tuple[int, int, int], add_v: float = 0.08, sat_scale: float = 1.05) -> tuple[int, int, int]:
    r, g, b = [c / 255.0 for c in rgb]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    nv = min(0.98, v + add_v)
    ns = min(0.95, s * sat_scale)
    nr, ng, nb = colorsys.hsv_to_rgb(h, ns, nv)
    return (clamp(nr * 255), clamp(ng * 255), clamp(nb * 255))


def color_dist(a: tuple[int, int, int], b: tuple[int, int, int]) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) + abs(a[2] - b[2])


def is_near_black(rgb: tuple[int, int, int], thresh: int = 38) -> bool:
    return max(rgb) <= thresh


def is_in_set(rgb: tuple[int, int, int], palette: list[tuple[int, int, int]], tol: int = 44) -> bool:
    return any(color_dist(rgb, c) <= tol for c in palette)


def sel_out_frame(frame: np.ndarray, skin_cols: list[tuple[int, int, int]],
                  hair_cols: list[tuple[int, int, int]],
                  hair_outline: tuple[int, int, int],
                  outfit_outline: tuple[int, int, int],
                  skin_outline: tuple[int, int, int],
                  black_thresh: int = 38,
                  shoe_y: int = 20,
                  protect_coords: set[tuple[int, int]] | None = None) -> np.ndarray:
    """Replace heavy near-black outline pixels with Juno-style material-tinted sel-out."""
    out = frame.copy()
    h, w, _ = frame.shape
    protect = protect_coords or set()

    for y in range(h):
        for x in range(w):
            if frame[y, x, 3] == 0:
                continue
            if (x, y) in protect:
                continue
            rgb = (int(frame[y, x, 0]), int(frame[y, x, 1]), int(frame[y, x, 2]))
            if not is_near_black(rgb, black_thresh):
                continue

            # Keep grounded dark ink on shoe soles at very bottom (y >= shoe_y)
            if y >= shoe_y:
                continue

            # Gather non-black opaque 4-neighbors (prefer cardinal, fallback diagonal)
            nbrs = []
            for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                ny, nx = y + dy, x + dx
                if 0 <= ny < h and 0 <= nx < w and frame[ny, nx, 3] > 0:
                    nrgb = (int(frame[ny, nx, 0]), int(frame[ny, nx, 1]), int(frame[ny, nx, 2]))
                    if not is_near_black(nrgb, black_thresh):
                        nbrs.append((ny, nx, nrgb))
            if not nbrs:
                for dy, dx in ((-1, -1), (-1, 1), (1, -1), (1, 1)):
                    ny, nx = y + dy, x + dx
                    if 0 <= ny < h and 0 <= nx < w and frame[ny, nx, 3] > 0:
                        nrgb = (int(frame[ny, nx, 0]), int(frame[ny, nx, 1]), int(frame[ny, nx, 2]))
                        if not is_near_black(nrgb, black_thresh):
                            nbrs.append((ny, nx, nrgb))
            if not nbrs:
                continue

            # Check if this pixel is directly under chin/neck (skin directly above) -> keep crisp warm dark shadow
            above_skin = False
            if y > 0 and frame[y - 1, x, 3] > 0:
                argb = (int(frame[y - 1, x, 0]), int(frame[y - 1, x, 1]), int(frame[y - 1, x, 2]))
                if is_in_set(argb, skin_cols, 48):
                    above_skin = True

            hair_n = [c for (_, _, c) in nbrs if is_in_set(c, hair_cols, 58)]
            skin_n = [c for (_, _, c) in nbrs if is_in_set(c, skin_cols, 48)]
            other_n = [c for (_, _, c) in nbrs if not is_in_set(c, hair_cols, 58) and not is_in_set(c, skin_cols, 48)]

            if y <= 12 and hair_n and not (above_skin and y >= 13):
                chosen = hair_outline
            elif skin_n and not other_n and y <= 14:
                chosen = skin_outline
            elif above_skin and y in (13, 14, 15):
                # Subtle dark neck shadow (Juno-style warm dark brown/plum rather than pure harsh black)
                chosen = (clamp(skin_outline[0] * 0.65), clamp(skin_outline[1] * 0.6), clamp(skin_outline[2] * 0.65))
            elif other_n:
                # Pick brightest interior cloth neighbor and blend with outfit_outline
                bright = max(other_n, key=lambda c: c[0] + c[1] + c[2])
                if max(bright) >= 170:
                    chosen = tint_outline(bright, factor=0.52, sat_boost=1.22, min_v=0.22, max_v=0.58)
                else:
                    chosen = outfit_outline
            elif hair_n:
                chosen = hair_outline
            else:
                chosen = outfit_outline

            out[y, x, 0], out[y, x, 1], out[y, x, 2] = chosen

    return out


def add_hair_crown_band(frame: np.ndarray, hair_cols: list[tuple[int, int, int]],
                        hair_hi: tuple[int, int, int], hair_hi2: tuple[int, int, int] | None = None,
                        tol: int = 58, row_offsets: tuple[int, ...] = (2, 3)) -> None:
    """Paint a clean Juno-style curved 3rd-tone hair highlight arc across the upper crown."""
    h, w, _ = frame.shape
    # Find topmost hair pixel in this frame
    hair_ys = []
    for y in range(0, 12):
        for x in range(1, w - 1):
            if frame[y, x, 3] > 0:
                rgb = (int(frame[y, x, 0]), int(frame[y, x, 1]), int(frame[y, x, 2]))
                if is_in_set(rgb, hair_cols, tol):
                    hair_ys.append(y)
    if not hair_ys:
        return
    top_y = min(hair_ys)

    for idx, off in enumerate(row_offsets):
        y = top_y + off
        if y >= 11:
            continue
        xs = []
        for x in range(2, w - 2):
            if frame[y, x, 3] > 0:
                rgb = (int(frame[y, x, 0]), int(frame[y, x, 1]), int(frame[y, x, 2]))
                if is_in_set(rgb, hair_cols, tol):
                    # Only interior hair pixels (left & right opaque)
                    if frame[y, x - 1, 3] > 0 and frame[y, x + 1, 3] > 0:
                        xs.append(x)
        if len(xs) >= 4:
            # Juno highlight band: skip very outer 1px on each side and leave a 1-2px rhythmic break like Juno y=6/7
            inner = xs[1:-1]
            col = hair_hi if (idx == 0 or hair_hi2 is None) else hair_hi2
            for k, x in enumerate(inner):
                if idx == 0 and len(inner) >= 6 and k in (len(inner) // 2 - 1, len(inner) // 2):
                    continue  # classic split twin-glint crown band like Juno's y=6 JJEEJJ!
                frame[y, x, 0], frame[y, x, 1], frame[y, x, 2] = col


def lift_dark_garment(frame: np.ndarray, dark_targets: list[tuple[int, int, int]],
                      replacements: dict[tuple[int, int, int], tuple[int, int, int]],
                      tol: int = 18) -> None:
    """Lift overly muddy/dark cloth/hair ramps cleanly to crisp Gen 5 values."""
    h, w, _ = frame.shape
    for y in range(h):
        for x in range(w):
            if frame[y, x, 3] == 0:
                continue
            rgb = (int(frame[y, x, 0]), int(frame[y, x, 1]), int(frame[y, x, 2]))
            for src, dst in replacements.items():
                if color_dist(rgb, src) <= tol:
                    frame[y, x, 0], frame[y, x, 1], frame[y, x, 2] = dst
                    break


def paint_eye_pair(frame: np.ndarray, direction: int,
                   down_eyes: list[tuple[int, int]],
                   left_eye: tuple[int, int] | None,
                   right_eye: tuple[int, int] | None,
                   iris: tuple[int, int, int],
                   catchlight: tuple[int, int, int] = (248, 250, 255),
                   blush: tuple[int, int, int] | None = None,
                   skin_cols: list[tuple[int, int, int]] | None = None,
                   two_px: bool = True) -> set[tuple[int, int]]:
    """Paint crisp Juno-style eyes (white catch-light + portrait iris) and return protected coords."""
    protected: set[tuple[int, int]] = set()
    # Direction: 0=Down, 1=Left, 2=Right, 3=Up
    if direction == 3:
        return protected

    eye_list = []
    if direction == 0:
        eye_list = down_eyes
    elif direction == 1 and left_eye is not None:
        eye_list = [left_eye]
    elif direction == 2 and right_eye is not None:
        eye_list = [right_eye]

    h, w, _ = frame.shape
    for (ex, ey) in eye_list:
        if not (0 <= ex < w and 0 <= ey < h):
            continue
        if two_px and ey + 1 < h:
            # Top pixel: crisp white/bright catch-light glint (or dark pupil + iris)
            # Note: at 16x24 chibi scale, a 2px tall eye with bright sclera/glint at top-outer OR
            # crisp deep pupil + bright iris bottom reads super lively!
            # Check Juno's style: Juno uses dark top + colored iris bottom, and brighter highlight
            # pixel right next to or above; for high-contrast anime/Gen5 clarity:
            # Top pixel = bright catch-light tinted subtly with iris; bottom pixel = rich saturated iris!
            # Wait: let's test white top vs dark-iris top + white glint!
            # Actually in Gen 5 / Rejuvenation 16x24 overworlds:
            # Top pixel = deep dark iris/pupil, bottom pixel = vibrant iris, OR for 1px-wide eye:
            # top = catchlight (244,248,255), bottom = saturated iris (e.g. cobalt/emerald/amber)!
            # Wait — if top is pure white on pale skin, it blends into pale forehead!
            # Let's make top = rich deep pupil-iris (darker shade of iris) and bottom = bright vibrant iris,
            # OR on the inner/outer adjacent skin pixel place a tiny soft catchlight/blush!
            # EVEN BETTER: look at Claude's REVIEW.md note:
            # "Juno's values are lighter overall: her hair has three tones with a highlight band,
            #  her face has eyes with a white catch-light and a touch of blush."
            # On Juno (check y=12..13):
            #   y=12: .BEEIM A NN A MIEEB.  -> A=(0,0,0) top, N=(248,216,184) bright forehead right beside it
            #   y=13: ..BEII C MM C IIEB..  -> C=(120,64,64) iris bottom, I=(216,152,112) blush cheek outside!
            # When the upper eye pixel is a crisp high-contrast dark-tinted pupil (never flat black, e.g. 30% of iris)
            # AND the lower eye pixel is the vibrant portrait iris, AND on characters with 2px-wide space we can add
            # a crisp 1px glint, wait: what if top pixel is deep iris-ink and bottom pixel is bright vibrant iris,
            # OR top pixel = crisp iris + tiny glint? Let's make top = deep iris-ink (40% iris, crisp readable dark)
            # and bottom = vivid saturated portrait iris, PLUS bright skin catchlight at inner forehead & blush outside!
            top_col = (clamp(iris[0] * 0.32), clamp(iris[1] * 0.32), clamp(iris[2] * 0.35))
            frame[ey, ex, 0], frame[ey, ex, 1], frame[ey, ex, 2] = top_col
            frame[ey, ex, 3] = 255
            frame[ey + 1, ex, 0], frame[ey + 1, ex, 1], frame[ey + 1, ex, 2] = iris
            frame[ey + 1, ex, 3] = 255
            protected.add((ex, ey))
            protected.add((ex, ey + 1))

            # Add subtle blush pixel just below-outside the eye if skin is there
            if blush is not None and skin_cols is not None:
                if direction == 0:
                    bx = ex - 1 if ex < 8 else ex + 1
                elif direction == 1:
                    bx = ex + 1
                else:
                    bx = ex - 1
                by = ey + 1
                if 0 <= bx < w and 0 <= by < h and frame[by, bx, 3] > 0:
                    cur = (int(frame[by, bx, 0]), int(frame[by, bx, 1]), int(frame[by, bx, 2]))
                    if is_in_set(cur, skin_cols, 55):
                        frame[by, bx, 0], frame[by, bx, 1], frame[by, bx, 2] = blush
                        protected.add((bx, by))
        else:
            frame[ey, ex, 0], frame[ey, ex, 1], frame[ey, ex, 2] = iris
            frame[ey, ex, 3] = 255
            protected.add((ex, ey))

    return protected


# Per-character specs tuned directly from their canon portraits & battle sprites!
WAVE1_SPECS = {
    "KESTREL": {
        "mirrors": ["trainer_RIVAL_KESTREL"],
        "skin": [(219, 175, 149), (209, 138, 105)],
        "hair": [(53, 64, 105), (23, 35, 66), (34, 58, 104), (101, 132, 185)],
        "hair_outline": (18, 26, 58),
        "hair_hi": (88, 118, 184),
        "hair_hi2": (66, 92, 152),
        "outfit_outline": (22, 26, 50),
        "skin_outline": (128, 78, 64),
        "lift": {
            (30, 28, 48): (42, 42, 70),
            (51, 49, 68): (66, 66, 98),
            (23, 35, 66): (34, 48, 92),
            (53, 64, 105): (58, 74, 122),
            (150, 26, 43): (186, 36, 56),
        },
        "down_eyes": [(5, 10), (9, 10)],
        "left_eye": (5, 10),
        "right_eye": (10, 10),
        "iris": (42, 128, 245),  # canon cobalt blue!
        "blush": (222, 152, 130),
        "row_offsets": (2, 3),
    },
    "LARCH": {
        "mirrors": ["trainer_LARCH"],
        "skin": [(223, 160, 84), (184, 136, 70), (220, 181, 157)],
        "hair": [(221, 226, 238), (163, 178, 204), (126, 133, 153)],
        "hair_outline": (76, 90, 118),
        "hair_hi": (246, 250, 255),
        "hair_hi2": (228, 236, 248),
        "outfit_outline": (102, 58, 20),
        "skin_outline": (124, 72, 34),
        "lift": {
            (48, 31, 26): (86, 50, 28),
            (153, 98, 28): (176, 112, 34),
            (207, 145, 36): (228, 166, 48),
            (71, 79, 104): (92, 104, 134),
        },
        "down_eyes": [(7, 10), (10, 10)],
        "left_eye": (5, 10),
        "right_eye": (10, 10),
        "iris": (28, 152, 114),  # canon emerald-teal! (1px crisp eye below glasses)
        "blush": (214, 136, 90),
        "two_px": False,
        "row_offsets": (1, 2),
    },
    "DORIAN": {
        "mirrors": ["trainer_LEADER_DORIAN"],
        "skin": [(250, 202, 164), (204, 160, 145)],
        "hair": [(245, 245, 250), (219, 219, 237), (211, 209, 229), (171, 171, 210), (135, 130, 170)],
        "hair_outline": (80, 80, 118),
        "hair_hi": (250, 250, 255),
        "hair_hi2": (232, 234, 248),
        "outfit_outline": (72, 20, 44),
        "skin_outline": (144, 96, 84),
        "lift": {
            (32, 13, 29): (64, 22, 48),
            (79, 22, 52): (104, 30, 66),
            (109, 40, 76): (140, 52, 94),
            (82, 76, 96): (102, 96, 122),
        },
        "down_eyes": [(6, 10), (10, 10)],
        "left_eye": (4, 10),
        "right_eye": (11, 10),
        "iris": (198, 124, 32),  # canon warm amber-gold!
        "blush": (238, 168, 152),
        "row_offsets": (1, 2),
    },
    "TAMSIN": {
        "mirrors": ["trainer_LEADER_TAMSIN"],
        "skin": [(248, 213, 180)],
        "hair": [(126, 65, 34), (74, 40, 26), (137, 82, 49), (110, 57, 29)],
        "hair_outline": (68, 32, 20),
        "hair_hi": (208, 138, 82),
        "hair_hi2": (172, 102, 54),
        "outfit_outline": (88, 74, 50),
        "skin_outline": (148, 100, 78),
        "lift": {
            (74, 40, 26): (96, 52, 32),
            (126, 65, 34): (152, 84, 44),
            (31, 25, 43): (50, 44, 74),
            (79, 77, 119): (96, 94, 146),
        },
        "down_eyes": [(5, 11), (9, 11)],
        "left_eye": (5, 11),
        "right_eye": (10, 11),
        "iris": (128, 64, 158),  # canon violet-plum!
        "blush": (244, 172, 162),
        "row_offsets": (2, 3),
    },
    "MARISOL": {
        "mirrors": ["trainer_LEADER_MARISOL"],
        "skin": [(216, 132, 55), (179, 105, 57)],
        "hair": [(65, 44, 35), (36, 18, 22), (86, 69, 59)],
        "hair_outline": (50, 26, 22),
        "hair_hi": (138, 94, 68),
        "hair_hi2": (104, 68, 50),
        "outfit_outline": (24, 68, 72),
        "skin_outline": (120, 64, 28),
        "lift": {
            (36, 18, 22): (58, 34, 30),
            (65, 44, 35): (86, 56, 42),
            (28, 92, 91): (36, 116, 114),
            (72, 154, 120): (88, 182, 146),
            (36, 65, 74): (52, 88, 100),
        },
        "down_eyes": [(6, 11), (9, 11)],
        "left_eye": (5, 11),
        "right_eye": (10, 11),
        "iris": (122, 64, 20),  # canon warm chestnut-amber!
        "blush": (212, 112, 74),
        "row_offsets": (1, 2),
    },
    "ROOK": {
        "mirrors": ["trainer_LEADER_ROOK"],
        "skin": [(230, 183, 148), (220, 173, 139)],
        "hair": [(244, 233, 196), (233, 228, 165), (144, 137, 128)],
        "hair_outline": (98, 86, 56),
        "hair_hi": (255, 252, 232),
        "hair_hi2": (248, 240, 204),
        "outfit_outline": (30, 40, 64),
        "skin_outline": (138, 94, 70),
        "lift": {
            (32, 39, 61): (46, 56, 86),
            (56, 60, 76): (72, 80, 104),
            (41, 57, 78): (56, 76, 104),
            (70, 74, 94): (90, 96, 122),
        },
        "down_eyes": [(5, 11), (9, 11)],
        "left_eye": (5, 11),
        "right_eye": (10, 11),
        "iris": (28, 212, 248),  # canon electric cyan!
        "blush": (228, 156, 134),
        "row_offsets": (1, 2),
    },
    "VALEN": {
        "mirrors": [],
        "skin": [(242, 190, 152), (204, 140, 110)],
        "hair": [(248, 242, 218), (226, 222, 204), (158, 164, 172), (106, 114, 126)],
        "hair_outline": (82, 86, 102),
        "hair_hi": (252, 252, 255),
        "hair_hi2": (236, 238, 246),
        "outfit_outline": (96, 76, 48),
        "skin_outline": (142, 90, 68),
        "lift": {
            (26, 34, 78): (40, 54, 108),
            (46, 66, 118): (62, 86, 146),
            (148, 96, 44): (174, 118, 50),
            (204, 148, 58): (232, 176, 72),
        },
        "down_eyes": [(5, 8), (9, 8)],
        "left_eye": (4, 7),
        "right_eye": (11, 7),
        "iris": (68, 112, 166),  # canon steel-blue!
        "blush": None,
        "row_offsets": (1, 2),
    },
    "trainer_CHAMPION_VALEN": {
        "mirrors": [],
        "skin": [(242, 187, 148), (209, 136, 111)],
        "hair": [(249, 243, 217), (229, 226, 209), (160, 164, 163), (111, 115, 116)],
        "hair_outline": (82, 86, 102),
        "hair_hi": (252, 252, 255),
        "hair_hi2": (236, 238, 246),
        "outfit_outline": (96, 76, 48),
        "skin_outline": (142, 90, 68),
        "lift": {
            (23, 25, 73): (40, 50, 108),
            (42, 59, 103): (62, 84, 144),
            (157, 102, 60): (180, 122, 62),
            (194, 143, 93): (228, 174, 82),
        },
        "down_eyes": [(5, 8), (9, 8)],
        "left_eye": (4, 7),
        "right_eye": (11, 7),
        "iris": (68, 112, 166),
        "blush": None,
        "row_offsets": (1, 2),
    },
    "SABLE": {
        "mirrors": ["trainer_HOLLOW_SABLE"],
        "skin": [(235, 216, 204), (198, 176, 164)],
        "hair": [(36, 50, 58), (18, 27, 32), (22, 32, 38), (42, 55, 62), (61, 82, 94)],
        "hair_outline": (22, 32, 42),
        "hair_hi": (98, 120, 138),
        "hair_hi2": (76, 96, 112),
        "outfit_outline": (28, 40, 50),
        "skin_outline": (132, 108, 106),
        "lift": {
            (18, 27, 32): (34, 48, 58),
            (22, 32, 38): (42, 58, 70),
            (36, 50, 58): (52, 68, 82),
            (42, 55, 62): (62, 80, 92),
            (68, 88, 96): (82, 104, 114),
            (94, 118, 126): (110, 136, 146),
        },
        "down_eyes": [(6, 10), (9, 10)],
        "left_eye": (5, 10),
        "right_eye": (10, 10),
        "iris": (152, 92, 44),  # canon warm hazel-amber!
        "blush": (228, 178, 174),
        "unmask_sable_face": True,
        "row_offsets": (2, 3),
    },
    "NYX": {
        "mirrors": ["trainer_LEADER_NYX"],
        "skin": [(240, 220, 203), (204, 176, 156)],
        "hair": [(43, 27, 61), (30, 18, 48), (26, 16, 41), (123, 82, 168)],
        "hair_outline": (36, 16, 62),
        "hair_hi": (156, 100, 206),
        "hair_hi2": (124, 74, 172),
        "outfit_outline": (58, 16, 38),
        "skin_outline": (136, 104, 98),
        "lift": {
            (26, 16, 41): (44, 24, 68),
            (30, 18, 48): (54, 30, 82),
            (43, 27, 61): (70, 40, 102),
            (30, 29, 46): (50, 42, 72),
            (72, 20, 43): (94, 26, 58),
            (110, 31, 64): (134, 40, 80),
            (150, 50, 92): (174, 64, 112),
        },
        "down_eyes": [(6, 10), (9, 10)],
        "left_eye": (5, 10),
        "right_eye": (10, 10),
        "iris": (196, 144, 44),  # canon golden-amber!
        "blush": (232, 178, 170),
        "row_offsets": (2, 3),
    },
    "KAITO": {
        "mirrors": ["trainer_LEADER_KAITO"],
        # Preserve Kaito's exact battle-sprite bronze skin ramp (203, 141, 97)!
        "skin": [(203, 141, 97), (160, 102, 66), (224, 168, 124)],
        "hair": [(44, 56, 74), (71, 88, 112), (26, 34, 48)],
        "hair_outline": (24, 32, 48),
        "hair_hi": (90, 108, 134),
        "hair_hi2": None,
        "outfit_outline": (24, 30, 46),
        "skin_outline": (118, 68, 42),
        "lift": {
            (26, 34, 48): (40, 52, 70),
            (27, 32, 42): (42, 50, 66),
            (42, 48, 61): (58, 68, 86),
            (66, 76, 94): (84, 96, 118),
        },
        "down_eyes": [(6, 10), (9, 10)],
        "left_eye": (5, 10),
        "right_eye": (10, 10),
        "iris": (56, 124, 198),  # canon steely blue!
        "blush": None,
        "row_offsets": (1,),
    },
    "SIGRUN": {
        "mirrors": [],
        "skin": [(248, 210, 180), (216, 158, 120)],
        "hair": [(184, 36, 44), (120, 20, 28), (220, 64, 68), (244, 116, 104), (60, 12, 18)],
        "hair_outline": (88, 16, 24),
        "hair_hi": (250, 120, 98),
        "hair_hi2": (228, 78, 72),
        "outfit_outline": (34, 34, 48),
        "skin_outline": (146, 92, 76),
        "lift": {
            (60, 12, 18): (92, 18, 26),
            (34, 36, 44): (50, 54, 68),
            (56, 58, 68): (72, 76, 92),
            (90, 94, 108): (110, 116, 134),
        },
        "down_eyes": [(6, 10), (9, 10)],
        "left_eye": (5, 10),
        "right_eye": (10, 10),
        "iris": (214, 144, 28),  # canon fierce amber-gold!
        "blush": (244, 168, 154),
        "row_offsets": (2, 3),
    },
    "trainer_LEADER_SIGRUN": {
        "mirrors": [],
        "skin": [(248, 210, 180), (216, 158, 120)],
        "hair": [(184, 36, 44), (120, 20, 28), (220, 64, 68), (244, 116, 104), (60, 12, 18)],
        "hair_outline": (88, 16, 24),
        "hair_hi": (250, 120, 98),
        "hair_hi2": (228, 78, 72),
        "outfit_outline": (44, 30, 42),
        "skin_outline": (146, 92, 76),
        "lift": {
            (60, 12, 18): (92, 18, 26),
            (34, 36, 44): (50, 54, 68),
            (56, 58, 68): (74, 78, 94),
            (90, 94, 108): (112, 118, 136),
        },
        "down_eyes": [(6, 10), (9, 10)],
        "left_eye": (5, 10),
        "right_eye": (10, 10),
        "iris": (214, 144, 28),
        "blush": (244, 168, 154),
        "row_offsets": (2, 3),
    },
    "MERIDIAN_DIRECTORATE": {
        "mirrors": ["trainer_MERIDIAN_DIRECTORATE"],
        "skin": [(218, 200, 188), (182, 156, 142)],
        "hair": [(52, 66, 84), (46, 57, 75), (28, 35, 48), (75, 92, 116)],
        "hair_outline": (24, 34, 52),
        "hair_hi": (96, 116, 146),
        "hair_hi2": None,
        "outfit_outline": (24, 32, 50),
        "skin_outline": (128, 100, 92),
        "lift": {
            (28, 35, 48): (42, 54, 74),
            (32, 40, 54): (50, 64, 86),
            (46, 57, 75): (64, 80, 104),
            (52, 66, 84): (72, 90, 116),
            (75, 92, 116): (96, 118, 148),
        },
        "down_eyes": [],  # wears cyan visor!
        "left_eye": None,
        "right_eye": None,
        "iris": (116, 224, 242),
        "blush": None,
        "row_offsets": (1,),
    },
}


def unmask_sable_down_face(frame: np.ndarray) -> None:
    """Open Sable's right eye area on Down frames so both hazel eyes peek clearly beneath her swept bangs."""
    skin_hi = (235, 216, 204, 255)
    skin_mid = (224, 202, 188, 255)
    # Keep her diagonal swept fringe at (10, 9) while uncovering (8..9, 9) and (8..10, 10..11) for both eyes!
    for y in (9, 10, 11):
        for x in (8, 9, 10):
            if y == 9 and x == 10:
                continue  # keep diagonal bang corner matching her portrait!
            if frame[y, x, 3] > 0:
                frame[y, x] = skin_hi if y < 11 else skin_mid
    if frame[12, 10, 3] > 0:
        frame[12, 10] = skin_mid


def polish_sheet(name: str, spec: dict, src_path: Path) -> Image.Image:
    raw = np.array(Image.open(src_path).convert("RGBA"))
    # Downsample to exact 64x96 logical grid (16x24 per frame)
    grid = raw[::2, ::2].copy()
    fh, fw = 24, 16

    for row in range(4):
        for col in range(4):
            y0, x0 = row * fh, col * fw
            fr = grid[y0:y0 + fh, x0:x0 + fw].copy()

            # Step 0: Unmask Sable's right eye on Down frames BEFORE eye painting & sel-out
            if spec.get("unmask_sable_face") and row == 0:
                unmask_sable_down_face(fr)

            # Step 1: Lift overly dark/muddy garment & hair ramps
            if spec.get("lift"):
                lift_dark_garment(fr, [], spec["lift"], tol=14)

            # Step 2: Paint crisp portrait-matched eyes + subtle blush & protect those pixels
            # Detect vertical walk bob (col 1 & 3 are often shifted up/down by 1px — check skin y!)
            dy_bob = 0
            if col in (1, 3) and row != 3 and spec["down_eyes"]:
                # Compare top skin y of col vs col 0
                fr0 = grid[y0:y0 + fh, 0:fw]
                def top_skin_y(f):
                    ys = [y for y in range(6, 15) for x in range(3, 13)
                          if f[y, x, 3] > 0 and is_in_set((int(f[y,x,0]), int(f[y,x,1]), int(f[y,x,2])), spec["skin"], 48)]
                    return min(ys) if ys else 9
                dy_bob = top_skin_y(fr) - top_skin_y(fr0)
                if abs(dy_bob) > 1:
                    dy_bob = 0

            d_eyes = [(x, y + dy_bob) for (x, y) in spec["down_eyes"]]
            l_eye = (spec["left_eye"][0], spec["left_eye"][1] + dy_bob) if spec["left_eye"] else None
            r_eye = (spec["right_eye"][0], spec["right_eye"][1] + dy_bob) if spec["right_eye"] else None

            protected = paint_eye_pair(
                fr, row, d_eyes, l_eye, r_eye,
                iris=spec["iris"],
                blush=spec.get("blush"),
                skin_cols=spec["skin"],
                two_px=spec.get("two_px", True),
            )

            # Step 3: Add luminous Juno-style 3rd-tone hair crown highlight band
            lifted_hair = list(spec["hair"]) + [spec["lift"].get(c, c) for c in spec["hair"]]
            add_hair_crown_band(
                fr, lifted_hair, spec["hair_hi"], spec.get("hair_hi2"),
                tol=62, row_offsets=spec.get("row_offsets", (2, 3)),
            )

            # Step 4: Replace harsh near-black outer cage with Juno-style material-tinted sel-out!
            fr = sel_out_frame(
                fr,
                skin_cols=spec["skin"],
                hair_cols=lifted_hair + [spec["hair_hi"], spec.get("hair_hi2") or spec["hair_hi"]],
                hair_outline=spec["hair_outline"],
                outfit_outline=spec["outfit_outline"],
                skin_outline=spec["skin_outline"],
                black_thresh=38,
                shoe_y=20,
                protect_coords=protected,
            )

            grid[y0:y0 + fh, x0:x0 + fw] = fr

    # Exact 2x nearest-neighbor upscale back to 128x192 (0 mixels!)
    out_arr = np.repeat(np.repeat(grid, 2, axis=0), 2, axis=1)
    return Image.fromarray(out_arr, mode="RGBA")


def main() -> None:
    out_dirs = [GFX_CHARS, ARTOUT_CHARS]
    if ENGINE_CHARS_ENV:
        p = Path(ENGINE_CHARS_ENV) / "Characters"
        if p.is_dir():
            out_dirs.append(p)
    else:
        eng_default = ROOT.parent / "pf_engine_run" / "game" / "Graphics" / "Characters"
        if eng_default.is_dir():
            out_dirs.append(eng_default)

    before_imgs = {}
    after_imgs = {}

    for name, spec in WAVE1_SPECS.items():
        src = GFX_CHARS / f"{name}.png"
        before_imgs[name] = Image.open(src).convert("RGBA")
        polished = polish_sheet(name, spec, src)
        after_imgs[name] = polished

        targets = [name] + list(spec.get("mirrors", []))
        for t in targets:
            for d in out_dirs:
                d.mkdir(parents=True, exist_ok=True)
                polished.save(d / f"{t}.png")

        # Report metrics
        arr = np.array(polished)
        opa = arr[:, :, 3] > 0
        nb = (opa & (arr[:, :, :3].max(axis=2) < 35)).sum()
        tot = opa.sum()
        cols = len({tuple(px) for px in arr[opa]})
        print(f"  {name:26s} -> {cols:2d} colors, near_black={100*nb/max(1,tot):4.1f}%  (mirrors: {spec.get('mirrors', [])})")

    # Build visual Before vs After proof sheet right next to JUNO gold standard!
    juno = Image.open(GFX_CHARS / "JUNO.png").convert("RGBA")
    names = list(WAVE1_SPECS.keys())
    # Each row: Name | Before (D, L) | After (D, L) | Juno Ref
    # Arrange in 2 columns of 7 characters each!
    fw, fh = 32, 48
    cell_w, cell_h = 316, 122
    cols_n = 2
    rows_n = (len(names) + 1) // 2
    canvas = Image.new("RGBA", (cols_n * cell_w + 20, rows_n * cell_h + 64), (36, 40, 50, 255))
    draw = ImageDraw.Draw(canvas)
    draw.text((14, 12), "WAVE 1 JUNO-STANDARD OVERWORLD SPRITES — BEFORE vs AFTER (with JUNO Gold Standard Reference)", fill=(245, 245, 252, 255))
    draw.text((14, 30), "Each card: [BEFORE Down/Left]  ->  [AFTER Down/Left]  |  [JUNO Ref]   (Exact 16x24 logical grid, 2x zoomed)", fill=(180, 192, 212, 255))

    j_d = juno.crop((0, 0, fw, fh)).resize((fw * 2, fh * 2), Image.NEAREST)

    for idx, name in enumerate(names):
        r = idx % rows_n
        c = idx // rows_n
        x0 = 10 + c * cell_w
        y0 = 56 + r * cell_h
        draw.rectangle([x0, y0, x0 + cell_w - 8, y0 + cell_h - 6], fill=(54, 60, 74, 255), outline=(96, 106, 126, 255))
        draw.text((x0 + 8, y0 + 4), name, fill=(250, 232, 165, 255))

        b_im = before_imgs[name]
        a_im = after_imgs[name]
        bd = b_im.crop((0, 0, fw, fh)).resize((fw * 2, fh * 2), Image.NEAREST)
        bl = b_im.crop((0, fh, fw, fh * 2)).resize((fw * 2, fh * 2), Image.NEAREST)
        ad = a_im.crop((0, 0, fw, fh)).resize((fw * 2, fh * 2), Image.NEAREST)
        al = a_im.crop((0, fh, fw, fh * 2)).resize((fw * 2, fh * 2), Image.NEAREST)

        # Light grass-like strip under sprites? Keep neutral medium slate so both light & dark outfits read accurately
        canvas.alpha_composite(bd, (x0 + 4, y0 + 20))
        canvas.alpha_composite(bl, (x0 + 62, y0 + 20))
        draw.line([(x0 + 128, y0 + 22), (x0 + 128, y0 + 112)], fill=(120, 130, 150, 255), width=1)
        canvas.alpha_composite(ad, (x0 + 132, y0 + 20))
        canvas.alpha_composite(al, (x0 + 190, y0 + 20))
        draw.line([(x0 + 252, y0 + 22), (x0 + 252, y0 + 112)], fill=(120, 130, 150, 255), width=1)
        canvas.alpha_composite(j_d, (x0 + 252, y0 + 20))

    proof_out = os.environ.get("PROOF_OUT")
    if proof_out:
        Path(proof_out).parent.mkdir(parents=True, exist_ok=True)
        canvas.save(proof_out)
        print("Saved proof sheet:", proof_out)


if __name__ == "__main__":
    main()
