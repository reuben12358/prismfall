#!/usr/bin/env python3
"""mapgen/layouts/ruin_route.py — Act 6 Batch 6A (Part A): The Ruin Route (4 Maps: 960, 961, 962, 963).

Companion module `mapgen/layouts/postgame_sanctuaries.py` builds the 4 Postgame Mythic Sanctuaries (900, 901, 905, 910).

Native Prismfall v2 Ruin Route Grand Architecture Standard:
  - 960 The Ledger Hall (35x35, TS 59 PF Rejuv Manor, :BLEED, biome: interior)
      * Haunting shattered golden-stone Imperial Mirror-Archive bathed in :BLEED resonance:
        vaulted obsidian-and-gold masonry (`cvZ`/`cvS`), flanking abyssal chasms (`lm_deep0..5`) with
        towering broken pillars & golden pylons, elevated white-gold marble central Nave (`lm_plaza`,
        `lm_inlay_*`, fractured `lm_sun` sunburst mosaic + `mn_oculus`), 23 epitaph Ledger graves/tablets
        wired to live `Prismfall::Ledger.show` & `Prismfall::Ledger.ruin_progress`, shattered golden chain
        pedestals (`lm_cradle_cracked`, `cv_chain`), flickering spectral braziers (`fw_brazier`, `mn_candelabra`),
        The Reflection (R1 Mirror Battle `[REFLECTION, "???"]` on `:INVERSE`), Archseer Dask (`GO_R_WELCOME_BEHIND`
        with double confirm), Aurelius's Mirror Echo (`42_SCRIPT_RUIN_KING.md`), clean interior wall-base AO!
      * Safe Mirrorwalk Hub linking:
          - South Bleed Veil Portal -> 483 Upper Crownhaven (36, 26) or 522 Glassed Orchard (3, 36)
          - West Mirror Arch -> 961 Glassed Orchard - Ruin
          - East Mirror Arch -> 962 Aurelia - Gilded Chain Foundry
          - North Golden Mirror Arch -> 963 Crownhaven - Ruined Crown
  - 961 Glassed Orchard - Ruin (36x34, TS 59 PF Rejuv Manor, :BLEED, biome: interior)
      * Vitrified nightmare echo of 522 The Glassed Orchard at full Bleed intensity:
        enclosed ruined-rock & crimson-violet Bleed Veil perimeter (`cvZ`/`cvS`, `lm_veil0..2`),
        structured rows of petrified glass apple trees (`pf_g_tree2_ice`, `pf_g_tree4_ice`, `pf_g_tree4p_ice`)
        converging on the towering Elder Vitrified Tree (`pf_g_elder_ice`), crimson-violet bleed fissures
        (`lm_bleed0..2`, `gd_crack0/1`, `gd_shard0..2`, `mn_shards`), elevated NE ruined Pruett Farmhouse
        hearthstone terrace (`nr_ruin`, `mn_fire`, `mn_pane_broken`), Juno's vitrified `GO_ORCHARD` echo,
        Biscuit glass figurine (`Followers/SKWOVET`), Larch's crossed-out notebook echo, optional Giratina
        Restraint Trial memory (`Prismfall::Bosses.wild_battle(:GIRATINA_ORIGIN_TRIAL)`), clean interior AO!
  - 962 Aurelia - Gilded Chain Foundry (36x36, TS 61 PF Rejuv Forge, :BLEED, biome: interior)
      * Monumental ruined obsidian-and-gold foundry of King Aurelius's Gilded Chain:
        twin animated `PF Magma` molten-prism forge channels framed by forged-iron abutments (`T_CURB_PIER`)
        & spanned by walkable `lm_grate` iron grates, elevated central golden-marble Plate Reliquary Dais
        (`lm_plaza`, `lm_inlay_*`, `lm_sun`, `lm_core`, `lm_cradle_plate`, `cv_chain`), West Voss Salvage Bay
        replaying R3's kneeling breakdown (`42_SCRIPT_RUIN_KING.md`), East Clenched-Fist Gilded Throne Alcove
        (`GO_THE_THRONE` callback), Sunguard (`Followers/GOLURK`) & Regalia (`Followers/AEGISLASH`) treasury
        statues, Chain-Tempering ritual (`S662`), clean interior wall-base AO!
  - 963 Crownhaven - Ruined Crown (48x44, TS 55 PF Rejuv City, :BLEED, biome: city, rubric: true)
      * Shattered 3-tier caldera summit of Crownhaven under the Ruin King timeline:
        5-row fractured imperial marble & obsidian cliffs (`lmw5_rr` & `rw5_rr`), **ZERO automated outdoor
        cast-shadow strips**, value-separated tiers (cool shattered slate Tier 1 -> weathered ashlar &
        pylon colonnade Tier 2 -> gleaming gold-inlaid Crown Summit over cracked-glass abyssal sky Tier 3),
        breached `gt_gate6`, `wr_tower_wreck`, `nr_col`/`nr_colfall`, broken `lm_sun` prism ring & `lm_core`,
        climactic R7 Ruin Crown confrontation (`42_SCRIPT_RUIN_KING.md` verbatim!):
          - Voss in the Golden Chain (`:ruin_voss` -> `:spare` or `:abandon`)
          - Gilded King Aurelius (`GO_R_KNEEL` or battle `[GILDED_AURELIUS, "Aurelius"]` on `:PRISM_ARENA` + Inverse!)
          - The Unmaking Mirror (`:ruin_walk` -> `:me` `END_UNMAKING` or `:reflection` `END_REFLECTION`!)

Run:
    /usr/bin/python3 -I mapgen/layouts/ruin_route.py
"""
import os
import random
import re
import subprocess
import sys
import tempfile
import types
from collections import deque

import numpy as np
import yaml

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import rkit as K
from rkit import P1, STAMPS
import lumenkit as LK  # registers lmw / cvZ / cvY / cvQ kits
from cavekit import Cave, FLOOR, TER, PIT, MASS
from manor import Manor
import rcompose as RC
import render as R
import passguard as PG
import craftkit as CK
import depthkit as DK
from terrain import NB2AUTO

RAW_DIR = os.path.join(HERE, 'data', 'raw')
SPEC_DIR = os.path.join(HERE, 'specs')

TID_CITY = 55
TID_MANOR = 59
TID_FORGE = 61

# Local Act 6 Ruin Route switches (reserved 660..669 — 100% free repo-wide!)
S_REFLECTION_BEATEN = 660   # 960 Reflection mirror battle cleared
S_ORCHARD_TRIAL_DONE = 661  # 961 Elder Glass Tree trial/echo settled
S_CHAIN_TEMPERED = 662      # 962 Gilded Chain Foundry resonance tempered
S_AURELIUS_DEFEATED = 663   # 963 Gilded King Aurelius defeated atop Ruined Crown
S_VOSS_CHAIN_DONE = 664     # 963 :ruin_voss choice resolved

# Forge trough / iron bridge tiles verified on TS 61
T_TROUGH_NW = 25882
T_TROUGH_N = 25883
T_TROUGH_NE = 25884
T_CURB_PIER = 25885
T_IRON_GRATE = P1('lm_grate')
T_IRON_PLATE = P1('Q_f0')

# Register 5-row fractured imperial marble & obsidian cliffs for 963 (cliff geometry ONLY — ZERO outdoor shadows!)
DK.extend_cliff_rows('lmw', total_rows=5, register_as='lmw5_rr')
_rw5 = DK.extend_cliff_rows('rw', total_rows=5, register_as='rw5_rr')
_rw5['vines'] = None
DK.extend_cliff_rows('cvZ', total_rows=5, register_as='cvZ5_rr')


# =================================================================================================
# Shared Helpers (Interior Ruin Hall, AO, Ruby Syntax, Anti-P0 Strict Verifier, Spec Writer)
# =================================================================================================
class RuinHall(Manor):
    """TS 59 / TS 61 monumental Ruin Route interior builder supporting sculpted pits, multi-tier
    marble/slate/obsidian/frosted floors, gold inlays, sunburst mosaics, and carpet layering."""

    def __init__(self, W, H, seed, wall_pal='Z', floor_pal='T', kit_default='cvZ',
                 ter_kit='lmw', tid=TID_MANOR, pool='Cave Pool'):
        Cave.__init__(self, W, H, 'F', seed, pool=pool, tid=tid)
        self.kit = {'default': kit_default, TER: ter_kit, FLOOR: kit_default}
        self.STAIRS = tuple(P1('mn_stair_' + k) for k in 'lmr')
        self.rooms = [(0, 0, W - 1, H - 1, wall_pal, floor_pal)]
        self.late = []
        self.floor_overrides = []
        self.inlay_boxes = []
        self.inlay_lines = []
        self.sun_mosaics = []
        self.pit_style = 'deep'  # 'deep' | 'magma' | 'void'

    def floor_zone(self, x0, y0, x1, y1, style='slate'):
        self.floor_overrides.append((x0, y0, x1, y1, style))

    def gold_inlay(self, x0, y0, x1, y1):
        self.inlay_boxes.append((x0, y0, x1, y1))

    def gold_line(self, pts, kind='v'):
        self.inlay_lines.append((list(pts), kind))

    def sun_mosaic(self, x, y):
        self.sun_mosaics.append((x, y))

    def stamp_late(self, name, x, y, top_rows=0, allow_pit=False, copy_l0=False):
        """Place a PF Rejuv stamp directly into self.late with explicit top-row L2 split.
        Skips baked L0 grass backing by default so props sit cleanly on marble/slate/obsidian."""
        st = STAMPS[name]
        ly = st['layers']
        h, w = len(ly[0]), len(ly[0][0])
        zs = (0, 1, 2) if copy_l0 else (1, 2)
        for dy in range(h):
            for dx in range(w):
                xx, yy = x + dx, y + dy
                if not (0 <= xx < self.W and 0 <= yy < self.H):
                    continue
                if not allow_pit and self.ht[yy, xx] == PIT:
                    continue
                for sz in zs:
                    t = int(ly[sz][dy][dx])
                    if t:
                        tz = 2 if (dy < top_rows or sz == 2) else (1 if sz == 1 else 0)
                        self.late.append((tz, xx, yy, t))

    def _apply_custom_floors(self):
        L = self.L
        plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
        pave = [P1('lm_pave%d' % i) for i in range(8)]
        low = [P1('lm_low%d' % i) for i in range(4)]
        sn_g = [P1('sn_g%d' % i) for i in range(4)]
        deep = [P1('lm_deep%d' % i) for i in range(6)]
        void_t = [P1('lm_void%d' % i) for i in range(4)]

        # Paint sculpted PIT cells (abyssal void or glowing magma)
        if (self.ht == PIT).any():
            for y in range(self.H):
                for x in range(self.W):
                    if self.ht[y, x] == PIT and not self.cliff[y, x]:
                        if self.pit_style == 'void':
                            L[0, y, x] = void_t[(x * 5 + y * 7) % 4]
                        elif self.pit_style == 'magma':
                            L[0, y, x] = K.V('Magma', 'pf')
                        else:
                            L[0, y, x] = deep[(x * 3 + y * 7) % 6]
                        L[1, y, x] = 0
                        L[2, y, x] = 0

        for x0, y0, x1, y1, style in self.floor_overrides:
            for y in range(max(0, y0), min(self.H, y1 + 1)):
                for x in range(max(0, x0), min(self.W, x1 + 1)):
                    if self.cls[y, x] != '.' or self.cliff[y, x]:
                        continue
                    if style == 'plaza':
                        L[0, y, x] = plaza[(x + y) % 2]
                    elif style == 'pave':
                        L[0, y, x] = pave[(x * 7 + y * 11) % len(pave)]
                    elif style == 'low':
                        L[0, y, x] = low[(x * 5 + y * 3) % len(low)]
                    elif style == 'slate':
                        L[0, y, x] = P1('T_f%d' % ((x * 3 + y * 5) % 4))
                    elif style == 'obsidian':
                        L[0, y, x] = P1('Z_f%d' % ((x * 3 + y * 5) % 4))
                    elif style == 'iron':
                        L[0, y, x] = P1('Q_f%d' % ((x * 3 + y * 5) % 4))
                    elif style == 'walnut':
                        L[0, y, x] = P1('H_f%d' % ((x + y) % 4))
                    elif style == 'frost':
                        L[0, y, x] = sn_g[(x * 5 + y * 7) % 4]

        for x0, y0, x1, y1 in self.inlay_boxes:
            for y in range(max(0, y0), min(self.H, y1 + 1)):
                for x in range(max(0, x0), min(self.W, x1 + 1)):
                    if self.cls[y, x] != '.' or self.cliff[y, x]:
                        continue
                    on_t, on_b = (y == y0), (y == y1)
                    on_l, on_r = (x == x0), (x == x1)
                    if not (on_t or on_b or on_l or on_r):
                        continue
                    if on_t and on_l:
                        k = 'se'
                    elif on_t and on_r:
                        k = 'sw'
                    elif on_b and on_l:
                        k = 'ne'
                    elif on_b and on_r:
                        k = 'nw'
                    elif on_t or on_b:
                        k = 'h'
                    else:
                        k = 'v'
                    L[0, y, x] = P1('lm_inlay_' + k)

        for pts, kind in self.inlay_lines:
            for x, y in pts:
                if 0 <= x < self.W and 0 <= y < self.H and self.cls[y, x] == '.' and not self.cliff[y, x]:
                    L[0, y, x] = P1('lm_inlay_' + kind)

        for sx, sy in self.sun_mosaics:
            sun_L = STAMPS['lm_sun']['layers']
            for dy in range(5):
                for dx in range(5):
                    xx, yy = sx + dx, sy + dy
                    if 0 <= xx < self.W and 0 <= yy < self.H and self.cls[yy, xx] == '.' and not self.cliff[yy, xx]:
                        if sun_L[0][dy][dx]:
                            L[0, yy, xx] = int(sun_L[0][dy][dx])
                        if sun_L[1][dy][dx]:
                            L[1, yy, xx] = int(sun_L[1][dy][dx])

    def paint(self):
        self.floor_ids = {P1('F_f%d' % v) for v in range(4)}
        Cave.paint(self)
        self.reskin()
        self._apply_custom_floors()

        carpets = {P1('mn_rug%s_%s' % (k, p)) for k in 'RBG' for p in ('nw', 'n', 'ne', 'w', 'c', 'e', 'sw', 's', 'se', 'c2')}
        carpets |= {P1('lm_carpet_' + p) for p in ('nw', 'n', 'ne', 'w', 'c', 'e', 'sw', 's', 'se')}
        stair_set = set(self.STAIRS)
        for z, x, y, t in self.late:
            if not (0 <= x < self.W and 0 <= y < self.H):
                continue
            if int(self.L[2, y, x]) in stair_set and z == 2 and t not in stair_set:
                continue
            if z == 1 and int(self.L[1, y, x]) in carpets and t not in carpets and not int(self.L[2, y, x]):
                z = 2
            self.L[z, y, x] = t

        self.paint_stairs()
        ts = self.ts()
        VB = RC.VBASE
        for y in range(self.H):
            for x in range(self.W):
                t1, t2 = int(self.L[1, y, x]), int(self.L[2, y, x])
                if t1 and t1 < VB and t2 and t2 < VB and ts['passages'][t1] & 15 == 15 and ts['passages'][t2] & 15 == 0 and ts['priorities'][t2] == 0:
                    self.L[2, y, x] = 0
        return self.L


