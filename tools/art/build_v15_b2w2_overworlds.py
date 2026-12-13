#!/usr/bin/env python3
"""build_v15_b2w2_overworlds.py — Authentic Gen-5 B2W2 exact2x Overworld Sprites (v15).

Replaces the mismatched native-32x48 v14 overworlds with genuine B2W2 exact2x
(16x24 logical -> 32x48 frame -> 128x192 4x4 charset) sprites matching
trainer_BLACKBELT, trainer_RIVAL_JUNO, GARRET, NOVA, and SHIV.

Deliverables (7 distinct sheets -> 12 filenames, triple-synced nlink=1):
  1. KESTREL.png & trainer_RIVAL_KESTREL.png (surgical eye/face fix on 47d6eb69 base)
  2. KAITO.png & trainer_LEADER_KAITO.png
  3. SIGRUN.png (Overworld Armored Coat)
  4. trainer_LEADER_SIGRUN.png (Distinct Royal Dragon-Gym Regalia)
  5. NYX.png & trainer_LEADER_NYX.png
  6. MERIDIAN_DIRECTORATE.png & trainer_MERIDIAN_DIRECTORATE.png
  7. SABLE.png & trainer_HOLLOW_SABLE.png
"""
import hashlib
import os
import subprocess
from PIL import Image, ImageDraw

WT = "/home/antigravity/pf_wt"
GAME = "/home/antigravity/pf_engine_run/game"
SYNC_DIRS = [
    f"{WT}/graphics/Characters",
    f"{WT}/art/out/Graphics/Characters",
    f"{GAME}/Graphics/Characters",
]
T = (0, 0, 0, 0)


def hx(s):
    s = s.lstrip("#")
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16), 255)


def parse_frame(rows, pal):
    assert len(rows) == 24, f"Expected 24 rows, got {len(rows)}"
    mat = []
    for y, r in enumerate(rows):
        assert len(r) == 16, f"Row {y} len {len(r)} != 16: {r!r}"
        mat.append([T if ch == "." else pal[ch] for ch in r])
    return mat


def mirror_mat(mat):
    return [list(reversed(row)) for row in mat]


def to_grid(im):
    g = []
    for r in range(4):
        row = []
        for c in range(4):
            mat = [[im.getpixel((c * 32 + x * 2, r * 48 + y * 2)) for x in range(16)] for y in range(24)]
            row.append(mat)
        g.append(row)
    return g


def from_grid(g):
    out = Image.new("RGBA", (128, 192), T)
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


def build_sheet(down_frames, left_frames, up_frames):
    """Build 4x4 grid: Row0=Down, Row1=Left, Row2=mirror(Left), Row3=Up."""
    right_frames = [mirror_mat(m) for m in left_frames]
    return [down_frames, left_frames, right_frames, up_frames]


def load_pre_v13(fn):
    cached = f"/tmp/_pre13_{fn}"
    if os.path.exists(cached):
        return Image.open(cached).convert("RGBA")
    res = subprocess.run(
        ["git", "-C", WT, "show", f"47d6eb69:graphics/Characters/{fn}"],
        capture_output=True,
        check=True,
    )
    with open(cached, "wb") as f:
        f.write(res.stdout)
    return Image.open(cached).convert("RGBA")


def save_triple(im, filenames):
    for fn in filenames:
        for d in SYNC_DIRS:
            os.makedirs(d, exist_ok=True)
            p = os.path.join(d, fn)
            if os.path.exists(p) or os.path.islink(p):
                os.unlink(p)
            im.save(p, "PNG")


def verify_sheet(name, im, filenames):
    assert im.size == (128, 192), f"{name}: bad size {im.size}"
    px = im.load()

    semi = 0
    exact2x = True
    for y in range(0, 192, 2):
        for x in range(0, 128, 2):
            p = px[x, y]
            if p[3] not in (0, 255):
                semi += 1
            if px[x + 1, y] != p or px[x, y + 1] != p or px[x + 1, y + 1] != p:
                exact2x = False
    assert exact2x, f"{name}: NOT exact2x!"
    assert semi == 0, f"{name}: {semi} semi-transparent pixels!"

    g = to_grid(im)
    orphans = 0
    foot_ys = []
    for r in range(4):
        for c in range(4):
            m = g[r][c]
            max_y = -1
            for y in range(24):
                for x in range(16):
                    if m[y][x][3] > 0:
                        if y > max_y:
                            max_y = y
                        has_nbr = False
                        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                            nx, ny = x + dx, y + dy
                            if 0 <= nx < 16 and 0 <= ny < 24 and m[ny][nx][3] > 0:
                                has_nbr = True
                                break
                        if not has_nbr:
                            orphans += 1
            foot_ys.append(max_y)

    assert orphans == 0, f"{name}: {orphans} orphan pixels!"
    assert all(fy == 22 for fy in foot_ys), f"{name}: foot_ys not all 22: {foot_ys}"

    lr_diff = 0
    for c in range(4):
        ml = g[1][c]
        mr = mirror_mat(g[2][c])
        for y in range(24):
            for x in range(16):
                if ml[y][x] != mr[y][x]:
                    lr_diff += 1
    assert lr_diff == 0, f"{name}: Left != mirror(Right), {lr_diff} diffs!"

    for r in range(4):
        c0, c1, c3 = g[r][0], g[r][1], g[r][3]
        assert c0 != c1, f"{name} row {r}: c0 == c1"
        assert c1 != c3, f"{name} row {r}: c1 == c3"
        assert c0 != c3, f"{name} row {r}: c0 == c3"

    for fn in filenames:
        hashes = set()
        for d in SYNC_DIRS:
            p = os.path.join(d, fn)
            st = os.stat(p)
            assert st.st_nlink == 1, f"{p}: nlink={st.st_nlink} != 1"
            raw = open(p, "rb").read()
            assert raw[:8] == b"\x89PNG\r\n\x1a\n", f"{p}: NOT real PNG!"
            hashes.add(hashlib.sha256(raw).hexdigest())
        assert len(hashes) == 1, f"{fn}: hash mismatch across sync dirs!"

    return {
        "size": im.size,
        "exact2x": exact2x,
        "semi": semi,
        "orphans": orphans,
        "lr_diff": lr_diff,
        "foot_y": 45,
        "walk_ok": True,
        "files": len(filenames),
    }


# ============================================================================
# 1. KESTREL (Surgical eye & face fix on pre-v13 47d6eb69 base)
# ============================================================================
def make_kestrel():
    im = load_pre_v13("KESTREL.png")
    g = to_grid(im)

    EYE_TOP = hx("0c1222")  # deep dark ink upper lash
    EYE_BOT = hx("223a68")  # muted deep cobalt-navy iris (NOT neon LED)
    SKIN = hx("dbaf95")
    SHAD = hx("d18a69")

    # Down frames (row 0): clean symmetrical 1x2 eyes at x=6 and x=9,
    # 2px clean skin bridge x=7..8, symmetrical cheeks at x=5 and x=10.
    for c in range(4):
        m = g[0][c]
        dy = 1 if c in (1, 3) else 0
        yt = 10 + dy
        yb = 11 + dy
        yc = 12 + dy

        # Open left cheek at x=5 (x=4 already carries dark outline)
        m[yb][5] = SKIN
        m[yc][5] = SKIN

        # Left eye at x=6 (1x2)
        m[yt][6] = EYE_TOP
        m[yb][6] = EYE_BOT

        # Clean 2px nose bridge at x=7, 8 (soften hanging black bang chunk at x=8)
        m[yt][7] = SHAD
        m[yt][8] = SHAD
        m[yb][7] = SKIN
        m[yb][8] = SKIN

        # Right eye at x=9 (1x2)
        m[yt][9] = EYE_TOP
        m[yb][9] = EYE_BOT

        # Clean right cheek at x=10
        m[yt][10] = SHAD
        m[yb][10] = SKIN

    # Left frames (row 1): tuck subtle 1x2 dark-navy eye naturally under bangs at x=5
    for c in range(4):
        m = g[1][c]
        dy = 1 if c in (1, 3) else 0
        yt = 10 + dy
        yb = 11 + dy
        m[yt][5] = EYE_TOP
        m[yb][5] = EYE_BOT
        g[2][c] = mirror_mat(m)

    return from_grid(g)


