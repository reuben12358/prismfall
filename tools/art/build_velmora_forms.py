#!/usr/bin/env python3
"""Velmoran Regional Forms Complete Sprite Builder (12 Species x 12 Asset Types = 144 Sprites).

Builds crisp Gen-5 pixel-art sprites for all 12 Velmoran Regional Forms defined in
`design/VELMORA_FORMS.md`:
  - TROPIUS (Grass/Fairy, Gloamfruit)
  - GOLDEEN, SEAKING (Water/Ice, Ice Horn / Harpoon)
  - DRIFLOON, DRIFBLIM (Electric/Flying, Spark Balloon / Sky Lantern)
  - TRAPINCH, VIBRAVA, FLYGON (Fire / Fire-Dragon, Ash Pit / Ember Hum / Cinderwing)
  - LEDYBA, LEDIAN (Bug/Fighting, Shadowbox / Pit Brawler)
  - BRONZOR, BRONZONG (Ghost/Psychic, Mirror / Mourning Bell)

Outputs (`<SPECIES>_1.png`) dual-synced to `graphics/` and `art/out/Graphics/` (plus
optional `PRISMFALL_GFX` engine copy):
  1. Pokemon/Front/<SPECIES>_1.png          (96x96 RGBA)
  2. Pokemon/Back/<SPECIES>_1.png           (96x96 RGBA)
  3. Pokemon/Front shiny/<SPECIES>_1.png    (96x96 RGBA)
  4. Pokemon/Back shiny/<SPECIES>_1.png     (96x96 RGBA)
  5. Pokemon/Icons/<SPECIES>_1.png          (128x64, 2x 64x64 bounce frames)
  6. Pokemon/Icons shiny/<SPECIES>_1.png    (128x64)
  7. EBDX/Battlers/Front/<SPECIES>_1.png    (8-frame animated HxH horizontal strip)
  8. EBDX/Battlers/Back/<SPECIES>_1.png     (8-frame animated HxH horizontal strip)
  9. EBDX/Battlers/FrontShiny/<SPECIES>_1.png
 10. EBDX/Battlers/BackShiny/<SPECIES>_1.png
 11. Characters/Followers/<SPECIES>_1.png   (256x256 4x4 HGSS follower sheet)
 12. Characters/Followers shiny/<SPECIES>_1.png (256x256)
"""
from __future__ import annotations

import colorsys
import glob
import math
import os
from collections import deque
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]
GFX_ROOT = ROOT / "graphics"
ARTOUT_ROOT = ROOT / "art" / "out" / "Graphics"

# Exact native EBDX square frame heights matching each base species so in-battle scale is 100% authentic!
SPECIES_META = {
    "TROPIUS":  {"dex": 357, "ebdx_f": 94, "ebdx_b": 85, "anim": "pulse_sway", "float": False},
    "GOLDEEN":  {"dex": 118, "ebdx_f": 75, "ebdx_b": 75, "anim": "swim",       "float": True},
    "SEAKING":  {"dex": 119, "ebdx_f": 74, "ebdx_b": 96, "anim": "swim",       "float": True},
    "DRIFLOON": {"dex": 425, "ebdx_f": 69, "ebdx_b": 70, "anim": "lantern",    "float": True},
    "DRIFBLIM": {"dex": 426, "ebdx_f": 73, "ebdx_b": 72, "anim": "lantern",    "float": True},
    "TRAPINCH": {"dex": 328, "ebdx_f": 48, "ebdx_b": 48, "anim": "ember",      "float": False},
    "VIBRAVA":  {"dex": 329, "ebdx_f": 62, "ebdx_b": 63, "anim": "hover_ember","float": True},
    "FLYGON":   {"dex": 330, "ebdx_f": 81, "ebdx_b": 89, "anim": "hover_ember","float": True},
    "LEDYBA":   {"dex": 165, "ebdx_f": 51, "ebdx_b": 47, "anim": "boxer",      "float": False},
    "LEDIAN":   {"dex": 166, "ebdx_f": 64, "ebdx_b": 64, "anim": "boxer",      "float": False},
    "BRONZOR":  {"dex": 436, "ebdx_f": 59, "ebdx_b": 60, "anim": "ghost_bell", "float": True},
    "BRONZONG": {"dex": 437, "ebdx_f": 95, "ebdx_b": 95, "anim": "ghost_bell", "float": True},
}


def clamp(v: float, lo: int = 0, hi: int = 255) -> int:
    return max(lo, min(hi, int(round(v))))


