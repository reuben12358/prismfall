#!/usr/bin/env python3
"""mapgen/layouts/side_caves_v2.py — Prismfall v2 Bespoke Craft Overhaul for 5 Handed-Off Optional Side Caves.

Redraws the 5 procedural optional side caves handed off in REVIEW 40 into hand-crafted
B2W2 / Rejuvenation V14 multi-tier dungeons while keeping 100% of every mechanical contract intact
(exact map IDs, dimensions, parent links, BGM/BGS/field/tone/fog/metadata/tileset, exact arrival
& `OA way out` coordinates/scripts, and exact 3 `OA item 1/2/3` item IDs):

  1. 719 Yesterday's Road Dusk Hole      (30x26, TS 57, :CRYSTAL_CAVERN, off 772)
  2. 727 Vertebrae Sunken Cellar         (30x30, TS 57, :DESERT,         off 773)
  3. 729 Yesterday's Road Gloam Cut      (38x34, TS 57, :CRYSTAL_CAVERN, off 772)
  4. 875 Gloamwood Burrow                (38x26, TS 57, :CAVE,           off 860)
  5. 876 Wyrmscar Rift Ember Den         (30x34, TS 61, :VOLCANIC,       off 864)

Automated Round 2 Visual-Integrity Gates enforced inside every build:
  - Bridges & stepping stones paint BEFORE props (0 decapitated / clobbered props)
  - Hard assertion: 0 cliff-overwriting props, 0 bridge-overlapping props, 0 prop-on-prop overlaps
  - Hard assertion: 0 props seated on liquid/pit/mass (all prop bases strictly on dry walkable floor)
  - Hard assertion: 0 exposed 0- or 1-neighbor liquid slivers/pimples after cliff/bridge masking
  - Hard assertion: 0 unreachable walkable floor tiles (100% full directional BFS reachability)
  - Hard assertion: 100% wall-lamp mounting (strict `('row', 1)` verification)
  - Hard assertion: TS 61 Magma bridge & cliff-over-magma overhang shadows (0 passability diffs)
  - Material-aware decal scatter & biome-matched south-exit thresholds on all 5 caves

Usage:
    /usr/bin/python3 -I mapgen/layouts/side_caves_v2.py [--compile] [--proof /tmp/qa_5_side_caves.jpg]
"""
from collections import deque
import os
import random
import sys

import numpy as np
import yaml
from PIL import Image, ImageDraw

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
ROOT = os.path.dirname(HERE)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import rkit as K
from rkit import P1, STAMPS
from cavekit import Cave, FLOOR, TER, PIT, MASS
import rcompose as RC
import render as R
import passguard as PG
import depthkit as DK
import build as B
import rmarshal as M
from terrain import vnoise
from reboot_new_maps import write_spec_and_raw, fix_autotiles_single_layer

TID_CAVE = 57
TID_FORGE = 61

# Register clean Prismfall v2 3- and 4-row natural cave & ruin cliff kits
for _base, _rows, _name, _vines in (
    ('cvS', 4, 'cvS4_sc', None),
    ('cvL', 4, 'cvL4_sc', None),
    ('cvE', 4, 'cvE4_sc', None),
    ('gdc', 4, 'gdc4_sc', None),
    ('cvT', 3, 'cvT3_sc', None),
    ('rw',  3, 'rw3_moss_sc', 'keep'),
    ('rw',  3, 'rw3_dry_sc',  'none'),
):
    if _name not in K.KITS and _base in K.KITS:
        kd = DK.extend_cliff_rows(_base, total_rows=_rows, register_as=_name)
        if _vines == 'none':
            kd['vines'] = None


