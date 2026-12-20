#!/usr/bin/env python3
"""Generate 13 Gen 5 B2W2 native 16x16 (exact2x -> 32x32, 128x128 4x4 sheets)
overworld object sprites for Prismfall Puzzle Boxes & Optional Area Way-Ins.

Strict Pixel-Art Contract:
- 128x128 RGBA PNG (4 cols x 4 rows of 32x32 cells).
- Painted natively at 16x16 per cell, upscaled exact2x nearest-neighbor.
- Hard alpha ONLY (semi == 0, every pixel alpha is 0 or 255).
- Crisp 1px hue-shifted dark Gen 5 B2W2 outlines, 4-tone shading,
  subtle dark ground shadow at y=13..15 native, centered in x=1..14, y=1..14.
- Triple-synced as independent files (nlink == 1, identical SHA-256).
"""
import hashlib
import os
import shutil
from PIL import Image, ImageDraw

SYNC_DIRS = [
    "/home/antigravity/pf_wt/graphics/Characters",
    "/home/antigravity/pf_wt/art/out/Graphics/Characters",
    "/home/antigravity/pf_engine_run/game/Graphics/Characters",
]

QA_JPEG = (
    "/home/antigravity/.gemini/jetski/brain/v1/default/"
    "jetski_remote_agents_3p_devbox/610a4d39-090f-4324-a27b-41f8629c884a/"
    "scratch/qa_content_objects.jpg"
)


def parse_hex(h):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255)


def pal(mapping):
    out = {".": (0, 0, 0, 0), " ": (0, 0, 0, 0)}
    for k, v in mapping.items():
        out[k] = parse_hex(v) if isinstance(v, str) else v
    return out


def render_grid(rows, palette):
    assert len(rows) == 16, f"Expected 16 rows, got {len(rows)}"
    im = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    px = im.load()
    for y, row in enumerate(rows):
        assert len(row) == 16, f"Row {y} len {len(row)} != 16: {row!r}"
        for x, ch in enumerate(row):
            c = palette[ch]
            if c[3] != 0:
                px[x, y] = c
    return im


def flip_grid_x(rows):
    return [r[::-1] for r in rows]


def apply_overrides(im, overrides, palette):
    out = im.copy()
    px = out.load()
    for (x, y), ch in overrides.items():
        c = palette[ch] if isinstance(ch, str) else ch
        px[x, y] = c
    return out


def build_sheet(cells_4x4):
    """cells_4x4: list of 4 rows, each a list of 4 16x16 RGBA Images."""
    sheet = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    for r in range(4):
        for c in range(4):
            cell32 = cells_4x4[r][c].resize((32, 32), Image.Resampling.NEAREST)
            sheet.paste(cell32, (c * 32, r * 32))
    return sheet


# ==============================================================================
# A. FIVE PUZZLE-BOX DEVICE SPRITES
# ==============================================================================

def make_pf_box_lever():
    """Mechanical brass-and-iron puzzle lever on a riveted stone base.
    Row 0 (down): lever UP/resting (angled up-left, dim slate-teal gem)
    Row 1 (left): mid-throw frame 1 (near-vertical left, half-lit teal)
    Row 2 (right): mid-throw frame 2 (near-vertical right, warming amber)
    Row 3 (up): lever PULLED DOWN (angled low down-right, bright amber/cyan gem)
    """
    P = pal({
        "K": "#1a1c24",  # dark cool outline
        "W": "#1e222c",  # ground shadow (hard alpha)
        # Stone plinth (4 tones)
        "s": "#b2bac8",  # stone highlight
        "S": "#7e8898",  # stone mid
        "d": "#505868",  # stone dark
        "D": "#303644",  # stone recess
        # Brass knob & rivets (4 tones)
        "g": "#fff4b0",  # brass glint
        "b": "#f2c44c",  # brass highlight
        "B": "#c48824",  # brass mid
        "m": "#7c4c14",  # brass dark
        # Iron shaft (3 tones)
        "i": "#cad4e0",  # iron bright
        "I": "#808c9e",  # iron mid
        "j": "#444c5c",  # iron dark
        # Indicator gem states
        "e": "#384c58",  # dim gem mid
        "E": "#202c36",  # dim gem dark
        "c": "#4eb8c8",  # half-lit teal
        "a": "#f0a434",  # warming amber
        "L": "#fffcc0",  # lit gem bright core
        "C": "#48f4ee",  # lit cyan glow
        "A": "#ffb428",  # lit amber bezel
    })

    # Row 0: UP / resting (angled high up-left, dim gem)
    r0 = [
        "................",
        "..KKK...........",
        ".KgbBK..........",
        ".KBBmKK.........",
        "..KKiIK.........",
        "....KiIK........",
        ".....KiIK.......",
        "......KiIK......",
        "...KKKKiIKKKK...",
        "..KssSsDDsSssK..",
        ".KsBKSDDDSKBsSK.",
        ".KSdSKKeEKKSddK.",
        ".KddKKeEEKKdddK.",
        ".KDDDDKKKKDDDDK.",
        "..WWWWWWWWWWWW..",
        "....WWWWWWWW....",
    ]

    # Row 1: mid-throw frame 1 (nearly upright, slightly left, half-lit teal)
    r1 = [
        ".....KKK........",
        "....KgbBK.......",
        "....KBBmK.......",
        ".....KiK........",
        ".....KiIK.......",
        "......KiK.......",
        "......KiIK......",
        "......KiIK......",
        "...KKKKiIKKKK...",
        "..KssSsDDsSssK..",
        ".KsBKSDDDSKBsSK.",
        ".KSdSKKcCKKSddK.",
        ".KddKKcEcKKdddK.",
        ".KDDDDKKKKDDDDK.",
        "..WWWWWWWWWWWW..",
        "....WWWWWWWW....",
    ]

    # Row 2: mid-throw frame 2 (nearly upright, slightly right, warming amber)
    r2 = [
        "........KKK.....",
        ".......KgbBK....",
        ".......KBBmK....",
        "........KiK.....",
        ".......KiIK.....",
        ".......KiK......",
        "......KiIK......",
        "......KiIK......",
        "...KKKKiIKKKK...",
        "..KssSsDDsSssK..",
        ".KsBKSDDDSKBsSK.",
        ".KSdSKKaAKKSddK.",
        ".KddKKaAaKKdddK.",
        ".KDDDDKKKKDDDDK.",
        "..WWWWWWWWWWWW..",
        "....WWWWWWWW....",
    ]

    # Row 3: PULLED DOWN (angled low down-right, bright glowing amber/cyan gem)
    r3 = [
        "................",
        "................",
        "................",
        "...........KKK..",
        "..........KgbBK.",
        "........KKKBBmK.",
        ".......KiIjgKK..",
        "......KiIK......",
        "...KKKKiIKKKK...",
        "..KssSsDDsSssK..",
        ".KsBKSDDDSKBsSK.",
        ".KSdSKCLCKKSddK.",
        ".KddKKALAKKdddK.",
        ".KDDDDKKKKDDDDK.",
        "..WWWWWWWWWWWW..",
        "....WWWWWWWW....",
    ]

    base_rows = [render_grid(g, P) for g in (r0, r1, r2, r3)]
    knob_pos = [(2, 2), (5, 1), (8, 1), (11, 4)]
    rivet_l = (3, 10)
    rivet_r = (11, 10)
    cells = []
    for r in range(4):
        row_cells = []
        kx, ky = knob_pos[r]
        for c in range(4):
            ov = {}
            if c == 1:
                ov[(kx + 1, ky)] = "g"
            elif c == 2:
                if r == 3:
                    ov[(7, 11)] = "g"
                    ov[(8, 11)] = "L"
                elif r == 0:
                    ov[(7, 11)] = "c"
                else:
                    ov[(7, 11)] = "L"
            elif c == 3:
                ov[rivet_l] = "g"
                ov[rivet_r] = "g"
            row_cells.append(apply_overrides(base_rows[r], ov, P))
        cells.append(row_cells)
    return build_sheet(cells)