def detect_grid_pitch(img_rgb: np.ndarray) -> float:
    """Estimate native pixel pitch of an upscaled pixel-art JPEG via gradient autocorrelation."""
    gray = img_rgb.mean(axis=2)
    # Sum absolute horizontal & vertical gradients
    gx = np.abs(np.diff(gray, axis=1)).mean(axis=0)
    gy = np.abs(np.diff(gray, axis=0)).mean(axis=1)
    # Test candidate pitches from 8.0 to 18.0 (step 0.05) maximizing periodic peak alignment
    best_p, best_score = 10.6667, -1.0
    for p100 in range(800, 1805, 5):
        p = p100 / 100.0
        idx = np.round(np.arange(p, len(gx) - 1, p)).astype(int)
        if len(idx) < 20:
            continue
        score = gx[idx].mean() + gy[idx].mean()
        # Subtract midpoint signal so harmonic multiples don't beat true fundamental pitch
        mid = np.round(np.arange(p * 0.5, len(gx) - 1, p)).astype(int)
        score -= 0.75 * (gx[mid].mean() + gy[mid].mean())
        if score > best_score:
            best_score = score
            best_p = p
    return best_p


def extract_crisp_sprite(jpg_path: Path, ref_vanilla_path: Path, species: str, side: str) -> Image.Image:
    """Extract a razor-sharp 96x96 transparent Gen-5 pixel-art sprite from an NB3 1024x1024 render."""
    raw = np.array(Image.open(jpg_path).convert("RGB"))
    H, W, _ = raw.shape

    # Step 1: Sample cleanly onto 96x96 native grid using center-cell median to destroy JPEG ringing!
    # Our NB3 references were 96x96 upscaled 4x -> 384x384, and NB3 outputs 1024x1024 at the EXACT 96x96 framing!
    grid = np.zeros((96, 96, 4), dtype=np.uint8)
    step = W / 96.0
    for y in range(96):
        y0 = int(round((y + 0.25) * step))
        y1 = max(y0 + 1, int(round((y + 0.75) * step)))
        for x in range(96):
            x0 = int(round((x + 0.25) * step))
            x1 = max(x0 + 1, int(round((x + 0.75) * step)))
            patch = raw[y0:y1, x0:x1].reshape(-1, 3)
            med = np.median(patch, axis=0)
            grid[y, x, 0] = clamp(med[0])
            grid[y, x, 1] = clamp(med[1])
            grid[y, x, 2] = clamp(med[2])
            grid[y, x, 3] = 255

    # Step 2: Flood-fill background transparency ONLY from outer border (never kills interior white/cream!)
    bg_mask = np.zeros((96, 96), dtype=bool)
    q = deque()
    for x in range(96):
        for y in (0, 95):
            if min(grid[y, x, :3]) >= 225:
                bg_mask[y, x] = True
                q.append((y, x))
    for y in range(96):
        for x in (0, 95):
            if not bg_mask[y, x] and min(grid[y, x, :3]) >= 225:
                bg_mask[y, x] = True
                q.append((y, x))

    while q:
        cy, cx = q.popleft()
        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            ny, nx = cy + dy, cx + dx
            if 0 <= ny < 96 and 0 <= nx < 96 and not bg_mask[ny, nx]:
                r, g, b = int(grid[ny, nx, 0]), int(grid[ny, nx, 1]), int(grid[ny, nx, 2])
                # High-brightness near-white pixel connected to exterior background
                if min(r, g, b) >= 232 and (max(r, g, b) - min(r, g, b)) <= 22:
                    bg_mask[ny, nx] = True
                    q.append((ny, nx))

    # Also clear interior enclosed pure-white holes ONLY for species that have true enclosed background gaps
    # (Bronzong bell arch hole, Flygon tail loop, Ledyba/Ledian between limbs, Vibrava between wings)
    if species in ("BRONZONG", "FLYGON", "VIBRAVA", "LEDYBA", "LEDIAN", "TROPIUS"):
        # Any pure-white connected component (min>=246, diff<=8) that is NOT Goldeen/Seaking frost body
        pure_white = (grid[:, :, :3].min(axis=2) >= 246) & ((grid[:, :, :3].max(axis=2) - grid[:, :, :3].min(axis=2)) <= 8) & (~bg_mask)
        # Keep Tropius glowing fruit core (warm yellow/cream has b < 235), so pure_white >=246 with diff<=8 is safe!
        visited = np.zeros((96, 96), dtype=bool)
        for sy in range(96):
            for sx in range(96):
                if pure_white[sy, sx] and not visited[sy, sx]:
                    comp = []
                    cq = deque([(sy, sx)])
                    visited[sy, sx] = True
                    touches_dark = 0
                    border_cnt = 0
                    while cq:
                        cy, cx = cq.popleft()
                        comp.append((cy, cx))
                        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                            ny, nx = cy + dy, cx + dx
                            if 0 <= ny < 96 and 0 <= nx < 96:
                                if pure_white[ny, nx] and not visited[ny, nx]:
                                    visited[ny, nx] = True
                                    cq.append((ny, nx))
                                elif not pure_white[ny, nx] and not bg_mask[ny, nx]:
                                    border_cnt += 1
                                    if grid[ny, nx, :3].max() <= 90:
                                        touches_dark += 1
                    # True architectural hole (like Bronzong's bell arch) is framed by dark outline pixels!
                    if len(comp) >= 4 and border_cnt > 0 and (touches_dark / border_cnt) >= 0.60:
                        for cy, cx in comp:
                            bg_mask[cy, cx] = True

    grid[bg_mask] = (0, 0, 0, 0)

    # Step 3: Remove 1px bright anti-aliased fringe halos touching transparent pixels!
    # Keep Goldeen/Seaking's legitimate frost-white edge pixels (they have crisp blue/dark outlines already!)
    halo_thresh = 236 if species in ("GOLDEEN", "SEAKING") else 224
    for _ in range(2):
        to_clear = []
        for y in range(1, 95):
            for x in range(1, 95):
                if grid[y, x, 3] == 0:
                    continue
                r, g, b = int(grid[y, x, 0]), int(grid[y, x, 1]), int(grid[y, x, 2])
                if min(r, g, b) >= halo_thresh and (max(r, g, b) - min(r, g, b)) <= 24:
                    # Check if touching transparent on >= 2 sides (stray white fringe!)
                    t_cnt = sum(1 for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)) if grid[y + dy, x + dx, 3] == 0)
                    if t_cnt >= 2:
                        to_clear.append((y, x))
        for y, x in to_clear:
            grid[y, x] = (0, 0, 0, 0)

    # Step 4: Drop tiny disconnected noise specks (< 3 pixels) unless Drifloon/Drifblim electric sparks!
    if species not in ("DRIFLOON", "DRIFBLIM"):
        opa = grid[:, :, 3] > 0
        vis = np.zeros((96, 96), dtype=bool)
        for sy in range(96):
            for sx in range(96):
                if opa[sy, sx] and not vis[sy, sx]:
                    comp = []
                    cq = deque([(sy, sx)])
                    vis[sy, sx] = True
                    while cq:
                        cy, cx = cq.popleft()
                        comp.append((cy, cx))
                        for dy in (-1, 0, 1):
                            for dx in (-1, 0, 1):
                                ny, nx = cy + dy, cx + dx
                                if 0 <= ny < 96 and 0 <= nx < 96 and opa[ny, nx] and not vis[ny, nx]:
                                    vis[ny, nx] = True
                                    cq.append((ny, nx))
                    if len(comp) <= 2:
                        for cy, cx in comp:
                            grid[cy, cx] = (0, 0, 0, 0)

    # Step 5: Palette cleanup (crisp Gen 5 max 24 colors on opaque pixels, zero JPEG speckle!)
    opa_mask = grid[:, :, 3] > 0
    if opa_mask.any():
        rgb_im = Image.fromarray(grid[:, :, :3], mode="RGB")
        # Build adaptive palette on opaque pixels only via PIL median-cut
        opa_pixels = grid[opa_mask][:, :3]
        strip = Image.fromarray(opa_pixels.reshape(1, -1, 3), mode="RGB")
        q_strip = strip.quantize(colors=24, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB")
        grid[opa_mask, :3] = np.array(q_strip).reshape(-1, 3)

    # Step 6: Align baseline/center cleanly to match the vanilla 96x96 reference sprite!
    im = Image.fromarray(grid, mode="RGBA")
    bbox = im.getbbox()
    if bbox and ref_vanilla_path.exists():
        ref = Image.open(ref_vanilla_path).convert("RGBA")
        rb = ref.getbbox()
        if rb:
            crop = im.crop(bbox)
            cw, ch = crop.size
            rw, rh = rb[2] - rb[0], rb[3] - rb[1]
            # Keep natural proportions; only gently clamp if >12% off vanilla height so scale matches 1:1
            scale = 1.0
            if ch > int(rh * 1.15) or ch < int(rh * 0.85):
                scale = rh / float(ch)
                nw = max(8, min(92, int(round(cw * scale))))
                nh = max(8, min(92, int(round(ch * scale))))
                crop = crop.resize((nw, nh), Image.NEAREST)
                cw, ch = crop.size
            # Anchor horizontally at vanilla center-x and vertically at vanilla bottom-y!
            ref_cx = (rb[0] + rb[2]) // 2
            ref_by = rb[3]
            dx = max(1, min(95 - cw, ref_cx - cw // 2))
            dy = max(1, min(95 - ch, ref_by - ch))
            aligned = Image.new("RGBA", (96, 96), (0, 0, 0, 0))
            aligned.alpha_composite(crop, (dx, dy))
            return aligned
    return im


def make_shiny(im: Image.Image, species: str) -> Image.Image:
    """Apply each Velmoran Form's exact canonical Shiny palette from design/VELMORA_FORMS.md."""
    arr = np.array(im.convert("RGBA")).copy()
    h, w, _ = arr.shape

    for y in range(h):
        for x in range(w):
            if arr[y, x, 3] == 0:
                continue
            r, g, b = int(arr[y, x, 0]), int(arr[y, x, 1]), int(arr[y, x, 2])
            if max(r, g, b) < 28:
                continue  # keep dark ink outlines crisp
            hue, sat, val = colorsys.rgb_to_hsv(r / 255.0, g / 255.0, b / 255.0)
            hd = hue * 360.0

            if species == "TROPIUS":
                # Shiny: night-blue leaves + glowing mint fruit!
                if 110 <= hd <= 200 and sat > 0.14:
                    # Moss-teal leaves -> rich twilight night-blue
                    nh = 224 / 360.0
                    ns = min(0.85, sat * 1.18 + 0.08)
                    nv = max(0.18, val * 0.96)
                elif (hd <= 68 or hd >= 315) and val > 0.65 and sat > 0.15:
                    # Golden-rose gloamfruit + glow -> luminous mint-emerald glow!
                    nh = 154 / 360.0
                    ns = min(0.75, sat * 0.95 + 0.06)
                    nv = min(1.0, val * 1.04)
                elif 220 <= hd <= 300 and sat > 0.08:
                    # Silver-lilac veins/ribbons -> cool moonlit ice-blue
                    nh = 198 / 360.0
                    ns = min(0.55, sat * 1.15)
                    nv = min(0.98, val * 1.03)
                else:
                    # Bark-brown body -> slightly cooler deep redwood-slate bark
                    nh = (hd - 14) % 360 / 360.0
                    ns = sat * 0.72
                    nv = val * 0.92
                nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)

            elif species in ("GOLDEEN", "SEAKING"):
                # Shiny: aurora-green markings replacing steel-blue!
                if 175 <= hd <= 245 and sat > 0.12:
                    nh = 152 / 360.0
                    ns = min(0.88, sat * 1.25 + 0.08)
                    nv = min(0.96, val * 1.08)
                    nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)
                else:
                    nr, ng, nb = r / 255.0, g / 255.0, b / 255.0

            elif species in ("DRIFLOON", "DRIFBLIM"):
                # Shiny: moonlit blue paper + icy cyan sparks + crimson/gold cap!
                if 20 <= hd <= 68 and sat > 0.14:
                    # Warm cream/amber paper, ribs, core glow, sparks -> moonlit silver-blue lantern!
                    nh = 208 / 360.0 if val < 0.85 else 196 / 360.0
                    ns = min(0.72, sat * 0.88 + 0.06)
                    nv = min(1.0, val * 1.02)
                    nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)
                elif 195 <= hd <= 255 and sat > 0.18:
                    # Navy lamplighter cap -> deep royal burgundy/crimson cap so it contrasts blue paper!
                    nh = 342 / 360.0
                    ns = min(0.75, sat * 1.15)
                    nv = min(0.85, val * 1.08)
                    nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)
                else:
                    nr, ng, nb = r / 255.0, g / 255.0, b / 255.0

            elif species in ("TRAPINCH", "VIBRAVA", "FLYGON"):
                # Shiny: blazing BLUE flame replacing ember-orange & molten-gold!
                if (hd <= 62 or hd >= 340) and sat > 0.24:
                    nh = (206 - (hd * 0.28 if hd <= 62 else 0)) / 360.0
                    ns = min(0.95, sat * 1.05 + 0.05)
                    nv = min(1.0, val * 1.05)
                    nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)
                else:
                    # Ash-grey scales -> cool obsidian blue-slate
                    nh = 218 / 360.0
                    ns = min(0.28, sat + 0.10)
                    nv = val * 0.96
                    nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)

            elif species in ("LEDYBA", "LEDIAN"):
                # Shiny: rich GOLD shell with BLACK scar-stars!
                if (hd <= 22 or hd >= 342) and sat > 0.35:
                    # Red pit-tape -> crisp royal-cobalt pit tape!
                    nh = 222 / 360.0
                    ns = min(0.88, sat * 1.05)
                    nv = min(0.92, val * 1.04)
                    nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)
                elif sat < 0.22 and 0.16 <= val <= 0.48:
                    # Charcoal shell -> gleaming metallic GOLD shell!
                    nh = 43 / 360.0
                    ns = 0.78
                    nv = min(0.95, val * 2.15 + 0.12)
                    nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)
                elif sat < 0.20 and 0.62 <= val <= 0.88:
                    # Pale bone scar-stars on shell -> sleek obsidian BLACK stars!
                    nr, ng, nb = 0.16, 0.15, 0.20
                else:
                    nr, ng, nb = r / 255.0, g / 255.0, b / 255.0

            elif species in ("BRONZOR", "BRONZONG"):
                # Shiny: gilded GOLD bell with CRIMSON cracked glass!
                if 115 <= hd <= 195 and sat > 0.08:
                    # Verdigris dark green-bronze -> antique gilded GOLD bronze!
                    nh = 43 / 360.0
                    ns = min(0.80, sat * 1.85 + 0.24)
                    nv = min(0.94, val * 1.55 + 0.10)
                    nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)
                elif 220 <= hd <= 315 and sat > 0.08:
                    # Lavender cracked glass & violet eyes & plum ribbons -> CRIMSON glass & velvet ruby!
                    nh = 348 / 360.0
                    ns = min(0.85, sat * 1.55 + 0.28)
                    nv = min(0.98, val * 1.02)
                    nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)
                else:
                    nr, ng, nb = r / 255.0, g / 255.0, b / 255.0
            else:
                nr, ng, nb = r / 255.0, g / 255.0, b / 255.0

            arr[y, x, 0] = clamp(nr * 255)
            arr[y, x, 1] = clamp(ng * 255)
            arr[y, x, 2] = clamp(nb * 255)

    return Image.fromarray(arr, mode="RGBA")


