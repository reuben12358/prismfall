#!/usr/bin/env python3
"""
Sister-Game Master Overworld Redraw — Hero Cast Wave 1 (12 Core Characters + Aliases)
Pokémon Prismfall — Rejuvenation / Desolation / Gen-5 B2W2 Pixel-Art Craft Standard

Format:
  - 128x192 PNG (4x4 grid of 32x48 exact2x cells = 16x24 native pixels doubled NEAREST)
  - Rows: 0=Down, 1=Left, 2=Right (exact 100.0% mirror of Left), 3=Up
  - Cols: 0=Idle, 1=StepL, 2=Idle, 3=StepR
  - Foot baseline: foot_y == 45 (native y_max == 22) across all 16 frames
  - Hue-shifted colored outlines (ZERO pure #000000 outlines)
  - 4-5 tone volumetric sculpted hair, expressive 2px bright eyes, zero side-profile beak noses
  - Authentic +1px downward walk bob with swinging arms, coat hems/capes/hair, and alternating boots
  - Zero semi-transparent pixels (semi == 0), zero orphan pixels (orphans == 0)
  - Triple-sync (nlink == 1, SHA-256 identical) to:
      1. /home/antigravity/pf_wt/graphics/Characters/
      2. /home/antigravity/pf_wt/art/out/Graphics/Characters/
      3. /home/antigravity/pf_engine_run/game/Graphics/Characters/
"""

from __future__ import annotations

import hashlib
import os
import shutil
from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np

SYNC_DIRS = [
    Path("/home/antigravity/pf_wt/graphics/Characters"),
    Path("/home/antigravity/pf_wt/art/out/Graphics/Characters"),
    Path("/home/antigravity/pf_engine_run/game/Graphics/Characters"),
]
TR_DIR = Path("/home/antigravity/pf_wt/graphics/Trainers")
PORT_DIR = Path("/home/antigravity/pf_wt/graphics/Portraits")
BEFORE_DIR = Path("/tmp/v13_hero_ow_before")
SHOWCASE_PATH = Path(
    "/home/antigravity/.gemini/jetski/brain/v1/default/"
    "jetski_remote_agents_3p_devbox/35a0eb5b-dca3-4ebf-8927-6f6312c8e5f0/"
    "previews/v13_sister_grade_overworlds.png"
)


def hex_rgba(h: str) -> tuple[int, int, int, int]:
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255)


def compose_step(idle: list[str], body_rows: list[str], head_split: int = 13) -> list[str]:
    """Shift idle head [0:head_split] down +1px for authentic Gen-5/Desolation walk bob,
    then attach hand-sculpted lower body/arms/legs/coat-hem rows."""
    expected_body = 24 - (head_split + 1)
    assert len(idle) == 24, f"idle len {len(idle)} != 24"
    assert len(body_rows) == expected_body, (
        f"body_rows len {len(body_rows)} != expected {expected_body} (head_split={head_split})"
    )
    return ["." * 16] + idle[:head_split] + body_rows


def render_grid(grid: list[str], palette: dict[str, tuple[int, int, int, int]], label: str) -> np.ndarray:
    assert len(grid) == 24, f"{label}: expected 24 rows, got {len(grid)}"
    arr = np.zeros((24, 16, 4), dtype=np.uint8)
    for y, row in enumerate(grid):
        assert len(row) == 16, f"{label} row {y}: len {len(row)} != 16 -> {row!r}"
        for x, ch in enumerate(row):
            if ch == ".":
                continue
            if ch not in palette:
                raise KeyError(f"{label}: unknown key {ch!r} at ({x},{y})")
            arr[y, x] = palette[ch]
    return arr


def build_charset(name: str, spec: dict) -> Image.Image:
    pal = {k: hex_rgba(v) for k, v in spec["palette"].items()}
    hs = spec.get("head_split", 13)

    d0_g = spec["down_idle"]
    d1_g = spec["down_step_l"] if len(spec["down_step_l"]) == 24 else compose_step(d0_g, spec["down_step_l"], hs)
    d3_g = spec["down_step_r"] if len(spec["down_step_r"]) == 24 else compose_step(d0_g, spec["down_step_r"], hs)

    l0_g = spec["left_idle"]
    l1_g = spec["left_step_l"] if len(spec["left_step_l"]) == 24 else compose_step(l0_g, spec["left_step_l"], hs)
    l3_g = spec["left_step_r"] if len(spec["left_step_r"]) == 24 else compose_step(l0_g, spec["left_step_r"], hs)

    u0_g = spec["up_idle"]
    u1_g = spec["up_step_l"] if len(spec["up_step_l"]) == 24 else compose_step(u0_g, spec["up_step_l"], hs)
    u3_g = spec["up_step_r"] if len(spec["up_step_r"]) == 24 else compose_step(u0_g, spec["up_step_r"], hs)

    d0 = render_grid(d0_g, pal, f"{name}.d0")
    d1 = render_grid(d1_g, pal, f"{name}.d1")
    d3 = render_grid(d3_g, pal, f"{name}.d3")

    l0 = render_grid(l0_g, pal, f"{name}.l0")
    l1 = render_grid(l1_g, pal, f"{name}.l1")
    l3 = render_grid(l3_g, pal, f"{name}.l3")

    # Right MUST be 100.0% horizontal mirror of Left
    r0 = l0[:, ::-1, :].copy()
    r1 = l1[:, ::-1, :].copy()
    r3 = l3[:, ::-1, :].copy()

    u0 = render_grid(u0_g, pal, f"{name}.u0")
    u1 = render_grid(u1_g, pal, f"{name}.u1")
    u3 = render_grid(u3_g, pal, f"{name}.u3")

    rows = [
        [d0, d1, d0, d3],
        [l0, l1, l0, l3],
        [r0, r1, r0, r3],
        [u0, u1, u0, u3],
    ]
    native = np.zeros((96, 64, 4), dtype=np.uint8)
    for r_idx, cols in enumerate(rows):
        for c_idx, cell in enumerate(cols):
            native[r_idx * 24 : (r_idx + 1) * 24, c_idx * 16 : (c_idx + 1) * 16] = cell

    im_native = Image.fromarray(native, "RGBA")
    return im_native.resize((128, 192), Image.Resampling.NEAREST)


def verify_charset(name: str, im: Image.Image) -> dict:
    assert im.size == (128, 192), f"{name}: wrong size {im.size}"
    arr = np.array(im.convert("RGBA"))
    exact2x = bool(
        np.array_equal(arr[0::2, 0::2], arr[0::2, 1::2])
        and np.array_equal(arr[0::2, 0::2], arr[1::2, 0::2])
        and np.array_equal(arr[0::2, 0::2], arr[1::2, 1::2])
    )
    assert exact2x, f"{name}: not exact2x!"
    semi = int(((arr[:, :, 3] > 0) & (arr[:, :, 3] < 255)).sum())
    assert semi == 0, f"{name}: semi-transparent pixels = {semi}"

    nat = arr[0::2, 0::2]
    # Check Left == mirror(Right)
    l_row = nat[24:48, :]
    r_row = nat[48:72, :]
    mirror_diffs = 0
    for c in range(4):
        lc = l_row[:, c * 16 : (c + 1) * 16]
        rc = r_row[:, c * 16 : (c + 1) * 16]
        mirror_diffs += int((lc[:, ::-1, :] != rc).any(axis=2).sum())
    assert mirror_diffs == 0, f"{name}: L/R mirror diff = {mirror_diffs}"

    # Check foot_y and orphans per cell
    orphans = 0
    foot_ys = []
    for r in range(4):
        for c in range(4):
            cell = nat[r * 24 : (r + 1) * 24, c * 16 : (c + 1) * 16]
            mask = cell[:, :, 3] > 0
            ys, xs = np.where(mask)
            assert len(ys) > 0, f"{name}: empty cell ({r},{c})"
            fy = int(ys.max()) * 2 + 1
            foot_ys.append(fy)
            assert fy == 45, f"{name}: cell ({r},{c}) foot_y={fy} != 45"
            # Orphan check (opaque pixel with 0 opaque 4-neighbors)
            padded = np.pad(mask, 1, mode="constant", constant_values=False)
            nbrs = (
                padded[:-2, 1:-1].astype(int)
                + padded[2:, 1:-1].astype(int)
                + padded[1:-1, :-2].astype(int)
                + padded[1:-1, 2:].astype(int)
            )
            orphans += int((mask & (nbrs == 0)).sum())
    assert orphans == 0, f"{name}: orphans = {orphans}"

    op = nat[nat[:, :, 3] == 255][:, :3]
    pure_black = int(((op[:, 0] == 0) & (op[:, 1] == 0) & (op[:, 2] == 0)).sum())
    assert pure_black == 0, f"{name}: pure #000000 pixels = {pure_black}"
    n_colors = len(np.unique(op.reshape(-1, 3), axis=0))
    return {
        "size": im.size,
        "exact2x": exact2x,
        "semi": semi,
        "orphans": orphans,
        "mirror_diffs": mirror_diffs,
        "foot_min": min(foot_ys),
        "foot_max": max(foot_ys),
        "colors": n_colors,
        "pure_black": pure_black,
    }


SPECS: dict[str, dict] = {}

# ==============================================================================
# 1. KESTREL (KESTREL.png & trainer_RIVAL_KESTREL.png)
# Deep sapphire-indigo spiky hair (5 stops) with central dipping bang & cerulean sheen,
# sharp bright cobalt rival eyes, dramatic crimson-lined high-collar dark longcoat,
# gleaming gold/bronze Eclipse Gauntlet on right forearm!
# ==============================================================================
SPECS["KESTREL"] = {
    "files": ["KESTREL.png", "trainer_RIVAL_KESTREL.png"],
    "trainer": "RIVAL_KESTREL.png",
    "portrait": "KESTREL_neutral.png",
    "head_split": 13,
    "palette": {
        # Hair (5 stops: deeper moody sapphire-indigo matching portrait & battle sprite 1:1)
        "h": "#121833",  # midnight-navy outline
        "H": "#1d2c5a",  # deep sapphire shadow
        "b": "#2a4588",  # rich royal-indigo mid
        "B": "#4670c4",  # vivid cerulean highlight
        "L": "#78a6ec",  # sharp specular tip sheen
        # Skin (4 stops)
        "o": "#754337",  # warm umber outline
        "s": "#d69b7e",  # skin shade
        "S": "#f4c8a8",  # skin base
        "P": "#ffe4cc",  # skin highlight
        # Eyes (vivid cobalt rival eyes)
        "e": "#12245c",  # sharp dark-navy lash
        "E": "#3c8eff",  # vivid cobalt iris
        "w": "#f0f6ff",  # crisp sclera / inner shirt
        # High-collar dark midnight longcoat
        "k": "#181a2c",  # coat outline
        "c": "#262940",  # coat deep fold
        "C": "#393e5c",  # coat mid
        "d": "#545b82",  # coat shoulder/lapel sheen
        # Crimson high-collar & coat lining
        "r": "#781424",  # crimson dark
        "R": "#cc243a",  # vivid crimson
        "a": "#f25062",  # crimson highlight
        # Gold/bronze Eclipse Gauntlet (right forearm) + belt buckle
        "g": "#7d5018",  # bronze shadow
        "G": "#d89c32",  # gold mid
        "Y": "#fae278",  # gold gleam
        # Boots
        "n": "#1b2034",  # boot outline
        "N": "#343b56",  # boot mid
        "m": "#525c7c",  # boot highlight
    },
    "down_idle": [
        "................",
        ".....hhhhh......",
        "...hhHBBBHhh....",
        "..hHBLbBbLBHh...",
        ".hHBBbbBbbBBHh..",
        ".hHbbBBBBBbbHh..",
        "hHbbHHbBbHHbbHh.",
        ".hHbHbbBbbHbHh..",
        ".hHbPSbHbSPbHh..",
        "..hSPeEbEePSh...",
        "..hSwESbSEwSh...",
        "..hSSSPPPSSSh...",
        "...oSSPPPSSo....",
        "..krRoSSSooRrk..",
        ".kCRaRkwkRaRCk..",
        ".kCdrRkwkRrdCk..",
        ".kCCkckwkckGYk..",
        ".kCdkcCkCckGgk..",
        "..kSkcCGCckgok..",
        "..kCcrCkcrcCk...",
        "...kCrk.krCk....",
        "...nNmk.kmNn....",
        "....nn...nn.....",
        "................",
    ],
    "down_step_l": [
        "..krRoSSSooRrk..",
        ".kCRaRkwkRaRCk..",
        ".kCdrRkwkRrdCk..",
        ".kCCkckwkckGYk..",
        ".kSkccCkCckgGk..",
        "..kkcrCGCckgok..",
        "...kCrCkcrCk....",
        "...nNmkkkrCk....",
        "....nn...nn.....",
        "................",
    ],
    "down_step_r": [
        "..krRoSSSooRrk..",
        ".kCRaRkwkRaRCk..",
        ".kCdrRkwkRrdCk..",
        ".kCdkckwkckGYk..",
        ".kCCkcCkCckGGk..",
        "..kSkcCGCcrkk...",
        "...kCrkCcrCk....",
        "...kCrkknNmk....",
        "....nn...nn.....",
        "................",
    ],
    "left_idle": [
        "................",
        ".....hhhhhh.....",
        "...hhHBBBLHhh...",
        "..hHBLbBBBBbHh..",
        ".hHBBbbBBbbBBHh.",
        ".hHbbBBBBBbbBHh.",
        "hHbbHHbBBbHbbHh.",
        ".hHbbbbbBBHbbHh.",
        "..hHbSbbBBHbbh..",
        "..oSPbSHbBHbbh..",
        "..oPeEPHbBHbh...",
        "..oPwESbHHbh....",
        "...oSPsPHhh.....",
        "....krRRoCk.....",
        "...kCRaRdCCk....",
        "...kCrCCdCCk....",
        "...kCkGGdCCk....",
        "...kCkYGdCCk....",
        "...kCkgkdCCk....",
        "....kCrcCCCk....",
        "....krCNmCk.....",
        ".....nNmmn......",
        "......nnn.......",
        "................",
    ],
    "left_step_l": [
        "....krRRoCk.....",
        "...kCRaRdCCk....",
        "...kCrCCdCCk....",
        "...kCkCCkGGk....",
        "...kCkCCkYGk....",
        "...kCrCCkgCk....",
        "...kCrcCCCcCk...",
        "...nNmk..knNk...",
        "....nn....nn....",
        "................",
    ],
    "left_step_r": [
        "....krRRoCk.....",
        "...kCRaRdCCk....",
        "...kCrCdCCk.....",
        "..kGGkCCdCCk....",
        "..kYGkCCdCCk....",
        "...kgkCrCCCk....",
        "...kCrkCCrcCk...",
        "....nNk.knNmk...",
        "....nn...nnn....",
        "................",
    ],
    "up_idle": [
        "................",
        ".....hhhhh......",
        "...hhHBBBHhh....",
        "..hHBLbBbLBHh...",
        ".hHBBbbBbbBBHh..",
        ".hHbbBBBBBbbHh..",
        "hHbbHBBBBBbbHHh.",
        ".hHbbHBBBBHbbHh.",
        ".hHHbHHBBHHbHHh.",
        "..hHHbHHHHbHHh..",
        "..hHHHbHHbHHHh..",
        "...hhHbHHbHhh...",
        "....hhHHHHhh....",
        "..krRrrrrrrRrk..",
        ".kCRaRCCCCRaRCk.",
        ".kCdCCdCCdCCdCk.",
        ".kCCkCdCCdCkGYk.",
        ".kCCkCCCCCCkGgk.",
        "..kSkCCCCCCkgok.",
        "..kCCcCccCcCCk..",
        "...kCCk..kCCk...",
        "...nNmk..kmNn...",
        "....nn....nn....",
        "................",
    ],
    "up_step_l": [
        "..krRrrrrrrRrk..",
        ".kCRaRCCCCRaRCk.",
        ".kCdCCdCCdCCdCk.",
        ".kCCkCdCCdCkGYk.",
        ".kSkcCCCCCCkgGk.",
        "..kkcCCccCCkgok.",
        "...kCCcCCkCCk...",
        "...nNmkk.kCCk...",
        "....nn....nn....",
        "................",
    ],
    "up_step_r": [
        "..krRrrrrrrRrk..",
        ".kCRaRCCCCRaRCk.",
        ".kCdCCdCCdCCdCk.",
        ".kCCkCdCCdCkGYk.",
        ".kCCkCCCCCCkGGk.",
        "..kSkcCCccCkkg..",
        "...kCCkCCcCCk...",
        "...kCCk.kkmNn...",
        "....nn....nn....",
        "................",
    ],
}

