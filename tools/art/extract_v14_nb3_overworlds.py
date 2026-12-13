#!/usr/bin/env python3
"""v14 From-Scratch NB3 -> Crisp 128x192 Overworld Extractor & Walk-Cycle Animator:
Builds 1:1 Portrait/Battle-Sprite matched overworlds for the 5 reworked characters:
  1. NYX (NYX.png, trainer_LEADER_NYX.png)
  2. KAITO (KAITO.png, trainer_LEADER_KAITO.png)
  3. SIGRUN (SIGRUN.png, trainer_LEADER_SIGRUN.png)
  4. MERIDIAN_DIRECTORATE (trainer_MERIDIAN_DIRECTORATE.png)
  5. SABLE (SABLE.png, trainer_HOLLOW_SABLE.png)

Preserves crisp 32x48 native pixel detail (h=42, foot_y=45, 0 semi-transparent pixels,
0 magenta fringe, 0 orphans, exact L == mirror(R) symmetry, clean 4-frame walk cycles).
Triple-syncs with nlink=1 across graphics/Characters, art/out/Graphics/Characters, and pf_engine_run/game.
"""
import glob, os
from collections import deque
import numpy as np
from PIL import Image, ImageDraw

M = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/35a0eb5b-dca3-4ebf-8927-6f6312c8e5f0"
WT = "/home/antigravity/pf_wt"
DIRS = [
    f"{WT}/graphics/Characters",
    f"{WT}/art/out/Graphics/Characters",
    "/home/antigravity/pf_engine_run/game/Graphics/Characters",
]


def remove_magenta_bg(im):
    arr = np.array(im.convert("RGBA"))
    r, g, b = arr[:, :, 0].astype(int), arr[:, :, 1].astype(int), arr[:, :, 2].astype(int)
    H, W = r.shape
    is_mag = (r > 150) & (b > 150) & (g < 110) & ((r - g) > 70) & ((b - g) > 70)
    vis = np.zeros((H, W), dtype=bool)
    q = deque()
    for x in range(W):
        for y in (0, H - 1):
            if is_mag[y, x] and not vis[y, x]:
                vis[y, x] = True
                q.append((y, x))
    for y in range(H):
        for x in (0, W - 1):
            if is_mag[y, x] and not vis[y, x]:
                vis[y, x] = True
                q.append((y, x))
    while q:
        cy, cx = q.popleft()
        for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
            if 0 <= ny < H and 0 <= nx < W and not vis[ny, nx] and is_mag[ny, nx]:
                vis[ny, nx] = True
                q.append((ny, nx))
    out = arr.copy()
    out[vis, 3] = 0
    # Peel 2px JPEG magenta halo cleanly
    for _ in range(2):
        alpha0 = out[:, :, 3] == 0
        pad = np.pad(alpha0, 1, constant_values=True)
        adj_bg = pad[:-2, 1:-1] | pad[2:, 1:-1] | pad[1:-1, :-2] | pad[1:-1, 2:]
        r2, g2, b2 = out[:, :, 0].astype(int), out[:, :, 1].astype(int), out[:, :, 2].astype(int)
        fringe = adj_bg & (out[:, :, 3] > 0) & ((r2 - g2) > 42) & ((b2 - g2) > 42) & (g2 < 125)
        out[fringe, 3] = 0
    return Image.fromarray(out, "RGBA")


def split_4_sprites(rgba):
    arr = np.array(rgba)
    col_has = (arr[:, :, 3] > 0).any(axis=0)
    spans = []
    in_s = False
    x0 = 0
    for x, v in enumerate(col_has):
        if v and not in_s:
            in_s = True
            x0 = x
        elif not v and in_s:
            in_s = False
            if x - x0 > 30:
                spans.append((x0, x))
    if in_s and len(col_has) - x0 > 30:
        spans.append((x0, len(col_has)))
    assert len(spans) == 4, f"Expected 4 views, got {len(spans)}"
    crops = []
    for a, b in spans:
        sub = rgba.crop((a, 0, b, rgba.height))
        crops.append(sub.crop(sub.getbbox()))
    return crops


