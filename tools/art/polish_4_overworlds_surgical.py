#!/usr/bin/env python3
"""v14 Surgical 1-Item Pixel Polish on Pre-v13 (47d6eb69) Overworlds:
1) KESTREL: Keep exact pre-v13 sprite, ONLY add crisp cobalt/navy eyeballs under his bangs!
2) MOURNER: Keep exact pre-v13 sprite, ONLY sculpt clean dark boots at y=20..22!
3) HOLLOW_ADMIN: Keep exact pre-v13 sprite, ONLY sculpt clean heavy dark combat boots at y=20..22!
4) MARISOL: Keep exact pre-v13 sprite, ONLY nudge her eyes 1 logical px closer together on Down frames!
Zero changes to any other part of these 4 sprites. Exact 2x pixel-locked, triple-synced, nlink=1.
"""
import os, subprocess
from PIL import Image, ImageDraw

WT = "/home/antigravity/pf_wt"
DIRS = [
    f"{WT}/graphics/Characters",
    f"{WT}/art/out/Graphics/Characters",
    "/home/antigravity/pf_engine_run/game/Graphics/Characters",
]


def load_pre_v13(fn):
    res = subprocess.run(["git", "-C", WT, "show", f"47d6eb69:graphics/Characters/{fn}"], capture_output=True, check=True)
    tmp = f"/tmp/_pre13_{fn}"
    open(tmp, "wb").write(res.stdout)
    return Image.open(tmp).convert("RGBA")


def to_grid(im):
    """Convert 128x192 exact2x sheet into 4x4 grid of 16x24 RGBA matrices."""
    g = []
    for r in range(4):
        row = []
        for c in range(4):
            mat = [[im.getpixel((c * 32 + x * 2, r * 48 + y * 2)) for x in range(16)] for y in range(24)]
            row.append(mat)
        g.append(row)
    return g


def from_grid(g):
    out = Image.new("RGBA", (128, 192), (0, 0, 0, 0))
    px = out.load()
    for r in range(4):
        for c in range(4):
            mat = g[r][c]
            for y in range(24):
                for x in range(16):
                    col = mat[y][x]
                    ox, oy = c * 32 + x * 2, r * 48 + y * 2
                    px[ox, oy] = col
                    px[ox + 1, oy] = col
                    px[ox, oy + 1] = col
                    px[ox + 1, oy + 1] = col
    return out


def mirror_mat(mat):
    return [list(reversed(row)) for row in mat]


def save_triple(im, filenames):
    for fn in filenames:
        for d in DIRS:
            p = os.path.join(d, fn)
            if os.path.exists(p):
                os.unlink(p)
            im.save(p, "PNG")


def hex_rgba(h):
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255)


def fix_kestrel():
    im = load_pre_v13("KESTREL.png")
    g = to_grid(im)
    EYE_TOP = hex_rgba("0e1a3a")  # deep indigo upper lash/iris
    EYE_BOT = hex_rgba("2f66cc")  # crisp Kestrel cobalt pupil
    SKIN    = hex_rgba("dbaf95")
    SHAD    = hex_rgba("d18a69")

    # Down frames (row 0): detect head bounce (+1px on walk frames col 1,3)
    for c in range(4):
        m = g[0][c]
        # Find where the chin skin row sits around y=11..13
        dy = 1 if (m[13][7] == SKIN and m[11][7] != SKIN) else 0
        # Clean stray black pixel blocking the bridge if needed, place crisp 2px eyes at x=6 and x=10
        y_top = 10 + dy
        y_bot = 11 + dy
        # Left eye at x=6, Right eye at x=10 (centered symmetrically around x=8!)
        if m[y_bot][6] in (SKIN, SHAD):
            m[y_top][6] = EYE_TOP
            m[y_bot][6] = EYE_BOT
        if m[y_bot][10] in (SKIN, SHAD):
            m[y_top][10] = EYE_TOP
            m[y_bot][10] = EYE_BOT
        # Ensure clean skin cheek right below eyes
        if m[y_bot + 1][6][3] > 0 and m[y_bot + 1][6] == (1, 1, 9, 255):
            m[y_bot + 1][6] = SKIN

    # Left frames (row 1): crisp 2px cobalt side eye at x=5 (y=10..11 + dy)
    for c in range(4):
        m = g[1][c]
        dy = 1 if (m[12][5] == SKIN and m[10][5] != SKIN and m[11][5] == SKIN) else 0
        # Find leftmost face skin column around y=10..11
        y_e = 10 + dy
        m[y_e][5] = EYE_TOP
        m[y_e + 1][5] = EYE_BOT
        # Keep mirror symmetry for Right frames (row 2)
        g[2][c] = mirror_mat(g[1][c])

    out = from_grid(g)
    save_triple(out, ["KESTREL.png", "trainer_RIVAL_KESTREL.png"])
    return im, out


