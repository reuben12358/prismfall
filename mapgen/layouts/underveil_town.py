#!/usr/bin/env python3
"""mapgen/layouts/underveil_town.py — Act IV Batch 4D: Underveil Grand v2 Metropolis & Districts (9 Maps: 420..427, 429).

Native Prismfall v2 Subterranean Lantern-Lit Cliff Metropolis Architecture:
  - 420 Underveil - Lantern Tiers (84x68, TS 60 PF Rejuv Lumen, :NEW_MOON, biome: city, rubric: true)
      * Grand 3-Tier Subterranean Cliff Metropolis beneath Zenith's Dread Plate (5,712 t²):
        4-5 row stone retaining walls (`rw5_und` & `lmw5`), ZERO automated outdoor `depthkit.py` shadow strips,
        value-separated nocturnal tiers (moonlit stone -> wet obsidian setts -> deep sump slate), glowing braziers,
        cascading subterranean sump waterfall (`fw_fall`), wooden canal bridge, SE Aurelian chasm overlook (`lm_deep0..5`)!
      * Tier 3 Upper Cathedral & Whisper Cliffs:
          - North-Central Hero Landmark: Underveil Gym 16 Citadel (`lb_spire` 16x13 + twin `gt_tower`s -> C420_GYM -> 430)!
          - NW Terrace: Nyx's Hall of Whispers (`cv_lantern` 12x9 gothic hall -> C420_HALL -> 427) + guarded NW Lift Gate -> 830 Midstair!
          - NE Terrace: Drowned Cathedral of Aurel (`cv_customs` 10x8 + twin `gt_tower`s & `nr_col` -> C420_CATH -> 429) + guarded NE Hanging Stair Gate -> 820!
      * Tier 2 Mid Lantern Tiers, Civic Plaza & Barricade Quarter:
          - West Civic Terrace: 421 Underveil PC (`cv_pc` -> C420_PC -> 421, HealingSpot [420, 17, 34]),
            422 Underveil Mart (`cv_mart` -> C420_MART -> 422), stacked narrow lantern shanties hosting all 5
            `ZE_LETTERS_DOWN` delivery doors (including the open Green Door & frying-pan neighbour!).
          - Central Lantern Square: 423 Moon Market Arcade (`lb_arcade` + `pf_p_lantern` & stalls -> C420_MARKET -> 423),
            426 Bell Tower of Aurel (`th_aa` belfry -> C420_BELL -> 426), sheeted Purge memorial wall, South Overlook!
          - East Barons' Approach: 425 Barons' Stair Gatehouse (`cv_customs` -> C420_STAIR -> 425) +
            Canonical FIRST BARRICADE Tag Double (PC + Mother Gutter vs Directorate Mallory & Kade on :CORROSIVE_MIRE)!
      * Tier 1 Lower Sump Canal, Harbour Approach & Throat Tunnel:
          - Sump Harbourmaster Gate (`wh_d` -> C420_DOCKS -> 424 Sump Docks), Sump outflow canal & waterfall,
            SW Guarded Gate -> 852 The Throat (Act V), SE Abyssal Chasm Overlook peering toward drowned Aurelia!
  - 421 Underveil Pokémon Center (25x18, TS 34 via `pckit.build_grand_pc`, `theme='underveil'`, `size='capital'`,
      `layout='apothecary_marsh'`) — 0 fake stairs, 0 waffle stickers, 0 floating mini-marts, 0px void, HealingSpot synced to 420!
  - 422 Underveil Mart (22x16, TS 34 — Grand Nocturnal Supply Mart, dark gothic masonry, spotless 0x8f navy L-counter,
      automatic TS 34 interior cast shadows, Badge-16 nocturnal/Dark stock incl. DUSKBALL, BLACKGLASSES, MAGICALSEED!).
  - 423 Underveil - Moon Market (48x38, TS 60, :NEW_MOON)
      * Lively lantern-lit subterranean bazaar over drowned plaza & canal:
        Nyx's Stall With No Goods (V138 1->2, Secrets for Sale hangout, Comedy "The Price", Nyx's Bargain & Confession
        `:ch17_nyx` V138 4->5 + ARENA_SCHEMATICS!), Moon Market Steps Nadir Independence autorun/trigger (V138 2->3,
        S149=ON, V111=3!), Ysolde's 41 Lanterns dusk beat (V138 10->11), Morpeko "Market Day" gift (Lv 45),
        Six-Fingers Ottoline + 3 Kennel Cages (`NA_DOGS_OF_THE_MOON_MARKET` / Houndoominite), Mother Gutter's Ledger
        (`NA_GUTTER_DEBTS` + SUMP_BARON boss fight Lv 71-73), Glassfall Sliver #3 under stall, Postgame echo!
  - 424 Underveil - Sump Docks (48x36, TS 60, :WATER_SURFACE)
      * Subterranean tidal harbour with timber piers, cranes, moored skiffs & upper Net-Loft catwalk:
        Gale Post Dive Barge with Sahar Ostrand (V138 5..6->7 Aurelia Dive -> guarded 824 + Field Notes hangout) &
        Edda (Tide Tables hangout + smuggler stock), Brann's Confession on the bollard (V138 11->12),
        END OF ACT IV Closing Scene "Thirty Days" (V138 12->13 -> V101=5, V102=18!), Net-Loft hidden SHARPEDONITE
        Mega Stone hook (`design/TRIAL_EVENTS.yaml` L451-455!), verified FREE PBS Trainer [FISHERMAN, Lowell]!
  - 425 Underveil - Barons' Stair (36x52, TS 60, :CORROSIVE_MIRE)
      * Dramatic 4-tier vertical slum ascent clinging to an Aurelian tower, linking 420 (bottom) <-> 426 Bell Tower (top):
        Second Barricade standoff with Directorate shield line, 3-prompt fatal choice `GO_INTO_THE_LINE` + Courier warnings +
        Bell of Aurel chime (V138 -> 1!), 2 verified FREE PBS Directorate trainers ([MERIDIAN_DIRECTORATE, Tull] & Grane)!
  - 426 Underveil - Bell Tower of Aurel (27x40, TS 60 cvZ/qy, :CAVE)
      * Vertical ruined drowned-tower interior connecting 420 Lantern Tiers <-> 425 Barons' Stair summit!
        Flooded inner shaft, Great Bronze Bell of Aurel (`S961`), 2 verified FREE PBS trainers ([PSYCHIC_M, Thaddeus], [BURGLAR, Soot])!
  - 427 Nyx's Hall of Whispers (31x23, TS 59 PF Rejuv Manor, :NEW_MOON)
      * Nadir's subterranean Royal Court & Shadow Broker's Great Hall: velvet carpets, ledger library, roaring hearth,
        Nadir Festival Delegation council reacting to S149 & `:ch17_nyx`, Cipher Desk, DARKGEM!
  - 429 Drowned Cathedral of Aurel (35x33, TS 59 PF Rejuv Manor, :HOLLOW_CATHEDRAL)
      * Half-flooded ancient Aurelian nave: submerged side aisles (`Cave Pool` + `Sea deep`), golden inlaid raised central
        causeway, elevated High Altar with 6 Choir mosaic plaques foreshadowing the Sun Court & Princess Maren!

Run:
    /usr/bin/python3 -I mapgen/layouts/underveil_town.py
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
import lumenkit as LK
from cavekit import Cave, FLOOR, TER, MASS
from manor import Manor
import rcompose as RC
import render as R
import passguard as PG
import craftkit as CK
import depthkit as DK
import pckit as PCK
from terrain import NB2AUTO

RAW_DIR = os.path.join(HERE, 'data', 'raw')
SPEC_DIR = os.path.join(HERE, 'specs')

TID_OUT = 60         # PF Rejuv Lumen: subterranean lantern-lit city, docks, stairs, ruined tower
TID_MANOR = 59       # PF Rejuv Manor: Nyx's Hall of Whispers (427) & half-flooded Drowned Cathedral (429)
TID_INT = 34         # Prismfall Interior: 421 Capital PC & 422 Grand Nocturnal Mart
VOID34 = 5437

UND_POS = [0, 16, 18]
UND_HEAL_SPOT = [420, 17, 34]   # Walkable stone tile directly south of cv_pc door (17, 33) on 420!

# Canonical Ch17 & Underveil Integer Flag IDs (ZERO collisions repo-wide!)
V_STORY_ACT = 101
V_STORY_CHAPTER = 102
V_NADIR_STATE = 111       # 3 = Independent
V_CH17_STEP = 138         # 0..13 canonical Ch17 progression
S_CH17_AURELIA_DONE = 147
S_CH17_SHARD_NAMED = 148
S_CH17_NADIR_INDEP = 149

# Local Underveil town/district state (S960..S963 / V960..V965; moved off Gym 16/17's 380-389 blocks)
S_BARRICADE1_HELD = 960   # 420 First Barricade tag double won (Mother Gutter + PC vs Mallory & Kade)
S_BELL_RUNG = 961         # 426 Great Bronze Bell of Aurel rung
S_MORPEKO_GIFT = 962      # 423 Morpeko "Market Day" adopted
S_MARKET_SLIVER = 963     # 423 Glassfall Sliver #3 under stall claimed
V_DELIVER_LETTERS = 960   # 420 ZE_LETTERS_DOWN 5-door delivery bitmask (bits 0..4 = 31)
V_LEDGER_STATE = 961      # 423 NA_GUTTER_DEBTS (0=open, 1=active, 2=debts settled, 3=done)
V_LEDGER_MASK = 962       # 423 3-debtor bitmask (bits 0..2 = 7)
V_NYX_SECRETS = 963       # 423 Nyx Hangout rumor index
V_SAHAR_NOTES = 964       # 424 Sahar Hangout Field Notes index
V_EDDA_TIDES = 965        # 424 Edda Hangout Tide Tables index

# Register 5-row & 4-row subterranean stone retaining cliff kits (cliff geometry ONLY — ZERO outdoor shadow strips!)
_rw5 = DK.extend_cliff_rows('rw', total_rows=5, register_as='rw5_und')
_rw5['vines'] = None      # Clean damp subterranean stone masonry
_rw4 = DK.extend_cliff_rows('rw', total_rows=4, register_as='rw4_und')
_rw4['vines'] = None
DK.extend_cliff_rows('lmw', total_rows=5, register_as='lmw5')


# =================================================================================================
# Shared TS 59 Gothic Manor / Drowned Cathedral Builder (427 & 429)
# =================================================================================================
class UnderveilManor(Manor):
    """TS 59 Manor / Flooded Cathedral builder with custom stone/carpet/water floors & zero inverted inlays."""

    def __init__(self, W, H, seed, tid=TID_MANOR, pool='Cave Pool'):
        Cave.__init__(self, W, H, 'F', seed, pool=pool, tid=tid)
        self.kit = {'default': 'cvF', TER: 'cvB'}
        self.STAIRS = tuple(P1('mn_stair_' + k) for k in 'lmr')
        self.rooms = []
        self.late = []
        self.floor_overrides = []
        self.inlay_boxes = []

    def floor_zone(self, x0, y0, x1, y1, style='slate'):
        self.floor_overrides.append((x0, y0, x1, y1, style))

    def gold_inlay(self, x0, y0, x1, y1):
        self.inlay_boxes.append((x0, y0, x1, y1))

    def _apply_custom_floors(self):
        L = self.L
        pave = [P1('lm_pave%d' % i) for i in range(8)]
        low = [P1('lm_low%d' % i) for i in range(4)]
        plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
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
                    elif style == 'walnut':
                        L[0, y, x] = P1('H_f%d' % ((x + y) % 4))
                    elif style == 'mahogany':
                        L[0, y, x] = P1('N_f%d' % ((x + y) % 4))
                    elif style == 'slate':
                        L[0, y, x] = P1('T_f%d' % ((x * 3 + y * 5) % 4))
                    elif style == 'obsidian':
                        L[0, y, x] = P1('Z_f%d' % ((x * 3 + y * 5) % 4))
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


# =================================================================================================
# Shared Event, Guarded Transfer, Ruby Syntax & Strict Anti-P0 Verification Helpers
# =================================================================================================
def _guarded_transfer(map_id, tx, ty, direction, blocked_text, pre_check_ruby=None, se='Door enter'):
    dir_num = {'down': 2, 'left': 4, 'right': 6, 'up': 8}[direction]
    se_line = f'pbSEPlay("{se}", 80, 100)\n' if se else ''
    transfer_rb = (
        f'{se_line}'
        'pbFadeOutIn do\n'
        f'  $game_temp.player_new_map_id = {map_id}\n'
        f'  $game_temp.player_new_x = {tx}\n'
        f'  $game_temp.player_new_y = {ty}\n'
        f'  $game_temp.player_new_direction = {dir_num}\n'
        '  $scene.transfer_player\n'
        'end'
    )
    if pre_check_ruby:
        then_body = [{'script': pre_check_ruby.replace('__TRANSFER__', transfer_rb)}]
    else:
        then_body = [{'script': transfer_rb}]
    return [{
        'if': f'pbRgssExists?("Data/Map{map_id:03d}.rxdata")',
        'then': then_body,
        'else': [
            blocked_text,
            {'script': 'pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)'},
        ],
    }]


def _make_npc(name, at, sprite, d, lines, move='fixed', step_anime=False):
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [{
            'graphic': {'sprite': sprite, 'dir': d},
            'trigger': 'action',
            'move': move,
            'step_anime': step_anime,
            'commands': list(lines),
        }],
    }


def _sign(name, at, text):
    return {'type': 'sign', 'name': name, 'at': list(at), 'post': False, 'text': text}


def _visible_item(at, item_id, name='Item'):
    return {'type': 'item', 'name': name, 'at': list(at), 'item': item_id, 'hidden': False}


def _hidden_item(at, item_id, name='HiddenItem'):
    return {'type': 'item', 'name': name, 'at': list(at), 'item': item_id, 'hidden': True}


def _trainer(at, ttype, name, d, intro, after, sight=3, field='NEW_MOON'):
    return {
        'type': 'trainer',
        'name': f'Trainer({sight})',
        'at': list(at),
        'sight': sight,
        'dir': d,
        'sprite': 'trainer_' + ttype,
        'trainer': [ttype, name],
        'intro': intro,
        'after': after,
        'rules': [f'setBattleRule("field", :{field})'],
    }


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
                for ch in c.get('choices', []) or []:
                    if isinstance(ch, dict):
                        _walk(ch.get('commands'))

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


def _assert_braziers_intact(Lr, tid, braziers, label):
    br_ref = RC.resolve(np.array(STAMPS['fw_brazier']['layers'], dtype=np.int32), tid)
    flame_tid = int(br_ref[2, 0, 0])
    base_tid = int(br_ref[1, 1, 0])
    for bx, by in braziers:
        assert int(Lr[2, by, bx]) == flame_tid, f'{label}: fw_brazier flame damaged at ({bx},{by})!'
        assert int(Lr[1, by + 1, bx]) == base_tid, f'{label}: fw_brazier base damaged at ({bx},{by+1})!'


def _verify_map_strict(Lr, tid, events, start, label, check_rubric=False, exit_row=None,
                       outdoor=False, must_be_clear=(), signpost_bases=(), max_cut_pct=3.5):
    import build as B
    ts = R.tilesets()[tid]
    Z, H, W = Lr.shape
    max_tid = len(ts['passages'])
    assert (Lr[0] > 0).all(), f'{label}: void L[0] cells found!'
    assert (Lr >= 0).all() and (Lr < max_tid).all(), f'{label}: out-of-bounds tile IDs found!'

    # ZERO tag==12 slippery ice tiles
    ice_hits = [
        (z, x, y, int(Lr[z, y, x]))
        for z in range(Z) for y in range(H) for x in range(W)
        if int(Lr[z, y, x]) > 0 and ts['terrain_tags'][int(Lr[z, y, x])] == 12
    ]
    assert not ice_hits, f'{label}: unintended tag==12 slippery ice tiles: {ice_hits[:4]}'

    # ZERO pf_glow; ZERO outdoor cv_shaft
    if tid in (TID_OUT, TID_MANOR):
        glow_tids = {int(t) for t in RC.resolve(np.array(STAMPS['pf_glow']['layers'], dtype=np.int32), tid).flatten() if t > 0}
        assert not np.isin(Lr, list(glow_tids)).any(), f'{label}: forbidden pf_glow detected!'
        if outdoor:
            shaft_tids = {int(t) for t in RC.resolve(np.array(STAMPS['cv_shaft']['layers'], dtype=np.int32), tid).flatten() if t > 0}
            assert not np.isin(Lr, list(shaft_tids)).any(), f'{label}: forbidden outdoor cv_shaft detected!'

    # Passguard
    ev_pts = [tuple(e['at']) for e in events if e and e.get('at')]
    hits = PG.hits(Lr, ts, ev_pts)
    assert not hits, f'{label}: passguard hits {hits[:5]}'

    # Duplicate coordinates
    seen = {}
    for e in events:
        pt = tuple(e['at'])
        assert pt not in seen, f'{label}: duplicate event at {pt}: {seen[pt]} vs {e.get("name")}'
        seen[pt] = e.get('name') or e.get('type')

    # Solid events (for floodfill & trainer sightline)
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

    # Anti-P0: ZERO over_trigger? traps!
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
                assert not B.cell_passable(Lr, ts, ax, ay), f'{label}: no-gfx action {e.get("name")} on passable ({ax},{ay})!'

    # Signpost bases solid
    for sx, sy in signpost_bases:
        assert not B.cell_passable(Lr, ts, sx, sy), f'{label}: signpost base ({sx},{sy}) passable!'

    # Hidden items: L[2] == 0; Visible items: passable
    for e in events:
        if e.get('type') == 'item':
            ix, iy = int(e['at'][0]), int(e['at'][1])
            if e.get('hidden'):
                assert int(Lr[2, iy, ix]) == 0, f'{label}: hidden item {e["item"]} at ({ix},{iy}) has L2={Lr[2,iy,ix]}!'
            else:
                assert B.cell_passable(Lr, ts, ix, iy), f'{label}: visible item {e["item"]} at ({ix},{iy}) blocked!'

    # Must-be-clear walkable cells
    for cx, cy in must_be_clear:
        assert B.cell_passable(Lr, ts, cx, cy) and (cx, cy) not in solid_ev, f'{label}: clear tile ({cx},{cy}) blocked!'

    # Trainer sightlines unobstructed
    dvec = {'down': (0, 1), 'up': (0, -1), 'left': (-1, 0), 'right': (1, 0)}
    for e in events:
        if e.get('type') == 'trainer':
            tx, ty = int(e['at'][0]), int(e['at'][1])
            dx, dy = dvec[e['dir']]
            for step in range(1, int(e.get('sight', 3)) + 1):
                nx, ny = tx + dx * step, ty + dy * step
                assert 0 <= nx < W and 0 <= ny < H and B.cell_passable(Lr, ts, nx, ny) and (nx, ny) not in solid_ev, \
                    f'{label}: Trainer {e["trainer"]} sightline blocked at ({nx},{ny}) step={step}!'

    # Reachability flood-fill from start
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

    # Every event reachable (on tile or adjacent for solid/sign/door events)
    for e in events:
        ax, ay = int(e['at'][0]), int(e['at'][1])
        et = e.get('type')
        if et == 'event' and ((e.get('pages') or [{}])[0].get('trigger') == 'autorun'):
            continue
        if (ax, ay) in vis:
            continue
        if any((ax + dx, ay + dy) in vis for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0))):
            continue
        # Counter-across reachability (RPG Maker XP 0x80 counter flag: player stands 2 tiles away across counter!)
        across_ctr = False
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            mx, my, px, py = ax + dx, ay + dy, ax + 2 * dx, ay + 2 * dy
            if (px, py) in vis and 0 <= mx < W and 0 <= my < H:
                if any((ts['passages'][int(Lr[z, my, mx])] & 0x80) != 0 for z in (0, 1, 2) if int(Lr[z, my, mx]) > 0):
                    across_ctr = True
                    break
        if across_ctr:
            continue
        raise AssertionError(f'{label}: event {e.get("name")} ({et}) at ({ax},{ay}) is UNREACHABLE!')

    all_pass = sum(1 for y in range(H) for x in range(W) if B.cell_passable(Lr, ts, x, y) and (x, y) not in solid_ev)
    cut_pct = (all_pass - len(vis)) / max(1, all_pass) * 100.0
    assert cut_pct <= max_cut_pct, f'{label}: cut_pct={cut_pct:.2f}% > {max_cut_pct}% (vis={len(vis)}/{all_pass})!'

    # Rubric check (if flagged)
    rub_str = ''
    if check_rubric:
        r_res = B.rubric(Lr)
        rub_str = f' | rubric={r_res}'
        assert r_res['layer2'] >= 50.0, f'{label}: rubric layer2 {r_res["layer2"]:.1f}% < 50%!'
        assert r_res['layer3'] >= 18.0, f'{label}: rubric layer3 {r_res["layer3"]:.1f}% < 18%!'
        assert r_res.get('mirror', 0.0) < 50.0, f'{label}: rubric symmetry {r_res.get("mirror")}% >= 50%!'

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


# =================================================================================================
# TS 60 Subterranean Grand City / District Builder Helpers (ZERO outdoor depthkit shadow strips!)
# =================================================================================================
def _new_underveil_city(mid, W, H, kit_rows=5):
    kname = 'rw5_und' if kit_rows == 5 else 'rw4_und'
    kdict = {1: kname, 2: kname, 3: 'lmw5' if kit_rows == 5 else kname, 4: kname, 5: kname, 'default': kname}
    m = K.RMap(W, H, TID_OUT, seed=mid * 17 + 11, water='Still water', kit=kdict)
    m.cls[:] = 'u'
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'W': ('Sea deep', 'rejuvenation'),
        'u': ('Gravel Spring', 'pf'),
        'd': ('Gravel Spring', 'pf'),
    }
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')
    return types.SimpleNamespace(m=m, mid=mid, W=W, H=H), m


def _paint_tier_ground(r, target_ht, palette, seed=0):
    m = r.m
    rng = random.Random(r.mid * 131 + target_ht * 19 + seed)
    for y in range(r.H):
        for x in range(r.W):
            if m.ht[y, x] == target_ht and m.cls[y, x] not in ('w', 'W'):
                # Always paint L[0] on ht==4 (even under cliff lips!) so ZERO bright-green grass edges peek out!
                if target_ht >= 4 or not m.cliff[y, x]:
                    m.L[0, y, x] = rng.choice(palette)


def _dress_water_glints(r, seed=1):
    """Subtle cool silver-blue shimmer flecks across dark subterranean Sump water."""
    m = r.m
    rng = random.Random(seed * 53 + 17)
    glints = [P1('hb_glint%d' % i) for i in range(4)]
    for y in range(r.H):
        for x in range(r.W):
            if m.cls[y, x] in ('w', 'W') and int(m.L[1, y, x]) == 0 and int(m.L[2, y, x]) == 0:
                v = rng.random()
                if v < 0.24:
                    m.L[1, y, x] = glints[(x * 3 + y * 7 + seed) % 4]
                elif v < 0.36:
                    m.L[2, y, x] = glints[(x * 11 + y * 5 + seed) % 4]


def _paint_tile_rect(r, x0, y0, x1, y1, palette, z=0, seed=0, under_props=False):
    m = r.m
    rng = random.Random(r.mid * 97 + x0 * 13 + y0 * 7 + seed)
    for y in range(max(0, y0), min(r.H, y1 + 1)):
        for x in range(max(0, x0), min(r.W, x1 + 1)):
            if m.cliff[y, x] or (m.taken[y, x] and not under_props) or m.cls[y, x] in ('w', 'W'):
                continue
            t = rng.choice(palette)
            if z == 0:
                m.L[0, y, x] = t
            elif int(m.L[z, y, x]) == 0:
                m.L[z, y, x] = t


def _paint_water_mask(r, mask, auto_name='Still water', cls_char='w'):
    m = r.m
    w0 = K.V(auto_name, 'rejuvenation')
    mk = mask.astype(bool)
    for y, x in np.argwhere(mk):
        sh = NB2AUTO[CK.nbits(mk, x, y)]
        m.L[0, y, x] = w0 + sh
        m.L[1, y, x] = 0
        m.L[2, y, x] = 0
        m.cls[y, x] = cls_char


def _frame_water_coping(r, mask):
    m = r.m
    H, W = r.H, r.W
    mk = mask.astype(bool)
    kn, ks, kw, ke = P1('lm_kerbN'), P1('lm_kerbS'), P1('lm_kerbW'), P1('lm_kerbE')
    slate = [P1('T_f0'), P1('T_f1')]
    for y in range(H):
        for x in range(W):
            if mk[y, x] or m.cliff[y, x] or m.taken[y, x] or m.cls[y, x] in ('w', 'W'):
                continue
            wN = y > 0 and mk[y - 1, x]
            wS = y + 1 < H and mk[y + 1, x]
            wW = x > 0 and mk[y, x - 1]
            wE = x + 1 < W and mk[y, x + 1]
            diag = any(0 <= y + dy < H and 0 <= x + dx < W and mk[y + dy, x + dx]
                       for dy in (-1, 1) for dx in (-1, 1))
            if not (wN or wS or wW or wE or diag):
                continue
            if wS and not (wN or wW or wE):
                t = ks
            elif wN and not (wS or wW or wE):
                t = kn
            elif wE and not (wN or wS or wW):
                t = ke
            elif wW and not (wN or wS or wE):
                t = kw
            else:
                t = slate[(x + y) % 2]
            m.L[0, y, x] = t


def _place_bldg(r, name, x, y, door_link=None, door_name=None, plaque=None, arch_clear=None):
    m = r.m
    st = STAMPS[name]
    w, h = st['w'], st['h']
    m.stamps.append((name, x, y))
    L = np.array(st['layers'])
    occ = L.max(axis=0) > 0
    if arch_clear:
        for ax, ay in arch_clear:
            lx, ly = ax - x, ay - y
            if 0 <= lx < w and 0 <= ly < h:
                occ[ly, lx] = False
    m.taken[y:y + h, x:x + w] |= occ
    m.bodym[y:y + h, x:x + w] |= occ
    d = st.get('door')
    if d is not None:
        dx, dy = x + d[0], y + d[1]
        if door_link:
            return {
                'type': 'door',
                'at': [dx, dy],
                'gfx': ['', 0, 2],
                'name': door_name or (name + ' door'),
                'link': door_link,
                'fixed': True,
            }, (dx, dy)
        elif plaque:
            return {'type': 'sign', 'name': door_name or 'Door plaque', 'at': [dx, dy], 'post': False, 'text': plaque}, (dx, dy)
        return None, (dx, dy)
    return None, None


def _place_prop(r, name, x, y, solid=True, z_override=None):
    m = r.m
    st = STAMPS[name]
    w, h = st['w'], st['h']
    if not (0 <= x and x + w <= r.W and 0 <= y and y + h <= r.H):
        return False
    if z_override is None:
        m.stamps.append((name, x, y))
    else:
        L = st['layers']
        for dy in range(h):
            for dx in range(w):
                for sz in (0, 1, 2):
                    t = int(L[sz][dy][dx])
                    if t:
                        m.over.append((z_override if sz == 1 else sz, x + dx, y + dy, t))
    if solid:
        L = np.array(st['layers'])
        occ = L.max(axis=0) > 0
        m.taken[y:y + h, x:x + w] |= occ
        m.bodym[y:y + h, x:x + w] |= occ
    return True


def _place_brazier_out(r, bx, by, braziers):
    m = r.m
    st = STAMPS['fw_brazier']['layers']
    m.over.append((2, bx, by, int(st[2][0][0])))
    m.over.append((1, bx, by + 1, int(st[1][1][0])))
    m.taken[by + 1, bx] = True
    m.bodym[by + 1, bx] = True
    braziers.append((bx, by))


def _place_signpost(r, events, sign_bases, name, sx, sy, text):
    _place_prop(r, 'pf_signpost', sx, sy, solid=True)
    events.append({'type': 'sign', 'name': name, 'at': [sx, sy + 1], 'post': False, 'text': text})
    sign_bases.append((sx, sy + 1))


def _place_rail_row(r, x0, x1, y, style='qy'):
    m = r.m
    if style == 'lm':
        rw, rm, re_ = P1('lm_railing_w'), P1('lm_railing_m'), P1('lm_railing_e')
    else:
        rw, rm, re_ = P1(f'{style}_rail_w'), P1(f'{style}_rail_m'), P1(f'{style}_rail_e')
    for x in range(x0, x1 + 1):
        t = rw if x == x0 else (re_ if x == x1 else rm)
        m.over.append((1, x, y, t))
        m.taken[y, x] = True
        m.bodym[y, x] = True


def _place_inlay_rect(r, x0, y0, x1, y1):
    m = r.m
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if not m.inb(x, y) or m.cliff[y, x] or m.taken[y, x] or m.cls[y, x] in ('w', 'W'):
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
            m.L[0, y, x] = P1('lm_inlay_' + k)


def _dress_underveil_rubric(r, seed, hidden_pts=(), exclude_pts=(), max_ht=5, skip_mask=None):
    """Clean subterranean stone patina dressing (subtle dust/mortar/pebbles) — ZERO black square blotches,
    ZERO orange confetti, ZERO pf_glow, ZERO cv_shaft, and ZERO automated outdoor depthkit cast-shadow strips!"""
    m = r.m
    H, W = r.H, r.W
    gs_v0 = K.V('Gravel Spring', 'pf')
    stone_v = {4: P1('L_f0'), 3: P1('lm_pave0'), 2: P1('lm_low0'), 1: P1('T_f0')}
    for y in range(H):
        for x in range(W):
            if gs_v0 <= int(m.L[0, y, x]) < gs_v0 + 48:
                m.L[0, y, x] = stone_v.get(int(m.ht[y, x]), P1('lm_low0'))
            if gs_v0 <= int(m.L[1, y, x]) < gs_v0 + 48:
                m.L[1, y, x] = 0
    rng = random.Random(seed * 71 + 313)
    Patina = [P1('mn_dust0'), P1('mn_dust1'), P1('mn_dust2'), P1('lm_wear4')]
    Crack = [P1('lm_wear2'), P1('lm_wear4')]
    Peb = [P1('E_rubble0'), P1('E_rubble1')]
    hid = set(hidden_pts)
    exc = set(exclude_pts) | hid

    def _ok(x, y):
        if skip_mask is not None and skip_mask[y, x]:
            return False
        return (not m.cliff[y, x] and not m.taken[y, x] and m.ht[y, x] < max_ht
                and m.cls[y, x] not in ('w', 'W') and (x, y) not in exc)

    for y in range(H):
        for x in range(W):
            if not _ok(x, y):
                continue
            if int(m.L[1, y, x]) == 0:
                v = rng.random()
                if m.ht[y, x] >= 4:
                    if v < 0.62:
                        m.L[1, y, x] = rng.choice(Peb + Patina)
                elif m.ht[y, x] <= 1:
                    if v < 0.25:
                        m.L[1, y, x] = rng.choice(Peb)
                    elif v < 0.60:
                        m.L[1, y, x] = rng.choice(Patina + Crack)
                elif m.ht[y, x] == 2:
                    if v < 0.56:
                        m.L[1, y, x] = rng.choice(Patina + Crack)
                else:
                    if v < 0.48:
                        m.L[1, y, x] = rng.choice(Patina)

    # Break horizontal symmetry
    for y in range(H):
        for x in range(W // 2):
            mx = W - 1 - x
            if (int(m.L[0, y, x]), int(m.L[1, y, x]), int(m.L[2, y, x])) == (
                int(m.L[0, y, mx]), int(m.L[1, y, mx]), int(m.L[2, y, mx])
            ):
                for tx in (x, mx):
                    if not _ok(tx, y):
                        continue
                    if int(m.L[1, y, tx]) == 0:
                        m.L[1, y, tx] = rng.choice(Patina)
                        break
                    elif int(m.L[2, y, tx]) == 0 and (tx, y) not in hid:
                        m.L[2, y, tx] = P1('lm_wear4')
                        break

    # Guarantee layer2 >= 62% and layer3 >= 23% with clean subtle specular patina (0 blotches!)
    if (m.L[1] > 0).mean() * 100.0 < 62.0:
        cands = [(x, y) for y in range(H) for x in range(W) if int(m.L[1, y, x]) == 0 and _ok(x, y)]
        rng.shuffle(cands)
        need = int((0.66 - (m.L[1] > 0).mean()) * H * W)
        for x, y in cands[:max(0, need)]:
            m.L[1, y, x] = rng.choice(Patina + Crack)

    if (m.L[2] > 0).mean() * 100.0 < 23.0:
        cands2 = [(x, y) for y in range(H) for x in range(W)
                  if int(m.L[2, y, x]) == 0 and _ok(x, y) and (x, y) not in hid]
        rng.shuffle(cands2)
        need2 = int((0.25 - (m.L[2] > 0).mean()) * H * W)
        for x, y in cands2[:max(0, need2)]:
            m.L[2, y, x] = P1('lm_wear4')


def _strip_gravel_and_water_fringes(Lr, m, stone_by_ht):
    """Strip mint-green Gravel Spring autotiles (144..191) and green grassy Still water rims (49..95)
    into crisp subterranean dark stone & pure dark canal/sump water."""
    H, W = Lr.shape[1], Lr.shape[2]
    for y in range(H):
        for x in range(W):
            t0 = int(Lr[0, y, x])
            if 144 <= t0 < 192:
                Lr[0, y, x] = stone_by_ht.get(int(m.ht[y, x]), stone_by_ht.get(2, stone_by_ht[1]))
            elif 48 <= t0 < 96:
                Lr[0, y, x] = 48
            elif 96 <= t0 < 144:
                Lr[0, y, x] = 96
            if 144 <= int(Lr[1, y, x]) < 192:
                Lr[1, y, x] = 0


def _ts60_stone_map():
    return {
        ht: int(RC.resolve(np.array([[[P1(nm)]]], dtype=np.int32), TID_OUT)[0, 0, 0])
        for ht, nm in ((5, 'L_f0'), (4, 'L_f0'), (3, 'lm_pave0'), (2, 'lm_low0'), (1, 'T_f0'))
    }


def _place_wooden_bridge_h(r, x0, x1, y0, y1):
    """Lay a crisp 100% walkable wooden canal bridge (`fw_bridge_n0/m0/s0`) over Still water."""
    m = r.m
    for y in range(y0, y1 + 1):
        t = P1('fw_bridge_n0' if y == y0 else ('fw_bridge_s0' if y == y1 else 'fw_bridge_m0'))
        for x in range(x0, x1 + 1):
            m.L[0, y, x] = t
            m.L[1, y, x] = 0
            m.L[2, y, x] = 0
            m.cls[y, x] = 'u'


# =================================================================================================
# 1. MAP 420 — UNDERVEIL - LANTERN TIERS (84x68 Grand v2 Subterranean Cliff Metropolis, TS 60, :NEW_MOON)
# =================================================================================================
def build_420():
    W, H = 84, 68
    r, m = _new_underveil_city(420, W, H, kit_rows=5)

    # ---- 1. Sculpt 3-Tier Subterranean Cliff Metropolis with 5-Row Stone Retaining Cliffs ----
    m.ht[:, :] = 4  # Surrounding cavern massif

    # TIER 3 — Upper Cathedral, Hall of Whispers & Gym 16 Citadel Cliffs (ht=3, lmw5)
    m.ht[2:22, 6:33] = 3      # NW Terrace: Nyx's Hall of Whispers (427) & Midstair Lift Gate (lip y=21 -> drop y=21..25)
    m.ht[2:23, 33:55] = 3     # North-Central Hero Summit: Underveil Gym 16 Citadel (430) (lip y=22 -> drop y=22..26)
    m.ht[2:22, 55:78] = 3     # NE Terrace: Drowned Cathedral of Aurel (429) & Hanging Stair Gate (lip y=21 -> drop y=21..25)
    # NW Guarded Cliff-Lift Throat -> 830 Midstair (x=10..13, y=0)
    m.ht[0:4, 10:14] = 3
    # NE Guarded Hanging Stair Throat -> 820 The Hanging Stair (x=73..76, y=0)
    m.ht[0:4, 73:77] = 3

    # TIER 2 — Mid Lantern Tiers, Civic Plaza, Moon Market Arcade & Barons' Approach (ht=2, rw5_und)
    m.ht[22:47, 6:33] = 2     # West Lantern Tier: 421 PC, 422 Mart & ZE_LETTERS_DOWN shanties (lip y=46 -> drop y=46..50)
    m.ht[23:48, 33:55] = 2    # Central Lantern Square: 423 Moon Market Arcade & 426 Bell Tower (lip y=47 -> drop y=47..51)
    m.ht[22:47, 55:78] = 2    # East Barricade Quarter: First Barricade & 425 Barons' Stair Gatehouse (lip y=46 -> drop y=46..50)

    # TIER 1 — Lower Sump Canal, Sump Docks Gateway, Throat Tunnel & Chasm Overlook (ht=1)
    m.ht[47:65, 6:33] = 1     # SW Sump Canal & Throat Tunnel Approach
    m.ht[48:65, 33:56] = 1    # South-Central Sump Harbourmaster Gate -> 424 Sump Docks
    m.ht[47:65, 56:72] = 1    # SE Lantern Overlook Balcony peering over Abyssal Aurelia Chasm (x=72..83!)
    # Sculpted outer corners & SW Throat Tunnel exit (x=10..13, y=67 -> 852 The Throat!)
    m.ht[62:68, 0:9] = 4
    m.ht[62:68, 72:84] = 4
    m.ht[64:68, 10:14] = 1

    # ---- 2. Four Grand 4-Wide 5-Row Stone Staircases Connecting All 3 Tiers ----
    m.stairs(26, 21, w=4, n=5, c='u')   # Tier 3 NW Hall Summit   -> Tier 2 West Lantern Tier (y=21..25)
    m.stairs(58, 21, w=4, n=5, c='u')   # Tier 3 NE Cathedral     -> Tier 2 East Barricade Quarter (y=21..25)
    m.stairs(25, 46, w=4, n=5, c='u')   # Tier 2 West Civic       -> Tier 1 Sump Canal Wharf (y=46..50)
    m.stairs(59, 46, w=4, n=5, c='u')   # Tier 2 East Barricade   -> Tier 1 SE Overlook (y=46..50)

    m.plan_cliffs(rows=5)

    # ---- 3. Subterranean Sump Canal, 5-Row Outflow Waterfall & Abyssal Chasm Overlook ----
    canal_mask = np.zeros((H, W), dtype=bool)
    canal_mask[44:46, 30:33] = True     # Upper Tier 2 sump drain sluice feeding waterfall at y=46..50
    canal_mask[51:63, 29:37] = True     # Tier 1 flooded Sump Canal (crossed cleanly by wooden bridge at y=55..57!)
    deep_mask = np.zeros((H, W), dtype=bool)
    deep_mask[59:62, 31:35] = True

    E = []
    sign_bases = []
    braziers = []
    seal_doors = []

    # ---- 4. Monumental Staggered Subterranean Skyline (1:2:3 Height Ratio: 6t -> 10t -> 17t!) ----

    # === TIER 3 UPPER CATHEDRAL, HALL OF WHISPERS & GYM 16 CITADEL ===
    # (a) HERO FOCAL LANDMARK: Underveil Gym 16 — The Hall of Whispers Citadel (`lb_spire` 16x13 at (36, 4) -> door (44, 16)!)
    ev_gym, gym_door = _place_bldg(
        r, 'lb_spire', 36, 4,
        door_link='C420_GYM',
        door_name='Underveil Gym 16 Citadel',
    )
    assert gym_door == (44, 16), f'Unexpected Gym 16 door: {gym_door}'
    E.append(ev_gym)
    _place_prop(r, 'gt_tower', 33, 11, solid=True)
    _place_prop(r, 'gt_tower', 52, 11, solid=True)

    # (b) NW TERRACE: Nyx's Hall of Whispers (`cv_lantern` 12x9 gothic stone hall at (15, 8) -> door (21, 16) -> C420_HALL -> 427!)
    ev_hall, hall_door = _place_bldg(
        r, 'cv_lantern', 15, 8,
        door_link='C420_HALL',
        door_name="Nyx's Hall of Whispers",
    )
    assert hall_door == (21, 16), f'Unexpected Hall door: {hall_door}'
    E.append(ev_hall)
    # NW Midstair Lift-Head cages (`lm_lift`) flanking NW throat (x=10..13, y=0)
    _place_prop(r, 'lm_lift', 7, 4, solid=True)
    _place_prop(r, 'lm_lift', 14, 1, solid=False)
    _place_prop(r, 'pf_lantern', 9, 8, solid=True)

    # (c) NE TERRACE: Drowned Cathedral of Aurel (`cv_customs` 10x8 flanked by twin gothic spires at (59, 9) -> door (64, 16) -> C420_CATH -> 429!)
    ev_cath, cath_door = _place_bldg(
        r, 'cv_customs', 59, 9,
        door_link='C420_CATH',
        door_name='Drowned Cathedral of Aurel',
    )
    assert cath_door == (64, 16), f'Unexpected Cathedral door: {cath_door}'
    E.append(ev_cath)
    _place_prop(r, 'gt_tower', 56, 11, solid=True)
    _place_prop(r, 'gt_tower', 69, 11, solid=True)
    _place_prop(r, 'nr_col', 56, 17, solid=True)
    _place_prop(r, 'nr_col', 71, 17, solid=True)
    _place_prop(r, 'pf_bellpost', 74, 6, solid=True)

    # === TIER 2 MID LANTERN TIERS, CIVIC PLAZA & BARRICADE QUARTER ===
    # (d) 421 Underveil Pokémon Center (`cv_pc` 7x7 at (14, 27) -> door (17, 33) -> C420_PC -> 421!)
    ev_pc, pc_door = _place_bldg(r, 'cv_pc', 14, 27, door_link='C420_PC', door_name='Underveil Pokémon Center')
    assert pc_door == (17, 33), f'Unexpected PC door: {pc_door}'
    E.append(ev_pc)

    # (e) 422 Underveil Mart (`cv_mart` 6x6 at (13, 38) -> door (14, 43) -> C420_MART -> 422!)
    ev_mart, mart_door = _place_bldg(r, 'cv_mart', 13, 38, door_link='C420_MART', door_name='Underveil Mart')
    assert mart_door == (14, 43), f'Unexpected Mart door: {mart_door}'
    E.append(ev_mart)

    # (f) Stacked Vertical Shanties hosting the FIVE `ZE_LETTERS_DOWN` Delivery Doors!
    letter_specs = [
        (0, 'th_aa', (7, 25), 'Lantern Shanty Door #1',
         'Door #1 (Boiler-Maker\'s Widow): "A letter from the Cogsworth third shift?! Bless your boots, child — we thought the Directorate burned the postbag!"'),
        (1, 'sp_tav', (22, 27), 'Lantern Shanty Door #2',
         'Door #2 (Old Sump-Skiff Rigger): "From my boy up at Strade Works! Says he\'s bringing ginger cakes when the strike settles. Thank you!"'),
        (2, 'th_ab', (7, 36), 'Lantern Shanty Door #3',
         'Door #3 (Night-Shift Welder\'s Sister): "He\'s safe on the upper rim? That\'s all I needed to hear tonight. Keep your lantern low, traveller."'),
        (3, 'sp_inn', (21, 37), 'Lantern Shanty Door #4',
         'Door #4 (Lift-Cager\'s Family): "Five words in pencil from Midstair — worth more than Aurelian gold. Here, take my thanks!"'),
        (4, 'sp_masks', (28, 37), 'The Open Green Door (#5)',
         'THE GREEN DOOR — Open and empty inside; a kettle still sits warm on the cold grate. (Speak to the neighbour standing right beside the green door!)'),
    ]
    for bit, bstamp, (bx, by), dlabel, dmsg in letter_specs:
        _, ldoor = _place_bldg(r, bstamp, bx, by, door_name=dlabel)
        seal_doors.append(ldoor)
        mask_val = 1 << bit
        if bit == 4:
            # Green Door #5 checks neighbour dialogue & delivers letter!
            d_ruby = (
                f'if ($game_variables[{V_DELIVER_LETTERS}].to_i & {mask_val}) == 0\n'
                f'  pbMessage(_INTL({dmsg!r}))\n'
                '  pbMessage(_INTL("Neighbour (leaning out): \\"Looking for the green door\'s mum? She went to the barricade with a frying pan. She\'s fine. She\'s at the barricade. With a frying pan.\\""))\n'
                '  pbMessage(_INTL("You leave the last Cogsworth letter safely in the neighbour\'s care."))\n'
                f'  $game_variables[{V_DELIVER_LETTERS}] = $game_variables[{V_DELIVER_LETTERS}].to_i | {mask_val}\n'
                f'  cnt = (0..4).count {{ |i| ($game_variables[{V_DELIVER_LETTERS}].to_i & (1 << i)) != 0 }}\n'
                '  pbSEPlay("Item get", 80, 100) rescue nil\n'
                '  pbMessage(_INTL("ZE_LETTERS_DOWN delivery logged! ({1}/5 Underveil doors reached.)", cnt))\n'
                '  if cnt == 5\n'
                '    pbMessage(_INTL("All five third-shift letters from Cogsworth delivered safely through Underveil! The neighbours press two Exp. Candy L into your hand."))\n'
                '    pbReceiveItem(:EXPCANDYL, 2)\n'
                '  end\n'
                'else\n'
                '  pbMessage(_INTL("The green door stands ajar — her neighbour is keeping the Cogsworth letter dry until she returns from the barricade with her frying pan."))\n'
                'end'
            )
        else:
            d_ruby = (
                f'if ($game_variables[{V_DELIVER_LETTERS}].to_i & {mask_val}) == 0\n'
                f'  pbMessage(_INTL({dmsg!r}))\n'
                f'  $game_variables[{V_DELIVER_LETTERS}] = $game_variables[{V_DELIVER_LETTERS}].to_i | {mask_val}\n'
                f'  cnt = (0..4).count {{ |i| ($game_variables[{V_DELIVER_LETTERS}].to_i & (1 << i)) != 0 }}\n'
                '  pbSEPlay("Item get", 80, 100) rescue nil\n'
                '  pbMessage(_INTL("ZE_LETTERS_DOWN delivery logged! ({1}/5 Underveil doors reached.)", cnt))\n'
                '  if cnt == 5\n'
                '    pbMessage(_INTL("All five third-shift letters from Cogsworth delivered safely through Underveil! The neighbours press two Exp. Candy L into your hand."))\n'
                '    pbReceiveItem(:EXPCANDYL, 2)\n'
                '  end\n'
                'else\n'
                f'  pbMessage(_INTL("{dlabel}: The third-shift letter has already been safely delivered here."))\n'
                'end'
            )
        E.append({
            'type': 'event',
            'name': dlabel,
            'at': list(ldoor),
            'pages': [{'trigger': 'action', 'commands': [{'script': d_ruby}]}],
        })
    # Neighbour standing beside the Green Door at (32, 44)
    E.append(_make_npc('Green Door Neighbour', (32, 44), 'NPC 15', 'left', [
        "Neighbour: Looking for Mum at the green door? She went to the barricade with a frying pan.",
        "Neighbour: She's fine. She's at the barricade. With a frying pan. Knock on her green door if you're carrying a letter from topside!",
    ]))

    # (g) CENTRAL LANTERN SQUARE: 423 Moon Market Arcade (`lb_arcade` 12x5 + hanging lantern marquee `pf_p_lantern` -> door (42, 35) -> C420_MARKET -> 423!)
    ev_mkt, mkt_door = _place_bldg(r, 'lb_arcade', 36, 31, door_link='C420_MARKET', door_name='Moon Market Arcade')
    assert mkt_door == (42, 35), f'Unexpected Moon Market door: {mkt_door}'
    E.append(ev_mkt)
    _place_prop(r, 'pf_p_lantern', 40, 27, solid=True)
    _place_prop(r, 'pf_stall0', 36, 28, solid=True)
    _place_prop(r, 'pf_stall2', 44, 28, solid=True)

    # (h) CENTRAL-EAST: 426 Bell Tower of Aurel (`th_aa` 4x10 at (50, 26) -> door (52, 35) -> C420_BELL -> 426!)
    ev_bell, bell_door = _place_bldg(r, 'th_aa', 50, 26, door_link='C420_BELL', door_name='Bell Tower of Aurel')
    assert bell_door == (52, 35), f'Unexpected Bell Tower door: {bell_door}'
    E.append(ev_bell)
    _place_prop(r, 'pf_bellpost', 49, 33, solid=True)

    # (i) EAST BARRICADE QUARTER: 425 Barons' Stair Gatehouse (`cv_customs` 10x8 at (63, 28) -> door (68, 35) -> C420_STAIR -> 425!)
    ev_stair, stair_door = _place_bldg(r, 'cv_customs', 63, 28, door_link='C420_STAIR', door_name="Barons' Stair Gatehouse")
    assert stair_door == (68, 35), f'Unexpected Barons Stair door: {stair_door}'
    E.append(ev_stair)
    _place_prop(r, 'wh_a', 73, 27, solid=True)
    _, wha_door = None, (76, 35)
    seal_doors.append(wha_door)

    # === TIER 1 LOWER SUMP CANAL, DOCKS GATEWAY & CHASM OVERLOOK ===
    # (j) 424 Sump Docks Harbourmaster Gate (`wh_d` 7x9 at (40, 51) -> door (43, 59) -> C420_DOCKS -> 424!)
    ev_docks, docks_door = _place_bldg(r, 'wh_d', 40, 51, door_link='C420_DOCKS', door_name='Sump Docks Harbour Gate')
    assert docks_door == (43, 59), f'Unexpected Sump Docks door: {docks_door}'
    E.append(ev_docks)
    _place_prop(r, 'wh_c', 12, 51, solid=True)
    seal_doors.append((14, 57))
    _place_prop(r, 'hb_crane', 49, 53, solid=True)
    _place_prop(r, 'hb_wheelhouse', 19, 53, solid=True)
    _place_prop(r, 'hb_boat1', 31, 52, solid=False)
    _place_prop(r, 'hb_boat2', 32, 60, solid=False)

    # ---- 5. Canonical Ch17 Story Events, First Barricade Tag Double & Guarded Gates ----

    # (a) FIRST BARRICADE (East Tier 2 below NE Hanging Stair stairs: x=60..63, y=38..40!)
    # Mother Gutter + giant Muk "Collateral" vs Directorate Mallory & Kade (:CORROSIVE_MIRE tag double!)
    _place_prop(r, 'pf_barricade', 59, 41, solid=True)
    _place_prop(r, 'pf_barricade', 63, 41, solid=True)
    barricade1_ruby = (
        f'if $game_switches[{S_BARRICADE1_HELD}]\n'
        '  pbMessage(_INTL("\\\\pf[GUTTER,neutral]Mother Gutter: We held the first stair, topsider. Get up Barons\' Stair east of here — there\'s a second Directorate shield wall advancing on the lantern crowd!"))\n'
        'else\n'
        '  pbSEPlay("Wind", 75, 85) rescue nil\n'
        '  pbMessage(_INTL("\\\\pf[GUTTER,angry]Mother Gutter: Topsider! You\'re the ferry one. Good. Get up here. We\'ve got a Directorate line coming and I\'ve got one Muk!"))\n'
        '  if pbConfirmMessage(_INTL("Stand on the barricade beside Mother Gutter and her Muk against the Directorate pair?"))\n'
        '    pbRegisterPartner(:SUMP_BARON, "Mother Gutter", 17) rescue nil\n'
        '    setBattleRule("field", :CORROSIVE_MIRE)\n'
        '    win = TrainerBattle.start(:MERIDIAN_DIRECTORATE, "Mallory", :MERIDIAN_DIRECTORATE, "Kade")\n'
        '    pbDeregisterPartner rescue nil\n'
        '    if win\n'
        f'      $game_switches[{S_BARRICADE1_HELD}] = true\n'
        '      $game_map.need_refresh = true\n'
        '      muk = $game_map.events.values.find { |e| e.name.to_s.include?("Collateral") } rescue nil\n'
        '      Pokemon.play_cry(:MUK, 0, 85, 92) rescue nil\n'
        '      pbMoveRoute(muk, [PBMoveRoute::JUMP, 0, 0]) rescue nil if muk\n'
        '      pbWait(0.45)\n'
        '      pbMessage(_INTL("\\\\pf[GUTTER,neutral]Mother Gutter: Held. For now. They\'ll come back with the second line on Barons\' Stair right behind us — go see to it!"))\n'
        '    end\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[GUTTER,angry]Mother Gutter: Heal at the Poké Center west of here if you need to — Collateral can hold \'em for five minutes!"))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Mother Gutter (First Barricade)',
        'at': [61, 40],
        'pages': [{'graphic': {'sprite': 'GUTTER', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': barricade1_ruby}]}],
    })
    E.append(_make_npc('Collateral the Muk', (62, 40), 'Followers/MUK', 'down', [
        "Collateral (Muk): Grrl-blorp...",
    ], step_anime=True))

    # (b) Sheeted Purge Memorial Wall (Sober Ch17 environmental beat on Central Tier 2 wall — NO jokes!)
    _place_prop(r, 'pf_barricade', 37, 41, solid=True)
    E.append(_make_npc('Grieving Tier Resident', (39, 41), 'NPC 14', 'up', [
        "Resident: Forty-one since midnight. Nyx carried half of them down herself before sunrise. Nobody from the Accord came.",
    ]))
    E.append(_make_npc('Barricade Fighter', (66, 39), 'NPC 20', 'left', [
        "Barricade Fighter: The second Directorate line is locked shield-to-shield up Barons' Stair right through that gatehouse!",
        "Barricade Fighter: And Mum from the green door? Right behind us with an iron skillet. Wouldn't trade her for ten Barons.",
    ]))
    E.append(_make_npc('Moon Market Barker', (44, 38), 'NPC 28', 'down', [
        "Barker: Moon Market's right through the lantern arcade — half the stalls are handing out bandages today, and Nyx is at the stall with no goods.",
    ]))
    E.append(_make_npc('Sump Dockhand', (45, 61), 'trainer_SAILOR', 'left', [
        "Dockhand: Sump Docks lie straight through this warehouse gate. Edda's Gale Post barge is moored at the south pier — word is Sahar Ostrand's suiting up to dive into drowned Aurelia!",
    ]))
    E.append(_make_npc('Cathedral Lantern-Keeper', (58, 20), 'trainer_LANTERN_ACOLYTE', 'down', [
        "Lantern-Keeper: The Drowned Cathedral of Aurel stands half-submerged even now. Three hundred years ago, the water reached all the way to those golden mosaic arches.",
    ]))
    E.append(_make_npc('Hall Informant', (26, 20), 'trainer_LADY', 'down', [
        "Informant: Nyx's Hall of Whispers is Nadir's true court — no crowns, only ledgers and witnesses. When Nadir speaks at the Festival, the delegation departs from those doors.",
    ]))

    # (c) Guarded Overworld Gate Transfers (830 Midstair NW, 820 Hanging Stair NE, 852 The Throat SW!)
    for gx in (10, 11, 12, 13):
        E.append({
            'type': 'event', 'name': f'Gate to Midstair (830) {gx}', 'at': [gx, 0],
            'pages': [{'trigger': 'touch', 'through': True, 'commands': _guarded_transfer(
                830, 20, 34, 'up',
                "MIDSTAIR CLIFF-LIFT (830) — The supply lift cages hang stalled halfway up Zenith's cliff face under Directorate curfew.",
            )}],
        })
    for gx in (73, 74, 75, 76):
        E.append({
            'type': 'event', 'name': f'Gate to Hanging Stair (820) {gx}', 'at': [gx, 0],
            'pages': [{'trigger': 'touch', 'through': True, 'commands': _guarded_transfer(
                820, 36, 148, 'up',
                "THE HANGING STAIR (820) — Bolted iron catwalks and chain-ladders climb into the mist toward the Drowned Road.",
            )}],
        })
    for gx in (10, 11, 12, 13):
        E.append({
            'type': 'event', 'name': f'Gate to The Throat (852) {gx}', 'at': [gx, 67],
            'pages': [{'trigger': 'touch', 'through': True, 'commands': _guarded_transfer(
                852, 32, 2, 'down',
                "THE THROAT (852) — The dark subterranean river mouth swallowing the Sump toward Act V's Blind Road.",
            )}],
        })

    # (d) Signposts (solid bases verified — zero overlap with braziers!)
    _place_signpost(r, E, sign_bases, 'Underveil City Sign', 35, 36,
                    "UNDERVEIL — THE LANTERN TIERS (Nadir Undercity).\nNorth: Gym 16 Citadel, Hall of Whispers & Drowned Cathedral · Center: Moon Market & Bell Tower · East: Barons' Stair · South: Sump Docks.")
    _place_signpost(r, E, sign_bases, 'Gym 16 Sign', 50, 18,
                    "UNDERVEIL GYM 16 — THE HALL OF WHISPERS.\nWarden Nyx Calloway · Dark Type · :NEW_MOON Double Battle.")
    _place_signpost(r, E, sign_bases, 'Sump Overlook Sign', 64, 58,
                    "AURELIA CHASM OVERLOOK — Far below the broken retaining piers, gilded drowned spires glint faintly through the black water.")

    # (e) Visible Items & Hidden Item (L2 == 0!)
    E.append(_visible_item((8, 17), 'DUSKSTONE', 'Item 420 DuskStone'))
    E.append(_visible_item((74, 42), 'BLACKSLUDGE', 'Item 420 BlackSludge'))
    E.append(_visible_item((55, 59), 'DUSKBALL', 'Item 420 DuskBall'))
    hidden_pts = [(22, 60)]
    E.append(_hidden_item((22, 60), 'MAGICALSEED', 'HiddenItem 420 MagicalSeed'))

    # ---- 6. Subterranean Lighting, Lanterns, Chasm Abyss & Blazing Braziers ----
    for bx, by in ((40, 19), (48, 19), (18, 18), (24, 18), (60, 19), (68, 19), (38, 36), (46, 36), (57, 36), (39, 60), (47, 60), (62, 54)):
        _place_brazier_out(r, bx, by, braziers)
    for lx, ly in ((12, 33), (21, 33), (34, 40), (48, 40), (60, 35), (71, 35), (16, 59), (53, 55)):
        _place_prop(r, 'pf_lantern', lx, ly, solid=True)
    # South Chasm Overlook Railings
    _place_rail_row(r, 34, 41, 46, style='qy')
    _place_rail_row(r, 45, 54, 46, style='qy')
    _place_rail_row(r, 64, 71, 63, style='lm')

    # ---- 7. Paint Multi-Tier Subterranean Ground, Sump Canal, Waterfall & SE Aurelia Abyss ----
    m.paint()
    # Value-separated subterranean elevation palettes (cool moonlit stone -> wet dark setts -> deep sump slate!)
    _paint_tier_ground(r, 4, [P1('L_f%d' % i) for i in range(4)], seed=4)
    _paint_tier_ground(r, 3, [P1('lm_pave%d' % i) for i in range(8)], seed=3)
    _paint_tier_ground(r, 2, [P1('lm_low%d' % i) for i in range(4)], seed=2)
    _paint_tier_ground(r, 1, [P1('T_f%d' % i) for i in range(4)], seed=1)

    # Dark basalt avenues & tarnished gold Aurelian inlays on Tier 3 Citadel & Cathedral forecourts
    _paint_tile_rect(r, 7, 34, 76, 36, [P1('lm_road0'), P1('lm_road1')], seed=20)
    _paint_tile_rect(r, 37, 18, 49, 21, [P1('lm_plaza0'), P1('lm_plaza1')], seed=30)
    _place_inlay_rect(r, 37, 18, 49, 21)
    _place_inlay_rect(r, 16, 17, 25, 20)
    _place_inlay_rect(r, 57, 18, 70, 20)

    # Sump Canal + Deep Basin + 5-Row Waterfall + Walkable Wooden Bridge (y=55..57)
    _paint_water_mask(r, canal_mask, 'Still water', 'w')
    _paint_water_mask(r, deep_mask, 'Sea deep', 'W')
    _frame_water_coping(r, canal_mask)
    _place_wooden_bridge_h(r, 29, 36, 55, 57)
    # 5-row Sump Outflow Waterfall pouring from Tier 2 (y=46..50, x=30..33)
    wf = STAMPS['fw_fall']['layers']
    for dy in range(5):
        for dx in range(4):
            for sz in (0, 1, 2):
                t = int(wf[sz][dy][dx])
                if t and m.inb(30 + dx, 46 + dy):
                    m.L[sz, 46 + dy, 30 + dx] = t

    # SE Abyssal Aurelia Chasm (x=72..83, y=47..63) — peering down into dark undercity depths!
    abyss_mask = np.zeros((H, W), dtype=bool)
    abyss_mask[47:63, 72:84] = True
    for y in range(47, 63):
        for x in range(72, 84):
            m.L[0, y, x] = P1('lm_deep%d' % ((x * 5 + y * 3) % 6)) if x > 73 else P1('lm_nadir%d' % ((x + y) % 3))
            m.L[1, y, x] = 0
            m.L[2, y, x] = 0

    for z, x, y, t in m.over:
        if m.inb(x, y):
            m.L[z, y, x] = t
    m.paint_stairs()

    # Honest subterranean street dressing (ZERO outdoor depthkit shadow strips!)
    braz_pts = [(bx, by) for bx, by in braziers] + [(bx, by + 1) for bx, by in braziers]
    ev_pts = [tuple(e['at']) for e in E]
    must_clear = [(17, 34), (14, 44), (44, 17), (44, 19), (21, 17), (64, 17), (42, 36), (52, 36), (68, 36), (43, 60), (11, 1), (74, 1), (11, 66)]
    _dress_underveil_rubric(r, seed=420, hidden_pts=hidden_pts, exclude_pts=ev_pts + braz_pts + must_clear)
    _dress_water_glints(r, seed=420)

    # Re-stamp brazier flames & bases intact
    br_l = STAMPS['fw_brazier']['layers']
    for bx, by in braziers:
        m.L[2, by, bx] = int(br_l[2][0][0])
        m.L[1, by + 1, bx] = int(br_l[1][1][0])
    for hx, hy in hidden_pts:
        m.L[2, hy, hx] = 0

    Lr = RC.resolve(m.L, TID_OUT).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    _strip_gravel_and_water_fringes(Lr, m, _ts60_stone_map())

    # Seal dummy doors, inaccessible outer rim (ht==4) & SE abyss bay so cut_pct == 0%!
    ts60 = R.tilesets()[TID_OUT]
    blk = PG.blocker(ts60)
    import build as B_mod
    for dx, dy in seal_doors:
        Lr[2, dy, dx] = blk
    for y in range(H):
        for x in range(W):
            if (m.ht[y, x] == 4 or abyss_mask[y, x]) and B_mod.cell_passable(Lr, ts60, x, y):
                Lr[2, y, x] = blk

    PG.guard(Lr, TID_OUT, ev_pts, 'Map 420 Underveil')
    _assert_braziers_intact(Lr, TID_OUT, braziers, 'Map 420 Underveil')
    _verify_map_strict(
        Lr, TID_OUT, E, start=(17, 34), label='Map 420 Underveil - Lantern Tiers (84x68)',
        check_rubric=True, outdoor=True, must_be_clear=must_clear, signpost_bases=sign_bases,
    )

    spec = {
        'id': 420,
        'name': 'Underveil - Lantern Tiers',
        'bgm': 'Cedolan City',
        'field': 'NEW_MOON',
        'map_audio': {'bgm': 'Town - Nadir', 'bgs': 'Drip - Nadir', 'bgs_volume': 35, 'rain': False},
        'tone': [-28, -24, 10, 14],
        'metadata': {
            'Outdoor': True,
            'ShowArea': True,
            'HealingSpot': UND_HEAL_SPOT,
            'MapPosition': UND_POS,
            'BattleBack': 'city',
        },
        'biome': 'city',
        'tileset': TID_OUT,
        'rubric': True,
        'events': E,
    }
    _write_spec(420, Lr, spec, '420_underveil.yaml',
                '# GENERATED by mapgen/layouts/underveil_town.py (Act IV Batch 4D Grand v2): 420 Underveil - Lantern Tiers (84x68).\n')
    return Lr


# =================================================================================================
# 2. MAP 421 — UNDERVEIL POKÉMON CENTER (25x18 Capital PC via pckit.py, ZERO fake stairs/waffles!)
# =================================================================================================
def build_421():
    screen_ruby = (
        f'if $game_switches[{S_CH17_NADIR_INDEP}]\n'
        '  pbMessage(_INTL("UNDERVEIL LANTERN RELAY: ◆ NADIR IS INDEPENDENT ◆ Barons\' Accord ratified on the Moon Market steps. Zenith Directorate radio jammed."))\n'
        f'elsif $game_switches[{S_CH17_SHARD_NAMED}]\n'
        '  pbMessage(_INTL("UNDERVEIL LANTERN RELAY: Sump water levels holding low; drowned Aurelian spires sighted from the docks."))\n'
        'else\n'
        '  pbMessage(_INTL("UNDERVEIL LANTERN RELAY: Curfew advisory — Directorate lines reported at Barons\' Stair. Medical triage open inside all Nadir Centers."))\n'
        'end'
    )
    circular_ruby = (
        'pbMessage(_INTL("WARDENS\' CIRCULAR — Underveil Whisper Wire:"))\n'
        'pbMessage(_INTL("Nyx: \\"Gym 16 runs under the New Moon, darling. Bring two partners you trust — nothing on my stage is what it looks like.\\""))\n'
        'pbMessage(_INTL("Ysolde: \\"Forty-one lanterns sent down from the Hospice. Keep them burning.\\""))'
    )
    rest_ruby = (
        'if pbConfirmMessage(_INTL("A warm apothecary-velvet sanctuary bench beside the herbal kettle stove. Rest your team here?"))\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("The scent of wormwood tea and lantern oil eases every bruise. Your Pokémon are completely restored!"))\n'
        'end'
    )
    npc_specs = [
        ('Triage Medic', 'NPC 14', 'left', [
            "Triage Medic: Challenging Warden Nyx in the Hall of Whispers? Remember — Gym 16 is a DOUBLE battle on the NEW MOON FIELD!",
            "Triage Medic: Dark and Ghost moves hit 1.5x harder, Fairy attacks are cut in half, and Magical Seeds grant +1 Accuracy AND Focus Energy right on entry!",
        ]),
        ('Lantern Runner', 'NPC 28', 'up', [
            "Lantern Runner: Half of Underveil is built straight onto the upper spires of drowned Aurelia. When the Fault drained the Sump last night, the old gold showed through the mud.",
        ]),
        ('Whisper Courier', 'NPC 20', 'right', [
            "Courier: Inside Gym 16's Vault, every secret dossier you lift shifts the iron walls! If a door locks behind you, just put the dossier back in its drawer — Nyx loves watching people figure that out.",
        ]),
    ]

    L, spec = PCK.build_grand_pc(
        421,
        'Underveil Pokémon Center',
        theme='underveil',
        size='capital',
        layout='volcanic_forge',
        exit_to='C420_PC',
        parent=420,
        healing_spot=UND_HEAL_SPOT,
        map_position=UND_POS,
        has_mart=False,
        npc_specs=npc_specs,
        rest_ruby=rest_ruby,
        screen_ruby=screen_ruby,
        board_ruby=circular_ruby,
        tone=[-12, -10, 6, 4],
        bgm='Poke Center',
        verify=True,
    )

    clean_spec = {k: v for k, v in spec.items() if not k.startswith('_')}
    os.makedirs(RAW_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, '421.npy'), L.astype(np.int16))
    with open(os.path.join(SPEC_DIR, '421_underveil_pc.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/underveil_town.py (Bespoke Gothic Lantern Capital PC via pckit.py): 421 Underveil PC (25x18).\n')
        f.write(yaml.safe_dump(clean_spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print(f'Wrote specs/421_underveil_pc.yaml (25x18 volcanic_forge:underveil PC, shadows={spec["_shadows"]}) and data/raw/421.npy')
    return L


# =================================================================================================
# 3. MAP 422 — UNDERVEIL MART (22x16 TS 34 Grand Nocturnal Supply Hall, Badge-16 Dark/Nocturnal Stock!)
# =================================================================================================
def build_422():
    W, H = 22, 16
    L = np.zeros((3, H, W), dtype=np.int32)
    ts34 = R.tilesets()[TID_INT]
    cfg = PCK.THEMES['underveil']

    floor = np.zeros((H, W), dtype=bool)
    floor[3:14, 1:W - 1] = True
    floor[14, 9:14] = True
    floor[15, 10:13] = True

    PCK._seam_vaulted_walls(L, floor, cfg)

    # Dark charcoal nocturnal stone wings + alpine slate showroom + crimson/indigo rugs
    PCK._put_9slice(L, PCK.DARK_CHARCOAL_STONE, 1, 3, 7, 13, z=0, mask=floor)
    PCK._put_9slice(L, PCK.ALPINE_SLATE, 8, 3, W - 2, 13, z=0, mask=floor)
    PCK._put_9slice(L, PCK.DARK_CHARCOAL_STONE, 9, 14, 13, 14, z=0, mask=floor)
    PCK._put_9slice(L, PCK.DARK_CHARCOAL_STONE, 10, 15, 12, 15, z=0, mask=floor)
    PCK._put_rug(L, PCK.SHER_RUG, 10, 11, 12, 15, z=1, mask=floor)
    PCK._put_rug(L, PCK.BROWN_WOVEN_RUG, 9, 6, 14, 9, z=1, mask=floor)

    # Gothic Lancet Back Wall Framing (y=1..2)
    PCK._put_grid_force(L, cfg['window'], 2, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, cfg['wall_art'], 5, 1, z_rows=(1, 1))
    L[1, 1, 10] = cfg['wall_clock']
    PCK._put_grid_force(L, PCK.GEO_MAP, 12, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.WALL_MONITOR_TV, 15, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, cfg['window'], 19, 1, z_rows=(1, 1))

    # Spotless Verified 9-Tile 0x8f Navy L-Counter wrapping Mart Clerk at (4, 5)!
    ctr = PCK.COUNTERS['navy']
    for cy in (3, 4, 5):
        L[1, cy, 6] = ctr['side_r']
        assert (ts34['passages'][int(L[1, cy, 6])] & 0x8f) == 0x8f
    front_t = [ctr['mid'], ctr['mid'], ctr['mid'], ctr['center'], ctr['mid'], ctr['se']]
    for dx, t in enumerate(front_t):
        L[1, 6, 1 + dx] = t
        assert (ts34['passages'][int(t)] & 0x8f) == 0x8f

    # Stocked Nocturnal Supply Shelves, Apothecary Vials, Crates & Brass Lantern Lamps
    PCK._put_grid_force(L, PCK.MART_SHELF_A, 11, 3, z_rows=(2, 1, 1))
    PCK._put_grid_force(L, PCK.MART_SHELF_B, 14, 3, z_rows=(2, 1, 1))
    PCK._put_grid_force(L, PCK.MART_SHELF_A, 17, 3, z_rows=(2, 1, 1))
    PCK._put_grid_force(L, PCK.MART_SHELF_B, 16, 7, z_rows=(2, 1, 1))
    PCK._put_grid_force(L, PCK.MART_SHELF_A, 19, 7, z_rows=(2, 1, 1))
    PCK._put_tf(L, 'shelf_bottles', 1, 3)
    PCK._put_tf(L, 'shelf_goods', 1, 9)
    PCK._put_tf(L, 'crate_i', 2, 11)
    PCK._put_tf(L, 'crate_i', 4, 11)
    PCK._put_grid_force(L, PCK.VENDING_MACHINE, 20, 11, z_rows=(2, 1))
    PCK._put_grid_force(L, PCK.COFFEE_TABLE, 15, 11, z_rows=(1, 1))
    L[2, 11, 15] = 3428
    L[2, 11, 16] = 4528
    PCK._put_pair_prop(L, cfg['lamp'], 8, 4)
    PCK._put_pair_prop(L, cfg['lamp'], 20, 4)
    PCK._put_pair_prop(L, PCK.PLANTS['fern'], 8, 12)
    PCK._put_pair_prop(L, PCK.PLANTS['fern'], 14, 12)
    L[1, 14, 9] = cfg['foyer_stool']
    L[1, 14, 13] = cfg['foyer_stool']

    # Automatic TS 34 Interior Cast Shadows
    shadow_casters = (
        [('top', x, 7) for x in range(2, 7)]
        + [('left', 7, y) for y in range(3, 7)]
        + [('top', x, 6) for x in (11, 12, 14, 15, 17, 18)]
        + [('top', x, 10) for x in (16, 17, 19, 20)]
        + [('left', 13, y) for y in (4, 5)]
        + [('left', 16, y) for y in (4, 5)]
        + [('left', 18, y) for y in (8, 9)]
    )
    n_shad = PCK.apply_interior_shadows(
        L, floor, ts34, shadow_casters=shadow_casters,
        avoid_pts={(11, 14), (10, 15), (11, 15), (12, 15)},
    )

    # Canonical Badge-16 Nocturnal / Dark / Dive Supply Stock (100% verified PBS IDs!)
    mart_items = [
        'DUSKBALL', 'ULTRABALL', 'DIVEBALL', 'NETBALL', 'QUICKBALL', 'TIMERBALL', 'REPEATBALL',
        'HYPERPOTION', 'MAXPOTION', 'FULLRESTORE', 'FULLHEAL', 'REVIVE', 'MAXREPEL', 'ESCAPEROPE',
        'BLACKGLASSES', 'RAZORCLAW', 'BLACKSLUDGE', 'DARKGEM', 'DUSKSTONE',
        'MAGICALSEED', 'ELEMENTALSEED', 'SYNTHETICSEED', 'TELLURICSEED',
    ]
    items_rb = ', '.join(':' + it for it in mart_items)
    clerk_ruby = (
        'pbMessage(_INTL("Underveil Quartermaster: Welcome to the Lantern Mart! Badge-16 nocturnal supply — Dusk Balls, Black Glasses, Magical Seeds, Full Restores, and Dive Balls for the Sump!"))\n'
        f'pbPokemonMart([{items_rb}])'
    )

    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [10, 15], 'link': 'C420_MART', 'arrive': [11, 14, 'up']},
        {'type': 'exit', 'name': 'Exit Center', 'at': [11, 15], 'link': 'C420_MART', 'arrive': [11, 14, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [12, 15], 'link': 'C420_MART', 'arrive': [11, 14, 'up']},
        {
            'type': 'event',
            'name': 'Mart Clerk',
            'at': [4, 5],
            'pages': [{
                'graphic': {'sprite': 'NPC 19', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [{'script': clerk_ruby}],
            }],
        },
        _make_npc('Nocturnal Broker', (11, 8), 'trainer_BURGLAR', 'right', [
            "Broker: Underveil's in permanent night beneath the Dread Plate — Dusk Balls catch at full night bonus down here AND inside drowned Aurelia!",
            "Broker: Stock up on Black Glasses and Magical Seeds before stepping into Warden Nyx's New Moon court.",
        ]),
        _make_npc('Sump Salvager', (18, 12), 'trainer_SAILOR', 'left', [
            "Salvager: Dive Balls and Full Restores — Edda won't let anyone board the Aurelia dive barge without a full pack!",
        ]),
        _sign(
            'Nocturnal Field Guide', (14, 5),
            "UNDERVEIL FIELD LEDGER: Magical Seeds grant +1 Accuracy & Focus Energy on :NEW_MOON! Elemental Seeds grant +1 Speed & Sp.Def on :UNDERWATER!",
        ),
    ]

    blk34 = PG.blocker(ts34)
    for vy_i in range(H):
        for vx_i in range(W):
            if not floor[vy_i, vx_i] and int(L[0, vy_i, vx_i]) == VOID34 and int(L[1, vy_i, vx_i]) == 0 and int(L[2, vy_i, vx_i]) == 0:
                L[2, vy_i, vx_i] = blk34

    ev_pts = [tuple(e['at']) for e in events] + [(11, 14), (4, 7), (7, 5)]
    PG.guard(L, TID_INT, ev_pts, 'Map 422 Underveil Mart')
    _verify_map_strict(
        L, TID_INT, events, start=(11, 14), label=f'Map 422 Underveil Mart (22x16, shadows={n_shad})',
        exit_row=15, must_be_clear=[(11, 14)], max_cut_pct=7.0,
    )

    _write_spec(422, L, {
        'id': 422,
        'name': 'Underveil Mart',
        'parent': 420,
        'bgm': 'Poke Mart',
        'map_audio': {'bgs': ''},
        'tone': [-12, -10, 6, 4],
        'metadata': {'MapPosition': UND_POS},
        'biome': 'interior',
        'tileset': TID_INT,
        'events': events,
    }, '422_underveil_mart.yaml', '# GENERATED by mapgen/layouts/underveil_town.py (Act IV Batch 4D): 422 Underveil Mart (22x16).\n')
    return L


# =================================================================================================
# 4. MAP 423 — UNDERVEIL - MOON MARKET (48x38, TS 60, :NEW_MOON — Lantern Bazaar, Nyx, Independence!)
# =================================================================================================
def build_423():
    W, H = 48, 38
    r, m = _new_underveil_city(423, W, H, kit_rows=4)

    # 2-Tier Drowned Bazaar Plaza: Upper Moon Market Steps (ht=2, y=3..16) -> 4-row stone steps -> Main Lantern Bazaar & Sump Canal (ht=1, y=17..35)
    m.ht[:, :] = 4
    m.ht[3:16, 5:43] = 2      # Upper Moon Market Steps, Nyx's Empty Stall, Ysolde's Lantern Line & Burned Stall
    m.ht[16:35, 5:43] = 1     # Lower Lantern Bazaar Plaza, Ottoline's Kennel Row, Mother Gutter's Ledger & Sump Canal
    m.ht[34:38, 22:26] = 1    # South Arcade Exit back to 420 Lantern Tiers (C420_MARKET)

    # Grand 6-wide central Moon Market Steps (x=21..26, y=15..18) + West & East side stairs
    m.stairs(21, 15, w=6, n=4, c='u')
    m.stairs(8, 15, w=3, n=4, c='u')
    m.stairs(37, 15, w=3, n=4, c='u')
    m.plan_cliffs(rows=4)

    # Flooded Lantern Canals flush against the SW & SE cavern walls (0 stranded strips!)
    canal = np.zeros((H, W), dtype=bool)
    canal[27:35, 31:43] = True
    canal[27:35, 5:15] = True

    E = []
    braziers = []
    sign_bases = []

    # South 4-Wide Exit (22..25, 37) <-> C420_MARKET (420 Underveil!)
    for sx in (22, 23, 24, 25):
        E.append({'type': 'exit', 'name': f'Exit Moon Market {sx}', 'at': [sx, 37], 'link': 'C420_MARKET', 'arrive': [23, 35, 'up']})

    # --- UPPER MOON MARKET TERRACE (ht=2) ---
    # (1) NYX'S STALL WITH NO GOODS (center-west upper terrace: pf_stall0 at (14, 7), Nyx at (15, 9)!)
    _place_prop(r, 'pf_stall0', 14, 7, solid=True)
    nyx_stall_ruby = (
        f'step = $game_variables[{V_CH17_STEP}].to_i\n'
        'if step <= 1\n'
        '  pbMessage(_INTL("\\\\pf[NYX,neutral]Nyx: Sweetheart. You came down. Everyone else went up."))\n'
        '  pbMessage(_INTL("\\\\pf[NYX,neutral]Nyx: I\'ve been carrying bodies since midnight. Forty-one. I\'ve been counting, the way that ice-woman counts. It doesn\'t help."))\n'
        '  pbMessage(_INTL("\\\\pf[NYX,angry]Nyx: Underveil isn\'t on the Accord\'s maps, sweetheart. That\'s the point of Underveil. Apparently it\'s also why nobody comes when they loose their collared Magnezone on us."))\n'
        '  pbMessage(_INTL("\\\\pf[NYX,neutral]Nyx: This afternoon we\'re doing something stupid on the Moon Market steps. Come stand at the top of the steps and watch."))\n'
        f'  $game_variables[{V_CH17_STEP}] = 2\n'
        '  $game_map.need_refresh = true\n'
        'elsif step == 2\n'
        '  pbMessage(_INTL("\\\\pf[NYX,neutral]Nyx: Step onto the Moon Market steps in the center, sweetheart. Every Sump Baron in Nadir is waiting."))\n'
        'elsif step == 3\n'
        '  cmd = pbMessage(_INTL("\\\\pf[NYX,smug]Nyx: The Undercity is independent, and my Gym doors up on the Lantern Tiers are wide open. What are you buying?"), [\n'
        '    _INTL("Comedy: Ask about \\"The Price\\""),\n'
        '    _INTL("Hangout: Secrets for Sale"),\n'
        '    _INTL("Off to Gym 16")\n'
        '  ], 3)\n'
        '  if cmd == 0\n'
        '    pbMessage(_INTL("\\\\pf[NYX,smug]Nyx: Three hundred gold for a rumour, five hundred for a truth, and ten thousand for me to forget you asked."))\n'
        '    pbMessage(_INTL("\\\\pf[NYX,neutral]Nyx: Though since you held Mother Gutter\'s stair with a Muk, I\'ll quote you wholesale: one Badge battle, double rules, no refunds."))\n'
        '  elsif cmd == 1\n'
        f'    idx = $game_variables[{V_NYX_SECRETS}].to_i\n'
        '    rumors = [\n'
        '      "Nyx: Secret #1 — Meridian\'s Directorate pays its lift-guards late whenever Voss diverts bronze to Aurelia.",\n'
        '      "Nyx: Secret #2 — Six-Fingers Ottoline has been hiding Houndoom pups behind the kennel stalls since the Purge started.",\n'
        '      "Nyx: Secret #3 — Three hundred years ago, my family sealed an iron door in the drowned palace with no lock — only our silence."\n'
        '    ]\n'
        '    pbMessage(_INTL("{1}", rumors[idx % rumors.length]))\n'
        f'    $game_variables[{V_NYX_SECRETS}] = idx + 1\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[NYX,smug]Nyx: See you on the New Moon stage, sweetheart."))\n'
        '  end\n'
        'elsif step == 4\n'
        '  pbMessage(_INTL("\\\\pf[NYX,neutral]Nyx: Business. I have something you want — Meridian\'s install plans for the new Festival arena. Every cable, every lock, every room under the stands."))\n'
        '  pbMessage(_INTL("\\\\pf[NYX,smug]Nyx: The price is a secret. Yours. The real one — the one you don\'t know yet, sweetheart, but you will by tonight. I want to know it first."))\n'
        '  c = pbMessage(_INTL("Accept Nyx\'s bargain for the Arena Schematics?"), [_INTL("Trade your secret"), _INTL("Refuse")], 2)\n'
        '  if c == 0\n'
        '    pf_choose(:ch17_nyx, :trade) if defined?(pf_choose)\n'
        '    pbMessage(_INTL("\\\\pf[NYX,happy]Nyx: Lovely. I\'ll collect when you have it. You\'ll know when."))\n'
        '    pfm_item(:ARENA_SCHEMATICS, 1, "Arena Schematics") if defined?(pfm_item)\n'
        '    pbMessage(_INTL("Received the ARENA SCHEMATICS (oilcloth roll)!"))\n'
        '    pbMessage(_INTL("\\\\pf[NYX,neutral]Nyx: Don\'t look so worried. I only sell secrets to people who deserve them. ...I\'ve never once NOT sold one."))\n'
        '  else\n'
        '    pf_choose(:ch17_nyx, :refuse) if defined?(pf_choose)\n'
        '    pbMessage(_INTL("\\\\pf[NYX,deadpan]Nyx: Then I\'ll help anyway, badly, at the worst possible moment, and it\'ll cost me something. That\'s how it goes with people I like."))\n'
        '  end\n'
        '  nyx_ev = $game_map.events[@event_id] rescue nil\n'
        '  pbMoveRoute(nyx_ev, [PBMoveRoute::TURN_UP]) rescue nil if nyx_ev\n'
        '  pbWait(0.35)\n'
        '  pbMessage(_INTL("\\\\pf[NYX,sad]Nyx: Two years ago I sold Voss the way into the Sun Court. It\'s my family\'s door. Three hundred years of not telling... I\'m the one who opened it."))\n'
        '  pbMoveRoute(nyx_ev, [PBMoveRoute::TURN_TOWARD_PLAYER]) rescue nil if nyx_ev\n'
        f'  $game_variables[{V_CH17_STEP}] = 5\n'
        '  $game_map.need_refresh = true\n'
        '  pbMessage(_INTL("\\\\pf[NYX,neutral]Nyx: Go down to the Sump Docks. Sahar Ostrand is fitting her brass dive suit on Edda\'s barge right now."))\n'
        'else\n'
        f'  if $game_switches[{S_CH17_SHARD_NAMED}]\n'
        '    pbMessage(_INTL("\\\\pf[NYX,sad]Nyx: The Legend Plate\'s missing splinter... I\'ll keep that secret for you, darling. For once, not for sale."))\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[NYX,neutral]Nyx: Edda\'s dive barge is waiting down at the Sump Docks. Don\'t touch anything gold down in Aurelia."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Nyx (Stall With No Goods)',
        'at': [15, 9],
        'pages': [{'graphic': {'sprite': 'NYX', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': nyx_stall_ruby}]}],
    })

    # (2) MOON MARKET STEPS — NADIR INDEPENDENCE PROCLAMATION (touch strip across top of central steps: x=22..25, y=14!)
    indep_ruby = (
        f'if $game_variables[{V_CH17_STEP}].to_i == 2 && !$game_switches[{S_CH17_NADIR_INDEP}]\n'
        '  $game_screen.start_flash(Color.new(255, 224, 150, 95), 18) rescue nil\n'
        '  pbMessage(_INTL("\\\\pf[NYX,neutral]Nyx: Zenith says we\'re lawless. Fine. Then we\'ll have our own law."))\n'
        '  pbMessage(_INTL("\\\\pf[NYX,neutral]Nyx: From this hour, Nadir is no part of Zenith. Not its Sump, not its slag, not its lifts, not its Directorate."))\n'
        '  pbMessage(_INTL("\\\\pf[NYX,neutral]Nyx: We are the Undercity, and the Undercity is independent."))\n'
        '  pbMessage(_INTL("\\\\pf[NYX,smug]Nyx: It means nothing. No crown will recognise it. The Accord won\'t read it. We know."))\n'
        '  pbMessage(_INTL("\\\\pf[NYX,angry]Nyx: Say it anyway."))\n'
        '  pbSEPlay("Anim/Roar", 88, 90) rescue nil\n'
        '  $game_screen.start_shake(5, 5, 22) rescue nil\n'
        '  $game_screen.start_flash(Color.new(255, 215, 130, 125), 22) rescue nil\n'
        '  pbWait(0.75)\n'
        f'  $game_switches[{S_CH17_NADIR_INDEP}] = true\n'
        f'  $game_variables[{V_NADIR_STATE}] = 3\n'
        f'  $game_variables[{V_CH17_STEP}] = 3\n'
        '  $game_map.need_refresh = true\n'
        '  pbMessage(_INTL("Nadir has proclaimed independence! Warden Nyx awaits your Gym 16 challenge up at the Hall of Whispers Citadel."))\n'
        'end'
    )
    for ix in (22, 23, 24, 25):
        E.append({
            'type': 'event',
            'name': f'Independence Steps Trigger {ix}',
            'at': [ix, 14],
            'pages': [
                {'trigger': 'touch', 'through': True, 'commands': [{'script': indep_ruby}]},
                {'cond': {'switch': S_CH17_NADIR_INDEP}, 'trigger': 'action', 'through': True, 'commands': []},
            ],
        })

    # (3) YSOLDE'S 41 LANTERNS (top of Moon Market steps at (24, 10) — active V138 >= 10, advances 10 -> 11 + Hangout!)
    ysolde_ruby = (
        f'step = $game_variables[{V_CH17_STEP}].to_i\n'
        'if step == 10\n'
        '  $game_screen.start_flash(Color.new(255, 210, 130, 110), 20) rescue nil\n'
        '  pbSEPlay("Anim/HealBell", 55, 88) rescue nil\n'
        '  pbWait(0.4)\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,neutral]Ysolde: One for each. Forty-one. The Hospice sent them down. We\'re good at this in Gravenmoor. It\'s the only thing we\'re good at."))\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,sad]Ysolde: Is he eating? Kestrel. You\'d know better than I would."))\n'
        '  pbWait(0.65)\n'
        f'  $game_variables[{V_CH17_STEP}] = 11\n'
        '  $game_map.need_refresh = true\n'
        '  pbMessage(_INTL("Down at the Sump Docks, someone from Crownhaven has arrived on the night lift waiting to speak with you."))\n'
        'elsif step >= 11\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,neutral]Ysolde: Forty-one lanterns on Nadir\'s steps, and not one guttered in the draft. Stay warm before you head back to the docks."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,neutral]Ysolde: Gravenmoor sent lanterns down the Hanging Stair for Nadir\'s dead. When you surface from Aurelia, we\'ll light all forty-one together."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Ysolde (41 Lanterns)',
        'at': [24, 10],
        'pages': [{'graphic': {'sprite': 'YSOLDE', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': ysolde_ruby}]}],
    })

    # (4) BURNED STALL GIFT: MORPEKO "MARKET DAY" (Lv 45, Hunger Switch!) at (34, 9) & (35, 9)
    _place_prop(r, 'pf_stall3', 33, 7, solid=True)
    morpeko_ruby = (
        f'if $game_switches[{S_MORPEKO_GIFT}]\n'
        '  pbMessage(_INTL("Burned-Stall Vendor: Glad Market Day has someone steady looking after it. Keep plenty of seeds in its pouch!"))\n'
        'else\n'
        '  pbMessage(_INTL("Burned-Stall Vendor: My stall caught a flare during the Purge. This little Morpeko eats whenever it\'s scared — it\'s been eating since midnight."))\n'
        '  pbMessage(_INTL("Burned-Stall Vendor: Take it somewhere quieter, please. ...Is anywhere quieter?"))\n'
        '  if pbConfirmMessage(_INTL("Adopt Morpeko \\"Market Day\\" (Lv. 45, Hunger Switch)?"))\n'
        '    pkmn = Pokemon.new(:MORPEKO, 45)\n'
        '    pkmn.name = "Market Day"\n'
        '    if pbAddPokemon(pkmn)\n'
        f'      $game_switches[{S_MORPEKO_GIFT}] = true\n'
        '      $game_map.need_refresh = true\n'
        '      pbMessage(_INTL("Morpeko \\"Market Day\\" hopped eagerly into your party!"))\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Burned-Stall Vendor (Morpeko Gift)', 'at': [34, 9],
        'pages': [{'graphic': {'sprite': 'NPC 15', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': morpeko_ruby}]}],
    })
    E.append({
        'type': 'event', 'name': 'Morpeko Market Day', 'at': [35, 9],
        'pages': [
            {'graphic': {'sprite': 'Followers/MORPEKO', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed', 'step_anime': True,
             'commands': ["Market Day (Morpeko): Mor-peko! (It nervously nibbles a scorched berry seed and peers up at you.)"]},
            {'cond': {'switch': S_MORPEKO_GIFT}, 'trigger': 'action', 'through': True, 'commands': []},
        ],
    })

    # --- LOWER LANTERN BAZAAR PLAZA (ht=1) ---
    # (5) SIX-FINGERS OTTOLINE & 3 KENNEL CAGES (`NA_DOGS_OF_THE_MOON_MARKET` -> Houndoominite!)
    _place_prop(r, 'pf_stall1', 9, 20, solid=True)
    E.append({
        'type': 'event', 'name': 'Ottoline (Moon Market)', 'at': [10, 22],
        'pages': [{'graphic': {'sprite': 'NPC 17', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': (
                       'if defined?(pf_trial_talk)\n'
                       '  pf_trial_talk(:OTTOLINE_MOON_MARKET)\n'
                       'else\n'
                       '  pbMessage(_INTL("Six-Fingers Ottoline: The Barons\' kennel cages behind the west stalls hold thin Houndooms abandoned during the Purge. Free them and we\'ll settle accounts."))\n'
                       'end'
                   )}]}],
    })
    for idx, kx in enumerate((7, 9, 11), 1):
        E.append({
            'type': 'event', 'name': f'Kennel Cage {idx}', 'at': [kx, 25],
            'pages': [
                {
                    'graphic': {'sprite': 'Followers/HOUNDOOM', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed', 'step_anime': True,
                    'commands': [{'script': (
                        'if defined?(pf_trial_talk)\n'
                        '  pf_trial_talk(:KENNEL_CAGE)\n'
                        'else\n'
                        '  pbMessage(_INTL("A thin Houndoom blinks through the iron kennel bars, waiting for Six-Fingers Ottoline\'s signal."))\n'
                        'end'
                    )}],
                },
                {'cond': {'self': 'A'}, 'trigger': 'action', 'through': True, 'commands': []},
            ],
        })

    # (6) MOTHER GUTTER'S LEDGER (`NA_GUTTER_DEBTS` + Verified PBS Boss Fight [SUMP_BARON, Mother Gutter] Lv 71-73!)
    _place_prop(r, 'pf_stall2', 35, 20, solid=True)
    gutter_ledger_ruby = (
        f'st = $game_variables[{V_LEDGER_STATE}].to_i\n'
        'if st >= 3\n'
        '  pbMessage(_INTL("\\\\pf[GUTTER,happy]Mother Gutter: Good ledger work, topsider. Paid or forgiven — long as you did it on purpose, my Muk approves."))\n'
        'elsif st == 0\n'
        '  pbMessage(_INTL("\\\\pf[GUTTER,neutral]Mother Gutter: My ledger has three debtors right here in the Moon Market: the Bandage Peddler, the Lantern Smith, and the Sump Broker."))\n'
        '  pbMessage(_INTL("\\\\pf[GUTTER,neutral]Mother Gutter: Collect from \'em, pay \'em yourself, or forgive \'em — I don\'t care which, long as you do it on purpose. Then come square with me and Collateral!"))\n'
        f'  $game_variables[{V_LEDGER_STATE}] = 1\n'
        '  pf_quest_start(:NA_GUTTER_DEBTS) if defined?(pf_quest_start) && (defined?(pf_quest_available?) && pf_quest_available?(:NA_GUTTER_DEBTS))\n'
        'elsif ($game_variables[' + str(V_LEDGER_MASK) + '].to_i & 7) < 7\n'
        f'  cnt = (0..2).count {{ |i| ($game_variables[{V_LEDGER_MASK}].to_i & (1 << i)) != 0 }}\n'
        '  pbMessage(_INTL("\\\\pf[GUTTER,neutral]Mother Gutter: You\'ve settled {1}/3 market debtors on my list. Speak to the Bandage Peddler, Lantern Smith, and Sump Broker around the stalls!", cnt))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[GUTTER,angry]Mother Gutter: All three marks in my ledger crossed off! Now let\'s see if you\'ve got the spine to back your own ink — Collateral, front and center!"))\n'
        '  if pbConfirmMessage(_INTL("Battle Sump Baron Mother Gutter (Lv. 71-73, :CORROSIVE_MIRE) to close her ledger?"))\n'
        '    setBattleRule("field", :CORROSIVE_MIRE)\n'
        '    if TrainerBattle.start(:SUMP_BARON, "Mother Gutter")\n'
        f'      $game_variables[{V_LEDGER_STATE}] = 3\n'
        '      pf_quest_complete(:NA_GUTTER_DEBTS) if defined?(pf_quest_complete) && (defined?(pf_quest_active?) && pf_quest_active?(:NA_GUTTER_DEBTS))\n'
        '      $player.money += 8000 if $player\n'
        '      pbReceiveItem(:BLACKSLUDGE)\n'
        '      pbMessage(_INTL("\\\\pf[GUTTER,happy]Mother Gutter: Hah! Worth every copper. Eight thousand Pokédollars and a jar of Collateral\'s finest Black Sludge — Nadir remembers its friends!"))\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Mother Gutter (Ledger)', 'at': [36, 22],
        'pages': [{'graphic': {'sprite': 'GUTTER', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': gutter_ledger_ruby}]}],
    })
    E.append(_make_npc('Market Muk', (37, 22), 'Followers/MUK_1', 'down', [
        "Interest (Alolan Muk): Blrrp-shhh! (Rainbow crystalized oil shimmers along its back beside Mother Gutter's ledger crate.)",
    ], step_anime=True))

    # 3 Interactive Debtors around the Moon Market stalls for Mother Gutter's Ledger
    debtors = [
        (0, 'Bandage Peddler', (18, 23), 'NPC 14', 'down',
         "Bandage Peddler: Mother Gutter's ledger? I spent every coin on gauze after the Purge — my partner's coughing up soot."),
        (1, 'Lantern Smith', (29, 23), 'NPC 20', 'down',
         "Lantern Smith: Mandate fined my workshop twice last week. I've got the coin, if you really want to take it."),
        (2, 'Sump Broker', (26, 30), 'trainer_GAMBLER', 'left',
         "Sump Broker: Tell Mother Gutter I'm flat broke! (...Okay, fine, I was bluffing. Take the tab or let it slide!)"),
    ]
    for bit, dname, dpos, dspr, ddir, dintro in debtors:
        mval = 1 << bit
        drb = (
            f'if $game_variables[{V_LEDGER_STATE}].to_i < 1\n'
            f'  pbMessage(_INTL({dintro!r}))\n'
            f'elsif ($game_variables[{V_LEDGER_MASK}].to_i & {mval}) != 0\n'
            f'  pbMessage(_INTL("{dname}: My line in Mother Gutter\'s ledger is settled. Appreciate your straight dealing."))\n'
            'else\n'
            f'  pbMessage(_INTL({dintro!r}))\n'
            '  c = pbMessage(_INTL("How will you settle this entry in Mother Gutter\'s ledger?"), [_INTL("Collect the debt"), _INTL("Forgive the debt")], 2)\n'
            '  pbMessage(_INTL(c == 0 ? "You collect the stamped tally-chit and mark the ledger line PAID." : "You strike the line clean across the ledger: FORGIVEN."))\n'
            f'  $game_variables[{V_LEDGER_MASK}] = $game_variables[{V_LEDGER_MASK}].to_i | {mval}\n'
            '  pbSEPlay("Item get", 75, 100) rescue nil\n'
            'end'
        )
        E.append({
            'type': 'event', 'name': dname, 'at': list(dpos),
            'pages': [{'graphic': {'sprite': dspr, 'dir': ddir}, 'trigger': 'action', 'move': 'fixed',
                       'commands': [{'script': drb}]}],
        })

    # (7) GLASSFALL SLIVER #3 UNDER MARKET STALL (sold by Rumour Vendor at (17, 30) for one secret!)
    _place_prop(r, 'pf_stall4', 16, 28, solid=True)
    sliver_ruby = (
        f'if $game_switches[{S_MARKET_SLIVER}]\n'
        '  pbMessage(_INTL("Rumour Vendor: Pleasure trading secrets! That prism splinter hummed every time a lantern swung past my stall."))\n'
        'else\n'
        '  pbMessage(_INTL("Rumour Vendor: Found a singing glass sliver wedged under my stall beam after the Fault shook the Sump. Money\'s useless today — trade me a rumour from topside for it?"))\n'
        '  if pbConfirmMessage(_INTL("Share a rumour from Cogsworth & Lumen City in exchange for Nadir Glassfall Sliver (3/5)?"))\n'
        '    pbMessage(_INTL("Rumour Vendor: Strade Works building an eighteen-lock ring?! Worth ten slivers! Here — take it, and keep it dry!"))\n'
        '    pfm_item(:GLASSFALL_SLIVER, 1, "Glassfall Sliver") if defined?(pfm_item)\n'
        '    pbReceiveItem(:STARPIECE)\n'
        f'    $game_switches[{S_MARKET_SLIVER}] = true\n'
        '    pbMessage(_INTL("Recovered Nadir Glassfall Sliver (3/5) (plus a Star Piece) from beneath the Moon Market stall!"))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Rumour Vendor (Nadir Sliver 3/5)', 'at': [17, 30],
        'pages': [{'graphic': {'sprite': 'NPC 28', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': sliver_ruby}]}],
    })

    # (8) Post-game Sweetrot Echo hook (empty page 1, active only when S160 && S270!)
    E.append({
        'type': 'event', 'name': 'Sweetrot Echo (Postgame)', 'at': [29, 10],
        'pages': [
            {'trigger': 'action', 'through': True, 'commands': []},
            {
                'cond': {'switch': 160},
                'graphic': {'sprite': 'GUTTER', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                'commands': [{'script': 'pf_trial_talk(:PG_MOON_MARKET_ECHO) if defined?(pf_trial_talk)'}],
            },
        ],
    })

    # (8b) Riot Punk Zara (Optional Ch17 Moon Market Rematch — [PUNK_ZARA, "Zara", 1], badges >= 16, repeatable on :NEW_MOON!)
    zara_423_rb = (
        'if $player && $player.badge_count >= 16\n'
        '  if $game_self_switches[[423, @event_id, "A"]]\n'
        '    pbMessage(_INTL("\\\\pf[ZARA,happy]Zara: Look who wandered back into the Moon Market! Stencil and Voltage have been itching for an encore under the New Moon."))\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[ZARA,smug]Zara: Yo, null-kid! Heard you flipped Underveil\'s sixteenth badge right under Meridian\'s nose — and tagged the whole Moon Market with independence!"))\n'
        '    pbMessage(_INTL("\\\\pf[ZARA,happy]Zara: Been painting fresh murals over every Directorate checkpoint since dawn. Show me what sixteen badges look like on :NEW_MOON!"))\n'
        '  end\n'
        '  if pbConfirmMessage(_INTL("Battle Riot Punk Zara under the New Moon (repeatable)?"))\n'
        '    setBattleRule("canLose")\n'
        '    setBattleRule("field", :NEW_MOON) if defined?(FieldEffects)\n'
        '    if TrainerBattle.start(:PUNK_ZARA, "Zara", 1)\n'
        '      if !$game_self_switches[[423, @event_id, "A"]]\n'
        '        pbMessage(_INTL("\\\\pf[ZARA,happy]Zara: WHOA! Voltage nearly blew out half the market lanterns and you STILL didn\'t blink! Take this Expert Belt — Nadir\'s finest!"))\n'
        '        pbReceiveItem(:EXPERTBELT)\n'
        '        $game_self_switches[[423, @event_id, "A"]] = true\n'
        '      else\n'
        '        pbMessage(_INTL("\\\\pf[ZARA,happy]Zara: Still got that spark! Drop by the stalls anytime you want another loud set under the lanterns."))\n'
        '      end\n'
        '    else\n'
        '      $player.heal_party if $player\n'
        '      pbMessage(_INTL("\\\\pf[ZARA,smug]Zara: Too much voltage for one night? Catch your breath — I\'m painting this wall till morning!"))\n'
        '    end\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[ZARA,smug]Zara: Riot Punk Zara, back on home turf! Finish settling Nyx\'s Gym up on the Lantern Tiers first — then come throw down with me under the New Moon!"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Zara', 'at': [32, 22],
        'pages': [{'graphic': {'sprite': 'ZARA', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': zara_423_rb}]}],
    })

    # Visible items & Market Signpost
    E.append(_visible_item((7, 11), 'MAGICALSEED', 'Item 423 MagicalSeed'))
    E.append(_visible_item((40, 11), 'DARKGEM', 'Item 423 DarkGem'))
    _place_signpost(r, E, sign_bases, 'Moon Market Sign', 20, 33,
                    "THE MOON MARKET — Stalls of secrets, bandages, and unpaid ledgers. North Steps: Nyx's Empty Stall & Proclamation Terrace.")

    # Lanterns, Extra Market Stalls, Moored Lantern Skiffs & Blazing Braziers!
    _place_prop(r, 'lm_stall_a', 17, 20, solid=True)
    _place_prop(r, 'lm_stall_b', 28, 20, solid=True)
    _place_prop(r, 'pf_p_lantern', 22, 6, solid=True)
    _place_prop(r, 'hb_boat1', 34, 29, solid=False)
    _place_prop(r, 'hb_boat2', 9, 29, solid=False)
    for bx, by in ((19, 12), (28, 12), (20, 19), (27, 19), (20, 33), (27, 33)):
        _place_brazier_out(r, bx, by, braziers)
    for lx, ly in ((12, 11), (36, 11), (14, 24), (33, 24)):
        _place_prop(r, 'pf_lantern', lx, ly, solid=True)

    # Paint Multi-Tier Bazaar Ground, Canals & Lantern Steps
    m.paint()
    _paint_tier_ground(r, 4, [P1('L_f%d' % i) for i in range(4)], seed=4)
    _paint_tier_ground(r, 2, [P1('lm_pave%d' % i) for i in range(8)], seed=2)
    _paint_tier_ground(r, 1, [P1('lm_low%d' % i) for i in range(4)], seed=1)
    _paint_tile_rect(r, 21, 19, 26, 36, [P1('lm_road0'), P1('lm_road1')], seed=423)
    _place_inlay_rect(r, 13, 10, 34, 14)

    _paint_water_mask(r, canal, 'Still water', 'w')
    _frame_water_coping(r, canal)

    for z, x, y, t in m.over:
        if m.inb(x, y):
            m.L[z, y, x] = t
    m.paint_stairs()

    ev_pts = [tuple(e['at']) for e in E]
    braz_pts = [(bx, by) for bx, by in braziers] + [(bx, by + 1) for bx, by in braziers]
    must_clear = [(23, 35), (23, 36), (23, 14), (15, 10), (36, 23)]
    _dress_underveil_rubric(r, seed=423, exclude_pts=ev_pts + braz_pts + must_clear)
    _dress_water_glints(r, seed=423)

    br_l = STAMPS['fw_brazier']['layers']
    for bx, by in braziers:
        m.L[2, by, bx] = int(br_l[2][0][0])
        m.L[1, by + 1, bx] = int(br_l[1][1][0])

    Lr = RC.resolve(m.L, TID_OUT).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    _strip_gravel_and_water_fringes(Lr, m, _ts60_stone_map())

    ts60 = R.tilesets()[TID_OUT]
    blk = PG.blocker(ts60)
    import build as B_mod
    for y in range(H):
        for x in range(W):
            if m.ht[y, x] == 4 and B_mod.cell_passable(Lr, ts60, x, y):
                Lr[2, y, x] = blk

    PG.guard(Lr, TID_OUT, ev_pts, 'Map 423 Moon Market')
    _assert_braziers_intact(Lr, TID_OUT, braziers, 'Map 423 Moon Market')
    _verify_map_strict(
        Lr, TID_OUT, E, start=(23, 35), label='Map 423 Underveil - Moon Market (48x38)',
        outdoor=True, must_be_clear=must_clear, signpost_bases=sign_bases,
    )

    _write_spec(423, Lr, {
        'id': 423,
        'name': 'Underveil - Moon Market',
        'parent': 420,
        'bgm': 'Game Corner',
        'field': 'NEW_MOON',
        'map_audio': {'bgm': 'Town - Nadir', 'bgs': 'Drip - Nadir', 'bgs_volume': 30, 'rain': False},
        'tone': [-26, -22, 12, 12],
        'metadata': {'Outdoor': True, 'ShowArea': True, 'MapPosition': UND_POS, 'BattleBack': 'city'},
        'biome': 'city',
        'tileset': TID_OUT,
        'events': E,
    }, '423_underveil_moon_market.yaml', '# GENERATED by mapgen/layouts/underveil_town.py (Act IV Batch 4D): 423 Moon Market (48x38).\n')
    return Lr


# =================================================================================================
# 5. MAP 424 — UNDERVEIL - SUMP DOCKS (48x36, TS 60, :WATER_SURFACE — Dive Barge, Brann, Act IV Finale!)
# =================================================================================================
def build_424():
    W, H = 48, 36
    r, m = _new_underveil_city(424, W, H, kit_rows=4)

    # Upper Net-Loft Terrace (ht=2, y=3..11) -> 4-row stone steps -> Main Sump Wharf & 3 Timber Piers over Flooded Sump (ht=1, y=12..34)!
    m.ht[:, :] = 4
    m.ht[3:11, 5:43] = 2      # North Dockhead & Elevated Net-Loft (SHARPEDONITE hidden Mega Stone!)
    m.ht[11:34, 5:43] = 1     # Lower Wharf Quay & Flooded Sump Harbour
    m.ht[0:4, 22:26] = 2      # North Dockhead Gate back to 420 Lantern Tiers (C420_DOCKS)

    m.stairs(14, 10, w=4, n=4, c='u')   # West Wharf Stairs
    m.stairs(30, 10, w=4, n=4, c='u')   # East Wharf Stairs
    m.plan_cliffs(rows=4)

    # Flooded Sump Harbour covering y=20..33 across x=5..42, pierced by 3 Walkable Timber Piers!
    sump_water = np.zeros((H, W), dtype=bool)
    sump_water[20:34, 5:43] = True
    # Pier 1 (West Cargo Pier: x=9..13, y=20..29)
    sump_water[20:30, 9:14] = False
    # Pier 2 (Central Gale Post Dive Barge Pier: x=21..27, y=20..31)
    sump_water[20:32, 21:28] = False
    # Pier 3 (East Smugglers' Skiff Pier: x=34..38, y=20..28)
    sump_water[20:29, 34:39] = False

    sump_deep = np.zeros((H, W), dtype=bool)
    sump_deep[29:33, 15:20] = True
    sump_deep[29:33, 29:33] = True

    E = []
    braziers = []
    sign_bases = []

    # North 4-Wide Exit (22..25, 0) <-> C420_DOCKS (420 Sump Harbourmaster Gate!)
    for sx in (22, 23, 24, 25):
        E.append({'type': 'exit', 'name': f'Exit Sump Docks {sx}', 'at': [sx, 0], 'link': 'C420_DOCKS', 'arrive': [23, 4, 'down']})

    # --- CENTRAL GALE POST DIVE BARGE PIER (x=21..27, y=20..31) ---
    # (1) SAHAR OSTRAND — Dive into Aurelia (V138 5..6 -> 7) + Field Notes Hangout + Guarded Dive to 824!
    sahar_ruby = (
        f'step = $game_variables[{V_CH17_STEP}].to_i\n'
        'if step < 5\n'
        '  pbMessage(_INTL("\\\\pf[SAHAR,happy]Sahar: Checking every brass seal twice! Once you\'ve settled things with Warden Nyx up in the Moon Market, come right back — we\'re diving into three hundred years of drowned Aurelia!"))\n'
        'elsif step <= 6\n'
        '  pbSEPlay("GUI storage put down", 75, 115) rescue nil\n'
        '  pbMessage(_INTL("\\\\pf[SAHAR,happy]Sahar: Three hundred years. I\'ve waited my whole LIFE. Bastian sends his love — he said \'eh?\' when I asked for a message, so I made one up."))\n'
        '  pbMessage(_INTL("\\\\pf[EDDA,neutral]Edda: Rules. You go down, you come up. Anybody who doesn\'t come up, I don\'t wait for. That\'s not cruelty, that\'s tide tables."))\n'
        '  pbMessage(_INTL("\\\\pf[SAHAR,sad]Sahar: And don\'t touch anything gold. ANYTHING. I\'m serious. The Gilders made gold that WANTS things."))\n'
        f'  $game_variables[{V_CH17_STEP}] = 7\n'
        '  $game_map.need_refresh = true\n'
        '  if pbConfirmMessage(_INTL("Descend with Sahar into the Drowned Spires of Aurelia (Map 824)?"))\n'
        '    if pbRgssExists?("Data/Map824.rxdata")\n'
        '      pbSEPlay("Anim/Dive", 85, 100) rescue nil\n'
        '      pbFadeOutIn do\n'
        '        $game_temp.player_new_map_id = 824\n'
        '        $game_temp.player_new_x = 24\n'
        '        $game_temp.player_new_y = 24\n'
        '        $game_temp.player_new_direction = 2\n'
        '        $scene.transfer_player\n'
        '      end\n'
        '    else\n'
        '      pbMessage(_INTL("DROWNED SPIRES OF AURELIA (824) — The dive bell winch hums above the green depths; the submerged Aurelian galleries await final charting."))\n'
        '    end\n'
        '  end\n'
        'else\n'
        '  cmd = pbMessage(_INTL("\\\\pf[SAHAR,happy]Sahar: Brass seals tight and tide tables checked! What\'s the plan?"), [\n'
        '    _INTL("Dive to the Drowned Spires (824)"),\n'
        '    _INTL("Hangout: Sahar\'s Field Notes"),\n'
        '    _INTL("Not right now")\n'
        '  ], 3)\n'
        '  if cmd == 0\n'
        '    if pbRgssExists?("Data/Map824.rxdata")\n'
        '      pbSEPlay("Anim/Dive", 85, 100) rescue nil\n'
        '      pbFadeOutIn do\n'
        '        $game_temp.player_new_map_id = 824\n'
        '        $game_temp.player_new_x = 24\n'
        '        $game_temp.player_new_y = 24\n'
        '        $game_temp.player_new_direction = 2\n'
        '        $scene.transfer_player\n'
        '      end\n'
        '    else\n'
        '      pbMessage(_INTL("DROWNED SPIRES OF AURELIA (824) — The brass dive bell swings gently above the green sump water, ready for the Aurelia expedition."))\n'
        '    end\n'
        '  elsif cmd == 1\n'
        f'    idx = $game_variables[{V_SAHAR_NOTES}].to_i\n'
        '    notes = [\n'
        '      "Sahar (Field Note #1): The Gilded King wasn\'t just a tyrant — his engineers cast chains tuned to the Plates themselves.",\n'
        '      "Sahar (Field Note #2): Every tower in Underveil is actually the roof of an Aurelian spire. We\'ve been standing on a drowned crown.",\n'
        '      "Sahar (Field Note #3): Princess Maren didn\'t steal the Crown to rule — she pulled the splinter free so no king could bind the sky again."\n'
        '    ]\n'
        '    pbMessage(_INTL("{1}", notes[idx % notes.length]))\n'
        f'    $game_variables[{V_SAHAR_NOTES}] = idx + 1\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Sahar Ostrand (Dive Barge)', 'at': [23, 28],
        'pages': [{'graphic': {'sprite': 'SAHAR', 'dir': 'up'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': sahar_ruby}]}],
    })

    # (2) EDDA — Tide Tables Hangout + Smuggler's Dive Stock!
    edda_ruby = (
        'cmd = pbMessage(_INTL("\\\\pf[EDDA,neutral]Edda: Tide\'s still dropping. Need charts, or need supplies that don\'t show up on Zenith manifests?"), [\n'
        '  _INTL("Smuggler\'s Dive Stock"),\n'
        '  _INTL("Hangout: Tide Tables & Rumours"),\n'
        '  _INTL("See you later")\n'
        '], 3)\n'
        'if cmd == 0\n'
        '  pbPokemonMart([:DIVEBALL, :DUSKBALL, :NETBALL, :FULLRESTORE, :MAXREVIVE, :MAGICALSEED, :ELEMENTALSEED, :BLACKSLUDGE])\n'
        'elsif cmd == 1\n'
        f'  idx = $game_variables[{V_EDDA_TIDES}].to_i\n'
        '  lines = [\n'
        '    "Edda: My divers swear they heard singing down in the lower Gilder galleries — a Lapras and two women who don\'t belong on any Velmora chart.",\n'
        '    "Edda: Tide tables don\'t lie, kid. Kings lie, corporations lie, even bells lie. Water just goes where the rock lets it.",\n'
        '    "Edda: If you\'re heading into the Throat tunnel south of Lantern Tiers, pack Antidotes and keep both hands on the oars."\n'
        '  ]\n'
        '  pbMessage(_INTL("{1}", lines[idx % lines.length]))\n'
        f'  $game_variables[{V_EDDA_TIDES}] = idx + 1\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Edda (Sump Docks)', 'at': [25, 28],
        'pages': [{'graphic': {'sprite': 'EDDA', 'dir': 'up'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': edda_ruby}]}],
    })

    # (3) BRANN HOLLOWAY ON BOLLARD (West Cargo Pier (11, 26) — Canonical Confession V138 11 -> 12!)
    brann_ruby = (
        f'step = $game_variables[{V_CH17_STEP}].to_i\n'
        'if step < 11\n'
        '  pbMessage(_INTL("\\\\pf[BRANN,neutral]Brann: Come down from Crownhaven on the night lift. Finish your business up the Market steps first, kid — then sit with me on this pier."))\n'
        'elsif step == 11\n'
        '  pbWait(0.35)\n'
        '  pbMessage(_INTL("\\\\pf[BRANN,sad]Brann: I\'ll tell you the truth. I should have done it in Cindervault. I\'m a coward about the truth, it turns out. It\'s the only thing I\'m a coward about."))\n'
        '  pbMessage(_INTL("\\\\pf[BRANN,neutral]Brann: The Tuning is real. Every Festival, the Crown sings the Plates into tune, and it costs the one who wears it. It kills Sovereigns."))\n'
        '  pbMessage(_INTL("\\\\pf[BRANN,sad]Brann: After the Fracture I reset the Crown\'s stone. I knew it was short. I never asked where the rest went. I don\'t have to ask now."))\n'
        '  pbMessage(_INTL("\\\\pf[BRANN,sad]Brann: Valen\'s arm is crystal to the shoulder. He has weeks. Maybe the Festival."))\n'
        '  pbMessage(_INTL("\\\\pf[BRANN,neutral]Brann: He sent me with a message. Word for word: \\"Win your last two badges. Then come to me, and I\'ll tell you everything.\\""))\n'
        f'  $game_variables[{V_CH17_STEP}] = 12\n'
        '  $game_map.need_refresh = true\n'
        '  pbMessage(_INTL("Lantern-light gathers around the crates on the central dock quay — Nyx, Sahar, and Edda are waiting for you."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[BRANN,neutral]Brann: Win your last two badges in Gloaming and Wyrmrest. Valen will be waiting in Crownhaven."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Brann Holloway (Bollard)', 'at': [11, 26],
        'pages': [{'graphic': {'sprite': 'BRANN', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': brann_ruby}]}],
    })

    # (4) END OF ACT IV CLOSING SCENE: "THIRTY DAYS" (Central Quay Lantern Crates (24, 22) — V138 12 -> 13 -> ACT V!)
    act4_end_ruby = (
        f'step = $game_variables[{V_CH17_STEP}].to_i\n'
        'if step == 12\n'
        '  pbSEPlay("Anim/HealBell", 48, 128) rescue nil\n'
        '  $game_screen.start_flash(Color.new(135, 220, 255, 85), 10) rescue nil\n'
        '  pbWait(0.28)\n'
        '  $game_screen.start_flash(Color.new(210, 155, 255, 85), 10) rescue nil\n'
        '  pbWait(0.28)\n'
        '  $game_screen.start_flash(Color.new(255, 225, 140, 85), 12) rescue nil\n'
        '  pbWait(0.45)\n'
        '  pbMessage(_INTL("\\\\pf[NYX,neutral]Nyx: Meridian wants you in that arena. The Accord wants you in that arena. The Hollow wants you in that arena. Two kings want you as THEIR champion in that arena."))\n'
        '  pbMessage(_INTL("\\\\pf[NYX,sad]Nyx: Thirty days, sweetheart. Every power in Velmora is waiting for you to walk into one room."))\n'
        '  pbWait(0.85)\n'
        '  pbSEPlay("Player bump", 60, 110) rescue nil\n'
        '  pbMessage(_INTL("\\\\pf[EDDA,neutral]Edda: Then we\'d best make sure you walk in on your own feet."))\n'
        f'  $game_variables[{V_CH17_STEP}] = 13\n'
        f'  $game_variables[{V_STORY_ACT}] = 5 if $game_variables[{V_STORY_ACT}].to_i < 5\n'
        f'  $game_variables[{V_STORY_CHAPTER}] = 18 if $game_variables[{V_STORY_CHAPTER}].to_i < 18\n'
        '  pbFadeOutIn { pbWait(0.5) }\n'
        '  pbMessage(_INTL("◆ END OF ACT IV ◆\\nACT V — SOVEREIGN (Chapter 18: The Gloaming awaits beyond The Throat!)"))\n'
        'elsif step >= 13\n'
        '  pbMessage(_INTL("The dockside lantern crates sit quiet in the mist. Thirty days until the Festival — Gloaming and Wyrmrest lie ahead."))\n'
        'else\n'
        '  pbMessage(_INTL("Empty shipping crates arranged in a ring beside a warm dock lantern — a meeting spot for Nadir\'s captains after dark."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Dockside Lantern Crates (Act IV End)', 'at': [24, 22],
        'pages': [{'graphic': {'tile': int(RC.resolve(np.array([[[P1('lm_lamp_on')]]], dtype=np.int32), TID_OUT)[0, 0, 0])},
                   'trigger': 'action', 'commands': [{'script': act4_end_ruby}]}],
    })

    # (5) CANONICAL HIDDEN MEGA STONE: SHARPEDONITE on Upper Net-Loft Catwalk (`design/TRIAL_EVENTS.yaml` L451-455!)
    sharpedo_ruby = (
        'if $game_self_switches[[424, @event_id, "A"]]\n'
        '  pbMessage(_INTL("Only the bleached Sharpedo jaw hangs over the dock nets now."))\n'
        'elsif $player && $player.badge_count >= 15 && !$bag.has?(:SHARPEDONITE)\n'
        '  got = if defined?(pf_mega_stone)\n'
        '    pf_mega_stone(:SHARPEDONITE, "Wedged in an old jaw full of teeth: a stone with a fin in it.")\n'
        '  else\n'
        '    pbMessage(_INTL("Wedged in an old jaw full of teeth: a stone with a fin in it."))\n'
        '    pbReceiveItem(:SHARPEDONITE)\n'
        '  end\n'
        '  if got\n'
        '    $game_self_switches[[424, @event_id, "A"]] = true\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        'elsif $bag.has?(:SHARPEDONITE)\n'
        '  $game_self_switches[[424, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        '  pbMessage(_INTL("You already recovered the Sharpedonite from the net-loft jaw."))\n'
        'else\n'
        '  pbMessage(_INTL("Something gleams inside a harpooned Sharpedo jaw hung in the net-loft — requires 15 Warden Badges to claim."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Mega Stone: SHARPEDONITE',
        'at': [39, 7],
        'pages': [
            {'graphic': {'sprite': 'Object ball', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': sharpedo_ruby}]},
            {'cond': {'self': 'A'}, 'trigger': 'action', 'through': True, 'commands': []},
        ],
    })

    # Verified [FREE] PBS Sump Dock Trainer (`[FISHERMAN, Lowell]`, Lv 53-56, :WATER_SURFACE!)
    E.append(_trainer(
        (36, 23), 'FISHERMAN', 'Lowell', 'down',
        "Fisher Lowell: Sump water dropped twenty feet overnight and dragged up monsters from Aurelia! Fancy a reel?",
        "Fisher Lowell: Clean catch! Take care if you're boarding Sahar's dive barge.",
        sight=3, field='WATER_SURFACE',
    ))

    # Ambient Dockhands, Visible Items & Signpost
    E.append(_make_npc('Net-Loft Rigger', (35, 7), 'trainer_SAILOR', 'right', [
        "Rigger: Watch your step up on the net-loft — there's a harpooned Sharpedo jaw hanging at the east corner with something shining right between its teeth!",
    ]))
    E.append(_make_npc('Skiff Pilot', (12, 16), 'NPC 14', 'down', [
        "Skiff Pilot: Half the Sump drained through the Fault last night. You can see the tops of drowned Aurelian spires sticking up south of the piers!",
    ]))
    E.append(_visible_item((7, 7), 'DIVEBALL', 'Item 424 DiveBall'))
    E.append(_visible_item((36, 27), 'MAXPOTION', 'Item 424 MaxPotion'))
    _place_signpost(r, E, sign_bases, 'Sump Docks Sign', 20, 16,
                    "UNDERVEIL SUMP DOCKS — Central Pier: Gale Post Dive Barge (Aurelia Expedition) · Upper Net-Loft: Rigging & Salvage.")

    # Harbour Architecture: Cranes, Moored Boats, Wheelhouse, Anchors, Bollards & Braziers!
    _place_prop(r, 'hb_crane', 6, 13, solid=True)
    _place_prop(r, 'hb_crane', 39, 13, solid=True)
    _place_prop(r, 'hb_wheelhouse', 22, 29, solid=True)
    _place_prop(r, 'hb_boat3', 16, 25, solid=False)
    _place_prop(r, 'hb_boat4', 29, 25, solid=False)
    _place_prop(r, 'hb_boat1', 6, 29, solid=False)
    _place_prop(r, 'hb_boat2', 39, 29, solid=False)
    _place_prop(r, 'pf_anchor', 8, 5, solid=True)
    _place_prop(r, 'hb_boxes', 18, 15, solid=True)
    _place_prop(r, 'hb_barrels', 29, 15, solid=True)
    for bx, by in ((20, 19), (28, 19), (9, 20), (38, 20), (20, 5), (27, 5)):
        _place_brazier_out(r, bx, by, braziers)
    for lx, ly in ((13, 21), (34, 21)):
        _place_prop(r, 'pf_lantern', lx, ly, solid=True)
    _place_rail_row(r, 18, 29, 9, style='qy')

    # Paint Multi-Tier Harbour Quay, Timber Piers & Dark Sump Water!
    m.paint()
    _paint_tier_ground(r, 4, [P1('L_f%d' % i) for i in range(4)], seed=4)
    _paint_tier_ground(r, 2, [P1('lm_low%d' % i) for i in range(4)], seed=2)
    _paint_tier_ground(r, 1, [P1('T_f%d' % i) for i in range(4)], seed=1)

    pier_mask = np.zeros((H, W), dtype=bool)
    for x0, x1, y0, y1 in ((9, 13, 20, 29), (21, 27, 20, 31), (34, 38, 20, 28)):
        _paint_tile_rect(r, x0, y0, x1, y1, [P1('N_f0'), P1('N_f1'), P1('N_f2'), P1('N_f3')], seed=x0, under_props=True)
        pier_mask[y0:y1 + 1, x0:x1 + 1] = True

    _paint_water_mask(r, sump_water, 'Still water', 'w')
    _paint_water_mask(r, sump_deep, 'Sea deep', 'W')
    _frame_water_coping(r, sump_water)

    for z, x, y, t in m.over:
        if m.inb(x, y):
            m.L[z, y, x] = t
    m.paint_stairs()

    ev_pts = [tuple(e['at']) for e in E]
    braz_pts = [(bx, by) for bx, by in braziers] + [(bx, by + 1) for bx, by in braziers]
    must_clear = [(23, 4), (23, 27), (25, 27), (12, 26), (38, 7)]
    _dress_underveil_rubric(r, seed=424, exclude_pts=ev_pts + braz_pts + must_clear, skip_mask=pier_mask)
    _dress_water_glints(r, seed=424)

    br_l = STAMPS['fw_brazier']['layers']
    for bx, by in braziers:
        m.L[2, by, bx] = int(br_l[2][0][0])
        m.L[1, by + 1, bx] = int(br_l[1][1][0])

    Lr = RC.resolve(m.L, TID_OUT).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    _strip_gravel_and_water_fringes(Lr, m, _ts60_stone_map())

    ts60 = R.tilesets()[TID_OUT]
    blk = PG.blocker(ts60)
    import build as B_mod
    for y in range(H):
        for x in range(W):
            if m.ht[y, x] == 4 and B_mod.cell_passable(Lr, ts60, x, y):
                Lr[2, y, x] = blk

    PG.guard(Lr, TID_OUT, ev_pts, 'Map 424 Sump Docks')
    _assert_braziers_intact(Lr, TID_OUT, braziers, 'Map 424 Sump Docks')
    _verify_map_strict(
        Lr, TID_OUT, E, start=(23, 4), label='Map 424 Underveil - Sump Docks (48x36)',
        outdoor=True, must_be_clear=must_clear, signpost_bases=sign_bases,
    )

    _write_spec(424, Lr, {
        'id': 424,
        'name': 'Underveil - Sump Docks',
        'parent': 420,
        'bgm': 'Islands',
        'field': 'WATER_SURFACE',
        'map_audio': {'bgm': 'Town - Nadir', 'bgs': 'Drip - Nadir', 'bgs_volume': 40, 'rain': False},
        'tone': [-26, -20, 14, 14],
        'metadata': {'Outdoor': True, 'ShowArea': True, 'MapPosition': UND_POS, 'BattleBack': 'water'},
        'biome': 'city',
        'tileset': TID_OUT,
        'events': E,
    }, '424_underveil_sump_docks.yaml', '# GENERATED by mapgen/layouts/underveil_town.py (Act IV Batch 4D): 424 Sump Docks (48x36).\n')
    return Lr


# =================================================================================================
# 6. MAP 425 — UNDERVEIL - BARONS' STAIR (36x52, TS 60, :CORROSIVE_MIRE — Second Barricade & GO_INTO_THE_LINE!)
# =================================================================================================
def build_425():
    W, H = 36, 52
    r, m = _new_underveil_city(425, W, H, kit_rows=4)

    # Dramatic 3-Tier Vertical Slum Ascent clinging to an Aurelian Tower!
    m.ht[:, :] = 4
    m.ht[3:17, 5:31] = 3      # Upper Belfry Landing: Bell Tower Upper Archway (C425_BELL -> 426!)
    m.ht[17:34, 5:31] = 2     # Mid Terrace: SECOND BARRICADE STANDOFF & GO_INTO_THE_LINE!
    m.ht[34:50, 5:31] = 1     # South Base Landing -> C420_STAIR (420 Lantern Tiers!)
    m.ht[48:52, 16:20] = 1    # South Exit Throat (x=16..19, y=51)

    m.stairs(16, 16, w=4, n=4, c='u')   # Tier 3 -> Tier 2 (y=16..19)
    m.stairs(16, 33, w=4, n=4, c='u')   # Tier 2 -> Tier 1 (y=33..36)
    m.plan_cliffs(rows=4)

    E = []
    braziers = []
    sign_bases = []
    seal_doors = []

    for sx in (16, 17, 18, 19):
        E.append({'type': 'exit', 'name': f'Exit Barons Stair {sx}', 'at': [sx, 51], 'link': 'C420_STAIR', 'arrive': [17, 49, 'up']})

    ev_top, top_door = _place_bldg(r, 'cv_customs', 13, 5, door_link='C425_BELL', door_name='Bell Tower Upper Belfry Arch')
    assert top_door == (18, 12), f'Unexpected Bell Arch door: {top_door}'
    E.append(ev_top)

    for bnm, bx, by, lbl in (
        ('th_z', 6, 4, 'Upper Slum Tenement West'),
        ('th_aa', 26, 4, 'Upper Slum Tenement East'),
        ('sp_books', 6, 20, 'Mid Tier Shanty West'),
        ('sp_cloth', 25, 20, 'Mid Tier Shanty East'),
        ('th_ab', 6, 37, 'Lower Stair Tenement West'),
        ('th_ac', 24, 37, 'Lower Stair Tenement East'),
    ):
        ev_s, sd = _place_bldg(r, bnm, bx, by, door_name=lbl, plaque=f"{lbl} — Shutters bolted tight; a single amber lantern hangs above the threshold.")
        if ev_s:
            E.append(ev_s)
            seal_doors.append(sd)

    # Solid industrial barricade line + side-alley lift-cage bar blockers at (5,22) & (30,22) so player MUST confront
    # the Barons' Stair standoff cleanly (preserves 100% of Shield line 1-6, Lantern crowd 1-5, Sentry & reachability!)
    for bx, by in ((5, 22), (30, 22), (9, 23), (24, 23)):
        m.over.append((1, bx, by, P1('lm_bars_m')))
        m.taken[by, bx] = True
        m.bodym[by, bx] = True
    _place_prop(r, 'pf_barricade', 10, 23, solid=True)
    _place_prop(r, 'pf_barricade', 12, 23, solid=True)
    _place_prop(r, 'pf_barricade', 22, 23, solid=True)

    line_ruby = (
        f'if $game_variables[{V_CH17_STEP}].to_i >= 1\n'
        '  pbMessage(_INTL("Nyx\'s Courier: The Bell of Aurel rang once and that whole Directorate shield line backed off. Nyx is waiting for you down in the Moon Market!"))\n'
        'else\n'
        '  pbSEPlay("Battle damage normal", 70, 75) rescue nil\n'
        '  $game_screen.start_shake(3, 3, 10) rescue nil\n'
        '  c1 = pbMessage(_INTL("Step between the Directorate line and the lantern crowd?"), [_INTL("Step between them"), _INTL("Stay back")], 2)\n'
        '  if c1 == 0\n'
        '    pbMessage(_INTL("Courier: Not you. You\'re the one thing they want alive. Don\'t make them choose."))\n'
        '    c2 = pbMessage(_INTL("Pull free and step between them?"), [_INTL("Step between them"), _INTL("Stay back")], 2)\n'
        '    if c2 == 0\n'
        '      pbMessage(_INTL("Courier: NOT YOU. Nyx said. Don\'t make them choose!"))\n'
        '      c3 = pbMessage(_INTL("Step into the line anyway?"), [_INTL("Step between them"), _INTL("Stay back")], 2)\n'
        '      if c3 == 0\n'
        '        if defined?(Prismfall) && Prismfall.respond_to?(:game_over)\n'
        '          Prismfall.game_over(:GO_INTO_THE_LINE)\n'
        '        else\n'
        '          pbMessage(_INTL("They didn\'t choose. The collar did. Meridian called it a tragic accident, and meant it."))\n'
        '        end\n'
        '      end\n'
        '    end\n'
        '  end\n'
        '  if !$game_temp.title_screen_calling\n'
        '    pbWait(0.45)\n'
        '    pbSEPlay("PF_Foundry_Bell", 95, 72) rescue pbSEPlay("Anim/HealBell", 90, 68)\n'
        '    $game_screen.start_shake(4, 4, 22) rescue nil\n'
        '    $game_screen.start_flash(Color.new(255, 210, 140, 120), 22) rescue nil\n'
        '    pbWait(0.75)\n'
        f'    $game_variables[{V_CH17_STEP}] = 1\n'
        '    $game_map.need_refresh = true\n'
        '    pbMessage(_INTL("Courier: The Bell of Aurel — somebody up there has a lot of people with lanterns. Come on, Nyx is at the empty stall in the Moon Market."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': "Nyx's Courier (Second Barricade)", 'at': [17, 27],
        'pages': [{'graphic': {'sprite': 'NPC 28', 'dir': 'up'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': line_ruby}]}],
    })
    for gx in (15, 16, 18, 19, 20):
        E.append({
            'type': 'event', 'name': f'Barricade Standoff Trigger {gx}', 'at': [gx, 26],
            'pages': [
                {'trigger': 'touch', 'through': True, 'commands': [{'script': line_ruby}]},
                {'cond': {'var': [V_CH17_STEP, 1]}, 'trigger': 'action', 'through': True, 'commands': []},
            ],
        })

    E.append(_make_npc('Lantern Protestor', (14, 29), 'NPC 14', 'up', [
        "Protestor: Painted forty-one names on this bedsheet. Let them look at what Operation Clear Air actually did.",
    ]))
    E.append(_make_npc('Directorate Shield Sentry', (16, 23), 'trainer_MERIDIAN_DIRECTORATE', 'down', [
        "Directorate Sentry: Hold the line! ...Wait — did that bell just ring from the belfry above? Stand down, hold position!",
    ]))

    E.append(_trainer(
        (13, 41), 'MERIDIAN_DIRECTORATE', 'Tull', 'right',
        "Directorate Officer Tull: Curfew order covers every rung of Barons' Stair! Turn back before my squad detains you!",
        "Directorate Officer Tull: Tougher than a Sump Baron's Muk... Go on, see if you can stop the second line above.",
        sight=3, field='CORROSIVE_MIRE',
    ))
    E.append(_trainer(
        (22, 15), 'MERIDIAN_DIRECTORATE', 'Grane', 'left',
        "Directorate Officer Grane: Nobody reaches the Bell Tower belfry! Who gave Nadir permission to ring that bronze bell?!",
        "Directorate Officer Grane: Tsk... the whole Undercity's answering that bell now.",
        sight=3, field='CORROSIVE_MIRE',
    ))

    E.append(_visible_item((12, 14), 'FULLRESTORE', 'Item 425 FullRestore'))
    E.append(_visible_item((21, 43), 'BLACKSLUDGE', 'Item 425 BlackSludge'))
    hidden_pts = [(12, 46)]
    E.append(_hidden_item((12, 46), 'DUSKSTONE', 'HiddenItem 425 DuskStone'))
    _place_signpost(r, E, sign_bases, 'Barons Stair Sign', 14, 46,
                    "BARONS' STAIR — Vertical Ascent to the Bell Tower of Aurel (426). Watch your step on the wet iron treads.")

    for bx, by in ((15, 13), (21, 13), (14, 30), (21, 30), (15, 47), (20, 47)):
        _place_brazier_out(r, bx, by, braziers)
    for lx, ly in ((11, 27), (24, 27), (11, 38), (23, 38)):
        _place_prop(r, 'pf_lantern', lx, ly, solid=True)

    m.paint()
    _paint_tier_ground(r, 4, [P1('L_f%d' % i) for i in range(4)], seed=4)
    _paint_tier_ground(r, 3, [P1('lm_pave%d' % i) for i in range(8)], seed=3)
    _paint_tier_ground(r, 2, [P1('lm_low%d' % i) for i in range(4)], seed=2)
    _paint_tier_ground(r, 1, [P1('T_f%d' % i) for i in range(4)], seed=1)
    _paint_tile_rect(r, 15, 20, 20, 32, [P1('lm_road0'), P1('lm_road1')], seed=425)

    for z, x, y, t in m.over:
        if m.inb(x, y):
            m.L[z, y, x] = t
    m.paint_stairs()

    ev_pts = [tuple(e['at']) for e in E]
    braz_pts = [(bx, by) for bx, by in braziers] + [(bx, by + 1) for bx, by in braziers]
    must_clear = [(17, 49), (18, 13), (17, 25), (17, 32), (17, 15)]
    _dress_underveil_rubric(r, seed=425, hidden_pts=hidden_pts, exclude_pts=ev_pts + braz_pts + must_clear)

    br_l = STAMPS['fw_brazier']['layers']
    for bx, by in braziers:
        m.L[2, by, bx] = int(br_l[2][0][0])
        m.L[1, by + 1, bx] = int(br_l[1][1][0])
    for hx, hy in hidden_pts:
        m.L[2, hy, hx] = 0

    Lr = RC.resolve(m.L, TID_OUT).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    _strip_gravel_and_water_fringes(Lr, m, _ts60_stone_map())

    ts60 = R.tilesets()[TID_OUT]
    blk = PG.blocker(ts60)
    import build as B_mod
    for dx, dy in seal_doors:
        Lr[2, dy, dx] = blk
    for y in range(H):
        for x in range(W):
            if m.ht[y, x] == 4 and B_mod.cell_passable(Lr, ts60, x, y):
                Lr[2, y, x] = blk

    PG.guard(Lr, TID_OUT, ev_pts, "Map 425 Barons' Stair")
    _assert_braziers_intact(Lr, TID_OUT, braziers, "Map 425 Barons' Stair")
    _verify_map_strict(
        Lr, TID_OUT, E, start=(17, 49), label="Map 425 Underveil - Barons' Stair (36x52)",
        outdoor=True, must_be_clear=must_clear, signpost_bases=sign_bases,
    )

    _write_spec(425, Lr, {
        'id': 425,
        'name': "Underveil - Barons' Stair",
        'parent': 420,
        'bgm': 'Cave',
        'field': 'CORROSIVE_MIRE',
        'map_audio': {'bgm': 'Town - Nadir', 'bgs': 'Drip - Nadir', 'bgs_volume': 35, 'rain': False},
        'tone': [-28, -22, 8, 16],
        'metadata': {'Outdoor': True, 'ShowArea': True, 'MapPosition': UND_POS, 'BattleBack': 'city'},
        'biome': 'city',
        'tileset': TID_OUT,
        'events': E,
    }, '425_underveil_barons_stair.yaml', "# GENERATED by mapgen/layouts/underveil_town.py (Act IV Batch 4D): 425 Barons' Stair (36x52).\n")
    return Lr


# =================================================================================================
# 7. MAP 426 — UNDERVEIL - BELL TOWER OF AUREL (27x40, TS 60 cvZ/qy, :CAVE — Vertical Drowned Tower 420 <-> 425!)
# =================================================================================================
def build_426():
    W, H = 27, 40
    m = Cave(W, H, 'Z', seed=426, pool='Cave Pool', tid=TID_OUT)
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.kit = {TER: 'qy', FLOOR: 'cvZ', MASS: 'cvZ', 'default': 'cvZ'}

    m.box(3, 15, 23, 37, FLOOR, '.')     # Lower & Mid Drowned Tower Shaft Gallery
    m.box(11, 36, 15, 38, FLOOR, '.')    # South Exit Vestibule -> 420 Lantern Tiers
    m.box(4, 2, 22, 14, TER, '.')        # Upper Belfry Chamber (wall y=1..3, walkable y=4..13, 3-row drop & stairs y=14..16!)
    m.stairs(11, 14, w=5, n=3, c='.')    # 5-wide stone belfry ascent stairs (y=14..16)
    m.plan_cliffs(rows=3)

    flood_well = np.zeros((H, W), dtype=bool)
    flood_well[22:30, 9:18] = True
    deep_well = np.zeros((H, W), dtype=bool)
    deep_well[24:28, 11:16] = True

    E = []
    braziers = []

    for sx in (12, 13, 14):
        E.append({'type': 'exit', 'name': f'Exit Bell Tower South {sx}', 'at': [sx, 38], 'link': 'C420_BELL', 'arrive': [13, 37, 'up']})

    for sx in (12, 13, 14):
        E.append({'type': 'exit', 'name': f'Exit Bell Tower Summit {sx}', 'at': [sx, 4], 'link': 'C425_BELL', 'arrive': [13, 5, 'down']})

    bell_ruby = (
        'pbSEPlay("Anim/HealBell", 95, 70) rescue nil\n'
        f'if !$game_switches[{S_BELL_RUNG}]\n'
        f'  $game_switches[{S_BELL_RUNG}] = true\n'
        '  pbMessage(_INTL("GONG—! A deep bronze note rolls down the flooded tower shaft and across all three tiers of Underveil."))\n'
        '  pbMessage(_INTL("Inscribed around its rim in worn Aurelian script: \\"RING ONCE FOR THE TIDE. RING TWICE FOR THE CROWN. RING NEVER FOR A TYRANT.\\""))\n'
        'else\n'
        '  pbMessage(_INTL("GONG—! The Great Bell of Aurel resonates softly through the damp stone, answering the lanterns on Barons\' Stair."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Great Bronze Bell of Aurel', 'at': [13, 8],
        'pages': [{'graphic': {'tile': int(RC.resolve(np.array([[[P1('lm_lamp_on')]]], dtype=np.int32), TID_OUT)[0, 0, 0])},
                   'trigger': 'action', 'commands': [{'script': bell_ruby}]}],
    })

    E.append(_trainer(
        (5, 26), 'PSYCHIC_M', 'Thaddeus', 'right',
        "Psychic Thaddeus: The acoustics inside this drowned Aurelian belfry echo three hundred years back! Listen closely!",
        "Psychic Thaddeus: Clear as bronze. Ring the Great Bell above if you wish to hear Nadir answer.",
        sight=3, field='CAVE',
    ))
    E.append(_trainer(
        (21, 26), 'BURGLAR', 'Soot', 'left',
        "Burglar Soot: Shortcut between the Lantern Tiers and the top of Barons' Stair! Pay the climber's toll!",
        "Burglar Soot: Alright, alright — free passage up to the belfry!",
        sight=3, field='CAVE',
    ))

    E.append(_make_npc('Bell-Ringer', (10, 9), 'NPC 14', 'right', [
        "Bell-Ringer: Nyx had forty lantern-bearers waiting up here when the Directorate marched on Barons' Stair. One toll of the bronze bell, and the shields stopped dead.",
    ]))
    E.append(_visible_item((6, 10), 'DUSKSTONE', 'Item 426 DuskStone'))
    E.append(_visible_item((20, 33), 'EXPERTBELT', 'Item 426 ExpertBelt'))

    m.paint()
    for y in range(H):
        for x in range(W):
            if m.cls[y, x] == '.' and not m.cliff[y, x]:
                if 4 <= y <= 13:
                    m.L[0, y, x] = P1('lm_pave%d' % ((x + y) % 4))
                else:
                    m.L[0, y, x] = P1('T_f%d' % ((x * 3 + y * 5) % 4))

    w0 = K.V('Still water', 'rejuvenation')
    d0 = K.V('Sea deep', 'rejuvenation')
    for y, x in np.argwhere(flood_well):
        m.L[0, y, x] = d0 if deep_well[y, x] else w0
        m.L[1, y, x] = 0
        m.L[2, y, x] = 0
        m.cls[y, x] = 'w'

    sun_l = STAMPS['lm_sun']['layers']
    for dy in range(5):
        for dx in range(5):
            t = int(sun_l[0][dy][dx])
            if t:
                m.L[0, 6 + dy, 11 + dx] = t

    for px, py in ((6, 19), (20, 19), (6, 31), (20, 31)):
        st = STAMPS['nr_col']
        for dy in range(st['h']):
            for dx in range(st['w']):
                for sz in (1, 2):
                    t = int(st['layers'][sz][dy][dx])
                    if t:
                        m.over.append((sz, px + dx, py + dy, t))
    for bx, by in ((10, 4), (16, 4), (10, 35), (16, 35)):
        st = STAMPS['fw_brazier']['layers']
        m.over.append((2, bx, by, int(st[2][0][0])))
        m.over.append((1, bx, by + 1, int(st[1][1][0])))
        braziers.append((bx, by))

    for z, x, y, t in m.over:
        if m.inb(x, y):
            m.L[z, y, x] = t
    m.paint_stairs()

    Lr = RC.resolve(m.L, TID_OUT).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    for y in range(H):
        for x in range(W):
            t0 = int(Lr[0, y, x])
            if 48 <= t0 < 96:
                Lr[0, y, x] = 48
            elif 96 <= t0 < 144:
                Lr[0, y, x] = 96

    ev_pts = [tuple(e['at']) for e in E]
    PG.guard(Lr, TID_OUT, ev_pts + [(13, 37), (13, 5)], 'Map 426 Bell Tower of Aurel')
    _assert_braziers_intact(Lr, TID_OUT, braziers, 'Map 426 Bell Tower of Aurel')
    _verify_map_strict(
        Lr, TID_OUT, E, start=(13, 37), label='Map 426 Bell Tower of Aurel (27x40)',
        must_be_clear=[(13, 37), (13, 5), (13, 9)],
    )

    _write_spec(426, Lr, {
        'id': 426,
        'name': 'Underveil - Bell Tower of Aurel',
        'parent': 420,
        'bgm': 'Cave',
        'field': 'CAVE',
        'map_audio': {'bgm': 'Dungeon - Cave', 'bgs': 'Drip - Nadir', 'bgs_volume': 30, 'rain': False},
        'tone': [-24, -20, 10, 12],
        'metadata': {'Name': 'Underveil - Bell Tower of Aurel', 'SnapEdges': True, 'MapPosition': UND_POS, 'BattleBack': 'cave'},
        'biome': 'interior',
        'tileset': TID_OUT,
        'events': E,
    }, '426_underveil_bell_tower.yaml', '# GENERATED by mapgen/layouts/underveil_town.py (Act IV Batch 4D): 426 Bell Tower of Aurel (27x40).\n')
    return Lr


# =================================================================================================
# 8. MAP 427 — NYX'S HALL OF WHISPERS (31x23, TS 59 PF Rejuv Manor, :NEW_MOON — Nadir Royal Court!)
# =================================================================================================
def _put_manor_prop(m, name, x, y, solid=True):
    st = STAMPS[name]
    for dy in range(st['h']):
        for dx in range(st['w']):
            xx, yy = x + dx, y + dy
            if not m.inb(xx, yy):
                continue
            for sz in (1, 2):
                t = int(st['layers'][sz][dy][dx])
                if t:
                    m.late.append((sz, xx, yy, t))
            if solid:
                m.taken[yy, xx] = True


def _put_manor_rug(m, kind, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            p = ('n' if y == y0 else 's' if y == y1 else '') + ('w' if x == x0 else 'e' if x == x1 else '')
            m.late.append((1, x, y, P1(f'mn_rug{kind}_' + (p or 'c'))))


def build_427():
    W, H = 31, 23
    m = UnderveilManor(W, H, seed=427, tid=TID_MANOR)

    # Grand Broker's Great Hall: Central Council Chamber + Elevated North Dais + West Ledger Library + East Lounge!
    m.room_box(2, 9, 28, 20, FLOOR, 'F', 'F')
    m.box(14, 19, 16, 21, FLOOR, '.')
    m.room_box(6, 2, 24, 8, TER, 'F', 'F')
    m.stairs(13, 8, w=5, n=3, c='.')
    m.plan_cliffs(rows=3)

    m.floor_zone(6, 4, 24, 7, 'pave')
    m.floor_zone(2, 11, 10, 20, 'walnut')
    m.floor_zone(20, 11, 28, 20, 'mahogany')
    m.floor_zone(11, 11, 19, 20, 'slate')
    m.gold_inlay(11, 11, 19, 18)

    E = []
    for sx in (14, 15, 16):
        E.append({'type': 'exit', 'name': f'Exit Hall of Whispers {sx}', 'at': [sx, 21], 'link': 'C420_HALL', 'arrive': [15, 20, 'up']})

    steward_ruby = (
        f'indep = $game_switches[{S_CH17_NADIR_INDEP}]\n'
        'traded = (defined?(Prismfall::Choices) && Prismfall::Choices.is?(:ch17_nyx, :trade) rescue false)\n'
        'refused = (defined?(Prismfall::Choices) && Prismfall::Choices.is?(:ch17_nyx, :refuse) rescue false)\n'
        'if indep\n'
        '  pbMessage(_INTL("Court Clerk: Welcome to the sovereign Hall of Whispers! Since the proclamation on the Moon Market steps, Nadir names its own Festival champions from this dais."))\n'
        '  if refused\n'
        '    pbMessage(_INTL("Court Clerk: Warden Kaito carries Seat A; Warden Nyx\'s council seat remains contested while old debts with Corvin settle."))\n'
        '  elsif traded\n'
        '    pbMessage(_INTL("Court Clerk: Warden Kaito and Warden Nyx stand unified as Nadir\'s Festival delegation — and Nyx\'s shadow network is already mapping Crownhaven\'s arena cables."))\n'
        '  else\n'
        '    pbMessage(_INTL("Court Clerk: Warden Kaito and Warden Nyx hold Nadir\'s two chairs for the Festival. Every Sump Baron signed the charter in lantern soot."))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("Court Clerk: This is Nyx Calloway\'s Hall of Whispers — the true court of Nadir. No throne sits here, only ledgers, candelabras, and a table wide enough for every Sump Baron."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Hall of Whispers Clerk', 'at': [15, 6],
        'pages': [{'graphic': {'sprite': 'trainer_LADY', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': steward_ruby}]}],
    })
    E.append(_make_npc('Sump Baron Envoy', (9, 15), 'NPC 17', 'right', [
        "Baron Envoy: Zenith calls it a den of thieves. We call it the only court in Velmora where everybody puts their price on the table instead of hiding it behind a crown.",
    ]))
    E.append(_make_npc('Whisper Archivist', (23, 15), 'NPC 28', 'left', [
        "Archivist: Three hundred shelves of ledgers — every Meridian shipment, every Accord seal, every Calloway whisper going back to Princess Maren.",
    ]))
    E.append(_sign('Nyx Cipher Desk', (19, 6),
                   "NYX'S CIPHER DESK — Neat stacks of oilcloth ledgers, a crescent-moon wax seal, and a folded copy of Nadir's Declaration of Independence."))
    E.append(_visible_item((4, 13), 'DARKGEM', 'Item 427 DarkGem'))

    _put_manor_rug(m, 'R', 13, 12, 17, 20)
    _put_manor_rug(m, 'B', 11, 5, 19, 7)
    _put_manor_prop(m, 'mn_fire_lit', 14, 2, solid=True)
    _put_manor_prop(m, 'mn_window', 8, 2, solid=True)
    _put_manor_prop(m, 'mn_window', 22, 2, solid=True)
    _put_manor_prop(m, 'mn_books2', 3, 10, solid=True)
    _put_manor_prop(m, 'mn_books2', 6, 10, solid=True)
    _put_manor_prop(m, 'mn_books2', 23, 10, solid=True)
    _put_manor_prop(m, 'mn_books2', 26, 10, solid=True)
    _put_manor_prop(m, 'mn_piano', 24, 15, solid=True)
    _put_manor_prop(m, 'mn_sofa', 4, 18, solid=True)
    _put_manor_prop(m, 'mn_sofa', 24, 18, solid=True)
    _put_manor_prop(m, 'mn_console', 6, 15, solid=True)
    _put_manor_prop(m, 'mn_sideboard2', 19, 6, solid=True)
    _put_manor_prop(m, 'mn_candelabra', 11, 4, solid=True)
    _put_manor_prop(m, 'mn_candelabra', 19, 4, solid=True)
    _put_manor_prop(m, 'mn_candelabra', 11, 13, solid=True)
    _put_manor_prop(m, 'mn_candelabra', 19, 13, solid=True)
    _put_manor_prop(m, 'mn_chandelier', 14, 13, solid=False)

    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    ev_pts = [tuple(e['at']) for e in E]
    PG.guard(Lr, TID_MANOR, ev_pts + [(15, 20)], "Map 427 Nyx's Hall of Whispers")
    _verify_map_strict(
        Lr, TID_MANOR, E, start=(15, 20), label="Map 427 Nyx's Hall of Whispers (31x23)",
        must_be_clear=[(15, 20), (15, 7), (18, 6)],
    )

    _write_spec(427, Lr, {
        'id': 427,
        'name': "Nyx's Hall of Whispers",
        'parent': 420,
        'bgm': 'Ingido Plateau',
        'field': 'NEW_MOON',
        'map_audio': {'bgm': 'Town - Nadir', 'bgs': ''},
        'tone': [-18, -16, 12, 8],
        'metadata': {'Name': "Nyx's Hall of Whispers", 'SnapEdges': True, 'MapPosition': UND_POS, 'BattleBack': 'indoor3'},
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }, '427_nyxs_hall_of_whispers.yaml', "# GENERATED by mapgen/layouts/underveil_town.py (Act IV Batch 4D): 427 Nyx's Hall of Whispers (31x23).\n")
    return Lr


# =================================================================================================
# 9. MAP 429 — DROWNED CATHEDRAL OF AUREL (35x33, TS 59 PF Rejuv Manor, :HOLLOW_CATHEDRAL — Half-Flooded Nave!)
# =================================================================================================
def build_429():
    W, H = 35, 33
    m = UnderveilManor(W, H, seed=429, tid=TID_MANOR)

    m.room_box(3, 10, 31, 30, FLOOR, 'F', 'F')
    m.box(16, 29, 18, 31, FLOOR, '.')
    m.room_box(8, 2, 26, 9, TER, 'F', 'F')
    m.stairs(15, 9, w=5, n=3, c='.')
    m.plan_cliffs(rows=3)

    m.floor_zone(8, 4, 26, 8, 'plaza')
    m.floor_zone(13, 12, 21, 30, 'pave')
    m.floor_zone(3, 12, 12, 30, 'slate')
    m.floor_zone(22, 12, 31, 30, 'slate')
    m.gold_inlay(14, 13, 20, 28)
    m.gold_inlay(11, 5, 23, 8)

    flood = np.zeros((H, W), dtype=bool)
    flood[13:19, 6:13] = True
    flood[22:28, 6:13] = True
    flood[13:19, 22:29] = True
    flood[22:28, 22:29] = True
    deep = np.zeros((H, W), dtype=bool)
    deep[15:17, 8:11] = True
    deep[24:26, 8:11] = True
    deep[15:17, 24:27] = True
    deep[24:26, 24:27] = True

    E = []
    for sx in (16, 17, 18):
        E.append({'type': 'exit', 'name': f'Exit Drowned Cathedral {sx}', 'at': [sx, 31], 'link': 'C420_CATH', 'arrive': [17, 30, 'up']})

    E.append(_sign('High Altar of Aurel', (17, 5),
                   "HIGH ALTAR OF DROWNED AUREL — Tarnished gold mosaic inlaid with eighteen glass shards circling an empty open hand: 'HERE ONCE SANG THE CHOIR OF EIGHTEEN.'"))
    E.append(_sign('Mosaic I: The Blight', (12, 6),
                   "GOLD MOSAIC I: Grey fields under a silent sky, and a king forging a golden chain to drag the two weathers down."))
    E.append(_sign('Mosaic II: The Breaking', (22, 6),
                   "GOLD MOSAIC II: Eighteen white-robed Choir singers raising one chord until the golden chain shatters — and the city sinks beneath green water."))
    E.append(_sign('Mosaic III: Princess Maren', (4, 20),
                   "WEST TRANSEPT MOSAIC: A young princess in a torn crown lifting a colorless splinter from the wreck of a golden hand."))
    E.append(_sign('Mosaic IV: The Unbound', (30, 20),
                   "EAST TRANSEPT MOSAIC: 'No crown may bind what broke itself to set the land free.' (Half-submerged beneath centuries of sump salt.)"))

    E.append(_make_npc('Cathedral Archivist', (15, 13), 'trainer_LANTERN_ACOLYTE', 'right', [
        "Archivist: Look across the flooded side aisles — you're standing in the upper nave of old Aurelia's cathedral. The crypts below are still underwater.",
        "Archivist: Sahar Ostrand spent three nights copying those golden altar mosaics before heading down to Edda's dive barge.",
    ]))
    E.append(_make_npc('Quiet Mourner', (19, 25), 'NPC 14', 'up', [
        "Mourner: Even half-drowned, the gold catches every lantern flame. Forty-one candles lit for forty-one names.",
    ]))

    E.append(_visible_item((4, 14), 'MAGICALSEED', 'Item 429 MagicalSeed'))
    E.append(_visible_item((30, 14), 'MAXREVIVE', 'Item 429 MaxRevive'))

    _put_manor_rug(m, 'R', 16, 13, 18, 30)
    _put_manor_prop(m, 'mn_window', 11, 2, solid=True)
    _put_manor_prop(m, 'mn_window', 17, 2, solid=True)
    _put_manor_prop(m, 'mn_window', 23, 2, solid=True)
    _put_manor_prop(m, 'mn_statue', 12, 5, solid=True)
    _put_manor_prop(m, 'mn_statue', 22, 5, solid=True)
    _put_manor_prop(m, 'mn_plinth', 17, 5, solid=True)
    _put_manor_prop(m, 'mn_plinth', 4, 20, solid=True)
    _put_manor_prop(m, 'mn_plinth', 30, 20, solid=True)
    _put_manor_prop(m, 'mn_bench', 8, 29, solid=True)
    _put_manor_prop(m, 'mn_bench', 25, 29, solid=True)
    _put_manor_prop(m, 'mn_candelabra', 14, 5, solid=True)
    _put_manor_prop(m, 'mn_candelabra', 20, 5, solid=True)
    _put_manor_prop(m, 'mn_candelabra', 14, 15, solid=True)
    _put_manor_prop(m, 'mn_candelabra', 20, 15, solid=True)
    _put_manor_prop(m, 'mn_candelabra', 14, 26, solid=True)
    _put_manor_prop(m, 'mn_candelabra', 20, 26, solid=True)
    _put_manor_prop(m, 'mn_chandelier', 16, 16, solid=False)
    _put_manor_prop(m, 'mn_chandelier', 16, 23, solid=False)

    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    for y, x in np.argwhere(flood):
        Lr[0, y, x] = 96 if deep[y, x] else 48
        Lr[1, y, x] = 0
        Lr[2, y, x] = 0
    _fix_autotiles_single_layer(Lr)
    for y, x in np.argwhere(flood):
        Lr[0, y, x] = 96 if deep[y, x] else 48

    ev_pts = [tuple(e['at']) for e in E]
    PG.guard(Lr, TID_MANOR, ev_pts + [(17, 30), (17, 6)], 'Map 429 Drowned Cathedral of Aurel')
    _verify_map_strict(
        Lr, TID_MANOR, E, start=(17, 30), label='Map 429 Drowned Cathedral of Aurel (35x33)',
        must_be_clear=[(17, 30), (17, 20), (17, 6), (5, 20), (29, 20)],
    )

    _write_spec(429, Lr, {
        'id': 429,
        'name': 'Drowned Cathedral of Aurel',
        'parent': 420,
        'bgm': 'Radio - Lullaby',
        'field': 'HOLLOW_CATHEDRAL',
        'map_audio': {'bgm': 'Town - Antumbra', 'bgs': 'Drip - Nadir', 'bgs_volume': 35, 'rain': False},
        'tone': [-22, -18, 16, 12],
        'metadata': {'Name': 'Drowned Cathedral of Aurel', 'SnapEdges': True, 'MapPosition': UND_POS, 'BattleBack': 'indoor3'},
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }, '429_drowned_cathedral.yaml', '# GENERATED by mapgen/layouts/underveil_town.py (Act IV Batch 4D): 429 Drowned Cathedral of Aurel (35x33).\n')
    return Lr


def main():
    print('=== Act IV Batch 4D: Building Underveil Grand v2 & Districts (9 Maps: 420..427, 429) ===')
    build_420()
    build_421()
    build_422()
    build_423()
    build_424()
    build_425()
    build_426()
    build_427()
    build_429()
    print('=== Underveil Grand v2 & Districts (420..427, 429) COMPLETE! ===')


if __name__ == '__main__':
    main()