# ============================================================================
# 2. KAITO (Authentic B2W2 exact2x 16x24 chibi matching trainer_BLACKBELT!)
# ============================================================================
def make_kaito():
    P = {
        "o": hx("0d1018"),  # primary dark outline
        "k": hx("46291a"),  # warm dark skin outline (B2W2 sel-out matching BLACKBELT)
        "h": hx("1a2230"),  # hair shadow
        "H": hx("2c384a"),  # buzzcut dark blue-slate base
        "L": hx("475870"),  # buzzcut top highlight
        "s": hx("a06642"),  # warm tanned skin shadow (exact battle sprite ramp)
        "S": hx("cb8d61"),  # warm tanned skin base
        "f": hx("e0a87c"),  # warm tanned skin highlight
        "e": hx("0e1420"),  # eye top (dark ink)
        "E": hx("243854"),  # eye bottom (deep steel-blue)
        "g": hx("1b202a"),  # charcoal gi shadow
        "G": hx("2a303d"),  # charcoal gi base
        "M": hx("424c5e"),  # charcoal gi highlight
        "w": hx("c2c7d4"),  # white hand wrap shadow
        "W": hx("eceef4"),  # crisp white hand wrap
        "r": hx("8a1826"),  # crimson sash shadow
        "R": hx("b82838"),  # vivid crimson sash base
        "C": hx("dc4250"),  # crimson sash highlight
        "b": hx("141820"),  # dark boot shadow
        "B": hx("2e3444"),  # dark boot highlight
    }

    # Exact B2W2 head height y=3..12 (identical to BLACKBELT, JUNO, SHIV!),
    # crisp cropped buzzcut hairline with subtle temple taper, sturdy bare tanned arms + white wraps!
    D0 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        "....oooooooo....",  # 3   <- exact BLACKBELT/JUNO head top y=3!
        "...oHLLLLLLHo...",  # 4
        "..oHHLLLLLLHHo..",  # 5
        "..oHHHHHHHHHHo..",  # 6   <- crisp buzzcut
        "..ohHhhHHhhHho..",  # 7   <- neat buzzcut hairline + widow's peak
        "..okhSSffSShko..",  # 8   <- cropped temples + clean forehead
        ".koSssSSSSssSok.",  # 9   <- strong B2W2 brow & ears at x=2, 13!
        ".kSSsSeSSeSsSSk.",  # 10  <- crisp eyes x=6, 9; 2px nose bridge x=7,8
        "..kSSSEssESSSk..",  # 11
        "...kssSSSSssk...",  # 12
        "..koGGssssGGok..",  # 13  <- broad martial arts shoulders + V-neck chest
        ".kSSoGMSSMGokSk.",  # 14 -> make 100% symmetric!
        ".kSSoGMggMGoSSk.",  # 15
        ".oWWoGGggGGoWWo.",  # 16  <- bold 2px crisp white hand wraps!
        "..oooGRCRGGooo..",  # 17  <- vivid crimson waist sash!
        "...ooGGrGGrGoo..",  # 18
        "....oGGooGGo....",  # 19  <- straight martial arts stance
        "....ogGooGgo....",  # 20
        "....oBbooBbo....",  # 21
        ".....oo..oo.....",  # 22
        "................",  # 23
    ], P)
    # Fix row 14 right shoulder symmetry cleanly
    D0 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        "....oooooooo....",  # 3
        "...oHLLLLLLHo...",  # 4
        "..oHHLLLLLLHHo..",  # 5
        "..oHHHHHHHHHHo..",  # 6
        "..ohHhhHHhhHho..",  # 7
        "..okhSSffSShko..",  # 8
        ".koSssSSSSssSok.",  # 9
        ".kSSsSeSSeSsSSk.",  # 10
        "..kSSSEssESSSk..",  # 11
        "...kssSSSSssk...",  # 12
        "..koGGssssGGok..",  # 13
        ".kSSoGMSSMGokSk."[:12] + "oSSk",  # 14 -> clean symmetric!
        ".kSSoGMggMGoSSk.",  # 15
        ".oWWoGGggGGoWWo.",  # 16
        "..oooGRCRGGooo..",  # 17
        "...ooGGrGGrGoo..",  # 18
        "....oGGooGGo....",  # 19
        "....ogGooGgo....",  # 20
        "....oBbooBbo....",  # 21
        ".....oo..oo.....",  # 22
        "................",  # 23
    ], P)
    # Double-check row 14 string literally: ".kSSoGMSSMGoSSk." (len 16)
    D0 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        "....oooooooo....",  # 3
        "...oHLLLLLLHo...",  # 4
        "..oHHLLLLLLHHo..",  # 5
        "..oHHHHHHHHHHo..",  # 6
        "..ohHhhHHhhHho..",  # 7
        "..okhSSffSShko..",  # 8
        ".koSssSSSSssSok.",  # 9
        ".kSSsSeSSeSsSSk.",  # 10
        "..kSSSEssESSSk..",  # 11
        "...kssSSSSssk...",  # 12
        "..koGGssssGGok..",  # 13
        ".kSSoGMSSMGoSSk.",  # 14  <- sturdy bare tanned arms + sleeveless gi V-neck
        ".kSSoGMggMGoSSk.",  # 15
        ".oWWoGGggGGoWWo.",  # 16  <- crisp white hand wraps!
        "..oooGRCRGGooo..",  # 17  <- vivid crimson waist sash!
        "...ooGGrGGrGoo..",  # 18
        "....oGGooGGo....",  # 19  <- straight martial arts trousers
        "....ogGooGgo....",  # 20
        "....oBbooBbo....",  # 21
        ".....oo..oo.....",  # 22
        "................",  # 23
    ], P)

    # Walk Step A: +1px head bob, lively martial arts arm swing & left stride
    D1 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        "................",  # 3
        "....oooooooo....",  # 4
        "...oHLLLLLLHo...",  # 5
        "..oHHLLLLLLHHo..",  # 6
        "..oHHHHHHHHHHo..",  # 7
        "..ohHhhHHhhHho..",  # 8
        "..okhSSffSShko..",  # 9
        ".koSssSSSSssSok.",  # 10
        ".kSSsSeSSeSsSSk.",  # 11
        "..kSSSEssESSSk..",  # 12
        "...kssSSSSssk...",  # 13
        ".kSSoGssssGGok..",  # 14  <- left arm swings up/forward
        ".oWWoGMSSMGoSSk.",  # 15
        "..oooGMggMGoSSk.",  # 16
        "...ooGRCRGGoWWo.",  # 17
        "...ooGGrGGrooo..",  # 18
        "...oGGGoGGoo....",  # 19
        "...oBBo.oBBo....",  # 20
        "...oBbo..ooo....",  # 21
        "....oo..........",  # 22
        "................",  # 23
    ], P)

    D3 = mirror_mat(D1)
    D2 = [list(r) for r in D0]

    # Left profile: rounded buzzcut skull y=3..12, tanned profile + bare arm + white wrap!
    L0 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        "....oooooooo....",  # 3
        "...oHLLLLLLHo...",  # 4
        "..oHHLLLLLLHHo..",  # 5
        "..oHHHHHHHLLHo..",  # 6
        "..oHhhHhhhhHHo..",  # 7
        "..kSsfSShHHHHo..",  # 8
        "..kssSSSsSkHHo..",  # 9   <- ear at x=10, profile brow
        "..kSSeSSsSSkHo..",  # 10  <- crisp 1x2 eye at x=5
        "..kSSESSSsSkho..",  # 11
        "...kssSSSSkoo...",  # 12
        "....ooGssGGo....",  # 13
        "....oGGSSkGo....",  # 14  <- bare tanned arm at side
        "....oGMSSkGo....",  # 15
        "....oGGoWWoo....",  # 16  <- crisp white wrapped forearm/fist
        "....oRCoWCRo....",  # 17  <- crimson waist sash
        "....oGGrGGGo....",  # 18
        ".....oGGGGo.....",  # 19
        ".....oGGgGo.....",  # 20
        ".....oBBbBo.....",  # 21
        "......oooo......",  # 22
        "................",  # 23
    ], P)

    L1 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        "................",  # 3
        "....oooooooo....",  # 4
        "...oHLLLLLLHo...",  # 5
        "..oHHLLLLLLHHo..",  # 6
        "..oHHHHHHHLLHo..",  # 7
        "..oHhhHhhhhHHo..",  # 8
        "..kSsfSShHHHHo..",  # 9
        "..kssSSSsSkHHo..",  # 10
        "..kSSeSSsSSkHo..",  # 11
        "..kSSESSSsSkho..",  # 12
        "...kssSSSSkoo...",  # 13
        "....ooGssGGo....",  # 14
        "...oGGSkGGkSo...",  # 15
        "...oWWoMGGkSo...",  # 16
        "...oWoRCRRoWo...",  # 17
        "....ooGGrGooo...",  # 18
        "...oGGGooGGGo...",  # 19
        "..oBBoo..ooBBo..",  # 20
        "..oBbo....oBbo..",  # 21
        "...oo......oo...",  # 22
        "................",  # 23
    ], P)

    L3 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        "................",  # 3
        "....oooooooo....",  # 4
        "...oHLLLLLLHo...",  # 5
        "..oHHLLLLLLHHo..",  # 6
        "..oHHHHHHHLLHo..",  # 7
        "..oHhhHhhhhHHo..",  # 8
        "..kSsfSShHHHHo..",  # 9
        "..kssSSSsSkHHo..",  # 10
        "..kSSeSSsSSkHo..",  # 11
        "..kSSESSSsSkho..",  # 12
        "...kssSSSSkoo...",  # 13
        "....ooGssGGo....",  # 14
        "....oGMGGkSSo...",  # 15
        "....oGGGGkWWo...",  # 16
        "....oRCRRroWo...",  # 17
        "....oGGGrGooo...",  # 18
        "...oGGooGGGo....",  # 19
        "...oBBo.ooBBo...",  # 20
        "...ooo...oBbo...",  # 21
        "..........oo....",  # 22
        "................",  # 23
    ], P)

    L2 = [list(r) for r in L0]

    # Up (row 3): clean tapered buzzcut down to neat 4px nape, bare tanned arms + white wraps + crimson sash
    U0 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        "....oooooooo....",  # 3
        "...oHLLLLLLHo...",  # 4
        "..oHHLLLLLLHHo..",  # 5
        "..oHHHHHHHHHHo..",  # 6
        "..oHHHHHHHHHHo..",  # 7
        "..oHHhHHHHhHHo..",  # 8
        ".kohhhhhhhhhhok.",  # 9   <- ears visible from behind
        ".kSohhhhhhhhoSk.",  # 10
        "..koohhhhhhook..",  # 11  <- clean tapered buzzcut back
        "...ooossssooo...",  # 12  <- neat 4px tanned nape!
        "..koGGGGGGGGok..",  # 13
        ".kSSoGMGGMGoSSk.",  # 14
        ".kSSoGMggMGoSSk.",  # 15
        ".oWWoGGggGGoWWo.",  # 16
        "..oooGRRRRgooo..",  # 17  <- crimson waist sash wrapping back
        "...ooGGrrGGoo...",  # 18
        "....oGGooGGo....",  # 19
        "....ogGooGgo....",  # 20
        "....oBbooBbo....",  # 21
        ".....oo..oo.....",  # 22
        "................",  # 23
    ], P)

    U1 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        "................",  # 3
        "....oooooooo....",  # 4
        "...oHLLLLLLHo...",  # 5
        "..oHHLLLLLLHHo..",  # 6
        "..oHHHHHHHHHHo..",  # 7
        "..oHHHHHHHHHHo..",  # 8
        "..oHHhHHHHhHHo..",  # 9
        ".kohhhhhhhhhhok.",  # 10
        ".kSohhhhhhhhoSk.",  # 11
        "..koohhhhhhook..",  # 12
        "...ooossssooo...",  # 13
        ".kSSoGGGGGGGok..",  # 14
        ".oWWoGMGGMGoSSk.",  # 15
        "..oooGMggMGoSSk.",  # 16
        "...ooGRRRRGoWWo.",  # 17
        "...ooGGrrGGooo..",  # 18
        "...oGGGoGGoo....",  # 19
        "...oBBo.oBBo....",  # 20
        "...oBbo..ooo....",  # 21
        "....oo..........",  # 22
        "................",  # 23
    ], P)

    U3 = mirror_mat(U1)
    U2 = [list(r) for r in U0]

    return from_grid(build_sheet([D0, D1, D2, D3], [L0, L1, L2, L3], [U0, U1, U2, U3]))