def _apply_interior_wall_ao(Lr, tid, skip_pts=()):
    """Clean interior wall-base AO using depthkit's soft AO tile (24033) ONLY on walkable floor
    directly south of solid north walls — ZERO passability regressions."""
    import build as B
    ts = R.tilesets()[tid]
    before = DK.passability_map(Lr, tid)
    H, W = Lr.shape[1:]
    skip = set(skip_pts)
    placed = 0
    for y in range(1, H):
        for x in range(W):
            if (x, y) in skip:
                continue
            if not B.cell_passable(Lr, ts, x, y):
                continue
            if B.cell_passable(Lr, ts, x, y - 1):
                continue
            if int(Lr[1, y - 1, x]) == 0:
                continue
            if int(Lr[1, y, x]) == 0:
                Lr[1, y, x] = DK.SHAD_AO_SOFT
                placed += 1
            elif int(Lr[2, y, x]) == 0:
                t1 = int(Lr[1, y, x])
                if (ts['passages'][t1] & 0x0f) == 0 and ts['priorities'][t1] == 0:
                    Lr[2, y, x] = DK.SHAD_AO_SOFT
                    placed += 1
    after = DK.passability_map(Lr, tid)
    assert np.array_equal(before, after), 'interior wall-base AO changed passability!'
    return placed


def _fix_autotiles_single_layer(Lr):
    Z, H, W = Lr.shape
    for z in range(Z):
        layer = Lr[z]
        auto_mask = (layer >= 48) & (layer < 384)
        if not auto_mask.any():
            continue
        for slot in np.unique(layer[auto_mask] // 48):
            m = (layer >= slot * 48) & (layer < (slot + 1) * 48)
            pad = np.pad(m, 1, constant_values=True)
            for y, x in np.argwhere(m):
                b = 0
                for dx, dy, bit in ((0, -1, 1), (1, -1, 2), (1, 0, 4), (1, 1, 8),
                                    (0, 1, 16), (-1, 1, 32), (-1, 0, 64), (-1, -1, 128)):
                    if pad[y + 1 + dy, x + 1 + dx]:
                        b |= bit
                Lr[z, y, x] = int(slot * 48 + NB2AUTO[b])


def _check_ruby_syntax(events, label):
    scripts = []

    def _walk(cmds):
        for c in cmds or []:
            if isinstance(c, dict):
                if 'script' in c:
                    scripts.append(c['script'])
                for k in ('then', 'else'):
                    if k in c:
                        _walk(c[k])
                for ch in c.get('branches', []) or []:
                    _walk(ch)

    for e in events:
        if e.get('type') == 'event':
            for pg in e.get('pages') or []:
                _walk(pg.get('commands'))

    for idx, sc in enumerate(scripts):
        assert 'pbShake' not in sc, f'{label} script #{idx} uses forbidden pbShake!'
        for m_fade in re.finditer(r'pbFadeOutIn\s*(?:\{([^}]*)\}|do\b([\s\S]*?)\bend\b)', sc):
            body = m_fade.group(1) or m_fade.group(2) or ''
            assert 'pbMessage' not in body, f'{label} script #{idx} wraps pbMessage inside pbFadeOutIn!'
        for line in sc.splitlines():
            s = line.strip()
            assert not re.match(r'^return\b', s), f'{label} script #{idx} has bare return: {s!r}'
        with tempfile.NamedTemporaryFile('w', suffix='.rb', delete=False) as tf:
            tf.write(sc + '\n')
            tp = tf.name
        try:
            res = subprocess.run(['ruby', '-c', tp], capture_output=True, text=True)
            assert res.returncode == 0, f'{label} script #{idx} ruby -c FAIL:\n{res.stderr}\n---\n{sc}'
        finally:
            os.unlink(tp)


def _seal_cells(Lr, tid, coords):
    import build as B
    ts = R.tilesets()[tid]
    blk = PG.blocker(ts)
    if blk is None:
        return
    H, W = Lr.shape[1:]
    for x, y in coords:
        if 0 <= x < W and 0 <= y < H and B.cell_passable(Lr, ts, x, y):
            if int(Lr[2, y, x]) == 0:
                Lr[2, y, x] = blk
            elif int(Lr[1, y, x]) == 0:
                Lr[1, y, x] = blk


def _verify_map_strict(Lr, tid, events, start, label, check_rubric=False,
                       outdoor=False, must_be_clear=(), max_cut_pct=4.0):
    import build as B
    ts = R.tilesets()[tid]
    Z, H, W = Lr.shape
    max_tid = len(ts['passages'])
    assert (Lr[0] > 0).all(), f'{label}: void L[0] cells found!'
    assert (Lr >= 0).all() and (Lr < max_tid).all(), f'{label}: out-of-bounds tile IDs found!'

    ice_hits = [
        (z, x, y, int(Lr[z, y, x]))
        for z in range(Z) for y in range(H) for x in range(W)
        if int(Lr[z, y, x]) > 0 and ts['terrain_tags'][int(Lr[z, y, x])] == 12
    ]
    assert not ice_hits, f'{label}: unintended tag==12 slippery ice tiles: {ice_hits[:4]}'

    glow_tids = {int(t) for t in RC.resolve(np.array(STAMPS['pf_glow']['layers'], dtype=np.int32), tid).flatten() if t > 0}
    assert not np.isin(Lr, list(glow_tids)).any(), f'{label}: forbidden pf_glow detected!'
    if outdoor:
        shaft_tids = {int(t) for t in RC.resolve(np.array(STAMPS['cv_shaft']['layers'], dtype=np.int32), tid).flatten() if t > 0}
        assert not np.isin(Lr, list(shaft_tids)).any(), f'{label}: forbidden outdoor cv_shaft detected!'
        assert not np.isin(Lr, list(DK.ALL_SHADOW_TILES)).any(), f'{label}: forbidden outdoor depthkit shadow strip detected!'

    ev_pts = [tuple(e['at']) for e in events if e and e.get('at')]
    hits = PG.hits(Lr, ts, ev_pts)
    assert not hits, f'{label}: passguard hits {hits[:5]}'

    seen = {}
    for e in events:
        pt = tuple(e['at'])
        assert pt not in seen, f'{label}: duplicate event at {pt}: {seen[pt]} vs {e.get("name")}'
        seen[pt] = e.get('name') or e.get('type')

    solid_ev = set()
    for e in events:
        if e.get('type') in ('npc', 'trainer', 'mart', 'item'):
            if not e.get('hidden'):
                solid_ev.add(tuple(e['at']))
        elif e.get('type') == 'event':
            pg0 = (e.get('pages') or [{}])[0]
            g = pg0.get('graphic') or {}
            if (g.get('sprite') or g.get('tile')) and not pg0.get('through'):
                solid_ev.add(tuple(e['at']))

    for e in events:
        ax, ay = int(e['at'][0]), int(e['at'][1])
        et = e.get('type')
        if et == 'sign':
            assert not B.cell_passable(Lr, ts, ax, ay), f'{label}: sign {e.get("name")} on passable tile ({ax},{ay})!'
        elif et == 'event':
            pg0 = (e.get('pages') or [{}])[0]
            g = pg0.get('graphic') or {}
            has_gfx = bool(g.get('sprite') or g.get('tile'))
            if pg0.get('trigger', 'action') == 'action' and not has_gfx and not pg0.get('through'):
                if pg0.get('commands'):
                    assert not B.cell_passable(Lr, ts, ax, ay), f'{label}: no-gfx action {e.get("name")} on passable ({ax},{ay})!'

    for e in events:
        if e.get('type') == 'item':
            ix, iy = int(e['at'][0]), int(e['at'][1])
            if e.get('hidden'):
                assert int(Lr[2, iy, ix]) == 0, f'{label}: hidden item {e["item"]} at ({ix},{iy}) has L2={Lr[2,iy,ix]}!'
            else:
                assert B.cell_passable(Lr, ts, ix, iy), f'{label}: visible item {e["item"]} at ({ix},{iy}) blocked!'

    for cx, cy in must_be_clear:
        assert B.cell_passable(Lr, ts, cx, cy) and (cx, cy) not in solid_ev, f'{label}: clear tile ({cx},{cy}) blocked!'

    assert B.cell_passable(Lr, ts, start[0], start[1]) and start not in solid_ev, f'{label}: start {start} not walkable!'
    q = deque([start])
    vis = {start}
    while q:
        x, y = q.popleft()
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in vis and (nx, ny) not in solid_ev:
                if B.cell_passable(Lr, ts, nx, ny):
                    vis.add((nx, ny))
                    q.append((nx, ny))

    for e in events:
        ax, ay = int(e['at'][0]), int(e['at'][1])
        et = e.get('type')
        if et == 'event':
            active_pgs = [pg for pg in (e.get('pages') or []) if pg.get('commands')]
            if active_pgs and all(pg.get('trigger') in ('autorun', 'parallel') for pg in active_pgs):
                continue
        if (ax, ay) in vis:
            continue
        if any((ax + dx, ay + dy) in vis for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0))):
            continue
        raise AssertionError(f'{label}: event {e.get("name")} ({et}) at ({ax},{ay}) is UNREACHABLE!')

    all_pass = sum(1 for y in range(H) for x in range(W) if B.cell_passable(Lr, ts, x, y) and (x, y) not in solid_ev)
    cut_pct = (all_pass - len(vis)) / max(1, all_pass) * 100.0
    assert cut_pct <= max_cut_pct, f'{label}: cut_pct={cut_pct:.2f}% > {max_cut_pct}% (vis={len(vis)}/{all_pass})!'

    rub_str = ''
    if check_rubric:
        r_res = B.rubric(Lr)
        rub_str = (f' | L2={r_res["layer2"]:.1f}% L3={r_res["layer3"]:.1f}% '
                   f'bare={r_res["bare"]:.1f}% b3={r_res["bare3x3"]:.1f}% '
                   f'stk={r_res["stacks"]:.1f}% mir={r_res["mirror"]:.1f}%')
        assert r_res['layer2'] >= 55.0, f'{label}: rubric layer2 {r_res["layer2"]:.1f}% < 55%!'
        assert r_res['layer3'] >= 20.0, f'{label}: rubric layer3 {r_res["layer3"]:.1f}% < 20%!'
        assert r_res['bare'] <= 35.0, f'{label}: rubric bare {r_res["bare"]:.1f}% > 35%!'
        assert r_res['bare3x3'] <= 13.0, f'{label}: rubric bare3x3 {r_res["bare3x3"]:.1f}% > 13%!'
        assert r_res['stacks'] >= 10.0, f'{label}: rubric stacks {r_res["stacks"]:.1f}% < 10%!'
        assert r_res['mirror'] < 15.0, f'{label}: rubric mirror {r_res["mirror"]:.1f}% >= 15%!'

    _check_ruby_syntax(events, label)
    print(f'  [STRICT OK] {label}: {W}x{H}, vis={len(vis)}/{all_pass} (cut={cut_pct:.2f}%), 0 over_trigger, 0 passguard, 0 ruby errors{rub_str}')


def _write_spec(mid, Lr, spec, filename, header):
    os.makedirs(RAW_DIR, exist_ok=True)
    os.makedirs(SPEC_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, f'{mid:03d}.npy'), Lr.astype(np.int16))
    spec = dict(spec)
    spec['raw'] = f'data/raw/{mid:03d}.npy'
    with open(os.path.join(SPEC_DIR, filename), 'w', encoding='utf-8') as f:
        f.write(header)
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print(f'Wrote specs/{filename} and data/raw/{mid:03d}.npy ({Lr.shape[2]}x{Lr.shape[1]})')


def _sign(name, at, text):
    return {'type': 'sign', 'name': name, 'at': list(at), 'post': False, 'text': text}


def _visible_item(at, item_id, name='Item'):
    return {'type': 'item', 'name': name, 'at': list(at), 'item': item_id, 'hidden': False}


def _hidden_item(at, item_id, name='HiddenItem'):
    return {'type': 'item', 'name': name, 'at': list(at), 'item': item_id, 'hidden': True}


def _heal_brazier_script(intro_text):
    return (
        f'pbMessage(_INTL("{intro_text}"))\n'
        'if pbConfirmMessage(_INTL("Hold your hands over the cold spectral flame to restore your party?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $player.heal_party if $player\n'
        '  end\n'
        '  pbMessage(_INTL("Your party\'s HP and PP were fully restored. The flame does not warm your fingers."))\n'
        'end'
    )