# =============================================================================
# Bespoke CraftCave Builder (TS 57 & TS 61)
# =============================================================================
class CraftCave(Cave):
    """Hand-crafted multi-tier cavern builder supporting mixed 3/4-row wall kits,
    multi-pool autotiles, organic value-separated floor zones, waterfalls, bridges,
    stepping stones, south-exit thresholds, strict prop validation, liquid-sliver
    pruning, and clean depthkit AO shadow integration (zero double-shadowing!)."""

    def __init__(self, W, H, base_p, seed, pool='Cave Pool', tid=TID_CAVE,
                 wall_kit=None, ter_kit=None, stairs='auto'):
        super().__init__(W, H, base_p, seed, pool=pool, tid=tid)
        wk = wall_kit or ('cv' + base_p)
        tk = ter_kit or wk
        self.kit = {'default': wk, TER: tk}
        if tid == TID_FORGE:
            self.auto = {
                'w': ('Magma', 'pf'),
                'p': ('Cave Pool', 'pf'),
                'W': ('Sea deep', 'rejuvenation'),
            }
            self.JOIN = dict(K.RMap.JOIN, w='w', p='p', W='W')
            self.AUTO_Z = dict(K.RMap.AUTO_Z, w=0, p=0, W=0)
        else:
            self.auto = {
                'w': ('Cave Pool', 'pf'),
                's': ('Sea Cave', 'pf'),
                'q': ('Salt Lake', 'pf'),
                'W': ('Sea deep', 'rejuvenation'),
            }
            self.JOIN = dict(K.RMap.JOIN, w='w', s='s', q='q', W='W')
            self.AUTO_Z = dict(K.RMap.AUTO_Z, w=0, s=0, q=0, W=0)
        if stairs == 'stone':
            self.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
        elif stairs == 'timber':
            self.STAIRS = (P1('tb_stair_l'), P1('tb_stair_m'), P1('tb_stair_r'))
        elif stairs in ('S', 'L', 'E'):
            self.STAIRS = tuple(P1(f'{stairs}_stair{e}') for e in 'lmr')
        else:
            self.STAIRS = tuple(P1(f'{base_p}_stair{e}') for e in 'lmr')

        self.floor_zones = []
        self.bridges_plan = []
        self.stepping_plan = []
        self.props_plan = []
        self.braziers = []
        self.bridge_rects = []
        self.prop_shadow_pts = []
        self.waterfalls = []
        self.exit_threshold = None

        self.bridge_mask = np.zeros((H, W), bool)
        self.wf_mask = np.zeros((H, W), bool)
        self.stair_mask = np.zeros((H, W), bool)
        self.prop_base_mask = np.zeros((H, W), bool)
        self.prop_l1_mask = np.zeros((H, W), bool)
        self.prop_l2_mask = np.zeros((H, W), bool)
        self.prop_any_mask = np.zeros((H, W), bool)

    def shadows(self):
        # Handled cleanly by depthkit.apply_cast_shadows() after RC.resolve.
        pass

    def floor_zone(self, x0, y0, x1, y1, style, only_ht=None, mask_fn=None):
        self.floor_zones.append((x0, y0, x1, y1, style, only_ht, mask_fn))

    def carve_organic_mass(self, cells):
        for x, y in cells:
            if self.inb(x, y):
                self.cls[y, x] = 'x'
                self.ht[y, x] = MASS

    def clear_nubs(self):
        """Remove 1-tile isolated mass spurs or narrow 1-tile protruding mass teeth."""
        self.tidy(passes=3)
        for _ in range(2):
            m = (self.cls == 'x')
            for y in range(2, self.H - 3):
                for x in range(3, self.W - 3):
                    if m[y, x]:
                        n_open = sum(1 for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if self.cls[y + dy, x + dx] != 'x')
                        if n_open >= 3:
                            nb = [(self.cls[y + dy, x + dx], self.ht[y + dy, x + dx])
                                  for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)) if self.cls[y + dy, x + dx] != 'x']
                            if nb:
                                self.cls[y, x], self.ht[y, x] = nb[0]

    def add_bridge(self, x0, y0, x1, y1, style='sb_v', record_shadow=True):
        """Schedule a bespoke bridge to be painted BEFORE props (guarantees 0 decapitated props!)."""
        self.bridges_plan.append((x0, y0, x1, y1, style, record_shadow))
        for y in range(max(0, y0), min(self.H, y1 + 1)):
            for x in range(max(0, x0), min(self.W, x1 + 1)):
                self.bridge_mask[y, x] = True

    def add_stepping_stones(self, pts):
        """Schedule stepping stones on water to be painted BEFORE props."""
        self.stepping_plan.extend(pts)

    def set_exit_threshold(self, ex, ey, style='stone_glow'):
        """Mark the south cave mouth `(ex, ey)` with unmistakable biome-matched visual signposting."""
        self.exit_threshold = (ex, ey, style)

    def prune_liquid_slivers(self, liquid_chars='wsq', protect=(), respect_cliffs=False):
        """Iteratively prune any exposed liquid cell with < 2 orthogonal same-liquid neighbors.
        Prevents jagged 1-tile water/magma slivers and 0-neighbor isolated holes."""
        prot = set(protect)
        step_set = set(self.stepping_plan)
        for _ in range(12):
            changed = False
            # Determine which cells are actually exposed liquid
            exp = np.zeros((self.H, self.W), bool)
            for y in range(self.H):
                for x in range(self.W):
                    if self.cls[y, x] not in liquid_chars:
                        continue
                    if respect_cliffs and (self.cliff[y, x] or self.bridge_mask[y, x] or self.wf_mask[y, x]):
                        continue
                    if (x, y) in step_set:
                        continue
                    exp[y, x] = True
            for y in range(self.H):
                for x in range(self.W):
                    if not exp[y, x] or (x, y) in prot:
                        continue
                    c = self.cls[y, x]
                    h = self.ht[y, x]
                    nb = 0
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nx, ny = x + dx, y + dy
                        if self.inb(nx, ny) and exp[ny, nx] and self.cls[ny, nx] == c and self.ht[ny, nx] == h:
                            nb += 1
                    if nb < 2:
                        self.cls[y, x] = '.'
                        changed = True
            if not changed:
                break

    def put_prop(self, name, x, y, top_rows=None, solid=True, shadow=False, allow_keep_clear=False):
        self.props_plan.append((name, x, y, top_rows, solid, shadow, allow_keep_clear))

    def put_brazier(self, bx, by):
        self.props_plan.append(('fw_brazier', bx, by, 1, True, True, False))
        self.braziers.append((bx, by))

    def add_waterfall(self, x0, x1, y_crest, y_bot):
        self.waterfalls.append((x0, x1, y_crest, y_bot))
        for y in range(y_crest, y_bot + 1):
            for x in range(x0, x1 + 1):
                if self.inb(x, y):
                    self.wf_mask[y, x] = True

    def _paint_bridges(self):
        for x0, y0, x1, y1, style, record_shadow in self.bridges_plan:
            for y in range(y0, y1 + 1):
                for x in range(x0, x1 + 1):
                    if not self.inb(x, y):
                        continue
                    if style == 'bw_v':
                        self.L[0, y, x] = P1('bw_v')
                    elif style == 'bw_h':
                        self.L[0, y, x] = P1('bw_h')
                    elif style == 'crystal_causeway':
                        # Framed carved-stone parapet causeway with glowing crystal center inlay!
                        cx = (x0 + x1) // 2
                        if x == x0:
                            t = P1('sb_w')
                        elif x == x1:
                            t = P1('sb_e')
                        elif x == cx:
                            t = P1('gd_ford_v')
                        else:
                            t = P1('sb_m')
                        self.L[0, y, x] = t
                    elif style == 'stone_h':
                        self.L[0, y, x] = P1('sb_m')
                    elif style == 'sb_v':
                        t = P1('sb_w') if x == x0 else (P1('sb_e') if x == x1 else P1('sb_m'))
                        self.L[0, y, x] = t
                    elif style == 'grate':
                        t = P1('lm_grate_off') if (x == x0 or x == x1 or y == y0 or y == y1) else P1('lm_grate')
                        self.L[0, y, x] = t
                    self.L[1, y, x] = 0
                    self.L[2, y, x] = 0
                    self.cls[y, x] = '.'
                    self.ht[y, x] = max(FLOOR, int(self.ht[y, x]))
                    self.taken[y, x] = True
            if record_shadow:
                self.bridge_rects.append((x0, y0, x1 - x0 + 1, y1 - y0 + 1))

    def _paint_stepping_stones(self):
        for idx, (x, y) in enumerate(self.stepping_plan):
            if self.inb(x, y):
                assert self.cls[y, x] in ('w', 's', 'q'), f'Stepping stone at {(x, y)} not on liquid (cls={self.cls[y, x]!r})!'
                self.L[1, y, x] = P1('pf_stepstone0' if idx % 2 == 0 else 'pf_stepstone1')
                self.L[2, y, x] = 0
                self.taken[y, x] = True

    def _paint_exit_threshold(self):
        if not self.exit_threshold:
            return
        ex, ey, style = self.exit_threshold
        if style == 'stone_glow':
            # Carved stone curb-framed threshold: sb_w | sb_m (+ sheen) | sb_e
            self.L[0, ey, ex - 1] = P1('sb_w')
            self.L[0, ey, ex]     = P1('sb_m')
            self.L[0, ey, ex + 1] = P1('sb_e')
            for xx in (ex - 1, ex, ex + 1):
                self.L[1, ey, xx] = 0
                self.L[2, ey, xx] = 0
                self.taken[ey, xx] = True
            self.L[2, ey, ex] = P1('gd_sheen0')
        elif style == 'cellar_threshold':
            # Ground-level carved stone curb threshold framing cellar exit (L2==0 on arrival!)
            self.L[0, ey, ex - 1] = P1('sb_w')
            self.L[0, ey, ex]     = P1('sb_m')
            self.L[0, ey, ex + 1] = P1('sb_e')
            for xx in (ex - 1, ex, ex + 1):
                self.L[1, ey, xx] = 0
                self.L[2, ey, xx] = 0
                self.taken[ey, xx] = True
        elif style == 'burrow_threshold':
            # Ground-level mossy stone curbs flanking rustic timber plank exit doorstep (L2==0 on arrival!)
            self.L[0, ey, ex - 1] = P1('sb_w')
            self.L[0, ey, ex]     = P1('bw_v')
            self.L[0, ey, ex + 1] = P1('sb_e')
            for xx in (ex - 1, ex, ex + 1):
                self.L[1, ey, xx] = 0
                self.L[2, ey, xx] = 0
                self.taken[ey, xx] = True
        elif style == 'forged_grate':
            # Carved basalt curbs flanking forged volcanic grate + glowing ember threshold
            self.L[0, ey, ex - 1] = P1('sb_w')
            self.L[0, ey, ex]     = P1('lm_grate')
            self.L[0, ey, ex + 1] = P1('sb_e')
            for xx in (ex - 1, ex, ex + 1):
                self.L[1, ey, xx] = 0
                self.L[2, ey, xx] = 0
                self.taken[ey, xx] = True
            self.L[2, ey, ex] = P1('wr_ember0')

    def _apply_stamp_checked(self, name, x, y, top_rows, solid, shadow, allow_keep_clear):
        st = STAMPS[name]
        w, h = st['w'], st['h']
        if top_rows is None:
            top_rows = max(0, h - 1)
        for dy in range(h):
            for dx in range(w):
                xx, yy = x + dx, y + dy
                if not self.inb(xx, yy):
                    raise ValueError(f'Prop {name} at {(x, y)} out of bounds at {(xx, yy)}!')
                t1 = int(st['layers'][1][dy][dx])
                t2 = int(st['layers'][2][dy][dx])
                has_tile = bool(t1 or t2)
                is_base = (dy >= top_rows) and has_tile
                if is_base:
                    if self.cls[yy, xx] != '.':
                        raise ValueError(f'Prop {name} at {(x, y)} base cell {(xx, yy)} on non-floor cls={self.cls[yy, xx]!r}!')
                    if self.cliff[yy, xx]:
                        pc = getattr(self, 'pieces', {}).get((xx, yy))
                        raise ValueError(f'Prop {name} at {(x, y)} base cell {(xx, yy)} overwrites cliff piece {pc}!')
                    if self.bridge_mask[yy, xx]:
                        raise ValueError(f'Prop {name} at {(x, y)} base cell {(xx, yy)} overlaps bridge!')
                    if self.wf_mask[yy, xx]:
                        raise ValueError(f'Prop {name} at {(x, y)} base cell {(xx, yy)} overlaps waterfall!')
                    if self.stair_mask[yy, xx]:
                        raise ValueError(f'Prop {name} at {(x, y)} base cell {(xx, yy)} overlaps stairs!')
                    if self.prop_base_mask[yy, xx]:
                        raise ValueError(f'Prop {name} at {(x, y)} base cell {(xx, yy)} collides with another prop base!')
                    if solid and not allow_keep_clear and (xx, yy) in self.keep_clear:
                        raise ValueError(f'Prop {name} at {(x, y)} solid base cell {(xx, yy)} hits keep_clear!')
                if has_tile:
                    if self.bridge_mask[yy, xx]:
                        raise ValueError(f'Prop {name} at {(x, y)} cell {(xx, yy)} overlaps bridge!')
                    if self.wf_mask[yy, xx]:
                        raise ValueError(f'Prop {name} at {(x, y)} cell {(xx, yy)} overlaps waterfall!')
                    if self.stair_mask[yy, xx]:
                        raise ValueError(f'Prop {name} at {(x, y)} cell {(xx, yy)} overlaps stairs!')
                    if name != 'pf_glow' and self.prop_any_mask[yy, xx]:
                        raise ValueError(f'Prop {name} at {(x, y)} cell {(xx, yy)} overlaps another prop (L1 U L2)!')
                    for z in (1, 2):
                        t = int(st['layers'][z][dy][dx])
                        if not t:
                            continue
                        tz = 2 if dy < top_rows else z
                        if tz == 1:
                            if self.prop_l1_mask[yy, xx]:
                                raise ValueError(f'Prop {name} at {(x, y)} L1 cell {(xx, yy)} collides with another prop!')
                            if self.cliff[yy, xx]:
                                raise ValueError(f'Prop {name} at {(x, y)} L1 cell {(xx, yy)} overwrites cliff!')
                            self.L[1, yy, xx] = t
                            self.prop_l1_mask[yy, xx] = True
                        else:
                            if self.prop_l2_mask[yy, xx]:
                                raise ValueError(f'Prop {name} at {(x, y)} L2 cell {(xx, yy)} collides with another prop!')
                            if int(self.L[2, yy, xx]) != 0:
                                raise ValueError(f'Prop {name} at {(x, y)} L2 cell {(xx, yy)} overwrites existing L2 tile {self.L[2, yy, xx]}!')
                            self.L[2, yy, xx] = t
                            self.prop_l2_mask[yy, xx] = True
                    if name != 'pf_glow':
                        self.prop_any_mask[yy, xx] = True
                    if is_base:
                        self.prop_base_mask[yy, xx] = True
                        if solid:
                            self.taken[yy, xx] = True
        if shadow:
            for dx in range(w):
                self.prop_shadow_pts.append((x + dx, y + h - 1))

    def paint(self):
        # Populate stair_mask early
        for sx, sy, sw, sn in self.stairs_at:
            for yy in range(sy, sy + sn):
                for xx in range(sx, sx + sw):
                    if self.inb(xx, yy):
                        self.stair_mask[yy, xx] = True

        super().paint()
        L = self.L

        # 1. Floor material zones
        for x0, y0, x1, y1, style, only_ht, mask_fn in self.floor_zones:
            for y in range(max(0, y0), min(self.H, y1 + 1)):
                for x in range(max(0, x0), min(self.W, x1 + 1)):
                    if self.cls[y, x] != '.' or self.cliff[y, x]:
                        continue
                    if only_ht is not None and self.ht[y, x] != only_ht:
                        continue
                    if mask_fn is not None and not mask_fn(x, y):
                        continue
                    if style in ('cellar', 'obsidian', 'earth', 'slate', 'bar', 'flag_border'):
                        L[1, y, x] = 0
                    if style == 'cellar':
                        L[0, y, x] = P1(f'T_f{(x * 3 + y * 5) % 4}')
                    elif style == 'earth':
                        L[0, y, x] = P1(f'E_f{(x * 3 + y * 5) % 4}')
                    elif style == 'obsidian':
                        L[0, y, x] = P1(f'L_f{(x * 3 + y * 5) % 4}')
                    elif style == 'slate':
                        L[0, y, x] = P1(f'S_f{(x * 3 + y * 5) % 4}')
                    elif style == 'bar':
                        L[0, y, x] = P1('cv_bar')
                    elif style == 'flag_border':
                        L[0, y, x] = P1('sb_m')

        # 2. Animated waterfalls (TS 57 only)
        if self.tid == TID_CAVE:
            v_crest = RC.vauto('rejuvenation', 'Waterfall crest', 0)
            v_fall  = RC.vauto('rejuvenation', 'Waterfall', 0)
            v_bot   = RC.vauto('rejuvenation', 'Waterfall bottom', 0)
            for x0, x1, yc, yb in self.waterfalls:
                for x in range(x0, x1 + 1):
                    for y in range(yc, yb + 1):
                        if not self.inb(x, y):
                            continue
                        t = v_crest if y == yc else (v_bot if y == yb else v_fall)
                        L[1, y, x] = t
                        L[2, y, x] = 0
                        self.taken[y, x] = True

        # 3. Bridges & stepping stones BEFORE props (zero decapitation!)
        self._paint_bridges()
        self._paint_stepping_stones()

        # 4. South exit visual threshold signposting
        self._paint_exit_threshold()

        # 5. Strictly validated props & braziers
        for name, x, y, top_rows, solid, shadow, allow_kc in self.props_plan:
            self._apply_stamp_checked(name, x, y, top_rows, solid, shadow, allow_kc)

        # 6. Crisp stairs on top
        self.paint_stairs()
        return L

    def mount_wall_lamps(self, coords):
        """Mount cv_walllamp sconces strictly on upper south-facing cliff face rows (k == 1).
        Hard-asserts 100% mounting so no wall lamp is ever silently skipped."""
        t_lamp = P1('cv_walllamp')
        for x, y in coords:
            pc = getattr(self, 'pieces', {}).get((x, y))
            if not (pc and pc[0] == 'row' and pc[1] == 1):
                raise AssertionError(f'Wall lamp at {(x, y)} is not on cliff row:1 (piece={pc})!')
            if int(self.L[2, y, x]) != 0:
                raise AssertionError(f'Wall lamp at {(x, y)} blocked by L2 tile {self.L[2, y, x]}!')
            self.L[2, y, x] = t_lamp

    def scatter_decals(self, groups, density=14, seed_off=29, avoid=(), allowed_l0=None, max_y=None):
        """Place floor decals strictly on open walkable '.' cells with empty L1 & L2,
        optionally filtered by L0 floor material and vertical bounds."""
        rng = random.Random(self.seed + seed_off)
        pool = [g for g, w in groups for _ in range(w)]
        allowed_ids = {P1(nm) for nm in allowed_l0} if allowed_l0 else None
        y_hi = (self.H - 4) if max_y is None else min(self.H - 4, max_y)
        for y in range(3, y_hi):
            for x in range(3, self.W - 3):
                if (x, y) in avoid or (x, y) in self.keep_clear:
                    continue
                if self.cls[y, x] != '.' or self.cliff[y, x] or self.taken[y, x]:
                    continue
                if self.L[1, y, x] != 0 or self.L[2, y, x] != 0:
                    continue
                if allowed_ids is not None and int(self.L[0, y, x]) not in allowed_ids:
                    continue
                if vnoise(x, y, self.seed + 91 + seed_off, 3.8) > 0.48 and rng.random() * 100 < density:
                    nm = rng.choice(rng.choice(pool))
                    self.L[2, y, x] = P1(nm)


def _exit_script(host_id, hx, hy):
    return (
        'pbSEPlay("Door exit", 80, 100) rescue nil\n'
        'pbFadeOutIn do\n'
        f'  $game_temp.player_new_map_id = {host_id}\n'
        f'  $game_temp.player_new_x = {hx}\n'
        f'  $game_temp.player_new_y = {hy}\n'
        '  $game_temp.player_new_direction = 2\n'
        '  $scene.transfer_player\n'
        'end'
    )


