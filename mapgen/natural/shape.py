"""natural/shape.py - masks: clumps, growing, rounding, noise, and the 48 autotile shapes."""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if HERE not in sys.path: sys.path.insert(0, HERE)
from terrain import NB2AUTO
from scipy import ndimage as ND

N4 = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool); N8 = np.ones((3, 3), bool)
_A = np.array([NB2AUTO[i] for i in range(256)])
_BITS = ((0, -1, 1), (1, -1, 2), (1, 0, 4), (1, 1, 8), (0, 1, 16), (-1, 1, 32), (-1, 0, 64), (-1, -1, 128))


def comps(m, conn=4):
    lab, n = ND.label(m, N8 if conn == 8 else N4)
    return [np.argwhere(lab == i + 1) for i in range(n)] if n < 60 else _comps_fast(lab, n)


def _comps_fast(lab, n):
    idx = np.argwhere(lab > 0); v = lab[idx[:, 0], idx[:, 1]]; o = np.argsort(v, kind='stable'); idx, v = idx[o], v[o]
    cut = np.flatnonzero(np.diff(v)) + 1
    return np.split(idx, cut)


def grow(m, r=1, conn=8): return ND.binary_dilation(m, N8 if conn == 8 else N4, iterations=r) if r > 0 else m.copy()
def shrink(m, r=1, conn=8, edge=True): return ND.binary_erosion(m, N8 if conn == 8 else N4, iterations=r, border_value=1 if edge else 0) if r > 0 else m.copy()


def shapes(m, edge=True):
    """the autotile shape (0-47) of every cell of mask m; the map's edge joins"""
    p = np.pad(m, 1, constant_values=edge); H, W = m.shape; b = np.zeros((H, W), int)
    for dx, dy, bit in _BITS: b |= p[1 + dy:1 + dy + H, 1 + dx:1 + dx + W] * bit
    return _A[b]


def fbm(H, W, seed, scale, octaves=2):
    """smooth noise in 0..1, about 0.5 on average"""
    rng = np.random.RandomState(seed & 0x7fffffff); out = np.zeros((H, W)); amp, tot = 1.0, 0.0
    for o in range(octaves):
        s = max(1.5, scale / (2 ** o)); gh, gw = int(H / s) + 4, int(W / s) + 4
        g = rng.rand(gh, gw); y = np.arange(H) / s + 1; x = np.arange(W) / s + 1
        yi, xi = y.astype(int), x.astype(int); fy, fx = y - yi, x - xi
        fy, fx = fy * fy * (3 - 2 * fy), fx * fx * (3 - 2 * fx)
        a = g[yi][:, xi] * (1 - fx) + g[yi][:, xi + 1] * fx; b = g[yi + 1][:, xi] * (1 - fx) + g[yi + 1][:, xi + 1] * fx
        out += amp * (a * (1 - fy)[:, None] + b * fy[:, None]); tot += amp; amp *= 0.5
    out /= tot; lo, hi = np.percentile(out, (2, 98)); return np.clip((out - lo) / (hi - lo + 1e-9), 0, 1)


def smooth(m, n=1, keep=None, allow=None, hi=5, lo=3):
    """majority rounding: no one-cell spurs or notches.  keep: cells that stay; allow: cells it may grow into"""
    m = m.copy()
    for _ in range(n):
        p = np.pad(m, 1, mode='edge').astype(int); H, W = m.shape
        c = sum(p[1 + dy:1 + dy + H, 1 + dx:1 + dx + W] for dy in (-1, 0, 1) for dx in (-1, 0, 1)) - m
        g = ~m & (c >= hi); 
        if allow is not None: g &= allow
        s = m & (c <= lo)
        if keep is not None: s &= ~keep
        m = (m | g) & ~s
    return m


def dist(m):
    """how far (steps, diagonals count 1.4) every cell is from the mask"""
    return ND.distance_transform_edt(~m) if m.any() else np.full(m.shape, 1e9)