def build_party_icon(front_96: Image.Image) -> Image.Image:
    """Create a crisp 128x64 (2 x 64x64 bounce frames) Gen-5 party icon from the 96x96 Front sprite."""
    bbox = front_96.getbbox()
    if not bbox:
        return Image.new("RGBA", (128, 64), (0, 0, 0, 0))
    crop = front_96.crop(bbox)
    cw, ch = crop.size
    # Fit inside 48x48 box (leaves clean margin inside 64x64 just like official Essentials icons!)
    scale = min(48.0 / cw, 48.0 / ch, 1.0)
    nw = max(12, int(round(cw * scale)))
    nh = max(12, int(round(ch * scale)))
    icon_spr = crop.resize((nw, nh), Image.NEAREST)

    sheet = Image.new("RGBA", (128, 64), (0, 0, 0, 0))
    x0 = (64 - nw) // 2
    y0 = max(4, 56 - nh)
    # Frame 0: resting; Frame 1: lively 3px hop!
    sheet.alpha_composite(icon_spr, (x0, y0))
    sheet.alpha_composite(icon_spr, (64 + x0, max(1, y0 - 3)))
    return sheet


def pulse_glow_pixels(frame: Image.Image, species: str, shiny: bool, boost: float) -> Image.Image:
    """Subtly pulse luminous areas (gloamfruit, lantern core/sparks, ember veins, spectral eyes) for EBDX animation."""
    if abs(boost) < 0.01:
        return frame
    arr = np.array(frame.convert("RGBA")).copy()
    h, w, _ = arr.shape
    for y in range(h):
        for x in range(w):
            if arr[y, x, 3] == 0:
                continue
            r, g, b = int(arr[y, x, 0]), int(arr[y, x, 1]), int(arr[y, x, 2])
            hue, sat, val = colorsys.rgb_to_hsv(r / 255.0, g / 255.0, b / 255.0)
            hd = hue * 360.0
            glow = False
            if species == "TROPIUS":
                glow = ((hd <= 68 or hd >= 315) and val > 0.65 and sat > 0.14) if not shiny else (130 <= hd <= 185 and val > 0.62)
            elif species in ("DRIFLOON", "DRIFBLIM"):
                glow = (val > 0.74 and (25 <= hd <= 68 if not shiny else 180 <= hd <= 230))
            elif species in ("TRAPINCH", "VIBRAVA", "FLYGON"):
                glow = ((hd <= 58 or hd >= 345) and sat > 0.35 and val > 0.55) if not shiny else (180 <= hd <= 235 and sat > 0.35 and val > 0.55)
            elif species in ("BRONZOR", "BRONZONG"):
                glow = (230 <= hd <= 305 and val > 0.72) if not shiny else ((hd >= 325 or hd <= 20) and val > 0.65)
            if glow:
                nv = max(0.2, min(1.0, val * (1.0 + boost)))
                nr, ng, nb = colorsys.hsv_to_rgb(hue, sat, nv)
                arr[y, x, 0] = clamp(nr * 255)
                arr[y, x, 1] = clamp(ng * 255)
                arr[y, x, 2] = clamp(nb * 255)
    return Image.fromarray(arr, mode="RGBA")


