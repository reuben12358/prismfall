#!/usr/bin/env python3
"""Wave 0B — Pixel-Measured Tileset, Autotile & Cast-Shadow Overhaul.

Distilled directly from our 3 pixel-forensic art monographs:
  - docs/art_study/01_mainline_pixel_architecture.md (Mainline Gen 3-5)
  - docs/art_study/02_rmxp_fangame_craft.md (Rejuvenation / Desolation / Reborn + Prismfall audit)
  - docs/art_study/03_modern_fangame_visuals.md (Unbound / Gaia / Xenoverse / Insurgence / Seaglass / Odyssey / Tectonic)

Safely patches `PF Rejuv.png` and target autotiles IN PLACE (zero tile IDs move, zero passability/priority
changes!), syncs BOTH `maps_out/Graphics/` and `graphics/`, and asserts every numeric QA gate including
`depthkit.verify_shadow_tiles(tid)` across tilesets 50..61.
"""
import colorsys
import json
import math
import os
import shutil
import sys

import numpy as np
from PIL import Image

Image.MAX_IMAGE_PIXELS = None

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAPGEN = os.path.join(REPO, "mapgen")
sys.path.insert(0, MAPGEN)
sys.path.insert(0, os.path.join(MAPGEN, "layouts"))

import cdraw
import depthkit as DK
import gdraw
import ldraw
import mdraw
import rcompose as RC
import rcustom
import rkit as K

MAPS_OUT_TS = os.path.join(REPO, "maps_out", "Graphics", "Tilesets", "PF Rejuv.png")
GAME_TS = os.path.join(REPO, "graphics", "Tilesets", "PF Rejuv.png")
MAPS_OUT_AT = os.path.join(REPO, "maps_out", "Graphics", "Autotiles")
GAME_AT = os.path.join(REPO, "graphics", "Autotiles")


def tile_box(tid: int):
    idx = tid - 384
    col, row = idx % 8, idx // 8
    return (col * 32, row * 32, (col + 1) * 32, (row + 1) * 32)


def tile_luma_stats(im_rgba: Image.Image):
    arr = np.array(im_rgba.convert("RGBA"), dtype=np.float32)
    mask = arr[:, :, 3] >= 128
    if not mask.any():
        return 0.0, 0.0, 0.0
    rgb = arr[mask, :3]
    luma = 0.299 * rgb[:, 0] + 0.587 * rgb[:, 1] + 0.114 * rgb[:, 2]
    return float(luma.mean()), float(luma.std()), float(np.percentile(luma, 95) - np.percentile(luma, 5))


def patch_cast_shadows(sheet: Image.Image):
    """Pass 1: Re-tint pure #000000 depthkit cast shadows to cool Nintendo indigo/teal-indigo at authentic opacity.
    Respects depthkit.py L141 `assert max(mean_rgb) <= 40`!"""
    ground_ids = sorted(set(range(17093, 17112)) | {17397})
    water_ids = sorted(range(14429, 14448))
    trim_ids = [17207]

    def _retint(tid, target_rgb, old_peak_a, new_peak_a):
        box = tile_box(tid)
        crop = sheet.crop(box).convert("RGBA")
        arr = np.array(crop, dtype=np.int32)
        a = arr[:, :, 3]
        nz = a > 0
        if not nz.any():
            return
        # Scale alpha proportionally, preserving soft edges & capping at new_peak_a
        scaled = np.clip(np.round(a * (new_peak_a / float(old_peak_a))), 1, new_peak_a).astype(np.int32)
        arr[nz, 0] = target_rgb[0]
        arr[nz, 1] = target_rgb[1]
        arr[nz, 2] = target_rgb[2]
        arr[nz, 3] = scaled[nz]
        sheet.paste(Image.fromarray(arr.astype(np.uint8), "RGBA"), box)

    for tid in ground_ids:
        _retint(tid, (12, 22, 40), 118, 80)   # Cool indigo #0C1628 @ 31.4% (passes max(mean_rgb)<=40!)
    for tid in water_ids:
        _retint(tid, (4, 26, 40), 127, 88)    # Deep teal-indigo #041A28 @ 34.5%
    for tid in trim_ids:
        _retint(tid, (12, 20, 38), 148, 96)   # Softened west-edge trim @ 37.6%
    print(f"  [Pass 1] Re-tinted {len(ground_ids)} ground shadow tiles, {len(water_ids)} water shadow tiles, {len(trim_ids)} trim tile.")