# ============================================================================
# 3. SIGRUN (Overworld Armored Coat — Soft B2W2 parted bangs, vivid crimson hair, straight legs!)
# ============================================================================
def _sigrun_palette():
    return {
        "o": hx("120c12"),  # dark outline
        "q": hx("3c0c12"),  # dark crimson hair outline (B2W2 sel-out)
        "k": hx("6e4434"),  # warm skin edge
        "h": hx("78141c"),  # crimson hair shadow
        "H": hx("b8242c"),  # vivid crimson hair base
        "L": hx("dc4044"),  # crimson hair highlight
        "P": hx("f47468"),  # braided crown glint
        "s": hx("d89e78"),  # pale skin shadow
        "S": hx("f8d2b4"),  # pale skin base
        "f": hx("ffe6d2"),  # pale skin highlight
        "e": hx("140a0e"),  # crisp dark eye upper lash
        "E": hx("6e1820"),  # crisp deep dark-crimson iris
        "a": hx("22242c"),  # charcoal-iron armor shadow
        "A": hx("383a44"),  # charcoal-iron armor base
        "M": hx("5a5e6c"),  # metallic sheen
        "I": hx("868c9c"),  # bright steel highlight
        "r": hx("6e141e"),  # crimson cape/trim shadow
        "R": hx("a8202c"),  # crimson cape/trim base
        "C": hx("dc3842"),  # crimson cape highlight
        "g": hx("b08028"),  # gold clasp shadow
        "G": hx("e8be50"),  # warm gold clasp/trim
        "b": hx("181a22"),  # boot dark
        "B": hx("343844"),  # boot mid
    }


def make_sigrun_overworld():
    P = _sigrun_palette()

    # Rounded B2W2 braided crown (y=2..3) + soft parted crimson bangs dipping gently at forehead,
    # clear pale face, crisp dark-crimson eyes x=6, 9, sleek dark charcoal-iron coat + crimson trim!
    D0 = parse_frame([
        "................",  # 0
        "................",  # 1
        ".....qqqqqq.....",  # 2   <- rounded braided crown peak (like JUNO!)
        "...qqHLPPLHqq...",  # 3
        "..qHHLLPPLLHHq..",  # 4
        "..qHHHHHHHHHHq..",  # 5
        ".qHHhHLLLLHhHHq.",  # 6
        ".qHhhHShhSHhhHq.",  # 7   <- natural parted bangs (NOT flat helmet wall!)
        ".qHhsSShSSsshHq.",  # 8   <- soft wispy center bang tip + open forehead
        ".qHhsSSSSSSshHq.",  # 9
        ".qHhSSeSSeSShHq.",  # 10  <- crisp eyes x=6, 9; 2px bridge x=7,8!
        "..qHSSEssESSHq..",  # 11  <- rounded tapered cheeks!
        "..qhssSSSSsshq..",  # 12
        "..qhoAMggMAohq..",  # 13  <- sleek dark-iron armor + warm gold collar clasp
        "..oRoAMGGMAoRo..",  # 14  <- crimson cape shoulder trim + iron cuirass
        "..oRoAMaaMAoRo..",  # 15
        "..oRoAAaaAAoRo..",  # 16
        "..oRoaMIImaoRo..",  # 17  <- steel belt buckle (clean, not yellow stripe!)
        "..oRoAAaaAAoRo..",  # 18  <- armored coat hem
        "...ooAAooAAoo...",  # 19  <- STRAIGHT legs on idle!
        "....oAAooAAo....",  # 20
        "....oBbooBbo....",  # 21
        ".....oo..oo.....",  # 22
        "................",  # 23
    ], {**P, "m": P["M"]})

    D1 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        ".....qqqqqq.....",  # 3
        "...qqHLPPLHqq...",  # 4
        "..qHHLLPPLLHHq..",  # 5
        "..qHHHHHHHHHHq..",  # 6
        ".qHHhHLLLLHhHHq.",  # 7
        ".qHhhHShhSHhhHq.",  # 8
        ".qHhsSShSSsshHq.",  # 9
        ".qHhsSSSSSSshHq.",  # 10
        ".qHhSSeSSeSShHq.",  # 11
        "..qHSSEssESSHq..",  # 12
        "..qhssSSSSsshq..",  # 13
        "..oRoAMggMAohq..",  # 14
        ".oRRoAMGGMAoRo..",  # 15
        ".oRaoAMaaMAoRo..",  # 16
        "..oooaMIIMaoRo..",  # 17
        "...ooAAaaAAoo...",  # 18
        "...oAAAooAAo....",  # 19
        "...oBBo.oBBo....",  # 20
        "...oBbo..ooo....",  # 21
        "....oo..........",  # 22
        "................",  # 23
    ], P)

    D3 = mirror_mat(D1)
    D2 = [list(r) for r in D0]

    # Left profile: rounded braided crown + parted side bang + long crimson braid down back!
    L0 = parse_frame([
        "................",  # 0
        "................",  # 1
        ".....qqqqqq.....",  # 2
        "...qqHLPPLHqq...",  # 3
        "..qHHLLPPLLHHq..",  # 4
        "..qHHHHHHHHHHq..",  # 5
        "..qHhhHHLLLLHq..",  # 6
        "..qSssHHhHHHHq..",  # 7
        "..kSSfSShHHHLq..",  # 8
        "..kSSSSShHHHLq..",  # 9
        "..kSSeSShHHHhHq.",  # 10
        "..kSSESSkHHHhHq.",  # 11
        "...kssSSqHHhhHq.",  # 12
        "....oGAAoRHHhq..",  # 13
        "....oAMAAoRHhq..",  # 14
        "....oAMMAoRHhq..",  # 15
        "....oAAAaoRhhq..",  # 16
        "....oIAAaoRRo...",  # 17
        "....oAAaAoRRo...",  # 18
        ".....oAAAAoo....",  # 19
        ".....oAAaAo.....",  # 20
        ".....oBBbBo.....",  # 21
        "......oooo......",  # 22
        "................",  # 23
    ], P)

    L1 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        ".....qqqqqq.....",  # 3
        "...qqHLPPLHqq...",  # 4
        "..qHHLLPPLLHHq..",  # 5
        "..qHHHHHHHHHHq..",  # 6
        "..qHhhHHLLLLHq..",  # 7
        "..qSssHHhHHHHq..",  # 8
        "..kSSfSShHHHLq..",  # 9
        "..kSSSSShHHHLq..",  # 10
        "..kSSeSShHHHhHq.",  # 11
        "..kSSESSkHHHhHq.",  # 12
        "...kssSSqHHhhHq.",  # 13
        "....oGAAoRHHhq..",  # 14
        "...oAMAAAoRHhq..",  # 15
        "...oAAAMaoRRhq..",  # 16
        "....oIAAaoRRo...",  # 17
        "....oAAAaoRRRo..",  # 18
        "...oAAAooAAAo...",  # 19
        "..oBBoo..ooBBo..",  # 20
        "..oBbo....oBbo..",  # 21
        "...oo......oo...",  # 22
        "................",  # 23
    ], P)

    L3 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        ".....qqqqqq.....",  # 3
        "...qqHLPPLHqq...",  # 4
        "..qHHLLPPLLHHq..",  # 5
        "..qHHHHHHHHHHq..",  # 6
        "..qHhhHHLLLLHq..",  # 7
        "..qSssHHhHHHHq..",  # 8
        "..kSSfSShHHHLq..",  # 9
        "..kSSSSShHHHLq..",  # 10
        "..kSSeSShHHHhHq.",  # 11
        "..kSSESSkHHHhHq.",  # 12
        "...kssSSqHHhhHq.",  # 13
        "....oGAAoRHHhq..",  # 14
        "....oAAAAMRHhq..",  # 15
        "....oAAAAaRRhq..",  # 16
        "....oIAAAoRRo...",  # 17
        "....oAAAaoRRo...",  # 18
        "...oAAooAAAo....",  # 19
        "...oBBo.ooBBo...",  # 20
        "...ooo...oBbo...",  # 21
        "..........oo....",  # 22
        "................",  # 23
    ], P)

    L2 = [list(r) for r in L0]

    U0 = parse_frame([
        "................",  # 0
        "................",  # 1
        ".....qqqqqq.....",  # 2
        "...qqHLPPLHqq...",  # 3
        "..qHHLLPPLLHHq..",  # 4
        "..qHHHHHHHHHHq..",  # 5
        ".qHHHHHHHHHHHHq.",  # 6
        ".qHHHhHHHHhHHHq.",  # 7
        ".qHHhhHLLHhhHHq.",  # 8
        ".qHhhhHLLHhhhHq.",  # 9
        "..qhhHHPLHHhhq..",  # 10
        "..qqqHHLLHHqqq..",  # 11
        "...oRoHLLHoRo...",  # 12
        "..oRRoHPLHoRRo..",  # 13
        "..oRAaHLLHaARo..",  # 14
        "..oRAaHPLHaARo..",  # 15
        "..oRAaHLLHaARo..",  # 16
        "..oRAahHHhaARo..",  # 17
        "..oRAaaqqaaARo..",  # 18
        "...ooAAooAAoo...",  # 19
        "....oAAooAAo....",  # 20
        "....oBbooBbo....",  # 21
        ".....oo..oo.....",  # 22
        "................",  # 23
    ], P)

    U1 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        ".....qqqqqq.....",  # 3
        "...qqHLPPLHqq...",  # 4
        "..qHHLLPPLLHHq..",  # 5
        "..qHHHHHHHHHHq..",  # 6
        ".qHHHHHHHHHHHHq.",  # 7
        ".qHHHhHHHHhHHHq.",  # 8
        ".qHHhhHLLHhhHHq.",  # 9
        ".qHhhhHLLHhhhHq.",  # 10
        "..qhhHHPLHHhhq..",  # 11
        "..qqqHHLLHHqqq..",  # 12
        "...oRoHLLHoRo...",  # 13
        "..oRRoHPLHoRRo..",  # 14
        "..oRAaHLLHaARo..",  # 15
        "..oRAaHPLHaARo..",  # 16
        "..oRAaHLLHaARo..",  # 17
        "..oRAahqqhaARo..",  # 18
        "...oAAAooAAo....",  # 19
        "...oBBo.oBBo....",  # 20
        "...oBbo..ooo....",  # 21
        "....oo..........",  # 22
        "................",  # 23
    ], P)

    U3 = mirror_mat(U1)
    U2 = [list(r) for r in U0]

    return from_grid(build_sheet([D0, D1, D2, D3], [L0, L1, L2, L3], [U0, U1, U2, U3]))