def make_pf_box_dial():
    """Carved dark-slate & brass rune-dial plinth.
    Rows 0/1/2/3: crisp bright brass pointer rotated South/West/East/North with
    glowing cyan-teal rune notches around the circular rim.
    """
    P = pal({
        "K": "#161a24",  # outline
        "W": "#1c202c",  # ground shadow
        # Dark slate stone (4 tones)
        "s": "#7a889e",  # slate highlight
        "S": "#525e74",  # slate mid
        "d": "#343c4e",  # slate dark
        "D": "#1e2432",  # slate face deep
        # Brass rim & pointer (4 tones)
        "g": "#fff8c4",  # bright pointer specular
        "b": "#f4c84e",  # brass light
        "B": "#c28824",  # brass mid
        "m": "#784c14",  # brass dark
        # Glowing cyan-teal runes (3 tones)
        "R": "#d8ffff",  # active rune bright flare
        "r": "#44e6ec",  # active rune glow
        "t": "#228c9e",  # resting teal notch
    })

    def make_dir(direction):
        g = [list(r) for r in [
            "................",
            "....KKKKKKKK....",
            "..KKbbBttBmmKK..",
            ".KbBDDddddDDmK..",
            ".KBDDdDDDDdDmK..",
            ".KtDDdDDDDdDtK..",
            ".KtDDdDDDDdDtK..",
            ".KBDDdDDDDdDmK..",
            ".KmBDDddddDDmK..",
            "..KKmmBttBmmKK..",
            "...KsSSddSSdK...",
            "...KsSdDDdSdK...",
            "..KssSSddSSddK..",
            "..KDDDDDDDDDDK..",
            "...WWWWWWWWWW...",
            ".....WWWWWW.....",
        ]]
        # Center brass boss (7..8, 5..6)
        g[5][7] = "g"; g[5][8] = "b"
        g[6][7] = "B"; g[6][8] = "m"

        if direction == "S":  # Row 0: South
            g[7][7] = "g"; g[7][8] = "b"
            g[8][7] = "g"; g[8][8] = "B"
            g[9][7] = "R"; g[9][8] = "R"
            g[9][6] = "r"; g[9][9] = "r"
        elif direction == "W":  # Row 1: West
            g[5][4] = "g"; g[5][5] = "g"; g[5][6] = "b"
            g[6][4] = "b"; g[6][5] = "B"; g[6][6] = "B"
            g[5][2] = "R"; g[6][2] = "R"
            g[4][2] = "r"; g[7][2] = "r"
        elif direction == "E":  # Row 2: East
            g[5][9] = "b"; g[5][10] = "g"; g[5][11] = "g"
            g[6][9] = "B"; g[6][10] = "B"; g[6][11] = "b"
            g[5][13] = "R"; g[6][13] = "R"
            g[4][13] = "r"; g[7][13] = "r"
        elif direction == "N":  # Row 3: North
            g[3][7] = "g"; g[3][8] = "b"
            g[4][7] = "g"; g[4][8] = "B"
            g[2][7] = "R"; g[2][8] = "R"
            g[2][6] = "r"; g[2][9] = "r"
        return ["".join(row) for row in g]

    dirs = ["S", "W", "E", "N"]
    base_imgs = [render_grid(make_dir(d), P) for d in dirs]
    flare_pts = [
        [(7, 9), (8, 9)],
        [(2, 5), (2, 6)],
        [(13, 5), (13, 6)],
        [(7, 2), (8, 2)],
    ]
    cells = []
    for r in range(4):
        row_cells = []
        for c in range(4):
            ov = {}
            if c == 1:
                ov[(7, 5)] = "R"
            elif c == 2:
                for pt in flare_pts[r]:
                    ov[pt] = "r"
            elif c == 3:
                ov[(4, 2)] = "g"
                ov[(5, 2)] = "g"
            row_cells.append(apply_overrides(base_imgs[r], ov, P))
        cells.append(row_cells)
    return build_sheet(cells)


