#!/usr/bin/env python3
"""Staged field transitions: assets for the Bridge's in-room transitions (008_Bridge_Transitions.rb).

  python3 -I art/battlebacks/transitions.py [SET ...]   # all sets; build_backdrops.py runs the sets whose rooms it rebuilt

A field change no longer fades the whole room to a flat colour card and back (the battlers floating on nothing, then
everything of the new room popping in at once). It plays IN the room, from where the move hit: the new room is revealed
band by band over the old one (rvNN.png: the new room's own pixels of band NN) under a front drawn per band (hkNN.png),
with a detail layer flashed after the front (ltNN.png), particle points per band and an impact glow / ring. Every set is
cut for an impact at either base (foe/, player/). Everything is in HD room space (864x693, 2 HD px per art pixel), drawn
by the Bridge as room layers so EBDX's camera moves it with the room and the battlers stay on top. Each set has its own
motif (STAGED_TRANSITIONS in Bridge 001 sets the runtime colours and timing):

GLASS QUENCH (FLOODED_DUNES/DESERT -> GLASS_DUNES), white fire:
  * arrival: geodesic distance from the impact, fast along the old flood water (it flash-heats first), slower over sand,
    slowest over rock; the sky is reached last, climbing up from the horizon as the white-fire haze;
  * hk: a white-hot rim on the band's leading edge and a dim amber body (ground only), additive, cooled through orange;
  * lt: a crackle of light through the new glass (shortest heat paths + the room's amber seams); steam where the front
    crosses water.
FLOOD SURGE (DESERT/GLASS_DUNES -> FLOODED_DUNES), the flood-sea pouring in:
  * arrival: the water races along the low ground (where the flood will lie), climbs the dune crests slower and the rock
    last; the storm sky rolls in from the top;
  * hk: a foam crest on the water's leading edge and a dark wet line on sand and rock (normal blend); the same band
    darkens the ground just ahead of the water (wet sand);
  * lt: sun glints winking on the new water; spray bursts where the surge breaks on the shore.
ASH QUENCH (VOLCANIC -> ASHEN_WASTE / Cinderglass), the glow dying under falling ash:
  * arrival (rv): an ash veil settling from the cave roof down and out from the impact in soft, uneven drifts (each
    band fades in slowly, so the room greys and darkens as a gradient rather than behind a hard edge);
  * hk: the Volcanic room's own lava, kept glowing over the ash until the quench reaches it (from the impact along the
    lava, never before the ash has settled there), then cooled through red to dark; steam rises where it dies;
  * lt: the Cinderglass room's last orange seams flaring as the ash settles on them; ash flakes fall throughout.
WILDFIRE (MEADOW -> WILDFIRE), fire racing through the grass:
  * arrival: geodesic over the MEADOW's materials (what burns): fast through the grass, slower through trees and rock;
    the sky last, as smoke climbing from the horizon;
  * hk: a yellow-white flame line on the front and an orange burn behind it, additive, cooled to embers; the grass just
    ahead scorches brown;
  * lt: embers glowing in the burnt ground; flames lick up along the front, smoke rises behind it.

Writes graphics/EBDX/Battlebacks/transitions/<set>/ and plugins/Prismfall EBDX Bridge/009_Bridge_Transition_Art.rb.
"""
import sys, os, json, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
import scipy.ndimage as ndi
from skimage.graph import MCP_Geometric
from bblib import HD, FOE, PLAYER, arr, img, noise, OUT

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
RB_OUT = os.path.join(ROOT, "plugins", "Prismfall EBDX Bridge", "009_Bridge_Transition_Art.rb")
TR_DIR = os.path.join(OUT, "transitions")
BANDS = 16
RIM = 0.3                                       # leading share of a band that glows white-hot
AW, AH = HD[0] // 2, (HD[1] + 1) // 2          # art grid (2 HD px per art pixel)
WHITE_HOT = (255, 252, 236)


def _art(a):
    """HD array -> art grid (top-left HD pixel of each 2x2 block)."""
    return a[::2, ::2][:AH, :AW]


def _hd(a):
    """art grid -> HD array (nearest, cropped)."""
    return np.repeat(np.repeat(a, 2, 0), 2, 1)[:HD[1], :HD[0]]


def glass_masks():
    import fields_f, fields_g
    m = fields_g._masks(fields_f.desert_base())
    return {k: _art(v) for k, v in m.items() if k in ("sky", "cactus", "rock", "sand", "water")}


def true_sky(m):
    """Only the open sky (connected to the top edge); enclosed bluish pockets (cactus shade, glare) are ground."""
    lbl, n = ndi.label(m["sky"])
    top = set(np.unique(lbl[0])) - {0}
    return np.isin(lbl, list(top))