def build_ebdx_strip(spr_96: Image.Image, target_h: int, species: str, shiny: bool, anim_kind: str) -> Image.Image:
    """Build an 8-frame horizontal square strip (8*H x H) at native EBDX scale with smooth Gen-5 idle motion + glow pulse."""
    bbox = spr_96.getbbox()
    if not bbox:
        return Image.new("RGBA", (target_h * 8, target_h), (0, 0, 0, 0))
    crop = spr_96.crop(bbox)
    cw, ch = crop.size

    # Scale cleanly so the sprite sits comfortably inside target_h x target_h with 4px breathing headroom
    max_inner = max(16, target_h - 4)
    scale = min(max_inner / float(cw), max_inner / float(ch), 1.0)
    nw = max(10, int(round(cw * scale)))
    nh = max(10, int(round(ch * scale)))
    base = crop.resize((nw, nh), Image.NEAREST)

    n_frames = 8
    strip = Image.new("RGBA", (target_h * n_frames, target_h), (0, 0, 0, 0))

    for i in range(n_frames):
        phase = (2.0 * math.pi * i) / n_frames
        s = math.sin(phase)
        c = math.cos(phase)

        dx = 0
        dy = 0
        glow_boost = 0.0
        fr_img = base

        if anim_kind in ("lantern", "ghost_bell", "hover_ember"):
            # Smooth buoyant floating bob (-2..+2 px) + glow pulse!
            dy = int(round(s * 2.0))
            dx = int(round(c * 1.0)) if anim_kind == "lantern" else 0
            glow_boost = 0.14 * s
        elif anim_kind == "swim":
            # Graceful aquatic figure-eight bob
            dy = int(round(s * 2.0))
            dx = int(round(math.sin(phase * 2.0) * 1.0))
        elif anim_kind == "boxer":
            # Quick shadowboxer bounce!
            dy = -1 if i in (1, 2, 5, 6) else 0
            dx = 1 if i in (2, 3) else (-1 if i in (6, 7) else 0)
        elif anim_kind == "pulse_sway":
            # Gentle grounded breathing + warm gloamfruit lantern pulse
            dy = -1 if i in (2, 3, 4) else 0
            glow_boost = 0.16 * s
        elif anim_kind == "ember":
            # Subtle grounded stomp + molten mouth pulse
            dy = -1 if i in (3, 4) else 0
            glow_boost = 0.15 * s

        fr_img = pulse_glow_pixels(fr_img, species, shiny, glow_boost)

        # Anchor: floating species centered vertically; grounded species anchored at bottom-2!
        bx = (target_h - nw) // 2 + dx
        if SPECIES_META[species]["float"]:
            by = (target_h - nh) // 2 + dy
        else:
            by = (target_h - 2 - nh) + dy
        bx = max(0, min(target_h - nw, bx))
        by = max(0, min(target_h - nh, by))
        strip.alpha_composite(fr_img, (i * target_h + bx, by))

    return strip