def _apply_magma_shadows_ts61(Lr, m, cliff_bases, avoid):
    """Apply pri=1 overhang shadows (14445/14446/14447) over exposed TS 61 PF Magma
    south of cliff bases and volcanic bridges. Hard-verifies 0 passability diffs."""
    ts = R.tilesets()[TID_FORGE]
    p_before = DK.passability_map(Lr, TID_FORGE)
    _, H, W = Lr.shape
    c_cnt = 0
    b_cnt = 0

    def _is_open_magma(x, y):
        if not (0 <= x < W and 0 <= y < H) or (x, y) in avoid:
            return False
        t0 = int(Lr[0, y, x])
        return (48 <= t0 < 96) and int(Lr[1, y, x]) == 0 and int(Lr[2, y, x]) == 0

    for cx, cy in cliff_bases:
        sy = cy + 1
        if not (0 <= cx < W and 0 <= cy < H and 0 <= sy < H):
            continue
        if int(Lr[1, cy, cx]) < 384 and int(Lr[2, cy, cx]) < 384:
            continue
        if _is_open_magma(cx, sy):
            Lr[2, sy, cx] = 14446
            c_cnt += 1

    for bx, by, bw, bh in m.bridge_rects:
        sy = by + bh
        if not (0 <= sy < H):
            continue
        for idx, x in enumerate(range(max(0, bx), min(W, bx + bw))):
            if _is_open_magma(x, sy):
                Lr[2, sy, x] = 14445 if (idx == 0 and bw > 1) else (14447 if (idx == bw - 1 and bw > 1) else 14446)
                b_cnt += 1

    p_after = DK.passability_map(Lr, TID_FORGE)
    assert np.array_equal(p_before, p_after), 'TS 61 magma shadows caused passability regression!'
    assert len(PG.hits(Lr, ts, list(avoid))) == 0, 'TS 61 magma shadows caused passguard hit!'
    return c_cnt, b_cnt


def _verify_visual_invariants(Lr, m, mid, tid, arrive):
    """Hard post-resolve QA gates:
      1. 0 walkable raw liquid tiles
      2. 0 exposed liquid slivers (every exposed water/magma tile has >= 2 ortho exposed-liquid neighbors)
      3. 0 unreachable walkable floor tiles (100% directional BFS reachability from arrival)
    """
    ts = R.tilesets()[tid]
    _, H, W = Lr.shape

    # 0. Arrival cell must have clean L2==0 (zero overhead priority=1 sprite slicing on spawn!)
    assert int(Lr[2, arrive[1], arrive[0]]) == 0, f'Map {mid}: arrival {arrive} has non-zero L2 tile {Lr[2, arrive[1], arrive[0]]}!'

    # 1. Zero walkable raw water/magma tiles
    raw_water_walk = 0
    for y in range(H):
        for x in range(W):
            t0 = int(Lr[0, y, x])
            if 48 <= t0 < 384 and int(Lr[1, y, x]) == 0 and int(Lr[2, y, x]) == 0:
                if B.cell_passable(Lr, ts, x, y):
                    raw_water_walk += 1
    assert raw_water_walk == 0, f'Map {mid}: {raw_water_walk} walkable raw water/magma tiles!'

    # 2. Zero exposed liquid slivers (48 <= L0 < 384, L1 == 0, excluding waterfall splash)
    exp = np.zeros((H, W), bool)
    for y in range(H):
        for x in range(W):
            t0 = int(Lr[0, y, x])
            if 48 <= t0 < 384 and int(Lr[1, y, x]) == 0 and not m.wf_mask[y, x]:
                exp[y, x] = True
    slivers = []
    for y in range(H):
        for x in range(W):
            if not exp[y, x]:
                continue
            nb = sum(1 for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))
                     if 0 <= x + dx < W and 0 <= y + dy < H and (exp[y + dy, x + dx] or m.wf_mask[y + dy, x + dx]))
            if nb < 2:
                slivers.append((x, y))
    assert not slivers, f'Map {mid}: {len(slivers)} exposed liquid sliver(s) with <2 neighbors: {slivers}'

    # 3. 100% directional BFS reachability (0 stranded shelves / trapped 1-tile pockets!)
    pmap = DK.passability_map(Lr, tid)
    visited = {arrive}
    q = deque([arrive])
    # RMXP passability bits: 1=Down(+y), 2=Left(-x), 4=Right(+x), 8=Up(-y)
    dirs = ((0, 1, 1, 8), (-1, 0, 2, 4), (1, 0, 4, 2), (0, -1, 8, 1))
    while q:
        x, y = q.popleft()
        p_here = int(pmap[y, x, 0])
        for dx, dy, out_bit, in_bit in dirs:
            nx, ny = x + dx, y + dy
            if not (0 <= nx < W and 0 <= ny < H) or (nx, ny) in visited:
                continue
            if p_here & out_bit:
                continue
            p_next = int(pmap[ny, nx, 0])
            if (p_next & in_bit) or (p_next & 0x0f) == 0x0f:
                continue
            visited.add((nx, ny))
            q.append((nx, ny))

    unreachable = []
    for y in range(1, H - 1):
        for x in range(1, W - 1):
            if m.cls[y, x] == 'x':
                continue
            p = int(pmap[y, x, 0])
            if (p & 0x0f) != 0x0f and (x, y) not in visited:
                unreachable.append((x, y))
    assert not unreachable, f'Map {mid}: {len(unreachable)} unreachable walkable tile(s): {unreachable}'


def _finalize_cave(m, mid, tid, head, events, arrive, comment, extra_targets=(),
                   water_cliff_shadows=True):
    Lr = RC.resolve(m.L, tid).astype(np.int32)
    fix_autotiles_single_layer(Lr)

    avoid = {arrive}
    for e in events:
        if e and e.get('at'):
            avoid.add(tuple(e['at']))
    for bx, by in m.braziers:
        avoid.add((bx, by))
        avoid.add((bx, by + 1))
    for sx, sy, sw, sn in m.stairs_at:
        for yy in range(sy - 1, sy + sn + 1):
            for xx in range(sx, sx + sw):
                avoid.add((xx, yy))

    cliff_bases = DK.extract_cliff_base_cells(m)
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, tid,
        building_rects=[],
        cliff_base_rows=cliff_bases,
        bridge_rects=m.bridge_rects,
        prop_pts=m.prop_shadow_pts,
        avoid_pts=avoid,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=False,
        building_south_ao=False,
        cliff_ao=True,
        bridge_shadows=True,
        prop_shadows=True,
        water_cliff_shadows=water_cliff_shadows,
    )

    mag_c = mag_b = 0
    if tid == TID_FORGE:
        mag_c, mag_b = _apply_magma_shadows_ts61(Lr, m, cliff_bases, avoid)

    if m.braziers:
        br_ref = RC.resolve(np.array(STAMPS['fw_brazier']['layers'], dtype=np.int32), tid)
        for bx, by in m.braziers:
            assert int(Lr[2, by, bx]) == int(br_ref[2, 0, 0]), f'Map {mid}: brazier flame altered at {(bx, by)}!'
            assert int(Lr[1, by + 1, bx]) == int(br_ref[1, 1, 0]), f'Map {mid}: brazier base altered at {(bx, by + 1)}!'

    _verify_visual_invariants(Lr, m, mid, tid, arrive)

    print(f'  [depthkit {mid}] shadows={sh_stats["total"] + mag_c + mag_b} '
          f'(cliff_ao={sh_stats["cliff_ao"] + mag_c}, bridge={sh_stats["bridge"] + mag_b}, '
          f'prop_ao={sh_stats["prop_ao"]}, pass_diffs={sh_stats["passability_diffs"]}, '
          f'new_pg={sh_stats["new_passguard_hits"]})  [INVARIANTS: 0 slivers, 0 unreachable]')

    write_spec_and_raw(Lr, mid, tid, head, events, comment, start=arrive, extra_targets=extra_targets)
    return Lr