def fix_marisol():
    im = load_pre_v13("MARISOL.png")
    g = to_grid(im)
    SKIN = hex_rgba("d88437")
    SHAD = hex_rgba("b36939")
    EYE_T = hex_rgba("060511")
    EYE_B = hex_rgba("2e1b18")
    HI    = hex_rgba("f0c090")

    # Down frames (row 0): old eyes were way out at x=5 and x=9/10; move cleanly to x=6 and x=9 (symmetrical 2px bridge x=7,8!)
    for c in range(4):
        m = g[0][c]
        # Detect vertical head bob
        dy = 0
        for test_y in (11, 12, 13):
            if m[test_y][7] == SKIN and m[test_y - 1][7] == SKIN:
                dy = test_y - 11
                break
        yt, yb = 11 + dy, 12 + dy
        # Restore outer cheek skin at x=5 (where old far-left eye sat) and x=10
        if m[yt][5] in (EYE_T, hex_rgba("241216"), hex_rgba("412c23")):
            m[yt][5] = SHAD
        if m[yb][5] == EYE_T:
            m[yb][5] = SKIN
        if yb + 1 < 24 and m[yb + 1][5] == EYE_T:
            m[yb + 1][5] = SKIN
        # Place warm crisp symmetrical eyes at x=6 and x=9 (2px tall: yt..yb)
        m[yt][6] = EYE_T
        m[yb][6] = EYE_B
        m[yt][9] = EYE_T
        m[yb][9] = EYE_B
        # Clean skin right next to right eye at x=10
        if m[yb][10] == hex_rgba("e0b381") or m[yb][10] == EYE_T:
            m[yb][10] = SKIN
        if yb + 1 < 24 and m[yb + 1][9] == EYE_T:
            m[yb + 1][9] = SKIN

    out = from_grid(g)
    save_triple(out, ["MARISOL.png", "trainer_LEADER_MARISOL.png"])
    return im, out


def fix_mourner():
    im = load_pre_v13("MOURNER.png")
    g = to_grid(im)
    OUT = hex_rgba("0a0c10")
    DK  = hex_rgba("1d2126")
    MID = hex_rgba("30363e")
    T   = (0, 0, 0, 0)

    # Clean dark wanderer boots at y=20..22 across all 16 frames while keeping y=0..19 100% untouched!
    # Down (row 0) & Up (row 3)
    for r in (0, 3):
        for c in range(4):
            m = g[r][c]
            for y in range(20, 23):
                for x in range(16):
                    m[y][x] = T
            if c in (0, 2):  # Neutral standing boots
                for x in (5, 6, 9, 10):
                    m[20][x] = DK
                    m[21][x] = MID if x in (6, 9) else DK
                    m[22][x] = OUT
                for x in (4, 7, 8, 11):
                    m[21][x] = OUT
                m[20][4] = m[20][7] = m[20][8] = m[20][11] = OUT
            elif c == 1:  # Left foot forward, right foot tucked
                for x in (5, 6):
                    m[20][x] = DK; m[21][x] = MID; m[22][x] = OUT
                m[20][4] = m[21][4] = m[20][7] = m[21][7] = OUT
                for x in (9, 10):
                    m[20][x] = DK; m[21][x] = OUT
                m[20][8] = m[20][11] = OUT
            else:  # c == 3: Right foot forward, left foot tucked
                for x in (9, 10):
                    m[20][x] = DK; m[21][x] = MID; m[22][x] = OUT
                m[20][8] = m[21][8] = m[20][11] = m[21][11] = OUT
                for x in (5, 6):
                    m[20][x] = DK; m[21][x] = OUT
                m[20][4] = m[20][7] = OUT

    # Left (row 1) -> clean profile boots; mirror to Right (row 2) ONLY on y=20..22!
    for c in range(4):
        m = g[1][c]
        for y in range(20, 23):
            for x in range(16):
                m[y][x] = T
        if c in (0, 2):
            for x in (6, 7, 8):
                m[20][x] = DK; m[21][x] = MID if x == 7 else DK; m[22][x] = OUT
            m[20][5] = m[21][5] = m[20][9] = m[21][9] = OUT
        elif c == 1:
            for x in (5, 6):
                m[20][x] = DK; m[21][x] = MID; m[22][x] = OUT
            m[20][4] = m[21][4] = m[20][7] = m[21][7] = OUT
            for x in (9, 10):
                m[20][x] = DK; m[21][x] = OUT
            m[20][8] = m[20][11] = OUT
        else:
            for x in (8, 9):
                m[20][x] = DK; m[21][x] = MID; m[22][x] = OUT
            m[20][7] = m[21][7] = m[20][10] = m[21][10] = OUT
            for x in (5, 6):
                m[20][x] = DK; m[21][x] = OUT
            m[20][4] = m[20][7] = OUT
        # Mirror ONLY y=20..22 onto row 2 (preserves Mourner's asymmetric upper-left flower!)
        for y in range(20, 23):
            g[2][c][y] = list(reversed(m[y]))

    out = from_grid(g)
    save_triple(out, ["MOURNER.png", "trainer_HOLLOW_MOURNER.png"])
    return im, out