def make_pf_box_pedestal():
    """Chiseled marble & bronze relic-swap pedestal with recessed prismatic cradle
    and carved pillar fluting (subtle shimmer across columns).
    """
    P = pal({
        "K": "#221e28",  # warm dark outline
        "W": "#222230",  # ground shadow
        # Chiseled ivory marble (4 tones)
        "h": "#faf6ee",  # bright marble highlight
        "m": "#dcd6ca",  # marble mid
        "s": "#a6a29e",  # marble cool shade
        "d": "#6e6c74",  # marble deep flute shadow
        # Burnished bronze trim (4 tones)
        "g": "#fce292",  # bronze glint
        "b": "#cf9444",  # bronze highlight
        "B": "#9a6224",  # bronze mid
        "n": "#5c3614",  # bronze dark
        # Prismatic relic cradle crystal (4 tones)
        "w": "#ffffff",  # sparkle white
        "c": "#6cf0f4",  # cyan facet
        "v": "#c288ff",  # violet facet
        "p": "#3688b8",  # deep prism teal
    })

    r0 = [
        "................",
        ".....KKKKKK.....",
        "..KKKbcwvBK.K..." if False else "..KKKbcwvpBKKK..",
        ".KhhmBbpccBsssK.",
        ".KmmmsnnnnssddK.",
        "..KKbbBBBBnnKK..",
        "...KhmdhmdhmdK..",
        "...KhmdhmdhmdK..",
        "...KhmdhmdhmdK..",
        "...KmmsmmssddK..",
        "..KKbbBBBBnnKK..",
        ".KhhmmmmssssddK.",
        ".KmmmsssssddddK.",
        ".KddddddddddddK.",
        "..WWWWWWWWWWWW..",
        ".....WWWWWW.....",
    ]
    r1 = list(r0); r1[2] = "..KKKbvcwpBKKK.."
    r2 = list(r0); r2[2] = "..KKKbwcvpBKKK.."
    r3 = list(r0); r3[2] = "..KKKbpcwvBKKK.."

    base_imgs = [render_grid(g, P) for g in (r0, r1, r2, r3)]
    cells = []
    for r in range(4):
        row_cells = []
        for c in range(4):
            ov = {}
            if c == 1:
                ov[(7, 2)] = "w"
                ov[(8, 3)] = "v"
            elif c == 2:
                ov[(8, 2)] = "w"
                ov[(7, 3)] = "w"
                ov[(6, 2)] = "v"
            elif c == 3:
                ov[(6, 2)] = "w"
                ov[(5, 5)] = "g"
                ov[(10, 5)] = "g"
            row_cells.append(apply_overrides(base_imgs[r], ov, P))
        cells.append(row_cells)
    return build_sheet(cells)


def make_pf_box_statue():
    """Weathered ancient Velmoran hooded sentinel statue on a stepped plinth
    with faint glowing cyan rune eyes (faces down/left/right/up across rows 0..3).
    """
    P = pal({
        "K": "#1a1e28",  # dark stone outline
        "W": "#1c202c",  # ground shadow
        # Weathered Velmoran stone (4 tones)
        "h": "#c8ced8",  # highlight stone
        "m": "#909aa8",  # mid stone
        "s": "#606a7c",  # shadow stone
        "d": "#3c4456",  # deep carved recess
        "V": "#141a26",  # deep shadowed cowl void
        # Subtle ancient moss fleck
        "g": "#527450",  # weathered lichen/moss
        # Mystical cyan rune eyes / back glyph
        "C": "#a8f8ff",  # cyan eye core
        "c": "#36c8d8",  # cyan rune glow
        "t": "#1e687e",  # subtle dim cyan
    })

    # Row 0: Facing DOWN (pointed Gothic hood overhang, shadowed cowl, keen rune eyes, draped shoulders & clasped hands)
    r0 = [
        ".......KK.......",
        "......KhmK......",
        ".....KhmmsK.....",
        "....KhVVVVdK....",
        "....KmcVVcdK....",
        "....KmVVVVdK....",
        "...KhmsddsmdK...",
        "..KhmmhmmdmmdK..",
        "..KmmshmmdssdK..",
        "..KmsdsmmdsgdK..",
        "...KmssddssddK..",
        "..KKhhmmmmssKK..",
        ".KhhmmssssddddK.",
        ".KddddddddddddK.",
        "..WWWWWWWWWWWW..",
        ".....WWWWWW.....",
    ]

    # Row 1: Facing LEFT (pointed hood profile, shadowed cowl on left, 1 keen rune eye, draped stone cape)
    r1 = [
        ".......KK.......",
        "......KhmK......",
        ".....KhmmsK.....",
        "....KVVmmssdK...",
        "....KcVmmssdK...",
        "....KVVmddsdK...",
        "...KhhmmssddK...",
        "...KhmmdmssddK..",
        "...KmmsdmssddK..",
        "...KmsddmgsddK..",
        "...KmssddssddK..",
        "..KKhhmmmmssKK..",
        ".KhhmmssssddddK.",
        ".KddddddddddddK.",
        "..WWWWWWWWWWWW..",
        ".....WWWWWW.....",
    ]

    # Row 2: Facing RIGHT (clean mirror of Row 1)
    r2 = flip_grid_x(r1)

    # Row 3: Facing UP (back view — pointed hood & draped cloak with Velmoran diamond rune)
    r3 = [
        ".......KK.......",
        "......KhmK......",
        ".....KhmmsK.....",
        "....KhhmmssdK...",
        "....KmmssdddK...",
        "....KmmsddsdK...",
        "...KhhmmssddK...",
        "..KhmmsttsmmdK..",
        "..KmmstcctsmdK..",
        "..KmsdsttsdsdK..",
        "...KmssddssgK...",
        "..KKhhmmmmssKK..",
        ".KhhmmssssddddK.",
        ".KddddddddddddK.",
        "..WWWWWWWWWWWW..",
        ".....WWWWWW.....",
    ]

    base_imgs = [render_grid(g, P) for g in (r0, r1, r2, r3)]
    cells = []
    for r in range(4):
        row_cells = []
        for c in range(4):
            ov = {}
            if c == 1:
                if r == 0:
                    ov[(6, 4)] = "C"; ov[(9, 4)] = "C"
                elif r == 1:
                    ov[(5, 4)] = "C"
                elif r == 2:
                    ov[(10, 4)] = "C"
                elif r == 3:
                    ov[(7, 8)] = "C"; ov[(8, 8)] = "C"
            elif c == 2:
                if r == 0:
                    ov[(6, 4)] = "t"; ov[(9, 4)] = "t"
                elif r == 1:
                    ov[(5, 4)] = "t"
                elif r == 2:
                    ov[(10, 4)] = "t"
                elif r == 3:
                    ov[(7, 8)] = "t"; ov[(8, 8)] = "t"
            row_cells.append(apply_overrides(base_imgs[r], ov, P))
        cells.append(row_cells)
    return build_sheet(cells)