# ==============================================================================
# 2. NYX (NYX.png & trainer_LEADER_NYX.png)
# Glossy midnight-jet-violet asymmetrical hair (5 stops) cascading over her right
# shoulder, sharp luminous golden-amber eyes, silver hoop earring, plush velvet
# burgundy capelet with gleaming silver crescent clasp, sleek dark plum coat!
# ==============================================================================
SPECS["NYX"] = {
    "files": ["NYX.png", "trainer_LEADER_NYX.png"],
    "trainer": "LEADER_NYX.png",
    "portrait": "NYX_neutral.png",
    "head_split": 13,
    "palette": {
        # Hair (5 stops: richer midnight-jet-violet matching portrait & battle sprite 1:1)
        "h": "#170c24",  # deep midnight-plum outline
        "H": "#27153a",  # dark indigo-plum shadow
        "v": "#3e245a",  # rich dark violet mid
        "V": "#644288",  # amethyst highlight
        "L": "#9672bc",  # glossy lavender specular sheen
        # Cool porcelain skin
        "o": "#6c424a",  # skin outline
        "s": "#cc9c94",  # skin shade
        "S": "#ecd0c4",  # skin base
        "P": "#fff0e8",  # skin highlight
        # Luminous golden-amber eyes
        "e": "#3e1c0a",  # dark lash
        "E": "#f4ba2a",  # vivid gold-amber iris
        "w": "#fff8d4",  # bright specular eye glint
        # Velvet burgundy capelet
        "m": "#380d22",  # burgundy outline
        "M": "#66183c",  # burgundy deep fold
        "b": "#982a5a",  # plush velvet mid
        "B": "#c84c80",  # velvet highlight
        # Silver crescent clasp & earring
        "a": "#94a6c4",  # silver shade
        "A": "#f2f6ff",  # gleaming silver
        # Tailored midnight-plum coat & boots
        "k": "#1b1328",  # coat outline
        "c": "#2d2242",  # coat shadow
        "C": "#443660",  # coat mid
        "d": "#625084",  # coat sheen
        "n": "#181122",  # boot outline
        "N": "#362a4c",  # boot mid
    },
    "down_idle": [
        "................",
        "....hhhhhhh.....",
        "..hhHVVLVVHhh...",
        ".hHVLVvvvVLVHh..",
        ".hHVVvvVvvVVHh..",
        "hHVvHHvvvHHvVHh.",
        "hHvvHvvvvvHvvHh.",
        "hHvvHvvSPPvvvHh.",
        "hHvvvSPPPPSvvHh.",
        "hHvSPeESSEeSPh..",
        "hHvSwESSSSEwSAh.",
        "hHvvSSPPPPSSSh..",
        "hHvvSoSPPSoSh...",
        ".hHvmmMbBmmh....",
        ".hHvmMBbAbBMm...",
        ".hHvmMBbbBbBMm..",
        "..hvmMbbbbBMk...",
        "..kcmMMbbMMck...",
        "..kSkcCccCckSk..",
        "...kcCdckdCck...",
        "...kCck..kcCk...",
        "...nNck..kcNn...",
        "....nn....nn....",
        "................",
    ],
    "down_step_l": [
        ".hHvmmMbBmmh....",
        ".hHvmMBbAbBMm...",
        ".hHvmMBbbBbBMm..",
        "..hvmMbbbbBMk...",
        "..kSkmMMbbMck...",
        "...kccCccCckSk..",
        "...kCckdCckk....",
        "...nNck.kcCk....",
        "....nn...nn.....",
        "................",
    ],
    "down_step_r": [
        ".hHvmmMbBmmh....",
        ".hHvmMBbAbBMm...",
        ".hHvmMBbbBbBMm..",
        "..hvmMbbbbBMk...",
        "..kcmMMbbMMkSk..",
        "..kSkcCccCckk...",
        "....kcCdckCck...",
        "...kCck.kcNn....",
        "....nn...nn.....",
        "................",
    ],
    "left_idle": [
        "................",
        "....hhhhhhh.....",
        "..hhHVVLVVHhh...",
        ".hHVLVvvvvVVHh..",
        ".hHVvvvVVvvVVHh.",
        ".hHvvHHvvvVvVHh.",
        ".hHvvSvvvvVvVHh.",
        "..hHvSSvvvVvVHh.",
        "..oPSSvvvVVvVHh.",
        "..oPSeEvvVvvVHh.",
        "..oPSwEvvHvvVHh.",
        "..oPSSSvAHvvVHh.",
        "...oSPsPHvvvVHh.",
        "....mMBbAvmvVHh.",
        "...mMBbbBvmvVHh.",
        "...mMBbBBvMMvHh.",
        "...mMMbbBMkvh...",
        "...kccMMbMck....",
        "...kSkcCdCck....",
        "....kcCdCCck....",
        "....kCccCck.....",
        ".....nNccn......",
        "......nnn.......",
        "................",
    ],
    "left_step_l": [
        "....mMBbAvmvVHh.",
        "...mMBbbBvmvVHh.",
        "...mMBbBBvMMvHh.",
        "...mMMbbBMkvh...",
        "...kccMMbMkSk...",
        "...kCccCdCCk....",
        "...kCckcCdCCk...",
        "...nNck..knNk...",
        "....nn....nn....",
        "................",
    ],
    "left_step_r": [
        "....mMBbAvmvVHh.",
        "...mMBbbBvmvVHh.",
        "...mMBbBBvMMvHh.",
        "...mMMbbBMkvh...",
        "..kSkcMMbMck....",
        "...kccCdCCck....",
        "...kCckcCdCCk...",
        "....nNk.knNck...",
        "....nn...nnn....",
        "................",
    ],
    "up_idle": [
        "................",
        "....hhhhhhh.....",
        "..hhHVVLVVHhh...",
        ".hHVLVvvvVLVHh..",
        ".hHVVvvVvvVVHh..",
        "hHVvHvvVvvHvVHh.",
        "hHvvHvvVvvHvvHh.",
        "hHvvvVVVVVvvvHh.",
        "hHvvvVVvVVvvvHh.",
        "hHvvvVvvvVvvvHh.",
        "hHvvHvvvvvHvvHh.",
        "hHvvHvvvvvHvvHh.",
        ".hHvvHvvvHvvHh..",
        ".hHvmMMbMMmvHh..",
        ".hvmMBbbbBMmvh..",
        ".mMBbBBbBBbBMm..",
        ".mMBbbbbbbbBMm..",
        "..mMMbbbbMMmk...",
        "..kSkcCdCckSk...",
        "...kcCdCdCck....",
        "...kCck..kcCk...",
        "...nNck..kcNn...",
        "....nn....nn....",
        "................",
    ],
    "up_step_l": [
        ".hHvmMMbMMmvHh..",
        ".hvmMBbbbBMmvh..",
        ".mMBbBBbBBbBMm..",
        ".mMBbbbbbbbBMm..",
        ".kSkMMbbbbMmk...",
        "..kkcCdCdCkSk...",
        "...kCckdCckk....",
        "...nNck.kcCk....",
        "....nn...nn.....",
        "................",
    ],
    "up_step_r": [
        ".hHvmMMbMMmvHh..",
        ".hvmMBbbbBMmvh..",
        ".mMBbBBbBBbBMm..",
        ".mMBbbbbbbbBMm..",
        "..kmMMbbbbMkSk..",
        "..kSkcCdCdCkk...",
        "....kcCdckCck...",
        "...kCck.kcNn....",
        "....nn...nn.....",
        "................",
    ],
}

