#!/usr/bin/env python3
"""
Redraw 5 flawed RPG Maker XP overworld trainer charsets (128x192, 4x4 grid of
32x48 cells at exact2x scale = native 16x24 pixel art doubled with NEAREST)
to authentic Gen-5 B2W2 overworld craft matching VALEN.png & KESTREL.png.

Targets (6 files, NYX.png == trainer_LEADER_NYX.png):
  1. NYX.png & trainer_LEADER_NYX.png
  2. trainer_HOLLOW_ADMIN.png
  3. trainer_HOLLOW_GRUNT_M.png
  4. trainer_HOLLOW_GRUNT_F.png
  5. trainer_MERIDIAN_DIRECTORATE.png
"""

import hashlib
from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np

SYNC_DIRS = [
    Path("/home/antigravity/pf_wt/graphics/Characters"),
    Path("/home/antigravity/pf_wt/art/out/Graphics/Characters"),
    Path("/home/antigravity/pf_engine_run/game/Graphics/Characters"),
]
BEFORE_DIR = Path("/tmp/sakuga_ow_before")
PROOF_PATH = Path("/tmp/sakuga_ow_v2_before_after.png")


def hex_rgba(h: str) -> tuple[int, int, int, int]:
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255)


def render_grid(grid: list[str], palette: dict[str, tuple[int, int, int, int]]) -> np.ndarray:
    assert len(grid) == 24, f"Expected 24 rows, got {len(grid)}"
    arr = np.zeros((24, 16, 4), dtype=np.uint8)
    for y, row in enumerate(grid):
        assert len(row) == 16, f"Row {y} len {len(row)} != 16: {row!r}"
        for x, ch in enumerate(row):
            if ch == ".":
                continue
            if ch not in palette:
                raise KeyError(f"Unknown palette key {ch!r} at ({x},{y})")
            arr[y, x] = palette[ch]
    return arr


def build_charset(spec: dict) -> Image.Image:
    pal = {k: hex_rgba(v) for k, v in spec["palette"].items()}
    d0 = render_grid(spec["down_idle"], pal)
    d1 = render_grid(spec["down_step_l"], pal)
    d3 = render_grid(spec["down_step_r"], pal)

    l0 = render_grid(spec["left_idle"], pal)
    l1 = render_grid(spec["left_step_l"], pal)
    l3 = render_grid(spec["left_step_r"], pal)

    # Row 2 (Right) MUST be exact horizontal mirror of Row 1 (Left)
    r0 = l0[:, ::-1, :].copy()
    r1 = l1[:, ::-1, :].copy()
    r3 = l3[:, ::-1, :].copy()

    u0 = render_grid(spec["up_idle"], pal)
    u1 = render_grid(spec["up_step_l"], pal)
    u3 = render_grid(spec["up_step_r"], pal)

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
    im_2x = im_native.resize((128, 192), Image.Resampling.NEAREST)
    return im_2x


def verify_charset(img: Image.Image, name: str) -> dict:
    assert img.size == (128, 192), f"{name}: bad size {img.size}"
    arr = np.array(img)
    alpha = arr[:, :, 3]
    semi = int(np.sum((alpha > 0) & (alpha < 255)))
    assert semi == 0, f"{name}: semi-transparent pixels={semi}"

    ex2 = (
        np.all(arr[0::2, 0::2] == arr[1::2, 0::2])
        and np.all(arr[0::2, 0::2] == arr[0::2, 1::2])
        and np.all(arr[0::2, 0::2] == arr[1::2, 1::2])
    )
    assert ex2, f"{name}: failed exact2x check"

    nat = arr[::2, ::2]
    nat_a = nat[:, :, 3] > 0
    orphans = 0
    foot_ys = []
    for r in range(4):
        for c in range(4):
            cell_a = nat_a[r * 24 : (r + 1) * 24, c * 16 : (c + 1) * 16]
            ys, xs = np.where(cell_a)
            assert len(ys) > 0, f"{name}: empty cell ({r},{c})"
            foot_y_2x = int(ys.max()) * 2 + 1
            foot_ys.append(foot_y_2x)
            assert 44 <= foot_y_2x <= 46, f"{name}: cell ({r},{c}) foot_y={foot_y_2x} out of [44..46]"
            for y, x in zip(ys, xs):
                nbr = 0
                for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    ny, nx = y + dy, x + dx
                    if 0 <= ny < 24 and 0 <= nx < 16 and cell_a[ny, nx]:
                        nbr += 1
                if nbr == 0:
                    orphans += 1
    assert orphans == 0, f"{name}: {orphans} orphan pixels"

    r1 = arr[48:96, :]
    r2 = arr[96:144, :]
    r2m = np.concatenate([r2[:, i * 32 : (i + 1) * 32][:, ::-1, :] for i in range(4)], axis=1)
    sym_diff = float(np.mean(np.any(r1 != r2m, axis=-1)) * 100.0)
    assert sym_diff == 0.0, f"{name}: Row1 vs mirror(Row2) diff={sym_diff}%"

    uniq = len(np.unique(arr[alpha == 255][:, :3].reshape(-1, 3), axis=0))
    return {
        "name": name,
        "colors": uniq,
        "semi": semi,
        "orphans": orphans,
        "foot_min": min(foot_ys),
        "foot_max": max(foot_ys),
        "sym_diff": sym_diff,
    }