# ============================================================================
# 4. trainer_LEADER_SIGRUN (Distinct Royal Dragon-Gym Battle Regalia!)
# ============================================================================
def make_leader_sigrun():
    P = _sigrun_palette()
    P["R"] = hx("c42230")
    P["C"] = hx("ee464e")
    P["r"] = hx("74121c")

    D0 = parse_frame([
        "................",  # 0
        "................",  # 1
        ".....qqqqqq.....",  # 2   <- rounded braided crown
        "...qqHLPPLHqq...",  # 3
        "..qHHLLPPLLHHq..",  # 4
        "..qHHHHHHHHHHq..",  # 5
        ".qHHhHLLLLHhHHq.",  # 6
        ".qHhhHShhSHhhHq.",  # 7   <- natural parted bangs
        ".qHhsSShSSsshHq.",  # 8
        ".qHhsSSSSSSshHq.",  # 9
        ".qHhSSeSSeSShHq.",  # 10  <- crisp eyes x=6, 9
        "..qHSSEssESSHq..",  # 11
        "..qhssSSSSsshq..",  # 12
        ".ooIMoGrrGoMIoo.",  # 13  <- sculpted silver dragon pauldrons + gold gorget!
        ".oIMAoRGGRoAMIo.",  # 14  <- ruby dragon crest at chest
        ".oCRaoAMMAoaRCo.",  # 15  <- bold flaring crimson-ruby royal cape!
        ".oCRaoAAaAoaRCo.",  # 16  <- clean dark dragon-steel torso
        ".oRraoGRRGoatRo.",  # 17 -> fix typo below!
        ".oRrooAAaAooRro.",  # 18
        "..oooMIooIMooo..",  # 19  <- silver-highlighted straight armored greaves!
        "....oAAooAAo....",  # 20
        "....oBbooBbo....",  # 21
        ".....oo..oo.....",  # 22
        "................",  # 23
    ], {**P, "t": P["R"]})

    # Clean exact literal rows 13..22
    D0 = parse_frame([
        "................",  # 0
        "................",  # 1
        ".....qqqqqq.....",  # 2
        "...qqHLPPLHqq...",  # 3
        "..qHHLLPPLLHHq..",  # 4
        "..qHHHHHHHHHHq..",  # 5
        ".qHHhHLLLLHhHHq.",  # 6
        ".qHhhHShhSHhhHq.",  # 7
        ".qHhsSShSSsshHq.",  # 8
        ".qHhsSSSSSSshHq.",  # 9
        ".qHhSSeSSeSShHq.",  # 10
        "..qHSSEssESSHq..",  # 11
        "..qhssSSSSsshq..",  # 12
        ".ooIMoGrrGoMIoo.",  # 13  <- silver-edged dragon pauldrons + gold gorget
        ".oIMAoRGGRoAMIo.",  # 14  <- gold-and-ruby chest clasp
        ".oCRaoAMMAoaRCo.",  # 15  <- flaring crimson royal cape + dark plate
        ".oCRaoAAaAoaRCo.",  # 16
        ".oRraoGRRGoaRro.",  # 17  <- royal gold-trimmed crimson waist belt
        ".oRrooAAaAooRro.",  # 18
        "..oooMIooIMooo..",  # 19  <- STRAIGHT armored greaves!
        "....oAAooAAo....",  # 20
        "....oBbooBbo....",  # 21
        ".....oo..oo.....",  # 22
        "................",  # 23
    ], P)

    D1 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        ".....qqqqqq.....",  # 3
        "...qqHLPPLHqq...",  # 4
        "..qHHLLPPLLHHq..",  # 5
        "..qHHHHHHHHHHq..",  # 6
        ".qHHhHLLLLHhHHq.",  # 7
        ".qHhhHShhSHhhHq.",  # 8
        ".qHhsSShSSsshHq.",  # 9
        ".qHhsSSSSSSshHq.",  # 10
        ".qHhSSeSSeSShHq.",  # 11
        "..qHSSEssESSHq..",  # 12
        "..qhssSSSSsshq..",  # 13
        ".ooIMoGrrGoMIoo.",  # 14
        ".oCRAoRGGRoAMIo.",  # 15
        ".oCRaoAMMAoaRCo.",  # 16
        ".oRraoAAaAoaRCo.",  # 17
        "..oooAGRRoaaRro.",  # 18
        "...oMIAooIMooo..",  # 19
        "...oBBo.oBBo....",  # 20
        "...oBbo..ooo....",  # 21
        "....oo..........",  # 22
        "................",  # 23
    ], P)

    D3 = mirror_mat(D1)
    D2 = [list(r) for r in D0]

    L0 = parse_frame([
        "................",  # 0
        "................",  # 1
        ".....qqqqqq.....",  # 2
        "...qqHLPPLHqq...",  # 3
        "..qHHLLPPLLHHq..",  # 4
        "..qHHHHHHHHHHq..",  # 5
        "..qHhhHHLLLLHq..",  # 6
        "..qSssHHhHHHHq..",  # 7
        "..kSSfSShHHHLq..",  # 8
        "..kSSSSShHHHLq..",  # 9
        "..kSSeSShHHHhHq.",  # 10
        "..kSSESSkHHHhHq.",  # 11
        "...kssSSqHHhhHq.",  # 12
        "...oGIMMoRCHhq..",  # 13
        "...oAIMMoRCHhq..",  # 14
        "...oAAMaoRCRhq..",  # 15
        "...oGGRAoRCRRo..",  # 16
        "...oRRAaoRCRRo..",  # 17
        "...oMIAaoRrRro..",  # 18
        "....oAAAaoooo...",  # 19
        ".....oAAaAo.....",  # 20
        ".....oBBbBo.....",  # 21
        "......oooo......",  # 22
        "................",  # 23
    ], P)

    L1 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        ".....qqqqqq.....",  # 3
        "...qqHLPPLHqq...",  # 4
        "..qHHLLPPLLHHq..",  # 5
        "..qHHHHHHHHHHq..",  # 6
        "..qHhhHHLLLLHq..",  # 7
        "..qSssHHhHHHHq..",  # 8
        "..kSSfSShHHHLq..",  # 9
        "..kSSSSShHHHLq..",  # 10
        "..kSSeSShHHHhHq.",  # 11
        "..kSSESSkHHHhHq.",  # 12
        "...kssSSqHHhhHq.",  # 13
        "...oGIMMoRCHhq..",  # 14
        "..oAIMMMoRCHhq..",  # 15
        "..oAAAMaoRCRhq..",  # 16
        "...oGGRAoRCRRo..",  # 17
        "...oRRAaoRCRRo..",  # 18
        "...oMIAooRrrRo..",  # 19
        "..oBBoo..ooBBo..",  # 20
        "..oBbo....oBbo..",  # 21
        "...oo......oo...",  # 22
        "................",  # 23
    ], P)

    L3 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        ".....qqqqqq.....",  # 3
        "...qqHLPPLHqq...",  # 4
        "..qHHLLPPLLHHq..",  # 5
        "..qHHHHHHHHHHq..",  # 6
        "..qHhhHHLLLLHq..",  # 7
        "..qSssHHhHHHHq..",  # 8
        "..kSSfSShHHHLq..",  # 9
        "..kSSSSShHHHLq..",  # 10
        "..kSSeSShHHHhHq.",  # 11
        "..kSSESSkHHHhHq.",  # 12
        "...kssSSqHHhhHq.",  # 13
        "...oGIMMoRCHhq..",  # 14
        "...oAAAIMRCHhq..",  # 15
        "...oAAAMaRCRhq..",  # 16
        "...oGGRAoRCRRo..",  # 17
        "...oRRAaoRCRo...",  # 18
        "...oMIooAAao....",  # 19
        "...oBBo.ooBBo...",  # 20
        "...ooo...oBbo...",  # 21
        "..........oo....",  # 22
        "................",  # 23
    ], P)

    L2 = [list(r) for r in L0]

    U0 = parse_frame([
        "................",  # 0
        "................",  # 1
        ".....qqqqqq.....",  # 2
        "...qqHLPPLHqq...",  # 3
        "..qHHLLPPLLHHq..",  # 4
        "..qHHHHHHHHHHq..",  # 5
        ".qHHHHHHHHHHHHq.",  # 6
        ".qHHHhHHHHhHHHq.",  # 7
        ".qHHhhHLLHhhHHq.",  # 8
        ".qHhhhHLLHhhhHq.",  # 9
        "..qhhHHPLHHhhq..",  # 10
        "..qqqHHLLHHqqq..",  # 11
        ".ooIMGHLLHGMIoo.",  # 12
        ".oIRCRHPLHRCRIo.",  # 13
        ".oRCRrHLLHrRCRo.",  # 14
        ".oRCRrHPLHrRCRo.",  # 15
        ".oRCRrHLLHrRCRo.",  # 16
        ".oRCRrGGGGrrCRo.",  # 17
        ".oRrrRAAAArrRro.",  # 18
        "..oooMIooIMooo..",  # 19
        "....oAAooAAo....",  # 20
        "....oBbooBbo....",  # 21
        ".....oo..oo.....",  # 22
        "................",  # 23
    ], P)

    U1 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        ".....qqqqqq.....",  # 3
        "...qqHLPPLHqq...",  # 4
        "..qHHLLPPLLHHq..",  # 5
        "..qHHHHHHHHHHq..",  # 6
        ".qHHHHHHHHHHHHq.",  # 7
        ".qHHHhHHHHhHHHq.",  # 8
        ".qHHhhHLLHhhHHq.",  # 9
        ".qHhhhHLLHhhhHq.",  # 10
        "..qhhHHPLHHhhq..",  # 11
        "..qqqHHLLHHqqq..",  # 12
        ".ooIMGHLLHGMIoo.",  # 13
        ".oIRCRHPLHRCRIo.",  # 14
        ".oRCRrHLLHrRCRo.",  # 15
        ".oRCRrHPLHrRCRo.",  # 16
        ".oRCRrHLLHrRCRo.",  # 17
        ".oRrrRGGGGrrRro.",  # 18
        "...oMIAooIMooo..",  # 19
        "...oBBo.oBBo....",  # 20
        "...oBbo..ooo....",  # 21
        "....oo..........",  # 22
        "................",  # 23
    ], P)

    U3 = mirror_mat(U1)
    U2 = [list(r) for r in U0]

    return from_grid(build_sheet([D0, D1, D2, D3], [L0, L1, L2, L3], [U0, U1, U2, U3]))