# ==============================================================================
# 3. KAITO (KAITO.png & trainer_LEADER_KAITO.png)
# Clean broad charcoal-slate swept crop with subtle silver sideburns/temples
# (ZERO cat-ears!), symmetrical focused steel-blue eyes, visible diagonal cheek
# scar, broad sleeveless dark-slate martial gi, vivid crimson obi & white wraps!
# ==============================================================================
SPECS["KAITO"] = {
    "files": ["KAITO.png", "trainer_LEADER_KAITO.png"],
    "trainer": "LEADER_KAITO.png",
    "portrait": "KAITO_neutral.png",
    "head_split": 13,
    "palette": {
        # Hair (charcoal-navy + subtle silver temple sideburns)
        "h": "#1c2434",  # hair outline
        "H": "#303c52",  # hair dark shadow
        "g": "#4a5b74",  # hair slate mid
        "G": "#6c809c",  # hair top highlight
        "t": "#8a9ab0",  # silver sideburn shade
        "T": "#bcc8d8",  # silver sideburn gleam
        # Skin (sun-bronzed athletic)
        "o": "#663722",  # warm skin outline
        "s": "#b4724c",  # skin shade
        "S": "#d8966a",  # skin base
        "P": "#f0b688",  # skin highlight
        "x": "#984c38",  # diagonal cheek burn scar
        # Intense steel-blue eyes
        "e": "#182236",  # brow/lash
        "E": "#4e84c0",  # steel-blue iris
        "q": "#eef4fc",  # subtle sclera glint
        # Sleeveless dark-slate martial gi
        "k": "#1a2030",  # gi outline
        "c": "#2c364c",  # gi fold shadow
        "C": "#44526e",  # gi mid
        "d": "#627496",  # gi lapel highlight
        # Vivid crimson martial obi belt
        "r": "#6e141c",  # obi dark
        "R": "#c42634",  # obi crimson
        "a": "#ee505c",  # obi highlight
        # Crisp white forearm wraps
        "u": "#8c9ab0",  # wrap shadow
        "w": "#dce6f2",  # wrap mid
        "W": "#ffffff",  # wrap bright
        # Martial boots
        "n": "#1a1e2a",  # boot outline
        "N": "#363e52",  # boot mid
    },
    "down_idle": [
        "................",
        "................",
        "....hhhhhhh.....",
        "...hHgGGGgHh....",
        "..hHgGgggGgHh...",
        "..hHgggggggHh...",
        "..hHHgHHHgHHh...",
        "..htSPPPPPSth...",
        "..oTSPPPPPSTo...",
        "..oSPeESSEePSo..",
        "..oSqESSSSEqSo..",
        "..oSSSPPPxSSSo..",
        "...oSSPPxSSo....",
        ".kCdCSsSSsSCdCk.",
        "oSPCdCkSSkCdCPSo",
        "oSSckCdCCdCkcSSo",
        "oWWkCCdCCdCCkWWo",
        "oWwkCCCCCCCCkwWo",
        "oSwkrRaRarRkrwSo",
        "..okCcrRRrcCko..",
        "...kCckrRkcCk...",
        "...nNck..kcNn...",
        "....nn....nn....",
        "................",
    ],
    "down_step_l": [
        ".kCdCSsSSsSCdCk.",
        "oSPCdCkSSkCdCPSo",
        "oWWkCdCCCCdCkSSo",
        "oWwkCCCCCCCCkWWo",
        "oSwkrRaRarRkwWSo",
        "..okCcrRRrcCko..",
        "...kCckrRkcCk...",
        "...nNck..kcCk...",
        "....nn....nn....",
        "................",
    ],
    "down_step_r": [
        ".kCdCSsSSsSCdCk.",
        "oSPCdCkSSkCdCPSo",
        "oSSkCdCCCCdCkWWo",
        "oWWkCCCCCCCCkwWo",
        "oSWwrRaRarRkrwSo",
        "..okCcrRRrcCko..",
        "...kCckrRkcCk...",
        "...kCck..kcNn...",
        "....nn....nn....",
        "................",
    ],
    "left_idle": [
        "................",
        "................",
        "....hhhhhhh.....",
        "...hHgGGGgHh....",
        "..hHgGgggGgHh...",
        "..hHgggggggHh...",
        "..hHgggHHggHh...",
        "..hSPPPgTHgHh...",
        "..oSPPPSTHgHh...",
        "..oPeEPSotHHh...",
        "..oPqESSosHHh...",
        "..oSSxSSooHhh...",
        "...oSPxSoohh....",
        "....kCdCCdk.....",
        "...kCdCSPdCk....",
        "...kCCkSPkCk....",
        "...kCCkWWkCk....",
        "...kCCkwWkCk....",
        "...krRaSSrRk....",
        "....kCcrRCk.....",
        "....kCckCCk.....",
        ".....nNccn......",
        "......nnn.......",
        "................",
    ],
    "left_step_l": [
        "....kCdCCdk.....",
        "...kCdCCCCk.....",
        "...kCCkCSPk.....",
        "...kCCkCWWk.....",
        "...krRaRkwSk....",
        "...kCcrRCCCk....",
        "...kCck.kCCk....",
        "...nNck..knNk...",
        "....nn....nn....",
        "................",
    ],
    "left_step_r": [
        "....kCdCCdk.....",
        "...kCdCCCCk.....",
        "..oSPkCCCCk.....",
        "..oWWkCCCCk.....",
        "...owkrRaRrk....",
        "...kCcrRCCCk....",
        "...kCck.kCCk....",
        "....nNk.knNck...",
        "....nn...nnn....",
        "................",
    ],
    "up_idle": [
        "................",
        "................",
        "....hhhhhhh.....",
        "...hHgGGGgHh....",
        "..hHgGgggGgHh...",
        "..hHgggggggHh...",
        "..hHgggggggHh...",
        "..htHgggggHth...",
        "..hTHHHHHHHTh...",
        "...hHHHHHHHh....",
        "...hHHhhhHHh....",
        "....ooSSSoo.....",
        "....oSSSSSo.....",
        ".kCdCCCCCCCCdCk.",
        "oSPCdCCCCCCdCPSo",
        "oSSckCCCCCCkcSSo",
        "oWWkCCCCCCCCkWWo",
        "oWwkCCCCCCCCkwWo",
        "oSwkrRaRarRkrwSo",
        "..okCcrRRrcCko..",
        "...kCck..kcCk...",
        "...nNck..kcNn...",
        "....nn....nn....",
        "................",
    ],
    "up_step_l": [
        ".kCdCCCCCCCCdCk.",
        "oSPCdCCCCCCdCPSo",
        "oWWkCCCCCCCCkSSo",
        "oWwkCCCCCCCCkWWo",
        "oSwkrRaRarRkwWSo",
        "..okCcrRRrcCko..",
        "...kCck..kcCk...",
        "...nNck..kcCk...",
        "....nn....nn....",
        "................",
    ],
    "up_step_r": [
        ".kCdCCCCCCCCdCk.",
        "oSPCdCCCCCCdCPSo",
        "oSSkCCCCCCCCkWWo",
        "oWWkCCCCCCCCkwWo",
        "oSWwrRaRarRkrwSo",
        "..okCcrRRrcCko..",
        "...kCck..kcCk...",
        "...kCck..kcNn...",
        "....nn....nn....",
        "................",
    ],
}

# ==============================================================================
# 4. VALEN (VALEN.png & trainer_CHAMPION_VALEN.png)
# Aristocratic swept silver-white hair (5 stops), dignified silver brows &
# steel-blue eyes, majestic white-and-gold Sovereign mantle/longcoat with gold
# epaulettes & trim over deep royal-navy waistcoat & gold-clasped white cravat!
# ==============================================================================
SPECS["VALEN"] = {
    "files": ["VALEN.png", "trainer_CHAMPION_VALEN.png"],
    "trainer": "CHAMPION_VALEN.png",
    "portrait": "VALEN_neutral.png",
    "head_split": 13,
    "palette": {
        # Silver-white aristocratic hair
        "h": "#3d4a64",  # cool slate outline
        "H": "#7a89a4",  # silver shadow / dignified brows
        "s": "#b4c2d8",  # silver mid
        "S": "#e0e8f4",  # bright pearl
        "W": "#ffffff",  # gleaming white specular
        # Mature noble warm skin
        "o": "#76483a",  # skin outline
        "p": "#ca9276",  # skin shade
        "P": "#ecc0a4",  # skin base
        "F": "#fde0ca",  # skin highlight
        # Piercing steel-blue eyes
        "e": "#1d3054",  # lash
        "E": "#4c8ad4",  # steel-blue iris
        # Sovereign Ivory-White Longcoat
        "k": "#444e68",  # cool slate coat outline
        "c": "#adb6ca",  # coat fold shadow
        "C": "#dce2ee",  # coat ivory mid
        "I": "#f6f8fc",  # crisp white coat highlight
        # Ornate Sovereign Gold Epaulettes & Trim
        "g": "#8a5c16",  # gold shadow
        "G": "#d8a22c",  # gold mid
        "Y": "#fae270",  # gold gleam
        # Royal-Navy Waistcoat & Boots
        "b": "#1a2644",  # navy outline
        "B": "#2b3f70",  # navy mid
        "d": "#46629e",  # navy highlight
    },
    "down_idle": [
        "................",
        "....hhhhhhh.....",
        "..hhHsSWWsHhh...",
        ".hHsSWWWWWWsHh..",
        ".hHssSWWWSSssHh.",
        ".hHsHssSHssHsHh.",
        ".hHsHFFFFFFHsHh.",
        ".hHsFHHFFHHFsHh.",
        "..hHFFPPPPFFHh..",
        "..oPPeEPPEePPo..",
        "..oPWEPFFPEWPo..",
        "..oPpPPPPPPpPo..",
        "...oPPpFFpPPo...",
        "..kGYgPWGWgYGk..",
        ".kGYGkBWWBkGYGk.",
        ".kCIckBdGdBkcIk.",
        ".kCIckBBGBBkcIk.",
        ".kCIckBdBdBkcIk.",
        ".kCIckgGYGgkCIk.",
        ".kCIgGBbBbBGgIk.",
        "..kCGbB..BbGCk..",
        "..bBdb....bdBb..",
        "...bb......bb...",
        "................",
    ],
    "down_step_l": [
        "..kGYgPWGWgYGk..",
        ".kGYGkBWWBkGYGk.",
        ".kCIckBdGdBkcIk.",
        ".kCIckBBGBBkcIk.",
        ".kPkckBdBdBkcIk.",
        "..kIgGgGYGgkCIk.",
        "..kCGbBbBbBGgIk.",
        "..bBdb...bBGCk..",
        "...bb.....bbb...",
        "................",
    ],
    "down_step_r": [
        "..kGYgPWGWgYGk..",
        ".kGYGkBWWBkGYGk.",
        ".kCIckBdGdBkcIk.",
        ".kCIckBBGBBkcIk.",
        ".kCIckBdBdBkcPk.",
        ".kCIkgGYGgGgIk..",
        ".kCGgBbBbBbGCk..",
        "..kCGb...bbdBb..",
        "...bbb.....bb...",
        "................",
    ],
    "left_idle": [
        "................",
        "....hhhhhhh.....",
        "..hhHsSWWsHhh...",
        ".hHsSWWWWWssHh..",
        ".hHssSSSSSssHh..",
        ".hHsHssSSSssHh..",
        ".hHFFHssSSsHHh..",
        "..oPHFHsSSsHHh..",
        "..oPFFPssHsHHh..",
        "..oPeEFHsHsHHh..",
        "..oPWEPssHsHhh..",
        "..oPPpPsHHHhh...",
        "...oPFpPohh.....",
        "....kGYGgCk.....",
        "...kGYGkICCk....",
        "...kBdkCICIk....",
        "...kBGkCICIk....",
        "...kBdkCPCIk....",
        "...kGYkCgCIk....",
        "...kCgGCICGk....",
        "....bBdCIGk.....",
        ".....bBddb......",
        "......bbb.......",
        "................",
    ],
    "left_step_l": [
        "....kGYGgCk.....",
        "...kGYGkICCk....",
        "...kBdkCICIk....",
        "...kBGkCICIk....",
        "...kBdkCIkPk....",
        "...kGYkCICGIk...",
        "...kCgbBCICGIk..",
        "...bBdb..kbBdk..",
        "....bb....bbb...",
        "................",
    ],
    "left_step_r": [
        "....kGYGgCk.....",
        "...kGYGkICCk....",
        "...kBdkCICIk....",
        "..kPkBGkICIk....",
        "..kCIkBdkCIk....",
        "...kGYkCICGIk...",
        "...kCgbBCICGIk..",
        "....bBk..kbBdb..",
        "....bb....bbb...",
        "................",
    ],
    "up_idle": [
        "................",
        "....hhhhhhh.....",
        "..hhHsSWWsHhh...",
        ".hHsSWWWWWWsHh..",
        ".hHssSSSSSSssHh.",
        ".hHssSSSSSSssHh.",
        ".hHsssSSSSsssHh.",
        ".hHHssSSSSssHHh.",
        "..hHHssssssHHh..",
        "..hHHHssssHHHh..",
        "...hhHHHHHHhh...",
        "....hhHHHHhh....",
        "....oPPPPPpo....",
        "..kGYggggggYGk..",
        ".kGYGkIIIIkGYGk.",
        ".kCIkICCCCIkCIk.",
        ".kCIkICIIICkCIk.",
        ".kCIkICIIICkCIk.",
        ".kCIkCgGGgCkCIk.",
        ".kCGgICCCCIgGCk.",
        "..kCGbB..BbGCk..",
        "..bBdb....bdBb..",
        "...bb......bb...",
        "................",
    ],
    "up_step_l": [
        "..kGYggggggYGk..",
        ".kGYGkIIIIkGYGk.",
        ".kCIkICCCCIkCIk.",
        ".kCIkICIIICkCIk.",
        ".kPkICIIIICkCIk.",
        "..kIgCgGGgCkCIk.",
        "..kCGICCCCIgGCk.",
        "..bBdb...bBGCk..",
        "...bb.....bbb...",
        "................",
    ],
    "up_step_r": [
        "..kGYggggggYGk..",
        ".kGYGkIIIIkGYGk.",
        ".kCIkICCCCIkCIk.",
        ".kCIkICIIICkCIk.",
        ".kCIkICIIIICkPk.",
        ".kCIkCgGGgCgIk..",
        ".kCGgICCCCIGCk..",
        "..kCGb...bbdBb..",
        "...bbb.....bb...",
        "................",
    ],
}