# =============================================================================
# 1. NYX — Elite Four / Cynthia / Grimsley-tier Shadow-Ops Broker
# Ref: Trainers/LEADER_NYX.png & EBDX/VS/NYX.png
# Palette:
#   # = deep midnight outline (#0e0c18)
#   h = jet-black/midnight hair shadow (#171628)
#   H = midnight-indigo hair mid (#282744)
#   L = cool silky midnight sheen (#484870)
#   s = porcelain skin highlight (#f0dcc2)
#   S = pale skin mid (#dcc2a2)
#   w = warm skin shadow (#ae8c76)
#   W = warm dark skin contour (#543c40)
#   g = sharp golden-amber eye iris (#e4a428)
#   e = dark lash / sharp pupil (#140c1c)
#   r = deep wine cloak dark edge (#26081d)
#   p = deep burgundy-plum cloak shadow (#461238)
#   P = rich burgundy-plum cloak mid (#6e1e54)
#   m = velvety plum cloak highlight (#9a3476)
#   v = glinting silver crescent clasp (#f2f4ff)
#   V = silver clasp mid (#98a0c4)
#   k = obsidian longcoat shadow (#181726)
#   c = tailored obsidian coat mid (#2a2a3e)
#   C = obsidian coat highlight (#42425c)
#   t = slate trouser mid (#4c5674)
#   T = slate trouser shadow (#30374e)
# =============================================================================
NYX_SPEC = {
    "palette": {
        "#": "#0e0c18",
        "h": "#171628",
        "H": "#282744",
        "L": "#484870",
        "s": "#f0dcc2",
        "S": "#dcc2a2",
        "w": "#ae8c76",
        "W": "#543c40",
        "g": "#d89222",
        "e": "#140c1c",
        "r": "#26081d",
        "p": "#461238",
        "P": "#6e1e54",
        "m": "#9a3476",
        "v": "#f2f4ff",
        "V": "#98a0c4",
        "k": "#181726",
        "c": "#2a2a3e",
        "C": "#42425c",
        "t": "#4c5674",
        "T": "#30374e",
    },
    "down_idle": [
        "................",  # 00
        "................",  # 01
        ".....##HH##.....",  # 02 sleek tall silhouette
        "....#HLHHLH#....",  # 03 silky midnight-indigo hair sheen
        "...#HLHHHHHH#...",  # 04
        "..#HHhHHLHhHH#..",  # 05 asymmetric side-swept wave on viewer's left
        "..#HHhHsSsSHh#..",  # 06 bangs curving across left brow, right cheek open
        "..#HhhSsSsSHh#..",  # 07 pale porcelain face
        "..#HhSeSSSeSH#..",  # 08 sharp dark upper lashes!
        "..#HhSgSSSgSw#..",  # 09 piercing golden-amber eyes!
        "...#h#wSSSw#h#..",  # 10 sculpted narrow chin beneath eyes
        "..#hrmP#WW#Pmr..",  # 11 burgundy shoulder capelet + hair lock on left
        "..rPPPpvV#PPpr..",  # 12 asymmetric cloak + glinting silver crescent clasp!
        "..rPPmPPkPPppr..",  # 13 velvet burgundy cloak sloping lower on left
        "..rppp#kCCk#pr..",  # 14 tailored obsidian belted bodice
        "...r#kCkVVkCk#..",  # 15 cinched waist + silver buckle
        "...#kCckkkcCk#..",  # 16 sleek flared longcoat
        "..#kCckTTTkcCk#.",  # 17 split longcoat tails over slate trousers!
        "..#kc#kTTTk#ck#.",  # 18
        "..#k##kTtTk##k#.",  # 19 dramatic flared hem
        "...#rP#...#Pr#..",  # 20 plum-cuffed tall boots
        "....#k#...#k#...",  # 21
        "....##.....##...",  # 22 anchored at y=22 (45 in 2x)
        "................",  # 23
    ],
    "down_step_l": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px poised walk bob
        ".....##HH##.....",  # 03
        "....#HLHHLH#....",  # 04
        "...#HLHHHHHH#...",  # 05
        "..#HHhHHLHhHH#..",  # 06
        "..#HHhHsSsSHh#..",  # 07
        "..#HhhSsSsSHh#..",  # 08
        "..#HhSeSSSeSH#..",  # 09
        "..#HhSgSSSgSw#..",  # 10
        "...#h#wSSSw#h#..",  # 11
        "..#hrmP#WW#Pmr..",  # 12
        "..rPPPpvV#PPpr..",  # 13
        "..rPPmPPkPPppr..",  # 14
        "..rppp#kCCk#pr..",  # 15
        "...#kCkVVkCk#...",  # 16
        "..#kCckTTkcCk#..",  # 17 coat sways gracefully
        "..#kc#kttk#ck#..",  # 18
        "..#k#rP#kT#k#...",  # 19 L boot strides forward
        "...#.#k#rP#.....",  # 20
        ".....#k##k#.....",  # 21
        ".....##.........",  # 22
        "................",  # 23
    ],
    "down_step_r": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px poised walk bob
        ".....##HH##.....",  # 03
        "....#HLHHLH#....",  # 04
        "...#HLHHHHHH#...",  # 05
        "..#HHhHHLHhHH#..",  # 06
        "..#HHhHsSsSHh#..",  # 07
        "..#HhhSsSsSHh#..",  # 08
        "..#HhSeSSSeSH#..",  # 09
        "..#HhSgSSSgSw#..",  # 10
        "...#h#wSSSw#h#..",  # 11
        "..#hrmP#WW#Pmr..",  # 12
        "..rPPPpvV#PPpr..",  # 13
        "..rPPmPPkPPppr..",  # 14
        "..rppp#kCCk#pr..",  # 15
        "...#kCkVVkCk#...",  # 16
        "..#kCckTTkcCk#..",  # 17
        "..#kc#kttk#ck#..",  # 18
        "...#k#Tk#Pr#k#..",  # 19 R boot strides forward
        ".....#Pr#k#.#...",  # 20
        ".....#k##k#.....",  # 21
        ".........##.....",  # 22
        "................",  # 23
    ],
    "left_idle": [
        "................",  # 00
        "................",  # 01
        ".....##HH##.....",  # 02 sleek profile crown
        "....#HLHHLHH#...",  # 03
        "...#HLHHHHHHH#..",  # 04
        "...#HhHHHhHHH#..",  # 05
        "...#sSSShHHHH#..",  # 06 clean pale forehead (VALEN exact profile line)
        "...#SeSShHHHh#..",  # 07 sharp dark lash cleanly inset!
        "..#sSgSShHhhH#..",  # 08 subtle 1px anime nose (# at x=2) + amber iris!
        "...#wSSSwH#hh#..",  # 09 pale sculpted cheek & chin!
        "....#WWw#h#h#...",  # 10 flowing dark nape wave
        "....#v#rmPPh#...",  # 11 silver crescent clasp at throat + burgundy cloak
        "....#VrmPPPpr...",  # 12
        "....#krmPPmpr...",  # 13 asymmetric velvet shoulder capelet
        "....#C#rppPpr...",  # 14
        "....#cC#rpppr...",  # 15 cinched waist & sleek arm
        "....#kCc#rrr....",  # 16
        "....#kCck#k#....",  # 17
        "....#kCck#ck#...",  # 18 flared obsidian coat tail behind
        "....#kTck#ck#...",  # 19 slate trouser glimpse
        ".....#rPk#k#....",  # 20 plum-cuffed boot
        "......#kk#......",  # 21
        "......###.......",  # 22 anchored at y=22
        "................",  # 23
    ],
    "left_step_l": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px bob
        ".....##HH##.....",  # 03
        "....#HLHHLHH#...",  # 04
        "...#HLHHHHHHH#..",  # 05
        "...#HhHHHhHHH#..",  # 06
        "...#sSSShHHHH#..",  # 07
        "...#SeSShHHHh#..",  # 08
        "..#sSgSShHhhH#..",  # 09
        "...#wSSSwH#hh#..",  # 10
        "....#WWw#h#h#...",  # 11
        "....#v#rmPPh#...",  # 12
        "....#VrmPPPpr...",  # 13
        "....#krmPPmpr...",  # 14
        "....#C#rppPpr...",  # 15
        "...#CcC#rpppr...",  # 16 poised forward swing
        "...#kCck#rr#....",  # 17
        "....#kCck#ck#...",  # 18
        "...#rP#kck#ck#..",  # 19 sleek wide stride + flaring coat tail
        "...#kk#.#rP#k#..",  # 20
        "...#kk#..#kk#...",  # 21
        "...###...###....",  # 22
        "................",  # 23
    ],
    "left_step_r": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px bob
        ".....##HH##.....",  # 03
        "....#HLHHLHH#...",  # 04
        "...#HLHHHHHHH#..",  # 05
        "...#HhHHHhHHH#..",  # 06
        "...#sSSShHHHH#..",  # 07
        "...#SeSShHHHh#..",  # 08
        "..#sSgSShHhhH#..",  # 09
        "...#wSSSwH#hh#..",  # 10
        "....#WWw#h#h#...",  # 11
        "....#v#rmPPh#...",  # 12
        "....#VrmPPPpr...",  # 13
        "....#krmPPmpr...",  # 14
        "....#C#rppPpr...",  # 15
        "....#cC#rpppr...",  # 16
        "....#kCc#rrr#...",  # 17
        "....#kCck#ck#...",  # 18
        "...#kT#kC#rP#...",  # 19
        "...#rP#..#kk#...",  # 20
        "...#kk#..#kk#...",  # 21
        "...###....##....",  # 22
        "................",  # 23
    ],
    "up_idle": [
        "................",  # 00
        "................",  # 01
        ".....##HH##.....",  # 02
        "....#HLHHLH#....",  # 03
        "...#HLHHHHHH#...",  # 04
        "..#HHHHHHHHHH#..",  # 05 luxurious sweeping midnight waves
        "..#HHhHHHHhHH#..",  # 06
        "..#HHhHHHHhHH#..",  # 07
        "..#HhhHHHHhhH#..",  # 08
        "...#hhHHHHhh#...",  # 09
        "...#h#hhhh#h#...",  # 10
        "..rmPP####PPmr..",  # 11 burgundy shoulder capelet from behind
        "..rmPPPPPPPPpr..",  # 12
        "..rPPmPPPPpPpr..",  # 13 velvety capelet folds
        "..rPPPppppPPpr..",  # 14
        "...rrpp##pprr...",  # 15
        "...#kCCkkCCk#...",  # 16 tailored obsidian longcoat
        "..#kCcckkccCk#..",  # 17
        "..#kcc#kk#cck#..",  # 18 split tail vent
        "..#kk##..##kk#..",  # 19
        "...#rP#..#Pr#...",  # 20 plum-cuffed boots
        "....#k#..#k#....",  # 21
        "....##....##....",  # 22
        "................",  # 23
    ],
    "up_step_l": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px bob
        ".....##HH##.....",  # 03
        "....#HLHHLH#....",  # 04
        "...#HLHHHHHH#...",  # 05
        "..#HHHHHHHHHH#..",  # 06
        "..#HHhHHHHhHH#..",  # 07
        "..#HHhHHHHhHH#..",  # 08
        "..#HhhHHHHhhH#..",  # 09
        "...#hhHHHHhh#...",  # 10
        "...#h#hhhh#h#...",  # 11
        "..rmPP####PPmr..",  # 12
        "..rmPPPPPPPPpr..",  # 13
        "..rPPmPPPPpPpr..",  # 14
        "..rPPPppppPPpr..",  # 15
        "...#kCCkkCCk#...",  # 16
        "..#kCcckkccCk#..",  # 17
        "..#kcc#kk#cck#..",  # 18
        "..#k#rP##k#kk#..",  # 19
        "...#.#k##Pr#....",  # 20
        ".....#k##k#.....",  # 21
        ".....##.........",  # 22
        "................",  # 23
    ],
    "up_step_r": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px bob
        ".....##HH##.....",  # 03
        "....#HLHHLH#....",  # 04
        "...#HLHHHHHH#...",  # 05
        "..#HHHHHHHHHH#..",  # 06
        "..#HHhHHHHhHH#..",  # 07
        "..#HHhHHHHhHH#..",  # 08
        "..#HhhHHHHhhH#..",  # 09
        "...#hhHHHHhh#...",  # 10
        "...#h#hhhh#h#...",  # 11
        "..rmPP####PPmr..",  # 12
        "..rmPPPPPPPPpr..",  # 13
        "..rPPmPPPPpPpr..",  # 14
        "..rPPPppppPPpr..",  # 15
        "...#kCCkkCCk#...",  # 16
        "..#kCcckkccCk#..",  # 17
        "..#kcc#kk#cck#..",  # 18
        "..#kk#k##Pr#k#..",  # 19
        "....#rP##k#.#...",  # 20
        ".....#k##k#.....",  # 21
        ".........##.....",  # 22
        "................",  # 23
    ],
}