def fix_hollow_admin():
    im = load_pre_v13("trainer_HOLLOW_ADMIN.png")
    g = to_grid(im)
    OUT = hex_rgba("14151a")
    DK  = hex_rgba("22252b")
    MID = hex_rgba("363a42")
    HI  = hex_rgba("4c525c")
    T   = (0, 0, 0, 0)

    # Clean sturdy tactical combat boots at y=20..22 (keeps y=0..19 100% untouched!)
    for r in (0, 3):
        for c in range(4):
            m = g[r][c]
            for y in range(20, 23):
                for x in range(16):
                    m[y][x] = T
            if c in (0, 2):
                for x in (5, 6):
                    m[20][x] = DK; m[21][x] = MID if x == 6 else DK; m[22][x] = OUT
                for x in (9, 10):
                    m[20][x] = DK; m[21][x] = MID if x == 9 else DK; m[22][x] = OUT
                m[20][4] = m[21][4] = m[20][7] = m[21][7] = OUT
                m[20][8] = m[21][8] = m[20][11] = m[21][11] = OUT
            elif c == 1:
                for x in (5, 6):
                    m[20][x] = MID; m[21][x] = DK; m[22][x] = OUT
                m[20][4] = m[21][4] = m[20][7] = m[21][7] = OUT
                for x in (9, 10):
                    m[20][x] = DK; m[21][x] = OUT
                m[20][8] = m[20][11] = OUT
            else:
                for x in (9, 10):
                    m[20][x] = MID; m[21][x] = DK; m[22][x] = OUT
                m[20][8] = m[21][8] = m[20][11] = m[21][11] = OUT
                for x in (5, 6):
                    m[20][x] = DK; m[21][x] = OUT
                m[20][4] = m[20][7] = OUT

    for c in range(4):
        m = g[1][c]
        for y in range(20, 23):
            for x in range(16):
                m[y][x] = T
        if c in (0, 2):
            for x in (6, 7, 8):
                m[20][x] = DK; m[21][x] = MID if x == 6 else DK; m[22][x] = OUT
            m[20][5] = m[21][5] = m[20][9] = m[21][9] = OUT
        elif c == 1:
            for x in (5, 6):
                m[20][x] = MID; m[21][x] = DK; m[22][x] = OUT
            m[20][4] = m[21][4] = m[20][7] = m[21][7] = OUT
            for x in (9, 10):
                m[20][x] = DK; m[21][x] = OUT
            m[20][8] = m[20][11] = OUT
        else:
            for x in (8, 9):
                m[20][x] = MID; m[21][x] = DK; m[22][x] = OUT
            m[20][7] = m[21][7] = m[20][10] = m[21][10] = OUT
            for x in (5, 6):
                m[20][x] = DK; m[21][x] = OUT
            m[20][4] = m[20][7] = OUT
        for y in range(20, 23):
            g[2][c][y] = list(reversed(m[y]))

    out = from_grid(g)
    save_triple(out, ["trainer_HOLLOW_ADMIN.png"])
    return im, out


def main():
    pairs = [
        ("KESTREL (Added Cobalt Eyeballs ONLY)", *fix_kestrel()),
        ("MARISOL (Nudged Eyes Closer ONLY)", *fix_marisol()),
        ("MOURNER (Cleaned Dark Boots ONLY)", *fix_mourner()),
        ("HOLLOW_ADMIN (Cleaned Combat Boots ONLY)", *fix_hollow_admin()),
    ]
    W, H = 980, len(pairs) * 184 + 24
    sh = Image.new("RGBA", (W, H), (22, 26, 36, 255))
    dr = ImageDraw.Draw(sh)
    for i, (lbl, old, new) in enumerate(pairs):
        y0 = 12 + i * 184
        dr.rectangle([8, y0, W - 8, y0 + 176], fill=(32, 38, 52, 255), outline=(72, 92, 128, 255))
        dr.text((16, y0 + 6), lbl, fill=(255, 224, 120, 255))
        # OLD Down + Walk | NEW Down + Walk + Left + Right
        slots = [
            ("OLD D", old, 0, 0),
            ("OLD Walk", old, 0, 1),
            ("NEW D", new, 0, 0),
            ("NEW Walk", new, 0, 1),
            ("NEW L", new, 1, 0),
            ("NEW R", new, 2, 0),
            ("NEW U", new, 3, 0),
        ]
        for si, (slbl, im, r, c) in enumerate(slots):
            x0 = 16 + si * 134
            cell = im.crop((c * 32, r * 48, (c + 1) * 32, (r + 1) * 48)).resize((96, 144), Image.NEAREST)
            dr.rectangle([x0, y0 + 24, x0 + 96, y0 + 168], fill=(84, 114, 84, 255))
            sh.alpha_composite(cell, (x0, y0 + 24))
            dr.text((x0 + 2, y0 + 168 - 12), slbl, fill=(255, 255, 255, 255))
    sh.save("/tmp/v14_surgical_4_qa.png")
    print("Saved /tmp/v14_surgical_4_qa.png")


if __name__ == "__main__":
    main()