# ==============================================================================
# 5. JUNO (JUNO.png, trainer_RIVAL_JUNO.png & trainer_LEADER_JUNO.png)
# Lush wavy chestnut-auburn hair (5 stops), curved sweeping bangs, prominent
# sakura-pink blossom & Verdance green leaf hairband + flowing blush ribbon,
# bright non-cross-eyed emerald eyes, crisp emerald cropped bolero & clean white dress!
# ==============================================================================
SPECS["JUNO"] = {
    "files": ["JUNO.png", "trainer_RIVAL_JUNO.png", "trainer_LEADER_JUNO.png"],
    "trainer": "RIVAL_JUNO.png",
    "portrait": "JUNO_neutral.png",
    "head_split": 13,
    "palette": {
        # Lush chestnut-auburn hair (5 stops)
        "h": "#4e1e14",  # warm mahogany outline
        "H": "#80361e",  # deep auburn shadow
        "a": "#b6562e",  # rich chestnut mid
        "A": "#de7e48",  # sunlit copper highlight
        "L": "#f6ae78",  # golden hair sheen
        # Sakura blossom & flowing pink ribbon
        "r": "#a64866",  # blossom outline/shadow
        "R": "#f29cb8",  # sakura pink
        "Q": "#ffe8f0",  # bright petal white-pink
        # Verdance sage-emerald bolero, leaves & sash
        "v": "#1d4a2c",  # forest outline
        "V": "#2e6e42",  # deep emerald
        "g": "#4a985e",  # sunlit sage-emerald
        "G": "#78c288",  # bright Verdance highlight
        # Warm rosy skin
        "o": "#7e4434",  # warm skin outline
        "s": "#d89c80",  # skin shade
        "S": "#f8cca8",  # skin base
        "P": "#ffe8d4",  # skin highlight
        # Sparkling emerald-green eyes
        "e": "#104424",  # deep emerald lash
        "E": "#2ec462",  # vivid emerald iris
        "w": "#ffffff",  # pure white catchlight / dress bright
        # Cream-white pleated dress
        "k": "#6c6274",  # soft lavender-grey dress outline
        "c": "#d4cedc",  # dress fold shadow
        "C": "#f2eef6",  # dress cream base
    },
    "down_idle": [
        "................",
        "....hhhhhhh.....",
        "..hhHALLLAHhh...",
        ".hHALaAAaRrQQh..",
        ".hHgGVaAVrQQRrh.",
        "hHaaAAaaArRQRrh.",
        "hHaHAaAaaHRRRrh.",
        "hHaaHaSPPaHaaHh.",
        "hHaHSSPPPPSSaHh.",
        "hHaSweSSSSEwSah.",
        "hHaSwESSSSEwSah.",
        "hHaaSSPPPPSSaah.",
        ".hHaSoSPPSoSah..",
        ".hHavVGgvGVvah..",
        ".hHavGgwwCgvvah.",
        ".hHvVgCwwCgVvh..",
        ".hHvVvgGGgvVvh..",
        "..hSvkCggCkSh...",
        "..kCCcCgGcCCCk..",
        "..kCCwwCCwwCCk..",
        "...kkCwwwwCkk...",
        "....vGgv.vgGv...",
        ".....vv...vv....",
        "................",
    ],
    "down_step_l": [
        ".hHavVGgvGVvah..",
        ".hHavGgwwCgvvah.",
        ".hHvVgCwwCgVvh..",
        ".hHSkvgGGgvVvh..",
        "..hvkCggGkCkh...",
        "..kCCcCgGcCCkS..",
        "..kCCwwCCwwCkk..",
        "...vGgvkkCkk....",
        "....vv...vv.....",
        "................",
    ],
    "down_step_r": [
        ".hHavVGgvGVvah..",
        ".hHavGgwwCgvvah.",
        ".hHvVgCwwCgVvh..",
        ".hHvVvgGGgvSkh..",
        "..hkCkGggCkvH...",
        ".SkCCcCgGcCCk...",
        "..kkCwwCCwwCCk..",
        "....kkCkkvGgv...",
        ".....vv...vv....",
        "................",
    ],
    "left_idle": [
        "................",
        "....hhhhhhh.....",
        "..hhHALLLAHhh...",
        ".hHALaAAAarRQh..",
        ".hHgGVaAAaRQrrh.",
        ".hHaaAAaaARQRrh.",
        ".hHaHAaaAaRRRrh.",
        "..hHSPaaAaHRRrh.",
        "..oPPPaAAaHaaRh.",
        "..oPeEPaAaHaaRh.",
        "..oPwESaAaHaaRh.",
        "..oPPPSHaAHaaRh.",
        "...oSPsHaAHaRh..",
        "....vVGgVaHaRh..",
        "...vVgGGVaHaRh..",
        "...vVggGVaHRrh..",
        "...vVgSGvaHrrh..",
        "...kCvgGvkCrrh..",
        "...kCCggCCCkr...",
        "..kCccCwwCCck...",
        "...kkCwwwwCkk...",
        ".....vGggv......",
        "......vvv.......",
        "................",
    ],
    "left_step_l": [
        "....vVGgVaHaRh..",
        "...vVgGGVaHaRh..",
        "...vVggGVaHRrh..",
        "...vVggkSvaHrh..",
        "...kCvgGvkCrrh..",
        "..kCccCggCCkr...",
        "..kCCwwCCwwCCk..",
        "...vGgv..kvGv...",
        "....vv....vv....",
        "................",
    ],
    "left_step_r": [
        "....vVGgVaHaRh..",
        "...vVgGGVaHaRh..",
        "...vVggGVaHRrh..",
        "..oSkVggvaHrrh..",
        "...kCvgGvkCrrh..",
        "..kCccCggCCkr...",
        "..kCCwwCCwwCCk..",
        "....vGv..kvGgv..",
        "....vv....vvv...",
        "................",
    ],
    "up_idle": [
        "................",
        "....hhhhhhh.....",
        "..hhHALLLAHhh...",
        ".hHALaAAAaLAHh..",
        ".hHgGVrRRrVGgHh.",
        "hHaaAARQQRAAaaHh",
        "hHaAAAaRRaAAAaHh",
        "hHaaAAaRRaAAaaHh",
        "hHaaAaARRAaAaaHh",
        "hHaAAaARRAaAAaHh",
        "hHaaAaARRAaAaaHh",
        "hHaHaAaRRaAaHaHh",
        ".hHaHaARRAaHaHh.",
        ".hHavVGRRGVvah..",
        ".hHavGgRRgGvah..",
        ".hHvVggRRggVvh..",
        ".hHvVvgRRgvVvh..",
        "..hSvkCggCkSh...",
        "..kCCcCgGcCCCk..",
        "..kCCwwCCwwCCk..",
        "...kkCwwwwCkk...",
        "....vGgv.vgGv...",
        ".....vv...vv....",
        "................",
    ],
    "up_step_l": [
        ".hHavVGRRGVvah..",
        ".hHavGgRRgGvah..",
        ".hHvVggRRggVvh..",
        ".hHSkvgRRgvVvh..",
        "..hvkCggGkCkh...",
        "..kCCcCgGcCCkS..",
        "..kCCwwCCwwCkk..",
        "...vGgvkkCkk....",
        "....vv...vv.....",
        "................",
    ],
    "up_step_r": [
        ".hHavVGRRGVvah..",
        ".hHavGgRRgGvah..",
        ".hHvVggRRggVvh..",
        ".hHvVvgRRgvSkh..",
        "..hkCkGggCkvH...",
        ".SkCCcCgGcCCk...",
        "..kkCwwCCwwCCk..",
        "....kkCkkvGgv...",
        ".....vv...vv....",
        "................",
    ],
}

# ==============================================================================
# 6. ILSA (ILSA.png & trainer_LEADER_ILSA.png)
# Warm champagne-platinum hair with distinct high top bun (matching LEADER_ILSA.png!),
# crisp indigo-outlined white/silver futuristic headphones over her ears,
# clear warm skin + serene vivid periwinkle-indigo eyes, tailored royal-indigo coat!
# ==============================================================================
SPECS["ILSA"] = {
    "files": ["ILSA.png", "trainer_LEADER_ILSA.png"],
    "trainer": "LEADER_ILSA.png",
    "portrait": "ILSA_neutral.png",
    "head_split": 13,
    "palette": {
        # Warm champagne-platinum hair (distinct warm tones so it NEVER blurs into white headphones!)
        "h": "#584c50",  # warm taupe-plum outline
        "H": "#9c8c84",  # warm blonde shadow
        "b": "#ccbca8",  # champagne blonde mid
        "B": "#e8dcc8",  # light champagne platinum
        "L": "#faf4e6",  # warm ivory sheen
        # Futuristic White/Silver Headphones (crisp deep-indigo outline!)
        "q": "#2c3458",  # crisp headphone outline
        "Q": "#7286b8",  # cool steel-indigo trim
        "w": "#cdd8ec",  # headphone silver shade
        "W": "#f8fbff",  # glossy white earcup & sash
        # Clear warm-cool porcelain skin
        "o": "#764a4c",  # skin outline
        "s": "#cca098",  # skin shade
        "S": "#f0d0c4",  # skin base
        "P": "#ffebe2",  # skin highlight
        # Vivid psychic periwinkle-indigo eyes
        "e": "#222052",  # deep indigo lash
        "E": "#6c72dc",  # vivid periwinkle iris
        # Royal-Indigo Psychic Warden Greatcoat
        "k": "#1a1e3e",  # coat outline
        "c": "#2c3466",  # coat shadow
        "C": "#465294",  # coat royal indigo mid
        "d": "#6c7ac4",  # coat highlight
        "n": "#171a34",  # boot outline
        "N": "#343e70",  # boot mid
    },
    "down_idle": [
        "................",
        "......hhhh......",
        ".....hHBLHh.....",
        "...hhHBBBBHhh...",
        "..hqQwwBBwwQqh..",
        ".hqWBBbHHbBBWqh.",
        ".qWWHbSPPSbHWWq.",
        ".qWQHbSPPSbHQWq.",
        ".qWWbSPPPPSbWWq.",
        ".qQWbPeESSEeWQq.",
        "..qqbSwESSEwSqq.",
        "...hHSSPPSSHh...",
        "...hHoSPPSoHh...",
        "..kCWwSoSoWwCk..",
        ".kCdCWkWWkWCdCk.",
        ".kCCdCkWWkCdCCk.",
        ".kCCkCdCCdCkCCk.",
        ".kCCkCWwwWCkCCk.",
        "..kSkcCWWCcSk...",
        "..kCCcCWwCcCCk..",
        "...kCckWWkcCk...",
        "...nNck..kcNn...",
        "....nn....nn....",
        "................",
    ],
    "down_step_l": [
        "..kCWwSoSoWwCk..",
        ".kCdCWkWWkWCdCk.",
        ".kCCdCkWWkCdCCk.",
        ".kSkkCdCCdCkCCk.",
        "..kkcCWwwWCkSk..",
        "..kCCcCWWCcCkk..",
        "...kCckWWkcCk...",
        "...nNck..kcCk...",
        "....nn....nn....",
        "................",
    ],
    "down_step_r": [
        "..kCWwSoSoWwCk..",
        ".kCdCWkWWkWCdCk.",
        ".kCCdCkWWkCdCCk.",
        ".kCCkCdCCdCkSk..",
        "..kSkCWwwWCckk..",
        "..kkCcCWWCcCCk..",
        "...kCckWWkcCk...",
        "...kCck..kcNn...",
        "....nn....nn....",
        "................",
    ],
    "left_idle": [
        "................",
        "........hhhh....",
        ".......hHBLHh...",
        "...hhhHBBLLBHh..",
        "..hHBLbqQQBBBHh.",
        ".hHbbqWWQbbbBHh.",
        ".hHbHqWWQbbbbHh.",
        "..hHPSqWWQbbHh..",
        "..oPPPSqWQHbHh..",
        "..oPeEPqWWQHHh..",
        "..oPwESqQWQh....",
        "..oPPPSqqqh.....",
        "...oSPsPHhh.....",
        "....kCWwWCk.....",
        "...kCdCWWCCk....",
        "...kCCdCWCCk....",
        "...kCCkCdCCk....",
        "...kCCkCWwCk....",
        "...kSkcCWCCk....",
        "....kCCwCCCk....",
        "....kCccCCk.....",
        ".....nNccn......",
        "......nnn.......",
        "................",
    ],
    "left_step_l": [
        "....kCWwWCk.....",
        "...kCdCWWCCk....",
        "...kCCdCWCCk....",
        "...kCCkCCdCk....",
        "...kCCkCWwkSk...",
        "...kCCcCWCCCk...",
        "...kCck.kCCCk...",
        "...nNck..knNk...",
        "....nn....nn....",
        "................",
    ],
    "left_step_r": [
        "....kCWwWCk.....",
        "...kCdCWWCCk....",
        "...kCCdCWCCk....",
        "..kSkCCdCCk.....",
        "..kCCkCWwCCk....",
        "...kCCcCWCCCk...",
        "...kCck.kCCCk...",
        "....nNk.knNck...",
        "....nn...nnn....",
        "................",
    ],
    "up_idle": [
        "................",
        "......hhhh......",
        ".....hHBLHh.....",
        "...hhHBBBBHhh...",
        "..hqQwwBBwwQqh..",
        ".hqWBBbBBbBBWqh.",
        ".qWWQbbbbbbQWWq.",
        ".qWWQHbBBbHQWWq.",
        ".qWQHHbbbbHHQWq.",
        ".qWWQHHbbHHQWWq.",
        ".qQWWqHHHHqWWQq.",
        "..qqqhHHHHhqqq..",
        "....hhHHHHhh....",
        "..kCWwwwwwwWCk..",
        ".kCdCCCCCCCCdCk.",
        ".kCCdCCddCCdCCk.",
        ".kCCkCCCCCCkCCk.",
        ".kCCkCWwwWCkCCk.",
        "..kSkcCWWCcSk...",
        "..kCCcCwwCcCCk..",
        "...kCck..kcCk...",
        "...nNck..kcNn...",
        "....nn....nn....",
        "................",
    ],
    "up_step_l": [
        "..kCWwwwwwwWCk..",
        ".kCdCCCCCCCCdCk.",
        ".kCCdCCddCCdCCk.",
        ".kSkkCCCCCCkCCk.",
        "..kkcCWwwWCkSk..",
        "..kCCcCWWCcCkk..",
        "...kCck..kcCk...",
        "...nNck..kcCk...",
        "....nn....nn....",
        "................",
    ],
    "up_step_r": [
        "..kCWwwwwwwWCk..",
        ".kCdCCCCCCCCdCk.",
        ".kCCdCCddCCdCCk.",
        ".kCCkCCCCCCkSk..",
        "..kSkCWwwWCckk..",
        "..kkCcCWWCcCCk..",
        "...kCck..kcCk...",
        "...kCck..kcNn...",
        "....nn....nn....",
        "................",
    ],
}