def make_pf_box_plaque():
    """Standing carved dark-slate & brass Velmoran inscription stele / plaque sign
    with natural etched rune rows and beveled brass cap.
    """
    P = pal({
        "K": "#161a24",  # crisp dark outline
        "W": "#1c202c",  # ground shadow
        # Beveled brass pediment & frame (4 tones)
        "g": "#fff2a8",  # specular gold
        "b": "#ecc04c",  # brass light
        "B": "#bc8428",  # brass mid
        "m": "#784c14",  # brass dark
        # Carved dark slate tablet (4 tones)
        "s": "#6e7c92",  # slate edge highlight
        "S": "#485468",  # slate mid
        "d": "#2c3444",  # slate face dark
        "D": "#1e2430",  # slate deep groove
        # Carved pale-silver/chalk-gold etched rune clusters (2 tones)
        "r": "#d8e4e8",  # crisp carved stone script
        "t": "#7e96a6",  # softer carved rune
        # Stone plinth foot
        "p": "#8c94a2",  # foot stone light
        "P": "#545c6c",  # foot stone dark
    })

    r0 = [
        "......KKKK......",
        "....KKgbBmKK....",
        "..KKbbBBBBmmKK..",
        ".KgbBBBBBBBBmmK.",
        ".KmmssssssssmmK.",
        "..KbsdddddddbK..",
        "..KsdrrdrtddDK..",
        "..KsddddddddDK..",
        "..KsdtddrrtdDK..",
        "..KsddddddddDK..",
        "..KsdrrtdrtdDK..",
        "..KmbDDDDDDbmK..",
        "...KKppPPPPKK...",
        "..KppPPPPPPPPK..",
        "...WWWWWWWWWW...",
        ".....WWWWWW.....",
    ]

    r3 = [
        "......KKKK......",
        "....KKgbBmKK....",
        "..KKbbBBBBmmKK..",
        ".KgbBBBBBBBBmmK.",
        ".KmmssssssssmmK.",
        "..KbsdddddddbK..",
        "..KsddddddddDK..",
        "..KsdddrrdddDK..",
        "..KsddrttrddDK..",
        "..KsdddrrdddDK..",
        "..KsddddddddDK..",
        "..KmbDDDDDDbmK..",
        "...KKppPPPPKK...",
        "..KppPPPPPPPPK..",
        "...WWWWWWWWWW...",
        ".....WWWWWW.....",
    ]

    base_rows = [render_grid(r0, P), render_grid(r0, P), render_grid(r0, P), render_grid(r3, P)]
    cells = []
    for r in range(4):
        row_cells = []
        for c in range(4):
            ov = {}
            if c == 1:
                ov[(6, 1)] = "g"; ov[(7, 1)] = "g"
            elif c == 2:
                ov[(3, 3)] = "g"; ov[(4, 3)] = "g"
            elif c == 3:
                ov[(11, 3)] = "b"
                if r < 3:
                    ov[(5, 6)] = "g"
            row_cells.append(apply_overrides(base_rows[r], ov, P))
        cells.append(row_cells)
    return build_sheet(cells)


# ==============================================================================
# B. EIGHT KINGDOM WAY-IN PORTAL SPRITES
# ==============================================================================

def _portal_sheet(grid, palette, col_fx):
    """Build a 4x4 sheet for an entrance portal (consistent facing across rows,
    subtle animated environmental sparkle/pulse across columns 0..3).
    """
    base = render_grid(grid, palette)
    cells = []
    for _r in range(4):
        row = []
        for c in range(4):
            row.append(apply_overrides(base, col_fx[c], palette))
        cells.append(row)
    return build_sheet(cells)