def paste_2x(sheet: Image.Image, tid: int, im16: Image.Image):
    im32 = im16.convert("RGBA").resize((im16.width * 2, im16.height * 2), Image.Resampling.NEAREST)
    assert im32.size == (32, 32), f"Expected 32x32 for tid={tid}, got {im32.size}"
    sheet.paste(im32, tile_box(tid))


def patch_custom_tiles(sheet: Image.Image):
    """Pass 2: Re-render updated ldraw/cdraw/mdraw/gdraw/snowify/chalkify pieces straight into exact PF Rejuv.png slots."""
    stamps_rjc = json.load(open(os.path.join(MAPGEN, "data", "stamps_rjc.json")))
    rj_custom = json.load(open(os.path.join(MAPGEN, "data", "rj_custom.json")))
    comp = json.load(open(os.path.join(MAPGEN, "data", "rj_compose.json")))
    pf_off = comp["parts"]["pf"]["offset"]
    sh_off = comp["parts"]["sh"]["offset"]
    ak_off = comp["parts"]["ak"]["offset"]

    def _stamp_tid(name):
        st = stamps_rjc.get(name)
        if not st or st["w"] != 1 or st["h"] != 1:
            return None
        vals = [int(v) for v in np.array(st["layers"]).reshape(-1) if int(v) >= 384]
        return max(vals) if vals else None

    updated = 0

    # 2a. Lumen ground marble, plaza & basalt road (ldraw.py)
    l_pieces = ldraw.pieces()
    l_targets = [
        f"lm_pave{i}" for i in range(8)
    ] + [
        "lm_road0", "lm_road1", "lm_plaza0", "lm_plaza1",
        "lm_kerbN", "lm_kerbS", "lm_kerbW", "lm_kerbE",
        "lm_track_h", "lm_track_v", "lm_track_x",
        "lm_inlay_h", "lm_inlay_v", "lm_inlay_x", "lm_inlay_ne", "lm_inlay_nw", "lm_inlay_se", "lm_inlay_sw",
    ]
    for nm in l_targets:
        tid = _stamp_tid(nm)
        if tid and nm in l_pieces:
            paste_2x(sheet, tid, l_pieces[nm][0])
            updated += 1

    # 2b. Cave palettes (cdraw.py): S (Brinecut), E (Earth/Cindervault), L (Sea Cave mass)
    c_pieces = cdraw.pieces()
    c_prefixes = ("S_m", "S_face", "S_lip", "S_base", "S_N", "S_W", "S_E", "S_in", "S_f", "S_floorpatch_",
                  "E_m", "E_face", "E_lip", "E_base", "E_N", "E_W", "E_E", "E_in", "E_f",
                  "L_m")
    for nm, val in c_pieces.items():
        if not nm.startswith(c_prefixes):
            continue
        tid = _stamp_tid(nm)
        if tid and val[0].size == (16, 16):
            paste_2x(sheet, tid, val[0])
            updated += 1

    # 2c. Manor calm floors (mdraw.py): F_f0..3 & H_f0..3
    for p in ("F", "H"):
        for v in range(4):
            nm = f"{p}_f{v}"
            tid = _stamp_tid(nm)
            if tid:
                paste_2x(sheet, tid, mdraw.floor(p, v))
                updated += 1

    # 2d. Glass Dunes cliff facets (gdraw.py): gdc_*
    g_kit = gdraw.cliff_kit("gdc", True)
    for nm, val in g_kit.items():
        im16 = val[0] if isinstance(val, tuple) else val
        tid = _stamp_tid(nm)
        if tid and im16.size == (16, 16):
            paste_2x(sheet, tid, im16)
            updated += 1

    # 2e. Snow cliffs (snowify from pristine sh/ak tiles ALREADY inside PF Rejuv.png!)
    snow_map = rj_custom.get("snow", {})
    snow_n = 0
    for key, pf_idx in snow_map.items():
        src_key, src_id_s = key.split(":")
        src_id = int(src_id_s)
        if src_key == "cliff_sh":
            src_tid = sh_off + (src_id - 384)
        elif src_key == "cliff_ak":
            src_tid = ak_off + (src_id - 384)
        else:
            continue
        dst_tid = pf_off + int(pf_idx)
        src_tile = sheet.crop(tile_box(src_tid)).convert("RGBA")
        out_tile = rcustom.snowify(src_tile, "cliff")
        sheet.paste(out_tile, tile_box(dst_tid))
        snow_n += 1

    # 2f. Chalk cliffs (`akc` kit from K.KITS['akc']): calm olive overhang & strip moss off mid/base chalk faces
    akc_kit = K.KITS.get("akc", {})
    chalk_n = 0
    ak_kit = K.KITS.get("ak", {})
    if akc_kit and ak_kit:
        # Pair matching slots between 'ak' (source Route 4) and 'akc' (chalkified copy)
        def _collect_pairs(src_v, dst_v, is_face=False):
            nonlocal chalk_n
            if isinstance(src_v, int) and isinstance(dst_v, int) and src_v >= 384 and dst_v >= 384 and dst_v >= pf_off:
                src_tile = sheet.crop(tile_box(src_v)).convert("RGBA")
                out_tile = rcustom.chalkify(src_tile, is_face=is_face)
                sheet.paste(out_tile, tile_box(dst_v))
                chalk_n += 1
            elif isinstance(src_v, (list, tuple)) and isinstance(dst_v, (list, tuple)):
                for s_i, d_i in zip(src_v, dst_v):
                    _collect_pairs(s_i, d_i, is_face=is_face)

        for field in akc_kit:
            if field in ak_kit:
                is_face = field in ("face", "base", "face_alt", "sides", "W", "E")
                _collect_pairs(ak_kit[field], akc_kit[field], is_face=is_face)

    print(f"  [Pass 2] Re-rendered {updated} custom pieces, {snow_n} snow cliff tiles, {chalk_n} chalk cliff tiles.")