# =============================================================================
# 1. MAP 719: YESTERDAY'S ROAD DUSK HOLE (30x26, TS 57, :CRYSTAL_CAVERN)
# =============================================================================
def build_719():
    """Luminous fractured Antumbra dusk-crystal grotto with organic stepped 2-tier
    amethyst ledges (clean 3-row cvS TER cliff flush to FLOOR basin!), mirrored
    mineral pools fed by an unbroken 3-row crystal waterfall, a framed carved-stone
    parapet crystal causeway, flanking crystal alcoves, and an asymmetric elevated
    northern crystal sanctuary."""
    W, H = 30, 26
    arrive = (15, 21)
    exit_pt = (15, 22)
    m = CraftCave(W, H, 'S', seed=7193, pool='Cave Pool', tid=TID_CAVE,
                  wall_kit='cvS4_sc', ter_kit='cvS', stairs='S')

    # --- 1. Sculpt Organic Asymmetric 2-Tier Crystal Grotto ---
    # Lower basin starts at y=8 so TER cliffs drop DIRECTLY to FLOOR (zero MASS band at y=10!)
    m.room(15.0, 17.0, 10.2, 4.8, h=FLOOR, c='.', rough=0.36, seed=1)
    m.room(6.5,  15.5, 3.6,  3.8, h=FLOOR, c='.', rough=0.32, seed=2)   # West Dusk-Crystal Alcove
    m.room(23.2, 16.0, 3.6,  4.0, h=FLOOR, c='.', rough=0.34, seed=3)   # East Mineral Grotto
    m.box(5, 8, 24, 19, FLOOR, '.')                                     # Flush FLOOR directly below TER lips!

    # Organic Stepped Elevated Northern Crystal Sanctuary (TER=2):
    # West/Center Sanctuary Shelf (lip y=9 -> 3-row cvS cliff y=9..11 -> floor/pool at y=12!)
    # Offset NE Overlook Terrace  (lip y=8 -> 3-row cvS cliff y=8..10 -> floor at y=11!)
    m.box(6,  2, 17, 9, TER, '.')
    m.box(17, 2, 24, 8, TER, '.')
    m.carve_organic_mass([
        (6, 2), (7, 2), (6, 3), (23, 2), (24, 2), (24, 3),
        (4, 10), (4, 11), (4, 12), (5, 10), (5, 11),
        (25, 10), (25, 11), (24, 19), (25, 19), (25, 20),
        (4, 19), (5, 19), (5, 20), (6, 20), (7, 21), (8, 21), (9, 21),
        (21, 21), (22, 21), (23, 20), (24, 20),
    ])

    # Organic Mirrored Mineral Pools (generous >= 2-wide basins, 0 slivers!)
    m.box(8, 12, 13, 16, FLOOR, 'w')                                    # West Sapphire Mirror Pool + Waterfall Catch Basin
    m.box(9, 7,  11, 9,  TER,   'w')                                    # Upper Waterfall Headpool (y=5..6 open walkway north!)
    m.box(17, 12, 21, 16, FLOOR, 'w')                                   # East Sapphire Reflection Cove
    m.box(22, 17, 24, 18, FLOOR, 'q')                                   # Shallow Turquoise Salt-Lake Pocket!

    # Smooth curved south arrival vestibule (framing arrival (15,21) & recessed exit (15,22))
    m.room(15.0, 20.4, 3.6, 2.2, h=FLOOR, c='.', rough=0.18, seed=14)
    m.box(12, 18, 18, 21, FLOOR, '.')
    # Dry amethyst rims around West Alcove & East Grotto
    m.box(5, 17, 13, 19, FLOOR, '.')
    m.box(5, 13, 7,  17, FLOOR, '.')
    m.box(22, 11, 24, 16, FLOOR, '.')
    m.box(17, 17, 21, 19, FLOOR, '.')

    # Protect outer rock borders & clean 3-wide recessed south exit mouth at (14..16, 22)
    m.cls[:2, :] = 'x'; m.ht[:2, :] = MASS
    m.cls[-3:, :] = 'x'; m.ht[-3:, :] = MASS
    m.cls[:, :3] = 'x'; m.ht[:, :3] = MASS
    m.cls[:, -3:] = 'x'; m.ht[:, -3:] = MASS
    m.box(14, 20, 16, 22, FLOOR, '.')
    m.clear_nubs()

    # Re-ensure crisp waterfall, stairs, East Grotto approach & recessed exit mouth
    m.box(9,  7,  11, 9,  TER,   'w')
    m.box(8,  12, 12, 16, FLOOR, 'w')
    m.box(18, 12, 20, 16, FLOOR, 'w')
    m.box(21, 11, 24, 18, FLOOR, '.')
    m.cls[16:19, 25:] = 'x'; m.ht[16:19, 25:] = MASS
    m.box(23, 17, 24, 18, FLOOR, 'q')
    m.box(14, 10, 16, 12, FLOOR, '.')
    m.box(14, 6,  16, 9,  TER,   '.')
    m.cls[22, :14] = 'x'; m.ht[22, :14] = MASS
    m.cls[22, 17:] = 'x'; m.ht[22, 17:] = MASS
    m.box(14, 20, 16, 22, FLOOR, '.')

    # Central 3-wide Amethyst-Slate Staircase (exact 3 rows y=9..11 matching cvS!)
    m.stairs(14, 9, w=3, n=3, c='.')
    m.add_waterfall(10, 11, 9, 11)

    # Framed 5-wide Carved-Stone Parapet Crystal Causeway spanning water y=13..16 (3-wide walkable 14..16!)
    m.add_bridge(13, 13, 17, 16, style='crystal_causeway', record_shadow=True)
    m.set_exit_threshold(15, 22, style='stone_glow')

    m.prune_liquid_slivers(liquid_chars='wsq', protect={(10, 9), (11, 9), (10, 12), (11, 12)})
    m.patch_args = (0.56, 3.8)
    m.plan_cliffs(rows=4)
    m.prune_liquid_slivers(liquid_chars='wsq', protect={(10, 9), (11, 9), (10, 12), (11, 12)}, respect_cliffs=True)

    # Subtle value-separated amethyst-pebble shorelines & cool obsidian-slate sanctuary heart!
    m.floor_zone(6,  17, 12, 19, 'bar',    only_ht=FLOOR)
    m.floor_zone(18, 17, 21, 19, 'bar',    only_ht=FLOOR)
    m.floor_zone(13, 5,  17, 8,  'cellar', only_ht=TER)

    item1 = (22, 6)    # EXPCANDYL — Offset Elevated NE Crystal Overlook
    item2 = (23, 14)   # ABILITYCAPSULE — East Mineral Grotto Alcove
    item3 = (6,  15)   # SILKSCARF — West Dusk-Crystal Alcove
    for pt in (arrive, exit_pt, (15, 20), (14, 21), (16, 21),
               (15, 12), (14, 12), (16, 12), (15, 8), (14, 8), (16, 8),
               (14, 17), (15, 17), (16, 17),
               item1, item2, item3):
        m.keep_clear.add(pt)

    # --- 2. Clustered Amethyst/Sapphire Spires, Stalagmites & Lantern Framing ---
    for nm, px, py, sh in (
        # Northern Sanctuary Hero Crystal Altar (leaving y=5..6 walkway open to NW ledge!)
        ('gd_spire',    14, 4,  False),
        ('cr_purple_t', 12, 5,  True),
        ('cr_pink_t',   17, 4,  True),
        ('cr_blue_t',   7,  7,  True),
        ('cv_xrose2',   19, 4,  True),
        ('S_stal',      12, 7,  True),
        ('S_stal',      20, 6,  True),
        ('cv_lamp_on',  13, 7,  True),
        ('cv_lamp_on',  17, 6,  True),
        # Arrival Vestibule & Causeway Framing (clean south exit framing + killer sightline!)
        ('cr_purple_t', 11, 19, True),
        ('cr_blue_t',   19, 19, True),
        ('cv_xrose2',   9,  18, True),
        ('cv_xblue2',   21, 18, True),
        ('cv_lamp_on',  13, 20, True),
        ('cv_lamp_on',  17, 20, True),
        # West Dusk-Crystal Alcove (framing item 3 at (6, 15), 100% off cliffs!)
        ('cr_blue_t',   5,  14, True),
        ('cv_xblue2',   7,  13, True),
        ('S_stal',      4,  16, True),
        ('cr_pink_t',   5,  17, True),
        # East Mineral Grotto (framing item 2 at (23, 14), 100% off cliffs!)
        ('gd_spire',    22, 11, False),
        ('cr_pink_t',   24, 12, True),
        ('cv_xrose2',   24, 15, True),
        ('S_stal',      20, 17, True),
    ):
        m.put_prop(nm, px, py, shadow=sh)

    m.paint()
    m.mount_wall_lamps([(8, 2), (14, 2), (21, 2), (7, 10), (13, 10), (19, 9), (22, 9)])

    m.scatter_decals([
        (['gd_sheen0', 'gd_sheen1'], 6),
        (['S_fd0', 'S_fd1', 'S_fd2'], 6),
        (['S_rubble0', 'S_rubble1'], 3),
    ], density=22, seed_off=19, avoid=m.keep_clear, max_y=H - 5)

    events = [
        {'type': 'event', 'name': 'OA way out', 'at': list(exit_pt),
         'pages': [{'trigger': 'touch', 'move': 'fixed', 'through': True,
                    'commands': [{'script': _exit_script(772, 21, 62)}]}]},
        {'type': 'item', 'at': list(item1), 'item': 'EXPCANDYL',      'name': 'OA item 1'},
        {'type': 'item', 'at': list(item2), 'item': 'ABILITYCAPSULE', 'name': 'OA item 2'},
        {'type': 'item', 'at': list(item3), 'item': 'SILKSCARF',      'name': 'OA item 3'},
    ]
    head = {
        '_file': '719_oa_yesterday_s_road_dusk_hole.yaml',
        'id': 719,
        'name': "Yesterday's Road Dusk Hole",
        'parent': 772,
        'bgm': 'Mood - Mystery',
        'map_audio': {'bgm': 'Mood - Mystery', 'bgs': 'Glassfall Bleed'},
        'field': 'CRYSTAL_CAVERN',
        'tone': [-18, -14, 18, 10],
        'metadata': {'Name': "Yesterday's Road Dusk Hole", 'Outdoor': False, 'ShowArea': True, 'BattleBack': 'cave', 'SnapEdges': True},
        'biome': 'cave',
        'encounter_step': 25,
        'fog': {'name': 'prismfall_glass', 'opacity': 18, 'blend': 1, 'zoom': 150, 'sx': 1, 'sy': 0},
    }
    comment = (
        "# 719: Yesterday's Road Dusk Hole - bespoke Prismfall v2 crystal grotto off map 772\n"
        "# (mapgen/layouts/side_caves_v2.py; arrival (15,21), way out (15,22)).\n"
    )
    return _finalize_cave(m, 719, TID_CAVE, head, events, arrive, comment,
                          extra_targets=[('Sanctuary', (15, 7), False), ('NW Ledge', (7, 6), False), ('West Alcove', (6, 16), False)])


# =============================================================================
# 2. MAP 727: VERTEBRAE SUNKEN CELLAR (30x30, TS 57, :DESERT)
# =============================================================================
def build_727():
    """Excavated Ossarian sandstone & ossary cellar vault beneath the Rib Road:
    warm fractured sandstone bedrock, asymmetric stepped timber-shored cellar vault,
    organic sand-drifted sunken flagstone nave (no pasted rectangular box!), bleached
    bone/pillar ribs, broken crates/barrels/braziers, timber cellar entrance frame,
    and organic sunken subterranean cistern."""
    W, H = 30, 30
    arrive = (15, 25)
    exit_pt = (15, 26)
    m = CraftCave(W, H, 'E', seed=7273, pool='Cave Pool', tid=TID_CAVE,
                  wall_kit='cvE4_sc', ter_kit='cvT3_sc', stairs='stone')

    # --- 1. Sculpt Asymmetric Stepped Sandstone & Timber-Shored Cellar ---
    m.room(15.0, 20.0, 10.5, 5.2, h=FLOOR, c='.', rough=0.34, seed=1)
    m.room(6.8,  18.0, 3.6,  4.4, h=FLOOR, c='.', rough=0.30, seed=2)   # West Ossary Burial Alcove
    m.room(23.0, 19.2, 3.8,  4.2, h=FLOOR, c='.', rough=0.32, seed=3)   # East Smugglers' Cask Vault
    m.box(5, 10, 24, 23, FLOOR, '.')                                    # Flush FLOOR directly below stepped TER cliffs!

    # Asymmetric Stepped Upper Timber-Shored Relic Vault (TER=2):
    m.box(5,  2, 17, 12, TER, '.')    # West/Center Main Relic Vault (lip y=12 -> 3-row cliff y=12..14!)
    m.box(17, 2, 24, 10, TER, '.')    # East Stepped Timber Overlook (lip y=10 -> 3-row cliff y=10..12!)
    m.carve_organic_mass([
        (5, 2), (6, 2), (5, 3), (23, 2), (24, 2), (24, 3),
        (4, 12), (4, 13), (25, 11), (25, 12), (25, 13),
        (4, 23), (5, 23), (6, 23), (7, 24), (8, 24), (9, 24), (10, 24),
        (19, 24), (20, 24), (21, 24), (22, 24), (23, 23), (24, 23), (25, 23),  # Sealed SE contour (0 trapped pocket!)
        (9, 17), (10, 17), (9, 18), (10, 18),
        (19, 19), (20, 19), (19, 20), (20, 20),
    ])

    # Organic Sunken SW Water Cistern (clean >= 2x2 basin)
    m.room(6.6, 21.2, 2.2, 1.7, h=FLOOR, c='w', rough=0.25, seed=7)

    # Welcoming entry vestibule framing arrival (15, 25) & timber exit frame (15, 26)
    m.room(15.0, 24.4, 3.4, 2.2, h=FLOOR, c='.', rough=0.16, seed=8)
    m.box(12, 23, 18, 25, FLOOR, '.')
    m.box(14, 24, 16, 26, FLOOR, '.')

    # Protect outer rock frame
    m.cls[:2, :] = 'x'; m.ht[:2, :] = MASS
    m.cls[-3:, :] = 'x'; m.ht[-3:, :] = MASS
    m.cls[:, :3] = 'x'; m.ht[:, :3] = MASS
    m.cls[:, -3:] = 'x'; m.ht[:, -3:] = MASS
    m.box(14, 24, 16, 26, FLOOR, '.')
    m.clear_nubs()

    # Re-ensure crisp stair approaches & recessed 3-wide south exit throat (0 unanchored gaps!)
    m.box(10, 13, 13, 15, FLOOR, '.')
    m.box(10, 9,  13, 12, TER, '.')
    m.box(19, 11, 21, 14, FLOOR, '.')
    m.box(19, 7,  21, 10, TER, '.')
    m.cls[26, :14] = 'x'; m.ht[26, :14] = MASS
    m.cls[26, 17:] = 'x'; m.ht[26, 17:] = MASS
    m.box(14, 24, 16, 26, FLOOR, '.')

    # Asymmetric Twin Weathered Stone Stairs at DIFFERENT elevations/depths!
    m.stairs(10, 12, w=3, n=3, c='.')   # West-Center Main Cellar Stair (y=12..14 -> lands y=15!)
    m.stairs(19, 10, w=3, n=3, c='.')   # East-Side Offset Balcony Stair (y=10..12 -> lands y=13!)
    m.set_exit_threshold(15, 26, style='cellar_threshold')

    m.prune_liquid_slivers(liquid_chars='wsq')
    m.patch_args = (0.58, 4.2)
    m.plan_cliffs(rows=4)
    m.prune_liquid_slivers(liquid_chars='wsq', respect_cliffs=True)

    # Sculpted Organic Half-Buried Cellar Flagstone Nave (chamfered stone apron + windblown sand drift — NO hard rectangle!)
    def _nave_mask(x, y):
        # Soft chamfered diamond-octagon stone pavement broken naturally at outer edges by sandstone drift!
        dx = abs(x - 14.8) / 3.9
        dy = abs(y - 19.0) / 4.2
        r = dx * dx + dy * dy + 0.25 * (vnoise(x, y, 7279, 2.4) - 0.5)
        return r <= 1.05

    def _upper_vault_mask(x, y):
        dx = abs(x - 14.5) / 7.2
        dy = abs(y - 8.2) / 3.0
        return dx * dx + dy * dy <= 1.12

    m.floor_zone(11, 15, 18, 23, 'cellar', only_ht=FLOOR, mask_fn=_nave_mask)
    m.floor_zone(14, 17, 16, 21, 'flag_border', only_ht=FLOOR, mask_fn=lambda x, y: x in (14, 16) and y in (18, 20))
    m.floor_zone(7,  6,  22, 11, 'cellar', only_ht=TER,   mask_fn=_upper_vault_mask)
    m.floor_zone(14, 6,  16, 11, 'earth',  only_ht=TER)

    item1 = (7,  7)    # EXPCANDYL — NW Elevated Vault Relic Shrine
    item2 = (24, 18)   # ABILITYCAPSULE — East Smugglers' Cask Store
    item3 = (5,  16)   # LEAFSTONE — West Ossary Rib Alcove
    for pt in (arrive, exit_pt, (15, 24), (14, 25), (16, 25),
               (11, 15), (11, 11), (20, 13), (20, 9),
               item1, item2, item3):
        m.keep_clear.add(pt)

    # --- 2. Ossarian Rib-Bones, Ruin Columns, Timber Portal, Casks & Braziers ---
    for bx, by in ((13, 21), (17, 21), (13, 15), (17, 15), (12, 6), (17, 6)):
        m.put_brazier(bx, by)

    for nm, px, py, sh in (
        # Upper Vault Ruin Altar & Timber Archway
        ('nr_ruin',       14, 5,  True),
        ('cv_frame',      14, 9,  False),
        ('nr_col',        10, 5,  True),
        ('nr_col',        19, 5,  True),
        ('pf_whalebone',  6,  5,  True),
        ('pf_whalebone',  22, 5,  True),
        ('hb_crates4',    19, 7,  True),
        ('hb_barrels',    23, 6,  True),
        ('mn_candelabra', 8,  6,  True),
        ('mn_candelabra', 21, 5,  True),
        ('wr_sacks',      6,  9,  True),
        # Central Sunken Cellar Nave & Arrival Framing (organic architectural perimeter!)
        ('nr_col',        12, 17, True),
        ('nr_col',        18, 16, True),
        ('nr_ruin',       14, 15, False),
        ('pf_whalebone',  12, 23, True),
        ('pf_whalebone',  18, 23, True),
        ('wr_sacks',      13, 24, True),
        ('hb_cask',       17, 23, True),
        # West Ossary Rib Alcove (framing item 3 at (5, 16), 100% clear of cliffs!)
        ('pf_whalebone',  6,  14, True),
        ('nr_colfall',    6,  19, True),
        ('mn_candelabra', 8,  15, True),
        ('E_stal',        4,  18, True),
        # East Smugglers' Cask Store (framing item 2 at (24, 18))
        ('hb_boxes',      22, 14, True),
        ('hb_barrels',    24, 14, True),
        ('hb_barrel',     21, 21, True),
        ('hb_keg',        22, 22, True),
        ('wr_sacks',      24, 20, True),
        ('cv_lamp_on',    21, 17, True),
        ('cv_post',       24, 16, True),
    ):
        m.put_prop(nm, px, py, shadow=sh)

    m.paint()
    m.mount_wall_lamps([(8, 2), (15, 2), (21, 2), (14, 13), (16, 13), (7, 13), (22, 11)])

    # Material-aware decal scatter: warm sand decals STRICTLY on warm E_f sandstone, bone/rubble on cellar flags!
    m.scatter_decals([
        (['wr_bones0', 'wr_bones1'], 4),
        (['E_fd0', 'E_fd1', 'E_fd2'], 6),
        (['E_rubble0', 'E_rubble1'], 4),
    ], density=22, seed_off=27, avoid=m.keep_clear,
       allowed_l0={'E_f0', 'E_f1', 'E_f2', 'E_f3'}, max_y=H - 5)
    m.scatter_decals([
        (['wr_bones0', 'wr_bones1'], 3),
        (['gd_crack0', 'gd_crack1'], 4),
        (['L_rubble0', 'L_rubble1'], 3),
    ], density=16, seed_off=127, avoid=m.keep_clear,
       allowed_l0={'T_f0', 'T_f1', 'T_f2', 'T_f3'}, max_y=H - 5)

    events = [
        {'type': 'event', 'name': 'OA way out', 'at': list(exit_pt),
         'pages': [{'trigger': 'touch', 'move': 'fixed', 'through': True,
                    'commands': [{'script': _exit_script(773, 17, 99)}]}]},
        {'type': 'item', 'at': list(item1), 'item': 'EXPCANDYL',      'name': 'OA item 1'},
        {'type': 'item', 'at': list(item2), 'item': 'ABILITYCAPSULE', 'name': 'OA item 2'},
        {'type': 'item', 'at': list(item3), 'item': 'LEAFSTONE',      'name': 'OA item 3'},
    ]
    head = {
        '_file': '727_oa_vertebrae_sunken_cellar.yaml',
        'id': 727,
        'name': 'Vertebrae Sunken Cellar',
        'parent': 773,
        'bgm': 'Dungeon - Ruins',
        'map_audio': {'bgm': 'Dungeon - Ruins', 'bgs': ''},
        'field': 'DESERT',
        'tone': [10, 0, -12, 4],
        'metadata': {'Name': 'Vertebrae Sunken Cellar', 'Outdoor': False, 'ShowArea': True, 'BattleBack': 'rocky', 'SnapEdges': True},
        'biome': 'cave',
        'encounter_step': 25,
    }
    comment = (
        "# 727: Vertebrae Sunken Cellar - bespoke Prismfall v2 Ossarian vault off map 773\n"
        "# (mapgen/layouts/side_caves_v2.py; arrival (15,25), way out (15,26)).\n"
    )
    return _finalize_cave(m, 727, TID_CAVE, head, events, arrive, comment,
                          extra_targets=[('Upper Vault', (15, 8), False), ('West Ossary', (6, 17), False), ('East Store', (23, 18), False)])