# =================================================================================================
# 1. MAP 960 — THE LEDGER HALL (35x35, TS 59 PF Rejuv Manor, :BLEED)
# =================================================================================================
def build_960():
    W, H = 35, 35
    m = RuinHall(W, H, seed=960, wall_pal='Z', floor_pal='T', kit_default='cvZ', ter_kit='lmw', tid=TID_MANOR)
    m.pit_style = 'deep'

    # Sculpted vaulted archive silhouette:
    # - Recessed abyssal chasm bays flanking the central nave (PIT -> lm_deep0..5)
    m.box(3, 5, 31, 29, PIT, 'p')
    # - Elevated North Golden Mirrorwalk Apse & Central Ledger Dais (TER, ht=2 -> white-gold marble!)
    m.box(12, 4, 22, 14, TER, '.')
    # - Central Processional Causeway spanning the abyssal archive nave (FLOOR, ht=1)
    m.box(14, 15, 20, 26, FLOOR, '.')
    # - South Arrival Vestibule & Bleed Veil Entrance Hall (FLOOR, ht=1)
    m.box(8, 25, 26, 31, FLOOR, '.')
    m.box(15, 32, 19, 33, FLOOR, '.')
    # - West Cloister Gallery of Epitaphs (leading to West Mirror Arch -> 961 Glassed Orchard - Ruin!)
    m.box(4, 12, 11, 22, FLOOR, '.')
    m.box(11, 16, 14, 19, FLOOR, '.')  # West stone bridge joining cloister to central nave
    # - East Cloister Gallery of Epitaphs (leading to East Mirror Arch -> 962 Gilded Chain Foundry!)
    m.box(23, 12, 30, 22, FLOOR, '.')
    m.box(20, 16, 23, 19, FLOOR, '.')  # East stone bridge joining cloister to central nave

    # Grand marble stairs ascending from central nave (y=16) up onto the Golden Ledger Dais (y=14)
    m.stairs(15, 14, w=5, n=3, c='.')
    m.plan_cliffs(rows=3)

    # Value-separated Ruin Archive flooring:
    # Elevated Dais = gleaming ivory-gold imperial marble ('plaza')
    # Nave & Bridges = weathered ashlar ('pave')
    # Outer Cloisters & South Vestibule = solemn dark slate ('slate')
    m.floor_zone(12, 4, 22, 14, 'plaza')
    m.floor_zone(14, 15, 20, 25, 'pave')
    m.floor_zone(11, 16, 14, 19, 'pave')
    m.floor_zone(20, 16, 23, 19, 'pave')
    m.floor_zone(8, 25, 26, 33, 'slate')
    m.floor_zone(4, 12, 11, 22, 'slate')
    m.floor_zone(23, 12, 30, 22, 'slate')

    # Gold Imperial Inlays & Fractured Sunburst Mosaic
    m.gold_inlay(13, 5, 21, 13)
    m.gold_inlay(10, 26, 24, 30)
    m.gold_line([(15, y) for y in range(17, 26)], kind='v')
    m.gold_line([(19, y) for y in range(17, 26)], kind='v')
    m.sun_mosaic(15, 8)

    # Royal Crimson Archive Runner along the south vestibule & central causeway
    m.rug('R', 16, 18, 18, 32, medallion=False)
    m.rug('B', 15, 5, 19, 7, medallion=False)

    # Crimson-violet :BLEED floor fracture seams & shattered glass shards on walkable stone ONLY!
    bleed_t = [P1('lm_bleed0'), P1('lm_bleed1'), P1('lm_bleed2')]
    shards_t = P1('mn_shards')
    for idx, (bx, by) in enumerate([
        (13, 27), (21, 27), (11, 29), (23, 29), (15, 22), (19, 22),
        (13, 11), (21, 11), (8, 15), (9, 20), (25, 15), (26, 20),
        (14, 7), (20, 7), (12, 17), (22, 17),
    ]):
        m.late.append((1, bx, by, bleed_t[idx % 3]))
    for sx, sy in ((12, 26), (22, 26), (14, 13), (20, 13), (7, 19), (27, 19), (15, 29), (19, 29)):
        m.late.append((1, sx, sy, shards_t))

    # Abyssal Chasm Architecture: towering golden pylons, broken columns & shimmering Bleed Veils in PIT!
    for px, py in ((6, 6), (9, 7), (25, 7), (28, 6), (6, 24), (27, 24)):
        m.stamp_late('lm_pylon', px, py, top_rows=2, allow_pit=True)
    for cx, cy in ((11, 21), (23, 21), (10, 10), (24, 10)):
        m.stamp_late('nr_col', cx, cy, top_rows=1, allow_pit=True)
    for fx, fy in ((4, 9), (28, 9)):
        m.stamp_late('nr_colfall', fx, fy, allow_pit=True)
    # Shimmering Bleed Veil curtains (pri=2) hovering along the chasm edges & south Bleed threshold
    veil_t = [P1('lm_veil0'), P1('lm_veil1'), P1('lm_veil2')]
    for vx in (16, 17, 18):
        m.late.append((2, vx, 32, veil_t[vx % 3]))
    for vx in range(4, 11):
        m.late.append((2, vx, 11, veil_t[vx % 3]))
    for vx in range(24, 31):
        m.late.append((2, vx, 11, veil_t[vx % 3]))

    # North Golden Apse: Clear Oculus, Tall Haunted Mirrors flanking the North Ruined Crown Arch,
    # Shattered Golden Chain Pedestals & Spectral Braziers
    m.stamp_late('mn_oculus', 16, 4, top_rows=1, allow_pit=True)
    m.stamp_late('mn_mirror', 14, 5, top_rows=1)
    m.stamp_late('mn_mirror', 20, 5, top_rows=1)
    m.stamp_late('lm_cradle_cracked', 13, 7, top_rows=1)
    m.stamp_late('lm_cradle_cracked', 21, 7, top_rows=1)
    m.late.append((1, 13, 9, P1('cv_chain')))
    m.late.append((1, 21, 9, P1('cv_chain')))
    m.stamp_late('fw_brazier', 13, 11, top_rows=1)
    m.stamp_late('fw_brazier', 21, 11, top_rows=1)

    # Central Ledger Archive Pedestal (solid mn_plinth at (17, 21)) & flanking spectral candelabras
    m.stamp_late('mn_plinth', 17, 21, top_rows=0)
    m.stamp_late('mn_candelabra', 15, 20, top_rows=1)
    m.stamp_late('mn_candelabra', 19, 20, top_rows=1)
    m.stamp_late('mn_candelabra', 14, 25, top_rows=1)
    m.stamp_late('mn_candelabra', 20, 25, top_rows=1)
    m.stamp_late('fw_brazier', 11, 26, top_rows=1)   # Rest & Healing Spectral Brazier!
    m.stamp_late('fw_brazier', 23, 26, top_rows=1)

    # 23 Epitaph Ledger Tablets / Graves arrayed down West Cloister & East Cloister!
    for gx in (6, 8, 10):
        m.late.append((1, gx, 13, P1('mn_grave_l')))
        m.late.append((1, gx + 1, 13, P1('mn_grave_r')))
    for gx in (6, 8):
        m.late.append((1, gx, 21, P1('mn_grave_l')))
        m.late.append((1, gx + 1, 21, P1('mn_grave_r')))
    for gx in (23, 25, 27):
        m.late.append((1, gx, 13, P1('mn_grave_l')))
        m.late.append((1, gx + 1, 13, P1('mn_grave_r')))
    for gx in (25, 27):
        m.late.append((1, gx, 21, P1('mn_grave_l')))
        m.late.append((1, gx + 1, 21, P1('mn_grave_r')))

    # West & East Mirrorwalk Portal Framing (Mirrors + Shimmering Veils inside x=5..29 walkable bounds)
    m.stamp_late('mn_mirror', 5, 15, top_rows=1)
    m.stamp_late('mn_mirror', 5, 18, top_rows=1)
    m.late.append((2, 5, 17, veil_t[0]))
    m.stamp_late('mn_mirror', 29, 15, top_rows=1)
    m.stamp_late('mn_mirror', 29, 18, top_rows=1)
    m.late.append((2, 29, 17, veil_t[1]))
    m.late.append((2, 17, 6, veil_t[2]))

    # South Vestibule broken pillars & statues
    m.stamp_late('nr_col', 9, 29, top_rows=1)
    m.stamp_late('nr_col', 25, 29, top_rows=1)
    m.stamp_late('mn_statue', 13, 30, top_rows=1)
    m.stamp_late('mn_statue', 21, 30, top_rows=1)

    L = m.paint()
    Lr = RC.resolve(L, TID_MANOR)
    _fix_autotiles_single_layer(Lr)
    # Clean interior wall-base AO (skip portal mats)
    _apply_interior_wall_ao(Lr, TID_MANOR, skip_pts=[(16, 33), (17, 33), (18, 33), (17, 6), (5, 17), (29, 17)])

    # ---- Events ----
    E = []

    # 1. South Bleed Veil Return Portal (choice -> 483 Upper Crownhaven or 522 Glassed Orchard)
    exit_rb = (
        'ch = pbMessage(_INTL("The Bleed Veil hums like struck glass. Step back through to Velmora?"), [\n'
        '  _INTL("Upper Crownhaven (Basilica Close)"),\n'
        '  _INTL("The Glassed Orchard"),\n'
        '  _INTL("Remain in the Ledger Hall")\n'
        '], 3)\n'
        'if ch == 0\n'
        '  pbSEPlay("Door exit", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 483\n'
        '    $game_temp.player_new_x = 36\n'
        '    $game_temp.player_new_y = 26\n'
        '    $game_temp.player_new_direction = 2\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'elsif ch == 1\n'
        '  pbSEPlay("Door exit", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 522\n'
        '    $game_temp.player_new_x = 3\n'
        '    $game_temp.player_new_y = 36\n'
        '    $game_temp.player_new_direction = 4\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'else\n'
        '  pbMoveRoute($game_player, [PBMoveRoute::UP], true)\n'
        'end'
    )
    for idx, ex in enumerate((16, 17, 18)):
        E.append({
            'type': 'event', 'name': f'Exit Bleed Veil {idx + 1}', 'at': [ex, 33],
            'pages': [{'trigger': 'touch', 'through': True, 'commands': [{'script': exit_rb}]}],
        })

    # 2. West Mirrorwalk Portal -> 961 Glassed Orchard - Ruin
    E.append({
        'type': 'warp', 'name': 'Mirrorwalk to Glassed Orchard Ruin', 'at': [5, 17],
        'to': {'map': 961, 'x': 6, 'y': 29, 'dir': 'right'}, 'se': 'Door enter',
    })
    # 3. East Mirrorwalk Portal -> 962 Aurelia - Gilded Chain Foundry
    E.append({
        'type': 'warp', 'name': 'Mirrorwalk to Gilded Chain Foundry', 'at': [29, 17],
        'to': {'map': 962, 'x': 17, 'y': 32, 'dir': 'up'}, 'se': 'Door enter',
    })
    # 4. North Golden Mirror Portal -> 963 Crownhaven - Ruined Crown
    E.append({
        'type': 'warp', 'name': 'Mirrorwalk to Ruined Crown', 'at': [17, 6],
        'to': {'map': 963, 'x': 24, 'y': 39, 'dir': 'up'}, 'se': 'Door enter',
    })

    # 5. Central Ledger Pedestal (solid mn_plinth at (17, 21) -> live Prismfall::Ledger.show!)
    ledger_rb = (
        'found, total = (Prismfall::Ledger.ruin_progress rescue [0, 23])\n'
        'unlocked = (Prismfall::Ledger.ruin_unlocked? rescue false)\n'
        'pbMessage(_INTL("THE MIRROR-ARCHIVE LEDGER — Every epitaph you ever earned is carved in silver ink upon glass pages. ({1}/{2} graves recorded.)", found, total))\n'
        'if unlocked || $game_switches[193]\n'
        '  pbMessage(_INTL("The Black Case hums at your belt. All three Mirrorwalk arches stand open: West to the Glassed Orchard, East to the Chain Foundry, North to the Ruined Crown."))\n'
        'end\n'
        'if defined?(Prismfall::Ledger) && Prismfall::Ledger.respond_to?(:show)\n'
        '  Prismfall::Ledger.show if pbConfirmMessage(_INTL("Open the cross-save Ledger?"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Central Ledger Pedestal', 'at': [17, 21],
        'pages': [{'trigger': 'action', 'commands': [{'script': ledger_rb}]}],
    })

    # 6. The Reflection (Canon R1 confrontation + Mirror Battle [REFLECTION, "???"] on :INVERSE!)
    refl_rb = (
        'if $game_switches[660]\n'
        '  pbMessage(_INTL("\\\\pf[REFLECTION,neutral]Reflection: Twenty-three graves, and still we keep walking. East to the Chain. West to the Orchard. North to the King behind the glass."))\n'
        '  if pbConfirmMessage(_INTL("Spar with your Reflection across the Inverse glass again?"))\n'
        '    setBattleRule("field", :INVERSE)\n'
        '    setBattleRule("canLose")\n'
        '    TrainerBattle.start(:REFLECTION, "???")\n'
        '  end\n'
        'else\n'
        '  pbSEPlay("Anim/Darkness6", 85, 95) rescue nil\n'
        '  $game_screen.start_flash(Color.new(175, 165, 215, 155), 14) rescue nil\n'
        '  pbMoveRoute($game_map.events[@event_id], [PBMoveRoute::TURN_TOWARD_PLAYER, PBMoveRoute::JUMP, 0, 0]) rescue nil\n'
        '  pbWait(0.35)\n'
        '  pbMessage(_INTL("Your own shadow detaches from the cracked sunburst mosaic and stands facing you. Every line of its coat is mirrored."))\n'
        '  pbMessage(_INTL("\\\\pf[REFLECTION,neutral]Reflection: Yet not... too scared I\'m... me show."))\n'
        '  pbMessage(_INTL("\\\\pf[REFLECTION,neutral]Reflection: You have no Imprint in Velmora. In here, you have twenty-three."))\n'
        '  pbMessage(_INTL("\\\\pf[REFLECTION,neutral]Reflection: We died on the ferry. We died in the orchard. We died on the throne. Let\'s see if you still remember how to win."))\n'
        '  if pbConfirmMessage(_INTL("Face your Reflection in an Inverse mirror battle?"))\n'
        '    setBattleRule("field", :INVERSE)\n'
        '    setBattleRule("canLose")\n'
        '    if TrainerBattle.start(:REFLECTION, "???")\n'
        '      $game_switches[660] = true\n'
        '      pbSEPlay("Anim/Darkness2", 65, 115) rescue nil\n'
        '      pbMoveRoute($game_map.events[@event_id], [PBMoveRoute::TURN_TOWARD_PLAYER]) rescue nil\n'
        '      pbWait(0.3)\n'
        '      pbMessage(_INTL("\\\\pf[REFLECTION,neutral]Reflection: Good. Then finish it. All of it."))\n'
        '    else\n'
        '      pbMessage(_INTL("\\\\pf[REFLECTION,neutral]Reflection: Again. We have all the glass in the world."))\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'The Reflection', 'at': [17, 10],
        'pages': [{'graphic': {'sprite': 'pf_reflection_pc', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': refl_rb}]}],
    })

    # 7. Archseer Dask (Canon R1 greeting + optional GO_R_WELCOME_BEHIND with double warning!)
    dask_rb = (
        'pbMessage(_INTL("\\\\pf[DASK,neutral]Archseer Dask: Welcome, behind. You looked. I told you never to look. I\'m glad one of us disobeys."))\n'
        'pbMessage(_INTL("\\\\pf[DASK,neutral]Archseer Dask: This hall is where the Glass keeps its receipts. Every grave along those cloisters is a door you walked through and never came back from."))\n'
        'if pbConfirmMessage(_INTL("Archseer Dask tilts his head. \\"You could stay here, behind the Glass, where nothing breaks anymore. Shall I close the door for you?\\""))\n'
        '  if pbConfirmMessageSerious(_INTL("WARNING: Staying behind the Glass ends your journey here (Game Over: Welcome, Behind). Stay anyway?"))\n'
        '    if defined?(Prismfall) && Prismfall.respond_to?(:game_over)\n'
        '      Prismfall.game_over(:GO_R_WELCOME_BEHIND)\n'
        '    else\n'
        '      pbMessage(_INTL("You stayed behind the Glass. It remembers those who stay perfectly, and forgets them a little more each day."))\n'
        '    end\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[DASK,smug]Archseer Dask: Wise. The Gilded King is watching through the northern glass anyway."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Archseer Dask', 'at': [13, 27],
        'pages': [{'graphic': {'sprite': 'DASK', 'dir': 'right'}, 'trigger': 'action', 'commands': [{'script': dask_rb}]}],
    })

    # 8. Aurelius's Mirror Voice on the Left North Mirror (solid mn_mirror base at (14, 6))
    aur_mirror_rb = (
        'pbSEPlay("Ring Glass Harmonic", 80, 95) rescue nil\n'
        '$game_screen.start_flash(Color.new(255, 210, 95, 165), 14) rescue nil\n'
        'pbWait(0.35)\n'
        'pbMessage(_INTL("\\\\pf[AURELIUS,happy]Gilded King Aurelius: Ha! Twenty-three graves, and you wear your own corpse for a shadow."))\n'
        'pbMessage(_INTL("\\\\pf[AURELIUS,smug]Gilded King Aurelius: Three centuries of drowned fish, and at last something worth looking at. Bring that hollow chest north when you are ready."))\n'
    )
    E.append({
        'type': 'event', 'name': 'Aurelius Mirror Window', 'at': [14, 6],
        'pages': [{'trigger': 'action', 'commands': [{'script': aur_mirror_rb}]}],
    })

    # 9. Epitaph Plaques on solid grave stones (0 over_trigger!)
    E.append(_sign('West Epitaphs Act I-II', [8, 13],
                   'EPITAPHS I-VIII — "Homeward" · "Two in the Orchard" · "Curtain Call" · "Live Wire" · "Sinkfield" · "Sweet Tooth" · "Let Them Listen" · "Pull the Nail". Every stone bears your footprints.'))
    E.append(_sign('West Epitaphs Act III', [8, 21],
                   'EPITAPHS IX-XIII — "Loyal" · "Weather" · "Thin Ice" · "Read the Fine Print" · "Looking Back". Someone left a dried apple blossom on the second stone.'))
    E.append(_sign('East Epitaphs Act IV', [26, 13],
                   'EPITAPHS XIV-XVIII — "Willing" · "Echo" · "Overtime" · "Into the Line" · "The Throne". The brass armrests carved beside the last stone are clenched shut.'))
    E.append(_sign('East Epitaphs Act V', [26, 21],
                   'EPITAPHS XIX-XXIII — "Fair Bargain" · "Somebody Else\'s Story" · "Liar\'s Pyre" · "Early Crown" · "His Hand". Beneath them, a blank line waits in silver ink.'))
    E.append(_sign('West Arch Plaque', [5, 16],
                   'WEST MIRRORWALK — GLASS-BLIND ORCHARD. "She trusted you. That was the whole problem."'))
    E.append(_sign('East Arch Plaque', [29, 16],
                   'EAST MIRRORWALK — AURELIA GILDED CHAIN FOUNDRY. "Where the eighteen links were cast, and re-forged."'))
    E.append(_sign('North Arch Plaque', [20, 6],
                   'NORTH MIRRORWALK — CROWNHAVEN: RUINED CROWN. "Finish."'))

    # 10. Spectral Healing Brazier (solid base at (11, 27))
    E.append({
        'type': 'event', 'name': 'Spectral Brazier', 'at': [11, 27],
        'pages': [{'trigger': 'action', 'commands': [{'script': _heal_brazier_script(
            "A tall bronze brazier burns with cold violet-white Bleed light."
        )}]}],
    })

    # 11. Collectibles
    E.append(_visible_item([8, 17], 'SPELLTAG', 'Item Spell Tag'))
    E.append(_visible_item([26, 17], 'DUSKSTONE', 'Item Dusk Stone'))
    E.append(_hidden_item([23, 29], 'MAXELIXIR', 'Hidden Max Elixir'))

    _seal_cells(Lr, TID_MANOR, [(17, 21), (14, 6), (20, 6), (5, 16), (29, 16), (11, 27)])
    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E])
    _verify_map_strict(Lr, TID_MANOR, E, start=(17, 31), label='960 The Ledger Hall',
                       check_rubric=False, outdoor=False,
                       must_be_clear=[(17, 31), (17, 33), (5, 17), (29, 17), (17, 6), (17, 14)])

    spec = {
        'id': 960,
        'name': 'The Ledger Hall',
        'parent': 483,
        'bgm': 'Radio - Lullaby',
        'field': 'BLEED',
        'tone': [-18, -22, 16, 42],
        'fog': {'name': 'prismfall_glass', 'opacity': 52, 'blend': 1, 'zoom': 200, 'sx': 1, 'sy': 1},
        'metadata': {'ShowArea': True, 'MapPosition': [0, 13, 15]},
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }
    _write_spec(960, Lr, spec, '960_the_ledger_hall.yaml',
                '# GENERATED by mapgen/layouts/ruin_route.py (Act 6 Batch 6A): 960 The Ledger Hall (35x35, TS 59, :BLEED).\n')