def build_follower_sheet(base_follower_path: Path, species: str, shiny: bool) -> Image.Image:
    """Create a 256x256 (4x4 64x64) HGSS follower sheet re-paletted to match the Velmoran Form's exact look."""
    base = Image.open(base_follower_path).convert("RGBA")
    arr = np.array(base).copy()
    h, w, _ = arr.shape

    for y in range(h):
        for x in range(w):
            if arr[y, x, 3] == 0:
                continue
            r, g, b = int(arr[y, x, 0]), int(arr[y, x, 1]), int(arr[y, x, 2])
            if max(r, g, b) < 30:
                continue
            hue, sat, val = colorsys.rgb_to_hsv(r / 255.0, g / 255.0, b / 255.0)
            hd = hue * 360.0
            nr, ng, nb = r / 255.0, g / 255.0, b / 255.0

            if species == "TROPIUS":
                # Green leaves -> moss-teal (or night-blue shiny); yellow bananas -> glowing golden-rose (or mint shiny); brown -> darker bark
                if 72 <= hd <= 158 and sat > 0.18:
                    nh = (156 / 360.0) if not shiny else (224 / 360.0)
                    ns = min(0.70, sat * 0.72 + 0.08) if not shiny else min(0.82, sat * 0.95 + 0.10)
                    nv = val * 0.80
                    nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)
                elif 40 <= hd < 72 and sat > 0.25 and val > 0.55:
                    # Bananas -> glowing gloamfruit (pulse slightly brighter on cols 1 & 3!)
                    col = (x // (w // 4))
                    pulse = 1.12 if col in (1, 3) else 0.96
                    nh = (352 / 360.0 if val < 0.78 else 44 / 360.0) if not shiny else (154 / 360.0)
                    ns = 0.42 if not shiny else 0.55
                    nv = min(1.0, val * 1.10 * pulse)
                    nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)
                elif 15 <= hd < 45 and sat > 0.18:
                    nh = 26 / 360.0
                    ns = sat * 0.80
                    nv = val * 0.82
                    nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)

            elif species in ("GOLDEEN", "SEAKING"):
                # Orange/red markings -> steel-blue (or aurora-green shiny); white -> frost-white
                if (hd <= 42 or hd >= 330) and sat > 0.28:
                    nh = (205 / 360.0) if not shiny else (152 / 360.0)
                    ns = min(0.78, sat * 0.85)
                    nv = val * 0.84 if not shiny else min(0.95, val * 0.96)
                    nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)
                elif sat < 0.22 and val > 0.72:
                    nr, ng, nb = 0.90, 0.95, 0.98

            elif species in ("DRIFLOON", "DRIFBLIM"):
                # Purple balloon -> glowing cream-amber paper lantern (or moonlit blue shiny); white puff -> dark navy lamplighter cap
                if 240 <= hd <= 335 and sat > 0.14:
                    nh = (40 / 360.0) if not shiny else (208 / 360.0)
                    ns = 0.42 if not shiny else 0.48
                    nv = min(0.98, val * 1.25 + 0.12)
                    nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)
                elif sat < 0.18 and val > 0.72:
                    # Top puff -> navy lamplighter cap (crimson in shiny)
                    nh = (224 / 360.0) if not shiny else (344 / 360.0)
                    ns = 0.56
                    nv = 0.34
                    nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)
                elif (hd <= 20 or hd >= 335) and sat > 0.30:
                    # Any pinkish/red accents -> warm brass/gold (or icy blue shiny)
                    nh = (38 / 360.0) if not shiny else (198 / 360.0)
                    ns = 0.72
                    nv = min(0.95, val)
                    nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)

            elif species in ("TRAPINCH", "VIBRAVA", "FLYGON"):
                # Green/sand -> ash-grey charcoal; red/orange accents -> blazing ember-orange (or blue flame shiny)
                if species == "TRAPINCH":
                    # Entire orange Trapinch body -> volcanic ash-grey stone; bright mouth/belly highlights -> glowing ember (or blue flame shiny)
                    if (hd <= 52 or hd >= 335) and sat > 0.20:
                        if val > 0.90 and sat < 0.45:
                            # Glowing mouth/eye highlight
                            nh = (28 / 360.0) if not shiny else (202 / 360.0)
                            ns = 0.88
                            nv = 0.98
                            nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)
                        else:
                            nh = (24 / 360.0) if not shiny else (218 / 360.0)
                            ns = 0.10 if not shiny else 0.24
                            nv = val * 0.58
                            nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)
                    elif sat < 0.22 and val > 0.72:
                        # Pale cream belly/mouth teeth -> glowing ember-orange (or blue flame shiny)
                        nh = (26 / 360.0) if not shiny else (202 / 360.0)
                        ns = 0.85
                        nv = 0.96
                        nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)
                elif 68 <= hd <= 165 and sat > 0.16:
                    # Green scales/wings -> dark ash-grey (with subtle ember/blue gleam on bright wing highlights)
                    if val > 0.74:
                        nh = (24 / 360.0) if not shiny else (204 / 360.0)
                        ns = 0.84
                        nv = 0.96
                    else:
                        nh = (28 / 360.0) if not shiny else (218 / 360.0)
                        ns = 0.12 if not shiny else 0.22
                        nv = val * 0.62
                    nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)
                elif (hd <= 52 or hd >= 335) and sat > 0.28:
                    nh = (32 / 360.0) if not shiny else (202 / 360.0)
                    ns = 0.86
                    nv = min(1.0, val * 1.08)
                    nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)

            elif species in ("LEDYBA", "LEDIAN"):
                # Red shell -> charcoal (or gold shiny); white gloves -> crimson pit-tape (or royal-blue shiny); blue shading -> charcoal
                if (hd <= 24 or hd >= 338) and sat > 0.28:
                    if not shiny:
                        nr, ng, nb = val * 0.34, val * 0.32, val * 0.38
                    else:
                        nh, ns, nv = 43 / 360.0, 0.78, min(0.95, val * 1.08)
                        nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)
                elif 195 <= hd <= 265 and sat > 0.18:
                    # Dark blue body/antennae shading -> clean dark charcoal
                    nr, ng, nb = val * 0.30, val * 0.28, val * 0.34
                elif sat < 0.18 and val > 0.75:
                    # Bright white gloves -> crimson pit-tape (or royal blue shiny)
                    nh = (6 / 360.0) if not shiny else (222 / 360.0)
                    ns = 0.72
                    nv = 0.78
                    nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)
                elif 30 <= hd <= 62 and sat > 0.35:
                    nr, ng, nb = r / 255.0, g / 255.0, b / 255.0

            elif species in ("BRONZOR", "BRONZONG"):
                # Bright cyan-blue bronze -> dark verdigris green-black (or antique gold shiny); red/yellow eyes -> pale violet (or crimson shiny)
                if 160 <= hd <= 230 and sat > 0.14:
                    if not shiny:
                        nh, ns, nv = 156 / 360.0, min(0.38, sat * 0.65), val * 0.56
                    else:
                        nh, ns, nv = 43 / 360.0, 0.72, min(0.92, val * 1.08)
                    nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)
                elif (hd <= 55 or hd >= 330) and sat > 0.25:
                    nh = (268 / 360.0) if not shiny else (348 / 360.0)
                    ns = 0.45 if not shiny else 0.78
                    nv = min(0.98, val * 1.15)
                    nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, nv)

            arr[y, x, 0] = clamp(nr * 255)
            arr[y, x, 1] = clamp(ng * 255)
            arr[y, x, 2] = clamp(nb * 255)

    return Image.fromarray(arr, mode="RGBA")