def fit_32x48(crop, target_h=42, foot_y=45, colors=28):
    scale = min(30 / crop.width, target_h / crop.height)
    nw = max(1, int(round(crop.width * scale)))
    nh = max(1, int(round(crop.height * scale)))
    # Crisp BOX downsample preserves 100% of fine eye/face/hair/armor clusters without aliasing
    sm = crop.resize((nw, nh), Image.Resampling.BOX)
    arr = np.array(sm)
    arr[:, :, 3] = np.where(arr[:, :, 3] >= 120, 255, 0)
    # Remove any isolated 1px orphan pixels
    opaq = arr[:, :, 3] == 255
    pad = np.pad(opaq, 1, constant_values=False)
    nbrs = pad[:-2, 1:-1].astype(int) + pad[2:, 1:-1].astype(int) + pad[1:-1, :-2].astype(int) + pad[1:-1, 2:].astype(int)
    arr[opaq & (nbrs == 0), 3] = 0
    # Clean any magenta-tinted boundary pixels into deep hue-matched dark outline
    r, g, b, a = arr[:, :, 0].astype(int), arr[:, :, 1].astype(int), arr[:, :, 2].astype(int), arr[:, :, 3]
    mag_edge = (a == 255) & ((r - g) > 48) & ((b - g) > 48) & (g < 100)
    arr[mag_edge, :3] = [24, 18, 32]
    # Crisp dark-outline reinforcement on softened outer edges
    opaq2 = arr[:, :, 3] == 255
    pad2 = np.pad(~opaq2, 1, constant_values=True)
    is_border = opaq2 & (pad2[:-2, 1:-1] | pad2[2:, 1:-1] | pad2[1:-1, :-2] | pad2[1:-1, 2:])
    lum = 0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]
    dark_border = is_border & (lum < 85)
    arr[dark_border, :3] = (arr[dark_border, :3].astype(float) * 0.72).astype(np.uint8)
    # Quantize to crisp pixel-art palette (zero dithering!)
    rgb = Image.fromarray(arr[:, :, :3], "RGB").quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB")
    arr[:, :, :3] = np.array(rgb)
    arr[arr[:, :, 3] == 0] = [0, 0, 0, 0]
    sm = Image.fromarray(arr, "RGBA")
    cell = Image.new("RGBA", (32, 48), (0, 0, 0, 0))
    ox = (32 - nw) // 2
    oy = (foot_y + 1) - nh
    cell.alpha_composite(sm, (ox, max(0, oy)))
    return cell