def make_pf_oa_elowen():
    """Root-choked dark mossy cave opening tucked into an earthen grassy bank."""
    P = pal({
        "K": "#162018",  # deep forest outline
        "W": "#1a221c",  # ground shadow
        # Lush moss / grass crown (4 tones)
        "l": "#9ce062",  # moss highlight
        "g": "#62b44c",  # moss bright
        "G": "#3a7e38",  # moss mid
        "f": "#225028",  # moss deep
        # Earthen bank & gnarled tree roots (4 tones)
        "e": "#b88656",  # root/earth light
        "E": "#865a36",  # earth mid
        "b": "#5c3a22",  # bark/earth dark
        "B": "#382214",  # deep root shadow
        # Deep cave opening interior
        "V": "#0b110f",  # pitch cave void
        "v": "#182620",  # shadowed cave rim
        "p": "#7c6648",  # worn dirt threshold
    })
    g = [
        "................",
        "....KKKKKKKK....",
        "..KKlggGGggfKK..",
        ".KlgGGffGllGGfK.",
        ".KGGfEebbfGGffK.",
        ".KfEebKeKbEeEfK.",
        ".KEebKvbvvKbeEK.",
        ".KbBKvVVVVvKBbK.",
        ".KBeKvVVVVvKeBK.",
        ".KbBKvVVVVvKBbK.",
        ".KEbKvVVVVvKbEK.",
        ".KfbKvVVVVvKbfK.",
        ".KffKpvVVvpKffK.",
        "..KKppBBBBppKK..",
        "...WWWWWWWWWW...",
        ".....WWWWWW.....",
    ]
    fx = [
        {},
        {(4, 2): "l", (11, 3): "l"},
        {(5, 2): "l", (7, 3): "g"},
        {(10, 3): "l", (3, 4): "g"},
    ]
    return _portal_sheet(g, P, fx)


def make_pf_oa_isenmar():
    """Frost-rimed glacial fissure / icy cave cleft."""
    P = pal({
        "K": "#14243e",  # deep glacial outline
        "W": "#182640",  # cold shadow
        # Glacial ice (4 tones)
        "w": "#f6fdff",  # snow/ice pure glint
        "i": "#a8e0fc",  # bright ice
        "I": "#5ea8d8",  # mid ice
        "d": "#32689a",  # deep ice facet
        "D": "#1d406a",  # shadowed ice cleft
        # Deep navy fissure
        "V": "#091122",  # deep abyss navy
        "v": "#152544",  # inner frost shadow
    })
    g = [
        "................",
        "....KK....KK....",
        "...KwiK..KiwK...",
        "..KwiIKKKwIidK..",
        ".KwiIdwKKwiIdDK.",
        ".KiIdKwvwKwdIDK.",
        ".KIdKvIVVvIKdDK.",
        ".KIdKvVVVVvKdDK.",
        ".KdDKvVVVVvKDDK.",
        ".KiDKvVVVVvKdDK.",
        ".KIdKvVVVVvKdDK.",
        ".KwiKvVVVVvKdiK.",
        ".KwwKivVVviKwwK.",
        "..KKiiDDDDiiKK..",
        "...WWWWWWWWWW...",
        ".....WWWWWW.....",
    ]
    fx = [
        {},
        {(4, 2): "w", (10, 4): "w"},
        {(7, 4): "w", (3, 3): "w"},
        {(11, 2): "w", (12, 11): "w"},
    ]
    return _portal_sheet(g, P, fx)


def make_pf_oa_zenith():
    """Cable-cut industrial steel tunnel hatch / maintenance archway with
    yellow-amber hazard stripe & dark interior.
    """
    P = pal({
        "K": "#161a22",  # dark industrial outline
        "W": "#1c202a",  # ground shadow
        # Riveted gunmetal steel (4 tones)
        "h": "#b6c2ce",  # steel highlight
        "m": "#788494",  # steel mid
        "s": "#4c5666",  # steel dark
        "d": "#2c323e",  # steel recess
        # Yellow-amber hazard chevron
        "y": "#ffe458",  # hazard bright yellow
        "Y": "#e8a41c",  # hazard amber
        "c": "#1e222a",  # hazard charcoal stripe
        # Status lamp & cut copper/orange cable
        "r": "#ff5438",  # alert LED bright
        "R": "#9e2418",  # alert LED dim
        "o": "#e88438",  # cut cable copper-orange
        "O": "#94461c",  # cable shadow
        # Dark tunnel interior
        "V": "#0b0e14",  # pitch tunnel void
        "v": "#1a202c",  # steel inner wall
    })
    g = [
        "................",
        "..KKKKKKKKKKKK..",
        ".KhhmmmmmmmmssK.",
        ".KmrKKKKKKKKssK.",
        ".KmKyycYYcyyKsK.",
        ".KmKcyyCYYcyKsK." if False else ".KmKcyycYYcyKsK.",
        ".KmsKKKKKKKoOsK.",
        ".KmhKvvvvvKoOdK.",
        ".KmsKvVVVVvKosK.",
        ".KmsKvVVVVvKsdK.",
        ".KmhKvVVVVvKsdK.",
        ".KmsKvVVVVvKsdK.",
        ".KmdKsvVVvsKddK.",
        ".KddKmdmmddKddK.",
        "..WWWWWWWWWWWW..",
        ".....WWWWWW.....",
    ]
    fx = [
        {},
        {(3, 3): "y"},
        {(3, 3): "R"},
        {(3, 3): "r", (11, 8): "y"},
    ]
    return _portal_sheet(g, P, fx)