# =============================================================================
# 3. MAP 729: YESTERDAY'S ROAD GLOAM CUT (38x34, TS 57, :CRYSTAL_CAVERN)
# =============================================================================
def build_729():
    """Narrow dramatic twilight fault-canyon cut straight through dark crystalline bedrock:
    organic jagged obsidian canyon walls (cvL4) + shimmering glass-veined staggered twin
    upper overlooks (gdc4), winding stepped stone parapet spine crossing a sunken crystal
    pool & abyssal fault-chasm, clean rock islets (0 floating props, 0 water slivers!),
    and a warm glowing eastern lantern shrine niche."""
    W, H = 38, 34
    arrive = (19, 29)
    exit_pt = (19, 30)
    m = CraftCave(W, H, 'L', seed=7293, pool='Cave Pool', tid=TID_CAVE,
                  wall_kit='cvL4_sc', ter_kit='gdc4_sc', stairs='L')

    # --- 1. Sculpt Organic Winding Fault-Canyon & Staggered Twin Overlooks ---
    m.room(18.5, 20.0, 12.8, 7.2, h=FLOOR, c='w', rough=0.35, seed=1)
    m.room(12.0, 15.5, 7.5,  5.0, h=FLOOR, c='w', rough=0.32, seed=2)
    m.room(25.5, 17.5, 7.2,  5.5, h=FLOOR, c='w', rough=0.34, seed=3)
    m.box(5, 9, 33, 25, FLOOR, 'w')

    # Dramatic jagged obsidian canyon walls pinching inward from W & E
    m.room(3.5,  24.5, 4.2, 3.8, h=MASS, c='x', rough=0.30, seed=4)
    m.room(34.5, 25.0, 4.4, 3.6, h=MASS, c='x', rough=0.30, seed=5)
    m.room(34.5, 12.5, 3.4, 2.8, h=MASS, c='x', rough=0.28, seed=6)
    # Deep abyssal fault-chasm pockets ('p' = cv_pit) cleanly separated from rock islets!
    m.box(7,  24, 10, 26, PIT, 'p')
    m.box(27, 25, 30, 26, PIT, 'p')

    # Staggered Twin Upper Glass-Veined Overlooks (TER=2)
    m.box(4,  2, 14, 9, TER, '.')    # West Overlook (lip y=9 -> gdc4 cliff y=9..12 -> landing y=13!)
    m.box(21, 2, 33, 8, TER, '.')    # NE Overlook   (lip y=8 -> gdc4 cliff y=8..11 -> landing y=12!)
    m.box(15, 2, 20, 9, MASS, 'x')   # Central obsidian canyon fin
    m.carve_organic_mass([(4, 2), (5, 2), (4, 3), (32, 2), (33, 2), (33, 3), (15, 10), (16, 10)])

    # South Canyon Entry Cleft (framing (19, 29) & carved exit threshold (19, 30))
    m.room(19.0, 28.0, 4.2, 2.4, h=FLOOR, c='.', rough=0.18, seed=9)
    m.box(15, 26, 23, 29, FLOOR, '.')
    m.box(18, 27, 20, 30, FLOOR, '.')

    # Winding Central Fault-Spine Island
    m.room(18.0, 20.0, 3.6, 2.2, h=FLOOR, c='.', rough=0.20, seed=10)
    m.box(15, 18, 21, 21, FLOOR, '.')

    # West Canyon Landing below West Overlook (x=6..11, y=13..21)
    m.box(6, 13, 11, 21, FLOOR, '.')

    # North-East Canyon Landing below NE Overlook (x=17..29, y=12..14)
    m.box(17, 12, 29, 14, FLOOR, '.')

    # Warm Eastern Lantern Shrine Niche (x=28..33, y=17..22)
    m.box(28, 17, 33, 22, FLOOR, '.')

    # Clean natural basalt rock islets (isolated in FLOOR water, >= 2 tiles clear of PIT -> 0 cliff corners!)
    m.box(12, 22, 13, 23, FLOOR, '.')
    m.box(24, 22, 25, 23, FLOOR, '.')
    m.box(13, 14, 14, 15, FLOOR, '.')

    # Protect outer borders & clean recessed south exit mouth
    m.cls[:2, :] = 'x'; m.ht[:2, :] = MASS
    m.cls[-3:, :] = 'x'; m.ht[-3:, :] = MASS
    m.cls[:, :3] = 'x'; m.ht[:, :3] = MASS
    m.cls[:, -3:] = 'x'; m.ht[:, -3:] = MASS
    m.box(18, 27, 20, 30, FLOOR, '.')
    m.clear_nubs()

    # Re-ensure flush stairs, overlooks, islets & south mouth
    m.box(4,  2,  14, 9,  TER,   '.')
    m.box(21, 2,  33, 8,  TER,   '.')
    m.box(15, 2,  20, 9,  MASS,  'x')
    m.box(7,  10, 9,  13, FLOOR, '.')
    m.box(23, 9,  25, 12, FLOOR, '.')
    m.box(12, 22, 13, 23, FLOOR, '.')
    m.box(24, 22, 25, 23, FLOOR, '.')
    m.box(13, 14, 14, 15, FLOOR, '.')
    m.cls[30, :18] = 'x'; m.ht[30, :18] = MASS
    m.cls[30, 21:] = 'x'; m.ht[30, 21:] = MASS
    m.box(18, 27, 20, 30, FLOOR, '.')

    # Twin Staggered 4-Row Obsidian Staircases climbing the shimmering gdc4 cliffs!
    m.stairs(7,  9, w=3, n=4, c='.')
    m.stairs(23, 8, w=3, n=4, c='.')

    # Winding Stepped Stone Spine Bridges (scheduled BEFORE props!)
    m.add_bridge(17, 22, 20, 25, style='sb_v',    record_shadow=True)   # South Stone Parapet Spine (18..19 walkable!)
    m.add_bridge(18, 15, 21, 17, style='sb_v',    record_shadow=True)   # Offset North Spine -> NE Landing!
    m.add_bridge(12, 19, 14, 20, style='stone_h', record_shadow=True)   # West Carved Stone Span -> West Landing!
    m.add_bridge(22, 19, 27, 20, style='stone_h', record_shadow=True)   # East Carved Stone Span -> Eastern Lantern Niche!
    m.set_exit_threshold(19, 30, style='stone_glow')

    m.prune_liquid_slivers(liquid_chars='wsq')
    m.patch_args = (0.62, 4.4)
    m.plan_cliffs(rows=4)
    m.prune_liquid_slivers(liquid_chars='wsq', respect_cliffs=True)

    # Value-separated stone floors
    m.floor_zone(5,  5,  13, 8,  'slate',  only_ht=TER)
    m.floor_zone(22, 5,  32, 7,  'slate',  only_ht=TER)
    m.floor_zone(28, 18, 33, 22, 'cellar', only_ht=FLOOR)
    m.floor_zone(16, 19, 20, 21, 'slate',  only_ht=FLOOR)

    item1 = (31, 6)    # EXPCANDYL — North-East Upper Crystal Overlook
    item2 = (6,  6)    # ABILITYCAPSULE — West Upper Crystal Overlook
    item3 = (32, 19)   # DAWNSTONE — Eastern Lantern Shrine Niche
    for pt in (arrive, exit_pt, (19, 28), (18, 29), (20, 29),
               (8, 13), (8, 8), (24, 12), (24, 7),
               item1, item2, item3):
        m.keep_clear.add(pt)

    # --- 2. Grounded Crystal Spires, Chasm Islet Gems & Warm Eastern Lantern Shrine ---
    for nm, px, py, sh in (
        # Entry Cleft Framing (100% off west/east canyon cliffs!)
        ('cr_teal_t',     16, 26, True),
        ('cr_blue_t',     22, 26, True),
        ('cv_lamp_on',    17, 28, True),
        ('cv_lamp_on',    21, 28, True),
        ('L_stal',        15, 27, True),
        # Central Fault-Spine Island Focal Landmark (100% clear of all 4 bridges!)
        ('gd_spire',      16, 17, False),
        ('cv_lamp_on',    16, 20, True),
        ('cv_lamp_on',    20, 20, True),
        # Warm Eastern Lantern Niche (framing item 3 at (32, 19), 0 cliff hits!)
        ('pf_shrine',     30, 16, True),
        ('cv_lamp_on',    28, 17, True),
        ('cv_lamp_on',    32, 17, True),
        ('mn_candelabra', 29, 21, True),
        ('mn_candelabra', 32, 21, True),
        ('cr_clear_t',    28, 21, True),
        # West Canyon Landing & West Upper Overlook (framing item 2 at (6, 6))
        ('cr_teal_t',     6,  14, True),
        ('cv_xsea2',      10, 16, True),
        ('cv_lamp_on',    10, 14, True),
        ('cr_blue_t',     11, 5,  True),
        ('cr_teal_t',     13, 6,  True),
        ('cv_xblue2',     4,  6,  True),
        # North-East Upper Crystal Overlook (framing item 1 at (31, 6), ZERO prop collisions!)
        ('gd_spire',      26, 4,  False),
        ('cr_purple_t',   21, 5,  True),
        ('cr_teal_t',     29, 4,  True),
        ('cv_lamp_on',    22, 5,  True),
        ('cv_lamp_on',    29, 6,  True),
        # Chasm Rock-Islet Crystal Clusters (ALL seated cleanly on flat dry rock islets!)
        ('cr_teal_t',     12, 21, False),
        ('cr_blue_t',     24, 21, False),
        ('cr_teal_c',     25, 22, False),
        ('L_rock0',       24, 23, False),
        ('L_rock1',       25, 23, False),
        ('cv_xsea2',      13, 13, False),
    ):
        m.put_prop(nm, px, py, shadow=sh)

    m.paint()
    m.mount_wall_lamps([(6, 2), (11, 2), (23, 2), (29, 2), (17, 10), (19, 10)])

    m.scatter_decals([
        (['gd_sheen0', 'gd_sheen1'], 6),
        (['L_fd0', 'L_fd1', 'L_fd2'], 5),
        (['L_rubble0', 'L_rubble1'], 3),
    ], density=20, seed_off=29, avoid=m.keep_clear, max_y=H - 5)

    events = [
        {'type': 'event', 'name': 'OA way out', 'at': list(exit_pt),
         'pages': [{'trigger': 'touch', 'move': 'fixed', 'through': True,
                    'commands': [{'script': _exit_script(772, 17, 31)}]}]},
        {'type': 'item', 'at': list(item1), 'item': 'EXPCANDYL',      'name': 'OA item 1'},
        {'type': 'item', 'at': list(item2), 'item': 'ABILITYCAPSULE', 'name': 'OA item 2'},
        {'type': 'item', 'at': list(item3), 'item': 'DAWNSTONE',      'name': 'OA item 3'},
    ]
    head = {
        '_file': '729_oa_yesterday_s_road_gloam_cut.yaml',
        'id': 729,
        'name': "Yesterday's Road Gloam Cut",
        'parent': 772,
        'bgm': 'Mood - Mystery',
        'map_audio': {'bgm': 'Mood - Mystery', 'bgs': 'Glassfall Bleed'},
        'field': 'CRYSTAL_CAVERN',
        'tone': [-18, -14, 18, 10],
        'metadata': {'Name': "Yesterday's Road Gloam Cut", 'Outdoor': False, 'ShowArea': True, 'BattleBack': 'cave', 'SnapEdges': True},
        'biome': 'cave',
        'encounter_step': 25,
        'fog': {'name': 'prismfall_glass', 'opacity': 18, 'blend': 1, 'zoom': 150, 'sx': 1, 'sy': 0},
    }
    comment = (
        "# 729: Yesterday's Road Gloam Cut - bespoke Prismfall v2 twilight fault-canyon off map 772\n"
        "# (mapgen/layouts/side_caves_v2.py; arrival (19,29), way out (19,30)).\n"
    )
    return _finalize_cave(m, 729, TID_CAVE, head, events, arrive, comment,
                          extra_targets=[('West Overlook', (8, 6), False), ('NE Overlook', (25, 6), False), ('Lantern Niche', (30, 19), False)])