# =================================================================================================
# 2. MAP 961 — GLASSED ORCHARD - RUIN (36x34, TS 59 PF Rejuv Manor, :BLEED)
# =================================================================================================
def build_961():
    W, H = 36, 34
    m = RuinHall(W, H, seed=961, wall_pal='Z', floor_pal='T', kit_default='cvZ', ter_kit='cvS', tid=TID_MANOR)
    m.pit_style = 'deep'

    # Sculpted vitrified orchard sanctuary enclosed by fractured obsidian-rock walls:
    # - Main vitrified orchard floor (FLOOR, ht=1)
    m.box(3, 5, 32, 30, FLOOR, '.')
    # - Trim outer corners so silhouette feels cavernously ruined, not boxy
    m.mass_at(
        [(x, y) for y in range(5, 8) for x in (3, 4, 5)] +
        [(x, y) for y in range(27, 31) for x in (30, 31, 32)]
    )
    # - Elevated NE Ruined Pruett Farmhouse Hearthstone Terrace (TER, ht=2)
    m.box(22, 5, 32, 14, TER, '.')
    # - Small recessed Bleed Mirror Pond in NW pocket (water / Cave Pool)
    m.box(5, 10, 10, 14, FLOOR, 'w')

    # Stone steps ascending to the Ruined Farmhouse Hearthstone Terrace
    m.stairs(25, 14, w=4, n=3, c='.')
    m.plan_cliffs(rows=3)

    # Value-separated vitrified orchard grounds:
    # - Frosted glass soil ('frost') base across the orchard
    # - Organic curved fractured slate lane meandering SW Bleed Gate -> Elder Tree -> NE Farmhouse steps
    # - Weathered stone ashlar ('pave') on the Ruined Farmhouse hearth terrace
    m.floor_zone(3, 5, 32, 30, 'frost')
    m.floor_zone(22, 5, 32, 14, 'pave')

    # Organic curved slate path + feathered frost/slate transition (zero ruler-straight rectangles!)
    path_pts = [
        (5, 29), (9, 28), (13, 25), (16, 20), (19, 18), (24, 18), (26, 16),
    ]
    slate_tiles = [P1('T_f%d' % i) for i in range(4)]
    bleed_t = [P1('lm_bleed0'), P1('lm_bleed1'), P1('lm_bleed2')]
    crack_t = [P1('gd_crack0'), P1('gd_crack1')]
    shards_t = P1('mn_shards')
    for y in range(6, 30):
        for x in range(4, 32):
            if m.cls[y, x] != '.' or m.cliff[y, x] or m.ht[y, x] == TER:
                continue
            # Minimum distance to the curved orchard trail + organic Elder clearing around (16, 18)
            d_path = min(((x - px) ** 2 + (y - py) ** 2) ** 0.5 for px, py in path_pts)
            d_elder = ((x - 16.0) ** 2 + (y - 18.5) ** 2) ** 0.5
            jitter = ((x * 17 + y * 31) % 11) / 11.0 - 0.5
            if d_path + jitter * 1.1 <= 3.1 or d_elder + jitter * 1.2 <= 4.6:
                m.late.append((0, x, y, slate_tiles[(x * 3 + y * 5) % 4]))
            # Subtle organic bleed fissures along the path & elder clearing
            if d_path <= 3.6 and (x * 7 + y * 13) % 11 == 0:
                m.late.append((1, x, y, bleed_t[(x + y) % 3]))
            elif (x * 5 + y * 11) % 19 == 0:
                m.late.append((1, x, y, crack_t[(x + y) % 2]))
            elif (x * 11 + y * 3) % 23 == 0:
                m.late.append((1, x, y, shards_t))

    # Shimmering Bleed Veil curtains along SW Mirrorwalk Gate & NW glass shore
    veil_t = [P1('lm_veil0'), P1('lm_veil1'), P1('lm_veil2')]
    for vy in (28, 29, 30):
        m.late.append((2, 4, vy, veil_t[vy % 3]))
    for vx in range(5, 11):
        m.late.append((2, vx, 10, veil_t[vx % 3]))

    # Centerpiece: Monumental Elder Vitrified Glass Tree (`pf_g_elder_ice`, 12x12) at (10, 5)
    # + glowing cracked glass root pedestal (`lm_cradle_cracked`) directly at its base (16, 15..16)!
    m.stamp_late('pf_g_elder_ice', 10, 5, top_rows=8)
    m.stamp_late('lm_cradle_cracked', 16, 15, top_rows=1)

    # Structured Vitrified Glass Apple Tree Rows (`pf_g_tree2_ice` 4x6 & `nt_deadtree` 3x3)
    m.stamp_late('pf_g_tree2_ice', 4, 15, top_rows=4)
    m.stamp_late('pf_g_tree2_ice', 8, 17, top_rows=4)
    m.stamp_late('pf_g_tree2_ice', 22, 22, top_rows=4)
    m.stamp_late('pf_g_tree2_ice', 27, 21, top_rows=4)
    m.stamp_late('pf_g_tree2_ice', 15, 23, top_rows=4)
    m.stamp_late('nt_deadtree', 28, 25, top_rows=2)
    m.stamp_late('nt_deadtree', 11, 22, top_rows=2)
    # Crystal Shard Outcrops (`gd_shard0/1/2`, `cv_xblue2`, `cv_xrose2`) framing the glass rows
    for sx, sy, nm in (
        (12, 19, 'cv_xrose2'), (20, 19, 'cv_xblue2'), (7, 24, 'gd_shard0'),
        (13, 28, 'gd_shard1'), (21, 28, 'cv_xrose2'), (30, 18, 'gd_shard0'),
        (11, 9, 'cv_xblue2'), (21, 12, 'gd_shard1'), (24, 18, 'gd_shard2'),
        (19, 26, 'cv_xblue2'), (26, 28, 'gd_shard0'),
    ):
        m.stamp_late(nm, sx, sy, top_rows=1 if nm != 'gd_shard2' else 0)

    # NE Ruined Pruett Farmhouse Hearthstone Terrace (x=22..32, y=5..14):
    m.stamp_late('nr_ruin', 23, 6, top_rows=1)
    m.stamp_late('nr_ruin', 29, 6, top_rows=1)
    m.stamp_late('mn_fire', 26, 6, top_rows=1)
    m.stamp_late('mn_pane_broken', 25, 5, top_rows=0)
    m.stamp_late('mn_pane_broken', 28, 5, top_rows=0)
    m.stamp_late('mn_table_s', 28, 10, top_rows=0)
    m.stamp_late('lm_fixed0', 23, 10, top_rows=1)
    m.stamp_late('lm_fixed4', 31, 10, top_rows=1)
    m.stamp_late('fw_brazier', 24, 12, top_rows=1)

    # SW Mirrorwalk Arrival Gate framed by twin haunted mirrors & spectral braziers
    m.stamp_late('mn_mirror', 4, 26, top_rows=1)
    m.stamp_late('fw_brazier', 6, 26, top_rows=1)
    m.stamp_late('lm_fixed2', 10, 26, top_rows=1)   # Juno's vitrified silhouette!

    L = m.paint()
    Lr = RC.resolve(L, TID_MANOR)
    _fix_autotiles_single_layer(Lr)
    # Clear L2 canopy directly over the root pedestal base (16, 16) so its solid cradle sits cleanly on L1
    Lr[2, 16, 16] = 0
    _apply_interior_wall_ao(Lr, TID_MANOR, skip_pts=[(4, 29), (5, 29)])

    # ---- Events ----
    E = []
    # 1. SW Mirrorwalk Return -> 960 The Ledger Hall (arrive 1 tile east of West Mirror Arch!)
    for idx, wy in enumerate((28, 29, 30)):
        E.append({
            'type': 'warp', 'name': f'Return to Ledger Hall {idx + 1}', 'at': [4, wy],
            'to': {'map': 960, 'x': 6, 'y': 17, 'dir': 'right'}, 'se': 'Door exit',
        })

    # 2. Juno's Vitrified Echo (on solid lm_fixed2 base at (10, 27)!)
    juno_echo_rb = (
        'pbSEPlay("Ring Glass Harmonic", 80, 120) rescue nil\n'
        '$game_screen.start_flash(Color.new(235, 195, 225, 145), 14) rescue nil\n'
        'pbWait(0.35)\n'
        'pbMessage(_INTL("\\\\pf[JUNO,neutral]Juno (echo): Can you pull me through? Just for a second? I only want to grab him..."))\n'
        'pbMessage(_INTL("\\\\pf[JUNO,shocked]Juno (echo): \\\\PN, I can\'t feel my—"))\n'
        'pbMessage(_INTL("\\\\pf[REFLECTION,neutral]Reflection (from your shadow): She trusted you. That was the whole problem. We did that one on day one."))\n'
    )
    E.append({
        'type': 'event', 'name': 'Juno Vitrified Echo', 'at': [10, 27],
        'pages': [{'trigger': 'action', 'commands': [{'script': juno_echo_rb}]}],
    })

    # 3. Elder Glass Tree — Ruin Restraint Resonance Trial (`:GIRATINA_ORIGIN_TRIAL`)!
    elder_rb = (
        'if $game_switches[661]\n'
        '  pbMessage(_INTL("The colossal glass apple tree rings with a single quiet, clear note. Its crystal roots no longer bleed crimson."))\n'
        '  if pbConfirmMessage(_INTL("Step back into the glass reflection to relive Giratina\'s Origin Restraint Trial?"))\n'
        '    Prismfall::Bosses.wild_battle(:GIRATINA_ORIGIN_TRIAL) if defined?(Prismfall::Bosses)\n'
        '  end\n'
        'else\n'
        '  Pokemon.play_cry(:GIRATINA, 1, 80, 90) rescue nil\n'
        '  $game_screen.start_flash(Color.new(195, 70, 145, 160), 16) rescue nil\n'
        '  $game_screen.start_shake(3, 6, 14) rescue nil\n'
        '  pbWait(0.4)\n'
        '  pbMessage(_INTL("Beneath the twelve-foot canopy of vitrified boughs, crimson-violet fissures pulse like a heartbeat. Inside the glass trunk, six golden ribs coil in shadow."))\n'
        '  pbMessage(_INTL("\\\\pf[REFLECTION,neutral]Reflection: The Origin Trial remembers how we fought. It watches your hand — whether you can stop striking when the glass cracks."))\n'
        '  if pbConfirmMessage(_INTL("Touch the vitrified trunk and enter Giratina\'s Restraint Trial (Origin Forme, Inverse Field)?"))\n'
        '    if defined?(Prismfall::Bosses) && Prismfall::Bosses.exists?(:GIRATINA_ORIGIN_TRIAL)\n'
        '      if Prismfall::Bosses.wild_battle(:GIRATINA_ORIGIN_TRIAL)\n'
        '        res = (Prismfall::Bosses.last_result[:result] rescue nil)\n'
        '        $game_switches[661] = true\n'
        '        if res == :restraint\n'
        '          pbSEPlay("Anim/Shiny sparkle", 85, 110) rescue nil\n'
        '          $game_screen.start_flash(Color.new(230, 245, 255, 150), 16) rescue nil\n'
        '          pbWait(0.4)\n'
        '          pbMessage(_INTL("You held your hand still. The glass boughs stop ringing, and a clear crystal apple drops gently into your palm."))\n'
        '        else\n'
        '          pbSEPlay("Anim/Ice8", 90, 100) rescue nil\n'
        '          $game_screen.start_shake(5, 7, 14) rescue nil\n'
        '          $game_screen.start_flash(Color.new(210, 235, 255, 175), 14) rescue nil\n'
        '          pbWait(0.4)\n'
        '          pbMessage(_INTL("You broke every bar without slowing. The glass shatters into quiet frost at your feet."))\n'
        '        end\n'
        '        pbReceiveItem(:REAPERCLOTH)\n'
        '      end\n'
        '    else\n'
        '      $game_switches[661] = true\n'
        '      pbMessage(_INTL("The glass tree falls silent. You recover a cold Reaper Cloth from its roots."))\n'
        '      pbReceiveItem(:REAPERCLOTH)\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Elder Glass Tree', 'at': [16, 16],
        'pages': [{'trigger': 'action', 'commands': [{'script': elder_rb}]}],
    })

    # 4. Ruined Pruett Farmhouse Hearthstone & Larch's Crossed-Out Notebook
    E.append(_sign('Ruined Farmhouse Hearth', [26, 7],
                   'THE PRUETT HEARTHSTONE — Cracked clean through by vitrified ash. Beneath the soot, an orchard chime is frozen mid-swing.'))
    E.append(_sign('Larch Crossed-Out Notebook', [28, 10],
                   'LARCH\'S NOTEBOOK (ECHO) — "Lecture One: Never take a tinted person past a Veil." The sentence is crossed out twenty-three times in shaking graphite.'))

    # 5. Biscuit's Glass Echo (`Followers/SKWOVET`)
    E.append({
        'type': 'event', 'name': 'Glass Skwovet Echo', 'at': [26, 11],
        'pages': [{
            'graphic': {'sprite': 'Followers/SKWOVET', 'dir': 'down'},
            'trigger': 'action',
            'commands': [
                {'script': (
                    'Pokemon.play_cry(:SKWOVET, 0, 75, 115) rescue nil\n'
                    'pbSEPlay("Anim/Ice1", 55, 130) rescue nil\n'
                    'pbMoveRoute($game_map.events[@event_id], [PBMoveRoute::TURN_TOWARD_PLAYER]) rescue nil\n'
                    'pbWait(0.3)\n'
                )},
                'A Skwovet sculpted entirely of clear blown glass sits beside the cold hearth, holding a glass acorn.',
                '\\pf[REFLECTION,neutral]Reflection: It lives in a tree. It was always stuck. That was its entire arrangement with trees.',
            ],
        }],
    })

    # 6. Spectral Healing Brazier on the NE terrace (solid base at (24, 13))
    E.append({
        'type': 'event', 'name': 'Hearth Brazier', 'at': [24, 13],
        'pages': [{'trigger': 'action', 'commands': [{'script': _heal_brazier_script(
            "A pale violet ember flickers beside the ruined Pruett hearthstone."
        )}]}],
    })

    # 6b. Optional Cameo #9 (Ruin Route R5): Nova (CAMEOS.md §9, S189, Crescent Charm + gentle sleep offer!)
    nova_961_rb = (
        'if $game_switches[189]\n'
        '  pbMessage(_INTL("\\\\pf[NOVA,sad]Nova: Still awake, then. Keep the Crescent Charm close when you reach the last mirror."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[NOVA,neutral]Nova: I felt how heavy your steps were across the Mirrorwalk, even before you came through."))\n'
        '  pbMessage(_INTL("\\\\pf[NOVA,sad]Nova: You\'ve watched this world come apart from the inside. Why keep walking into the cold?"))\n'
        '  pbMessage(_INTL("\\\\pf[NOVA,sad]Nova: Let me give them a gentler end instead. Everyone asleep, warm, and finally happy."))\n'
        '  c = pbMessage(_INTL("Accept Nova\'s dream of a gentle sleep?"), [_INTL("Sleep (Accept)"), _INTL("Stay awake (Refuse)")], 2)\n'
        '  if c == 0\n'
        '    pbSEPlay("Anim/Hypnosis", 80, 95) rescue nil\n'
        '    $game_screen.start_flash(Color.new(190, 150, 255, 160), 18) rescue nil\n'
        '    pbWait(0.45)\n'
        '    pbMessage(_INTL("\\\\pf[NOVA,happy]Nova: Good. Close your eyes. Nobody hurts in a dream that never ends..."))\n'
        '    pbMessage(_INTL("For one quiet heartbeat, the cold glass softens into warm velvet."))\n'
        '    pbMessage(_INTL("Then a knuckle taps the mirror from the inside, pulling you back awake."))\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[NOVA,angry]Nova: Then you mean to see the ruin through awake. Come, Gothitelle. Let\'s test that resolve."))\n'
        '    won = if defined?(Prismfall) && Prismfall.respond_to?(:cameo_battle)\n'
        '            Prismfall.cameo_battle(:FESTIVAL_NOVA, "Nova", 1)\n'
        '          else\n'
        '            setBattleRule("canLose")\n'
        '            TrainerBattle.start(:FESTIVAL_NOVA, "Nova", 1)\n'
        '          end\n'
        '    if won\n'
        '      pbMessage(_INTL("\\\\pf[NOVA,sad]Nova: Even with nothing left to hope for, you still refuse to close your eyes."))\n'
        '      pbMessage(_INTL("\\\\pf[NOVA,sad]Nova: Take this Crescent Charm. Consider it my last kindness."))\n'
        '      pfm_item(:CRESCENT_CHARM, 1, "Crescent Charm") if defined?(pfm_item)\n'
        '      pbReceiveItem(:MOONSTONE)\n'
        '      $game_switches[189] = true\n'
        '      $game_variables[123] = $game_variables[123].to_i + 1\n'
        '      $game_map.need_refresh = true\n'
        '    else\n'
        '      $player.heal_party if $player\n'
        '      pbMessage(_INTL("\\\\pf[NOVA,sad]Nova: Rest a moment. When you open your eyes again, my offer will still be here."))\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Nova', 'at': [10, 26],
        'pages': [{'graphic': {'sprite': 'NOVA', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': nova_961_rb}]}],
    })

    # 7. Items
    E.append(_visible_item([11, 20], 'ICYROCK', 'Item Icy Rock'))
    E.append(_visible_item([31, 12], 'STARPIECE', 'Item Star Piece'))
    E.append(_hidden_item([7, 27], 'MAXREVIVE', 'Hidden Max Revive'))

    _seal_cells(Lr, TID_MANOR, [(10, 27), (16, 16), (26, 7), (28, 10), (24, 13)])
    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E])
    _verify_map_strict(Lr, TID_MANOR, E, start=(6, 29), label='961 Glassed Orchard - Ruin',
                       check_rubric=False, outdoor=False,
                       must_be_clear=[(6, 29), (4, 29), (16, 18), (26, 15), (26, 12)])

    spec = {
        'id': 961,
        'name': 'Glassed Orchard - Ruin',
        'parent': 960,
        'bgm': 'Radio - Lullaby',
        'field': 'BLEED',
        'tone': [-22, -26, 26, 48],
        'fog': {'name': 'prismfall_glass', 'opacity': 68, 'blend': 1, 'zoom': 200, 'sx': 2, 'sy': 1},
        'metadata': {'ShowArea': True, 'MapPosition': [0, 14, 16]},
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }
    _write_spec(961, Lr, spec, '961_glassed_orchard_ruin.yaml',
                '# GENERATED by mapgen/layouts/ruin_route.py (Act 6 Batch 6A): 961 Glassed Orchard - Ruin (36x34, TS 59, :BLEED).\n')