def arrival(m, impact, seed, land_share=0.8):
    """Arrival time 0..1 on the art grid. Ground: geodesic distance from the impact (water fast, sand slower, rock
    slowest, noisy so the front fingers). Sky: from the nearest ground below it, climbing (the white-fire haze)."""
    sky = true_sky(m)
    n = noise((AW, AH), 6, seed, 3)
    speed = np.full((AH, AW), 0.42, np.float32)                 # sand
    speed[m["water"]] = 1.0                                     # the old flood conducts the flash
    speed[m["rock"]] = 0.26
    speed[m["cactus"]] = 0.3
    speed *= 0.55 + 0.9 * n                                     # fingering
    cost = 1.0 / np.maximum(speed, 0.05)
    cost[sky] = np.inf
    ix, iy = int(impact[0] / 2), int(impact[1] / 2)
    if sky[iy, ix]:
        raise ValueError("impact in the sky")
    mcp = MCP_Geometric(cost, fully_connected=True)
    dist, _ = mcp.find_costs([(iy, ix)])
    land = np.isfinite(dist)
    lmax = np.percentile(dist[land], 97)
    T = np.where(land, dist / lmax * land_share, 0)
    # sky: arrival of the nearest ground pixel + climb, rescaled so the top of the sky arrives at 1.0
    dsky, (ny, nx) = ndi.distance_transform_edt(~land, return_indices=True)
    base = T[ny, nx]
    sn = noise((AW, AH), 12, seed + 7, 2)
    climb = dsky * (0.8 + 0.4 * sn)
    rate = (1.0 - np.percentile(base[~land], 50)) / max(np.percentile(climb[~land], 98), 1)
    Ts = base + climb * rate
    Ts = ndi.gaussian_filter(np.where(land, T, Ts), 3)              # no Voronoi seams in the haze front
    T = np.where(land, T, Ts)
    crack_cost = 1.0 / np.maximum(speed, 0.05) * (0.25 + 3.0 * noise((AW, AH), 2, seed + 11, 2) ** 3)
    crack_cost[sky] = np.inf
    cmcp = MCP_Geometric(crack_cost, fully_connected=True)
    cmcp.find_costs([(iy, ix)])
    return np.clip(T, 0, 1), cmcp, land


def crack_network(m, mcp, T, land, impact, seed, targets=70):
    """Union of cheapest jagged paths from the impact to points spread over the glass (1 art px wide)."""
    rng = np.random.RandomState(seed)
    ok = land & (T > 0.08) & (T < 0.78)
    w = np.where(m["water"], 3.0, 1.0)[ok]
    cand = np.argwhere(ok)
    pick = cand[rng.choice(len(cand), size=min(targets, len(cand)), replace=False, p=w / w.sum())]
    net = np.zeros((AH, AW), bool)
    for (y, x) in pick:
        for (py, px) in mcp.traceback((int(y), int(x))):
            net[py, px] = True
    # keep it a web of hairlines, not a blob: drop the thick hub right at the impact
    ix, iy = int(impact[0] / 2), int(impact[1] / 2)
    yy, xx = np.mgrid[0:AH, 0:AW]
    net &= ((xx - ix) ** 2 + ((yy - iy) * 2.2) ** 2) > 9 ** 2
    return net


def steam_points(m, band, k, rng, per=5):
    """Up to `per` well-spread points (room units) where band k crosses the old water (else any ground)."""
    sel = np.argwhere((band == k) & m["water"])
    if len(sel) < 8:
        sel = np.argwhere((band == k) & ~m["sky"])
    if not len(sel):
        return []
    pts = []
    for _ in range(per * 6):
        y, x = sel[rng.randrange(len(sel))]
        if all((x - px) ** 2 + (y - py) ** 2 > 40 ** 2 for px, py in pts):
            pts.append((x, y))
        if len(pts) >= per:
            break
    return [[round(float(x) * 2 / 2.25, 1), round(float(y) * 2 / 2.25, 1)] for x, y in pts]


def soft_glow(r, col, levels=6):
    s = 2 * r
    ys, xs = np.mgrid[0:s, 0:s].astype(np.float32)
    d = np.sqrt((xs - r + 0.5) ** 2 + (ys - r + 0.5) ** 2) / r
    a = np.clip(1 - d, 0, 1) ** 1.7
    a = np.round(a * levels) / levels
    out = np.zeros((s, s, 4), np.float32)
    out[..., :3] = col
    out[..., 3] = a * 255
    return img(out)