# =============================================================================
# 4. MAP 875: GLOAMWOOD BURROW (38x26, TS 57, :CAVE)
# =============================================================================
def build_875():
    """Mossy root-woven Elowen burrow beneath the ancient Gloamwood canopy:
    100% authentic subterranean earthen root-burrow (ZERO outdoor sunlit oak trees!),
    gnarled mossy root-stumps & boulders, bioluminescent mushroom glades, lush emerald
    underground spring pools joined by a seamless wooden T-footbridge & stepping stones,
    timber burrow entrance arch, underground spring cascade, and ivy-draped terrace."""
    W, H = 38, 26
    arrive = (19, 21)
    exit_pt = (19, 22)
    m = CraftCave(W, H, 'L', seed=8753, pool='Sea Cave', tid=TID_CAVE,
                  wall_kit='cvL4_sc', ter_kit='rw3_moss_sc', stairs='timber')

    # --- 1. Sculpt Organic Root-Woven Burrow & Curved Underground Springs ---
    m.room(19.0, 16.5, 13.5, 5.2, h=FLOOR, c='.', rough=0.35, seed=1)
    m.room(7.2,  15.2, 4.4,  4.4, h=FLOOR, c='.', rough=0.34, seed=2)   # West Bioluminescent Mushroom Glade
    m.room(30.8, 15.8, 4.4,  4.4, h=FLOOR, c='.', rough=0.34, seed=3)   # East Root-Woven Spring Alcove
    m.box(5, 8, 33, 20, FLOOR, '.')                                     # Flush FLOOR under stepped ivy terrace!

    # Stepped Elevated North Mossy Root Terrace (TER=2):
    m.box(8,  2, 22, 8, TER, '.')    # West/Center Sanctuary Shelf (lip y=8 -> rw3 cliff y=8..10!)
    m.box(22, 2, 30, 7, TER, '.')    # East Overlook Wing (lip y=7 -> rw3 cliff y=7..9!)
    m.carve_organic_mass([
        (8, 2), (9, 2), (8, 3), (29, 2), (30, 2), (30, 3),
        (4, 9), (4, 10), (5, 9), (33, 9), (34, 9), (34, 10),
        (4, 19), (4, 20), (5, 20), (6, 20), (32, 20), (33, 20), (34, 19), (34, 20),
        (12, 21), (13, 21), (14, 21), (24, 21), (25, 21), (26, 21),
    ])

    # Lush Underground Emerald Spring Pools ('s' = PF Sea Cave, generous >= 2-row basins!)
    m.box(10, 11, 17, 18, FLOOR, 's')   # West Emerald Spring Basin + Waterfall Catch Pool
    m.box(13, 6,  14, 8,  TER,   's')   # Upper spring headpool (y=5 open walkway north!)
    m.box(18, 13, 27, 18, FLOOR, 's')   # Central & East Emerald Spring Channel (continuous under T-bridge!)
    m.box(5,  18, 7,  19, FLOOR, 's')   # Quiet SW Mushroom Seepage Pool (3x2 clean basin!)
    m.box(31, 18, 33, 19, FLOOR, 's')   # Quiet SE Seepage Pool (3x2 clean basin!)

    # Dry mossy root-banks around West Glade, East Alcove, Stair Apron & South Vestibule
    m.box(5,  12, 9,  17, FLOOR, '.')
    m.box(28, 11, 33, 17, FLOOR, '.')
    m.box(18, 11, 21, 12, FLOOR, '.')   # Dry landing directly south of timber stairs
    m.box(15, 19, 23, 21, FLOOR, '.')   # Clean spacious south vestibule (0 trapped pockets!)
    m.box(18, 20, 20, 22, FLOOR, '.')   # Recessed burrow exit throat

    # Protect outer rock borders & clean south exit mouth
    m.cls[:2, :] = 'x'; m.ht[:2, :] = MASS
    m.cls[-3:, :] = 'x'; m.ht[-3:, :] = MASS
    m.cls[:, :3] = 'x'; m.ht[:, :3] = MASS
    m.cls[:, -3:] = 'x'; m.ht[:, -3:] = MASS
    m.box(18, 20, 20, 22, FLOOR, '.')
    m.clear_nubs()

    # Re-ensure flush pools, central mossy spring islet, stair apron & recessed exit throat
    m.box(13, 6,  14, 8,  TER,   's')
    m.box(10, 11, 17, 18, FLOOR, 's')
    m.box(18, 12, 27, 18, FLOOR, 's')
    m.box(18, 9,  20, 11, FLOOR, '.')   # Dry landing directly south of timber stairs (y=11)
    m.box(18, 14, 20, 16, FLOOR, '.')   # Central 3x3 mossy spring landing islet anchoring all 3 single-lane bridges!
    m.box(18, 5,  20, 8,  TER,   '.')
    m.box(15, 19, 23, 21, FLOOR, '.')
    m.cls[22, :18] = 'x'; m.ht[22, :18] = MASS
    m.cls[22, 21:] = 'x'; m.ht[22, 21:] = MASS
    m.box(18, 20, 20, 22, FLOOR, '.')
    m.box(5,  18, 7,  19, FLOOR, 's')
    m.box(31, 18, 33, 19, FLOOR, 's')
    m.box(8, 17, 9, 19, FLOOR, '.')

    # Central 3-Wide Rustic Timber Staircase climbing the ivy-draped earth terrace!
    m.stairs(18, 8, w=3, n=3, c='.')
    m.add_waterfall(13, 14, 8, 10)

    # True Single-Lane Rustic Wooden Footbridges anchored cleanly onto the Central Mossy Spring Islet (0 double-rail seams!)
    m.add_bridge(19, 12, 19, 13, style='bw_v', record_shadow=True)  # Central Islet -> North Stair Landing!
    m.add_bridge(19, 17, 19, 18, style='bw_v', record_shadow=True)  # South Vestibule -> Central Islet!
    m.add_bridge(21, 15, 27, 15, style='bw_h', record_shadow=True)  # Central Islet -> East Root Alcove!

    # Organic Curved Stepping Stones strictly on West Emerald Cove water ('s') stepping off Central Islet west rim!
    stone_path = [(17, 16), (16, 16), (15, 16), (14, 16), (14, 15), (13, 15), (12, 15), (11, 15), (10, 15)]
    m.add_stepping_stones(stone_path)
    m.set_exit_threshold(19, 22, style='burrow_threshold')

    m.prune_liquid_slivers(liquid_chars='wsq', protect={(13, 8), (14, 8), (13, 11), (14, 11)})
    m.patch_args = (0.52, 3.8)
    m.plan_cliffs(rows=4)
    m.prune_liquid_slivers(liquid_chars='wsq', protect={(13, 8), (14, 8), (13, 11), (14, 11)}, respect_cliffs=True)

    # Rich warm earthen burrow soil on upper root terrace vs damp dark mossy cave floor below!
    m.floor_zone(9, 5, 29, 7, 'earth', only_ht=TER)

    item1 = (28, 6)    # EXPCANDYXL — Elevated NE Root-Canopy Overlook
    item2 = (6,  13)   # ABILITYPATCH — West Bioluminescent Mushroom Glade
    item3 = (32, 14)   # TWISTEDSPOON — East Root-Woven Spring Alcove
    for pt in (arrive, exit_pt, (19, 20), (18, 21), (20, 21),
               (19, 11), (19, 12), (19, 7), (18, 16), (19, 16), (20, 15),
               (9, 15), (28, 15), (28, 16),
               item1, item2, item3):
        m.keep_clear.add(pt)

    # --- 2. Subterranean Mossy Root-Stumps, Boulders, Logs, Woodland Shrine & Glow-Fungi ---
    # ZERO outdoor sunlit oak trees (`pf_g_tree2` permanently removed!)
    for nm, px, py, sh in (
        # North Mossy Root Terrace: Woodland Shrine flanked by authentic subterranean stumps & mossy boulders!
        ('pf_shrine',   18, 3,  True),
        ('nt_stump',    11, 5,  True),   # Gnarled subterranean mossy root-stump (NW terrace!)
        ('nt_boulder',  23, 5,  True),   # Ancient moss-crusted burrow boulder (NE terrace!)
        ('cv_lamp_on',  16, 5,  True),
        ('cv_lamp_on',  22, 5,  True),
        ('cr_green_t',  26, 4,  True),
        ('nt_log',      10, 7,  True),
        # South Entry Vestibule Framing (clean open circulation along south mossy shore!)
        ('nt_log',      13, 20, True),
        ('nt_log',      22, 20, True),
        ('cv_lamp_on',  16, 18, True),
        ('cv_lamp_on',  22, 18, True),
        ('nt_bush0',    15, 20, True),
        ('nt_bush1',    23, 19, True),
        # West Bioluminescent Mushroom Glade (framing item 2 at (6, 13), 100% dry & off cliffs!)
        ('cr_green_t',  8,  12, True),
        ('cv_xsea2',    5,  13, True),
        ('nt_log',      5,  15, True),
        ('nt_bush0',    8,  16, True),
        ('nt_bush1',    9,  20, True),
        ('cv_lamp_on',  9,  16, True),
        ('L_stal',      4,  15, True),
        # East Root-Woven Spring Alcove (framing item 3 at (32, 14), 0 prop overlaps!)
        ('cv_xsea2',    29, 10, True),
        ('cr_teal_t',   28, 12, True),
        ('nt_log',      29, 17, True),
        ('nt_bush0',    33, 15, True),
        ('nt_bush1',    30, 11, True),
        ('cv_lamp_on',  29, 13, True),
        ('L_stal',      33, 12, True),
    ):
        m.put_prop(nm, px, py, shadow=sh)

    m.paint()

    # Clean mossy forest ferns (nt_fern1) scattered naturally along dry burrow banks
    rng_f = random.Random(8759)
    for y in range(5, H - 5):
        for x in range(4, W - 4):
            if (x, y) in m.keep_clear or m.cls[y, x] != '.' or m.cliff[y, x] or m.taken[y, x]:
                continue
            if m.L[1, y, x] == 0 and m.L[2, y, x] == 0 and rng_f.random() < 0.09:
                m.L[1, y, x] = P1('nt_fern1')

    # Verify all 4 wall lamps mount cleanly on row:1 faces!
    m.mount_wall_lamps([(11, 2), (27, 2), (16, 9), (24, 8)])

    m.scatter_decals([
        (['cv_fung0', 'cv_fung1'], 9),
        (['cv_kelp0', 'cv_kelp1'], 5),
        (['L_fd0', 'L_fd1', 'L_fd2'], 4),
    ], density=28, seed_off=75, avoid=m.keep_clear, max_y=H - 5)

    events = [
        {'type': 'event', 'name': 'OA way out', 'at': list(exit_pt),
         'pages': [{'trigger': 'touch', 'move': 'fixed', 'through': True,
                    'commands': [{'script': _exit_script(860, 75, 39)}]}]},
        {'type': 'item', 'at': list(item1), 'item': 'EXPCANDYXL',   'name': 'OA item 1'},
        {'type': 'item', 'at': list(item2), 'item': 'ABILITYPATCH', 'name': 'OA item 2'},
        {'type': 'item', 'at': list(item3), 'item': 'TWISTEDSPOON', 'name': 'OA item 3'},
    ]
    head = {
        '_file': '875_oa_gloamwood_burrow.yaml',
        'id': 875,
        'name': 'Gloamwood Burrow',
        'parent': 860,
        'bgm': 'Dungeon - Cave',
        'map_audio': {'bgm': 'Dungeon - Cave', 'bgs': 'Drip - Nadir'},
        'field': 'CAVE',
        'tone': [-6, 4, -4, 4],
        'metadata': {'Name': 'Gloamwood Burrow', 'Outdoor': False, 'ShowArea': True, 'BattleBack': 'cave', 'SnapEdges': True},
        'biome': 'cave',
        'encounter_step': 25,
        'fog': {'name': 'prismfall_cave', 'opacity': 24, 'blend': 0, 'zoom': 150, 'sx': 1, 'sy': 0},
    }
    comment = (
        "# 875: Gloamwood Burrow - bespoke Prismfall v2 mossy root-burrow off map 860\n"
        "# (mapgen/layouts/side_caves_v2.py; arrival (19,21), way out (19,22)).\n"
    )
    return _finalize_cave(m, 875, TID_CAVE, head, events, arrive, comment,
                          extra_targets=[('Root Terrace', (19, 6), False), ('West Glade', (7, 14), False), ('East Alcove', (30, 15), False)])