# ============================================================================
# 5. NYX (Sculpted asymmetrical swept dark-violet waves + bright lavender highlights front & back!)
# ============================================================================
def make_nyx():
    P = {
        "o": hx("0d0814"),  # deep violet-black outline
        "q": hx("1e1230"),  # dark violet hair outline
        "h": hx("1a1029"),  # dark violet hair shadow
        "H": hx("2b1b3d"),  # swept dark-violet hair base
        "V": hx("7b52a8"),  # BRIGHT lavender-violet highlight (front & back!)
        "W": hx("9e74cc"),  # crisp lavender sheen glint
        "s": hx("ccb09c"),  # pale skin shadow
        "S": hx("f0dccb"),  # clear pale chibi face
        "f": hx("fff0e4"),  # face highlight
        "e": hx("120a1c"),  # cool composed eye upper lash
        "E": hx("503670"),  # cool violet-slate iris
        "p": hx("48142b"),  # burgundy-plum cloak shadow
        "P": hx("6e1f40"),  # burgundy-plum cloak base
        "R": hx("96325c"),  # burgundy-plum cloak highlight
        "c": hx("100f18"),  # obsidian stealth coat shadow
        "C": hx("1e1d2e"),  # obsidian stealth coat base
        "M": hx("34334d"),  # obsidian coat seam highlight
        "I": hx("dce0ec"),  # silver brooch / clasp
        "b": hx("12101a"),  # boot dark
        "B": hx("2c263e"),  # boot highlight
    }

    # Natural asymmetrical S-wave violet hair matching Portrait NYX.png!
    # Swept side-part curving down viewer's right (x=11..13) with crescent lavender highlights!
    D0 = parse_frame([
        "................",  # 0
        "................",  # 1
        ".....qqqqqq.....",  # 2   <- rounded B2W2 head silhouette!
        "...qqHHVVHHqq...",  # 3
        "..qHHVWWVVVHHq..",  # 4   <- sculpted lavender crescent wave
        "..qHHVVHHHHVVq..",  # 5
        ".qHHhHHHHVVHHHq.",  # 6   <- asymmetrical side-part wave
        ".qHhhHShhHHhVHq.",  # 7   <- open swept bangs (NOT a flat bar!)
        ".qHhsSSffSShVHq.",  # 8   <- clear open pale forehead & face!
        ".qHhsSSSSSShHHq.",  # 9
        ".qHhSSeSSeSShHq.",  # 10  <- composed eyes at x=6, 9; 2px bridge x=7,8!
        "..qHSSEssESSVHq.",  # 11  <- lush violet wave framing viewer's right cheek!
        "..qhssSSSSshVHq.",  # 12
        "..oPRoPIIPoRHhq.",  # 13  <- high-collared burgundy-plum cloak + silver brooch!
        ".oPRRoPIIRoRRPo.",  # 14
        ".oPPppPRRPppPPo.",  # 15  <- draped shadow-ops cloak
        ".oPppPCMMCPppPo.",  # 16
        "..ooPCMccMCPoo..",  # 17  <- sleek obsidian stealth coat
        "...oCCCMMccCo...",  # 18
        "...oCCCooCCCo...",  # 19  <- straight stance
        "....oCCooCCo....",  # 20
        "....oBbooBbo....",  # 21
        ".....oo..oo.....",  # 22
        "................",  # 23
    ], P)

    D1 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        ".....qqqqqq.....",  # 3
        "...qqHHVVHHqq...",  # 4
        "..qHHVWWVVVHHq..",  # 5
        "..qHHVVHHHHVVq..",  # 6
        ".qHHhHHHHVVHHHq.",  # 7
        ".qHhhHShhHHhVHq.",  # 8
        ".qHhsSSffSShVHq.",  # 9
        ".qHhsSSSSSShHHq.",  # 10
        ".qHhSSeSSeSShHq.",  # 11
        "..qHSSEssESSVHq.",  # 12
        "..qhssSSSSshVHq.",  # 13
        "..oPRoPIIPoRHhq.",  # 14
        ".oPRRoPIIRoRRPo.",  # 15
        ".oPPppPRRPppPPo.",  # 16
        "..ooPCMccMCPoo..",  # 17
        "...oCCCMMccCo...",  # 18
        "...oCCCooCCo....",  # 19
        "...oBBo.oBBo....",  # 20
        "...oBbo..ooo....",  # 21
        "....oo..........",  # 22
        "................",  # 23
    ], P)

    # Keep Nyx's signature asymmetrical swept hair on the same side on D3 while striding right foot!
    D3 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        ".....qqqqqq.....",  # 3
        "...qqHHVVHHqq...",  # 4
        "..qHHVWWVVVHHq..",  # 5
        "..qHHVVHHHHVVq..",  # 6
        ".qHHhHHHHVVHHHq.",  # 7
        ".qHhhHShhHHhVHq.",  # 8
        ".qHhsSSffSShVHq.",  # 9
        ".qHhsSSSSSShHHq.",  # 10
        ".qHhSSeSSeSShHq.",  # 11
        "..qHSSEssESSVHq.",  # 12
        "..qhssSSSSshVHq.",  # 13
        "..oPRoPIIPoRHhq.",  # 14
        ".oPRRoPIIRoRRPo.",  # 15
        ".oPPppPRRPppPPo.",  # 16
        "..ooPCMccMCPoo..",  # 17
        "...oCCCMMccCo...",  # 18
        "....oCCooCCCo...",  # 19
        "....oBBo.oBBo...",  # 20
        "....ooo..oBbo...",  # 21
        "..........oo....",  # 22
        "................",  # 23
    ], P)

    D2 = [list(r) for r in D0]

    # Left profile: rounded swept dark-violet wave w/ crescent lavender highlight + clear pale face!
    L0 = parse_frame([
        "................",  # 0
        "................",  # 1
        ".....qqqqqq.....",  # 2
        "...qqHHVVHHqq...",  # 3
        "..qHHVWWVVVHHq..",  # 4
        "..qHHHHHHHHVVq..",  # 5
        "..qHhhHHVVVVHq..",  # 6
        "..qSssHHhHVHHq..",  # 7
        "..oSSfSShHVHHq..",  # 8
        "..oSSSSShHVVHq..",  # 9
        "..oSSeSShHHVhHq.",  # 10
        "..oSSESSsHHVhHq.",  # 11
        "...ossSSqHHhhq..",  # 12
        "...oIPRoRPPoq...",  # 13
        "...oPRRoRRPPo...",  # 14
        "...oPPPRRPPPo...",  # 15
        "...oCMppPPPpo...",  # 16
        "...oCMCpppppo...",  # 17
        "....oCCCMCCo....",  # 18
        "....oCCCCCCo....",  # 19
        ".....oCCcCo.....",  # 20
        ".....oBBbBo.....",  # 21
        "......oooo......",  # 22
        "................",  # 23
    ], P)

    L1 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        ".....qqqqqq.....",  # 3
        "...qqHHVVHHqq...",  # 4
        "..qHHVWWVVVHHq..",  # 5
        "..qHHHHHHHHVVq..",  # 6
        "..qHhhHHVVVVHq..",  # 7
        "..qSssHHhHVHHq..",  # 8
        "..oSSfSShHVHHq..",  # 9
        "..oSSSSShHVVHq..",  # 10
        "..oSSeSShHHVhHq.",  # 11
        "..oSSESSsHHVhHq.",  # 12
        "...ossSSqHHhhq..",  # 13
        "...oIPRoRPPoq...",  # 14
        "...oPRRoRRPPo...",  # 15
        "...oPPPRRPPPpo..",  # 16
        "...oCMppPPPPpo..",  # 17
        "....oCCCMCCoo...",  # 18
        "...oCCCooCCCo...",  # 19
        "..oBBoo..ooBBo..",  # 20
        "..oBbo....oBbo..",  # 21
        "...oo......oo...",  # 22
        "................",  # 23
    ], P)

    L3 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        ".....qqqqqq.....",  # 3
        "...qqHHVVHHqq...",  # 4
        "..qHHVWWVVVHHq..",  # 5
        "..qHHHHHHHHVVq..",  # 6
        "..qHhhHHVVVVHq..",  # 7
        "..qSssHHhHVHHq..",  # 8
        "..oSSfSShHVHHq..",  # 9
        "..oSSSSShHVVHq..",  # 10
        "..oSSeSShHHVhHq.",  # 11
        "..oSSESSsHHVhHq.",  # 12
        "...ossSSqHHhhq..",  # 13
        "...oIPRoRPPoq...",  # 14
        "...oPRRoRRPPo...",  # 15
        "...oPPPRRPPPo...",  # 16
        "...oCMppPPPpo...",  # 17
        "....oCCCMCCo....",  # 18
        "...oCCooCCCo....",  # 19
        "...oBBo.ooBBo...",  # 20
        "...ooo...oBbo...",  # 21
        "..........oo....",  # 22
        "................",  # 23
    ], P)

    L2 = [list(r) for r in L0]

    # Up: sculpted violet S-wave cascade w/ bright lavender-violet #7b52a8/#9e74cc sheen!
    U0 = parse_frame([
        "................",  # 0
        "................",  # 1
        ".....qqqqqq.....",  # 2
        "...qqHHVVHHqq...",  # 3
        "..qHHVWWVVWWVq..",  # 4
        "..qHVVVHHVVVVq..",  # 5
        ".qHHVVHHHHVVHHq.",  # 6
        ".qHVVWVVHVVWVHq.",  # 7   <- unmistakable rich lavender-violet wave sheen!
        ".qHVVVVHHVVVVHq.",  # 8
        ".qHHhVVVVVVhHHq.",  # 9
        "..qhhHHVVHHhhq..",  # 10
        "..qqqhHHHHhqqq..",  # 11
        "..oPRoRRRRoRPo..",  # 12
        ".oPRRPRRRRPRRPo.",  # 13
        ".oPPPPPRRPPPPPo.",  # 14
        ".oPpppPPPPpppPo.",  # 15
        "..ooPppPPppPoo..",  # 16
        "...oCCCMMCCCo...",  # 17
        "...oCCCccCCCo...",  # 18
        "...oCCCooCCCo...",  # 19
        "....oCCooCCo....",  # 20
        "....oBbooBbo....",  # 21
        ".....oo..oo.....",  # 22
        "................",  # 23
    ], P)

    U1 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        ".....qqqqqq.....",  # 3
        "...qqHHVVHHqq...",  # 4
        "..qHHVWWVVWWVq..",  # 5
        "..qHVVVHHVVVVq..",  # 6
        ".qHHVVHHHHVVHHq.",  # 7
        ".qHVVWVVHVVWVHq.",  # 8
        ".qHVVVVHHVVVVHq.",  # 9
        ".qHHhVVVVVVhHHq.",  # 10
        "..qhhHHVVHHhhq..",  # 11
        "..qqqhHHHHhqqq..",  # 12
        "..oPRoRRRRoRPo..",  # 13
        ".oPRRPRRRRPRRPo.",  # 14
        ".oPPPPPRRPPPPPo.",  # 15
        ".oPpppPPPPpppPo.",  # 16
        "..ooPppPPppPoo..",  # 17
        "...oCCCMMCCCo...",  # 18
        "...oCCCooCCo....",  # 19
        "...oBBo.oBBo....",  # 20
        "...oBbo..ooo....",  # 21
        "....oo..........",  # 22
        "................",  # 23
    ], P)

    U3 = mirror_mat(U1)
    U2 = [list(r) for r in U0]

    return from_grid(build_sheet([D0, D1, D2, D3], [L0, L1, L2, L3], [U0, U1, U2, U3]))