# ==============================================================================
# 7. SIGRUN (SIGRUN.png & trainer_LEADER_SIGRUN.png)
# Braided fiery crimson warrior hair (5 stops) with long cascading plait,
# fierce burning amber-gold eyes, burnished gunmetal dragon-rider breastplate
# & pauldrons with gold clasp, sweeping crimson-lined dark war cloak!
# ==============================================================================
SPECS["SIGRUN"] = {
    "files": ["SIGRUN.png", "trainer_LEADER_SIGRUN.png"],
    "trainer": "LEADER_SIGRUN.png",
    "portrait": "SIGRUN_neutral.png",
    "head_split": 13,
    "palette": {
        # Fiery braided crimson hair (5 stops)
        "h": "#460e14",  # deep crimson-brown outline
        "H": "#7c1c22",  # dark garnet shadow
        "r": "#bc2e34",  # rich crimson mid
        "R": "#e45248",  # fiery vermilion highlight
        "L": "#fa8c68",  # sunlit coral sheen
        # Fair athletic skin
        "o": "#784236",  # warm skin outline
        "s": "#d4987c",  # skin shade
        "S": "#f2c4a4",  # skin base
        "P": "#ffe0c8",  # skin highlight
        # Burning amber-gold eyes
        "e": "#54220e",  # lash/pupil
        "E": "#f6ae28",  # golden-amber iris
        "w": "#fff6c8",  # bright eye gleam
        # Burnished steel armor & pauldrons
        "k": "#1f2330",  # iron outline
        "c": "#3a4054",  # steel shadow
        "C": "#58627a",  # steel mid
        "d": "#8894b0",  # steel specular
        # Gold clasp & dragon trim
        "g": "#8a5a14",  # gold dark
        "G": "#e6b032",  # gold bright
        # Sweeping crimson-lined war cloak
        "m": "#2c141c",  # cloak outline
        "M": "#4c1c26",  # cloak dark fold
        "x": "#9a2030",  # crimson cloak lining
        "X": "#d83846",  # crimson lining bright
    },
    "down_idle": [
        "................",
        "....hhhhhhh.....",
        "..hhHRLLLRHhh...",
        ".hHRLRrrrRLRHh..",
        ".hHRRrrRrrRRHh..",
        "hHRrHHrrrHHrRHh.",
        "hHrrHrrrrrHrrHh.",
        "hHrrHrSPPrHrrHh.",
        "hHrHSSPPPPSSrHh.",
        "hHrSweSSSSEwSrh.",
        "hHrSwESSSSEwSrh.",
        "hHrrSSPPPPSSrrh.",
        ".hHroSPPPPSorHh.",
        ".mMkCdcGGcdCkMm.",
        "mMxdCdCccCdCdxMm",
        "mMxkCcCddCcCkxMm",
        "mMxkCCcXXcCCkxMm",
        ".mXkCckGGkCCkXm.",
        ".mMkcCkxxkCckMm.",
        ".mMxcCk..kCcxMm.",
        "..mXkCc..cCkXm..",
        "..mMkc....ckMm..",
        "...kk......kk...",
        "................",
    ],
    "down_step_l": [
        ".mMkCdcGGcdCkMm.",
        "mMxdCdCccCdCdxMm",
        "mMxkCcCddCcCkxMm",
        "mMkkCCcXXcCCkxMm",
        ".mXkcCkGGkCCkXm.",
        ".mMxcCkxxkCckMm.",
        "..mXkCc..kCcxMm.",
        "..kCdk....ckMm..",
        "...kk......kk...",
        "................",
    ],
    "down_step_r": [
        ".mMkCdcGGcdCkMm.",
        "mMxdCdCccCdCdxMm",
        "mMxkCcCddCcCkxMm",
        "mMxkCCcXXcCCkkMm",
        ".mXkCCkGGkCckXm.",
        ".mMkcCkxxkCcxMm.",
        ".mMxcCk..cCkXm..",
        "..mMkc....kCdk..",
        "...kk......kk...",
        "................",
    ],
    "left_idle": [
        "................",
        "....hhhhhhh.....",
        "..hhHRLLLRHhh...",
        ".hHRLRrrrrRRHh..",
        ".hHRrrrRRrrRRHh.",
        ".hHrrHHrrrRrRHh.",
        ".hHrPSrrrRrRRHh.",
        "..hHPSrrrHRrRHh.",
        "..oPPPSrrHRrRHh.",
        "..oPeEPrHHRrRHh.",
        "..oPwESrHHRrRHh.",
        "..oPPPSrHrRrRHh.",
        "...oSPsPHrRrRHh.",
        "....kCdcGRrRMm..",
        "...kCdCCdHrRMm..",
        "...kCcCdCHrRMm..",
        "...kCCcXkHrXMm..",
        "...kCCkGkHrXMm..",
        "...kCckCxHrXMm..",
        "...kCckCcMxMm...",
        "....kCccCMmm....",
        ".....kCddk......",
        "......kkk.......",
        "................",
    ],
    "left_step_l": [
        "....kCdcGRrRMm..",
        "...kCdCCdHrRMm..",
        "...kCcCdCHrRMm..",
        "...kCCcCkHrXMm..",
        "...kCCkGkHrXMm..",
        "...kCckCCMxXMm..",
        "...kCck.kCMxMm..",
        "...kCdk..kkCk...",
        "....kk....kk....",
        "................",
    ],
    "left_step_r": [
        "....kCdcGRrRMm..",
        "...kCdCCdHrRMm..",
        "...kCcCdCHrRMm..",
        "..kCdkCCkHrXMm..",
        "...kCCkGkHrXMm..",
        "...kCckCCMxXMm..",
        "...kCck.kCMxMm..",
        "....kCk..kkCdk..",
        "....kk....kkk...",
        "................",
    ],
    "up_idle": [
        "................",
        "....hhhhhhh.....",
        "..hhHRLLLRHhh...",
        ".hHRLRrrrRLRHh..",
        ".hHRRrrRrrRRHh..",
        "hHRrHrrRrrHrRHh.",
        "hHrrHrrRrrHrrHh.",
        "hHrrrRRRRRrrrHh.",
        "hHrrrHRRRHrrrHh.",
        ".hHrrHRrRHrrHh..",
        "..hHrHrLRHrHh...",
        "...hhHRrRHhh....",
        "....hHrLRHh.....",
        ".mMkCHRrRHCkMm..",
        "mMxdCHrLRHCdxMm.",
        "mMxMMHRrRHMMxMm.",
        "mMxMMHrLRHMMxMm.",
        ".mXMMHRrRHMMXm..",
        ".mMMMHHrHHMMMm..",
        ".mMxMMHhhMMxMm..",
        "..mXkCc..cCkXm..",
        "..mMkc....ckMm..",
        "...kk......kk...",
        "................",
    ],
    "up_step_l": [
        ".mMkCHRrRHCkMm..",
        "mMxdCHrLRHCdxMm.",
        "mMxMMHRrRHMMxMm.",
        "mMkkMHrLRHMMxMm.",
        ".mXMMHRrRHMMXm..",
        ".mMxMHHrHHMMMm..",
        "..mXkCc..cCxMm..",
        "..kCdk....ckMm..",
        "...kk......kk...",
        "................",
    ],
    "up_step_r": [
        ".mMkCHRrRHCkMm..",
        "mMxdCHrLRHCdxMm.",
        "mMxMMHRrRHMMxMm.",
        "mMxMMHrLRHMkkMm.",
        ".mXMMHRrRHMMXm..",
        ".mMMMHHrHHMxMm..",
        ".mMxCc....cCkXm.",
        "..mMkc....kCdk..",
        "...kk......kk...",
        "................",
    ],
}

# ==============================================================================
# 8. ROWAN (ROWAN.png & trainer_LEADER_ROWAN.png)
# Garret-grade organic wide-brimmed weathered olive-taupe ranger hat with crisp
# white woodland blossom, warm weathered cheeks, kind hazel eyes under brim shadow,
# sculpted salt-and-pepper beard & long moss-olive ranger trenchcoat!
# ==============================================================================
SPECS["ROWAN"] = {
    "files": ["ROWAN.png", "trainer_LEADER_ROWAN.png"],
    "trainer": "LEADER_ROWAN.png",
    "portrait": "ROWAN_neutral.png",
    "head_split": 13,
    "palette": {
        # Wide-brimmed weathered olive-taupe ranger hat
        "h": "#2b2418",  # warm bark outline
        "H": "#504632",  # deep brim shadow
        "t": "#7c6e52",  # hat taupe mid
        "T": "#a89876",  # hat sunlit highlight
        # Woodland blossom tucked in hatband
        "w": "#f8faef",  # white petal
        "y": "#ecc654",  # blossom gold center
        "l": "#488644",  # leaf green
        # Salt-and-pepper beard & hair
        "g": "#524a42",  # beard dark
        "G": "#888076",  # beard grey mid
        "Q": "#c2bab0",  # silver-grey highlight
        # Warm weathered outdoor skin
        "o": "#683e2a",  # skin outline
        "s": "#b8805c",  # skin shade
        "S": "#dca47c",  # skin base
        "P": "#f4c49c",  # skin highlight
        # Kind forest-hazel eyes
        "e": "#222c1a",  # eye lash
        "E": "#7ea85a",  # olive-hazel iris
        # Moss-olive Verdance ranger trenchcoat
        "k": "#202b1c",  # coat outline
        "c": "#3a4c32",  # coat deep fold
        "C": "#58704a",  # coat olive mid
        "d": "#7c9866",  # coat shoulder highlight
        # Warm ochre undershirt & leather belt/satchel/boots
        "a": "#8c6a38",  # tunic shade
        "A": "#c8a05c",  # ochre tunic mid
        "b": "#3e2416",  # leather outline
        "B": "#74482a",  # leather brown
    },
    "down_idle": [
        "................",
        ".....hhhhhh.....",
        "...hhHTTTTHhh...",
        "..hHttTTTTlwh...",
        ".hHtttHHttlywh..",
        "hHTtttttttTwTHh.",
        "hHttHHHHHHHttHh.",
        ".hhHHsSSSSsHHhh.",
        "..gGSPPPPPSGg...",
        "..gSPeSSSePSg...",
        "..gSSEsPsESSg...",
        "..gGgsGQQGsGg...",
        "...ggGQQQGgg....",
        "..kCdgBAbgCdCk..",
        ".kCdCkABAkCdCk..",
        ".kCCkCABACkCCk..",
        ".kCCkCBBACkCCk..",
        ".kCdkcBAbkcCCk..",
        "..kSkcCccCckSk..",
        "..kCCcCccCcCCk..",
        "...kCck..kcCk...",
        "...bBbk..kbBb...",
        "....bb....bb....",
        "................",
    ],
    "down_step_l": [
        "..kCdgBAbgCdCk..",
        ".kCdCkABAkCdCk..",
        ".kCCkCABACkCCk..",
        ".kSkkCBBACkCCk..",
        "..kkcCBAbkcSk...",
        "..kCCcCccCcCkk..",
        "...kCck..kcCk...",
        "...bBbk..kcCk...",
        "....bb....bb....",
        "................",
    ],
    "down_step_r": [
        "..kCdgBAbgCdCk..",
        ".kCdCkABAkCdCk..",
        ".kCCkCABACkCCk..",
        ".kCCkCBBACkSk...",
        "..kSkcBAbkckk...",
        "..kkCcCccCcCCk..",
        "...kCck..kcCk...",
        "...kCck..kbBb...",
        "....bb....bb....",
        "................",
    ],
    "left_idle": [
        "................",
        ".....hhhhhh.....",
        "...hhHTTTTHhh...",
        "..hHttTwlTTHh...",
        ".hHtttTwyttTHh..",
        "hHTtttttttttTTh.",
        "hhHHHHHttHHHHhh.",
        "..hHsSPPGgHHh...",
        "..oSPPPGGgHHh...",
        "..oPeEPGGgHHh...",
        "..oSSsGGQgHHh...",
        "..oGQQQGGghh....",
        "...ggGQQGgh.....",
        "....kCdbBCk.....",
        "...kCdCBACCk....",
        "...kCCkCBCCk....",
        "...kCCkCdCCk....",
        "...kCdkcBCCk....",
        "...kSkcCCCCk....",
        "....kCCcCCCk....",
        "....kCccCCk.....",
        ".....bBbbb......",
        "......bbb.......",
        "................",
    ],
    "left_step_l": [
        "....kCdbBCk.....",
        "...kCdCBACCk....",
        "...kCCkCBCCk....",
        "...kCCkCCdCk....",
        "...kCCkCBckSk...",
        "...kCCcCCCCk....",
        "...kCck.kCCCk...",
        "...bBbk..kbBk...",
        "....bb....bb....",
        "................",
    ],
    "left_step_r": [
        "....kCdbBCk.....",
        "...kCdCBACCk....",
        "...kCCkCBCCk....",
        "..kSkCCdCCk.....",
        "..kCCkCBCCCk....",
        "...kCCcCCCCk....",
        "...kCck.kCCCk...",
        "....bBk..kbBbk..",
        "....bb....bbb...",
        "................",
    ],
    "up_idle": [
        "................",
        ".....hhhhhh.....",
        "...hhHTTTTHhh...",
        "..hHttTTTTttHh..",
        ".hHtttttttttTHh.",
        "hHTtttttttttTHh.",
        "hHttHHHHHHHttHh.",
        ".hhHGGGGGGHhh...",
        "..gGQQQQQQGg....",
        "..gGQQGGQQGg....",
        "...gGGGGGGg.....",
        "....ggGGgg......",
        "....kCddCk......",
        "..kCdCCCCdCk....",
        ".kCdCCCCCCdCk...",
        ".kCCkCdCdCkCCk..",
        ".kCCkCBBCBkCCk..",
        ".kCdkcCCCCkCCk..",
        "..kSkcCccCckSk..",
        "..kCCcCccCcCCk..",
        "...kCck..kcCk...",
        "...bBbk..kbBb...",
        "....bb....bb....",
        "................",
    ],
    "up_step_l": [
        "..kCdCCCCdCk....",
        ".kCdCCCCCCdCk...",
        ".kCCkCdCdCkCCk..",
        ".kSkkCBBCBkCCk..",
        "..kkcCCCCCkSk...",
        "..kCCcCccCcCkk..",
        "...kCck..kcCk...",
        "...bBbk..kcCk...",
        "....bb....bb....",
        "................",
    ],
    "up_step_r": [
        "..kCdCCCCdCk....",
        ".kCdCCCCCCdCk...",
        ".kCCkCdCdCkCCk..",
        ".kCCkCBBCBkSk...",
        "..kSkcCCCCckk...",
        "..kkCcCccCcCCk..",
        "...kCck..kcCk...",
        "...kCck..kbBb...",
        "....bb....bb....",
        "................",
    ],
}