# =============================================================================
# 5. MAP 876: WYRMSCAR RIFT EMBER DEN (30x34, TS 61, :VOLCANIC)
# =============================================================================
def build_876():
    """Searing volcanic dragon-rift lava den off Wyrmscar Rift (TS 61 PF Rejuv Forge):
    jagged 4-row dark volcanic basalt cliff tiers, lush PF Magma caldera bridged by
    forged volcanic grate spans with real overhang cast shadows & cliff-over-magma AO,
    solid basalt lava-islets under every crag (ZERO floating props on magma!),
    100% reachable upper volcanic tier, ember vents, wyrm-bones, and roaring braziers."""
    W, H = 30, 34
    arrive = (15, 29)
    exit_pt = (15, 30)
    m = CraftCave(W, H, 'L', seed=8763, pool='Magma', tid=TID_FORGE,
                  wall_kit='cvL4_sc', ter_kit='cvL4_sc', stairs='L')

    # --- 1. Sculpt Organic Asymmetric Volcanic Dragon-Rift Caldera ---
    m.box(4, 10, 25, 26, FLOOR, 'w')

    # Stepped Elevated North Volcanic Dragon-Rift Tier (TER=2):
    # Main NW/Center Shelf (lip y=10 -> 4-row basalt cliff y=10..13!)
    # NE Relic Promontory  (lip y=9  -> 4-row basalt cliff y=9..12!)
    m.box(5,  2, 18, 10, TER, '.')
    m.box(18, 2, 24, 9,  TER, '.')
    m.carve_organic_mass([(5, 2), (6, 2), (5, 3), (23, 2), (24, 2), (24, 3)])
    # NW Upper Magma Fissure tucked cleanly against the NW wall (x=5..9, y=5..8) -> 0 stranded NW shelf!
    m.box(5, 5, 9, 8, TER, 'w')
    # Keep dry basalt walkway south (y=9) & east (x=10..17) completely open and reachable!
    m.box(10, 5, 17, 9, TER, '.')

    # South Scorched Entry Cleft (wide clean basalt apron so braziers & crystals never overhang magma!)
    m.box(11, 26, 19, 29, FLOOR, '.')
    m.box(14, 27, 16, 30, FLOOR, '.')

    # Asymmetric Central Obsidian Rift Island
    m.box(12, 14, 18, 22, FLOOR, '.')

    # West Magma-Rimmed Volcanic Alcove (y=15..20)
    m.box(5, 15, 8, 20, FLOOR, '.')

    # East Wyrm-Bone Volcanic Alcove (y=18..23 — staggered deeper south!)
    m.box(21, 18, 25, 23, FLOOR, '.')

    # Real Solid Basalt Lava-Islets rising out of the Magma caldera (2x2 dry stone under every crag!)
    m.box(7,  23, 9,  24, FLOOR, '.')   # SW Basalt Lava-Islet (x=7..9, y=23..24)
    m.box(20, 24, 21, 25, FLOOR, '.')   # SE Basalt Lava-Islet (x=20..21, y=24..25)
    m.box(21, 14, 22, 15, FLOOR, '.')   # NE Basalt Lava-Islet (x=21..22, y=14..15)

    # Jagged volcanic canyon pinch along outer NW, SW & SE walls (0 stray cliff-edge pockets!)
    m.box(3,  10, 4,  14, MASS, 'x')
    m.box(3,  23, 6,  29, MASS, 'x')
    m.box(24, 25, 26, 29, MASS, 'x')
    m.box(4,  25, 10, 29, MASS, 'x')
    m.box(20, 26, 25, 29, MASS, 'x')

    # Protect outer borders & clean recessed south exit mouth
    m.cls[:2, :] = 'x'; m.ht[:2, :] = MASS
    m.cls[-3:, :] = 'x'; m.ht[-3:, :] = MASS
    m.cls[:, :3] = 'x'; m.ht[:, :3] = MASS
    m.cls[:, -3:] = 'x'; m.ht[:, -3:] = MASS
    m.box(14, 27, 16, 30, FLOOR, '.')
    m.clear_nubs()

    # Re-ensure flush stair, upper fissure, islands & exit mouth
    m.box(5,  5,  9,  8,  TER,   'w')
    m.box(14, 11, 16, 14, FLOOR, '.')
    m.box(14, 7,  16, 10, TER,   '.')
    m.box(11, 26, 19, 29, FLOOR, '.')
    m.box(14, 27, 16, 30, FLOOR, '.')
    m.box(7,  23, 9,  24, FLOOR, '.')
    m.box(20, 24, 21, 25, FLOOR, '.')
    m.box(21, 14, 22, 15, FLOOR, '.')

    # Towering 4-Row Obsidian Staircase climbing the dark basalt cliff face!
    m.stairs(14, 10, w=3, n=4, c='.')

    # Forged Volcanic Grate Bridges (scheduled BEFORE props + record_shadow=True for magma overhang AO!)
    m.add_bridge(14, 23, 16, 25, style='grate', record_shadow=True)   # South Arrival -> Central Rift Island!
    m.add_bridge(9,  17, 11, 18, style='grate', record_shadow=True)   # West Magma Span -> NW Alcove!
    m.add_bridge(19, 19, 20, 20, style='grate', record_shadow=True)   # East Offset Magma Span -> SE Alcove!
    m.set_exit_threshold(15, 30, style='forged_grate')

    m.prune_liquid_slivers(liquid_chars='wsq')
    m.patch_args = (0.58, 4.0)
    m.plan_cliffs(rows=4)
    m.prune_liquid_slivers(liquid_chars='wsq', respect_cliffs=True)

    # Rich Value-Separated Volcanic Stone Floor Zones
    m.floor_zone(13, 15, 17, 21, 'cellar',   only_ht=FLOOR)
    m.floor_zone(11, 5,  23, 9,  'obsidian', only_ht=TER)
    m.floor_zone(13, 6,  18, 9,  'cellar',   only_ht=TER)

    item1 = (22, 6)    # EXPCANDYXL — Elevated NE Wyrmscar Rift Overlook
    item2 = (5,  17)   # ABILITYPATCH — West Magma-Rimmed Alcove
    item3 = (24, 21)   # MIRACLESEED — East Wyrm-Bone Alcove
    for pt in (arrive, exit_pt, (15, 28), (14, 29), (16, 29),
               (15, 14), (15, 9), (15, 22),
               (8, 17), (8, 18), (12, 17), (12, 18), (18, 19), (18, 20), (21, 19), (21, 20),
               item1, item2, item3):
        m.keep_clear.add(pt)

    # --- 2. Roaring Volcanic Braziers, Fire-Crystals, Wyrm-Bones & Grounded Lava Crags ---
    for bx, by in ((12, 26), (18, 26), (12, 14), (18, 14), (12, 6), (19, 6)):
        m.put_brazier(bx, by)

    for nm, px, py, sh in (
        # Upper Dragon-Rift Overlook (100% off north cliff row:3!)
        ('cr_red_t',     14, 4,  True),
        ('cr_orange_t',  17, 4,  True),
        ('cr_yellow_t',  21, 4,  True),
        ('pf_whalebone', 11, 5,  True),
        ('pf_whalebone', 23, 6,  True),
        ('L_stal',       11, 8,  True),
        ('wr_firering',  15, 6,  False),
        # Central Obsidian Rift Island (100% clear of all 3 bridges — 0 decapitated crystals!)
        ('wr_firering',  15, 18, False),
        ('cr_orange_t',  13, 15, True),
        ('cr_red_t',     17, 15, True),
        ('L_stal',       12, 20, True),
        ('L_stal',       17, 20, True),
        # South Entry Cleft (100% solidly seated on dry basalt!)
        ('cr_orange_t',  11, 27, True),
        ('cr_red_t',     19, 27, True),
        # West Magma-Rimmed Alcove (framing item 2 at (5, 17), 100% on dry stone!)
        ('cr_red_t',     7,  15, True),
        ('cr_orange_t',  5,  19, True),
        ('L_stal',       7,  19, True),
        # East Wyrm-Bone Alcove (framing item 3 at (24, 21))
        ('pf_whalebone', 22, 17, True),
        ('cr_yellow_t',  24, 18, True),
        ('cr_orange_t',  21, 22, True),
        # Grounded Volcanic Basalt Crags (ALL seated on real solid 2x2/3x2 dry basalt islets!)
        ('L_stal',       7,  22, False),
        ('L_rock0',      8,  23, False),
        ('L_rock1',      9,  24, False),
        ('L_rock0',      7,  24, False),
        ('L_rock1',      8,  24, False),
        ('L_rock0',      9,  23, False),
        ('L_rock1',      20, 24, False),
        ('L_rock0',      21, 24, False),
        ('L_rock0',      20, 25, False),
        ('L_rock1',      21, 25, False),
        ('L_stal',       22, 13, False),
        ('L_rock0',      21, 14, False),
        ('L_rock1',      21, 15, False),
        ('L_rock0',      22, 15, False),
    ):
        m.put_prop(nm, px, py, shadow=sh)

    m.paint()
    m.mount_wall_lamps([(11, 2), (16, 2), (21, 2), (11, 11), (19, 10)])

    m.scatter_decals([
        (['gd_crack0', 'gd_crack1'], 6),
        (['wr_ember0', 'wr_ember1', 'wr_ember2'], 5),
        (['wr_steam0', 'wr_steam1', 'wr_steam2'], 4),
        (['wr_bones0', 'wr_bones1'], 2),
        (['L_rubble0', 'L_rubble1'], 3),
    ], density=24, seed_off=76, avoid=m.keep_clear, max_y=H - 5)

    events = [
        {'type': 'event', 'name': 'OA way out', 'at': list(exit_pt),
         'pages': [{'trigger': 'touch', 'move': 'fixed', 'through': True,
                    'commands': [{'script': _exit_script(864, 20, 33)}]}]},
        {'type': 'item', 'at': list(item1), 'item': 'EXPCANDYXL',   'name': 'OA item 1'},
        {'type': 'item', 'at': list(item2), 'item': 'ABILITYPATCH', 'name': 'OA item 2'},
        {'type': 'item', 'at': list(item3), 'item': 'MIRACLESEED',  'name': 'OA item 3'},
    ]
    head = {
        '_file': '876_oa_wyrmscar_rift_ember_den.yaml',
        'id': 876,
        'name': 'Wyrmscar Rift Ember Den',
        'parent': 864,
        'bgm': 'Dungeon - Deep',
        'map_audio': {'bgm': 'Dungeon - Deep', 'bgs': 'Lava - Ashkaar'},
        'field': 'VOLCANIC',
        'tone': [14, -6, -16, 6],
        'metadata': {'Name': 'Wyrmscar Rift Ember Den', 'Outdoor': False, 'ShowArea': True, 'BattleBack': 'cave', 'SnapEdges': True},
        'biome': 'cave',
        'encounter_step': 25,
        'fog': {'name': 'prismfall_cave', 'opacity': 28, 'blend': 1, 'zoom': 170, 'sx': 1, 'sy': -1},
    }
    comment = (
        "# 876: Wyrmscar Rift Ember Den - bespoke Prismfall v2 volcanic lava den off map 864\n"
        "# (mapgen/layouts/side_caves_v2.py; arrival (15,29), way out (15,30)).\n"
    )
    return _finalize_cave(m, 876, TID_FORGE, head, events, arrive, comment,
                          extra_targets=[('Upper Tier', (15, 8), False), ('West Alcove', (6, 18), False), ('East Alcove', (23, 20), False)],
                          water_cliff_shadows=True)