# ============================================================================
# 6. MERIDIAN_DIRECTORATE (Peaked Cap + Ice-Cyan Visor + Sleek Steel-Blue Double-Breasted Coat!)
# ============================================================================
def make_meridian_directorate():
    P = {
        "o": hx("0c0f16"),  # crisp dark outline
        "n": hx("1c2330"),  # slate-navy cap shadow
        "N": hx("2e394b"),  # slate-navy cap base
        "L": hx("4b5c74"),  # slate-navy cap highlight
        "i": hx("8c9cb0"),  # silver trim/button shadow
        "I": hx("dce6f2"),  # bright silver insignia/epaulettes/buttons
        "v": hx("3694ac"),  # tactical visor shadow
        "V": hx("74e0f2"),  # glowing ice-cyan visor
        "W": hx("c8f8ff"),  # crisp visor specular glint
        "s": hx("b69c8e"),  # pale jaw shadow
        "S": hx("dac8bc"),  # pale chin
        "c": hx("202836"),  # sleek steel-blue coat shadow
        "C": hx("344254"),  # sleek steel-blue double-breasted coat base
        "M": hx("4c5e76"),  # crisp tailored lapel/fold highlight
        "r": hx("8c2420"),  # crimson Directorate trim shadow
        "R": hx("c43832"),  # crimson Directorate belt/cuff accent
        "b": hx("14171f"),  # dark officer boot
        "B": hx("2c3240"),  # officer boot highlight
    }

    # Rounded peaked officer cap, glowing ice-cyan visor, sleek DARK steel-blue coat (NOT white shirt!),
    # crisp silver epaulettes + double-breasted silver buttons!
    D0 = parse_frame([
        "................",  # 0
        "................",  # 1
        "....oooooooo....",  # 2   <- crisp contoured peaked officer cap
        "..ooNLLLLLLNoo..",  # 3
        "..oNNNLIILNNNo..",  # 4   <- silver insignia badge
        "..oNNNniinNNNo..",  # 5
        ".ooNNNNNNNNNNoo.",  # 6   <- structured cap brim
        ".onnnnnnnnnnnno.",  # 7
        "..oonnnnnnnnoo..",  # 8
        "..onVWWVVWWVno..",  # 9   <- luminous ice-cyan tactical visor!
        "..onvVVVVVVvno..",  # 10
        "...ossSSSSsso...",  # 11  <- clean lower face/chin
        "....osSSSSso....",  # 12
        "..oIIoCMMCoIIo..",  # 13  <- crisp silver shoulder epaulettes!
        ".oCCCoCIICoCCCo.",  # 14  <- sleek steel-blue double-breasted coat w/ silver buttons!
        ".oCMCoCVVCoCMCo.",  # 15  <- subtle ice-cyan chest emblem
        ".oCCCoCIICoCCCo.",  # 16  <- second row of double-breasted buttons
        ".oRccoRRRRoccRo.",  # 17  <- crimson officer belt & cuff trim
        "..ooCCcCCcCCoo..",  # 18  <- tailored long coat skirt
        "...oCCCooCCCo...",  # 19  <- STRAIGHT dark officer boots
        "....oCCooCCo....",  # 20
        "....oBbooBbo....",  # 21
        ".....oo..oo.....",  # 22
        "................",  # 23
    ], P)

    D1 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        "....oooooooo....",  # 3
        "..ooNLLLLLLNoo..",  # 4
        "..oNNNLIILNNNo..",  # 5
        "..oNNNniinNNNo..",  # 6
        ".ooNNNNNNNNNNoo.",  # 7
        ".onnnnnnnnnnnno.",  # 8
        "..oonnnnnnnnoo..",  # 9
        "..onVWWVVWWVno..",  # 10
        "..onvVVVVVVvno..",  # 11
        "...ossSSSSsso...",  # 12
        "....osSSSSso....",  # 13
        "..oIIoCMMCoIIo..",  # 14
        ".oCCCoCIICoCCCo.",  # 15
        ".oCMCoCVVCoCMCo.",  # 16
        ".oRccoRRRRoCCCo.",  # 17
        "..ooCCcCCcCoRro.",  # 18
        "...oCCCooCCooo..",  # 19
        "...oBBo.oBBo....",  # 20
        "...oBbo..ooo....",  # 21
        "....oo..........",  # 22
        "................",  # 23
    ], P)

    D3 = mirror_mat(D1)
    D2 = [list(r) for r in D0]

    # Left profile: crisp protruding cap peak, wraparound cyan visor, sleek steel-blue coat + silver epaulette!
    L0 = parse_frame([
        "................",  # 0
        "................",  # 1
        "....oooooooo....",  # 2
        "..ooNLLLLLLNoo..",  # 3
        "..oILNNNNNNNNo..",  # 4
        "..oINNNNNNNNNo..",  # 5
        ".ooNNNNNNNNNNo..",  # 6
        "oonnnnnnnnnnno..",  # 7
        "..onnnnnnnnnno..",  # 8
        "..oVWWVVnnnnno..",  # 9
        "..ovVVVVnnnnno..",  # 10
        "..oSSssnnnnno...",  # 11
        "...osSSnnnno....",  # 12
        "....oCCIIiCo....",  # 13  <- crisp silver shoulder epaulette!
        "....oCMCCiCo....",  # 14  <- sleek steel-blue profile coat (no white tie!)
        "....oCICMCCO...."[:16].replace("O", "o"),  # 15
        "....oCVCMCCo....",  # 16
        "....oRRRCRRo....",  # 17
        "....oCCcCCCo....",  # 18
        ".....oCCCCo.....",  # 19
        ".....oCCcCo.....",  # 20
        ".....oBBbBo.....",  # 21
        "......oooo......",  # 22
        "................",  # 23
    ], P)

    L1 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        "....oooooooo....",  # 3
        "..ooNLLLLLLNoo..",  # 4
        "..oILNNNNNNNNo..",  # 5
        "..oINNNNNNNNNo..",  # 6
        ".ooNNNNNNNNNNo..",  # 7
        "oonnnnnnnnnnno..",  # 8
        "..onnnnnnnnnno..",  # 9
        "..oVWWVVnnnnno..",  # 10
        "..ovVVVVnnnnno..",  # 11
        "..oSSssnnnnno...",  # 12
        "...osSSnnnno....",  # 13
        "....oCCIIiCo....",  # 14
        "...oCCMCCiCo....",  # 15
        "...oRCoCCCCCo...",  # 16
        "....oRRRCRRo....",  # 17
        "....oCCcCCCo....",  # 18
        "...oCCCooCCCo...",  # 19
        "..oBBoo..ooBBo..",  # 20
        "..oBbo....oBbo..",  # 21
        "...oo......oo...",  # 22
        "................",  # 23
    ], P)

    L3 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        "....oooooooo....",  # 3
        "..ooNLLLLLLNoo..",  # 4
        "..oILNNNNNNNNo..",  # 5
        "..oINNNNNNNNNo..",  # 6
        ".ooNNNNNNNNNNo..",  # 7
        "oonnnnnnnnnnno..",  # 8
        "..onnnnnnnnnno..",  # 9
        "..oVWWVVnnnnno..",  # 10
        "..ovVVVVnnnnno..",  # 11
        "..oSSssnnnnno...",  # 12
        "...osSSnnnno....",  # 13
        "....oCCIIiCo....",  # 14
        "....oCMCCiCCo...",  # 15
        "....oCICCCCRo...",  # 16
        "....oRRRCRRo....",  # 17
        "....oCCcCCCo....",  # 18
        "...oCCooCCCo....",  # 19
        "...oBBo.ooBBo...",  # 20
        "...ooo...oBbo...",  # 21
        "..........oo....",  # 22
        "................",  # 23
    ], P)

    L2 = [list(r) for r in L0]

    U0 = parse_frame([
        "................",  # 0
        "................",  # 1
        "....oooooooo....",  # 2
        "..ooNLLLLLLNoo..",  # 3
        "..oNNNNNNNNNNo..",  # 4
        "..oNNNNNNNNNNo..",  # 5
        ".ooNNNNNNNNNNoo.",  # 6
        ".onnnnnnnnnnnno.",  # 7
        "..onNNNNNNNNno..",  # 8
        "..onnnnnnnnnno..",  # 9
        "..onnnnnnnnnno..",  # 10
        "...onnnnnnnno...",  # 11
        "....oonnnnoo....",  # 12
        "..oIIoCCCCoIIo..",  # 13
        ".oCCCoCMMCoCCCo.",  # 14
        ".oCMCoCMMCoCMCo.",  # 15
        ".oCCCoCCCCoCCCo.",  # 16
        ".oRccoRRRRoccRo.",  # 17
        "..ooCCcCCcCCoo..",  # 18
        "...oCCCooCCCo...",  # 19
        "....oCCooCCo....",  # 20
        "....oBbooBbo....",  # 21
        ".....oo..oo.....",  # 22
        "................",  # 23
    ], P)

    U1 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        "....oooooooo....",  # 3
        "..ooNLLLLLLNoo..",  # 4
        "..oNNNNNNNNNNo..",  # 5
        "..oNNNNNNNNNNo..",  # 6
        ".ooNNNNNNNNNNoo.",  # 7
        ".onnnnnnnnnnnno.",  # 8
        "..onNNNNNNNNno..",  # 9
        "..onnnnnnnnnno..",  # 10
        "..onnnnnnnnnno..",  # 11
        "...onnnnnnnno...",  # 12
        "....oonnnnoo....",  # 13
        "..oIIoCCCCoIIo..",  # 14
        ".oCCCoCMMCoCCCo.",  # 15
        ".oCMCoCMMCoCMCo.",  # 16
        ".oRccoRRRRoCCCo.",  # 17
        "..ooCCcCCcCoRro.",  # 18
        "...oCCCooCCooo..",  # 19
        "...oBBo.oBBo....",  # 20
        "...oBbo..ooo....",  # 21
        "....oo..........",  # 22
        "................",  # 23
    ], P)

    U3 = mirror_mat(U1)
    U2 = [list(r) for r in U0]

    return from_grid(build_sheet([D0, D1, D2, D3], [L0, L1, L2, L3], [U0, U1, U2, U3]))