def make_pf_oa_ossaria():
    """Sand-drifted carved sandstone tomb doorway with warm ochre stone lintel
    and dark shadow entrance.
    """
    P = pal({
        "K": "#26180e",  # warm dark sepia outline
        "W": "#2a1c12",  # warm desert shadow
        # Carved sandstone (4 tones)
        "h": "#f2d294",  # sandstone highlight
        "m": "#d4a460",  # sandstone mid
        "s": "#9e6e38",  # sandstone dark
        "d": "#623e1e",  # carved groove
        # Wind-blown pale golden sand drift
        "a": "#faeaad",  # bright sand highlight
        "A": "#e4c278",  # warm sand mid
        # Deep tomb interior
        "V": "#120a06",  # pitch tomb dark
        "v": "#24160e",  # inner stone shadow
    })
    g = [
        "................",
        ".KKKKKKKKKKKKKK.",
        ".KhhhhhhhhhhmmK.",
        ".KhmdmmdmmdmmsK.",
        ".KmmssssssssddK.",
        "..KhmKKKKKKmsK..",
        "..KhmKvvvvKmsK..",
        "..KmdKvVVvKdsK..",
        "..KhmKvVVvKmsK..",
        "..KmsKvVVvKdsK..",
        ".KahmKvVVvKmsaK.",
        ".KaaAKaVVvKAaaK.",
        ".KAAmKAVVvKmAAK.",
        ".KAAAammmmAAAAK.",
        "..WWWWWWWWWWWW..",
        ".....WWWWWW.....",
    ]
    fx = [
        {},
        {(2, 11): "h", (13, 11): "h"},
        {(3, 2): "a", (12, 12): "a"},
        {(2, 2): "a", (13, 10): "a"},
    ]
    return _portal_sheet(g, P, fx)


def make_pf_oa_ashkaar():
    """Warm volcanic basalt cleft with subtle glowing magma-orange rim inside
    the jagged dark fissure.
    """
    P = pal({
        "K": "#140e14",  # deep obsidian-ash outline
        "W": "#1a1218",  # volcanic shadow
        # Craggy volcanic basalt & ash-dusted ridges (4 tones)
        "a": "#847c86",  # ash-dusted ridge highlight
        "m": "#58505c",  # basalt mid
        "s": "#38323e",  # basalt dark
        "d": "#221c26",  # deep basalt
        # Subtle magma-orange inner rim glow (4 tones)
        "L": "#ffe278",  # magma pinpoint core
        "o": "#f87822",  # magma orange rim
        "r": "#b83414",  # deep ember red
        "e": "#5c1610",  # faint ember dark
        # Pitch volcanic fissure
        "V": "#0d080c",  # deep dark cleft
    })
    g = [
        "................",
        ".....KK..KK.....",
        "...KKamKKsdKK...",
        "..KammsKKmsddK..",
        ".KammsKeVesdddK.",
        ".KmsdKeVVVesddK.",
        ".KsdKKeVVVrsddK.",
        ".KamdsKrVVrsdKK.",
        ".KmsdKoVVVrsddK.",
        ".KsdKoVVVVoeddK.",
        ".KmdKrVVVVosddK.",
        ".KsdKeoVVroeddK.",
        ".KddKderroedddK.",
        "..KKddrrrrddKK..",
        "...WWWWWWWWWW...",
        ".....WWWWWW.....",
    ]
    fx = [
        {},
        {(6, 8): "L", (10, 10): "L"},
        {(5, 9): "o", (7, 12): "o", (8, 12): "L"},
        {(6, 11): "r", (10, 9): "r", (9, 12): "e"},
    ]
    return _portal_sheet(g, P, fx)


def make_pf_oa_nadir():
    """Heavy riveted iron drainage grate opening set in damp dark stone brick."""
    P = pal({
        "K": "#12161c",  # dark iron/stone outline
        "W": "#181e24",  # wet shadow
        # Damp dark stone brick (4 tones)
        "h": "#7c8a92",  # damp stone highlight
        "m": "#526068",  # brick mid
        "s": "#344048",  # brick dark
        "d": "#20282e",  # mortar recess
        "g": "#3a6250",  # damp sewer moss sheen
        # Heavy riveted wrought iron bars (3 tones)
        "i": "#b0bcc8",  # bright iron rivet highlight
        "I": "#6a7686",  # iron bar mid
        "j": "#3a424e",  # iron bar dark
        # Deep sewer opening + wet stone sill
        "V": "#090d11",  # pitch sewer dark
        "v": "#162028",  # wet inner wall
        "w": "#588c9e",  # wet drip glint
    })
    g = [
        "................",
        "..KKKKKKKKKKKK..",
        ".KhhmdmmmdmmssK.",
        ".KmmmdhhmdmmssK.",
        ".KmsKKKKKKKKdsK.",
        ".KmKijIijIijKdK.",
        ".KhKIvIVIVvIKdK.",
        ".KsKIVVVIvVIKdK.",
        ".KdKIVVVVVVIKdK.",
        ".KhKIVVVVVVIKgK.",
        ".KsKIVVVVVVIKgK.",
        ".KgKIVVVVVVIKdK.",
        ".KgKiwVVVVwiKgK.",
        ".KddmssssssdddK.",
        "..WWWWWWWWWWWW..",
        ".....WWWWWW.....",
    ]
    fx = [
        {},
        {(5, 12): "i", (10, 12): "w"},
        {(8, 7): "w", (5, 12): "w", (10, 12): "i"},
        {(8, 8): "w", (4, 5): "i"},
    ]
    return _portal_sheet(g, P, fx)