# ==============================================================================
# 9. MOURNER (MOURNER.png & trainer_HOLLOW_MOURNER.png)
# Draped charcoal-ash hood with crisp 4-petal white woodland blossom pinned on
# upper-left, sculpted eerie ivory-bone tapered mask with hollow dark eye slits,
# tattered charcoal poncho/cloak fading organically into weathered moss-green hem!
# ==============================================================================
SPECS["MOURNER"] = {
    "files": ["MOURNER.png", "trainer_HOLLOW_MOURNER.png"],
    "trainer": "HOLLOW_MOURNER.png",
    "portrait": "MOURNER_neutral.png",
    "head_split": 13,
    "palette": {
        # Charcoal-ash hood & tattered cloak
        "h": "#181d1f",  # hood/cloak outline
        "H": "#2d3539",  # deep ash fold
        "c": "#475258",  # charcoal mid
        "C": "#6a7880",  # weathered ash highlight
        # Sculpted pale ash-bone mask
        "m": "#5a564e",  # mask carved shadow
        "M": "#a49e90",  # mask cheek shade
        "B": "#dcd8c8",  # bone mask base
        "W": "#f8f6ec",  # mask brow highlight
        # Haunting hollow eye slits
        "e": "#121618",  # deep hollow void
        "E": "#4c6258",  # faint ghostly sheen
        # White woodland blossom on hood
        "l": "#345c36",  # moss leaf dark
        "L": "#5c9254",  # moss leaf bright
        "f": "#d8e6d8",  # petal shade
        "F": "#ffffff",  # pure blossom white
        # Tattered moss-green cloak hem
        "g": "#283c28",  # moss dark
        "G": "#486842",  # moss mid
        "a": "#749862",  # moss lichen highlight
        # Dark robes & weathered boots
        "k": "#1c2022",  # robe/boot outline
        "d": "#32383a",  # robe/boot mid
    },
    "down_idle": [
        "................",
        ".....hhhhh......",
        "...hhHCCCHhh....",
        "..hHClFccCCHh...",
        ".hHClFFlCcCCHh..",
        ".hHCLfFlHccCHh..",
        ".hHCcHHWWWHcHh..",
        ".hHcHWBBBBWHcHh.",
        ".hHcHBeBBeBHcHh.",
        ".hHcHMeBBeMHcHh.",
        ".hHcHMBBBBMHcHh.",
        "..hHcHMBBMHcHh..",
        "...hHcHMMHcHh...",
        "..hHccCccCccHh..",
        ".hHccCCccCCccHh.",
        ".hHcCCcHHcCCcHh.",
        "hHcCCcHccHcCCcHh",
        "hHccCgHccHgCccHh",
        "hHgGGgGggGgGGghH",
        ".hGagGgaagGgaGh.",
        "..hgkdd..ddkgh..",
        "...kddk..kddk...",
        "....kk....kk....",
        "................",
    ],
    "down_step_l": [
        "..hHccCccCccHh..",
        ".hHccCCccCCccHh.",
        ".hHcCCcHHcCCcHh.",
        "hHcCCcHccHcCCcHh",
        "hHgGGgHccHgCccHh",
        ".hGagGgaagGGghH.",
        "..hgkdd..GgaGh..",
        "...kddk..kddk...",
        "....kk....kk....",
        "................",
    ],
    "down_step_r": [
        "..hHccCccCccHh..",
        ".hHccCCccCCccHh.",
        ".hHcCCcHHcCCcHh.",
        "hHcCCcHccHcCCcHh",
        "hHccCgHccHgGGghH",
        ".hHgGGgaagGgaGh.",
        "..hGagG..ddkgh..",
        "...kddk..kddk...",
        "....kk....kk....",
        "................",
    ],
    "left_idle": [
        "................",
        ".....hhhhh......",
        "...hhHCCCHhh....",
        "..hHCCCcCCHhh...",
        ".hHCcLFcCcCHHh..",
        ".hHclFFlCcCCHh..",
        ".hHWWflHcCCCHh..",
        "..hWBBHHcCCCHh..",
        "..hBeEBHcCCCHh..",
        "..hBeEMHcCCCHh..",
        "..hBMMHHcCCCHh..",
        "...hMMHHcCCCHh..",
        "....hhHHcCCHh...",
        "....hHccCCCHh...",
        "...hHcCCcCCCHh..",
        "...hHcCcHCCCcHh.",
        "...hHccCHCCCcHh.",
        "...hHgCgHCCgCHh.",
        "...hGGaGGgGGgHh.",
        "...hGagGgGgaGh..",
        "....kddkddkgh...",
        ".....kdddk......",
        "......kkk.......",
        "................",
    ],
    "left_step_l": [
        "....hHccCCCHh...",
        "...hHcCCcCCCHh..",
        "...hHcCcHCCCcHh.",
        "...hHccCHCCCcHh.",
        "...hHgCgHCCgCHh.",
        "...hGGaGGgGGgHh.",
        "...hGagG.hGgaGh.",
        "...kddk...kddk..",
        "....kk.....kk...",
        "................",
    ],
    "left_step_r": [
        "....hHccCCCHh...",
        "...hHcCCcCCCHh..",
        "...hHcCcHCCCcHh.",
        "...hHccCHCCCcHh.",
        "...hHgCgHCCgCHh.",
        "..hGGaGGgGGgHh..",
        "...hGagG.hGgaGh.",
        "....kdk..kkddk..",
        "....kk....kkk...",
        "................",
    ],
    "up_idle": [
        "................",
        ".....hhhhh......",
        "...hhHCCCHhh....",
        "..hHCCCcCCCHh...",
        ".hHCCcCCCcCCHh..",
        ".hHcCCcCcCCcHh..",
        ".hHcCCHcHCCcHh..",
        ".hHccCHcHCccHh..",
        ".hHccCcccCccHh..",
        ".hHcccCCCcccHh..",
        "..hHccCCCccHh...",
        "..hHccCcCccHh...",
        "...hHcCCCcHh....",
        "..hHccCCCccHh...",
        ".hHccCCcCCccHh..",
        ".hHcCCcCcCCcHh..",
        "hHcCCcCccCcCCcHh",
        "hHccCgCccCgCccHh",
        "hHgGGgGggGgGGghH",
        ".hGagGgaagGgaGh.",
        "..hgkdd..ddkgh..",
        "...kddk..kddk...",
        "....kk....kk....",
        "................",
    ],
    "up_step_l": [
        "..hHccCCCccHh...",
        ".hHccCCcCCccHh..",
        ".hHcCCcCcCCcHh..",
        "hHcCCcCccCcCCcHh",
        "hHgGGgCccCgCccHh",
        ".hGagGgaagGGghH.",
        "..hgkdd..GgaGh..",
        "...kddk..kddk...",
        "....kk....kk....",
        "................",
    ],
    "up_step_r": [
        "..hHccCCCccHh...",
        ".hHccCCcCCccHh..",
        ".hHcCCcCcCCcHh..",
        "hHcCCcCccCcCCcHh",
        "hHccCgCccCgGGghH",
        ".hHgGGgaagGgaGh.",
        "..hGagG..ddkgh..",
        "...kddk..kddk...",
        "....kk....kk....",
        "................",
    ],
}

# ==============================================================================
# 10. MARISOL (MARISOL.png & trainer_LEADER_MARISOL.png)
# High espresso curly top bun wrapped in a vibrant turquoise-teal sailor bandana
# with knotted flowing tails, curly temple locks, warm sun-kissed bronze skin,
# symmetrical sparkling eyes, cream maritime shirt, leather tool belt & sea-boots!
# ==============================================================================
SPECS["MARISOL"] = {
    "files": ["MARISOL.png", "trainer_LEADER_MARISOL.png"],
    "trainer": "LEADER_MARISOL.png",
    "portrait": "MARISOL_neutral.png",
    "head_split": 13,
    "palette": {
        # Espresso curly hair (4 stops)
        "h": "#241410",  # espresso outline
        "H": "#42261e",  # dark shadow
        "c": "#623a2e",  # espresso mid
        "C": "#845442",  # warm highlight
        # Vibrant turquoise-teal bandana & accent
        "t": "#14484e",  # teal outline
        "T": "#227a82",  # teal shadow
        "a": "#3ab2ba",  # vibrant turquoise
        "A": "#78e0e4",  # bright aqua sheen
        # Warm sun-kissed bronze skin
        "o": "#5c2e16",  # warm bronze outline
        "s": "#9e5a2e",  # bronze shade
        "S": "#cc7e46",  # warm bronze base
        "P": "#e8a268",  # sunlit bronze highlight
        # Warm bright symmetrical eyes
        "e": "#24120a",  # deep brown lash
        "E": "#e09c44",  # warm amber-hazel iris
        "w": "#ffffff",  # crisp sclera / shirt highlight
        # Cream-white maritime utility shirt
        "k": "#546072",  # cool slate shirt outline
        "u": "#bcc6d4",  # shirt fold shadow
        "U": "#e8eef2",  # cream-white shirt base
        # Deep maritime navy trousers & boots
        "n": "#162038",  # navy outline
        "N": "#283a60",  # navy mid
        "d": "#405a8c",  # navy highlight
        # Leather tool belt & brass buckle
        "b": "#582e16",  # belt outline
        "B": "#945428",  # belt leather
        "g": "#e4b442",  # brass buckle
    },
    "down_idle": [
        "................",
        ".....hhhhh......",
        "....hHcCCHh.....",
        "...hHcCCCcHh....",
        "..htTAAAAaTth...",
        ".htTAaaaaAATth..",
        ".htTTaaaaTTaTh..",
        ".hHcHSSSSSHcHh..",
        ".hHcSPPPPPSHch..",
        "..hSweSSSSEwSh..",
        "..hSwESSSSEwSh..",
        "..hHSSPPPPSSHh..",
        "...hHoSPPoHh....",
        "..kUUToSoTUUk...",
        ".oPUUkUTUkUUPo..",
        ".oPSkUuUwUkSPo..",
        ".oPSkUUwUUkSPo..",
        ".oSSkbBgBbkSSo..",
        "..ooBnNdNnBoo...",
        "...nNdN.NdNn....",
        "...nNdn.ndNn....",
        "...bBbn.nbBb....",
        "....bb...bb.....",
        "................",
    ],
    "down_step_l": [
        "..kUUToSoTUUk...",
        ".oPUUkUTUkUUPo..",
        ".oPSkUuUwUkSPo..",
        ".oSSkUUwUUkSPo..",
        "..ookbBgBbkSSo..",
        "...nBnNdNnBoo...",
        "...nNdNnNdNn....",
        "...bBbn.ndNn....",
        "....bb...bb.....",
        "................",
    ],
    "down_step_r": [
        "..kUUToSoTUUk...",
        ".oPUUkUTUkUUPo..",
        ".oPSkUuUwUkSPo..",
        ".oPSkUUwUUkSSo..",
        ".oSSkbBgBbkoo...",
        "..ooBnNdNnBn....",
        "...nNdNnNdNn....",
        "...nNdn.nbBb....",
        "....bb...bb.....",
        "................",
    ],
    "left_idle": [
        "................",
        ".......hhhh.....",
        "......hHcCCh....",
        ".....hHcCCCch...",
        "...htTAAAaTth...",
        "..htTAaaaATTh...",
        "..hHcTaaTTTat...",
        "..oSPPTaaTTaTt..",
        "..oPPPSHccTtt...",
        "..oPeEPSHcCHt...",
        "..oPwESPHcCH....",
        "..oPPPSHccHh....",
        "...oSPsPHhh.....",
        "....kUUTUUk.....",
        "...kUUkPPUUk....",
        "...kUwkPSkUk....",
        "...kUUkSSkUk....",
        "...bBgBSoBbk....",
        "....nNdNNdn.....",
        "....nNdnNdn.....",
        "....nNdnNdn.....",
        ".....bBbbb......",
        "......bbb.......",
        "................",
    ],
    "left_step_l": [
        "....kUUTUUk.....",
        "...kUUkUUUk.....",
        "...kUwkUPPk.....",
        "...kUUkUSSk.....",
        "...bBgBBoSk.....",
        "...nNdNNNdn.....",
        "...nNdn.nNdn....",
        "...bBbn..nbBk...",
        "....bb....bb....",
        "................",
    ],
    "left_step_r": [
        "....kUUTUUk.....",
        "...kUUkUUUk.....",
        "..oPPkUwUUk.....",
        "..oSSkUUUUk.....",
        "...oobBgBBk.....",
        "...nNdNNNdn.....",
        "...nNdn.nNdn....",
        "....bBn..nbBb...",
        "....bb....bb....",
        "................",
    ],
    "up_idle": [
        "................",
        ".....hhhhh......",
        "....hHcCCHh.....",
        "...hHcCCCcHh....",
        "..htTAAAAaTth...",
        ".htTAaaaaAATth..",
        ".htTTaAAAaTTth..",
        ".hHctTTaTTtcHh..",
        ".hHccTtATtccHh..",
        "..hHctTaTtcHh...",
        "..hHctTaTtcHh...",
        "...hHctTtcHh....",
        "....hHtttHh.....",
        "..kUUTTTTTUUk...",
        ".oPUUkUUUkUUPo..",
        ".oPSkUUUUUkSPo..",
        ".oPSkUuUuUkSPo..",
        ".oSSkbBBBbkSSo..",
        "..ooBnNdNnBoo...",
        "...nNdN.NdNn....",
        "...nNdn.ndNn....",
        "...bBbn.nbBb....",
        "....bb...bb.....",
        "................",
    ],
    "up_step_l": [
        "..kUUTTTTTUUk...",
        ".oPUUkUUUkUUPo..",
        ".oPSkUUUUUkSPo..",
        ".oSSkUuUuUkSPo..",
        "..ookbBBBbkSSo..",
        "...nBnNdNnBoo...",
        "...nNdNnNdNn....",
        "...bBbn.ndNn....",
        "....bb...bb.....",
        "................",
    ],
    "up_step_r": [
        "..kUUTTTTTUUk...",
        ".oPUUkUUUkUUPo..",
        ".oPSkUUUUUkSPo..",
        ".oPSkUuUuUkSSo..",
        ".oSSkbBBBBkoo...",
        "..ooBnNdNnBn....",
        "...nNdNnNdNn....",
        "...nNdn.nbBb....",
        "....bb...bb.....",
        "................",
    ],
}