# =================================================================================================
# 3. MAP 962 — AURELIA - GILDED CHAIN FOUNDRY (36x36, TS 61 PF Rejuv Forge, :BLEED)
# =================================================================================================
def build_962():
    W, H = 36, 36
    m = RuinHall(W, H, seed=962, wall_pal='Z', floor_pal='Z', kit_default='cvZ', ter_kit='lmw',
                 tid=TID_FORGE, pool='Magma')
    m.pit_style = 'magma'

    # Colossal Obsidian-and-Gold Forge Floorplan:
    # - Outer molten-prism foundry cauldron (PIT -> animated PF Magma!)
    m.box(3, 5, 32, 30, PIT, 'p')
    # - Elevated Central Gilded Chain Reliquary Dais (TER, ht=2 -> imperial marble & gold!)
    m.box(12, 6, 23, 18, TER, '.')
    # - Central Forged-Iron Causeway spanning the southern magma moat (FLOOR, ht=1)
    m.box(16, 19, 19, 27, FLOOR, '.')
    # - South Foundry Vestibule & Mirrorwalk Portal (FLOOR, ht=1)
    m.box(10, 27, 25, 32, FLOOR, '.')
    m.box(16, 33, 19, 34, FLOOR, '.')
    # - West Voss Meridian Salvage Crucible Bay (FLOOR, ht=1) + iron grate bridge across West Magma Channel
    m.box(4, 14, 10, 24, FLOOR, '.')
    m.box(10, 20, 16, 22, FLOOR, '.')
    # - East Clenched-Fist Gilded Throne Alcove (FLOOR, ht=1) + iron grate bridge across East Magma Channel
    m.box(25, 14, 31, 24, FLOOR, '.')
    m.box(19, 20, 25, 22, FLOOR, '.')

    # Monumental marble steps rising from the iron causeway (y=20) up onto the Gilded Chain Dais (y=18)
    m.stairs(16, 18, w=4, n=3, c='.')
    m.plan_cliffs(rows=3)

    # Value-separated Foundry Materials:
    # - Elevated Dais: gleaming ivory-gold imperial marble ('plaza')
    # - Bridges & Causeway: dark riveted forged iron ('iron')
    # - West/East Crucible Bays & South Vestibule: deep volcanic obsidian ('obsidian')
    m.floor_zone(12, 6, 23, 18, 'plaza')
    m.floor_zone(16, 19, 19, 26, 'iron')
    m.floor_zone(10, 20, 15, 22, 'iron')
    m.floor_zone(20, 20, 25, 22, 'iron')
    m.floor_zone(4, 14, 10, 24, 'obsidian')
    m.floor_zone(25, 14, 31, 24, 'obsidian')
    m.floor_zone(10, 27, 25, 34, 'obsidian')

    # Walkable iron-grate decking (`lm_grate`) over the West & East magma bridges
    for y in (20, 21, 22):
        for x in (11, 12, 13, 14, 21, 22, 23, 24):
            m.late.append((0, x, y, T_IRON_GRATE))

    # Gold imperial inlays & radiant sunburst forge ring on the Central Dais
    m.gold_inlay(13, 7, 22, 17)
    m.sun_mosaic(15, 11)
    m.rug('R', 17, 27, 18, 33, medallion=False)

    # Glowing molten-prism veins (`wr_ember0..2` & `lm_bleed0..2` on walkable foundry stone!)
    ember_t = [P1('wr_ember0'), P1('wr_ember1'), P1('wr_ember2')]
    bleed_t = [P1('lm_bleed0'), P1('lm_bleed1'), P1('lm_bleed2')]
    for idx, (ex, ey) in enumerate([
        (6, 17), (8, 22), (27, 17), (29, 22), (12, 29), (23, 29),
        (13, 31), (22, 31), (14, 15), (21, 15), (14, 9), (21, 9),
    ]):
        m.late.append((1, ex, ey, ember_t[idx % 3] if idx % 2 == 0 else bleed_t[idx % 3]))

    # Towering North Furnace Prism Core (`lm_core`, 3x4) + Chained Plate Reliquary Altars (`lm_cradle_plate` / `cv_chain`)!
    m.stamp_late('lm_core', 16, 6, top_rows=2)
    m.stamp_late('lm_cradle_plate', 14, 11, top_rows=1)
    m.stamp_late('lm_cradle_plate', 21, 11, top_rows=1)
    m.stamp_late('lm_cradle_cracked', 14, 15, top_rows=1)
    m.stamp_late('lm_cradle_cracked', 21, 15, top_rows=1)
    for cx, cy in ((13, 12), (13, 13), (22, 12), (22, 13), (15, 9), (20, 9)):
        m.late.append((1, cx, cy, P1('cv_chain')))

    # Golden Arbiter Pylons, Forged-Iron Channel Piers, Broken Columns & Molten Vents rising out of the Magma (PIT)!
    for px, py in ((6, 7), (9, 8), (25, 8), (28, 7), (5, 26), (29, 26)):
        m.stamp_late('lm_pylon', px, py, top_rows=2, allow_pit=True)
    # Forged-iron channel divider piers (`T_CURB_PIER`) & basalt islands breaking up the bright magma cauldrons!
    for ix, iy in (
        (4, 9), (4, 10), (5, 11), (8, 12), (10, 12), (11, 8),
        (31, 9), (31, 10), (30, 11), (27, 12), (25, 12), (24, 8),
        (8, 28), (9, 28), (26, 28), (27, 28), (12, 24), (23, 24),
        (11, 17), (24, 17), (7, 12), (28, 12),
    ):
        m.late.append((1, ix, iy, T_CURB_PIER))
    for cx, cy in ((5, 7), (30, 7), (11, 10), (24, 10)):
        m.stamp_late('nr_col', cx, cy, top_rows=1, allow_pit=True)
    for fx, fy in ((12, 23), (23, 23), (11, 14), (24, 14), (7, 11), (28, 11), (8, 27), (27, 27)):
        m.late.append((1, fx, fy, P1('wr_firering')))

    # West Voss Salvage Station (abandoned Meridian consoles, cradle, gearboxes)
    m.stamp_late('lm_monitors', 5, 14, top_rows=1)
    m.stamp_late('lm_rack', 8, 14, top_rows=1)
    m.stamp_late('lm_cradle_cold', 5, 18, top_rows=1)
    m.stamp_late('lm_gearbox', 4, 22, top_rows=0)
    m.stamp_late('fw_brazier', 9, 15, top_rows=1)

    # East Clenched-Fist Gilded Throne Alcove (`mn_chairR_down`, `mn_mirror`, gilded armour, braziers)
    m.stamp_late('mn_mirror', 28, 14, top_rows=1)
    m.stamp_late('mn_armour', 26, 15, top_rows=1)
    m.stamp_late('mn_armour', 30, 15, top_rows=1)
    m.late.append((1, 28, 17, P1('mn_chairR_down')))
    m.stamp_late('fw_brazier', 26, 22, top_rows=1)
    m.stamp_late('fw_brazier', 30, 22, top_rows=1)

    # South Foundry Vestibule pillars, braziers & Bleed Veil return arch
    m.stamp_late('nr_col', 11, 28, top_rows=1)
    m.stamp_late('nr_col', 24, 28, top_rows=1)
    m.stamp_late('fw_brazier', 14, 28, top_rows=1)   # Healing Forge Brazier
    m.stamp_late('fw_brazier', 21, 28, top_rows=1)
    veil_t = [P1('lm_veil0'), P1('lm_veil1'), P1('lm_veil2')]
    for vx in (16, 17, 18, 19):
        m.late.append((2, vx, 33, veil_t[vx % 4 % 3]))

    L = m.paint()
    Lr = RC.resolve(L, TID_FORGE)
    _fix_autotiles_single_layer(Lr)
    _apply_interior_wall_ao(Lr, TID_FORGE, skip_pts=[(16, 34), (17, 34), (18, 34), (19, 34)])

    # ---- Events ----
    E = []
    # 1. South Mirrorwalk Return -> 960 The Ledger Hall (arrive 1 tile west of East Mirror Arch!)
    for idx, ex in enumerate((16, 17, 18, 19)):
        E.append({
            'type': 'warp', 'name': f'Return to Ledger Hall {idx + 1}', 'at': [ex, 34],
            'to': {'map': 960, 'x': 28, 'y': 17, 'dir': 'left'}, 'se': 'Door exit',
        })

    # 2. Central Gilded Chain Furnace Core (`lm_core` bottom-center solid at (17, 9))
    chain_rb = (
        'if $game_switches[662]\n'
        '  pbMessage(_INTL("The eighteen golden links hum in cold, colourless resonance. On the underside of the master link, Princess Maren\'s scratch still reads: \\"The verse of none.\\""))\n'
        'else\n'
        '  pbSEPlay("Anim/metal", 80, 85) rescue nil\n'
        '  $game_screen.start_flash(Color.new(255, 210, 90, 155), 14) rescue nil\n'
        '  pbWait(0.35)\n'
        '  pbMessage(_INTL("Eighteen massive golden links coil round the molten prism crucible — the original Gilded Chain of AF 0, re-forged inside the Glass."))\n'
        '  pbMessage(_INTL("\\\\pf[AURELIUS,smug]Gilded King Aurelius (through the golden glow): Every Plate in this realm was mine before your grandparents learned to draw breath."))\n'
        '  pbMessage(_INTL("\\\\pf[REFLECTION,neutral]Reflection: Touch the master link. Not to wear it — to teach it how to break."))\n'
        '  if pbConfirmMessage(_INTL("Lay your bare hand on the glowing Gilded Chain?"))\n'
        '    pbSEPlay("Anim/Saint7", 80, 100) rescue nil\n'
        '    pbSEPlay("PF_Mask_Crack", 85, 115) rescue nil\n'
        '    $game_screen.start_flash(Color.new(255, 255, 255, 195), 16) rescue nil\n'
        '    $game_screen.start_shake(4, 6, 12) rescue nil\n'
        '    pbWait(0.4)\n'
        '    $game_switches[662] = true\n'
        '    pbMessage(_INTL("Your colourless splinter drinks the white-hot gold without blistering. Along every link, a hairline frost-crack rings upward like a bell."))\n'
        '    pbMessage(_INTL("\\\\pf[AURELIUS,happy]Gilded King Aurelius: ...Oh? Bare-handed through my Chain without flinching. Bring that nerve north to Crownhaven, hollow one."))\n'
        '    pbReceiveItem(:METALCOAT)\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Gilded Chain Crucible', 'at': [17, 9],
        'pages': [{'trigger': 'action', 'commands': [{'script': chain_rb}]}],
    })

    # 3. Aurelian Voss Kneeling Echo (Canon R3 from `42_SCRIPT_RUIN_KING.md`!)
    voss_r3_rb = (
        'pbSEPlay("Ring Glass Harmonic", 75, 90) rescue nil\n'
        '$game_screen.start_flash(Color.new(255, 200, 105, 140), 12) rescue nil\n'
        'pbWait(0.3)\n'
        'pbMessage(_INTL("\\\\pf[VOSS,crying]Voss (echo): He\'s alive... Three hundred years, behind the glass, he\'s still alive. Your Majesty — House Aurel kept the notebooks. I built the Spire on your foundations!"))\n'
        'pbMessage(_INTL("\\\\pf[AURELIUS,deadpan]Gilded King Aurelius (from the molten glare): ...Stand up, whatever you are. You\'re getting mud on my reflection."))\n'
        'pbMessage(_INTL("\\\\pf[AURELIUS,smug]Gilded King Aurelius: You pitched a shopkeeper\'s tower on my drowned roof, and you expect applause, like a clerk who stole the silverware during a fire."))\n'
    )
    E.append({
        'type': 'event', 'name': 'Voss Salvage Echo', 'at': [7, 19],
        'pages': [{'graphic': {'sprite': 'VOSS', 'dir': 'right'}, 'trigger': 'action', 'commands': [{'script': voss_r3_rb}]}],
    })

    # 4. East Clenched-Fist Gilded Throne (`GO_THE_THRONE` Ruin R3 callback!)
    throne_rb = (
        'pbMessage(_INTL("The Gilded King\'s rehearsal throne. Its armrests — open hands on the main route — are clenched golden fists now."))\n'
        'pbMessage(_INTL("\\\\pf[REFLECTION,neutral]Reflection: We\'ve done that one. The hands remember closing."))\n'
        'if pbConfirmMessage(_INTL("Sit on the Gilded King\'s throne anyway?"))\n'
        '  pbSEPlay("Door enter", 75, 130) rescue nil\n'
        '  $game_screen.start_flash(Color.new(255, 225, 140, 120), 10) rescue nil\n'
        '  pbWait(0.35)\n'
        '  pbMessage(_INTL("\\\\pf[AURELIUS,smug]Gilded King Aurelius: ...Oh? Already learned not to put your fingers in a king\'s seat? Pity. My artificers spent six months on those armrests."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Clenched Gilded Throne', 'at': [28, 17],
        'pages': [{'trigger': 'action', 'commands': [{'script': throne_rb}]}],
    })

    # 5. Treasury Guardians flanking the Dais (`Followers/GOLURK` "Sunguard" & `Followers/AEGISLASH` "Regalia")
    E.append({
        'type': 'event', 'name': 'Sunguard Echo', 'at': [13, 9],
        'pages': [{
            'graphic': {'sprite': 'Followers/GOLURK', 'dir': 'down'},
            'trigger': 'action',
            'commands': [
                'SUNGUARD — The original golden golem of Aurelia\'s court, forged three centuries before Meridian\'s counterfeit "Gilders."',
                '\\pf[AURELIUS,smug]Gilded King Aurelius: Witness the original, mongrel.',
            ],
        }],
    })
    E.append({
        'type': 'event', 'name': 'Regalia Echo', 'at': [22, 9],
        'pages': [{
            'graphic': {'sprite': 'Followers/AEGISLASH', 'dir': 'down'},
            'trigger': 'action',
            'commands': [
                'REGALIA — Sovereign blade and shield of House Aurel, resting motionless beside the chained reliquary.',
                '\\pf[AURELIUS,deadpan]Gilded King Aurelius: Every petty king since Aurelia sank has worn tin and called it regalia.',
            ],
        }],
    })

    # 6. Plate Reliquary Lore Plaques & Healing Brazier
    E.append(_sign('West Reliquary Cradle', [14, 12],
                   'RELIQUARY CRADLE I — Channels once forged to bind the Sea and the Earth. "I collared the sea and the earth merely to tend my gardens!"'))
    E.append(_sign('East Reliquary Cradle', [21, 12],
                   'RELIQUARY CRADLE II — Inscribed by Princess Maren on the reverse bronze rim: "My daughter was the only soul in Aurelia who dared tell me no without lowering her chin."'))
    E.append({
        'type': 'event', 'name': 'Foundry Brazier', 'at': [14, 29],
        'pages': [{'trigger': 'action', 'commands': [{'script': _heal_brazier_script(
            "An old Aureate forge brazier hums with cold golden Bleed fire."
        )}]}],
    })

    # 7. Items
    E.append(_visible_item([6, 22], 'BIGNUGGET', 'Item Big Nugget'))
    E.append(_visible_item([29, 21], 'CHARCOAL', 'Item Charcoal'))
    E.append(_hidden_item([22, 29], 'PPMAX', 'Hidden PP Max'))

    _seal_cells(Lr, TID_FORGE, [(17, 9), (28, 17), (14, 12), (21, 12), (14, 29)])
    PG.guard(Lr, TID_FORGE, [tuple(e['at']) for e in E])
    _verify_map_strict(Lr, TID_FORGE, E, start=(17, 32), label='962 Aurelia - Gilded Chain Foundry',
                       check_rubric=False, outdoor=False,
                       must_be_clear=[(17, 32), (17, 34), (17, 20), (17, 14), (8, 21), (27, 21)])

    spec = {
        'id': 962,
        'name': 'Aurelia - Gilded Chain Foundry',
        'parent': 960,
        'bgm': 'Radio - Lullaby',
        'field': 'BLEED',
        'tone': [14, -18, -10, 32],
        'fog': {'name': 'prismfall_glass', 'opacity': 44, 'blend': 1, 'zoom': 200, 'sx': 1, 'sy': -1},
        'metadata': {'ShowArea': True, 'MapPosition': [0, 16, 19]},
        'biome': 'interior',
        'tileset': TID_FORGE,
        'events': E,
    }
    _write_spec(962, Lr, spec, '962_aurelia_gilded_chain_foundry.yaml',
                '# GENERATED by mapgen/layouts/ruin_route.py (Act 6 Batch 6A): 962 Aurelia - Gilded Chain Foundry (36x36, TS 61, :BLEED).\n')