# ============================================================================
# 7. SABLE (Messy dark slate-teal hair angled over 1 eye + high-contrast weathered slate cloak/scarf!)
# ============================================================================
def make_sable():
    P = {
        "o": hx("0c1014"),  # dark outline
        "q": hx("121b20"),  # dark slate-charcoal hair outline
        "h": hx("162026"),  # dark hair shadow
        "H": hx("24323a"),  # messy dark slate-teal/charcoal hair base
        "L": hx("3d525e"),  # cool hair strand highlight
        "s": hx("c6b0a4"),  # pale skin shadow
        "S": hx("ebd8cc"),  # pale cheek/face
        "f": hx("fff0e6"),  # pale skin highlight
        "e": hx("0d1118"),  # sharp dark eye top
        "E": hx("283844"),  # dark slate iris
        "c": hx("2a373e"),  # weathered cloak shadow (clean contrast vs darker hair/boots!)
        "C": hx("445860"),  # weathered dark-slate cloak base (matches HOLLOW_SABLE #587174 family!)
        "M": hx("5e767e"),  # worn scarf/cloak mid-highlight
        "W": hx("7c949c"),  # weathered scarf crest highlight
        "t": hx("161b20"),  # dark charcoal trousers shadow
        "T": hx("232a32"),  # dark charcoal trousers
        "b": hx("0f1318"),  # sturdy dark boot shadow
        "B": hx("28303a"),  # boot highlight
    }

    # Choppy windswept dark hair angled diagonally over his left eye, 1 clear sharp dark eye at x=6,
    # clearly separated lighter weathered slate-teal scarf & tattered layered cloak over dark boots!
    D0 = parse_frame([
        "................",  # 0
        "................",  # 1
        ".....qqqqqq.....",  # 2   <- choppy tousled crown (not flat bowl!)
        "...qqHHLLHHqq...",  # 3
        "..qHLLHHHHLLHq..",  # 4
        ".qHHhHHHHHHhHHq.",  # 5   <- wispy messy tufts
        ".qHHhHLLHHHHHHq.",  # 6
        ".qHhhHHhhHLLHHq.",  # 7   <- diagonal bangs sweeping down right
        ".qHhsSSfSHHHhHq.",  # 8
        ".qHhsSSSShHHhHq.",  # 9
        ".qHhSSeSShHHhHq.",  # 10  <- 1 CLEAR sharp dark eye at x=6; bangs over x=9..10!
        "..qHSSESSShHHq..",  # 11
        "..qhssSSSSsshq..",  # 12
        "..oMWWMMMMWMMo..",  # 13  <- bright weathered wrapped scarf!
        ".oMMWMMCCMMWMMo.",  # 14  <- clearly separated value from hair & boots!
        ".oCCMCMCCCMMCCo.",  # 15  <- layered weathered tattered cloak
        ".oCcMCMccMCMcCo.",  # 16
        ".oCcCCcMMcCCcCo.",  # 17
        ".oCoCcCooCcCoCo.",  # 18  <- ragged tattered cloak strips!
        "..ooTTTooTTToo..",  # 19  <- STRAIGHT dark trousers & grounded boots
        "....oTTooTTo....",  # 20
        "....oBbooBbo....",  # 21
        ".....oo..oo.....",  # 22
        "................",  # 23
    ], P)

    D1 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        ".....qqqqqq.....",  # 3
        "...qqHHLLHHqq...",  # 4
        "..qHLLHHHHLLHq..",  # 5
        ".qHHhHHHHHHhHHq.",  # 6
        ".qHHhHLLHHHHHHq.",  # 7
        ".qHhhHHhhHLLHHq.",  # 8
        ".qHhsSSfSHHHhHq.",  # 9
        ".qHhsSSSShHHhHq.",  # 10
        ".qHhSSeSShHHhHq.",  # 11
        "..qHSSESSShHHq..",  # 12
        "..qhssSSSSsshq..",  # 13
        "..oMWWMMMMWMMo..",  # 14
        ".oMMWMMCCMMWMMo.",  # 15
        ".oCCMCMCCCMMCCo.",  # 16
        ".oCcMCMccMCMcCo.",  # 17
        ".oCoCcCooCcCoo..",  # 18
        "...oTTTooTTo....",  # 19
        "...oBBo.oBBo....",  # 20
        "...oBbo..ooo....",  # 21
        "....oo..........",  # 22
        "................",  # 23
    ], P)

    D3 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        ".....qqqqqq.....",  # 3
        "...qqHHLLHHqq...",  # 4
        "..qHLLHHHHLLHq..",  # 5
        ".qHHhHHHHHHhHHq.",  # 6
        ".qHHhHLLHHHHHHq.",  # 7
        ".qHhhHHhhHLLHHq.",  # 8
        ".qHhsSSfSHHHhHq.",  # 9
        ".qHhsSSSShHHhHq.",  # 10
        ".qHhSSeSShHHhHq.",  # 11
        "..qHSSESSShHHq..",  # 12
        "..qhssSSSSsshq..",  # 13
        "..oMWWMMMMWMMo..",  # 14
        ".oMMWMMCCMMWMMo.",  # 15
        ".oCCMCMCCCMMCCo.",  # 16
        ".oCcMCMccMCMcCo.",  # 17
        "..ooCcCooCcCoCo.",  # 18
        "....oTTooTTTo...",  # 19
        "....oBBo.oBBo...",  # 20
        "....ooo..oBbo...",  # 21
        "..........oo....",  # 22
        "................",  # 23
    ], P)

    D2 = [list(r) for r in D0]

    L0 = parse_frame([
        "................",  # 0
        "................",  # 1
        ".....qqqqqq.....",  # 2
        "...qqHHLLHHqq...",  # 3
        "..qHLLHHHHLLHq..",  # 4
        "..qHHHHHHHHHHq..",  # 5
        "..qHhhHHLLHHHq..",  # 6
        "..qHhsHHhHHHHq..",  # 7
        "..oSSfSShHHLHq..",  # 8
        "..oSSSSShHHLHq..",  # 9
        "..oSSeSShHHHhHq.",  # 10
        "..oSSESSsHHHhHq.",  # 11
        "...ossSSqHHhhq..",  # 12
        "...oMWWMMMMMo...",  # 13
        "...oMMWMMCCCMo..",  # 14
        "...oCCMCMCCCMo..",  # 15
        "...oCCcCMCCCCo..",  # 16
        "...oCcCCcCCCco..",  # 17
        "...oCoCcCCcCco..",  # 18
        "....oTTTToooo...",  # 19
        ".....oTTtTo.....",  # 20
        ".....oBBbBo.....",  # 21
        "......oooo......",  # 22
        "................",  # 23
    ], P)

    L1 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        ".....qqqqqq.....",  # 3
        "...qqHHLLHHqq...",  # 4
        "..qHLLHHHHLLHq..",  # 5
        "..qHHHHHHHHHHq..",  # 6
        "..qHhhHHLLHHHq..",  # 7
        "..qHhsHHhHHHHq..",  # 8
        "..oSSfSShHHLHq..",  # 9
        "..oSSSSShHHLHq..",  # 10
        "..oSSeSShHHHhHq.",  # 11
        "..oSSESSsHHHhHq.",  # 12
        "...ossSSqHHhhq..",  # 13
        "...oMWWMMMMMo...",  # 14
        "...oMMWMMCCCMo..",  # 15
        "...oCCMCMCCCMo..",  # 16
        "...oCCcCMCCCcco.",  # 17
        "...oCcCCcCCcCco.",  # 18
        "...oTTTooTTTo...",  # 19
        "..oBBoo..ooBBo..",  # 20
        "..oBbo....oBbo..",  # 21
        "...oo......oo...",  # 22
        "................",  # 23
    ], P)

    L3 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        ".....qqqqqq.....",  # 3
        "...qqHHLLHHqq...",  # 4
        "..qHLLHHHHLLHq..",  # 5
        "..qHHHHHHHHHHq..",  # 6
        "..qHhhHHLLHHHq..",  # 7
        "..qHhsHHhHHHHq..",  # 8
        "..oSSfSShHHLHq..",  # 9
        "..oSSSSShHHLHq..",  # 10
        "..oSSeSShHHHhHq.",  # 11
        "..oSSESSsHHHhHq.",  # 12
        "...ossSSqHHhhq..",  # 13
        "...oMWWMMMMMo...",  # 14
        "...oMMWMMCCCMo..",  # 15
        "...oCCMCMCCCMo..",  # 16
        "...oCCcCMCCCCo..",  # 17
        "...oCoCcCCcCo...",  # 18
        "...oTTooTTTo....",  # 19
        "...oBBo.ooBBo...",  # 20
        "...ooo...oBbo...",  # 21
        "..........oo....",  # 22
        "................",  # 23
    ], P)

    L2 = [list(r) for r in L0]

    U0 = parse_frame([
        "................",  # 0
        "................",  # 1
        ".....qqqqqq.....",  # 2
        "...qqHHLLHHqq...",  # 3
        "..qHLLHHHHLLHq..",  # 4
        ".qHHhHHHHHHhHHq.",  # 5
        ".qHHLLHHHHLLHHq.",  # 6
        ".qHHHHHHHHHHHHq.",  # 7
        ".qHHhHLLLLHhHHq.",  # 8
        ".qHhhhHHHHhhhHq.",  # 9
        "..qhhHhhhhHhhq..",  # 10
        "..qqqhhhhhhqqq..",  # 11
        "..oMWWMMMMWWMo..",  # 12
        ".oMMWMMCCMMWMMo.",  # 13
        ".oCCMCMCCCMMCCo.",  # 14
        ".oCcMCMccMCMcCo.",  # 15
        ".oCcCCCMMCCCcCo.",  # 16
        ".oCcCccCCccCcCo.",  # 17
        ".oCoCcCooCcCoCo.",  # 18
        "..ooTTTooTTToo..",  # 19
        "....oTTooTTo....",  # 20
        "....oBbooBbo....",  # 21
        ".....oo..oo.....",  # 22
        "................",  # 23
    ], P)

    U1 = parse_frame([
        "................",  # 0
        "................",  # 1
        "................",  # 2
        ".....qqqqqq.....",  # 3
        "...qqHHLLHHqq...",  # 4
        "..qHLLHHHHLLHq..",  # 5
        ".qHHhHHHHHHhHHq.",  # 6
        ".qHHLLHHHHLLHHq.",  # 7
        ".qHHHHHHHHHHHHq.",  # 8
        ".qHHhHLLLLHhHHq.",  # 9
        ".qHhhhHHHHhhhHq.",  # 10
        "..qhhHhhhhHhhq..",  # 11
        "..qqqhhhhhhqqq..",  # 12
        "..oMWWMMMMWWMo..",  # 13
        ".oMMWMMCCMMWMMo.",  # 14
        ".oCCMCMCCCMMCCo.",  # 15
        ".oCcMCMccMCMcCo.",  # 16
        ".oCcCCCMMCCCcCo.",  # 17
        ".oCoCcCooCcCoo..",  # 18
        "...oTTTooTTo....",  # 19
        "...oBBo.oBBo....",  # 20
        "...oBbo..ooo....",  # 21
        "....oo..........",  # 22
        "................",  # 23
    ], P)

    U3 = mirror_mat(U1)
    U2 = [list(r) for r in U0]

    return from_grid(build_sheet([D0, D1, D2, D3], [L0, L1, L2, L3], [U0, U1, U2, U3]))