# =============================================================================
# 2. HOLLOW ADMIN — Broad-shouldered bald bearded powerhouse
# Ref: Trainers/HOLLOW_ADMIN.png
# Palette:
#   # = crisp dark charcoal outline (#14151a)
#   s = tanned skin highlight (#e8b690)
#   S = tanned skin mid (#cf9a76)
#   d = tanned skin shadow (#a26e52)
#   D = warm inner brow/ear contour (#684334)
#   b = rugged beard highlight (#624b38)
#   B = rugged beard dark umber (#3c2d22)
#   e = stern dark eye/brow (#181212)
#   k = weathered khaki trench highlight (#a8927a)
#   K = weathered khaki trench mid (#806e5c)
#   x = khaki trench shadow (#54483d)
#   X = khaki dark fold (#2c2622)
#   v = dark charcoal tank highlight (#4c5258)
#   V = dark charcoal tank mid (#32363b)
#   z = dark charcoal tank shadow (#1e2126)
#   m = steel belt buckle (#7a8288)
# =============================================================================
HOLLOW_ADMIN_SPEC = {
    "palette": {
        "#": "#14151a",
        "s": "#e8b690",
        "S": "#cf9a76",
        "d": "#a26e52",
        "D": "#684334",
        "b": "#624b38",
        "B": "#3c2d22",
        "e": "#181212",
        "k": "#a8927a",
        "K": "#806e5c",
        "x": "#54483d",
        "X": "#2c2622",
        "v": "#4c5258",
        "V": "#32363b",
        "z": "#1e2126",
        "m": "#7a8288",
    },
    "down_idle": [
        "................",  # 00
        "................",  # 01
        ".....######.....",  # 02 crisp Gen-5 dark outer contour on bald scalp!
        "....#sSsSSd#....",  # 03 specular bald sheen
        "...#sSSsSSSd#...",  # 04
        "...#SSSSSSSSd...",  # 05 -> wait right outline must be crisp #!
        "...#SDdSSdDS#...",  # 06 stern furrowed brow!
        "..#DSeSSSSesD#..",  # 07 ears + sharp dark eyes
        "..#DdSSddSSdD#..",  # 08 rugged nose & tanned cheeks
        "...#BbbSSbbB#...",  # 09 thick dark-umber mustache & beard!
        "...#BBbbbbBB#...",  # 10 full rugged bearded jaw!
        "..#X#BBBBBB#X#..",  # 11 massive shoulders + open khaki trench collar
        ".#dS#k#VV#k#Sd#.",  # 12 bare muscular tanned biceps + khaki lapels!
        ".#sS#KkVVkK#Ss#.",  # 13 wide open khaki trenchcoat over dark tank
        ".#Sd#KxVVxK#dS#.",  # 14 muscular forearms!
        ".#dS#K#mm#K#Sd#.",  # 15 heavy steel belt buckle
        ".#zV#KxVVxK#Vz#.",  # 16 dark fingerless combat gloves
        ".#zz#K#VV#K#zz#.",  # 17 open trenchcoat tails flaring past hips
        "..##X#zVVz#X##..",  # 18
        "...#X#z##z#X#...",  # 19 dark tactical trousers & coat hem
        "...#X#V##V#X#...",  # 20
        "....#VV##VV#....",  # 21 heavy combat boots
        "....###..###....",  # 22 planted wide at y=22
        "................",  # 23
    ],
    "down_step_l": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px heavy walk bob
        ".....######.....",  # 03
        "....#sSsSSd#....",  # 04
        "...#sSSsSSSd#...",  # 05
        "...#SSSSSSSd#...",  # 06
        "...#SDdSSdDS#...",  # 07
        "..#DSeSSSSesD#..",  # 08
        "..#DdSSddSSdD#..",  # 09
        "...#BbbSSbbB#...",  # 10
        "...#BBbbbbBB#...",  # 11
        "..#X#BBBBBB#X#..",  # 12
        ".#sS#k#VV#k#Sd#.",  # 13
        ".#Sd#KkVVkK#Ss#.",  # 14
        ".#zV#KxmmxK#dS#.",  # 15
        ".#zz#K#VV#K#Vz#.",  # 16
        "..##XKzVVzK#zz#.",  # 17
        "...#X#zVVz#X##..",  # 18
        "...#X#V##z#X#...",  # 19
        "....#VV##V#.....",  # 20
        "....#VV##V#.....",  # 21
        "....###.........",  # 22
        "................",  # 23
    ],
    "down_step_r": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px bob
        ".....######.....",  # 03
        "....#sSsSSd#....",  # 04
        "...#sSSsSSSd#...",  # 05
        "...#SSSSSSSd#...",  # 06
        "...#SDdSSdDS#...",  # 07
        "..#DSeSSSSesD#..",  # 08
        "..#DdSSddSSdD#..",  # 09
        "...#BbbSSbbB#...",  # 10
        "...#BBbbbbBB#...",  # 11
        "..#X#BBBBBB#X#..",  # 12
        ".#dS#k#VV#k#Ss#.",  # 13
        ".#Ss#KkVVkK#Sd#.",  # 14
        ".#dS#KxmmxK#Vz#.",  # 15
        ".#Vz#K#VV#K#zz#.",  # 16
        ".#zz#KzVVzKX##..",  # 17
        "..##X#zVVz#X#...",  # 18
        "...#X#z##V#X#...",  # 19
        ".....#V##VV#....",  # 20
        ".....#V##VV#....",  # 21
        ".........###....",  # 22
        "................",  # 23
    ],
    "left_idle": [
        "................",  # 00
        "................",  # 01
        ".....######.....",  # 02 crisp Gen-5 skull outline
        "....#sSsSSd#....",  # 03
        "...#sSSSSSSd#...",  # 04
        "...#SDSSSSSd#...",  # 05 furrowed brow
        "...#SeSSSSdD#...",  # 06 sharp profile eye inset cleanly!
        "..#sSSSSSdSd#...",  # 07 clean tanned nose at x=2 + ear!
        "...#BbbSSdd#....",  # 08 thick rugged beard along cheek & chin!
        "...#BBbbbDD#....",  # 09
        "....#BBBB#......",  # 10
        "....#k#kkX#.....",  # 11 open trenchcoat collar
        "...#VkKsSKX#....",  # 12 massive bare tanned arm outside trench!
        "...#VkSsSKx#....",  # 13
        "...#VmSdSKx#....",  # 14 muscular forearm + buckle
        "...#V#zVzKx#....",  # 15 dark fingerless glove
        "...#z#zzzKx#....",  # 16
        "....#z#VKKx#....",  # 17 flowing khaki trenchcoat tail
        "....#zVVKKx#....",  # 18
        "....#zVV#xx#....",  # 19
        ".....#VV#X#.....",  # 20
        ".....#VV#.......",  # 21 heavy boot
        ".....####.......",  # 22
        "................",  # 23
    ],
    "left_step_l": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px bob
        ".....######.....",  # 03
        "....#sSsSSd#....",  # 04
        "...#sSSSSSSd#...",  # 05
        "...#SDSSSSSd#...",  # 06
        "...#SeSSSSdD#...",  # 07
        "..#sSSSSSdSd#...",  # 08
        "...#BbbSSdd#....",  # 09
        "...#BBbbbDD#....",  # 10
        "....#BBBB#......",  # 11
        "....#k#kkX#.....",  # 12
        "...#VkKsSKX#....",  # 13
        "..#sSKkSSKx#....",  # 14
        "..#zVzK#dKx#....",  # 15
        "..#zzzKVKKx#....",  # 16
        "...##zVVKKx#....",  # 17
        "...#zVV#KKx#....",  # 18
        "..#zVV#.#V#x#...",  # 19 heavy wide stride
        "..#VV#...#VV#...",  # 20
        "..#VV#...#VV#...",  # 21
        "..####...####...",  # 22
        "................",  # 23
    ],
    "left_step_r": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px bob
        ".....######.....",  # 03
        "....#sSsSSd#....",  # 04
        "...#sSSSSSSd#...",  # 05
        "...#SDSSSSSd#...",  # 06
        "...#SeSSSSdD#...",  # 07
        "..#sSSSSSdSd#...",  # 08
        "...#BbbSSdd#....",  # 09
        "...#BBbbbDD#....",  # 10
        "....#BBBB#......",  # 11
        "....#k#kkX#.....",  # 12
        "...#VkKKsSX#....",  # 13
        "...#VkKKdSx#....",  # 14
        "...#VmKKzVx#....",  # 15
        "...#z#KKzz#.....",  # 16
        "....#zVVKKx#....",  # 17
        "...#zVV#KKx#....",  # 18
        "..#zVV#.#V#x#...",  # 19
        "..#VV#...#VV#...",  # 20
        "..#VV#...#VV#...",  # 21
        "..###....####...",  # 22
        "................",  # 23
    ],
    "up_idle": [
        "................",  # 00
        "................",  # 01
        ".....######.....",  # 02 crisp dark outline on back of bald head
        "....#sSsSSd#....",  # 03
        "...#sSSSSSSd#...",  # 04
        "...#SSSSSSSd#...",  # 05
        "...#SSSSSdSd#...",  # 06
        "..#DSSSSSSddD#..",  # 07 ears
        "..#DdSSSSdddD#..",  # 08 thick tanned neck
        "...#DddddddD#...",  # 09
        "...#X######X#...",  # 10 upturned khaki trench collar
        "..#XkkKKKKkkX#..",  # 11 broad khaki trench shoulders
        ".#dS#kKKKKk#Sd#.",  # 12 bare muscular arms at sides!
        ".#sS#KKKKKK#Ss#.",  # 13
        ".#Sd#KKxxKK#dS#.",  # 14
        ".#dS#KKxxKK#Sd#.",  # 15
        ".#zV#KKKKKK#Vz#.",  # 16 dark gloves
        ".#zz#KKxxKK#zz#.",  # 17
        "..##X#KxxK#X##..",  # 18 split trench vent
        "...#X#K##K#X#...",  # 19
        "...#X#V##V#X#...",  # 20
        "....#VV##VV#....",  # 21
        "....###..###....",  # 22
        "................",  # 23
    ],
    "up_step_l": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px bob
        ".....######.....",  # 03
        "....#sSsSSd#....",  # 04
        "...#sSSSSSSd#...",  # 05
        "...#SSSSSSSd#...",  # 06
        "...#SSSSSdSd#...",  # 07
        "..#DSSSSSSddD#..",  # 08
        "..#DdSSSSdddD#..",  # 09
        "...#DddddddD#...",  # 10
        "...#X######X#...",  # 11
        "..#XkkKKKKkkX#..",  # 12
        ".#sS#kKKKKk#Sd#.",  # 13
        ".#Sd#KKKKKK#Ss#.",  # 14
        ".#zV#KKxxKK#dS#.",  # 15
        ".#zz#KKxxKK#Vz#.",  # 16
        "..##X#KKKK#Xzz#.",  # 17
        "...#X#KxxK#X##..",  # 18
        "...#X#V##K#X#...",  # 19
        "....#VV##V#.....",  # 20
        "....#VV##V#.....",  # 21
        "....###.........",  # 22
        "................",  # 23
    ],
    "up_step_r": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px bob
        ".....######.....",  # 03
        "....#sSsSSd#....",  # 04
        "...#sSSSSSSd#...",  # 05
        "...#SSSSSSSd#...",  # 06
        "...#SSSSSdSd#...",  # 07
        "..#DSSSSSSddD#..",  # 08
        "..#DdSSSSdddD#..",  # 09
        "...#DddddddD#...",  # 10
        "...#X######X#...",  # 11
        "..#XkkKKKKkkX#..",  # 12
        ".#dS#kKKKKk#Ss#.",  # 13
        ".#Ss#KKKKKK#Sd#.",  # 14
        ".#dS#KKxxKK#Vz#.",  # 15
        ".#Vz#KKxxKK#zz#.",  # 16
        ".#zzX#KKKK#X##..",  # 17
        "..##X#KxxK#X#...",  # 18
        "...#X#K##V#X#...",  # 19
        ".....#V##VV#....",  # 20
        ".....#V##VV#....",  # 21
        ".........###....",  # 22
        "................",  # 23
    ],
}
HOLLOW_ADMIN_SPEC["down_idle"][5] = "...#SSSSSSSd#..."