def make_pf_oa_antumbra():
    """Lightless obsidian void hollow framed by faint violet-amethyst crystal shards."""
    P = pal({
        "K": "#0b0814",  # deep void outline
        "W": "#140e22",  # dark violet shadow
        # Glossy black-indigo obsidian (4 tones)
        "h": "#584c76",  # obsidian sharp edge
        "m": "#362e4c",  # obsidian mid
        "s": "#221c34",  # obsidian dark
        "d": "#141022",  # obsidian deep
        # Violet-amethyst crystal shards (4 tones)
        "w": "#f6d8ff",  # crystal glint
        "c": "#d284ff",  # bright amethyst
        "p": "#9242d8",  # mid violet
        "P": "#54208e",  # deep violet
        # Pure lightless void hollow
        "V": "#050308",  # absolute lightless void
    })
    g = [
        "................",
        "...KK......KK...",
        "..KwcK.KK.KcwK..",
        "..KcpKhmmKpPK...",
        ".KcpKhKKKKhspK..",
        ".KPKmKVVVVKmPK..",
        "..KhmKVVVVKmPK..",
        ".KcpKVVVVVVKsK..",
        ".KPmKVVVVVVKmK..",
        "..KmKVVVVVVKhcK.",
        "..KsKVVVVVVKpPK.",
        ".KcpKVVVVVVKsK..",
        ".KPPKmVVVVmKdsK.",
        "..KKddmmmmddKK..",
        "...WWWWWWWWWW...",
        ".....WWWWWW.....",
    ]
    fx = [
        {},
        {(3, 2): "w", (12, 2): "c", (13, 9): "w"},
        {(3, 2): "c", (12, 2): "w", (2, 7): "w"},
        {(2, 11): "w", (13, 9): "c"},
    ]
    return _portal_sheet(g, P, fx)


def make_pf_oa_crownhaven():
    """Ornate pale-stone herald's archway with carved stone steps descending into shadow."""
    P = pal({
        "K": "#222634",  # crisp stone outline
        "W": "#222634",  # ground shadow
        # Pale alabaster / ivory limestone (4 tones)
        "h": "#f6f4ec",  # alabaster highlight
        "m": "#d6d2c8",  # pale limestone mid
        "s": "#a4a4ae",  # cool stone shade
        "d": "#6c7080",  # carved stone shadow
        # Heraldic gold keystone crest
        "g": "#fff2a4",  # gold glint
        "b": "#ebc048",  # gold mid
        "B": "#a87622",  # gold shade
        # Descending stone stair treads & risers into deep vault shadow
        "V": "#141824",  # deep vault dark
        "1": "#2e3446",  # deepest shadow riser
        "2": "#545a6e",  # deep stair tread
        "3": "#8c90a0",  # middle stair tread
        "4": "#d0cec8",  # top bright threshold step
    })
    g = [
        "................",
        "....KKKKKKKK....",
        "..KKhhgbBmmhKK..",
        ".KhhmmBbbBmmssK.",
        ".KhmsKKKKKKdmsK.",
        ".KhmKVVVVVVKdsK.",
        ".KmsKVVVVVVKdsK.",
        ".KhmKV1111VKmsK.",
        ".KmsKV2222VKdsK.",
        ".KhmK111111KmsK.",
        ".KmsK333333KdsK.",
        ".KhmK222222KmsK.",
        ".KmsK444444KdsK.",
        ".KddK333333KddK.",
        "..WWWWWWWWWWWW..",
        ".....WWWWWW.....",
    ]
    fx = [
        {},
        {(7, 2): "g", (8, 3): "g"},
        {(4, 2): "h", (6, 2): "g"},
        {(7, 3): "g", (3, 3): "h"},
    ]
    return _portal_sheet(g, P, fx)


SPRITES = [
    ("pf_box_lever", make_pf_box_lever),
    ("pf_box_dial", make_pf_box_dial),
    ("pf_box_pedestal", make_pf_box_pedestal),
    ("pf_box_statue", make_pf_box_statue),
    ("pf_box_plaque", make_pf_box_plaque),
    ("pf_oa_elowen", make_pf_oa_elowen),
    ("pf_oa_isenmar", make_pf_oa_isenmar),
    ("pf_oa_zenith", make_pf_oa_zenith),
    ("pf_oa_ossaria", make_pf_oa_ossaria),
    ("pf_oa_ashkaar", make_pf_oa_ashkaar),
    ("pf_oa_nadir", make_pf_oa_nadir),
    ("pf_oa_antumbra", make_pf_oa_antumbra),
    ("pf_oa_crownhaven", make_pf_oa_crownhaven),
]


def make_grass_tile(w, h):
    """Subtle Gen 5 grassy/stone textured background for QA inspection."""
    im = Image.new("RGB", (w, h), (92, 146, 82))
    px = im.load()
    for y in range(h):
        for x in range(w):
            gx, gy = x // 4, y // 4
            if x < w // 2:
                c = (94, 148, 84)
                if (gx + gy * 3) % 7 == 0:
                    c = (112, 166, 94)
                elif (gx * 5 + gy) % 11 == 0:
                    c = (74, 124, 68)
            else:
                c = (146, 142, 132)
                if gx % 4 == 0 or gy % 4 == 0:
                    c = (122, 118, 110)
                elif (gx + gy) % 5 == 0:
                    c = (162, 158, 148)
            px[x, y] = c
    return im