# =================================================================================================
# 4. MAP 963 — CROWNHAVEN - RUINED CROWN (48x44, TS 55 PF Rejuv City, :BLEED, rubric: true)
# =================================================================================================
def build_963():
    W, H = 48, 44
    kdict = {1: 'rw5_rr', 2: 'lmw5_rr', 3: 'lmw5_rr', 'default': 'lmw5_rr'}
    m = K.RMap(W, H, TID_CITY, seed=96317, water='Ocean', kit=kdict)
    m.cls[:] = 'u'
    m.auto = {
        'w': ('Ocean', 'rejuvenation'),
        'W': ('Sea deep', 'rejuvenation'),
        'u': ('Gravel Spring', 'pf'),
        'f': ('Saltmere Flags', 'pf'),
        'c': ('Saltmere Cobbles', 'pf'),
    }
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # 3-Tier Shattered Imperial Caldera Summit over Cracked-Glass Void Chasm:
    # ht=0: outer cracked-glass abyssal caldera drop-off (painted lm_deep / lm_void — impassable void!)
    # ht=1: Tier 1 South Breach Landing & Ruined Gatehouse Courtyard (y=32..42)
    # ht=2: Tier 2 Middle Shattered Arbiter Colonnade & Pylon Ring (y=19..31)
    # ht=3: Tier 3 Upper Ruined Crown Summit Dais (y=5..18)
    m.ht[:] = 0
    m.ht[32:43, 9:39] = 1
    m.ht[34:42, 6:42] = np.maximum(m.ht[34:42, 6:42], 1)
    m.ht[20:32, 7:41] = 2
    m.ht[22:30, 5:43] = np.maximum(m.ht[22:30, 5:43], 2)
    m.ht[6:20, 12:36] = 3
    m.ht[8:18, 10:38] = np.maximum(m.ht[8:18, 10:38], 3)

    # Wide Ceremonial Stone Stairs ascending Tier 1 -> Tier 2 -> Tier 3 (5-row cliffs -> n=5 stairs!)
    m.stairs(21, 31, w=6, n=5, c='f')
    m.stairs(21, 19, w=6, n=5, c='f')
    # Flanking side ascent stairs on Tier 2 -> Tier 3? Keep central grand sightline iconic & clear!
    m.plan_cliffs(rows=5)

    # Paint base RMap
    m.paint()

    # Value-separated Ruined Caldera Grounding (ZERO automated outdoor cast-shadow strips!):
    # - ht==0 (outer sky-chasm): abyssal cracked-glass void (`lm_deep0..5` + `lm_void0..3`)
    # Value-separated Ruined Caldera Grounding (ZERO automated outdoor cast-shadow strips!):
    # Clear L[1] gravel cover on non-cliff/non-stair cells so L[0] marble, inlays & lm_sun shine cleanly!
    deep_t = [P1('lm_deep%d' % i) for i in range(6)]
    low_t = [P1('lm_low%d' % i) for i in range(4)] + [P1('Z_f%d' % i) for i in range(4)]
    pave_t = [P1('lm_pave%d' % i) for i in range(8)]
    plaza_t = [P1('lm_plaza0'), P1('lm_plaza1')]
    rng = random.Random(96342)

    def _is_stair_963(x, y):
        return 21 <= x <= 26 and (19 <= y <= 23 or 31 <= y <= 35)

    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or _is_stair_963(x, y):
                continue
            h = int(m.ht[y, x])
            if h == 0:
                t_deep = deep_t[(x * 3 + y * 11) % 6]
                m.L[0, y, x] = t_deep
                # Sleek starry deep-indigo cosmos on L1 as well (zero noisy zebra stripes!)
                m.L[1, y, x] = deep_t[(x * 7 + y * 5 + 1) % 6]
                m.L[2, y, x] = 0
            elif h == 1:
                m.L[0, y, x] = rng.choice(low_t)
                m.L[1, y, x] = 0
                m.L[2, y, x] = 0
            elif h == 2:
                m.L[0, y, x] = rng.choice(pave_t)
                m.L[1, y, x] = 0
                m.L[2, y, x] = 0
            elif h == 3:
                m.L[0, y, x] = plaza_t[(x + y) % 2]
                m.L[1, y, x] = 0
                m.L[2, y, x] = 0

    # Helper to place stamps cleanly into m.L — skips baked L[0] green-grass backings by default!
    def _stamp(name, x, y, solid=True, top_rows=None, copy_l0=False):
        st = STAMPS[name]
        ly = st['layers']
        sh, sw = len(ly[0]), len(ly[0][0])
        zs = (0, 1, 2) if copy_l0 else (1, 2)
        for dy in range(sh):
            for dx in range(sw):
                xx, yy = x + dx, y + dy
                if not (0 <= xx < W and 0 <= yy < H):
                    continue
                for sz in zs:
                    t = int(ly[sz][dy][dx])
                    if t:
                        tz = sz
                        if top_rows is not None and sz == 1 and dy < top_rows:
                            tz = 2
                        m.L[tz, yy, xx] = t
                if copy_l0:
                    m.L[1, yy, xx] = 0
                if solid and (ly[1][dy][dx] or ly[2][dy][dx]):
                    m.taken[yy, xx] = True

    # Golden Imperial Inlays on Tier 3 Summit & Tier 2 Promenade
    for y in range(7, 18):
        for x in range(13, 35):
            if m.cliff[y, x]:
                continue
            on_t, on_b = (y == 7), (y == 17)
            on_l, on_r = (x == 13), (x == 34)
            if on_t or on_b or on_l or on_r:
                k = ('se' if on_t and on_l else 'sw' if on_t and on_r else
                     'ne' if on_b and on_l else 'nw' if on_b and on_r else
                     'h' if (on_t or on_b) else 'v')
                m.L[0, y, x] = P1('lm_inlay_' + k)
    for y in range(24, 30):
        m.L[0, y, 20] = P1('lm_inlay_v')
        m.L[0, y, 27] = P1('lm_inlay_v')

    # Tier 3 Hero Focal Landmark: Radiant `lm_sun` Prism Ring (21..25, 11..15) + towering `lm_core` (22..24, 6..9)!
    _stamp('lm_sun', 21, 11, solid=False, copy_l0=True)
    _stamp('lm_core', 22, 6, solid=True, top_rows=2)
    # 6 Golden Arbiter Engine Pylons flanking the Ruined Crown Summit & Tier 2 rim!
    for px, py in ((14, 7), (32, 7), (14, 13), (32, 13), (9, 25), (37, 25)):
        _stamp('lm_pylon', px, py, solid=True, top_rows=2)
    # Flanking Starry-Abyss Floating Pylons, Crystal Spires & Broken Ruin Fragments (sleek cosmic silhouette!)
    for px, py in ((2, 6), (44, 6), (1, 16), (45, 16), (2, 28), (44, 28), (18, 1), (28, 1)):
        _stamp('lm_pylon', px, py, solid=True, top_rows=2)
    for sx, sy in ((5, 11), (41, 11), (6, 2), (40, 2), (12, 2), (34, 2), (2, 36), (44, 36),
                   (1, 22), (45, 22), (6, 15), (40, 15), (2, 33), (44, 33)):
        _stamp('gd_spire', sx, sy, solid=True, top_rows=2)
    for rx, ry in ((4, 6), (41, 6), (3, 39), (42, 39)):
        _stamp('nr_ruin', rx, ry, solid=True, top_rows=1)
    # Dead twilight trees rooted in the fractured Tier 1 outer caldera stone corners
    _stamp('nt_deadtree', 7, 37, solid=True)
    _stamp('nt_deadtree', 38, 37, solid=True)

    # Tier 2 Shattered Imperial Towers, Ruined Colonnade, Frozen Court Silhouettes & Bleed Rifts (walkable y=24..30!)
    _stamp('gt_tower', 6, 22, solid=True, top_rows=3)
    _stamp('gt_tower', 39, 22, solid=True, top_rows=3)
    _stamp('wr_tower_wreck', 10, 28, solid=True, top_rows=1)
    _stamp('wr_tower_wreck', 34, 28, solid=True, top_rows=1)
    for cx, cy in ((19, 24), (28, 24), (19, 29), (28, 29), (16, 10), (30, 10)):
        _stamp('nr_col', cx, cy, solid=True, top_rows=1)
    _stamp('nr_colfall', 9, 25, solid=True)
    _stamp('nr_colfall', 36, 25, solid=True)
    _stamp('lm_cradle_cracked', 16, 24, solid=True, top_rows=1)
    _stamp('lm_cradle_cracked', 31, 24, solid=True, top_rows=1)
    for fx, fy, fnm in ((13, 24, 'lm_fixed1'), (34, 24, 'lm_fixed3')):
        _stamp(fnm, fx, fy, solid=True, top_rows=1)

    # Tier 1 South Ruined Approach (walkable y=36..41!): shattered ruins, spectral braziers & Mirrorwalk Portal!
    _stamp('nr_ruin', 10, 36, solid=True, top_rows=1)
    _stamp('nr_ruin', 35, 36, solid=True, top_rows=1)
    _stamp('wr_tower_wreck', 14, 38, solid=True, top_rows=1)
    _stamp('wr_tower_wreck', 30, 38, solid=True, top_rows=1)
    for bx, by in ((19, 37), (28, 37), (20, 27), (27, 27), (18, 15), (29, 15)):
        _stamp('fw_brazier', bx, by, solid=True, top_rows=1)
    _stamp('mn_mirror', 20, 39, solid=True, top_rows=1)
    _stamp('mn_mirror', 27, 39, solid=True, top_rows=1)

    # Organic Bleed Fissures (`lm_bleed0..2`), Glass Cracks (`gd_crack0/1`) & Shards (`mn_shards`) on walkable stone
    # (ZERO periodic diagonal lm_veil stripes across the marble plaza!)
    bleed_t = [P1('lm_bleed0'), P1('lm_bleed1'), P1('lm_bleed2')]
    crack_t = [P1('gd_crack0'), P1('gd_crack1')]
    shards_t = P1('mn_shards')
    veil_t = [P1('lm_veil0'), P1('lm_veil1'), P1('lm_veil2')]

    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.taken[y, x] or _is_stair_963(x, y):
                continue
            h = int(m.ht[y, x])
            if h >= 1:
                # Keep the central 5x5 lm_sun ring & Aurelius stage crisp and clean!
                if 20 <= x <= 26 and 10 <= y <= 16:
                    continue
                if int(m.L[1, y, x]) == 0:
                    hv = (x * 13 + y * 29 + h * 7) % 19
                    if hv in (0, 5, 11):
                        m.L[1, y, x] = bleed_t[(x + y) % 3]
                    elif hv in (3, 14):
                        m.L[1, y, x] = crack_t[(x + y) % 2]
                    elif hv == 8:
                        m.L[1, y, x] = shards_t

    # Subtle deliberate Bleed Veil curtains ONLY at the South Mirrorwalk Portal & outer chasm cliff rims!
    for vx in (22, 23, 24, 25):
        m.L[2, 41, vx] = veil_t[vx % 3]
    for y in range(1, H - 1):
        for x in range(1, W - 1):
            if m.ht[y, x] == 0 and int(m.L[2, y, x]) == 0:
                # Soft twilight aurora only within 2 tiles of outer map frame or cliff rim — leaves mid-abyss starry & clean!
                near_cliff = any(
                    0 <= y + dy < H and 0 <= x + dx < W and m.ht[y + dy, x + dx] > 0
                    for dy in (-1, 0, 1) for dx in (-1, 0, 1)
                )
                if near_cliff or x <= 3 or x >= W - 4 or y <= 2 or y >= H - 3:
                    if (x * 5 + y * 7) % 3 != 0:
                        m.L[2, y, x] = veil_t[(x + y) % 3]

    Lr = RC.resolve(m.L, TID_CITY)
    _fix_autotiles_single_layer(Lr)

    # ---- Events (100% Canon R7 from `42_SCRIPT_RUIN_KING.md` & `12_RUIN_ROUTE.md`!) ----
    E = []

    # 1. South Mirrorwalk Return Portal -> 960 The Ledger Hall (or 483 Upper Crownhaven)
    exit_963_rb = (
        'ch = pbMessage(_INTL("The golden mirror-crack pulses behind you. Where will you step?"), [\n'
        '  _INTL("Return to The Ledger Hall"),\n'
        '  _INTL("Return to Upper Crownhaven"),\n'
        '  _INTL("Stay atop the Ruined Crown")\n'
        '], 3)\n'
        'if ch == 0\n'
        '  pbSEPlay("Door exit", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 960\n'
        '    $game_temp.player_new_x = 17\n'
        '    $game_temp.player_new_y = 7\n'
        '    $game_temp.player_new_direction = 2\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'elsif ch == 1\n'
        '  pbSEPlay("Door exit", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 483\n'
        '    $game_temp.player_new_x = 36\n'
        '    $game_temp.player_new_y = 26\n'
        '    $game_temp.player_new_direction = 2\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'else\n'
        '  pbMoveRoute($game_player, [PBMoveRoute::UP], true)\n'
        'end'
    )
    for idx, ex in enumerate((22, 23, 24, 25)):
        E.append({
            'type': 'event', 'name': f'Exit Ruined Crown {idx + 1}', 'at': [ex, 41],
            'pages': [{'trigger': 'touch', 'through': True, 'commands': [{'script': exit_963_rb}]}],
        })

    # 2. Voss Trapped in the Golden Chain (`:ruin_voss` choice from `42_SCRIPT_RUIN_KING.md`!)
    voss_chain_rb = (
        'if $game_switches[664]\n'
        '  saved = (pf_choice(:ruin_voss) == :spare rescue false)\n'
        '  if saved\n'
        '    pbMessage(_INTL("\\\\pf[VOSS,sad]Voss: ...Three hundred years, and he called me a copper coin."))\n'
        '  else\n'
        '    pbMessage(_INTL("Only scorched brass links remain coiled round the southern pylon. Meridian\'s chief executive is gone."))\n'
        '  end\n'
        'else\n'
        '  pbSEPlay("Anim/Fire5", 80, 95) rescue nil\n'
        '  $game_screen.start_shake(4, 6, 12) rescue nil\n'
        '  $game_screen.start_flash(Color.new(255, 185, 70, 145), 12) rescue nil\n'
        '  pbMoveRoute($game_map.events[@event_id], [PBMoveRoute::TURN_TOWARD_PLAYER]) rescue nil\n'
        '  pbWait(0.35)\n'
        '  pbMessage(_INTL("By the southern pylon, Aurelian Voss hangs tangled in burning golden links, smoke curling off his charcoal coat, reaching blindly for the marble."))\n'
        '  pbMessage(_INTL("\\\\pf[VOSS,crying]Voss: ...Help... please... it wasn\'t supposed to be like this..."))\n'
        '  ch = pbMessage(_INTL("The Arbiter Engine\'s golden chain tightens round Voss."), [\n'
        '    _INTL("Pull Voss out of the Chain."),\n'
        '    _INTL("Leave him to the Chain.")\n'
        '  ], 0)\n'
        '  if ch == 0\n'
        '    pf_choose(:ruin_voss, :spare) if defined?(pf_choose)\n'
        '    $game_switches[664] = true\n'
        '    pbSEPlay("Anim/Saint7", 85, 105) rescue nil\n'
        '    $game_screen.start_flash(Color.new(255, 245, 220, 180), 14) rescue nil\n'
        '    $game_screen.start_shake(3, 6, 10) rescue nil\n'
        '    pbMoveRoute($game_map.events[@event_id], [PBMoveRoute::JUMP, 0, 0, PBMoveRoute::TURN_DOWN]) rescue nil\n'
        '    pbWait(0.4)\n'
        '    pbMessage(_INTL("You step into the golden arcs, your colourless shard eating the burn, and haul him clear. He collapses on the flagstones, breathing hard."))\n'
        '    pbMessage(_INTL("\\\\pf[AURELIUS,smug]Gilded King Aurelius: Mercy for a counterfeit? Soft. Or merely tidy. Still, bare-handed through my Chain without flinching... you do have nerve."))\n'
        '  else\n'
        '    pf_choose(:ruin_voss, :abandon) if defined?(pf_choose)\n'
        '    $game_switches[664] = true\n'
        '    pbSEPlay("Anim/Fire6", 90, 85) rescue nil\n'
        '    $game_screen.start_flash(Color.new(255, 210, 80, 210), 18) rescue nil\n'
        '    $game_screen.start_shake(6, 7, 16) rescue nil\n'
        '    pbMoveRoute($game_player, [PBMoveRoute::TURN_UP]) rescue nil\n'
        '    pbWait(0.45)\n'
        '    pbMessage(_INTL("You don\'t turn your head. The Chain tightens and swallows him into the Engine\'s golden glare."))\n'
        '    pbMessage(_INTL("\\\\pf[AURELIUS,happy]Gilded King Aurelius: Cold as glass. Not a glance for the man who handed you your badge case on the ferry! Good. Kings do not trip over broken tools."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Voss in the Chain', 'at': [16, 26],
        'pages': [{'graphic': {'sprite': 'VOSS', 'dir': 'right'}, 'trigger': 'action', 'commands': [{'script': voss_chain_rb}]}],
    })

    # 3. Gilded King Aurelius — Climactic Ruin Crown Battle (`42_SCRIPT_RUIN_KING.md` R7!)
    aurelius_rb = (
        'if $game_switches[663]\n'
        '  pbSEPlay("Anim/Silverwind", 70, 105) rescue nil\n'
        '  $game_screen.start_flash(Color.new(255, 225, 130, 110), 14) rescue nil\n'
        '  pbWait(0.35)\n'
        '  pbMessage(_INTL("Golden glass-dust drifts over the shattered sunburst ring where the First Sovereign of Aurelia dispersed back into the Glass."))\n'
        '  if pbConfirmMessage(_INTL("Call back the Gilded Reflection for an Inverse rematch?"))\n'
        '    setBattleRule("field", :PRISM_ARENA)\n'
        '    setBattleRule("inverseBattle")\n'
        '    setBattleRule("canLose")\n'
        '    TrainerBattle.start(:GILDED_AURELIUS, "Aurelius")\n'
        '  end\n'
        'else\n'
        '  pbSEPlay("PF_Foundry_Bell", 90, 90) rescue nil\n'
        '  $game_screen.start_flash(Color.new(255, 220, 110, 185), 18) rescue nil\n'
        '  $game_screen.start_shake(4, 6, 14) rescue nil\n'
        '  pbMoveRoute($game_map.events[@event_id], [PBMoveRoute::TURN_TOWARD_PLAYER]) rescue nil\n'
        '  pbWait(0.45)\n'
        '  pbMessage(_INTL("Every crystal panel round the shattered caldera turns to a mirror. King Aurelius Aurel stands at the centre of the broken sunburst ring, eighteen links of humming gold chain draped across his shoulder."))\n'
        '  pbMessage(_INTL("\\\\pf[AURELIUS,smug]Gilded King Aurelius: Now, then. Every Plate, every crown, every worthy specimen in this land was mine before your grandparents learned to breathe. I am merely collecting interest."))\n'
        '  pbMessage(_INTL("\\\\pf[AURELIUS,smug]Gilded King Aurelius: You walked through twenty-three graves to open my door. Kneel, mongrel. Set that little hoop at my feet, and I will be generous."))\n'
        '  kneel = pbMessage(_INTL("The First Sovereign of Aurelia holds out one open, gauntleted hand."), [\n'
        '    _INTL("Refuse."),\n'
        '    _INTL("Kneel.")\n'
        '  ], 1)\n'
        '  if kneel == 1\n'
        '    pbSEPlay("Mining iron", 80, 95) rescue nil\n'
        '    $game_screen.start_flash(Color.new(255, 215, 100, 160), 16) rescue nil\n'
        '    pbWait(0.4)\n'
        '    pbMessage(_INTL("You drop to one knee and lay the Crown on the gold flagstones. His smile widens, neither cruel nor kind: a collector closing a velvet box."))\n'
        '    pbMessage(_INTL("\\\\pf[AURELIUS,happy]Gilded King Aurelius: Good. You see how simple the world is when things return to their rightful owner?"))\n'
        '    if defined?(Prismfall) && Prismfall.respond_to?(:game_over)\n'
        '      Prismfall.game_over(:GO_R_KNEEL)\n'
        '    else\n'
        '      pbMessage(_INTL("You knelt. The Aureate Kingdom stepped through the Glass, golden and unrepentant."))\n'
        '    end\n'
        '  else\n'
        '    pbSEPlay("Mining ping", 90, 115) rescue nil\n'
        '    $game_screen.start_flash(Color.new(235, 240, 255, 175), 14) rescue nil\n'
        '    $game_screen.start_shake(4, 6, 10) rescue nil\n'
        '    pbWait(0.4)\n'
        '    pbMessage(_INTL("You toss the Crown aside onto the flagstones, where it rings once and goes still. Behind you the Black Case hums with colourless emptiness."))\n'
        '    pbMessage(_INTL("\\\\pf[AURELIUS,happy]Gilded King Aurelius: Hahaha! Audacious! Unforgivable! Utterly magnificent!"))\n'
        '    pbMessage(_INTL("\\\\pf[AURELIUS,angry]Gilded King Aurelius: Stand your ground, insolent mongrel! Face the First Sovereign of Aurelia and prove you have the spine to look heaven in the eye!"))\n'
        '    setBattleRule("field", :PRISM_ARENA)\n'
        '    setBattleRule("inverseBattle")\n'
        '    setBattleRule("canLose")\n'
        '    if TrainerBattle.start(:GILDED_AURELIUS, "Aurelius")\n'
        '      $game_switches[663] = true\n'
        '      pbSEPlay("PF_Mask_Crack", 90, 100) rescue nil\n'
        '      $game_screen.start_flash(Color.new(255, 255, 255, 200), 16) rescue nil\n'
        '      $game_screen.start_shake(5, 7, 14) rescue nil\n'
        '      pbWait(0.4)\n'
        '      pbMessage(_INTL("Hairline cracks of white light race across his armour and crown. He wipes a fleck of golden glass-dust from his cheek and raises one gauntlet in a fierce royal salute."))\n'
        '      pbMessage(_INTL("\\\\pf[AURELIUS,smug]Gilded King Aurelius: Your turn, sovereign of nothing. Do not dare lose after beating me."))\n'
        '      pbMessage(_INTL("\\\\pf[AURELIUS,happy]Gilded King Aurelius: Make the Original One remember what mortal defiance looks like!"))\n'
        '      pbSEPlay("PF_Bell_Break", 90, 105) rescue nil\n'
        '      $game_screen.start_flash(Color.new(255, 235, 160, 215), 20) rescue nil\n'
        '      pbWait(0.45)\n'
        '      pbMessage(_INTL("A last chime of breaking gold, and King Aurelius Aurel disperses back into the Glass. The Unmaking Mirror now waits directly north."))\n'
        '    else\n'
        '      pbMessage(_INTL("\\\\pf[AURELIUS,smug]Gilded King Aurelius: Rise, mongrel. A sovereign expects a second curtain when the first disappoints."))\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Gilded King Aurelius', 'at': [23, 13],
        'pages': [{'graphic': {'sprite': 'AURELIUS', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': aurelius_rb}]}],
    })

    # 4. The Unmaking Altar & Reflection (`:ruin_walk` -> `:END_UNMAKING` or `:END_REFLECTION`!)
    unmake_rb = (
        'if !$game_switches[663]\n'
        '  pbMessage(_INTL("\\\\pf[REFLECTION,neutral]Reflection: The Gilded King still holds the centre of the ring. Break his court first — then we decide who walks out of the Glass."))\n'
        'else\n'
        '  pbSEPlay("Anim/Saint9", 80, 105) rescue nil\n'
        '  $game_screen.start_flash(Color.new(245, 248, 255, 175), 18) rescue nil\n'
        '  pbMoveRoute($game_map.events[@event_id], [PBMoveRoute::TURN_TOWARD_PLAYER]) rescue nil\n'
        '  pbWait(0.45)\n'
        '  pbMessage(_INTL("Above the fractured Prism Core, white Judgment light parts into colourless dawn. Your Reflection stands beside the glass threshold, smiling softly."))\n'
        '  pbMessage(_INTL("\\\\pf[REFLECTION,neutral]Reflection: The Unmaking needs a vessel to go with the Glass. I\'ve done this twenty-three times. Let me do it once on purpose."))\n'
        '  ch = pbMessage(_INTL("Who walks out of the Glass?"), [\n'
        '    _INTL("Walk out yourself (Ending: The Unmaking)"),\n'
        '    _INTL("Let the Reflection walk out (Secret Ending: The One Who Came Back)"),\n'
        '    _INTL("Not yet — remain on the summit")\n'
        '  ], 3)\n'
        '  if ch == 0\n'
        '    pf_choose(:ruin_walk, :me) if defined?(pf_choose)\n'
        '    pbSEPlay("Anim/Silverwind", 85, 95) rescue nil\n'
        '    $game_screen.start_flash(Color.new(255, 255, 255, 230), 22) rescue nil\n'
        '    pbMoveRoute($game_map.events[@event_id], [PBMoveRoute::TURN_UP, PBMoveRoute::JUMP, 0, 0]) rescue nil\n'
        '    pbWait(0.5)\n'
        '    pbMessage(_INTL("Your Reflection steps backward into the breaking white glass, holding the none like a lantern. Every Imprint in Velmora goes quiet at once."))\n'
        '    if defined?(Prismfall) && Prismfall.respond_to?(:trigger_ending)\n'
        '      Prismfall.trigger_ending(:END_UNMAKING)\n'
        '    end\n'
        '  elsif ch == 1\n'
        '    pf_choose(:ruin_walk, :reflection) if defined?(pf_choose)\n'
        '    pbSEPlay("Anim/Saint8", 85, 95) rescue nil\n'
        '    $game_screen.start_flash(Color.new(255, 255, 255, 230), 22) rescue nil\n'
        '    pbMoveRoute($game_player, [PBMoveRoute::TURN_DOWN]) rescue nil\n'
        '    pbWait(0.5)\n'
        '    pbMessage(_INTL("You step backward into the colourless light. Your Reflection steps into the morning wearing your coat — and pauses, humming a note you never used to hum."))\n'
        '    if defined?(Prismfall) && Prismfall.respond_to?(:trigger_ending)\n'
        '      Prismfall.trigger_ending(:END_REFLECTION)\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'The Unmaking Reflection', 'at': [23, 10],
        'pages': [{'graphic': {'sprite': 'pf_reflection_pc', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': unmake_rb}]}],
    })

    # 5. Rest & Recovery Spectral Brazier on Tier 2 before the Summit Stairs (solid base at (20, 28))
    E.append({
        'type': 'event', 'name': 'Summit Brazier', 'at': [20, 28],
        'pages': [{'trigger': 'action', 'commands': [{'script': _heal_brazier_script(
            "A tall ceremonial brazier burns with inverted golden-violet light at the foot of the Ruined Crown."
        )}]}],
    })

    # 6. Lore Plaques on solid monuments (0 over_trigger!)
    E.append(_sign('Shattered Arbiter Pylon', [14, 16],
                   'ARBITER ENGINE PYLON — Calibrated not in Meridian blue, but in three-hundred-year-old Aureate gold. All eighteen locks howl together.'))
    E.append(_sign('Frozen Spectator Echo', [13, 25],
                   'VITRIFIED COURT ECHO — Frozen at the instant Crownhaven\'s sky split into inverted gold-and-violet glass.'))

    # 7. Items
    E.append(_visible_item([14, 27], 'MAXREVIVE', 'Item Max Revive'))
    E.append(_visible_item([33, 27], 'SACREDASH', 'Item Sacred Ash'))
    E.append(_hidden_item([31, 15], 'STARPIECE', 'Hidden Star Piece'))

    _seal_cells(Lr, TID_CITY, [(20, 28), (14, 16), (13, 25)])
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E])
    _verify_map_strict(Lr, TID_CITY, E, start=(24, 39), label='963 Crownhaven - Ruined Crown',
                       check_rubric=True, outdoor=True,
                       must_be_clear=[(24, 39), (24, 41), (24, 33), (24, 21), (24, 14), (23, 11)])

    spec = {
        'id': 963,
        'name': 'Crownhaven - Ruined Crown',
        'parent': 960,
        'bgm': 'Radio - Lullaby',
        'field': 'BLEED',
        'tone': [10, -24, 18, 36],
        'fog': {'name': 'prismfall_glass', 'opacity': 56, 'blend': 1, 'zoom': 200, 'sx': 2, 'sy': 1},
        'metadata': {'ShowArea': True, 'Outdoor': True, 'MapPosition': [0, 14, 9]},
        'biome': 'city',
        'rubric': True,
        'tileset': TID_CITY,
        'events': E,
    }
    _write_spec(963, Lr, spec, '963_crownhaven_ruined_crown.yaml',
                '# GENERATED by mapgen/layouts/ruin_route.py (Act 6 Batch 6A): 963 Crownhaven - Ruined Crown (48x44, TS 55, :BLEED).\n')


def main():
    print('=== Building Act 6 Batch 6A (Part A): Ruin Route (960..963) ===')
    build_960()
    build_961()
    build_962()
    build_963()
    print('=== Part A Complete: 4 Ruin Route Maps Verified ===')


if __name__ == '__main__':
    main()