# =============================================================================
# 3. HOLLOW GRUNT M — Sharp gritty olive-charcoal hooded scout
# Ref: Trainers/HOLLOW_GRUNT_M.png
# =============================================================================
HOLLOW_GRUNT_M_SPEC = {
    "palette": {
        "#": "#131914",
        "o": "#848c6c",
        "O": "#606950",
        "g": "#404838",
        "G": "#252c23",
        "h": "#4e3e34",
        "H": "#2c231e",
        "s": "#e8cab0",
        "S": "#caa48c",
        "w": "#987460",
        "e": "#181314",
        "j": "#4e5352",
        "J": "#363b3b",
        "k": "#202325",
        "r": "#cc4840",
    },
    "down_idle": [
        "................",  # 00
        "................",  # 01
        "......#oo#......",  # 02 pointed olive scout hood
        ".....#oOOo#.....",  # 03
        "....#oOOOOg#....",  # 04
        "...#oOHhhHOg#...",  # 05 wider hood opening with tousled dark bangs!
        "...#O#HssH#g#...",  # 06 bangs casting shadow on forehead
        "...#O#eSSe#g#...",  # 07 sharp wider-set Gen-5 eyes inside hood!
        "...#O#eSSe#g#...",  # 08 2px Gen-5 eyes!
        "...#OgwSSwgG#...",  # 09 clean pale chin
        "....#G#ww#G#....",  # 10
        "...#ooOOOOgg#...",  # 11 layered olive scarf around neck
        "..#oOoOOgOOgG#..",  # 12 scarf tail draping down viewer's left
        "..#oOg#jJj#kG#..",  # 13 fitted dark charcoal tactical jacket
        "..#Og#jJJJk#k#..",  # 14
        "..#g#jJJJJJk#...",  # 15 tattered scarf tip
        "..#k#kJkkJJr#...",  # 16 belt + crimson wrist/ball accent
        "..#k#kJJJJJk#...",  # 17
        "...##kJ##Jk##...",  # 18
        "....#JJ##JJ#....",  # 19 cargo pants
        "....#gO##Og#....",  # 20 olive-cuffed field boots
        "....#kk##kk#....",  # 21
        "....###..###....",  # 22
        "................",  # 23
    ],
    "down_step_l": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px bob
        "......#oo#......",  # 03
        ".....#oOOo#.....",  # 04
        "....#oOOOOg#....",  # 05
        "...#oOHhhHOg#...",  # 06
        "...#O#HssH#g#...",  # 07
        "...#O#eSSe#g#...",  # 08
        "...#O#eSSe#g#...",  # 09
        "...#OgwSSwgG#...",  # 10
        "....#G#ww#G#....",  # 11
        "...#ooOOOOgg#...",  # 12
        "..#oOoOOgOOgG#..",  # 13
        "..#oOg#jJj#kG#..",  # 14
        "..#Og#jJJJk#k#..",  # 15
        "..#g#kJkkJJr#...",  # 16
        "..#k#kJJJJJk#...",  # 17
        "...##kJ##Jk##...",  # 18
        "....#gO##JJ#....",  # 19
        "....#kk##gO#....",  # 20
        "....#kk##kk#....",  # 21
        "....###.........",  # 22
        "................",  # 23
    ],
    "down_step_r": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px bob
        "......#oo#......",  # 03
        ".....#oOOo#.....",  # 04
        "....#oOOOOg#....",  # 05
        "...#oOHhhHOg#...",  # 06
        "...#O#HssH#g#...",  # 07
        "...#O#eSSe#g#...",  # 08
        "...#O#eSSe#g#...",  # 09
        "...#OgwSSwgG#...",  # 10
        "....#G#ww#G#....",  # 11
        "...#ooOOOOgg#...",  # 12
        "..#oOoOOgOOgG#..",  # 13
        "..#oOg#jJj#kG#..",  # 14
        "..#Og#jJJJk#k#..",  # 15
        "..#g#kJkkJJr#...",  # 16 consistent torso width (zero horizontal jitter!)
        "..#k#kJJJJJk#...",  # 17
        "...##kJ##Jk##...",  # 18
        "....#JJ##Og#....",  # 19
        "....#gO##kk#....",  # 20
        "....#kk##kk#....",  # 21
        ".........###....",  # 22
        "................",  # 23
    ],
    "left_idle": [
        "................",  # 00
        "................",  # 01
        "......#ooo#.....",  # 02 pointed hood profile
        ".....#oOOOO#....",  # 03
        "....#oOOOOOg#...",  # 04
        "...#oOHhOOOOg#..",  # 05 shadowed bangs under hood visor
        "...#SsSOOOOOg#..",  # 06 aligned forehead right above nose!
        "...#SeSSOOGgg#..",  # 07 sharp profile eye inset cleanly!
        "..#sSSSwOOggG#..",  # 08 subtle 1px anime nose matching VALEN!
        "...#wSS#Gggg#...",  # 09
        "....#ooOOOOg#...",  # 10 wrapped olive scarf
        "....#oOOOOOg#...",  # 11
        "....#G#jJj#Og#..",  # 12 scarf tail draping back
        "....#j#jJJ#Gg#..",  # 13
        "....#J#jJJ#k#...",  # 14 fitted jacket + arm
        "....#J#kJr#k#...",  # 15 crimson accent
        "....#k#kJk#k#...",  # 16
        ".....#kJJk#.....",  # 17
        ".....#kJJk#.....",  # 18
        ".....#kJJk#.....",  # 19
        ".....#gOOg#.....",  # 20
        "......#kk#......",  # 21
        "......###.......",  # 22
        "................",  # 23
    ],
    "left_step_l": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px bob
        "......#ooo#.....",  # 03
        ".....#oOOOO#....",  # 04
        "....#oOOOOOg#...",  # 05
        "...#oOHhOOOOg#..",  # 06
        "...#SsSOOOOOg#..",  # 07
        "...#SeSSOOGgg#..",  # 08
        "..#sSSSwOOggG#..",  # 09
        "...#wSS#Gggg#...",  # 10
        "....#ooOOOOg#...",  # 11
        "....#oOOOOOg#...",  # 12
        "....#G#jJj#Og#..",  # 13
        "...#jJ#jJJ#Gg#..",  # 14
        "...#kr#jJJk#....",  # 15
        "....#k#kJJk#....",  # 16
        ".....#kJJk#.....",  # 17
        "....#kJ##Jk#....",  # 18
        "...#kJ#..#Jk#...",  # 19
        "...#gO#..#Og#...",  # 20
        "...#kk#..#kk#...",  # 21
        "...###...###....",  # 22
        "................",  # 23
    ],
    "left_step_r": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px bob
        "......#ooo#.....",  # 03
        ".....#oOOOO#....",  # 04
        "....#oOOOOOg#...",  # 05
        "...#oOHhOOOOg#..",  # 06
        "...#SsSOOOOOg#..",  # 07
        "...#SeSSOOGgg#..",  # 08
        "..#sSSSwOOggG#..",  # 09
        "...#wSS#Gggg#...",  # 10
        "....#ooOOOOg#...",  # 11
        "....#oOOOOOg#...",  # 12
        "....#G#jJj#Og#..",  # 13
        "....#j#jJJ#Gg#..",  # 14
        "....#k#kJJr#....",  # 15
        ".....#kJJJk#....",  # 16
        ".....#kJJk#.....",  # 17
        "....#kJ##Jk#....",  # 18
        "...#kJ#..#Jk#...",  # 19
        "...#gO#..#Og#...",  # 20
        "...#kk#..#kk#...",  # 21
        "...###....##....",  # 22
        "................",  # 23
    ],
    "up_idle": [
        "................",  # 00
        "................",  # 01
        "......#oo#......",  # 02
        ".....#oOOo#.....",  # 03
        "....#oOOOOg#....",  # 04
        "...#oOOOOOOg#...",  # 05
        "...#oOOgOOOg#...",  # 06
        "...#OOggOOgg#...",  # 07
        "...#OgGGggGG#...",  # 08
        "....#gGGGGg#....",  # 09
        "...#ooOOOOgg#...",  # 10
        "..#oOoOOOOgOg#..",  # 11
        "..#oOg#jjj#Gg#..",  # 12
        "..#Og#jJJJj#k#..",  # 13
        "..#g#jJJJJJk#...",  # 14
        "..#k#kJJJJJk#...",  # 15
        "..#k#kJkkkJk#...",  # 16
        "..#k#kJJJJJk#...",  # 17
        "...##kJ##Jk##...",  # 18
        "....#JJ##JJ#....",  # 19
        "....#gO##Og#....",  # 20
        "....#kk##kk#....",  # 21
        "....###..###....",  # 22
        "................",  # 23
    ],
    "up_step_l": [
        "................",  # 00
        "................",  # 01
        "................",  # 02
        "......#oo#......",  # 03
        ".....#oOOo#.....",  # 04
        "....#oOOOOg#....",  # 05
        "...#oOOOOOOg#...",  # 06
        "...#oOOgOOOg#...",  # 07
        "...#OOggOOgg#...",  # 08
        "...#OgGGggGG#...",  # 09
        "....#gGGGGg#....",  # 10
        "...#ooOOOOgg#...",  # 11
        "..#oOoOOOOgOg#..",  # 12
        "..#oOg#jjj#Gg#..",  # 13
        "..#Og#jJJJj#k#..",  # 14
        "..#g#kJJJJJk#...",  # 15
        "..#k#kJkkkJk#...",  # 16
        "..#k#kJJJJJk#...",  # 17
        "...##kJ##Jk##...",  # 18
        "....#gO##JJ#....",  # 19
        "....#kk##gO#....",  # 20
        "....#kk##kk#....",  # 21
        "....###.........",  # 22
        "................",  # 23
    ],
    "up_step_r": [
        "................",  # 00
        "................",  # 01
        "................",  # 02
        "......#oo#......",  # 03
        ".....#oOOo#.....",  # 04
        "....#oOOOOg#....",  # 05
        "...#oOOOOOOg#...",  # 06
        "...#oOOgOOOg#...",  # 07
        "...#OOggOOgg#...",  # 08
        "...#OgGGggGG#...",  # 09
        "....#gGGGGg#....",  # 10
        "...#ooOOOOgg#...",  # 11
        "..#oOoOOOOgOg#..",  # 12
        "..#oOg#jjj#Gg#..",  # 13
        "..#Og#jJJJj#k#..",  # 14
        "..#g#kJJJJJk#...",  # 15
        "..#k#kJkkkJk#...",  # 16
        "..#k#kJJJJJk#...",  # 17
        "...##kJ##Jk##...",  # 18
        "....#JJ##Og#....",  # 19
        "....#gO##kk#....",  # 20
        "....#kk##kk#....",  # 21
        ".........###....",  # 22
        "................",  # 23
    ],
}