# =============================================================================
# Single-Map Targeted Compiler (Touches ONLY Map{719,727,729,875,876}.rxdata!)
# =============================================================================
SPEC_FILES = {
    719: ('719_oa_yesterday_s_road_dusk_hole.yaml',  (15, 21)),
    727: ('727_oa_vertebrae_sunken_cellar.yaml',     (15, 25)),
    729: ('729_oa_yesterday_s_road_gloam_cut.yaml',  (19, 29)),
    875: ('875_oa_gloamwood_burrow.yaml',            (19, 21)),
    876: ('876_oa_wyrmscar_rift_ember_den.yaml',     (15, 29)),
}


def compile_five_maps():
    """Compile ONLY the 5 target specs directly into maps_out/Data/MapNNN.rxdata
    using build.py's prepare() + build_map() without touching MapInfos, atmosphere, or PBS."""
    ctx = B.Ctx()
    specs = []
    for mid, (fn, _arr) in SPEC_FILES.items():
        path = os.path.join(HERE, 'specs', fn)
        s = yaml.safe_load(open(path, encoding='utf-8'))
        s['_file'] = fn
        B.prepare(s, ctx)
        specs.append(s)
    out_dir = os.path.join(ROOT, 'maps_out', 'Data')
    os.makedirs(out_dir, exist_ok=True)
    for s in specs:
        m = B.build_map(s, ctx)
        out_path = os.path.join(out_dir, f'Map{s["id"]:03d}.rxdata')
        M.dump_file(m, out_path)
        m2 = M.load_file(out_path)
        assert m2.width == m.width and m2.height == m.height and len(m2.events) == len(m.events)
        ts = R.tilesets()[m2.tileset_id]
        for ev in m2.events.values():
            if ev.name.startswith('OA item'):
                assert B.cell_passable(m2.data.data, ts, ev.x, ev.y), f'Item {ev.name} on impassable tile!'
        print(f'  [COMPILED] Map{s["id"]:03d}.rxdata  {m2.width}x{m2.height}  ts={m2.tileset_id}  events={len(m2.events)}')
    assert not ctx.warnings, f'build_map warnings: {ctx.warnings}'
    assert getattr(ctx, 'material_bad', 0) == 0, 'material_check failed!'
    assert getattr(ctx, 'slab_bad', 0) == 0, 'slab_check failed!'
    assert getattr(ctx, 'pass_bad', 0) == 0, 'pass_check failed!'
    print('  [COMPILE-OK] 0 warnings, 0 material/slab/pass errors (only Map{719,727,729,875,876}.rxdata updated!).')


# =============================================================================
# Compact Proof Sheet Renderer (Full Map + Exact 512x384 Live Arrival Camera!)
# =============================================================================
def render_proof_sheet(out_path='/tmp/qa_5_side_caves.jpg'):
    """Render a compact JPEG proof sheet (<= 220 KB) with:
      - Row 1: Full-map mood-toned renders of all 5 caves with A (green), E (cyan), 1/2/3 (gold) markers
      - Row 2: Exact 512x384 (16x12 tile) live RMXP arrival camera viewport crops centered on arrival!"""
    col_w = 340
    top_h = 310
    vp_w, vp_h = 340, 255
    pad = 12
    hdr = 28
    W_tot = pad + 5 * (col_w + pad)
    H_tot = hdr + top_h + hdr + vp_h + pad + 18

    canvas = Image.new('RGB', (W_tot, H_tot), (16, 17, 22))
    draw = ImageDraw.Draw(canvas)

    for idx, (mid, (fn, arrive)) in enumerate(SPEC_FILES.items()):
        rx_path = os.path.join(ROOT, 'maps_out', 'Data', f'Map{mid:03d}.rxdata')
        sp = yaml.safe_load(open(os.path.join(HERE, 'specs', fn), encoding='utf-8'))
        rmap = M.load_file(rx_path)
        raw_img = R.render(rmap, events=False)
        ball = R.charframe('Object ball', 0, 2, 0)
        if ball is not None:
            for e in sp['events']:
                if e.get('type') == 'item':
                    ix, iy = e['at']
                    px = ix * 32 + 16 - ball.width // 2
                    py = iy * 32 + 32 - ball.height
                    raw_img.alpha_composite(ball, (max(0, px), max(0, py)))

        mood_img = R.mood(raw_img, sp.get('tone'), sp.get('fog')).convert('RGB')

        # Exact 512x384 (16x12 tiles) RMXP Arrival Camera Viewport Crop
        mw, mh = rmap.width, rmap.height
        ax, ay = arrive
        vx0 = max(0, min(mw - 16, ax - 8))
        vy0 = max(0, min(mh - 12, ay - 6))
        vp_full = mood_img.crop((vx0 * 32, vy0 * 32, (vx0 + 16) * 32, (vy0 + 12) * 32))
        assert vp_full.size == (512, 384)
        vp_draw = ImageDraw.Draw(vp_full)
        pax, pay = (ax - vx0) * 32 + 16, (ay - vy0) * 32 + 16
        vp_draw.ellipse([pax - 8, pay - 8, pax + 8, pay + 8], outline=(90, 255, 140), width=2)
        vp_scaled = vp_full.resize((vp_w, vp_h), Image.LANCZOS)

        # Full-Map Annotated Render
        full_ann = mood_img.copy()
        fd = ImageDraw.Draw(full_ann)

        def _badge(tx, ty, ch, col):
            cx, cy = tx * 32 + 16, ty * 32 + 16
            fd.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=(15, 15, 20), outline=col, width=3)
            fd.text((cx - 3, cy - 5), ch, fill=col)

        _badge(ax, ay, 'A', (90, 255, 130))
        for e in sp['events']:
            ex, ey = e['at']
            nm = e.get('name', '')
            if nm == 'OA way out':
                _badge(ex, ey, 'E', (80, 235, 255))
            elif nm.startswith('OA item '):
                _badge(ex, ey, nm[-1], (255, 215, 70))

        scale = min(col_w / full_ann.width, top_h / full_ann.height)
        fw, fh = int(full_ann.width * scale), int(full_ann.height * scale)
        full_scaled = full_ann.resize((fw, fh), Image.LANCZOS)

        ox = pad + idx * (col_w + pad)
        draw.text((ox, 7), f'{mid}: {sp["name"]} ({mw}x{mh}, TS{rmap.tileset_id})', fill=(255, 230, 150))
        canvas.paste(full_scaled, (ox + (col_w - fw) // 2, hdr + (top_h - fh) // 2))

        ry2 = hdr + top_h + 8
        draw.text((ox, ry2), f'512x384 Arrival Cam @ ({ax},{ay}) -> view ({vx0}..{vx0+15},{vy0}..{vy0+11})', fill=(160, 225, 255))
        canvas.paste(vp_scaled, (ox, ry2 + 20))

    for q in (84, 78, 72, 66):
        canvas.save(out_path, format='JPEG', quality=q, optimize=True)
        sz = os.path.getsize(out_path)
        if sz <= 220_000:
            break
    print(f'Wrote {out_path} ({canvas.size[0]}x{canvas.size[1]}, {sz:,} bytes, q={q})')
    return out_path, sz


def main():
    build_719()
    build_727()
    build_729()
    build_875()
    build_876()
    if '--compile' in sys.argv or len(sys.argv) == 1:
        compile_five_maps()
    proof_out = '/tmp/qa_5_side_caves.jpg'
    if '--proof' in sys.argv:
        i = sys.argv.index('--proof')
        if i + 1 < len(sys.argv):
            proof_out = sys.argv[i + 1]
    render_proof_sheet(proof_out)


if __name__ == '__main__':
    main()