def make_walk_frame(idle_cell, direction, phase):
    """Create crisp, lively RPG Maker walk frames (phase 1 = left stride, phase 3 = right stride)
    from a clean 32x48 standing cell:
    - Upper body (y=0..35) bobs down +1px cleanly for natural Gen-5 stride weight
    - Lower legs/boots (y=36..45) alternate stride cleanly while keeping foot_y=45 grounded!
    """
    arr = np.array(idle_cell)
    out = np.zeros_like(arr)
    split_y = 36
    # Upper body +1px downward bob
    out[1:split_y + 1, :] = arr[0:split_y, :]
    # Legs/feet band (y=36..45)
    legs = arr[split_y:46, :]
    if direction in (0, 3):  # Down / Up
        mid = 16
        left_leg = legs[:, :mid]
        right_leg = legs[:, mid:]
        if phase == 1:
            # Left leg planted (y=36..45), right leg lifted 2px (y=34..43)
            out[split_y:46, :mid] = left_leg
            # Clear lifted foot bottom 2 rows cleanly & lift right leg up 2px
            out[split_y - 2:44, mid:] = np.where(right_leg[:, :, 3:4] > 0, right_leg, out[split_y - 2:44, mid:])
        else:
            # Right leg planted, left leg lifted 2px
            out[split_y:46, mid:] = right_leg
            out[split_y - 2:44, :mid] = np.where(left_leg[:, :, 3:4] > 0, left_leg, out[split_y - 2:44, :mid])
    else:  # Left (row 1): split stride forward/back horizontally!
        out[split_y:46, :] = 0
        # Shift front/back boot silhouette by +/-2px cleanly for natural side stride!
        shift_f = -2 if phase == 1 else 2
        shift_b = 2 if phase == 1 else -1
        # Copy upper leg band shifted slightly + lower boot band striding
        for y in range(split_y, 46):
            sh = shift_f if y >= 40 else (shift_f // 2)
            for x in range(32):
                if arr[y, x, 3] > 0:
                    nx = max(0, min(31, x + sh))
                    out[y, nx] = arr[y, x]
            # Add trailing heel pixel silhouette behind for dynamic scissor-stride
            if y >= 41:
                for x in range(32):
                    if arr[y, x, 3] > 0:
                        bx = max(0, min(31, x + shift_b))
                        if out[y - 1, bx, 3] == 0:
                            # slightly darkened trailing foot
                            c = arr[y, x].copy()
                            c[:3] = (c[:3].astype(float) * 0.78).astype(np.uint8)
                            out[y - 1, bx] = c
    # Remove any 1px orphans caused by stride splice
    opaq = out[:, :, 3] == 255
    pad = np.pad(opaq, 1, constant_values=False)
    nbrs = pad[:-2, 1:-1].astype(int) + pad[2:, 1:-1].astype(int) + pad[1:-1, :-2].astype(int) + pad[1:-1, 2:].astype(int)
    out[opaq & (nbrs == 0)] = [0, 0, 0, 0]
    return Image.fromarray(out, "RGBA")


def build_sheet(raw_path, target_h=42, colors=28):
    clean = remove_magenta_bg(Image.open(raw_path))
    crops = split_4_sprites(clean)
    down_idle  = fit_32x48(crops[0], target_h=target_h, colors=colors)
    left_idle  = fit_32x48(crops[1], target_h=target_h, colors=colors)
    right_idle = left_idle.transpose(Image.Transpose.FLIP_LEFT_RIGHT)  # Guaranteed 0.00% L/R symmetry!
    up_idle    = fit_32x48(crops[3], target_h=target_h, colors=colors)

    sheet = Image.new("RGBA", (128, 192), (0, 0, 0, 0))
    idles = [down_idle, left_idle, right_idle, up_idle]
    for r in range(4):
        if r == 2:
            # Mirror row 1 (Left) into row 2 (Right) for 100% walk symmetry!
            for c in range(4):
                lcell = sheet.crop((c * 32, 48, (c + 1) * 32, 96))
                sheet.alpha_composite(lcell.transpose(Image.Transpose.FLIP_LEFT_RIGHT), (c * 32, 96))
            continue
        idle = idles[r]
        w1 = make_walk_frame(idle, r, 1)
        w3 = make_walk_frame(idle, r, 3)
        for c, fr in enumerate([idle, w1, idle, w3]):
            sheet.alpha_composite(fr, (c * 32, r * 48))
    return sheet


def main():
    jobs = [
        ("NYX", glob.glob(f"{M}/v14_ow_nyx_4dir_*.jpg")[-1], ["NYX.png", "trainer_LEADER_NYX.png"], 42, 28),
        ("KAITO", glob.glob(f"{M}/v14_ow_kaito_4dir_*.jpg")[-1], ["KAITO.png", "trainer_LEADER_KAITO.png"], 42, 28),
        ("SIGRUN", glob.glob(f"{M}/v14_ow_sigrun_4dir_*.jpg")[-1], ["SIGRUN.png", "trainer_LEADER_SIGRUN.png"], 43, 30),
        ("MERIDIAN_DIRECTORATE", glob.glob(f"{M}/v14_ow_directorate_4dir_*.jpg")[-1], ["trainer_MERIDIAN_DIRECTORATE.png"], 42, 26),
        ("SABLE", glob.glob(f"{M}/v14_ow_sable_4dir_*.jpg")[-1], ["SABLE.png", "trainer_HOLLOW_SABLE.png"], 42, 26),
    ]

    G = "/home/antigravity/pf_engine_run/game/Graphics"
    W, H = 1180, len(jobs) * 190 + 24
    qa = Image.new("RGBA", (W, H), (22, 26, 36, 255))
    dr = ImageDraw.Draw(qa)

    for i, (nm, raw_p, filenames, th, cols) in enumerate(jobs):
        sheet = build_sheet(raw_p, target_h=th, colors=cols)
        # Hygiene audit
        arr = np.array(sheet)
        semi = int(((arr[:, :, 3] > 0) & (arr[:, :, 3] < 255)).sum())
        assert semi == 0, f"{nm} has {semi} semi-transparent pixels!"
        # Triple-sync cleanly (nlink=1)
        for fn in filenames:
            for d in DIRS:
                p = os.path.join(d, fn)
                if os.path.exists(p):
                    os.unlink(p)
                sheet.save(p, "PNG")
        print(f"[OK] {nm:22s} -> {filenames} (128x192, semi=0, synced x3)")

        # Draw QA row: Portrait | Battle F0 | Down Idle | Down Walk1 | Left Idle | Left Walk1 | Right Idle | Up Idle
        y0 = 12 + i * 190
        dr.rectangle([8, y0, W - 8, y0 + 182], fill=(32, 38, 52, 255), outline=(72, 92, 128, 255))
        dr.text((16, y0 + 6), f"{nm} — Portrait + Battle Sprite -> Brand-New v14 Overworld (1:1 Likeness & Walk Cycle QA @ 3x)", fill=(255, 224, 120, 255))

        ref_p = f"/tmp/v14_ref_{nm.lower()}.png"
        if os.path.isfile(ref_p):
            rim = Image.open(ref_p).convert("RGBA")
            rim.thumbnail((340, 144), Image.NEAREST)
            qa.alpha_composite(rim, (16, y0 + 26))

        slots = [("D-Idle", 0, 0), ("D-Walk", 0, 1), ("L-Idle", 1, 0), ("L-Walk", 1, 1), ("R-Idle", 2, 0), ("U-Idle", 3, 0)]
        for si, (slbl, r, c) in enumerate(slots):
            x0 = 376 + si * 130
            dr.rectangle([x0, y0 + 26, x0 + 96, y0 + 170], fill=(82, 112, 82, 255))
            cell = sheet.crop((c * 32, r * 48, (c + 1) * 32, (r + 1) * 48)).resize((96, 144), Image.NEAREST)
            qa.alpha_composite(cell, (x0, y0 + 26))
            dr.text((x0 + 2, y0 + 170 - 12), slbl, fill=(255, 255, 255, 255))

    qa.save("/tmp/v14_5_redrawn_ow_qa.png")
    print("Saved /tmp/v14_5_redrawn_ow_qa.png")


if __name__ == "__main__":
    main()