# ============================================================================
# QA PROOF PLATES
# ============================================================================
def build_qa_plates(built):
    # Plate 1: /tmp/v15_b2w2_ow_dojo_context.png
    dojo_src = f"{GAME}/Captures/sakuga_v5/kaito_v5/f00000.png"
    dojo_img = Image.open(dojo_src).convert("RGBA")
    # Clean red sparring carpet tile + clean walnut wood plank tile (NO pillar!)
    carpet_tile = dojo_img.crop((176, 240, 240, 304))  # 64x64 clean red dojo mat
    wood_tile = dojo_img.crop((80, 176, 144, 240))     # 64x64 clean walnut dojo planks

    def make_dojo_bg(w, h):
        bg = Image.new("RGBA", (w, h))
        for ty in range(0, h, 64):
            for tx in range(0, w, 64):
                tile = wood_tile if tx < w // 3 else carpet_tile
                bg.paste(tile, (tx, ty))
        return bg

    lineup = [
        ("KAITO (v15)", built["KAITO"]),
        ("BLACKBELT", Image.open(f"{GAME}/Graphics/Characters/trainer_BLACKBELT.png").convert("RGBA")),
        ("JUNO", Image.open(f"{GAME}/Graphics/Characters/trainer_RIVAL_JUNO.png").convert("RGBA")),
        ("GARRET", Image.open(f"{GAME}/Graphics/Characters/GARRET.png").convert("RGBA")),
        ("SHIV", Image.open(f"{GAME}/Graphics/Characters/SHIV.png").convert("RGBA")),
        ("KESTREL (v15)", built["KESTREL"]),
    ]

    W1 = 1120
    H1 = 560
    plate1 = Image.new("RGBA", (W1, H1), (20, 24, 32, 255))
    dr1 = ImageDraw.Draw(plate1)
    dr1.text((16, 10), "v15 B2W2 DOJO CONTEXT QA: KAITO & KESTREL vs GENUINE B2W2 BENCHMARKS (1x / 2x / 4x)", fill=(255, 226, 130, 255))

    bg1x = make_dojo_bg(320, 96)
    for i, (lbl, im) in enumerate(lineup):
        spr = im.crop((0, 0, 32, 48))
        bg1x.alpha_composite(spr, (18 + i * 48, 24))
    plate1.alpha_composite(bg1x, (16, 36))
    dr1.text((16, 136), "1x Native Game Scale (32x48 on Kaito Dojo walnut & red mat)", fill=(210, 220, 235, 255))

    bg2x = make_dojo_bg(640, 140)
    for i, (lbl, im) in enumerate(lineup):
        spr = im.crop((0, 0, 32, 48)).resize((64, 96), Image.NEAREST)
        bg2x.alpha_composite(spr, (18 + i * 102, 22))
    plate1.alpha_composite(bg2x, (360, 36))
    dr1.text((360, 180), "2x Scale (64x96): KAITO | BLACKBELT | JUNO | GARRET | SHIV | KESTREL", fill=(210, 220, 235, 255))

    bg4x = make_dojo_bg(1088, 256)
    for i, (lbl, im) in enumerate(lineup):
        spr = im.crop((0, 0, 32, 48)).resize((128, 192), Image.NEAREST)
        x0 = 24 + i * 176
        bg4x.alpha_composite(spr, (x0, 28))
    plate1.alpha_composite(bg4x, (16, 212))
    for i, (lbl, _) in enumerate(lineup):
        dr1.text((40 + i * 176, 474), lbl, fill=(255, 230, 145, 255))

    dr1.text((16, 498), "KAITO vs BLACKBELT 1x/2x/4x check: identical pixel density, exact head height y=3..12, warm skin, grounded y=45.", fill=(160, 230, 180, 255))
    plate1.save("/tmp/v15_b2w2_ow_dojo_context.png")

    # Plate 2: /tmp/v15_b2w2_ow_all7_sheets.png
    rows_spec = [
        ("KESTREL", built["KESTREL"], f"{WT}/graphics/Portraits/KESTREL.png", f"{WT}/graphics/Trainers/RIVAL_KESTREL.png"),
        ("KAITO", built["KAITO"], f"{WT}/graphics/Portraits/KAITO.png", f"{WT}/graphics/Trainers/LEADER_KAITO.png"),
        ("SIGRUN (Armored Coat)", built["SIGRUN"], f"{WT}/graphics/Portraits/SIGRUN.png", f"{WT}/graphics/Trainers/LEADER_SIGRUN.png"),
        ("LEADER_SIGRUN (Gym)", built["LEADER_SIGRUN"], f"{WT}/graphics/Portraits/SIGRUN.png", f"{WT}/graphics/Trainers/LEADER_SIGRUN.png"),
        ("NYX", built["NYX"], f"{WT}/graphics/Portraits/NYX.png", f"{WT}/graphics/Trainers/LEADER_NYX.png"),
        ("MERIDIAN_DIR", built["MERIDIAN_DIRECTORATE"], None, f"{WT}/graphics/Trainers/MERIDIAN_DIRECTORATE.png"),
        ("SABLE", built["SABLE"], f"{WT}/graphics/Portraits/SABLE.png", f"{WT}/graphics/Trainers/HOLLOW_SABLE.png"),
    ]
    W2 = 1360
    ROW_H = 236
    H2 = 34 + len(rows_spec) * ROW_H
    plate2 = Image.new("RGBA", (W2, H2), (20, 24, 34, 255))
    dr2 = ImageDraw.Draw(plate2)
    dr2.text((16, 10), "v15 ALL 7 B2W2 exact2x OVERWORLDS (4x ZOOM): Portrait | Battle | D0 | D1 | D3 | L0 | L1 | R0 | U0", fill=(255, 226, 130, 255))

    for idx, (lbl, ow, port_p, bat_p) in enumerate(rows_spec):
        y0 = 32 + idx * ROW_H
        dr2.rectangle([8, y0, W2 - 8, y0 + ROW_H - 8], fill=(30, 36, 48, 255), outline=(70, 88, 120, 255))
        dr2.text((16, y0 + 6), lbl, fill=(255, 224, 120, 255))

        if port_p and os.path.exists(port_p):
            p = Image.open(port_p).convert("RGBA")
            p.thumbnail((148, 148), Image.NEAREST)
            plate2.alpha_composite(p, (16, y0 + 40))

        if bat_p and os.path.exists(bat_p):
            b = Image.open(bat_p).convert("RGBA")
            bw, bh = b.size
            if bw > bh:
                b = b.crop((0, 0, bh, bh))
            b = b.resize((148, 148), Image.NEAREST)
            plate2.alpha_composite(b, (176, y0 + 40))

        slots = [
            ("D0", 0, 0),
            ("D1", 0, 1),
            ("D3", 0, 3),
            ("L0", 1, 0),
            ("L1", 1, 1),
            ("R0", 2, 0),
            ("U0", 3, 0),
        ]
        for si, (slbl, r, c) in enumerate(slots):
            x0 = 344 + si * 142
            cell = ow.crop((c * 32, r * 48, (c + 1) * 32, (r + 1) * 48)).resize((128, 192), Image.NEAREST)
            dr2.rectangle([x0, y0 + 24, x0 + 128, y0 + 216], fill=(82, 110, 84, 255))
            plate2.alpha_composite(cell, (x0, y0 + 24))
            dr2.text((x0 + 4, y0 + 216 - 13), slbl, fill=(255, 255, 255, 255))

    plate2.save("/tmp/v15_b2w2_ow_all7_sheets.png")
    print("Saved /tmp/v15_b2w2_ow_dojo_context.png and /tmp/v15_b2w2_ow_all7_sheets.png")


def main():
    deliverables = [
        ("KESTREL", make_kestrel, ["KESTREL.png", "trainer_RIVAL_KESTREL.png"]),
        ("KAITO", make_kaito, ["KAITO.png", "trainer_LEADER_KAITO.png"]),
        ("SIGRUN", make_sigrun_overworld, ["SIGRUN.png"]),
        ("LEADER_SIGRUN", make_leader_sigrun, ["trainer_LEADER_SIGRUN.png"]),
        ("NYX", make_nyx, ["NYX.png", "trainer_LEADER_NYX.png"]),
        ("MERIDIAN_DIRECTORATE", make_meridian_directorate, ["MERIDIAN_DIRECTORATE.png", "trainer_MERIDIAN_DIRECTORATE.png"]),
        ("SABLE", make_sable, ["SABLE.png", "trainer_HOLLOW_SABLE.png"]),
    ]

    built = {}
    for name, fn, filenames in deliverables:
        im = fn()
        save_triple(im, filenames)
        stats = verify_sheet(name, im, filenames)
        built[name] = im
        print(f"[PASS] {name:22s} -> {filenames} | {stats}")

    build_qa_plates(built)


if __name__ == "__main__":
    main()