def main() -> None:
    artifact_dir = Path(os.environ.get(
        "VELMORA_RAW_DIR",
        "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/35a0eb5b-dca3-4ebf-8927-6f6312c8e5f0"
    ))
    base_gfx = Path(os.environ.get("PRISMFALL_GFX", str(ROOT.parent / "pf_engine_run" / "game" / "Graphics")))

    out_roots = [GFX_ROOT, ARTOUT_ROOT]
    if base_gfx.is_dir():
        out_roots.append(base_gfx)

    def save_all(rel: str, img: Image.Image) -> None:
        for rt in out_roots:
            p = rt / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            img.save(p)

    # Proof canvas: 12 rows x (Vanilla Front | Velmoran Front | Velmoran Back | Shiny Front | Shiny Back | Icon | Follower)
    rows_data = []
    total_written = 0

    for sp, meta in SPECIES_META.items():
        sp_low = sp.lower()
        f_matches = sorted(artifact_dir.glob(f"vf_{sp_low}_front_*.jpg"))
        b_matches = sorted(artifact_dir.glob(f"vf_{sp_low}_back_*.jpg"))
        if not f_matches or not b_matches:
            raise FileNotFoundError(f"Missing NB3 render for {sp}: front={f_matches} back={b_matches}")

        ref_f = base_gfx / "Pokemon" / "Front" / f"{sp}.png"
        ref_b = base_gfx / "Pokemon" / "Back" / f"{sp}.png"
        ref_fl = base_gfx / "Characters" / "Followers" / f"{sp}.png"

        front = extract_crisp_sprite(f_matches[-1], ref_f, sp, "front")
        back = extract_crisp_sprite(b_matches[-1], ref_b, sp, "back")
        front_s = make_shiny(front, sp)
        back_s = make_shiny(back, sp)

        icon = build_party_icon(front)
        icon_s = build_party_icon(front_s)

        ebdx_f = build_ebdx_strip(front, meta["ebdx_f"], sp, False, meta["anim"])
        ebdx_b = build_ebdx_strip(back, meta["ebdx_b"], sp, False, meta["anim"])
        ebdx_fs = build_ebdx_strip(front_s, meta["ebdx_f"], sp, True, meta["anim"])
        ebdx_bs = build_ebdx_strip(back_s, meta["ebdx_b"], sp, True, meta["anim"])

        foll = build_follower_sheet(ref_fl, sp, False)
        foll_s = build_follower_sheet(ref_fl, sp, True)

        # Write all 12 asset files for this species!
        save_all(f"Pokemon/Front/{sp}_1.png", front)
        save_all(f"Pokemon/Back/{sp}_1.png", back)
        save_all(f"Pokemon/Front shiny/{sp}_1.png", front_s)
        save_all(f"Pokemon/Back shiny/{sp}_1.png", back_s)
        save_all(f"Pokemon/Icons/{sp}_1.png", icon)
        save_all(f"Pokemon/Icons shiny/{sp}_1.png", icon_s)
        save_all(f"EBDX/Battlers/Front/{sp}_1.png", ebdx_f)
        save_all(f"EBDX/Battlers/Back/{sp}_1.png", ebdx_b)
        save_all(f"EBDX/Battlers/FrontShiny/{sp}_1.png", ebdx_fs)
        save_all(f"EBDX/Battlers/BackShiny/{sp}_1.png", ebdx_bs)
        save_all(f"Characters/Followers/{sp}_1.png", foll)
        save_all(f"Characters/Followers shiny/{sp}_1.png", foll_s)
        total_written += 12

        rows_data.append((sp, Image.open(ref_f).convert("RGBA"), front, back, front_s, back_s, icon, foll))
        print(f"  [{sp:9s}] Front=96x96  Back=96x96  EBDX_F={ebdx_f.size}  EBDX_B={ebdx_b.size}  Icon={icon.size}  Foll={foll.size}")

    # Build a crisp master visual QA proof sheet (6 species left col, 6 species right col)
    proof_out = os.environ.get("PROOF_OUT")
    if proof_out:
        cell_w, cell_h = 650, 124
        canvas = Image.new("RGBA", (cell_w * 2 + 24, cell_h * 6 + 64), (24, 28, 38, 255))
        draw = ImageDraw.Draw(canvas)
        draw.text((16, 12), "VELMORAN REGIONAL FORMS — ALL 12 SPECIES SPRITE QA SHEET (144 ASSETS INSTALLED)", fill=(248, 232, 160, 255))
        draw.text((16, 32), "Columns per row: [Vanilla Ref] | [Velmoran Front] [Back] | [Shiny Front] [Back] | [Icon] [Follower]", fill=(168, 184, 208, 255))
        for idx, (sp, vf, fr, bk, fs, bs, ic, fl) in enumerate(rows_data):
            col = idx // 6
            row = idx % 6
            x0 = 12 + col * cell_w
            y0 = 56 + row * cell_h
            draw.rectangle([x0, y0, x0 + cell_w - 8, y0 + cell_h - 6], fill=(42, 48, 62, 255), outline=(82, 94, 118, 255))
            draw.text((x0 + 8, y0 + 4), sp, fill=(255, 255, 255, 255))
            # Draw each sprite cleanly on dark-slate check surface so zero white-halo bugs can hide!
            items = [vf, fr, bk, fs, bs]
            for j, im in enumerate(items):
                canvas.alpha_composite(im, (x0 + 6 + j * 98, y0 + 20))
            # Icon frame 0 + Follower Down frame 0
            canvas.alpha_composite(ic.crop((0, 0, 64, 64)), (x0 + 500, y0 + 36))
            canvas.alpha_composite(fl.crop((0, 0, 64, 64)), (x0 + 572, y0 + 36))
        Path(proof_out).parent.mkdir(parents=True, exist_ok=True)
        canvas.save(proof_out)
        print("Saved master QA sheet:", proof_out)

    print(f"\nDONE! Built {total_written} Velmoran Form sprites across {len(out_roots)} roots.")


if __name__ == "__main__":
    main()