def heat_ring(rx, ry, col, thick=14):
    W, H = 2 * rx + 8, 2 * ry + 8
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xs - W / 2) / rx) ** 2 + ((ys - H / 2) / ry) ** 2)
    a = np.clip(1 - np.abs(d - 1) * thick, 0, 1)
    a = np.round(a * 4) / 4
    out = np.zeros((H, W, 4), np.float32)
    out[..., :3] = col
    out[..., 3] = a * 255
    # pixel-art: 2x2 blocks
    im = img(out).resize((W // 2, H // 2), Image.NEAREST).resize((W // 2 * 2, H // 2 * 2), Image.NEAREST)
    return im


STEAM_PAL = [(250, 255, 252), (228, 242, 236), (200, 222, 214)]
SMOKE_PAL = [(126, 116, 110), (94, 86, 82), (66, 60, 60)]


def puff_sheet(cells=3, w=40, h=30, seed=5, pal=STEAM_PAL):
    """Steam (or smoke) puffs (art px 2x2): soft lumpy cloud, light top, shaded base, translucent rim."""
    rng = random.Random(seed)
    out = Image.new("RGBA", (w * cells, h))
    for c in range(cells):
        aw, ah = w // 2, h // 2
        ys, xs = np.mgrid[0:ah, 0:aw].astype(np.float32)
        v = np.full((ah, aw), -1.0)
        for _ in range(5):
            cx, cy = rng.uniform(aw * 0.3, aw * 0.7), rng.uniform(ah * 0.45, ah * 0.65)
            r = rng.uniform(aw * 0.18, aw * 0.3)
            d2 = ((xs - cx) / r) ** 2 + ((ys - cy) / (r * 0.85)) ** 2
            v = np.where(d2 < 1, np.maximum(v, 0.6 - 0.5 * (ys - cy) / r), v)
        inside = v > -0.5
        band = np.where(v > 0.75, 0, np.where(v > 0.45, 1, 2))
        a = np.zeros((ah, aw, 4), np.float32)
        a[..., :3] = np.array(pal, np.float32)[band]
        edge = inside & ~ndi.binary_erosion(inside)
        a[..., 3] = np.where(inside, np.where(edge, 130, 225), 0)
        cell = img(a).resize((w, h), Image.NEAREST)
        out.alpha_composite(cell, (c * w, 0))
    return out


def build_glass_quench(verbose=True):
    room_p = os.path.join(OUT, "battlebg", "field_glass_dunes_hd.png")
    room = np.asarray(Image.open(room_p).convert("RGBA"))
    m = glass_masks()
    # the room's own amber cooling seams (exact colour the builder paints)
    seams = _art(np.all(room[..., :3] == (255, 176, 70), -1))
    base = os.path.join(TR_DIR, "glass_quench")
    data = {"art": "field_glass_dunes", "bands": BANDS, "impacts": {}, "sheets": {"steam": ["puff", 3]}}
    files = []
    for tag, pt, seed in (("foe", FOE, 901), ("player", PLAYER, 911)):
        T, mcp, land = arrival(m, pt, seed)
        band = np.minimum((T * BANDS).astype(int), BANDS - 1)
        net = crack_network(m, mcp, T, land, pt, seed + 1)
        d = os.path.join(base, tag)
        os.makedirs(d, exist_ok=True)
        rng = random.Random(seed)
        steam = []
        bandhd = _hd(band)
        nethd, seamhd = _hd(net), _hd(seams)
        skyhd = _hd(~land)
        That = _hd(T)
        rimnoise = _hd(noise((AW, AH), 3, seed + 21, 1))
        for k in range(BANDS):
            msk = bandhd == k
            rv = np.where(msk[..., None], room, 0).astype(np.uint8)        # transparent = (0,0,0,0): small PNGs
            rv[..., 3] = np.where(msk, 255, 0)
            Image.fromarray(rv, "RGBA").save(os.path.join(d, "rv%02d.png" % k), optimize=True)
            # heat: ground only. A white-hot rim on the band's leading (outer) edge, a dim amber body behind it
            ground = msk & ~skyhd
            lead = ground & (That >= (k + 1 - RIM) / BANDS) & (rimnoise > 0.25)
            hk = np.zeros(room.shape, np.uint8)
            hk[ground] = (255, 168, 78, 110)
            hk[lead] = WHITE_HOT + (int(255 * (1 - 0.45 * k / (BANDS - 1))),)   # farther fronts glow less
            Image.fromarray(hk, "RGBA").save(os.path.join(d, "hk%02d.png" % k), optimize=True)
            lt = np.zeros(room.shape, np.uint8)
            lt[nethd & msk] = (190, 255, 236, 255)                 # white-cyan hairlines through the glass
            lt[seamhd & msk] = (255, 196, 96, 255)                 # the cooling seams flare amber
            Image.fromarray(lt, "RGBA").save(os.path.join(d, "lt%02d.png" % k), optimize=True)
            files += ["transitions/glass_quench/%s/%s%02d.png" % (tag, kind, k) for kind in ("rv", "hk", "lt")]
            steam.append(steam_points(m, band, k, rng))
        data["impacts"][tag] = {"point": [round(float(pt[0]) / 2.25, 2), round(float(pt[1]) / 2.25, 2)],
                                "points": {"steam": steam}}
        if verbose:
            share = [int((band == k).sum()) for k in range(BANDS)]
            print(tag, "band sizes (art px):", share, "crack px:", int(net.sum()))
    soft_glow(90, WHITE_HOT).save(os.path.join(base, "glow.png"), optimize=True)
    heat_ring(150, 34, (255, 236, 200)).save(os.path.join(base, "ring.png"), optimize=True)
    puff_sheet().save(os.path.join(base, "puff.png"), optimize=True)
    files += ["transitions/glass_quench/glow.png", "transitions/glass_quench/ring.png", "transitions/glass_quench/puff.png"]
    return data, files


#===============================================================================
# Shared helpers for the newer sets
#===============================================================================
def room_hd(name):
    return np.asarray(Image.open(os.path.join(OUT, "battlebg", name + "_hd.png")).convert("RGBA"))


def room_units(x, y):
    """art-grid point -> room coordinates (the Bridge's units)."""
    return [round(float(x) * 2 / 2.25, 1), round(float(y) * 2 / 2.25, 1)]


def spread_points(sel, rng, per, min_d=40):
    """Up to `per` well-spread points (room units) from an argwhere list (art grid)."""
    if not len(sel):
        return []
    pts = []
    for _ in range(per * 8):
        y, x = sel[rng.randrange(len(sel))]
        if all((x - px) ** 2 + (y - py) ** 2 > min_d ** 2 for px, py in pts):
            pts.append((x, y))
        if len(pts) >= per:
            break
    return [room_units(x, y) for x, y in pts]


def top_connected(mask):
    lbl, n = ndi.label(mask)
    top = set(np.unique(lbl[0])) - {0}
    return np.isin(lbl, list(top))


def geodesic_arrival(speed, sky, impact, seed, land_share=0.8, sky_mode="climb", smooth=3):
    """Arrival time 0..1 on the art grid: ground by geodesic distance from the impact through `speed` (noisy), the
    sky last - "climb": up from the nearest ground below it; "roll": down from the top edge to the horizon."""
    cost = 1.0 / np.maximum(speed, 0.05)
    cost[sky] = np.inf
    ix, iy = int(impact[0] / 2), int(impact[1] / 2)
    if sky[iy, ix]:
        raise ValueError("impact in the sky")
    mcp = MCP_Geometric(cost, fully_connected=True)
    dist, _ = mcp.find_costs([(iy, ix)])
    land = np.isfinite(dist)
    lmax = np.percentile(dist[land], 97)
    T = np.where(land, dist / lmax * land_share, 0)
    sn = noise((AW, AH), 12, seed + 7, 2)
    if sky_mode == "climb":
        dsky, (ny, nx) = ndi.distance_transform_edt(~land, return_indices=True)
        base = T[ny, nx]
        climb = dsky * (0.8 + 0.4 * sn)
        rate = (1.0 - np.percentile(base[~land], 50)) / max(np.percentile(climb[~land], 98), 1)
        Ts = base + climb * rate
    else:                                      # roll: the top of the sky first, the horizon last
        ys = np.mgrid[0:AH, 0:AW][0].astype(np.float32)
        hor = np.where(~land, ys, -1).max(axis=0)[None, :]          # lowest sky row per column
        d = ys / np.maximum(hor, 1)
        Ts = 0.22 + 0.72 * d + (sn - 0.5) * 0.16
    Ts = ndi.gaussian_filter(np.where(land, T, Ts), smooth)
    T = np.where(land, T, Ts)
    return np.clip(T, 0, 1), land


def save_band(d, kind, k, a):
    Image.fromarray(a.astype(np.uint8), "RGBA").save(os.path.join(d, "%s%02d.png" % (kind, k)), optimize=True)


def reveal_band(room, msk):
    rv = np.where(msk[..., None], room, 0).astype(np.uint8)        # transparent = (0,0,0,0): small PNGs
    rv[..., 3] = np.where(msk, 255, 0)
    return rv


def sparse_points(mask, density, rng_np):
    """Random art pixels of `mask` (about one per 1/density pixels)."""
    return mask & (rng_np.rand(*mask.shape) < density)


def spray_sheet(cells=3, w=20, h=24, seed=7):
    """Spray bursts (art px 2x2): a fan of droplets thrown up from a breaking wave, white with pale-cyan shadows."""
    rng = random.Random(seed)
    out = Image.new("RGBA", (w * cells, h))
    for c in range(cells):
        aw, ah = w // 2, h // 2
        a = np.zeros((ah, aw, 4), np.float32)
        for _ in range(rng.randint(7, 10)):
            t = rng.random()
            x = int(round(aw / 2 + (rng.random() - 0.5) * aw * (0.3 + 0.7 * t)))
            y = int(round((ah - 2) * (1 - t * 0.9)))
            x, y = min(max(x, 0), aw - 1), min(max(y, 0), ah - 1)
            a[y, x] = (250, 254, 255, 240)
            if y + 1 < ah and rng.random() < 0.6:
                a[y + 1, x] = (190, 228, 240, 200)
        cell = img(a).resize((w, h), Image.NEAREST)
        out.alpha_composite(cell, (c * w, 0))
    return out


def flame_sheet(frames=4, w=36, h=56, seed=3):
    """A cluster of licking flame tongues (art px 2x2), `frames` animation frames side by side: white-yellow cores,
    orange bodies, red rims; each tongue sways and stretches on its own beat, a spark breaks off now and then."""
    rng = random.Random(seed)
    out = Image.new("RGBA", (w * frames, h))
    aw, ah = w // 2, h // 2
    tongues = [(-4.5, 0.62, 3.2, 0.0), (0.0, 1.0, 4.4, 1.7), (4.5, 0.74, 3.4, 3.1)]   # x, height, half-width, phase
    for f in range(frames):
        a = np.zeros((ah, aw, 4), np.float32)
        best = np.full((ah, aw), 9.0)
        tt = np.zeros((ah, aw))
        for (tx, th, tw, ph) in tongues:
            H = (ah - 1) * th * (0.86 + 0.14 * math.sin(f * 1.57 + ph))
            sway = 1.3 * math.sin(f * 1.57 + ph + 0.8)
            for y in range(ah):
                t = (ah - 1 - y) / max(H, 1)
                if t > 1:
                    continue
                half = tw * (1 - t) ** 0.7 * (0.8 + 0.2 * math.sin(t * 3.0 + ph))
                cx = aw / 2 - 0.5 + tx + sway * t ** 1.6
                for x in range(aw):
                    dd = abs(x - cx) / max(half, 0.35)
                    if dd < best[y, x]:
                        best[y, x] = dd
                        tt[y, x] = t
        for y in range(ah):
            for x in range(aw):
                dd, t = best[y, x], tt[y, x]
                if dd > 1:
                    continue
                if dd < 0.38 and t < 0.7:
                    col = (255, 250, 214)
                elif dd < 0.68:
                    col = (255, 206, 72)
                elif dd < 0.9:
                    col = (255, 132, 36)
                else:
                    col = (214, 64, 26)
                a[y, x] = col + (245,)
        for _ in range(f % 2 + 1):                         # sparks breaking off
            sx, sy = rng.randrange(2, aw - 2), rng.randrange(0, max(ah // 3, 1))
            if best[sy, sx] > 1:
                a[sy, sx] = (255, 214, 96, 230)
        out.alpha_composite(img(a).resize((w, h), Image.NEAREST), (f * w, 0))
    return out


def ash_sheet(cells=3):
    """Ash flakes (art px 2x2): tiny grey-white specks."""
    shapes = [[(0, 0)], [(0, 0), (1, 0)], [(0, 0), (0, 1), (1, 1)]]
    cols = [(214, 208, 210), (168, 160, 168), (236, 232, 228)]
    out = Image.new("RGBA", (6 * cells, 6))
    for c in range(cells):
        a = np.zeros((3, 3, 4), np.float32)
        for (x, y) in shapes[c]:
            a[y, x] = cols[c] + (235,)
        out.alpha_composite(img(a).resize((6, 6), Image.NEAREST), (c * 6, 0))
    return out


#===============================================================================
# FLOOD SURGE: DESERT / GLASS_DUNES -> FLOODED_DUNES
#===============================================================================
FOAM = (244, 252, 255)
WET = (58, 70, 76)


def build_flood_surge(verbose=True):
    room = room_hd("field_flooded_dunes")
    m = glass_masks()                         # the flooded room is the same desert base: its flood water is m["water"]
    sky = true_sky(m)
    base = os.path.join(TR_DIR, "flood_surge")
    data = {"art": "field_flooded_dunes", "bands": BANDS, "impacts": {},
            "sheets": {"spray": ["spray", 3]}}
    files = []
    water_edge = m["water"] & ndi.binary_dilation(~m["water"] & ~sky, iterations=4)    # where the surge breaks
    for tag, pt, seed in (("foe", FOE, 701), ("player", PLAYER, 711)):
        n = noise((AW, AH), 10, seed, 3)
        speed = np.full((AH, AW), 0.40, np.float32)              # dune sand: the water climbs it slower
        speed[m["water"]] = 1.0                                  # it races along the low ground first
        speed[m["rock"]] = 0.22
        speed[m["cactus"]] = 0.26
        speed *= 0.6 + 0.8 * n
        T, land = geodesic_arrival(speed, sky, pt, seed, 0.78, "roll", 4)
        band = np.minimum((T * BANDS).astype(int), BANDS - 1)
        d = os.path.join(base, tag)
        os.makedirs(d, exist_ok=True)
        rng = random.Random(seed)
        rng_np = np.random.RandomState(seed + 3)
        bandhd, That, skyhd = _hd(band), _hd(T), _hd(~land)
        waterhd = _hd(m["water"])
        rimnoise = _hd(noise((AW, AH), 3, seed + 21, 1))
        glints = _hd(sparse_points(m["water"], 1 / 240.0, rng_np))
        spray = []
        for k in range(BANDS):
            msk = bandhd == k
            save_band(d, "rv", k, reveal_band(room, msk))
            # front: foam on the water's leading edge, a dark wet line on sand and rock; a faint sheen / wet body
            ground = msk & ~skyhd
            lead = ground & (That >= (k + 1 - 0.35) / BANDS) & (rimnoise > 0.2)
            hk = np.zeros(room.shape, np.uint8)
            hk[ground & waterhd] = (205, 238, 245, 70)
            hk[ground & ~waterhd] = WET + (70,)
            hk[lead & waterhd] = FOAM + (int(235 * (1 - 0.3 * k / (BANDS - 1))),)
            hk[lead & ~waterhd] = WET + (105,)
            save_band(d, "hk", k, hk)
            lt = np.zeros(room.shape, np.uint8)
            g = glints & msk
            lt[g] = (255, 255, 255, 255)
            arms = (np.roll(g, 2, 0) | np.roll(g, -2, 0) | np.roll(g, 2, 1) | np.roll(g, -2, 1)) & ~g & msk
            lt[arms] = (120, 190, 230, 140)
            save_band(d, "lt", k, lt)
            files += ["transitions/flood_surge/%s/%s%02d.png" % (tag, kind, k) for kind in ("rv", "hk", "lt")]
            sel = np.argwhere((band == k) & water_edge)
            if len(sel) < 8:
                sel = np.argwhere((band == k) & m["water"])
            spray.append(spread_points(sel, rng, 4, 36))
        data["impacts"][tag] = {"point": [round(float(pt[0]) / 2.25, 2), round(float(pt[1]) / 2.25, 2)],
                                "points": {"spray": spray}}
        if verbose:
            print("flood_surge", tag, "band sizes:", [int((band == k).sum()) for k in range(BANDS)])
    soft_glow(80, (214, 242, 255)).save(os.path.join(base, "glow.png"), optimize=True)
    heat_ring(150, 34, FOAM, thick=8).save(os.path.join(base, "ring.png"), optimize=True)
    spray_sheet().save(os.path.join(base, "spray.png"), optimize=True)
    files += ["transitions/flood_surge/" + f for f in ("glow.png", "ring.png", "spray.png")]
    return data, files


#===============================================================================
# ASH QUENCH: VOLCANIC -> ASHEN_WASTE (Cinderglass)
#===============================================================================
def build_ash_quench(verbose=True):
    room = room_hd("field_ashen_waste")
    old = room_hd("field_volcanic")
    o = old[::2, ::2][:AH, :AW].astype(int)
    lava = (o[..., 0] > 180) & (o[..., 0] - o[..., 2] > 120) & (o[..., 1] > 50)
    lava_hd = _hd(lava)
    a = room.astype(int)
    seams = (a[..., 0] > 150) & (a[..., 1] > 60) & (a[..., 2] < 110) & (a[..., 0] - a[..., 2] > 100)
    base = os.path.join(TR_DIR, "ash_quench")
    data = {"art": "field_ashen_waste", "bands": BANDS, "impacts": {},
            "sheets": {"steam": ["puff", 3], "ash": ["ash", 3]}}
    files = []
    ys, xs = np.mgrid[0:AH, 0:AW].astype(np.float32)
    for tag, pt, seed in (("foe", FOE, 601), ("player", PLAYER, 611)):
        ix, iy = pt[0] / 2, pt[1] / 2
        # the ash veil: from the cave roof down, and out from where the water hit, in soft uneven drifts
        vert = np.clip((ys - 30) / (290 - 30), 0, 1)
        rad = np.sqrt((xs - ix) ** 2 + ((ys - iy) * 1.6) ** 2)
        rad = np.clip(rad / np.percentile(rad, 97), 0, 1)
        patch = noise((AW, AH), 9, seed + 5, 2)
        A = 0.58 * vert + 0.42 * rad + 0.26 * (patch - 0.5)
        A = ndi.gaussian_filter(A, 1.5)
        A = (A - A.min()) / (A.max() - A.min())
        # the lava's quench: along the lava from the impact (rock slow), never before the ash has settled there
        speed = np.where(lava, 1.0, 0.3).astype(np.float32) * (0.7 + 0.6 * noise((AW, AH), 6, seed + 9, 2))
        mcp = MCP_Geometric(1.0 / speed, fully_connected=True)
        dist, _ = mcp.find_costs([(int(iy), int(ix))])
        Qg = dist / np.percentile(dist[lava], 95) * 0.8 if lava.any() else dist * 0
        Q = np.clip(np.maximum(Qg, A + 0.07), 0, 1)
        bandA = np.minimum((A * BANDS).astype(int), BANDS - 1)
        bandQ = np.minimum((Q * BANDS).astype(int), BANDS - 1)
        d = os.path.join(base, tag)
        os.makedirs(d, exist_ok=True)
        rng = random.Random(seed)
        bandAhd, bandQhd = _hd(bandA), _hd(bandQ)
        steam = []
        for k in range(BANDS):
            msk = bandAhd == k
            save_band(d, "rv", k, reveal_band(room, msk))
            # the old lava of this quench band, exactly as the Volcanic room paints it (held over the ash until then)
            hk = np.zeros(room.shape, np.uint8)
            q = (bandQhd == k) & lava_hd
            hk[q] = old[q]
            save_band(d, "hk", k, hk)
            # the Cinderglass room's own seams flare as the ash settles on them
            lt = np.zeros(room.shape, np.uint8)
            lt[seams & msk] = (255, 170, 80, 255)
            save_band(d, "lt", k, lt)
            files += ["transitions/ash_quench/%s/%s%02d.png" % (tag, kind, k) for kind in ("rv", "hk", "lt")]
            steam.append(spread_points(np.argwhere((bandQ == k) & lava), rng, 3, 40))
        data["impacts"][tag] = {"point": [round(float(pt[0]) / 2.25, 2), round(float(pt[1]) / 2.25, 2)],
                                "points": {"steam": steam}}
        if verbose:
            print("ash_quench", tag, "veil bands:", [int((bandA == k).sum()) for k in range(BANDS)],
                  "lava per quench band:", [int(((bandQ == k) & lava).sum()) for k in range(BANDS)])
    soft_glow(80, (236, 232, 224)).save(os.path.join(base, "glow.png"), optimize=True)
    heat_ring(150, 34, (214, 208, 204), thick=10).save(os.path.join(base, "ring.png"), optimize=True)
    puff_sheet().save(os.path.join(base, "puff.png"), optimize=True)
    ash_sheet().save(os.path.join(base, "ash.png"), optimize=True)
    files += ["transitions/ash_quench/" + f for f in ("glow.png", "ring.png", "puff.png", "ash.png")]
    return data, files


#===============================================================================
# WILDFIRE: MEADOW -> WILDFIRE
#===============================================================================
FLAME_RIM = (255, 216, 112)
BURN = (255, 96, 24)


def meadow_masks():
    a = room_hd("field_meadow")[::2, ::2][:AH, :AW].astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    sky = top_connected(b > r + 18)
    green = (g > r + 12) & (g > b + 8) & ~sky
    rock = (np.abs(r - g) < 28) & (np.abs(g - b) < 34) & ~sky & ~green
    ys = np.mgrid[0:AH, 0:AW][0]
    trees = green & (ys < 150)                  # the oak's crown and the far copses (HD y < 300)
    return dict(sky=sky, grass=green & ~trees, trees=trees, rock=rock)


def build_wildfire(verbose=True):
    room = room_hd("field_wildfire")
    m = meadow_masks()
    base = os.path.join(TR_DIR, "wildfire")
    data = {"art": "field_wildfire", "bands": BANDS, "impacts": {},
            "sheets": {"flame": ["flame", 4], "smoke": ["smoke", 3]}}
    files = []
    for tag, pt, seed in (("foe", FOE, 501), ("player", PLAYER, 511)):
        n = noise((AW, AH), 4, seed, 3)
        nc = noise((AW, AH), 18, seed + 1, 2)
        speed = np.full((AH, AW), 0.45, np.float32)              # bare patches, flowers' stems, trunks
        speed[m["grass"]] = 1.0                                  # the fire races through the grass
        speed[m["trees"]] = 0.5
        speed[m["rock"]] = 0.25
        speed *= (0.15 + 1.4 * nc) * (0.6 + 0.8 * n)            # ragged lobes and fingers, not rings
        T, land = geodesic_arrival(speed, m["sky"], pt, seed, 0.8, "climb", 3)
        band = np.minimum((T * BANDS).astype(int), BANDS - 1)
        d = os.path.join(base, tag)
        os.makedirs(d, exist_ok=True)
        rng = random.Random(seed)
        rng_np = np.random.RandomState(seed + 3)
        bandhd, That, skyhd = _hd(band), _hd(T), _hd(~land)
        rimnoise = _hd(noise((AW, AH), 2, seed + 21, 1))
        embers = _hd(sparse_points(land, 1 / 55.0, rng_np))
        hot = _hd(rng_np.rand(AH, AW) < 0.4)
        flames, smoke = [], []
        for k in range(BANDS):
            msk = bandhd == k
            save_band(d, "rv", k, reveal_band(room, msk))
            ground = msk & ~skyhd
            lead = ground & (That >= (k + 1 - 0.24) / BANDS) & (rimnoise > 0.34)
            hk = np.zeros(room.shape, np.uint8)
            hk[ground] = BURN + (92,)
            hk[lead] = FLAME_RIM + (int(255 * (1 - 0.35 * k / (BANDS - 1))),)
            save_band(d, "hk", k, hk)
            lt = np.zeros(room.shape, np.uint8)
            e = embers & ground
            lt[e & hot] = (255, 168, 60, 255)
            lt[e & ~hot] = (255, 88, 30, 230)
            save_band(d, "lt", k, lt)
            files += ["transitions/wildfire/%s/%s%02d.png" % (tag, kind, k) for kind in ("rv", "hk", "lt")]
            flames.append(spread_points(np.argwhere((band == k) & land & ~m["rock"]), rng, 4, 44))
            smoke.append(spread_points(np.argwhere((band == k) & (~land | m["trees"])), rng, 3, 50))
        data["impacts"][tag] = {"point": [round(float(pt[0]) / 2.25, 2), round(float(pt[1]) / 2.25, 2)],
                                "points": {"flame": flames, "smoke": smoke}}
        if verbose:
            print("wildfire", tag, "band sizes:", [int((band == k).sum()) for k in range(BANDS)])
    soft_glow(90, (255, 196, 104)).save(os.path.join(base, "glow.png"), optimize=True)
    heat_ring(150, 34, (255, 168, 80)).save(os.path.join(base, "ring.png"), optimize=True)
    flame_sheet().save(os.path.join(base, "flame.png"), optimize=True)
    puff_sheet(seed=9, pal=SMOKE_PAL).save(os.path.join(base, "smoke.png"), optimize=True)
    files += ["transitions/wildfire/" + f for f in ("glow.png", "ring.png", "flame.png", "smoke.png")]
    return data, files


#===============================================================================
# Output
#===============================================================================
def write_ruby(staged):
    from rubygen import rb, S
    lines = [
        "#===============================================================================",
        "# Prismfall EBDX Bridge - GENERATED staged-transition data. Do not edit by hand:",
        "# rebuild with `python3 -I art/battlebacks/transitions.py`.",
        "# STAGED_ART[:name] = { :art (the new room the bands were cut from), :dir, :bands,",
        "#   :sheets => { particle kind => [sheet image, cells] },",
        "#   :impacts => { :foe/:player => { :point [room x, y], :points => { kind => [per band: [[x, y], ...]] } } } }",
        "# Runtime: 008_Bridge_Transitions.rb. Timing, colours and particle rates: STAGED_TRANSITIONS (001).",
        "#===============================================================================",
        "module PrismfallEBDX",
        "  STAGED_ART = {",
    ]
    for name in SETS:
        d = staged[name]
        imp = {S(k): {S("point"): v["point"], S("points"): {S(pk): pv for pk, pv in v["points"].items()}}
               for k, v in d["impacts"].items()}
        spec = {S("art"): d["art"], S("dir"): "Graphics/EBDX/Battlebacks/transitions/" + name + "/",
                S("bands"): d["bands"], S("sheets"): {S(k): v for k, v in d["sheets"].items()}, S("impacts"): imp}
        lines.append("    :%s => %s," % (name, rb(spec, 2)))
    lines += ["  }", "end", ""]
    open(RB_OUT, "w", encoding="utf-8").write("\n".join(lines))
    print("wrote", RB_OUT)


SETS = {"glass_quench": build_glass_quench, "flood_surge": build_flood_surge, "ash_quench": build_ash_quench,
        "wildfire": build_wildfire}
# the rooms each set is cut from (build_backdrops.py rebuilds a set when it rebuilds one of these)
SET_ROOMS = {"glass_quench": ("GLASS_DUNES",), "flood_surge": ("FLOODED_DUNES",),
             "ash_quench": ("VOLCANIC", "ASHEN_WASTE"), "wildfire": ("MEADOW", "WILDFIRE")}
CREDIT = {
    "glass_quench": ("TRANSITION_GLASS_QUENCH", "AVEON", "the GLASS_DUNES room's own pixels, cut into reveal bands",
                     "flood/desert -> glass staged transition: arrival-time bands from the impact, white-hot "
                     "front, crackle of light, steam puffs, impact glow and heat ring"),
    "flood_surge": ("TRANSITION_FLOOD_SURGE", "AVEON", "the FLOODED_DUNES room's own pixels, cut into reveal bands",
                    "desert/glass -> flood staged transition: arrival-time bands from the impact, foam crest and wet "
                    "line, wet-sand shadow, sun glints, spray bursts, splash glow and ring"),
    "ash_quench": ("TRANSITION_ASH_QUENCH", "REJ", "the ASHEN_WASTE (Cinderglass) room's own pixels cut into ash-veil "
                   "bands, and the VOLCANIC room's lava held and cooled per band",
                   "volcanic -> cinderglass staged transition: settling ash veil, lava glow dying from the impact, "
                   "steam puffs, falling ash, flaring seams, steam flash and ring"),
    "wildfire": ("TRANSITION_WILDFIRE", "REJ", "the WILDFIRE room's own pixels, cut into reveal bands",
                 "meadow -> wildfire staged transition: arrival-time bands through the meadow's grass, flame line and "
                 "burn, scorch ahead, embers, licking flames, smoke, fire glow and heat ring"),
}


def build(names=None):
    names = [n for n in (names or SETS) if n in SETS]
    staged, all_files = {}, {}
    for name in SETS:                      # 009 lists every set, so every set's data is needed (deterministic)
        data, files = SETS[name](verbose=name in names)
        staged[name] = data
        all_files[name] = files
    write_ruby(staged)
    # credits rows (docs/CREDITS.md backdrop table is generated from origins.json)
    import build_backdrops as B
    import fields_a, fields_f
    ORIG = B.ORIGINS
    origins = json.load(open(ORIG)) if os.path.exists(ORIG) else {}
    src = {"AVEON": fields_f.AVEON, "REJ": fields_a.REJ}
    for name in SETS:
        key, who, what, own = CREDIT[name]
        rows = [[src[who], what], [fields_a.OWN, own]]
        origins[key] = {"sources": rows, "files": sorted(all_files[name])}
    json.dump(origins, open(ORIG, "w"), indent=1, sort_keys=True)
    B.write_credits(origins)


if __name__ == "__main__":
    build([a.lower() for a in sys.argv[1:]] or None)