# =============================================================================
# 4. HOLLOW GRUNT F — Sleek dark-haired operative with dynamic high ponytail
# Ref: Trainers/HOLLOW_GRUNT_F.png (cleanly centered torso + high swept ponytail!)
# =============================================================================
HOLLOW_GRUNT_F_SPEC = {
    "palette": {
        "#": "#131716",
        "L": "#565a5e",
        "H": "#34383b",
        "h": "#1d2022",
        "s": "#f2d2be",
        "S": "#d8b09a",
        "w": "#a88070",
        "W": "#5a3e38",
        "e": "#161216",
        "p": "#707c72",
        "P": "#505c54",
        "g": "#333d38",
        "G": "#1e2622",
        "c": "#383c40",
        "k": "#202327",
        "r": "#dc524a",
    },
    "down_idle": [
        "................",  # 00
        "................",  # 01
        ".........#HH#...",  # 02 dynamic high ponytail sweeping up-right!
        ".....##HH#HLH#..",  # 03 centered head + high ponytail crest
        "....#HLHHH#HHh#.",  # 04
        "...#HHHHHHH#hh#.",  # 05
        "...#HhHHHhHH#...",  # 06 tousled bangs
        "...#hHsSsSHh#...",  # 07 centered bright face!
        "...#hSeSSSeH#...",  # 08 crisp 2px Gen-5 eyes at x=5 & x=10!
        "...#hwSSSSwh#...",  # 09
        "....#WwSSwW#....",  # 10 sleek chin centered at x=7..8!
        "...#ppP##Ppg#...",  # 11 asymmetric slate-green poncho/scarf
        "..#pPPPPPPPgG#..",  # 12
        "..#PPppPgPPgG#..",  # 13 diagonal draped poncho folds
        "..#g#pPP#ck#k#..",  # 14 fitted dark top peeking cleanly on right
        "..#r#gPg#ck#k#..",  # 15 crimson wrist band on left!
        "..#k#gPg#kk#....",  # 16
        "...##gP#cc#.....",  # 17 asymmetric frayed poncho tail over left hip!
        "....#G#c##c#....",  # 18 centered sleek dark fitted leggings!
        "....#cc#.#cc#...",  # 19
        "....#kk#.#kk#...",  # 20 tall sleek boots!
        "....#kk#.#kk#...",  # 21
        "....##....##....",  # 22 cleanly centered at x=4..5 and x=10..11!
        "................",  # 23
    ],
    "down_step_l": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px nimble bob
        ".........#HH#...",  # 03
        ".....##HH#HLH#..",  # 04
        "....#HLHHH#HHh#.",  # 05
        "...#HHHHHHH#hh#.",  # 06
        "...#HhHHHhHH#...",  # 07
        "...#hHsSsSHh#...",  # 08
        "...#hSeSSSeH#...",  # 09
        "...#hwSSSSwh#...",  # 10
        "....#WwSSwW#....",  # 11
        "...#ppP##Ppg#...",  # 12
        "..#pPPPPPPPgG#..",  # 13
        "..#PPppPgPPgG#..",  # 14
        "..#r#pPP#ck#k#..",  # 15
        "..#k#gPg#ck#k#..",  # 16
        "...##gP#cc#.....",  # 17
        "....#cc#.#ck#...",  # 18
        "....#kk#.#cc#...",  # 19
        "....#kk#.#kk#...",  # 20
        "....#kk#..#k#...",  # 21
        "....##..........",  # 22
        "................",  # 23
    ],
    "down_step_r": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px nimble bob
        ".........#HH#...",  # 03
        ".....##HH#HLH#..",  # 04
        "....#HLHHH#HHh#.",  # 05
        "...#HHHHHHH#hh#.",  # 06
        "...#HhHHHhHH#...",  # 07
        "...#hHsSsSHh#...",  # 08
        "...#hSeSSSeH#...",  # 09
        "...#hwSSSSwh#...",  # 10
        "....#WwSSwW#....",  # 11
        "...#ppP##Ppg#...",  # 12
        "..#pPPPPPPPgG#..",  # 13
        "..#PPppPgPPgG#..",  # 14
        "..#g#pPP#cr#k#..",  # 15
        "..#r#gPg#ck#k#..",  # 16
        "...##gP#cc#.....",  # 17
        "....#ck#.#cc#...",  # 18
        "....#cc#.#kk#...",  # 19
        "....#kk#.#kk#...",  # 20
        ".....#k#.#kk#...",  # 21
        "..........##....",  # 22
        "................",  # 23
    ],
    "left_idle": [
        "................",  # 00
        "................",  # 01
        ".........#HH#...",  # 02 high ponytail streaming back!
        "....##HH##HLH#..",  # 03
        "...#HLHHHH#HHh#.",  # 04
        "...#HHHHHH#HHh#.",  # 05
        "...#SsSHHh##hh#.",  # 06 aligned forehead right above nose
        "...#SeSSHh#.#h#.",  # 07 crisp profile eye inset cleanly!
        "..#sSSSwHh#.....",  # 08 subtle 1px anime nose matching VALEN!
        "...#wSSw#h#.....",  # 09
        "....#WW#........",  # 10
        "....#ppPPg#.....",  # 11 draped slate-green poncho
        "...#pPPPPgG#....",  # 12
        "...#PPppPgG#....",  # 13
        "...#g#PPggG#....",  # 14
        "...#c#rPgG#.....",  # 15 crimson wrist accent
        "...#k#kPgG#.....",  # 16
        "....#k#gGG#.....",  # 17 frayed poncho hem trailing behind
        "....#kc#c#......",  # 18 sleek fitted leggings
        "....#kc#k#......",  # 19
        ".....#kk#.......",  # 20 tall boots
        ".....#kk#.......",  # 21
        ".....###........",  # 22
        "................",  # 23
    ],
    "left_step_l": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px bob
        ".........#HH#...",  # 03
        "....##HH##HLH#..",  # 04
        "...#HLHHHH#HHh#.",  # 05
        "...#HHHHHH#HHh#.",  # 06
        "...#SsSHHh##hh#.",  # 07
        "...#SeSSHh#.#h#.",  # 08
        "..#sSSSwHh#.....",  # 09
        "...#wSSw#h#.....",  # 10
        "....#WW#........",  # 11
        "....#ppPPg#.....",  # 12
        "...#pPPPPgG#....",  # 13
        "...#PPppPgG#....",  # 14
        "..#rc#PPggG#....",  # 15 arm swings forward with crimson cuff
        "..#kk#gPgG#.....",  # 16
        "....#kc#gGG#....",  # 17
        "...#kc#.#c#.....",  # 18 nimble stride
        "...#kk#..#k#....",  # 19
        "..#kk#...#kk#...",  # 20
        "..#kk#...#kk#...",  # 21
        "..###....###....",  # 22
        "................",  # 23
    ],
    "left_step_r": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px bob
        "..........#HH#..",  # 03 ponytail bounce!
        "....##HH##HLH#..",  # 04
        "...#HLHHHH#HHh#.",  # 05
        "...#HHHHHH#HHh#.",  # 06
        "...#SsSHHh##hh#.",  # 07
        "...#SeSSHh#.....",  # 08
        "..#sSSSwHh#.....",  # 09
        "...#wSSw#h#.....",  # 10
        "....#WW#........",  # 11
        "....#ppPPg#.....",  # 12
        "...#pPPPPgG#....",  # 13
        "...#PPppPgG#....",  # 14
        "...#c#PPgr#.....",  # 15 arm swings back
        "....#kc#gPk#....",  # 16
        "....#kc#gGG#....",  # 17
        "...#kc#.#c#.....",  # 18
        "...#kk#..#k#....",  # 19
        "..#kk#...#kk#...",  # 20
        "..#kk#...#kk#...",  # 21
        "..###.....##....",  # 22
        "................",  # 23
    ],
    "up_idle": [
        "................",  # 00
        "................",  # 01
        "......#HH#......",  # 02 high ponytail tied at crown
        "....##HLLH##....",  # 03
        "...#HLHHHHHH#...",  # 04
        "...#HHhHHhHH#...",  # 05
        "...#HH#LL#HH#...",  # 06 cascading ponytail down center back
        "...#hh#HH#hh#...",  # 07
        "....#h#HH#h#....",  # 08
        ".....##hh##.....",  # 09
        ".....#p##p#.....",  # 10
        "...#ppPPPPpg#...",  # 11 slate-green poncho back
        "..#pPPPPPPPgG#..",  # 12
        "..#PPpPPPPPgg#..",  # 13
        "..#g#gPPPPg#k#..",  # 14
        "..#r#gPPPgg#k#..",  # 15 crimson cuff on left
        "..#k#gPPgG#k#...",  # 16
        "...##gPg#cc#....",  # 17 frayed diagonal hem
        "....#cc#.#cc#...",  # 18 centered leggings
        "....#cc#.#cc#...",  # 19
        "....#kk#.#kk#...",  # 20 tall boots
        "....#kk#.#kk#...",  # 21
        "....##....##....",  # 22
        "................",  # 23
    ],
    "up_step_l": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px bob
        "......#HH#......",  # 03
        "....##HLLH##....",  # 04
        "...#HLHHHHHH#...",  # 05
        "...#HHhHHhHH#...",  # 06
        "...#HH#LL#HH#...",  # 07
        "...#hh#HH#hh#...",  # 08
        "....#h#HH#h#....",  # 09
        ".....##hh##.....",  # 10
        ".....#p##p#.....",  # 11
        "...#ppPPPPpg#...",  # 12
        "..#pPPPPPPPgG#..",  # 13
        "..#PPpPPPPPgg#..",  # 14
        "..#r#gPPPPg#k#..",  # 15
        "..#k#gPPPgg#k#..",  # 16
        "...##gPg#cc#....",  # 17
        "....#kk#.#cc#...",  # 18
        "....#kk#.#cc#...",  # 19
        "....#kk#.#kk#...",  # 20
        "....#kk#..#k#...",  # 21
        "....##..........",  # 22
        "................",  # 23
    ],
    "up_step_r": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px bob
        "......#HH#......",  # 03
        "....##HLLH##....",  # 04
        "...#HLHHHHHH#...",  # 05
        "...#HHhHHhHH#...",  # 06
        "...#HH#LL#HH#...",  # 07
        "...#hh#HH#hh#...",  # 08
        "....#h#HH#h#....",  # 09
        ".....##hh##.....",  # 10
        ".....#p##p#.....",  # 11
        "...#ppPPPPpg#...",  # 12
        "..#pPPPPPPPgG#..",  # 13
        "..#PPpPPPPPgg#..",  # 14
        "..#g#gPPPPg#k#..",  # 15
        "..#r#gPPPgg#k#..",  # 16
        "...##gPg#cc#....",  # 17
        "....#cc#.#kk#...",  # 18
        "....#cc#.#kk#...",  # 19
        "....#kk#.#kk#...",  # 20
        ".....#k#.#kk#...",  # 21
        "..........##....",  # 22
        "................",  # 23
    ],
}