# ==============================================================================
# 11. HOLLOW ADMIN (trainer_HOLLOW_ADMIN.png)
# Compact stocky shaved bald head (lowered 2px — ZERO egghead!), furrowed brow,
# stern amber-steel eyes, rugged thick dark-brown beard/goatee, towering broad
# weathered olive-taupe duster shoulders over charcoal ribbed tactical vest!
# ==============================================================================
SPECS["HOLLOW_ADMIN"] = {
    "files": ["trainer_HOLLOW_ADMIN.png"],
    "trainer": "HOLLOW_ADMIN.png",
    "portrait": "HOLLOW_ADMIN.png",
    "head_split": 13,
    "palette": {
        # Weathered tanned/scarred bald head & muscular forearms (sepia outline!)
        "o": "#4e2c1e",  # warm sepia skin outline
        "s": "#aa7252",  # skin deep shade
        "S": "#d49a74",  # skin base
        "P": "#ecc29c",  # bald crown/brow highlight
        "F": "#fae0c2",  # specular crown glint
        # Rugged thick dark-brown beard/goatee
        "b": "#2a1c14",  # beard outline
        "B": "#4e382a",  # beard dark
        "r": "#745844",  # beard highlight
        # Stern intense eyes
        "e": "#201410",  # brow/pupil
        "E": "#9a7652",  # amber-steel iris
        # Heavy olive-taupe duster trenchcoat (warm sepia-olive outline!)
        "k": "#2c261e",  # duster outline
        "c": "#544a3c",  # duster shadow
        "C": "#7c705c",  # duster mid
        "d": "#a4967e",  # duster shoulder/lapel highlight
        # Dark charcoal ribbed tactical vest & combat boots
        "v": "#1c1e26",  # vest/boot outline
        "V": "#323642",  # vest dark
        "u": "#4c5264",  # vest rib highlight
        # Gleaming steel belt buckle
        "g": "#828c9e",  # steel shadow
        "G": "#d2dae6",  # steel bright
    },
    "down_idle": [
        "................",
        "................",
        "................",
        "....ooooooo.....",
        "...oSPFFFPSo....",
        "..oSSPPPPPPSSo..",
        "..osSPPPPPPSso..",
        "..osssSSSSssso..",
        "..oSPeESSEePSo..",
        "..oSSsSSSsSSSo..",
        "..oSsbBrrBbsSo..",
        "..osbBrBBrBbso..",
        "...obBrrrrBbo...",
        ".kCdkVoSSoVkCdk.",
        "kCdCkvVuuVvkCdCk",
        "kCCdkvVuVuvkdCCk",
        "kCCckvVuuVvkcCCk",
        "kCSokvgGGgvkoSCk",
        "kCSoCvVvvVvCoSCk",
        ".kCCcvVvvVvcCCk.",
        "..kCcvV..VvCck..",
        "..vVuv....vuVv..",
        "...vv......vv...",
        "................",
    ],
    "down_step_l": [
        ".kCdkVoSSoVkCdk.",
        "kCdCkvVuuVvkCdCk",
        "kCCdkvVuVuvkdCCk",
        "kCSokvVuuVvkcCCk",
        ".koCkvgGGgvkoSCk",
        ".kCCcvVvvVvCoCk.",
        "..kCcvVvvVvcCCk.",
        "..vVuv...VvCck..",
        "...vv.....vvv...",
        "................",
    ],
    "down_step_r": [
        ".kCdkVoSSoVkCdk.",
        "kCdCkvVuuVvkCdCk",
        "kCCdkvVuVuvkdCCk",
        "kCCckvVuuVvkoSCk",
        "kCSokvgGGgvkCok.",
        ".kCocvVvvVvcCCk.",
        ".kCCcvVvvVvcCk..",
        "..kCcv...vvuVv..",
        "...vvv.....vv...",
        "................",
    ],
    "left_idle": [
        "................",
        "................",
        "................",
        "....ooooooo.....",
        "...oSPFFFPSo....",
        "..oSSPPPPPPSSo..",
        "..oSPPPPPPSSso..",
        "..osssPPPPSSso..",
        "..oPeEPSsSSsso..",
        "..oSSsSSsSSsso..",
        "..obBrSSsSSsso..",
        "..obBrrSsSSso...",
        "...obBrSssoo....",
        "...kCdkVVkCk....",
        "..kCdCVukCdCk...",
        "..kCCkVukCdCk...",
        "..kCCkSokCdCk...",
        "..kCgkSokCdCk...",
        "..kCCvVkkCCCk...",
        "...kCcvVCCCCk...",
        "...vVuvVCCCk....",
        "....vVuuvv......",
        ".....vvvv.......",
        "................",
    ],
    "left_step_l": [
        "...kCdkVVkCk....",
        "..kCdCVukCdCk...",
        "..kCCkVukCdCk...",
        "..kCCkVVkCSok...",
        "..kCgkVvkCSok...",
        "..kCCvVkkCCCk...",
        "..kCcvV.kCCCck..",
        "..vVuv...kvVv...",
        "...vv.....vv....",
        "................",
    ],
    "left_step_r": [
        "...kCdkVVkCk....",
        "..kCdCVukCdCk...",
        "..kCCkVukCdCk...",
        ".oSkCkVukCdCk...",
        ".oSkCgkVkCdCk...",
        "..kCCvVkkCCCk...",
        "..kCcvV.kCCCck..",
        "...vVv...kvVuv..",
        "...vv.....vvv...",
        "................",
    ],
    "up_idle": [
        "................",
        "................",
        "................",
        "....ooooooo.....",
        "...oSPFFFPSo....",
        "..oSSPPPPPPSSo..",
        "..oSSSSSSSSSSo..",
        "..osSSSSSSSSso..",
        "..osSSSSSSSSso..",
        "...osSSSSSSso...",
        "...ossSSSSsso...",
        "....oosSSsoo....",
        "....kCddddCk....",
        ".kCdkCCCCCCkCdk.",
        "kCdCkCdCCdCkCdCk",
        "kCCdkCCCCCCkdCCk",
        "kCCckCccccCkcCCk",
        "kCSokCCCCCCkoSCk",
        "kCSoCcCccCcCoSCk",
        ".kCCccCccCccCCk.",
        "..kCcvV..VvCck..",
        "..vVuv....vuVv..",
        "...vv......vv...",
        "................",
    ],
    "up_step_l": [
        ".kCdkCCCCCCkCdk.",
        "kCdCkCdCCdCkCdCk",
        "kCCdkCCCCCCkdCCk",
        "kCSokCccccCkcCCk",
        ".koCkCCCCCCkoSCk",
        ".kCCccCccCcCoCk.",
        "..kCcvV..VvcCCk.",
        "..vVuv...VvCck..",
        "...vv.....vvv...",
        "................",
    ],
    "up_step_r": [
        ".kCdkCCCCCCkCdk.",
        "kCdCkCdCCdCkCdCk",
        "kCCdkCCCCCCkdCCk",
        "kCCckCccccCkoSCk",
        "kCSokCCCCCCkCok.",
        ".kCoccCccCccCCk.",
        ".kCCcvV..VvcCk..",
        "..kCcv...vvuVv..",
        "...vvv.....vv...",
        "................",
    ],
}

# ==============================================================================
# 12. MERIDIAN DIRECTORATE (trainer_MERIDIAN_DIRECTORATE.png)
# Tall peaked officer cap in crisp slate-navy with silver band/emblem,
# razor-sharp glowing neon-cyan tactical visor with bright diagonal white glint,
# commanding jawline, double-breasted slate-navy greatcoat, gold epaulettes & crimson sash!
# ==============================================================================
SPECS["MERIDIAN_DIRECTORATE"] = {
    "files": ["trainer_MERIDIAN_DIRECTORATE.png"],
    "trainer": "MERIDIAN_DIRECTORATE.png",
    "portrait": "MERIDIAN_ADMIN_neutral.png",
    "head_split": 13,
    "palette": {
        # Crisp slate-navy military cap & greatcoat
        "k": "#151d2e",  # military navy outline
        "c": "#25334a",  # deep slate-navy fold
        "C": "#3a4f70",  # slate-navy mid
        "d": "#5a749c",  # crisp shoulder/cap sheen
        # Metallic silver cap band & double-breasted buttons
        "a": "#8aa0bc",  # silver shadow
        "A": "#dde8f6",  # gleaming silver
        # Glowing cyan tactical visor
        "v": "#0e4660",  # visor frame
        "V": "#20b4e2",  # vibrant cyan glow
        "q": "#86ecff",  # bright neon cyan
        "W": "#ffffff",  # diagonal visor specular glint
        # Sharp commanding pale skin & silver-slate temples
        "h": "#3e485c",  # temple hair
        "o": "#5c3e3a",  # crisp jaw outline
        "s": "#c49884",  # skin shade
        "S": "#e8ccba",  # skin base
        "P": "#fce4d2",  # skin highlight
        # Metallic gold officer epaulettes
        "g": "#8e6016",  # gold shadow
        "G": "#e2b234",  # gold bright
        "Y": "#fff098",  # gold glint
        # Vivid crimson waist sash & collar piping
        "r": "#741626",  # crimson dark
        "R": "#cc263e",  # vivid crimson
        "x": "#f24c60",  # crimson highlight
        # Polished tactical gloves & boots
        "n": "#141824",  # boot/glove outline
        "N": "#2e364c",  # boot mid
        "m": "#4c5878",  # boot highlight
    },
    "down_idle": [
        "................",
        "....kkkkkkk.....",
        "..kkCdddddCkk...",
        ".kCdCCCCCCCdCk..",
        ".kCccaaAaaCcCk..",
        ".kCkkAAAAAkkCk..",
        ".kkcckkkkkcckk..",
        "..hkvWqVVVvkhh..",
        "..hkvVqWVqvkhh..",
        "..oSvVVVVVvSo...",
        "...oSPPPPPSo....",
        "...oSsPPPsSo....",
        "....oSSPPSSo....",
        "..kGYgkrRrkGYk..",
        ".kGYGkCWWCkGYGk.",
        ".kCdCkCACACkCdCk",
        ".kCCkCCcCcCCkCCk",
        ".kCCkcACACckCCk.",
        ".kNnkcrRxrcknNk.",
        "..kCckCRRCkcCk..",
        "...kCck..kcCk...",
        "...nNmk..kmNn...",
        "....nn....nn....",
        "................",
    ],
    "down_step_l": [
        "..kGYgkrRrkGYk..",
        ".kGYGkCWWCkGYGk.",
        ".kCdCkCACACkCdCk",
        ".kNnkCCcCcCCkCCk",
        "..nnkCACACkCnNk.",
        "..kCckrRxrckCkk.",
        "...kCckCRkcCk...",
        "...nNmk..kcCk...",
        "....nn....nn....",
        "................",
    ],
    "down_step_r": [
        "..kGYgkrRrkGYk..",
        ".kGYGkCWWCkGYGk.",
        ".kCdCkCACACkCdCk",
        ".kCCkCCcCcCCknNk",
        ".kNnkCACACkCnn..",
        "..kkCkrRxrckCCk.",
        "...kCckRCkcCk...",
        "...kCck..kmNn...",
        "....nn....nn....",
        "................",
    ],
    "left_idle": [
        "................",
        "....kkkkkkk.....",
        "..kkCdddddCkk...",
        ".kCdCCCCCCCdCk..",
        ".kCcaAAaaaCcCk..",
        "kkCkAAkkkkkkCk..",
        "kkcckkkkkkkkkk..",
        "..kvWqqVhCCkh...",
        "..kvVqqVhCCkh...",
        "..oSVVVVhCckh...",
        "..oSPPPShhhkh...",
        "..oSSsPShhhh....",
        "...oSPsPoh......",
        "....kGYGrCk.....",
        "...kGYGkCCCk....",
        "...kCAkCdCCk....",
        "...kCCkCdCCk....",
        "...kCAknNkCk....",
        "...krRxnNkCk....",
        "...kCRcCCCCk....",
        "....kCccCCk.....",
        ".....nNmmn......",
        "......nnn.......",
        "................",
    ],
    "left_step_l": [
        "....kGYGrCk.....",
        "...kGYGkCCCk....",
        "...kCAkCdCCk....",
        "...kCCkCCnNk....",
        "...krRxCCnNk....",
        "...kCRcCCCCk....",
        "...kCck.kCCCk...",
        "...nNmk..knNk...",
        "....nn....nn....",
        "................",
    ],
    "left_step_r": [
        "....kGYGrCk.....",
        "...kGYGkCCCk....",
        "..knNkACdCCk....",
        "..knNkCCdCCk....",
        "...kCAkrRxCk....",
        "...kCRcCCCCk....",
        "...kCck.kCCCk...",
        "....nNk..knNmk..",
        "....nn....nnn...",
        "................",
    ],
    "up_idle": [
        "................",
        "....kkkkkkk.....",
        "..kkCdddddCkk...",
        ".kCdCCCCCCCdCk..",
        ".kCccaaaaaCcCk..",
        ".kCkkAAAAAkkCk..",
        ".kkCCCCCCCCckk..",
        "..kkCCcccCCkk...",
        "..hkkkkkkkkkh...",
        "..hkhcccccchh...",
        "...hhcccccch....",
        "....hhhhhhh.....",
        "....kCdddCk.....",
        "..kGYgCCCCgGYk..",
        ".kGYGkCCCCkGYGk.",
        ".kCdCkCdCdCkCdCk",
        ".kCCkCCCCCCkCCk.",
        ".kCCkCccccCkCCk.",
        ".kNnkcrRxrcknNk.",
        "..kCckCRRCkcCk..",
        "...kCck..kcCk...",
        "...nNmk..kmNn...",
        "....nn....nn....",
        "................",
    ],
    "up_step_l": [
        "..kGYgCCCCgGYk..",
        ".kGYGkCCCCkGYGk.",
        ".kCdCkCdCdCkCdCk",
        ".kNnkCCCCCCkCCk.",
        "..nnkCccccCknNk.",
        "..kCckrRxrckCkk.",
        "...kCck..kcCk...",
        "...nNmk..kcCk...",
        "....nn....nn....",
        "................",
    ],
    "up_step_r": [
        "..kGYgCCCCgGYk..",
        ".kGYGkCCCCkGYGk.",
        ".kCdCkCdCdCkCdCk",
        ".kCCkCCCCCCknNk.",
        ".kNnkCccccCknn..",
        "..kkCkrRxrckCCk.",
        "...kCck..kcCk...",
        "...kCck..kmNn...",
        "....nn....nn....",
        "................",
    ],
}