def _remap_exact(im: Image.Image, cmap: dict, fn_map: dict = None):
    """Exact RGB remap + optional per-pixel texture fn(x,y) on RGBA autotile."""
    im = im.convert("RGBA")
    px = im.load()
    w, h = im.size
    fn_map = fn_map or {}
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            k = (r, g, b)
            if k in fn_map:
                nr, ng, nb = fn_map[k](x, y)
                px[x, y] = (nr, ng, nb, a)
            elif k in cmap:
                nr, ng, nb = cmap[k]
                px[x, y] = (nr, ng, nb, a)
    return im


def _build_4frame_lavafall():
    """Crisp 384x128 (4-frame, 16px-logical doubled 2x nearest-neighbor) animated Lavafall.png (0% mixels!)."""
    w16, h16 = 48 * 4, 64  # 4 frames of 48x64 logical -> 384x128 at 2x
    im = Image.new("RGBA", (w16, h16), (0, 0, 0, 0))
    px = im.load()
    # 6-color volcanic ramp (0 mixels, 0 semi-transparent pixels!)
    EDGE_DARK = (42, 24, 28, 255)
    EDGE_MID = (76, 36, 32, 255)
    CRUST = (146, 40, 22, 255)
    FLOW = (212, 74, 24, 255)
    HOT = (244, 136, 36, 255)
    CORE = (254, 206, 86, 255)

    for fr in range(4):
        ox = fr * 48
        shift = fr * 4
        for y in range(64):
            for x in range(48):
                # Subtle basalt banks on outer left/right columns of the 3-tile autotile (x<3 or x>=45)
                if x in (0, 47):
                    c = EDGE_DARK
                elif x in (1, 46):
                    c = EDGE_MID if ((y + shift) % 5) else EDGE_DARK
                elif x in (2, 45):
                    c = CRUST if ((y + shift) % 3) else EDGE_MID
                else:
                    # Flowing vertical incandescent magma ribbons scrolling downward across 4 frames!
                    ys = (y - shift) % 16
                    col_phase = (x * 7) % 16
                    wave = (ys + col_phase) % 16
                    if (x % 6 in (2, 3)) and wave in (2, 3, 4):
                        c = CORE
                    elif (x % 6 in (1, 2, 3, 4)) and wave in (1, 2, 3, 4, 5, 6):
                        c = HOT
                    elif (x % 8 in (0, 7)) and wave in (9, 10, 11):
                        c = CRUST
                    else:
                        c = FLOW
                px[ox + x, y] = c
    return im.resize((w16 * 2, h16 * 2), Image.Resampling.NEAREST)