# =============================================================================
# 5. MERIDIAN DIRECTORATE — Crisp authoritarian officer in peaked cap + cyan visor
# Ref: Trainers/MERIDIAN_DIRECTORATE.png
# =============================================================================
MERIDIAN_DIRECTORATE_SPEC = {
    "palette": {
        "#": "#11141d",
        "u": "#606a7d",
        "U": "#3f4759",
        "d": "#272d3b",
        "D": "#161a24",
        "v": "#d4deec",
        "c": "#a6fcf8",
        "C": "#52cac8",
        "q": "#2a7c88",
        "s": "#e4d4c8",
        "S": "#c6b2a4",
        "w": "#907a6e",
        "r": "#d84c42",
        "R": "#8e2824",
    },
    "down_idle": [
        "................",  # 00
        "................",  # 01
        "...##uuUUuu##...",  # 02 flared authoritarian peaked officer cap!
        "..#uUuvvvvUUd#..",  # 03 glinting silver cap insignia!
        "...#UUUUUUUd#...",  # 04 tapered cap band
        "...#DDDDDDDD#...",  # 05 crisp dark visor brim
        "...#qccCCCcq#...",  # 06 glowing cyan tactical visor!
        "...#qCCqqCCq#...",  # 07 sleek sculpted nose-bridge notch in visor!
        "...#d#sSSs#d#...",  # 08 stern pale jaw
        "....#dwSSwd#....",  # 09
        ".....#wSSw#.....",  # 10 crisp collar
        "..#qC#d##d#Cq#..",  # 11 structured cyan/silver officer epaulettes
        "..#uU#UvvU#Uu#..",  # 12 tall buttoned dark-slate trenchcoat
        "..#UU#UUUU#Ud#..",  # 13
        "..#Ud#UvvU#dd#..",  # 14 double-breasted buttons
        "..#Ud#rRRr#dd#..",  # 15 sharp crimson belt trim!
        "..#dD#UUUU#Dd#..",  # 16 gloved hands + flared coat
        "..#DD#UUdU#DD#..",  # 17
        "...##uUd#dUd##..",  # 18 centered symmetrical long coat skirt + slit!
        "...#uUU#.#UUd#..",  # 19
        "...#dUd#.#dUd#..",  # 20
        "....#DD#.#DD#...",  # 21 tall polished military boots
        "....###...###...",  # 22
        "................",  # 23
    ],
    "down_step_l": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px disciplined march bob
        "...##uuUUuu##...",  # 03
        "..#uUuvvvvUUd#..",  # 04
        "...#UUUUUUUd#...",  # 05
        "...#DDDDDDDD#...",  # 06
        "...#qccCCCcq#...",  # 07
        "...#qCCqqCCq#...",  # 08
        "...#d#sSSs#d#...",  # 09
        "....#dwSSwd#....",  # 10
        ".....#wSSw#.....",  # 11
        "..#qC#d##d#Cq#..",  # 12
        "..#uU#UvvU#Uu#..",  # 13
        "..#UU#UUUU#Ud#..",  # 14
        "..#dD#rRRr#dd#..",  # 15
        "..#DD#UUUU#Dd#..",  # 16
        "...##uUUdU#DD#..",  # 17
        "...#uUU#.#dU##..",  # 18
        "...#dUd#.#UUd#..",  # 19
        "....#DD#.#dUd#..",  # 20
        "....#DD#..#DD#..",  # 21
        "....###.........",  # 22
        "................",  # 23
    ],
    "down_step_r": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px bob
        "...##uuUUuu##...",  # 03
        "..#uUuvvvvUUd#..",  # 04
        "...#UUUUUUUd#...",  # 05
        "...#DDDDDDDD#...",  # 06
        "...#qccCCCcq#...",  # 07
        "...#qCCqqCCq#...",  # 08
        "...#d#sSSs#d#...",  # 09
        "....#dwSSwd#....",  # 10
        ".....#wSSw#.....",  # 11
        "..#qC#d##d#Cq#..",  # 12
        "..#uU#UvvU#Uu#..",  # 13
        "..#UU#UUUU#Ud#..",  # 14
        "..#Ud#rRRr#Dd#..",  # 15
        "..#dD#UUUU#DD#..",  # 16
        "..#DD#UdUUu##...",  # 17
        "..##Ud#.#UUd#...",  # 18
        "...#uUU#.#dUd#..",  # 19
        "...#dUd#.#DD#...",  # 20
        "..#DD#...#DD#...",  # 21
        ".........###....",  # 22
        "................",  # 23
    ],
    "left_idle": [
        "................",  # 00
        "................",  # 01
        "...##uuUUU##....",  # 02 flared peaked military cap profile!
        "...#vUUUUUUd#...",  # 03 silver badge at front
        "...#UUUUUUdd#...",  # 04
        "..#DDDDDDDD#....",  # 05 crisp projecting visor brim at x=2!
        "...#ccCCqdd#....",  # 06 wraparound glowing cyan visor
        "...#CCq#ddd#....",  # 07
        "...#sSw#dd#.....",  # 08 stern jaw + trimmed nape
        "....#ww#d#......",  # 09
        ".....###........",  # 10 crisp dark chin contour
        "....#u#CqU#.....",  # 11 cyan epaulette
        "....#v#UUUd#....",  # 12 tall buttoned coat profile
        "....#U#UUUd#....",  # 13
        "....#v#UUdd#....",  # 14
        "....#r#RddD#....",  # 15 crimson belt + glove
        "....#U#dDDD#....",  # 16
        "....#uUUUdd#....",  # 17 flared military trenchcoat tail behind
        "....#uUUUddd#...",  # 18
        "....#dUUdddd#...",  # 19
        ".....#DDDD#.....",  # 20 tall boots
        ".....#DDDD#.....",  # 21
        ".....####.......",  # 22
        "................",  # 23
    ],
    "left_step_l": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px march bob
        "...##uuUUU##....",  # 03
        "...#vUUUUUUd#...",  # 04
        "...#UUUUUUdd#...",  # 05
        "..#DDDDDDDD#....",  # 06
        "...#ccCCqdd#....",  # 07
        "...#CCq#ddd#....",  # 08
        "...#sSw#dd#.....",  # 09
        "....#ww#d#......",  # 10
        ".....###........",  # 11
        "....#u#CqU#.....",  # 12
        "....#v#UUUd#....",  # 13
        "...#uU#UUUd#....",  # 14
        "...#DD#rRdd#....",  # 15
        "....#uUUUdd#....",  # 16
        "....#uUUUddd#...",  # 17
        "...#uUU#UUdd#...",  # 18
        "...#dUd#dUd#....",  # 19
        "..#DDD#.#DD#....",  # 20
        "..#DDD#..#DD#...",  # 21
        "..####...###....",  # 22
        "................",  # 23
    ],
    "left_step_r": [
        "................",  # 00
        "................",  # 01
        "................",  # 02 1px march bob
        "...##uuUUU##....",  # 03
        "...#vUUUUUUd#...",  # 04
        "...#UUUUUUdd#...",  # 05
        "..#DDDDDDDD#....",  # 06
        "...#ccCCqdd#....",  # 07
        "...#CCq#ddd#....",  # 08
        "...#sSw#dd#.....",  # 09
        "....#ww#d#......",  # 10
        ".....###........",  # 11
        "....#u#CqU#.....",  # 12
        "....#v#UUUd#....",  # 13
        "....#U#UUUd#....",  # 14
        "....#r#RddD#....",  # 15
        "....#uUUdDD#....",  # 16
        "....#uUUUddd#...",  # 17
        "...#uUU#UUdd#...",  # 18
        "...#dUd#dUd#....",  # 19
        "..#DDD#.#DD#....",  # 20
        "..#DDD#..#DD#...",  # 21
        "..###....####...",  # 22
        "................",  # 23
    ],
    "up_idle": [
        "................",  # 00
        "................",  # 01
        "...##uuUUuu##...",  # 02 flared officer cap back
        "..#uUUUUUUUUd#..",  # 03
        "...#UUUUUUdd#...",  # 04
        "...#dddddddd#...",  # 05
        "...#dDDDDDDd#...",  # 06
        "...#dddddddd#...",  # 07
        "....#dDDDDd#....",  # 08
        ".....#dddd#.....",  # 09
        "....#u####u#....",  # 10 crisp collar
        "..#qC#UUUU#Cq#..",  # 11 cyan epaulettes
        "..#uU#uUUu#Uu#..",  # 12 structured trenchcoat back
        "..#UU#UUUU#Ud#..",  # 13
        "..#Ud#UUUU#dd#..",  # 14
        "..#Ud#rRRr#dd#..",  # 15 crimson belt
        "..#dD#UUUU#Dd#..",  # 16
        "..#DD#UUdU#DD#..",  # 17
        "...##uUd#dUd##..",  # 18 centered military coat vent
        "...#uUU#.#UUd#..",  # 19
        "...#dUd#.#dUd#..",  # 20
        "....#DD#.#DD#...",  # 21
        "....###...###...",  # 22
        "................",  # 23
    ],
    "up_step_l": [
        "................",  # 00
        "................",  # 01
        "................",  # 02
        "...##uuUUuu##...",  # 03
        "..#uUUUUUUUUd#..",  # 04
        "...#UUUUUUdd#...",  # 05
        "...#dddddddd#...",  # 06
        "...#dDDDDDDd#...",  # 07
        "...#dddddddd#...",  # 08
        "....#dDDDDd#....",  # 09
        ".....#dddd#.....",  # 10
        "....#u####u#....",  # 11
        "..#qC#UUUU#Cq#..",  # 12
        "..#uU#uUUu#Uu#..",  # 13
        "..#UU#UUUU#Ud#..",  # 14
        "..#dD#rRRr#dd#..",  # 15
        "..#DD#UUUU#Dd#..",  # 16
        "...##uUUdU#DD#..",  # 17
        "...#uUU#.#dU##..",  # 18
        "...#dUd#.#UUd#..",  # 19
        "....#DD#.#dUd#..",  # 20
        "....#DD#..#DD#..",  # 21
        "....###.........",  # 22
        "................",  # 23
    ],
    "up_step_r": [
        "................",  # 00
        "................",  # 01
        "................",  # 02
        "...##uuUUuu##...",  # 03
        "..#uUUUUUUUUd#..",  # 04
        "...#UUUUUUdd#...",  # 05
        "...#dddddddd#...",  # 06
        "...#dDDDDDDd#...",  # 07
        "...#dddddddd#...",  # 08
        "....#dDDDDd#....",  # 09
        ".....#dddd#.....",  # 10
        "....#u####u#....",  # 11
        "..#qC#UUUU#Cq#..",  # 12
        "..#uU#uUUu#Uu#..",  # 13
        "..#UU#UUUU#Ud#..",  # 14
        "..#Ud#rRRr#Dd#..",  # 15
        "..#dD#UUUU#DD#..",  # 16
        "..#DD#UdUUu##...",  # 17
        "..##Ud#.#UUd#...",  # 18
        "...#uUU#.#dUd#..",  # 19
        "...#dUd#.#DD#...",  # 20
        "..#DD#...#DD#...",  # 21
        ".........###....",  # 22
        "................",  # 23
    ],
}