def triple_sync_save(im: Image.Image, filenames: list[str]) -> list[tuple[str, str]]:
    """Write independent copies (nlink == 1, identical SHA-256) to all 3 sync dirs."""
    synced = []
    for fn in filenames:
        shas = []
        for d in SYNC_DIRS:
            d.mkdir(parents=True, exist_ok=True)
            out = d / fn
            if out.exists() or out.is_symlink():
                out.unlink()
            im.save(out, format="PNG")
            st = out.stat()
            assert st.st_nlink == 1, f"{out}: nlink={st.st_nlink} != 1"
            shas.append(hashlib.sha256(out.read_bytes()).hexdigest())
        assert len(set(shas)) == 1, f"{fn}: SHA mismatch across sync dirs!"
        synced.append((fn, shas[0][:12]))
    return synced


def get_4dirs(im: Image.Image) -> list[Image.Image]:
    w, h = im.size
    cw, ch = w // 4, h // 4
    return [im.crop((0, r * ch, cw, (r + 1) * ch)) for r in range(4)]


def get_row_walk(im: Image.Image, row: int = 0) -> list[Image.Image]:
    w, h = im.size
    cw, ch = w // 4, h // 4
    return [im.crop((c * cw, row * ch, (c + 1) * cw, (row + 1) * ch)) for c in range(4)]


def build_qa_sheet(names: list[str], outpath: Path, title: str) -> None:
    """4x side-by-side QA contact sheet:
    Battle Sprite F0 | Portrait | 4x New OW (D/L/R/U) | 4x Sister-Game Ref (GARRET/NOVA/AMARIA/SHIV)."""
    sister_names = ["GARRET", "NOVA", "AMARIA", "SHIV"]
    sister_ims = {
        s: Image.open(SYNC_DIRS[0] / f"{s}.png").convert("RGBA")
        for s in sister_names
    }
    row_h = 232
    W = 1360
    H = 44 + len(names) * row_h
    canvas = Image.new("RGBA", (W, H), (30, 34, 42, 255))
    draw = ImageDraw.Draw(canvas)
    draw.text((14, 12), title, fill=(255, 232, 150, 255))

    for i, name in enumerate(names):
        spec = SPECS[name]
        ow = Image.open(SYNC_DIRS[0] / spec["files"][0]).convert("RGBA")
        y0 = 40 + i * row_h
        draw.rectangle([10, y0, W - 10, y0 + row_h - 8], fill=(44, 50, 60, 255), outline=(74, 84, 100, 255))
        draw.text(
            (18, y0 + 6),
            f"{name} -> {', '.join(spec['files'])}",
            fill=(240, 246, 255, 255),
        )

        # Battle sprite F0 (160x160)
        tp = TR_DIR / spec["trainer"]
        if tp.exists():
            tim = Image.open(tp).convert("RGBA")
            f0 = tim.crop((0, 0, min(160, tim.width), min(160, tim.height)))
            draw.rectangle([18, y0 + 30, 178, y0 + 190], fill=(68, 76, 92, 255))
            canvas.alpha_composite(f0, (18, y0 + 30))

        # Portrait (96x96 -> 128x128? Keep crisp 1x 96x96!)
        pp = PORT_DIR / spec["portrait"]
        if pp.exists():
            pim = Image.open(pp).convert("RGBA")
            draw.rectangle([190, y0 + 30, 286, y0 + 126], fill=(56, 62, 74, 255))
            canvas.alpha_composite(pim, (190, y0 + 30))

        # Old OW Down idle (3x) right below portrait for instant delta check
        old_p = BEFORE_DIR / spec["files"][0]
        if old_p.exists():
            old_ow = Image.open(old_p).convert("RGBA")
            old_d0 = get_4dirs(old_ow)[0].resize((64, 96), Image.Resampling.NEAREST)
            draw.text((190, y0 + 130), "OLD 2x", fill=(220, 140, 140, 255))
            draw.rectangle([222, y0 + 128, 286, y0 + 224], fill=(92, 122, 88, 255))
            canvas.alpha_composite(old_d0, (222, y0 + 128))

        # New OW 4 dirs at 4x (128x192 each!) on grass-like tile ground
        dirs = get_4dirs(ow)
        x = 304
        for di, dimg in enumerate(dirs):
            s4 = dimg.resize((dimg.width * 4, dimg.height * 4), Image.Resampling.NEAREST)
            bg_col = (102, 134, 96, 255) if di % 2 == 0 else (76, 84, 98, 255)
            draw.rectangle([x, y0 + 26, x + s4.width, y0 + 26 + s4.height], fill=bg_col)
            canvas.alpha_composite(s4, (x, y0 + 26))
            x += s4.width + 8

        # Sister-Game Reference right beside it at 4x!
        sref_name = sister_names[i % len(sister_names)]
        sref = sister_ims[sref_name]
        sdirs = get_4dirs(sref)
        draw.text((x + 16, y0 + 6), f"REF: {sref_name} (4x)", fill=(170, 230, 185, 255))
        for si in [0, 1]:
            sd = sdirs[si]
            s4 = sd.resize((sd.width * 4, sd.height * 4), Image.Resampling.NEAREST)
            ry = y0 + 26 + (192 - s4.height)
            draw.rectangle([x + 16, y0 + 26, x + 16 + s4.width, y0 + 218], fill=(102, 134, 96, 255))
            canvas.alpha_composite(s4, (x + 16, ry))
            x += s4.width + 8

    canvas.save(outpath)


def build_walk_qa_sheet(outpath: Path) -> None:
    """3x walk-cycle contact sheet showing Down (0..3) and Left (0..3) walk frames for all 12 heroes."""
    names = list(SPECS.keys())
    row_h = 166
    W = 1220
    H = 40 + len(names) * row_h
    canvas = Image.new("RGBA", (W, H), (30, 34, 42, 255))
    draw = ImageDraw.Draw(canvas)
    draw.text((14, 10), "WALK CYCLE QA (3x) - DOWN (0,1,2,3) & LEFT (0,1,2,3) FOR ALL 12 HEROES", fill=(255, 232, 150, 255))
    for i, name in enumerate(names):
        spec = SPECS[name]
        ow = Image.open(SYNC_DIRS[0] / spec["files"][0]).convert("RGBA")
        y0 = 36 + i * row_h
        draw.rectangle([10, y0, W - 10, y0 + row_h - 6], fill=(44, 50, 60, 255), outline=(72, 82, 98, 255))
        draw.text((18, y0 + 6), name, fill=(240, 246, 255, 255))
        x = 160
        for row_idx, label in [(0, "DOWN"), (1, "LEFT")]:
            frames = get_row_walk(ow, row_idx)
            for fi, fr in enumerate(frames):
                s3 = fr.resize((fr.width * 3, fr.height * 3), Image.Resampling.NEAREST)
                draw.rectangle([x, y0 + 10, x + s3.width, y0 + 10 + s3.height], fill=(96, 126, 92, 255))
                canvas.alpha_composite(s3, (x, y0 + 10))
                x += s3.width + 8
            x += 32
    canvas.save(outpath)


def build_showcase_plate(outpath: Path) -> None:
    """Clean web-ready Before vs. After Showcase Plate (ASCII text only, no em-dashes)."""
    names = list(SPECS.keys())
    outpath.parent.mkdir(parents=True, exist_ok=True)
    # 2 columns x 6 rows layout, crisp 1320px wide!
    col_w = 640
    row_h = 186
    W = col_w * 2 + 40
    H = 92 + 6 * row_h + 24
    canvas = Image.new("RGBA", (W, H), (22, 25, 33, 255))
    draw = ImageDraw.Draw(canvas)

    # Header bar
    draw.rectangle([0, 0, W, 74], fill=(30, 36, 48, 255))
    draw.line([0, 74, W, 74], fill=(96, 130, 196, 255), width=2)
    draw.text((22, 16), "POKEMON PRISMFALL: SISTER-GAME GRADE OVERWORLD OVERHAUL (HERO CAST WAVE 1)", fill=(255, 232, 152, 255))
    draw.text((22, 42), "12 Core Heroes | Hue-Shifted Outlines, 5-Tone Volumetric Hair, Bright Eyes, Zero Side-Profile Beaks, Full Walk Cycles", fill=(182, 200, 228, 255))

    for idx, name in enumerate(names):
        spec = SPECS[name]
        col = idx % 2
        row = idx // 2
        x0 = 20 + col * col_w
        y0 = 90 + row * row_h
        draw.rectangle([x0, y0, x0 + col_w - 16, y0 + row_h - 10], fill=(36, 42, 54, 255), outline=(66, 76, 96, 255))
        draw.text((x0 + 12, y0 + 8), f"{name}", fill=(246, 248, 255, 255))
        draw.text((x0 + 215, y0 + 8), "BEFORE (3x)", fill=(224, 132, 132, 255))
        draw.text((x0 + 355, y0 + 8), "AFTER: SISTER-GAME STANDARD (3x)", fill=(138, 232, 168, 255))

        # Battle sprite F0 scaled to 120x120 (crisp? Keep exact 80x80 native? Better: crop centered 120x120 from 160x160!)
        tp = TR_DIR / spec["trainer"]
        if tp.exists():
            tim = Image.open(tp).convert("RGBA")
            f0 = tim.crop((20, 12, 140, 156))  # 120x144 exact 1:1 native pixels!
            draw.rectangle([x0 + 12, y0 + 26, x0 + 132, y0 + 170], fill=(54, 62, 78, 255))
            canvas.alpha_composite(f0, (x0 + 12, y0 + 26))

        # Portrait 1x (96x96) -> place? No, keep clean space for Before (D) + After (D, L, U) at 3x!
        # Before Down Idle at 3x (96x144)
        old_p = BEFORE_DIR / spec["files"][0]
        if old_p.exists():
            old_ow = Image.open(old_p).convert("RGBA")
            od = get_4dirs(old_ow)[0].resize((96, 144), Image.Resampling.NEAREST)
            draw.rectangle([x0 + 196, y0 + 26, x0 + 292, y0 + 170], fill=(86, 110, 84, 255))
            canvas.alpha_composite(od, (x0 + 196, y0 + 26))

        # Arrow indicator
        draw.text((x0 + 306, y0 + 88), "->", fill=(255, 224, 130, 255))

        # After Down, Left, Up at 3x (96x144 each)
        new_ow = Image.open(SYNC_DIRS[0] / spec["files"][0]).convert("RGBA")
        ndirs = get_4dirs(new_ow)
        ax = x0 + 332
        for di in [0, 1, 3]:
            sd = ndirs[di].resize((96, 144), Image.Resampling.NEAREST)
            draw.rectangle([ax, y0 + 26, ax + 96, y0 + 170], fill=(96, 128, 92, 255))
            canvas.alpha_composite(sd, (ax, y0 + 26))
            ax += 98

    canvas.save(outpath)


def main() -> None:
    print("=== BUILDING HERO CAST WAVE 1 (SISTER-GAME STANDARD) ===")
    all_names = list(SPECS.keys())
    for name in all_names:
        spec = SPECS[name]
        im = build_charset(name, spec)
        st = verify_charset(name, im)
        synced = triple_sync_save(im, spec["files"])
        files_str = ", ".join(f"{fn}({sha})" for fn, sha in synced)
        print(
            f"[PASS] {name:20s} | cols={st['colors']:2d} | foot_y={st['foot_min']}..{st['foot_max']} "
            f"| semi={st['semi']} orphans={st['orphans']} mirror={st['mirror_diffs']} blk={st['pure_black']} "
            f"| {files_str}"
        )

    build_qa_sheet(all_names[:6], Path("/tmp/v13_hero_ow_qa_1.png"), "V13 HERO OVERWORLD QA SHEET 1 (4x) - KESTREL, NYX, KAITO, VALEN, JUNO, ILSA")
    build_qa_sheet(all_names[6:], Path("/tmp/v13_hero_ow_qa_2.png"), "V13 HERO OVERWORLD QA SHEET 2 (4x) - SIGRUN, ROWAN, MOURNER, MARISOL, HOLLOW_ADMIN, DIRECTORATE")
    build_walk_qa_sheet(Path("/tmp/v13_hero_ow_walks.png"))
    build_showcase_plate(SHOWCASE_PATH)
    print("\nSaved QA sheets:")
    print("  /tmp/v13_hero_ow_qa_1.png")
    print("  /tmp/v13_hero_ow_qa_2.png")
    print("  /tmp/v13_hero_ow_walks.png")
    print(f"  {SHOWCASE_PATH}")


if __name__ == "__main__":
    main()