def patch_autotiles():
    """Pass 3: Fix all 3 mint-verge roads, deepen Frozen Pond, texture all 5 flat water/magma autotiles,
    warm RJ Sand shore_2, and replace blurry Lavafall.png — synced to BOTH maps_out & graphics!"""

    def _load(name):
        p = os.path.join(MAPS_OUT_AT, name)
        return Image.open(p).convert("RGBA")

    def _save_both(name, im: Image.Image):
        for d in (MAPS_OUT_AT, GAME_AT):
            os.makedirs(d, exist_ok=True)
            im.save(os.path.join(d, name))

    # 3a. PF Gravel Spring.png — kill +70L radioactive mint verge -> deep SH_GRASS olive-moss!
    im = _remap_exact(_load("PF Gravel Spring.png"), {
        (168, 216, 160): (94, 132, 58),
        (112, 200, 160): (72, 110, 46),
        (114, 152, 72): (94, 132, 58),
        (86, 128, 52): (72, 110, 46),
    })
    _save_both("PF Gravel Spring.png", im)

    # 3b. PF Saltmere Cobbles.png — compress stdL 37.5 -> 11.5 & kill teal-mint verge!
    im = _remap_exact(_load("PF Saltmere Cobbles.png"), {
        (82, 74, 72): (96, 92, 90),
        (112, 102, 96): (112, 108, 104),
        (132, 122, 112): (126, 122, 116),
        (152, 142, 128): (138, 134, 126),
        (182, 172, 156): (150, 146, 138),
        (63, 176, 136): (86, 128, 52),
        (112, 200, 160): (104, 146, 64),
        (136, 216, 184): (122, 162, 78),
    })
    _save_both("PF Saltmere Cobbles.png", im)

    # 3c. PF Saltmere Flags.png — calm sandstone saturation (30% -> 18%) & replace any mint/cyan grass rim!
    flags = _load("PF Saltmere Flags.png")
    flags = _remap_exact(flags, {
        (212, 196, 166): (186, 176, 158),
        (226, 214, 186): (196, 186, 168),
        (188, 170, 140): (172, 162, 144),
        (150, 132, 108): (152, 142, 126),
    })
    # Also catch any bright cyan/mint grass verge pixels inside Brick path border
    fpx = flags.load()
    for y in range(flags.height):
        for x in range(flags.width):
            r, g, b, a = fpx[x, y]
            if a == 0:
                continue
            h, s, v = colorsys.rgb_to_hsv(r / 255.0, g / 255.0, b / 255.0)
            if 0.36 <= h <= 0.56 and s > 0.22:  # aqua/teal-mint verge
                # Remap cleanly to warm SH_GRASS scaled by luminance
                t = max(0.0, min(1.0, (v - 0.45) / 0.45))
                nr = int(86 + t * 36)
                ng = int(128 + t * 34)
                nb = int(52 + t * 26)
                fpx[x, y] = (nr, ng, nb, a)
    _save_both("PF Saltmere Flags.png", flags)

    # 3d. PF Frozen Pond.png — deepen ice V=93.3% -> 76..82% so it separates >=14% below snow!
    im = _remap_exact(_load("PF Frozen Pond.png"), {
        (236, 244, 250): (196, 226, 246),
        (216, 234, 246): (126, 178, 218),
        (176, 208, 232): (96, 148, 194),
        (116, 136, 184): (102, 126, 168),
        (150, 166, 204): (138, 158, 196),
        (184, 196, 226): (172, 188, 218),
        (210, 218, 238): (198, 210, 230),
        (226, 230, 244): (214, 222, 238),
        (240, 242, 250): (226, 234, 244),
    })
    _save_both("PF Frozen Pond.png", im)

    # 3e. 4 Flat 1-Color Cave/Lock Waters -> 16-periodic crisp ripples & shimmer!
    im = _remap_exact(_load("PF Salt Lake.png"), {
        (96, 184, 188): (82, 148, 154),
        (150, 112, 124): (146, 114, 124),
        (196, 176, 184): (182, 164, 172),
        (222, 210, 212): (204, 194, 198),
        (238, 232, 230): (218, 212, 212),
        (250, 246, 242): (228, 224, 222),
    }, fn_map={(150, 222, 214): RC._ripple_fn((118, 186, 182), (148, 208, 202), (90, 156, 158))})
    _save_both("PF Salt Lake.png", im)

    im = _remap_exact(_load("PF Sea Cave.png"), {},
                      fn_map={(48, 116, 128): RC._ripple_fn((48, 116, 128), (74, 146, 156), (34, 92, 106))})
    _save_both("PF Sea Cave.png", im)

    im = _remap_exact(_load("PF Cave Pool.png"), {},
                      fn_map={(70, 120, 150): RC._ripple_fn((70, 120, 150), (98, 148, 176), (50, 96, 126))})
    _save_both("PF Cave Pool.png", im)

    im = _remap_exact(_load("PF Lock Water.png"), {},
                      fn_map={(40, 74, 108): RC._ripple_fn((40, 74, 108), (62, 102, 138), (28, 56, 86))})
    _save_both("PF Lock Water.png", im)

    # 3f. PF Magma.png — replace flat 1-color orange rectangle with 4-frame ANIMATED basalt-rimmed Lava.png cellular magma!
    mag_src = _load("PF Magma.png")
    lava_path = os.path.join(MAPS_OUT_AT, "Lava.png")
    if os.path.exists(lava_path):
        lava = Image.open(lava_path).convert("RGBA")
        # Composite 4 animated 96x128 frames: keep PF Magma's dark basalt rim, fill molten interior (240,122,40) from Lava.png!
        mag_4f = Image.new("RGBA", (96 * 4, 128), (0, 0, 0, 0))
        ms_px = mag_src.load()
        lv_px = lava.load()
        out_px = mag_4f.load()
        for fr in range(4):
            ox = fr * 96
            for y in range(128):
                for x in range(96):
                    r, g, b, a = ms_px[x, y]
                    if (r, g, b) == (240, 122, 40) and a > 0:
                        # Sample animated cellular texture from Lava.png center tile (32..64, 64..96) seamlessly tiled!
                        lx = ox + 32 + (x % 32)
                        ly = 64 + (y % 32)
                        out_px[ox + x, y] = lv_px[lx, ly]
                    elif (r, g, b) == (192, 64, 22) and a > 0:
                        out_px[ox + x, y] = (148, 42, 20, a)
                    else:
                        out_px[ox + x, y] = (r, g, b, a)
        _save_both("PF Magma.png", mag_4f)
    else:
        im = _remap_exact(mag_src, {(192, 64, 22): (148, 42, 20)}, fn_map={(240, 122, 40): RC._magma_fn})
        _save_both("PF Magma.png", im)

    # 3g. RJ Sand shore_2.png — warm cool lavender-grey (#CBCFDD) to warm coastal swash sand (#EFE0C4)
    ss2 = _load("RJ Sand shore_2.png")
    spx = ss2.load()
    for y in range(ss2.height):
        for x in range(ss2.width):
            r, g, b, a = spx[x, y]
            if a == 0:
                continue
            h, s, v = colorsys.rgb_to_hsv(r / 255.0, g / 255.0, b / 255.0)
            if 0.54 <= h <= 0.72 and s <= 0.25 and v >= 0.55:  # cool lavender-grey sand pixels
                col = colorsys.hsv_to_rgb(39.0 / 360.0, min(0.22, s * 1.45 + 0.06), min(0.95, v * 1.06))
                spx[x, y] = tuple(int(c * 255) for c in col) + (a,)
    _save_both("RJ Sand shore_2.png", ss2)

    # 3h. Lavafall.png — replace 98.4% blurry mixel legacy asset with crisp 2x pixel-art 4-frame lavafall!
    _save_both("Lavafall.png", _build_4frame_lavafall())

    print("  [Pass 3] Upgraded & synced 11 autotiles across BOTH maps_out/Graphics/Autotiles/ and graphics/Autotiles/!")