def make_dark_tile(w, h):
    im = Image.new("RGB", (w, h), (26, 30, 40))
    px = im.load()
    for y in range(h):
        for x in range(w):
            if ((x // 8) + (y // 8)) % 2 == 0:
                px[x, y] = (32, 36, 48)
    return im


def render_qa_sheet(sheets):
    """Render compact 800x520 JPEG (quality=85, <150 KB) showing all 13 sprites
    at 4x native zoom (64x64) on BOTH dark and grassy/stone tiles, plus all 4
    directional rows of lever/dial/statue and a 1:1 32x32 RPG scale strip.
    """
    W, H = 800, 520
    canvas = Image.new("RGB", (W, H), (18, 20, 26))
    draw = ImageDraw.Draw(canvas)

    draw.rectangle([0, 0, W, 24], fill=(28, 32, 44))
    draw.text(
        (10, 7),
        "PRISMFALL 13 CONTENT OBJECTS QA v2  |  4x Native (64x64) Dark + Grass/Stone  |  4-Row Dir Check  |  1:1 Strip",
        fill=(230, 236, 248),
    )

    dark64 = make_dark_tile(64, 64)
    land64 = make_grass_tile(64, 64)

    def paste_pair(name, x0, y0):
        im = sheets[name]
        c0 = im.crop((0, 0, 32, 32)).resize((64, 64), Image.Resampling.NEAREST)
        draw.rectangle([x0 - 2, y0 - 2, x0 + 132, y0 + 78], fill=(30, 34, 46), outline=(62, 70, 90))
        bg_d = dark64.copy()
        bg_d.paste(c0, (0, 0), c0)
        bg_l = land64.copy()
        bg_l.paste(c0, (0, 0), c0)
        canvas.paste(bg_d, (x0, y0))
        canvas.paste(bg_l, (x0 + 66, y0))
        draw.text((x0 + 2, y0 + 66), name, fill=(224, 232, 246))

    boxes = ["pf_box_lever", "pf_box_dial", "pf_box_pedestal", "pf_box_statue", "pf_box_plaque"]
    for i, name in enumerate(boxes):
        paste_pair(name, 14 + i * 156, 32)

    draw.text((14, 118), "4-ROW DIRECTIONAL CHECK (Rows 0..3: Down / Left / Right / Up)", fill=(168, 210, 236))
    dark48 = make_dark_tile(48, 48)
    dir_names = ["pf_box_lever", "pf_box_dial", "pf_box_statue"]
    row_tags = ["D", "L", "R", "U"]
    for bi, name in enumerate(dir_names):
        bx = 14 + bi * 262
        draw.rectangle([bx - 2, 132, bx + 244, 198], fill=(28, 32, 42), outline=(56, 66, 86))
        draw.text((bx + 2, 184), name, fill=(210, 224, 240))
        im = sheets[name]
        for r in range(4):
            cell = im.crop((0, r * 32, 32, (r + 1) * 32)).resize((48, 48), Image.Resampling.NEAREST)
            bg = dark48.copy()
            bg.paste(cell, (0, 0), cell)
            cx = bx + 2 + r * 60
            canvas.paste(bg, (cx, 134))
            draw.text((cx + 2, 135), row_tags[r], fill=(255, 228, 120))

    portals = [
        "pf_oa_elowen", "pf_oa_isenmar", "pf_oa_zenith", "pf_oa_ossaria",
        "pf_oa_ashkaar", "pf_oa_nadir", "pf_oa_antumbra", "pf_oa_crownhaven",
    ]
    for i, name in enumerate(portals[:4]):
        paste_pair(name, 34 + i * 190, 212)
    for i, name in enumerate(portals[4:]):
        paste_pair(name, 34 + i * 190, 304)

    draw.text((14, 398), "1:1 IN-GAME RPG OVERWORLD SCALE (32x32) ON GRASS / STONE / DARK", fill=(168, 210, 236))
    strip_land = make_grass_tile(772, 44)
    strip_dark = make_dark_tile(772, 44)
    all_names = boxes + portals
    for i, name in enumerate(all_names):
        c0 = sheets[name].crop((0, 0, 32, 32))
        sx = 16 + i * 58
        strip_land.paste(c0, (sx, 6), c0)
        strip_dark.paste(c0, (sx, 6), c0)
    canvas.paste(strip_land, (14, 414))
    canvas.paste(strip_dark, (14, 464))

    os.makedirs(os.path.dirname(QA_JPEG), exist_ok=True)
    canvas.save(QA_JPEG, "JPEG", quality=85, optimize=True)
    sz = os.path.getsize(QA_JPEG)
    print(f"QA JPEG saved: {QA_JPEG} ({W}x{H}, {sz:,} bytes)")
    assert sz < 150_000, f"QA JPEG too large: {sz}"


def verify_and_sync(sheets):
    active_dirs = [d for d in SYNC_DIRS if os.path.isdir(d)]
    print("Active sync dirs:", active_dirs)
    for name, im in sheets.items():
        assert im.size == (128, 128), f"{name}: bad size {im.size}"
        assert im.mode == "RGBA", f"{name}: bad mode {im.mode}"
        alpha = im.getchannel("A")
        hist = alpha.histogram()
        semi = sum(hist[1:255])
        assert semi == 0, f"{name}: semi-transparent pixels found: {semi}"

        hashes = []
        for idx, d in enumerate(active_dirs):
            dst = os.path.join(d, f"{name}.png")
            if os.path.exists(dst):
                os.unlink(dst)
            if idx == 0:
                im.save(dst, "PNG", optimize=True)
            else:
                shutil.copyfile(os.path.join(active_dirs[0], f"{name}.png"), dst)
            st = os.stat(dst)
            assert st.st_nlink == 1, f"{dst}: nlink={st.st_nlink}"
            h = hashlib.sha256(open(dst, "rb").read()).hexdigest()
            hashes.append(h)
        assert len(set(hashes)) == 1, f"{name}: hash mismatch {hashes}"
    print(f"Verified & synced {len(sheets)} sprites across {len(active_dirs)} dirs (128x128, semi=0, nlink=1).")


def main():
    sheets = {}
    for name, fn in SPRITES:
        sheets[name] = fn()
    verify_and_sync(sheets)
    render_qa_sheet(sheets)


if __name__ == "__main__":
    main()