TARGETS = [
    ("NYX.png", NYX_SPEC),
    ("trainer_LEADER_NYX.png", NYX_SPEC),
    ("trainer_HOLLOW_ADMIN.png", HOLLOW_ADMIN_SPEC),
    ("trainer_HOLLOW_GRUNT_M.png", HOLLOW_GRUNT_M_SPEC),
    ("trainer_HOLLOW_GRUNT_F.png", HOLLOW_GRUNT_F_SPEC),
    ("trainer_MERIDIAN_DIRECTORATE.png", MERIDIAN_DIRECTORATE_SPEC),
]


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build_proof_sheet(generated: dict[str, Image.Image]) -> None:
    """Create <= 1360px wide BEFORE vs AFTER + Valen/Kestrel comparison sheet."""
    valen = Image.open("/home/antigravity/pf_engine_run/game/Graphics/Characters/VALEN.png").convert("RGBA")
    kestrel = Image.open("/home/antigravity/pf_engine_run/game/Graphics/Characters/KESTREL.png").convert("RGBA")

    lineup_items = [
        ("VALEN (ref)", valen),
        ("KESTREL (ref)", kestrel),
        ("NYX (NEW)", generated["NYX.png"]),
        ("HOLLOW ADMIN", generated["trainer_HOLLOW_ADMIN.png"]),
        ("HOLLOW GRUNT M", generated["trainer_HOLLOW_GRUNT_M.png"]),
        ("HOLLOW GRUNT F", generated["trainer_HOLLOW_GRUNT_F.png"]),
        ("MERIDIAN DIR.", generated["trainer_MERIDIAN_DIRECTORATE.png"]),
    ]

    bg = (30, 34, 46, 255)
    card_bg = (42, 48, 64, 255)
    pad = 14
    col_w = 148
    cell_z = 4
    lineup_h = 36 + 24 + (48 * cell_z + 10) * 3
    ba_row_h = 48 * cell_z + 28
    ba_h = 36 + 5 * ba_row_h
    W = max(pad * 2 + col_w * len(lineup_items), pad * 2 + 5 * 264)
    sheets_h = 36 + 384 + 34
    H = pad + lineup_h + pad + ba_h + pad + sheets_h + pad

    canvas = Image.new("RGBA", (W, H), bg)
    draw = ImageDraw.Draw(canvas)

    y = pad
    draw.text((pad, y), "SECTION 1: SCALE & STYLE LINEUP vs. VALEN & KESTREL (4x zoom of 32x48 cell = 8x native)", fill=(235, 240, 255))
    y += 26
    pose_rows = [
        ("DOWN IDLE", 0, 0),
        ("LEFT IDLE", 1, 0),
        ("LEFT STEP", 1, 1),
    ]
    start_x = (W - len(lineup_items) * col_w) // 2
    for idx, (label, sheet) in enumerate(lineup_items):
        cx = start_x + idx * col_w
        draw.rectangle([cx + 4, y, cx + col_w - 4, y + 20 + len(pose_rows) * (192 + 10)], fill=card_bg, outline=(70, 78, 102))
        col_lbl = (255, 220, 120) if "ref" in label else (150, 235, 255)
        draw.text((cx + 12, y + 4), label, fill=col_lbl)
        for p_idx, (_, pr, pc) in enumerate(pose_rows):
            crop = sheet.crop((pc * 32, pr * 48, (pc + 1) * 32, (pr + 1) * 48))
            big = crop.resize((128, 192), Image.Resampling.NEAREST)
            py = y + 22 + p_idx * (192 + 8)
            draw.line([cx + 10, py + 183, cx + col_w - 10, py + 183], fill=(82, 92, 118))
            canvas.alpha_composite(big, (cx + (col_w - 128) // 2, py))

    y = pad + lineup_h + pad
    draw.text((pad, y), "SECTION 2: BEFORE (left 4 poses) vs. AFTER v2 (right 4 poses) -- 4x ZOOM", fill=(235, 240, 255))
    y += 26
    five = [
        ("NYX (NYX.png & trainer_LEADER_NYX.png)", "NYX.png"),
        ("HOLLOW ADMIN", "trainer_HOLLOW_ADMIN.png"),
        ("HOLLOW GRUNT M", "trainer_HOLLOW_GRUNT_M.png"),
        ("HOLLOW GRUNT F", "trainer_HOLLOW_GRUNT_F.png"),
        ("MERIDIAN DIRECTORATE", "trainer_MERIDIAN_DIRECTORATE.png"),
    ]
    poses4 = [(0, 0), (1, 0), (1, 1), (3, 0)]
    for r_i, (title, fname) in enumerate(five):
        ry = y + r_i * ba_row_h
        draw.rectangle([pad, ry, W - pad, ry + ba_row_h - 8], fill=card_bg, outline=(70, 78, 102))
        draw.text((pad + 10, ry + 5), f"{title}   |   BEFORE (left)  --->  AFTER v2 (right)", fill=(240, 244, 255))
        before_im = Image.open(BEFORE_DIR / fname).convert("RGBA")
        after_im = generated[fname]
        for p_i, (pr, pc) in enumerate(poses4):
            bc = before_im.crop((pc * 32, pr * 48, (pc + 1) * 32, (pr + 1) * 48)).resize((128, 192), Image.Resampling.NEAREST)
            ac = after_im.crop((pc * 32, pr * 48, (pc + 1) * 32, (pr + 1) * 48)).resize((128, 192), Image.Resampling.NEAREST)
            bx = pad + 18 + p_i * 144
            ax = W // 2 + 24 + p_i * 144
            draw.line([bx, ry + 22 + 183, bx + 128, ry + 22 + 183], fill=(90, 62, 68))
            draw.line([ax, ry + 22 + 183, ax + 128, ry + 22 + 183], fill=(64, 104, 88))
            canvas.alpha_composite(bc, (bx, ry + 22))
            canvas.alpha_composite(ac, (ax, ry + 22))
        draw.line([W // 2, ry + 22, W // 2, ry + ba_row_h - 14], fill=(120, 130, 160), width=2)

    y = pad + lineup_h + pad + ba_h + pad
    draw.text((pad, y), "SECTION 3: FULL 4x4 CHARSETS (2x zoom = 256x384) -- ALL 16 FRAMES", fill=(235, 240, 255))
    y += 26
    sx0 = (W - 5 * 264) // 2
    for idx, (_, fname) in enumerate(five):
        sx = sx0 + idx * 264
        draw.rectangle([sx + 2, y, sx + 260, y + 384 + 26], fill=card_bg, outline=(70, 78, 102))
        draw.text((sx + 8, y + 4), fname.replace("trainer_", "").replace(".png", ""), fill=(160, 235, 255))
        big_sheet = generated[fname].resize((256, 384), Image.Resampling.NEAREST)
        canvas.alpha_composite(big_sheet, (sx + 4, y + 22))

    canvas.save(PROOF_PATH, "PNG")
    print(f"Saved proof sheet: {PROOF_PATH} ({canvas.size})")


def main() -> None:
    generated: dict[str, Image.Image] = {}
    tmp_bytes: dict[str, bytes] = {}

    for fname, spec in TARGETS:
        im = build_charset(spec)
        stats = verify_charset(im, fname)
        generated[fname] = im
        print(
            f"[OK] {fname:32s} colors={stats['colors']:2d} semi={stats['semi']} "
            f"orphans={stats['orphans']} foot_y=[{stats['foot_min']}..{stats['foot_max']}] "
            f"sym_diff={stats['sym_diff']:.2f}%"
        )

    for fname, im in generated.items():
        buf_path = Path("/tmp") / f"_stage_{fname}"
        im.save(buf_path, "PNG", optimize=True)
        raw = buf_path.read_bytes()
        assert raw[:8] == b"\x89PNG\r\n\x1a\n", f"{fname}: invalid PNG header"
        buf_path.unlink()
        tmp_bytes[fname] = raw

        hashes = []
        for d in SYNC_DIRS:
            d.mkdir(parents=True, exist_ok=True)
            out_p = d / fname
            if out_p.exists() or out_p.is_symlink():
                out_p.unlink()
            out_p.write_bytes(raw)
            st = out_p.stat()
            assert st.st_nlink == 1, f"{out_p}: nlink={st.st_nlink} != 1"
            hashes.append(sha256_file(out_p))
        assert len(set(hashes)) == 1, f"{fname}: SHA mismatch across sync dirs!"
        print(f"  synced x3 -> {fname:32s} sha256={hashes[0]} ({len(raw)} B)")

    assert tmp_bytes["NYX.png"] == tmp_bytes["trainer_LEADER_NYX.png"], "NYX.png != trainer_LEADER_NYX.png!"
    print("[OK] NYX.png == trainer_LEADER_NYX.png byte-for-byte identical!")

    build_proof_sheet(generated)


if __name__ == "__main__":
    main()