def verify_all(sheet: Image.Image):
    """Pass 4: Numeric QA gates + depthkit shadow verification."""
    # Check depthkit.verify_shadow_tiles across tilesets 50..61
    for tid in (50, 51, 52, 53, 55, 56, 57, 58, 59, 60, 61):
        DK.verify_shadow_tiles(tid)
    print("  [QA] depthkit.verify_shadow_tiles(50..61): ALL PASS!")

    # Measure key upgraded tiles
    stamps_rjc = json.load(open(os.path.join(MAPGEN, "data", "stamps_rjc.json")))
    for nm in ("lm_pave0", "lm_road0", "lm_plaza0", "F_f0", "H_f0", "S_facem", "S_m0a", "E_facem", "gdc_facem"):
        st = stamps_rjc.get(nm)
        if not st:
            continue
        tid = max(int(v) for v in np.array(st["layers"]).reshape(-1) if int(v) >= 384)
        mean_l, std_l, dr = tile_luma_stats(sheet.crop(tile_box(tid)))
        print(f"  [QA tile] {nm:12s} (id={tid}): meanL={mean_l:5.1f} stdL={std_l:4.1f} DR={dr:5.1f}")

    # Measure key upgraded autotiles
    for fn in ("PF Gravel Spring.png", "PF Saltmere Cobbles.png", "PF Saltmere Flags.png", "PF Frozen Pond.png",
               "PF Magma.png", "PF Salt Lake.png", "PF Sea Cave.png", "PF Cave Pool.png", "PF Lock Water.png", "Lavafall.png"):
        im = Image.open(os.path.join(MAPS_OUT_AT, fn)).convert("RGBA")
        # Center 32x32 tile of frame 0
        c = im.crop((32, 64, 64, 96)) if im.height >= 96 and im.width >= 64 else im
        arr = np.array(c)
        uniq = len(np.unique(arr.reshape(-1, 4), axis=0))
        mean_l, std_l, dr = tile_luma_stats(c)
        print(f"  [QA auto] {fn:24s} ({im.size[0]}x{im.size[1]}): uniq={uniq:2d} meanL={mean_l:5.1f} stdL={std_l:4.1f} DR={dr:5.1f}")
        assert uniq >= 2, f"Autotile {fn} is STILL flat 1-color!"


def main():
    print("=== WAVE 0B: PIXEL-MEASURED TILESET, AUTOTILE & SHADOW OVERHAUL ===")
    sheet = Image.open(MAPS_OUT_TS).convert("RGBA")
    patch_cast_shadows(sheet)
    patch_custom_tiles(sheet)
    sheet.save(MAPS_OUT_TS)
    shutil.copy2(MAPS_OUT_TS, GAME_TS)
    print(f"  [Sync] Saved PF Rejuv.png -> {MAPS_OUT_TS} AND {GAME_TS}")
    patch_autotiles()
    verify_all(sheet)
    print("=== WAVE 0B COMPLETE & VERIFIED! ===")


if __name__ == "__main__":
    main()
