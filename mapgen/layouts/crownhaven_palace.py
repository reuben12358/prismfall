#!/usr/bin/env python3
"""mapgen/layouts/crownhaven_palace.py — Act V Batch 5C-1 (Part B): Basilica of First Light, Crypts & Accord Palace
(5 Maps: 484, 485, 486, 487, 488).

Companion module `mapgen/layouts/crownhaven_capital.py` builds the 5 Crownhaven exterior & PC maps (480, 481, 482, 483, 489).

Native Prismfall v2 Sovereign Basilica & Accord Palace Architecture:
  - 484 Basilica of First Light (39x41, TS 59 PF Rejuv Manor, [:HOLLOW_CATHEDRAL, 2])
      * Grand vaulted ivory-marble cathedral (`Pal Y` white marble + gold trim, `Pal G` stained-glass apse):
        18 tall stained-glass windows round a central clear glass oculus (`mn_oculus`), elevated High Altar of First
        Light, Choir loft with grand piano & golden harps, West Vestry stair descending to 485 Basilica Crypts,
        East Candlelit Side Chapel hosting Morwen's Echo conditional exhibition (`Prismfall::Festival.exhibition(:MORWEN)`),
        live Grounds Ladder Cantor Anselm (`pf_ladder(:CANTOR)`), clean interior `depthkit.py` wall-base AO shadows.
  - 485 Basilica Crypts (37x35, TS 59 PF Rejuv Manor, :HOLLOW_CATHEDRAL)
      * Atmospheric subterranean necropolis beneath the Basilica (`cvS`/`cvT` ancient carved stone walls, cool dark
        slate flagstones `T_f0..3`, underground `Cave Pool` sanctuary spring):
        Tomb of Princess Maren (First Sovereign, AF 0), Sarcophagi of the Ten Bearers & Old Wardens, AF 290 Glassfall
        Sealed Archive plaque (`S628`), eternal crypt braziers (`fw_brazier`), collectibles (`SPELLTAG`, `DAWNSTONE`,
        `DUSKSTONE`, hidden `MAXREVIVE`), clean interior `depthkit.py` wall-base AO shadows.
  - 486 Accord Palace - Court of Wardens (54x44, TS 55 PF Rejuv City, :GRAND_STAGE, biome: city, rubric: true)
      * Sunlit 2-tier imperial courtyard on Crownhaven's inner caldera crown (5-row `lmw5_ch` white marble cliffs,
        ZERO outdoor `depthkit.py` cast-shadow strips!):
        - Tier 3 Palace Terrace: Central Accord Palace Bronze Portal (`lb_council` -> guarded 492 Entrance Hall),
          West Wing Portal (`lb_gate` -> C486_THRONE -> 487 Sovereign's Throne Room), East Wing Portal (`lb_gate` ->
          C486_GALLERY -> 488 Gallery of Plates), Corvin's Warning at the Sanctum Colonnade (V141 6->7), and
          "Little Owl" (`:sq_little_owl`, V141 10->11)!
        - Tier 2 Courtyard: 18-Seat Accord Pavilion (`lm_sun` sunburst mosaic + diplomatic benches & banners),
          Day 5 Morning Comedy Scene "The Good Tea" (Larch, Brann & Valen), live Grounds Ladder Wardguard Aldous
          (`pf_ladder(:WARDGUARD)`), visiting Kings & Delegates, South Gate <-> 483 Basilica Close!
  - 487 Accord Palace - Sovereign's Throne Room (33x35, TS 59 PF Rejuv Manor, :GRAND_STAGE)
      * Majestic crimson-damask & ivory-marble throne hall (`Pal H` royal crimson damask + `Pal Y` ivory marble dais
        & East Private Sanctum Alcove):
        - Elevated Sovereign's Dais & Accord Festival Host Court + Ruin Route Aurelius mirror confrontation!
        - East Sovereign's Sanctum Alcove (camp bed, three-letter desk, eastern window with Zygarde Cell & post-Interlude
          Glassfall Sliver `S624`): Key Event 2 Valen's Audience (`:ch20_audience`, S158, V141 9->10, + `GO_EARLY_CROWN`!),
          and Interlude V "The Last Night" (`pf_interlude_start(5)` -> 3 letters -> Zygarde Cell -> `pf_interlude_end`,
          V141 11->12!), clean interior `depthkit.py` wall-base AO shadows!
  - 488 Accord Palace - Gallery of Plates (49x23, TS 59 PF Rejuv Manor, :GRAND_STAGE)
      * Panoramic ivory-marble imperial museum hall displaying ALL 18 Elemental Plate Plinths (Blank through Draco,
        9 north + 9 south) with individual Accord history & Imprint lore plaques + central Legend Plate Vitrine,
        bidirectional doors to 486 Court of Wardens (south) & 487 Throne Room (west), clean interior `depthkit.py`
        wall-base AO shadows!

Run:
    /usr/bin/python3 -I mapgen/layouts/crownhaven_palace.py
"""
import os
import random
import sys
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
import depthkit as DK

# Reuse verified helpers & constants from crownhaven_capital.py
import crownhaven_capital as CC

RAW_DIR = CC.RAW_DIR
SPEC_DIR = CC.SPEC_DIR
TID_CITY = CC.TID_CITY
TID_MANOR = 59
CH_POS = CC.CH_POS

S_CH20_CEREMONY = CC.S_CH20_CEREMONY
S_CH20_AUDIENCE = CC.S_CH20_AUDIENCE
S_CH21_FINALE = CC.S_CH21_FINALE
S_POSTGAME = CC.S_POSTGAME
S_RUIN_ROUTE = CC.S_RUIN_ROUTE
S_CORVIN_FREED = CC.S_CORVIN_FREED
S_ILSA_RECONCILED = CC.S_ILSA_RECONCILED
S_GOOD_TEA_DONE = CC.S_GOOD_TEA_DONE
S_MORWEN_ECHO_DONE = CC.S_MORWEN_ECHO_DONE
S_SLIVER_SANCTUM = CC.S_SLIVER_SANCTUM
S_CRYPT_SEAL_READ = CC.S_CRYPT_SEAL_READ


# =================================================================================================
# Shared TS 59 Sovereign Basilica / Accord Palace / Crypt Interior Builder
# =================================================================================================
class CrownhavenHall(Manor):
    """TS 59 Sovereign Basilica, Accord Palace & Basilica Crypt builder with custom marble/slate floors,
    gold inlays, carpet layering, and clean interior wall-base AO shadows."""

    def __init__(self, W, H, seed, wall_pal='Y', floor_pal='Y', kit_default='cvF', tid=TID_MANOR, pool='Cave Pool'):
        Cave.__init__(self, W, H, 'F', seed, pool=pool, tid=tid)
        self.kit = {'default': kit_default, TER: 'cvB'}
        self.STAIRS = tuple(P1('mn_stair_' + k) for k in 'lmr')
        self.rooms = [(0, 0, W - 1, H - 1, wall_pal, floor_pal)]
        self.late = []
        self.floor_overrides = []
        self.inlay_boxes = []
        self.inlay_lines = []
        self.sun_mosaics = []

    def floor_zone(self, x0, y0, x1, y1, style='plaza'):
        self.floor_overrides.append((x0, y0, x1, y1, style))

    def gold_inlay(self, x0, y0, x1, y1):
        self.inlay_boxes.append((x0, y0, x1, y1))

    def gold_line(self, pts, kind='v'):
        self.inlay_lines.append((list(pts), kind))

    def sun_mosaic(self, x, y):
        self.sun_mosaics.append((x, y))

    def _apply_custom_floors(self):
        L = self.L
        plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
        pave = [P1('lm_pave%d' % i) for i in range(8)]
        low = [P1('lm_low%d' % i) for i in range(4)]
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
                    elif style == 'honey':
                        L[0, y, x] = P1('P_f%d' % ((x + y) % 4))
                    elif style == 'slate':
                        L[0, y, x] = P1('T_f%d' % ((x * 3 + y * 5) % 4))
                    elif style == 'obsidian':
                        L[0, y, x] = P1('Z_f%d' % ((x * 3 + y * 5) % 4))
                    elif style == 'teal':
                        L[0, y, x] = P1('Y_f%d' % ((x + y) % 4))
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
    """Clean TS 59 interior wall-base AO using depthkit's verified soft AO tile (24033)
    ONLY on walkable floor tiles directly south of solid north walls — ZERO passability regressions!"""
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
            # Only directly south of structural wall bases (not standalone chairs/props with empty L1 above)
            if int(Lr[1, y - 1, x]) == 0:
                continue
            if int(Lr[1, y, x]) == 0:
                Lr[1, y, x] = DK.SHAD_AO_SOFT
                placed += 1
            elif int(Lr[2, y, x]) == 0:
                # Only if L1 is a flat floor/rug (pri==0, pas==0)
                t1 = int(Lr[1, y, x])
                if (ts['passages'][t1] & 0x0f) == 0 and ts['priorities'][t1] == 0:
                    Lr[2, y, x] = DK.SHAD_AO_SOFT
                    placed += 1
    after = DK.passability_map(Lr, tid)
    assert np.array_equal(before, after), 'interior wall-base AO changed passability!'
    return placed


# =================================================================================================
# 6. MAP 484 — BASILICA OF FIRST LIGHT (39x41, TS 59 PF Rejuv Manor, [:HOLLOW_CATHEDRAL, 2])
# =================================================================================================
def build_484():
    W, H = 39, 41
    m = CrownhavenHall(W, H, seed=484, wall_pal='Y', floor_pal='Y')
    R_box = m.room_box

    # Grand Cathedral Cruciform Floorplan:
    # - Elevated North Sanctuary & High Altar of First Light (TER, Pal G stained glass clerestory!)
    R_box(12, 3, 26, 12, TER, 'G', 'Y')
    # - Central Grand Nave (FLOOR, luminous ivory-marble Pal Y!)
    R_box(10, 13, 28, 35, FLOOR, 'Y', 'Y')
    # - West Transept & Vestry Crypt Stair Alcove (FLOOR, warm Pal Y -> 485 Crypts!)
    R_box(3, 14, 9, 25, FLOOR, 'Y', 'H')
    # - East Transept & Candlelit Chapel of Morwen's Echo (FLOOR, solemn crimson-gold Pal H!)
    R_box(29, 14, 35, 25, FLOOR, 'H', 'H')
    # - South Vestibule & Grand Nave Portal -> 483 Basilica Close
    R_box(14, 36, 24, 38, FLOOR, 'Y', 'Y')
    m.box(18, 39, 20, 40, FLOOR)

    # Wide Ceremonial Marble Steps up to High Altar Sanctuary
    m.stairs(17, 12, w=5, n=3, c='.')
    m.plan_cliffs(rows=3)

    # Luminous Marble Nave, Warm Walnut Transepts & Gold Processional Inlays
    m.floor_zone(12, 3, 26, 12, 'plaza')      # High Altar Sanctuary: gleaming white marble
    m.floor_zone(10, 13, 28, 38, 'plaza')     # Central Nave & Vestibule: gleaming white marble
    m.floor_zone(18, 39, 20, 40, 'plaza')     # Portal threshold
    m.floor_zone(3, 14, 9, 25, 'pave')        # West Vestry: warm ashlar stone
    m.floor_zone(29, 14, 35, 25, 'walnut')    # East Memorial Chapel: solemn dark walnut

    m.gold_inlay(14, 5, 24, 11)               # High Altar Sanctuary golden border
    m.gold_inlay(12, 16, 26, 34)              # Nave colonnade golden border
    m.gold_line([(17, y) for y in range(16, 36)], kind='v')
    m.gold_line([(21, y) for y in range(16, 36)], kind='v')
    m.sun_mosaic(17, 6)                       # Sunburst beneath High Altar of First Light!
    m.sun_mosaic(17, 23)                      # Central Nave Prism Medallion!

    # Royal Crimson & Sapphire Sanctuary Carpets
    m.rug('B', 15, 7, 23, 10, medallion=False)
    m.rug('R', 18, 16, 20, 38, medallion=False)
    m.rug('R', 31, 18, 34, 22, medallion=True)

    # 18 Stained-Glass Windows Round a Central Clear Oculus (`mn_oculus`)!
    # North Apse: Central Oculus (18..19, 3) + 6 North Sanctuary Windows + 6 West/East Nave Clerestory + 6 Transept Windows = 18!
    m.on('mn_oculus', 18, 3)
    for wx in (13, 15, 17, 21, 23, 25):
        m.on('mn_window', wx, 2)
    for wx in (4, 6, 8):
        m.on('mn_window', wx, 13)
    for wx in (30, 32, 34):
        m.on('mn_window', wx, 13)
    for wx in (11, 13, 25, 27):
        m.on('mn_window', wx, 12)
    for wx in (15, 23):
        m.on('mn_window', wx, 35)

    # High Altar of First Light, Choir Loft, Pipe Organ/Piano, Harps & Nave Colonnade
    m.on('lm_cradle_plate', 19, 6)            # High Altar Reliquary Pedestal (solid 1x2 at (19, 6..7)!)
    m.on('mn_candelabra', 16, 5)
    m.on('mn_candelabra', 22, 5)
    m.on('mn_statue', 13, 5)
    m.on('mn_statue', 25, 5)
    m.on('mn_piano', 13, 8)                   # Choir Loft Grand Piano
    m.on('mn_harp', 24, 8)                    # Choir Loft Golden Harp
    m.on('mn_harp', 25, 8)

    # Twin Grand Chandeliers overhead in the Nave (walk-under!)
    m.on('mn_chandelier', 18, 19)
    m.on('mn_chandelier', 18, 29)

    # Nave Colonnade Pillars (`nr_col`), Candelabras & Cathedral Pews (`mn_bench`)
    for py in (17, 21, 25, 29, 33):
        m.on('nr_col', 12, py)
        m.on('nr_col', 26, py)
    for py in (18, 22, 26, 30):
        m.on('mn_bench', 14, py)
        m.on('mn_bench', 23, py)
    for py in (19, 27, 33):
        m.on('mn_candelabra', 11, py)
        m.on('mn_candelabra', 27, py)

    # West Vestry: Crypt Descending Staircase (`mn_stair_l/m/r` at (5..7, 15)) + Archive Bookcases
    for dx, k in enumerate('lmr'):
        m.late.append((1, 5 + dx, 15, P1('mn_stair_' + k)))
    m.on('mn_books2', 3, 18)
    m.on('mn_books2', 3, 21)
    m.on('mn_clock', 8, 16)
    m.on('mn_candelabra', 4, 16)
    m.on('mn_candelabra', 8, 23)

    # East Memorial Chapel (Morwen's Echo): Hollow Cathedral Lantern Altar & Pews
    m.on('mn_plinth', 32, 16)                 # Hollow Cathedral Lantern Pedestal
    m.on('mn_candelabra', 30, 16)
    m.on('mn_candelabra', 34, 16)
    m.on('mn_statue', 30, 23)
    m.on('mn_statue', 34, 23)
    m.on('mn_bench', 31, 23)

    # South Vestibule Dressings
    m.on('mn_statue', 15, 36)
    m.on('mn_statue', 23, 36)
    m.on('mn_palm', 14, 37)
    m.on('mn_palm', 24, 37)
    m.late.append((1, 18, 39, P1('mn_mat')))
    m.late.append((1, 19, 39, P1('mn_mat')))

    E = []
    # Bidirectional South Nave Doors -> 483 Basilica Close (link C483_BASILICA)
    for idx, ex in enumerate((18, 19, 20)):
        E.append({
            'type': 'exit', 'name': f'Exit Basilica {idx + 1}', 'at': [ex, 39],
            'link': 'C483_BASILICA', 'arrive': [19, 38, 'up'],
        })
    # Bidirectional West Vestry Stair -> 485 Basilica Crypts
    E.append({
        'type': 'warp', 'name': 'To Basilica Crypts', 'at': [6, 15],
        'to': {'map': 485, 'x': 18, 'y': 6, 'dir': 'down'}, 'se': 'Door enter',
    })

    # High Altar of First Light Plaque (on solid pedestal (19, 7) -> 0 over_trigger!)
    altar_rb = (
        'if $game_switches[160]\n'
        '  pbMessage(_INTL("THE HIGH ALTAR OF FIRST LIGHT — Above the altar, clear morning sunlight pours straight through the central unstained pane."))\n'
        '  pbMessage(_INTL("Engraved freshly in gold leaf beneath the old inscription: \\"Not chained, not broken, not bought, not crowned: given back, as a gift is found.\\""))\n'
        'else\n'
        '  pbMessage(_INTL("THE HIGH ALTAR OF FIRST LIGHT — Eighteen stained-glass windows ring a single clear pane in the apse above."))\n'
        '  pbMessage(_INTL("Inscription: \\"Eighteen colours divide the sky; one clear glass lets it come home.\\""))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'High Altar of First Light', 'at': [19, 7],
        'pages': [{'trigger': 'action', 'commands': [{'script': altar_rb}]}],
    })

    # East Side Chapel: Morwen's Echo Conditional Exhibition (`Prismfall::Festival.exhibition(:MORWEN, force: true)`)!
    morwen_rb = (
        'if $game_switches[626]\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,neutral]Ysolde: The Hollow Cathedral\'s lantern burns softly. She saw what she bought, little one — and she was proud of you."))\n'
        'elsif (pf_cond("flag(:KESTREL_YSOLDE_RECONCILED) && choice(:ch15_kestrel) == :resolve") rescue false) || $game_switches[158] || $game_switches[160]\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,neutral]Ysolde: (She lights the Hollow Cathedral\'s lantern upon the chapel plinth. A faint violet warmth fills the quiet alcove.)"))\n'
        '  pbMessage(_INTL("Through the lantern\'s glass steps a translucent woman in an old Warden\'s coat, almost smiling."))\n'
        '  pbMessage(_INTL("\\\\pf[MORWEN,neutral]Morwen\'s Echo: Little one. Let me see what I bought."))\n'
        '  if pbConfirmMessage(_INTL("Accept Morwen\'s gentle exhibition battle?"))\n'
        '    won = (Prismfall::Festival.exhibition(:MORWEN, force: true) rescue false)\n'
        '    if won\n'
        '      pbMessage(_INTL("\\\\pf[MORWEN,happy]Morwen\'s Echo: (Fading gently back into warm lantern light.) Good value. Tell him I said so."))\n'
        '      $game_switches[626] = true\n'
        '    else\n'
        '      pbMessage(_INTL("\\\\pf[MORWEN,neutral]Morwen\'s Echo: Rest a moment, little one. The lantern will wait for you."))\n'
        '    end\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,neutral]Ysolde: I keep a quiet vigil in this chapel between Festival rounds. Once midnight falls after the Sovereign\'s audience, some echoes are willing to speak."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Ysolde Chapel', 'at': [32, 18],
        'pages': [{'graphic': {'sprite': 'YSOLDE', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': morwen_rb}]}],
    })
    E.append({
        'type': 'event', 'name': 'Morwen Echo Lantern', 'at': [32, 16],
        'pages': [{'trigger': 'action', 'commands': [
            "An antique silver lantern from Gravenmoor's Hollow Cathedral rests on the chapel plinth. Its wick hums warmly in the stillness.",
        ]}],
    })

    # Live Grounds Ladder Rung #12 — Cantor Anselm (`pf_ladder(:CANTOR)` on `[:HOLLOW_CATHEDRAL, 2]`!)
    anselm_rb = (
        'if defined?(pf_ladder)\n'
        '  if pf_ladder_beaten?(:CANTOR)\n'
        '    pbMessage(_INTL("Cantor Anselm: Your team resonates cleaner than the great nave pipe organ! The Choir remembers every note of our match."))\n'
        '  elsif pbConfirmMessage(_INTL("Cantor Anselm: I hold the twelfth rung of the Festival Grounds Ladder here in the consecrated Basilica. Shall we test your harmony?"))\n'
        '    pf_ladder(:CANTOR)\n'
        '  else\n'
        '    pbMessage(_INTL("Cantor Anselm: Whenever your team is tuned and ready, the nave welcomes a worthy duel."))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("Cantor Anselm: Eighteen windows, eighteen voices — and one clear pane in the centre for the Unimprinted."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Cantor Anselm', 'at': [19, 25],
        'pages': [{'graphic': {'sprite': 'trainer_CANTOR', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': anselm_rb}]}],
    })

    # Basilica Choir & Vestry NPCs
    E.append(CC._make_npc('Vestry Archivist', (7, 20), 'NPC 14', 'right', [
        "Vestry Archivist: The stairs just behind me descend into the Basilica Crypts — where Princess Maren and the Sovereigns of the first three centuries rest.",
        "Vestry Archivist: Few visitors go down during Festival week. The inscriptions down there tell a quieter story than the Choir's hymns.",
    ]))
    E.append(CC._make_npc('High Choir Cantor', (17, 10), 'trainer_CANTOR', 'down', [
        "High Choir Cantor: For three hundred years we sang only the half-Hymn at every Tuning — because no one remembered the third verse Princess Maren left in Gloaming.",
    ]))
    E.append(CC._make_npc('Basilica Pilgrim', (15, 28), 'NPC 22', 'up', [
        "Pilgrim: Stand in the centre of the nave and look up at the nineteen panes. Eighteen are coloured for the Plates; the middle glass is completely clear.",
    ]))

    # Collectibles
    E.append(CC._visible_item((5, 23), 'LIGHTCLAY', name='Item LightClay'))
    E.append(CC._hidden_item((24, 32), 'SACREDASH', name='Hidden SacredAsh'))

    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR)
    _apply_interior_wall_ao(Lr, TID_MANOR, skip_pts=[(18, 39), (19, 39), (20, 39), (6, 15), (24, 32)])
    Lr[2, 32, 24] = 0

    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E], 'Map 484 Basilica of First Light')
    CC._verify_map_strict(
        Lr, TID_MANOR, E, start=(19, 38), label='484 Basilica of First Light',
        check_rubric=False, outdoor=False,
        must_be_clear=[(19, 38), (18, 39), (19, 39), (20, 39), (6, 15), (6, 16), (19, 8)],
        max_cut_pct=2.0,
    )

    spec = {
        'id': 484,
        'name': 'Basilica of First Light',
        'parent': 480,
        'bgm': 'Hall of Fame',
        'map_audio': {'bgm': 'Town - Crownhaven', 'bgs': ''},
        'tone': [6, 4, 8, 0],
        'metadata': {
            'ShowArea': True,
            'MapPosition': CH_POS,
        },
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }
    CC._write_spec(484, Lr, spec, '484_basilica_of_first_light.yaml',
                   '# GENERATED by mapgen/layouts/crownhaven_palace.py (Batch 5C-1 Grand v2): 484 Basilica of First Light (39x41, TS 59).\n')
    return Lr


# =================================================================================================
# 7. MAP 485 — BASILICA CRYPTS (37x52, TS 59 PF Rejuv Manor, :HOLLOW_CATHEDRAL)
#    Includes hidden Sunken Reflection Vault (Morwen's Vigil, y=37..49) accessed via the
#    secluded stone causeway behind Princess Maren's Tomb — Act V Hidden Kestrel Confrontation!
# =================================================================================================
def build_485():
    W, H = 37, 52
    m = CrownhavenHall(W, H, seed=485, wall_pal='L', floor_pal='T', kit_default='cvL')
    R_box = m.room_box

    # Subterranean Necropolis Architecture (Pal L solemn dark slate-stone masonry!):
    # - North Entry Stair Chamber (TER, ascending back to 484 Vestry!)
    R_box(13, 3, 23, 9, TER, 'L', 'T')
    # - Central Hall of the Ten Sovereigns (FLOOR)
    R_box(10, 10, 26, 23, FLOOR, 'L', 'T')
    # - West Vault of the Old Wardens (FLOOR)
    R_box(3, 13, 9, 22, FLOOR, 'L', 'T')
    # - East Sealed Archive of AF 290 (FLOOR)
    R_box(27, 13, 33, 22, FLOOR, 'L', 'T')
    # - South Sanctuary Tomb of Princess Maren (First Sovereign, AF 0) flanked by underground spring pools
    R_box(9, 24, 27, 32, FLOOR, 'L', 'T')
    # - Hidden Southern Causeway Bridge (y=33..36) slipping behind Maren's Tomb across the spring!
    R_box(9, 32, 27, 36, FLOOR, 'L', 'T')
    # - Secluded Sunken Reflection Vault ("Morwen's Vigil", y=37..49) — wide candlelit subterranean island!
    R_box(5, 37, 31, 49, FLOOR, 'L', 'T')

    # Wide stone stairs descending from Entry Chamber into Hall of Sovereigns
    m.stairs(16, 9, w=5, n=3, c='.')
    m.plan_cliffs(rows=3)

    # Dark Ashlar Slate Floors & Subterranean Marble Sarcophagus Island
    m.floor_zone(13, 3, 23, 9, 'slate')
    m.floor_zone(10, 10, 26, 23, 'slate')
    m.floor_zone(3, 13, 9, 22, 'low')
    m.floor_zone(27, 13, 33, 22, 'low')
    m.floor_zone(9, 24, 27, 36, 'slate')
    m.floor_zone(14, 26, 22, 31, 'pave')       # Princess Maren's Tomb Apron
    m.floor_zone(5, 37, 31, 49, 'slate')       # Hidden Sunken Reflection Vault (dark solemn slate!)

    # Twin Underground Cave Pool Springs flanking Princess Maren's Tomb + Hidden Causeway Water!
    m.cls[26:32, 9:14]  = 'w'
    m.cls[26:32, 23:28] = 'w'
    m.cls[32:37, 9:17]  = 'w'                  # West water flanking hidden 3-wide causeway (x=17..19)
    m.cls[32:37, 20:28] = 'w'                  # East water flanking hidden 3-wide causeway
    # Deep mirror-still subterranean water wrapping ALL sides of the Sunken Reflection Island!
    m.cls[37:50, 5:11]  = 'w'                  # West reflection basin (flush to west stone wall!)
    m.cls[37:50, 26:32] = 'w'                  # East reflection basin (flush to east stone wall!)
    m.cls[47:50, 5:32]  = 'w'                  # South reflection horizon directly behind Morwen's Vigil!
    m.cls[37:39, 11:16] = 'w'                  # NW water inlet carving island silhouette
    m.cls[37:39, 21:26] = 'w'                  # NE water inlet carving island silhouette

    m.gold_inlay(14, 26, 22, 31)
    m.gold_line([(18, y) for y in range(13, 27)], kind='v')
    m.rug('B', 16, 27, 20, 30, medallion=True)

    # Subtle golden ritual ring inlaid into the dark slate sparring court of the Sunken Reflection Vault
    m.gold_inlay(13, 40, 23, 45)
    m.gold_line([(18, y) for y in range(33, 40)], kind='v')

    # Entry Staircase ascending to 484 Basilica of First Light
    for dx, k in enumerate('lmr'):
        m.late.append((1, 17 + dx, 5, P1('mn_stair_' + k)))

    # Carved Sarcophagi (`mn_grave_l`/`mn_grave_r`), Pillars (`nr_col`), Busts, Statues & Eternal Braziers!
    # Hall of Ten Sovereigns: 6 Royal Sarcophagi (3 West, 3 East)
    for sy in (14, 17, 20):
        m.on('mn_grave_l', 12, sy)
        m.on('mn_grave_r', 13, sy)
        m.on('mn_grave_l', 23, sy)
        m.on('mn_grave_r', 24, sy)
    # Princess Maren's Central Sarcophagus & First Sovereign Statue (South Sanctuary!)
    m.on('mn_grave_l', 17, 28)
    m.on('mn_grave_r', 18, 28)
    m.on('mn_statue', 19, 27)
    m.on('mn_candelabra', 15, 27)
    m.on('mn_candelabra', 21, 27)

    # West Vault of the Old Wardens: Sarcophagi, Ruins & Ancient Busts
    m.on('mn_grave_l', 4, 15)
    m.on('mn_grave_r', 5, 15)
    m.on('mn_grave_l', 4, 19)
    m.on('mn_grave_r', 5, 19)
    m.on('mn_bust', 7, 14)
    m.on('nr_ruin', 6, 20)

    # East Sealed Archive of AF 290: Bookcases, Prism Plinth & Ancient Tablet
    m.on('mn_books2', 29, 14)
    m.on('mn_books2', 31, 14)
    m.on('mn_plinth', 31, 18)                 # AF 290 Glassfall Archive Tablet (solid!)
    m.on('mn_bust', 29, 20)
    m.on('mn_candelabra', 32, 18)

    # Stone Colonnade & Eternal Crypt Braziers (`fw_brazier`)
    for px, py in ((11, 12), (25, 12), (11, 22), (25, 22), (14, 5), (22, 5)):
        m.on('nr_col', px, py)
    for bx, by in ((15, 12), (21, 12), (15, 22), (21, 22), (16, 6), (20, 6)):
        m.on('fw_brazier', bx, by)

    # Sunken Reflection Vault (Morwen's Vigil) Architecture & Candlelit Framing:
    # - Four corner monumental colonnade pillars framing the 16x12 viewport cleanly (seated 100% on stone)
    for px, py in ((12, 39), (24, 39), (12, 45), (24, 45)):
        m.on('nr_col', px, py)
    # - Four warm eternal braziers lighting the central reflection sparring court
    for bx, by in ((14, 40), (22, 40), (14, 45), (22, 45)):
        m.on('fw_brazier', bx, by)
    # - Flanking tall candelabras beside the hidden causeway entrance & unmarked vigil stone
    for cx, cy in ((16, 39), (20, 39), (16, 45), (20, 45)):
        m.on('mn_candelabra', cx, cy)
    # - Weathered ancient ruins flanking the outer east/west island rim (exact mirror symmetry around x=18)
    m.on('nr_ruin', 11, 43)
    m.on('nr_ruin', 23, 43)
    # - Morwen Vane's Unmarked Vigil Stone overlooking the southern mirror water (solid!)
    m.on('mn_plinth', 18, 45)

    E = []
    # Bidirectional Entry Stair -> 484 Basilica of First Light
    E.append({
        'type': 'warp', 'name': 'To Basilica Nave', 'at': [18, 5],
        'to': {'map': 484, 'x': 6, 'y': 16, 'dir': 'down'}, 'se': 'Door enter',
    })

    # Tomb of Princess Maren (First Sovereign, AF 0)
    E.append(CC._sign('Tomb of Princess Maren', (17, 28),
                      "TOMB OF PRINCESS MAREN OF AURELIA — FIRST SOVEREIGN (AF 0 – AF 84).\n"
                      "'She broke her father's Gilded Chain, raised the Concordance Ring, and authored the Hymn of Return so one day a bearer might give the sky back freely.'"))
    E.append(CC._sign('Maren Epitaph', (18, 28),
                      "CARVED BENEATH MAREN'S CROWN SEAL:\n"
                      "'The Boon was my bribe to the kings — a reward grand enough that the strongest soul in Velmora would volunteer to carry a weight that shortens every life it touches.'"))

    # Sarcophagi of the Sovereigns & Old Wardens
    E.append(CC._sign('Second Sovereign Tomb', (12, 14),
                      "SOVEREIGN ALDRIC II (AF 84 – AF 142) — 'Bore the Crown six times. His right hand turned to clear prism glass before his fiftieth year.'"))
    E.append(CC._sign('Fifth Sovereign Tomb', (23, 14),
                      "SOVEREIGN SERAPHINA V (AF 190 – AF 238) — 'Sealed the Marrowgate breach in silence and forbade the Choir from singing the third verse until an Unimprinted walked.'"))
    E.append(CC._sign('Ninth Sovereign Tomb', (12, 20),
                      "SOVEREIGN CORRIGAN IX (AF 238 – AF 270) — 'Last Sovereign before Valen. Left one sentence on his stone: Every ten years we buy ten more years of winter.'"))
    E.append(CC._sign('Old Wardens Cenotaph', (4, 15),
                      "CENOTAPH OF THE FIRST EIGHTEEN WARDENS (AF 0) — 'Eighteen hands carried eighteen shards away from drowned Aurelia so no single throne could forge the Chain again.'"))

    # East Sealed Archive of AF 290 (`S628`)
    archive_rb = (
        'pbMessage(_INTL("SEALED ARCHIVE OF AF 290 — GLASSFALL INQUEST RECORD (UNREDACTED):"))\n'
        'pbMessage(_INTL("\\"The Tuning did not fail because Warden Morwen Vane dropped her Plate. The Concordance Ring fractured because the Crown was already cracked, and a five-year-old child stood inside the arc.\\""))\n'
        'pbMessage(_INTL("\\"Morwen stepped between the child and the falling light. Sovereign Valen sealed this ledger under his third Boon so the seven crowns would not tear the Plates from the earth.\\""))\n'
        'if !$game_switches[628]\n'
        '  $game_switches[628] = true\n'
        '  pbMessage(_INTL("(You close the cold silver clasp carefully. Every piece of the last ten years fits together now.)"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'AF 290 Sealed Archive', 'at': [31, 18],
        'pages': [{'trigger': 'action', 'commands': [{'script': archive_rb}]}],
    })

    # Morwen's Unmarked Vigil Stone at the southern rim of the Sunken Reflection Vault
    E.append(CC._sign('Unmarked Vigil Stone', (18, 45),
                      "An unmarked plinth of pale Ferrow granite set quietly beside the reflection spring.\n"
                      "Fresh beeswax has run down one corner—someone has kept a taper lit here long after the Choir sealed the AF 290 records."))

    # Crypt NPCs & Collectibles (Dusk Stone relocated to West Vault [8, 20] so Maren's Tomb & Reflection Vault stay clean!)
    E.append(CC._make_npc('Crypt Keeper', (16, 15), 'NPC 27', 'right', [
        "Crypt Keeper: Every Sovereign before Valen rests down here in cool silence. Look closely at the dates on their stones — the Blessing never gave anyone a long life.",
        "Crypt Keeper: Princess Maren lies at the southern spring. Beyond her tomb lies an old sunken basin where the water never ripples — hardly a soul walks down that causeway anymore.",
    ]))
    E.append(CC._make_npc('Choir Historian', (28, 18), 'trainer_PSYCHIC_F', 'right', [
        "Historian: The Choir's official scrolls say the AF 290 Glassfall was a Warden's fault... yet this sealed plinth in the east vault tells a very different truth.",
    ]))
    E.append(CC._visible_item((7, 17), 'SPELLTAG', name='Item SpellTag'))
    E.append(CC._visible_item((30, 21), 'DAWNSTONE', name='Item DawnStone'))
    E.append(CC._visible_item((8, 20), 'DUSKSTONE', name='Item DuskStone'))
    E.append(CC._hidden_item((21, 19), 'MAXREVIVE', name='Hidden MaxRevive'))

    # Hidden Act V Pre-Festival Kestrel Confrontation in the Sunken Reflection Vault [18, 42]
    kestrel_rb = (
        'kmg = defined?(Prismfall::KestrelMemoryGauntlet) ? Prismfall::KestrelMemoryGauntlet : nil\n'
        'if $game_switches[971]\n'
        '  pbMessage(_INTL("The reflection water lies still beneath the braziers. Beside the unmarked stone rests a single cracked brass clasp—and nothing else."))\n'
        'elsif kmg && kmg.festival_started?\n'
        '  pbMessage(_INTL("The sunken dais is empty. Six faint scorch-rings and a torn strip of Meridian black cloth lie beside the water."))\n'
        'elsif kmg && kmg.eligible_for_secret_fight?(route: :normal)\n'
        '  Prismfall::Portrait.new_conversation if defined?(Prismfall::Portrait) && Prismfall::Portrait.respond_to?(:new_conversation)\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,neutral,,Kestrel Vane]Kestrel: ...Quiet down here, isn\'t it? Half the Choir walks past Maren\'s tomb every week and never once looks past the water."))\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,sad,,Kestrel Vane]Kestrel: You read the sealed ledger in the east vault, didn\'t you? Funny—twelve years I let Voss bolt Meridian\'s iron to my arm thinking my mother dropped her Plate. Turns out she just stepped in front of a five-year-old kid so the light wouldn\'t take us both."))\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,neutral,,Kestrel Vane]Kestrel: Tomorrow the opening bells ring across Crownhaven. Voss wants me standing under his marble banners in black-and-gold like his prize hound. I\'m not giving him that show. The second those horns blow, I\'m done with his dais."))\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,angry,,Kestrel Vane]Kestrel: Before I cut loose from this city... there\'s one unfinished match from Wayfarer Meadow I refuse to leave behind. No crowds, no referees, no Choir watching from the balcony. Just the two of us."))\n'
        '  if pbConfirmMessage(_INTL("Step onto the reflection dais and settle things with Kestrel?"))\n'
        '    kmg.run(route: :normal)\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[KESTREL,neutral,,Kestrel Vane]Kestrel: I\'ll stay by the water until the opening bells sound. Don\'t keep me waiting too long."))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,sad,,Kestrel Vane]Kestrel: Just needed somewhere nobody from Meridian could find me before tomorrow. Leave me with the water a little while."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Ch20: Hidden Crypt Alcove (Kestrel)',
        'at': [18, 42],
        'pages': [
            {
                'trigger': 'action', 'move': 'fixed', 'through': True,
                'commands': [
                    "Cold spring water mirrors the flickering braziers around this sunken island. Faint scorch-rings scar the center stones where someone trained alone.",
                ],
            },
            {
                'cond': {'switch': 970},
                'graphic': {'sprite': 'KESTREL', 'dir': 'down'},
                'trigger': 'action', 'move': 'fixed', 'through': False,
                'commands': [{'script': kestrel_rb}],
            },
            {
                'cond': {'switch': 156},
                'trigger': 'action', 'move': 'fixed', 'through': True,
                'commands': [
                    "The sunken dais is empty. Six faint scorch-rings and a torn strip of Meridian black cloth lie beside the water.",
                ],
            },
            {
                'cond': {'switch': 971},
                'trigger': 'action', 'move': 'fixed', 'through': True,
                'commands': [
                    "The reflection water lies still beneath the braziers. Beside the unmarked stone rests a single cracked brass clasp—and nothing else.",
                ],
            },
        ],
    })

    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR)
    _apply_interior_wall_ao(Lr, TID_MANOR, skip_pts=[(18, 5), (21, 19), (18, 42)])
    Lr[2, 19, 21] = 0

    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E], 'Map 485 Basilica Crypts')
    CC._verify_map_strict(
        Lr, TID_MANOR, E, start=(18, 6), label='485 Basilica Crypts',
        check_rubric=False, outdoor=False,
        must_be_clear=[(18, 5), (18, 6), (18, 12), (18, 25), (18, 34), (18, 41), (18, 42), (17, 42), (19, 42)],
        max_cut_pct=2.0,
    )

    spec = {
        'id': 485,
        'name': 'Basilica Crypts',
        'parent': 480,
        'bgm': 'Cave',
        'map_audio': {'bgm': 'Dungeon - Ruins', 'bgs': ''},
        'tone': [-18, -16, -4, 18],
        'metadata': {
            'ShowArea': True,
            'MapPosition': CH_POS,
        },
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }
    CC._write_spec(485, Lr, spec, '485_basilica_crypts.yaml',
                   '# GENERATED by mapgen/layouts/crownhaven_palace.py (Batch 5C-1 Grand v2 + Act V Hidden Sunken Reflection Vault): 485 Basilica Crypts (37x52, TS 59).\n')
    return Lr


# =================================================================================================
# 8. MAP 486 — ACCORD PALACE - COURT OF WARDENS (54x44, TS 55, :GRAND_STAGE, OUTDOOR -> ZERO SHADOWS!)
# =================================================================================================
def build_486():
    W, H = 54, 44
    r, m = CC._new_imperial_map(486, W, H, tid=TID_CITY, kit_rows=5)

    # ---- 1. Sculpt 2-Tier Sunlit Imperial Palace Courtyard on Caldera Crown (5-Row Marble Cliffs) ----
    m.ht[:, :] = 4  # Outer palace curtain walls & caldera cliffs

    # Tier 3 — Upper Accord Palace Facade & Flanking Royal Wings (ht=3, lip y=20 -> drop y=20..24)
    m.ht[3:21, 5:49] = 3

    # Tier 2 — Lower Court of Wardens Courtyard & 18-Seat Accord Pavilion (ht=2)
    m.ht[21:42, 5:49] = 2
    m.ht[40:44, 23:31] = 2     # South Courtyard Gate <-> 483 Basilica Close!

    # Three Grand 5-Row Imperial Marble Staircases Linking Courtyard <-> Palace Facade Terrace (centered on lb_council door x=27!)
    m.stairs(25, 20, w=5, n=5, c='u')   # Central Grand Palace Stair (x=25..29, cx=27.0!)
    m.stairs(10, 20, w=4, n=5, c='u')   # West Throne Wing Stair
    m.stairs(40, 20, w=4, n=5, c='u')   # East Plate Gallery Stair

    m.plan_cliffs(rows=5)

    # Twin Royal Courtyard Reflecting Pools
    pool_mask = np.zeros((H, W), dtype=bool)
    pool_mask[27:33, 7:13] = True
    pool_mask[27:33, 41:47] = True

    E = []
    sign_bases = []

    # ---- 2. Grand Accord Palace Facade & Flanking Wings ----
    # (a) Centerpiece: Accord Palace Entrance Hall (`lb_council` 12x6 at (21, 5) -> door (27, 10) -> guarded 492!)
    CC._place_bldg(r, 'lb_council', 21, 5)
    E.append({
        'type': 'event', 'name': 'Accord Palace Entrance Hall', 'at': [27, 10],
        'pages': [{
            'trigger': 'touch',
            'commands': CC._guarded_transfer(
                492, 12, 17, 'up',
                "Palace Chamberlain: The Central Entrance Hall is being prepared for the royal banquet. Use the West Wing portal for the Sovereign's Throne Room, or the East Wing portal for the Gallery of Plates!",
            ),
        }],
    })
    CC._place_prop(r, 'gt_tower', 18, 6, solid=True)
    CC._place_prop(r, 'gt_tower', 33, 6, solid=True)

    # (b) West Palace Wing Portal -> 487 Sovereign's Throne Room (`lb_gate` 8x5 at (7, 13) -> door (11, 17) -> C486_THRONE!)
    ev_throne, th_door = CC._place_bldg(
        r, 'lb_gate', 7, 13,
        door_link='C486_THRONE',
        door_name="Sovereign's Throne Room Wing",
    )
    assert th_door == (11, 17), f'Unexpected 486 Throne Wing door: {th_door}'
    E.append(ev_throne)

    # (c) East Palace Wing Portal -> 488 Gallery of Plates (`lb_gate` 8x5 at (39, 13) -> door (43, 17) -> C486_GALLERY!)
    ev_gal, gal_door = CC._place_bldg(
        r, 'lb_gate', 39, 13,
        door_link='C486_GALLERY',
        door_name='Gallery of Plates Wing',
    )
    assert gal_door == (43, 17), f'Unexpected 486 Gallery Wing door: {gal_door}'
    E.append(ev_gal)

    # (d) Courtyard 18-Seat Accord Pavilion (Benches, Banners, Statues & Fountains symmetrically locked on cx=27.0!)
    CC._place_prop(r, 'lm_statue', 22, 13, solid=True)
    CC._place_prop(r, 'lm_statue', 31, 13, solid=True)
    CC._place_prop(r, 'pf_fountain', 14, 34, solid=True)
    CC._place_prop(r, 'pf_fountain', 35, 34, solid=True)
    # 18-Seat Accord Pavilion Marble Benches ringing the central sunburst (25..29, 28..32)!
    for bx, by in ((20, 27), (20, 30), (20, 33), (33, 27), (33, 30), (33, 33), (23, 35), (30, 35)):
        CC._place_prop(r, 'lm_bench', bx, by, solid=True)
    for lx, ly in ((18, 25), (36, 25), (18, 33), (36, 33)):
        CC._place_prop(r, 'lm_bannerlamp_w' if lx < 27 else 'lm_bannerlamp', lx, ly, solid=True)
    CC._place_prop(r, 'lm_arclamp', 21, 38, solid=True)
    CC._place_prop(r, 'lm_arclamp', 33, 38, solid=True)
    CC._place_prop(r, 'nt_blossom', 6, 4, solid=True)
    CC._place_prop(r, 'nt_blossom', 44, 4, solid=True)
    CC._place_prop(r, 'nt_tree_pink', 7, 35, solid=True)
    CC._place_prop(r, 'nt_blossom', 43, 35, solid=True)
    CC._place_prop(r, 'pf_planter0', 15, 16, solid=True)
    CC._place_prop(r, 'pf_planter1', 38, 16, solid=True)
    for rx, ry in ((1, 8), (1, 24), (1, 36), (50, 8), (50, 24), (50, 36)):
        CC._place_prop(r, 'nt_blossom' if (rx + ry) % 2 == 0 else 'nt_tree_pink', rx, ry, solid=True)

    CC._place_rail_row(r, 15, 24, 19)
    CC._place_rail_row(r, 30, 39, 19)

    CC._place_signpost(
        r, E, sign_bases, 'Court of Wardens Plaque', 22, 39,
        "ACCORD PALACE — COURT OF WARDENS.\nWest Wing: Sovereign's Throne Room & Sanctum  |  East Wing: Gallery of Plates  |  Center: Palace Entrance Hall.",
    )
    CC._place_signpost(
        r, E, sign_bases, 'Accord Pavilion Plaque', 27, 25,
        "THE EIGHTEEN-SEAT ACCORD PAVILION — Where all eighteen Wardens convene beneath the open caldera sky before each Tuning.",
    )

    # ---- 3. Paint Value-Separated Imperial Courtyard Ground, Sunburst & Inlays ----
    m.paint()
    CC._paint_tier_ground(r, 4, [P1('T_f0'), P1('T_f1'), P1('T_f2')], seed=1)
    CC._paint_tier_ground(r, 3, [P1('lm_plaza0'), P1('lm_plaza1')], seed=2)
    CC._paint_tier_ground(r, 2, [P1('lm_pave0'), P1('lm_pave1'), P1('lm_pave2'), P1('lm_pave3')], seed=3)
    CC._paint_tile_rect(r, 19, 26, 35, 36, [P1('lm_plaza0'), P1('lm_plaza1')], seed=9)

    CC._paint_water_mask(r, pool_mask, auto_name='Ocean', cls_char='w')
    CC._frame_water_coping(r, pool_mask)

    CC._place_sun_mosaic(r, 25, 28)   # Center of 18-Seat Accord Pavilion (25..29, cx=27.0!)
    CC._place_sun_mosaic(r, 25, 13)   # Upper Palace Terrace Sunburst (25..29, cx=27.0!)
    CC._place_inlay_rect(r, 19, 26, 35, 36)
    CC._place_inlay_rect(r, 18, 11, 36, 18)
    CC._place_carpet_runner(r, 25, 36, 29, 41, kind='lm')

    # ---- 4. Bidirectional South Gate Warp -> 483 Basilica Close ----
    for idx, wx in enumerate(range(25, 29)):
        E.append({
            'type': 'warp', 'name': f'To Basilica Close {idx + 1}', 'at': [wx, 42],
            'to': {'map': 483, 'x': 11, 'y': 27, 'dir': 'down'}, 'se': 'Door enter',
        })

    # ---- 5. Canonical Ch20 Events: "The Good Tea", Corvin's Warning, "Little Owl", Wardguard Aldous! ----
    # (a) Day 5 Morning Comedy Scene — "The Good Tea" (15_COMEDY.md verbatim: Larch, Brann & Valen!)
    tea_rb = (
        'if $game_switches[625]\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,happy]Professor Larch: Thirty years of people calling my kelp tea a crime against botany, and the Sovereign himself liked it. I\'m framing the cup."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,neutral]Professor Larch: Sovereign. I brought — it\'s nothing. It\'s tea."))\n'
        '  pbMessage(_INTL("\\\\pf[BRANN,panic]Brann: (Mouthing frantically behind her.) Don\'t."))\n'
        '  pbMessage(_INTL("Sovereign Valen lifts the steaming kelp cup and drinks the entire thing without blinking."))\n'
        '  pbMessage(_INTL("\\\\pf[VALEN,happy]Sovereign Valen: That\'s rather good."))\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,shocked]Professor Larch: ..."))\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,crying]Professor Larch: Thirty years. THIRTY YEARS I have made that tea."))\n'
        '  pbMessage(_INTL("\\\\pf[BRANN,crying]Brann: He\'s dying, Imelda, his tongue\'s gone —"))\n'
        '  pbMessage(_INTL("\\\\pf[VALEN,deadpan]Sovereign Valen: My tongue is fine, Brann. It tastes like the sea. I was born by the sea."))\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,crying]Professor Larch: I\'m not crying. It\'s the —"))\n'
        '  pbMessage(_INTL("\\\\pf[VALEN,happy]Sovereign Valen: The tea. Yes. It\'s very strong."))\n'
        '  $game_switches[625] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Professor Larch', 'at': [26, 30],
        'pages': [{'graphic': {'sprite': 'LARCH', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': tea_rb}]}],
    })
    E.append(CC._make_npc('Brann', (27, 30), 'BRANN', 'down', [
        "\\pf[BRANN,deadpan]Brann: I've forged iron hot enough to melt granite, kid, and Imelda's kelp tea still scares me more.",
    ]))

    # (b) Day 5 — Corvin's Warning at the Sanctum Colonnade (V141 6 -> 7, branching on S222 CORVIN_FREED!)
    corvin_rb = (
        'if $game_variables[141].to_i >= 7\n'
        '  if $game_switches[222]\n'
        '    pbMessage(_INTL("\\\\pf[CORVIN,neutral]Corvin: He won\'t cancel tomorrow\'s match, no matter what my stethoscope says. Speak to him inside the Throne Room\'s east Sanctum tonight."))\n'
        '  else\n'
        '    pbMessage(_INTL("Sanctum Physician: Sovereign Valen refuses all sedatives. He insists on waiting for you inside the Throne Room\'s east Sanctum."))\n'
        '  end\n'
        'else\n'
        '  if $game_switches[222]\n'
        '    pbMessage(_INTL("Corvin steps out of the Sovereign\'s Wing, mask down, washing his hands in a stone basin as if he\'ll never get them clean."))\n'
        '    pbMessage(_INTL("\\\\pf[CORVIN,neutral]Corvin: I\'ve been treating Valen. Privately. Don\'t tell the Accord — they think he\'s resting."))\n'
        '    pbMessage(_INTL("\\\\pf[CORVIN,sad]Corvin: He has weeks. Maybe. He\'s holding the Plates quiet right now, with his body, every hour since the ceremony. He\'ll fight you tomorrow on what\'s left."))\n'
        '  else\n'
        '    pbMessage(_INTL("A pale Sanctum physician steps out of the Sovereign\'s Wing — Corvin is not here, still locked in a Directorate cell since Cogsworth."))\n'
        '    pbMessage(_INTL("Sanctum Physician: Sovereign Valen has weeks. Maybe. He\'s holding the Plates quiet right now, with his body, every hour since the ceremony. He\'ll fight you tomorrow on what\'s left."))\n'
        '  end\n'
        '  $game_variables[141] = 7 if $game_variables[141].to_i < 7\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Corvin Colonnade', 'at': [14, 18],
        'pages': [
            {'graphic': {'sprite': 'NPC 20', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': corvin_rb}]},
            {'cond': {'switch': S_CORVIN_FREED}, 'graphic': {'sprite': 'CORVIN', 'dir': 'down'},
             'trigger': 'action', 'commands': [{'script': corvin_rb}]},
        ],
    })

    # (c) Day 5 Night — "Little Owl" (`:sq_little_owl`, V141 10 -> 11, outside Sovereign's Wing after Valen's Audience!)
    little_owl_rb = (
        'if (Prismfall::Choices.made?(:sq_little_owl) rescue false)\n'
        '  if $game_switches[227] || (Prismfall::Choices.get(:sq_little_owl) == :reconciled rescue false)\n'
        '    pbMessage(_INTL("\\\\pf[ILSA,neutral]Ilsa: (Her earmuffs hang loosely round her neck.) Thank you for staying in the doorway. Some things are lighter when one other person hears them."))\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[ILSA,sad]Ilsa: (Earmuffs tight over her ears, watching the gilded doors.) Tomorrow ends thirty years of silence one way or another."))\n'
        '  end\n'
        'elsif $game_switches[158] || $game_variables[141].to_i >= 10\n'
        '  can_rec = ($game_switches[175] || (pf_cond("bond(:ILSA) >= 3") rescue true))\n'
        '  if can_rec\n'
        '    pbMessage(_INTL("Ilsa stands outside the Sovereign\'s Wing, her earmuffs clutched in her hands rather than over her ears."))\n'
        '    pbMessage(_INTL("\\\\pf[ILSA,neutral]Ilsa: Stay. Please. I need someone to have heard it."))\n'
        '    pbMessage(_INTL("She walks inside to the camp bed while you hold the door open."))\n'
        '    pbMessage(_INTL("\\\\pf[ILSA,neutral]Ilsa: You chose a country over a daughter. Fine. Then save the country, Father. Don\'t make a child pay for it."))\n'
        '    pbMessage(_INTL("\\\\pf[VALEN,sad]Sovereign Valen: (After a very long silence.) ...Little owl."))\n'
        '    pbMessage(_INTL("Ilsa sits down on the edge of the camp bed beside him. She stays the night."))\n'
        '    pf_choose(:sq_little_owl, :reconciled) if defined?(pf_choose)\n'
        '    $game_switches[227] = true\n'
        '  else\n'
        '    pbMessage(_INTL("Across the colonnade, Ilsa watches the Sovereign\'s door with her earmuffs pulled tight. She does not go in."))\n'
        '    pf_choose(:sq_little_owl, :refused) if defined?(pf_choose)\n'
        '  end\n'
        '  $game_variables[141] = 11 if $game_variables[141].to_i < 11\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[ILSA,neutral]Ilsa: (Adjusting her earmuffs quietly.) Listen to me: if my father summons you tonight, don\'t let him hand you anything. He\'s not thinking — he\'s drowning."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Ilsa Colonnade', 'at': [9, 18],
        'pages': [{'graphic': {'sprite': 'ILSA', 'dir': 'right'}, 'trigger': 'action', 'commands': [{'script': little_owl_rb}]}],
    })

    # (d) Live Grounds Ladder Rung #11 — Wardguard Aldous (`pf_ladder(:WARDGUARD)` on `:GRAND_STAGE`!)
    aldous_rb = (
        'if defined?(pf_ladder)\n'
        '  if pf_ladder_beaten?(:WARDGUARD)\n'
        '    pbMessage(_INTL("Wardguard Aldous: Crisp guard, unshakeable stance! The Accord Pavilion salutes you."))\n'
        '  elsif pbConfirmMessage(_INTL("Wardguard Aldous: Eleventh rung of the Grounds Ladder, sworn to the Accord Pavilion! Care to spar before the Wardens\' seats?"))\n'
        '    pf_ladder(:WARDGUARD)\n'
        '  else\n'
        '    pbMessage(_INTL("Wardguard Aldous: My blade stands ready whenever you wish to climb the Ladder."))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("Wardguard Aldous: All seven delegations convene beneath this courtyard\'s peace."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Wardguard Aldous', 'at': [26, 33],
        'pages': [{'graphic': {'sprite': 'trainer_WARDGUARD', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': aldous_rb}]}],
    })

    # Visiting Rulers in the Courtyard
    E.append(CC._make_npc('Queen Maelis', (17, 29), 'MAELIS', 'right', [
        "\\pf[MAELIS,neutral]Queen Maelis: Elowen's delegation stands proud beneath the canopy. Whatever the Sovereign asks of you tonight, remember who walked beside you from Ferrow's Landing.",
    ]))
    E.append(CC._make_npc('Thane Eirik', (36, 29), 'EIRIK', 'left', [
        "\\pf[EIRIK,neutral]Thane Eirik: Under the Peace of Plates I sit ten paces from Ashkaar's herald without drawing steel. The Boon decides whether Isenmar endures winter in peace.",
    ]))
    E.append(CC._make_npc('Elector Kassan', (36, 32), 'KASSAN', 'left', [
        "\\pf[KASSAN,smug]Prince-Elector Kassan: Ossaria's seats never went empty — because wise kingdoms sell umbrellas while others argue over storms.",
    ]))
    E.append(CC._visible_item((47, 18), 'MAXREVIVE', name='Item MaxRevive'))
    E.append(CC._hidden_item((12, 37), 'RARECANDY', name='Hidden RareCandy'))

    # ---- 6. Dress Rubric Patina, Resolve & Verify (ZERO outdoor depthkit shadow strips!) ----
    hid_pts = [(12, 37)]
    exc_pts = [(27, 10), (11, 17), (11, 18), (43, 17), (43, 18)] + [(x, 42) for x in range(25, 29)]
    CC._dress_imperial_rubric(r, seed=486, hidden_pts=hid_pts, exclude_pts=exc_pts)
    CC._dress_water_glints(r, seed=486)

    Lr = RC.resolve(m.L, TID_CITY)
    CC._strip_gravel_and_water_city(Lr, m, CC._stone_map(TID_CITY), clean_water=True)
    CC._fix_autotiles_single_layer(Lr)
    Lr[2, 37, 12] = 0

    CC._seal_cells(Lr, TID_CITY, r.seal_doors)
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E], 'Map 486 Accord Palace - Court of Wardens')
    CC._verify_map_strict(
        Lr, TID_CITY, E, start=(26, 41), label='486 Accord Palace - Court of Wardens',
        check_rubric=True, outdoor=True,
        must_be_clear=[(26, 41), (27, 41), (27, 10), (27, 11), (11, 17), (11, 18), (43, 17), (43, 18)],
        signpost_bases=sign_bases, max_cut_pct=3.0,
    )

    spec = {
        'id': 486,
        'name': 'Accord Palace - Court of Wardens',
        'parent': 480,
        'bgm': 'Ingido Plateau',
        'map_audio': {'bgm': 'Town - Crownhaven', 'bgs': ''},
        'tone': [6, 6, 8, 0],
        'metadata': {
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': True,
            'MapPosition': CH_POS,
        },
        'biome': 'city',
        'tileset': TID_CITY,
        'rubric': True,
        'events': E,
    }
    CC._write_spec(486, Lr, spec, '486_accord_palace_court_of_wardens.yaml',
                   '# GENERATED by mapgen/layouts/crownhaven_palace.py (Batch 5C-1 Grand v2): 486 Accord Palace - Court of Wardens (54x44, TS 55).\n')
    return Lr


# =================================================================================================
# 9. MAP 487 — ACCORD PALACE - SOVEREIGN'S THRONE ROOM (33x35, TS 59 PF Rejuv Manor, :GRAND_STAGE)
#    Majestic Crimson-Damask & Ivory-Marble Throne Hall + East Private Sovereign's Sanctum Alcove
#    hosting Valen's Audience (Key Event 2, :ch20_audience, GO_EARLY_CROWN), Interlude V "The Last
#    Night" (3 letters + Zygarde Cell + Sanctum Sliver), & Ruin Route Throne Confrontation!
# =================================================================================================
def build_487():
    W, H = 33, 35
    m = CrownhavenHall(W, H, seed=487, wall_pal='H', floor_pal='H')
    R_box = m.room_box

    # - Elevated North Sovereign's Dais (TER, luminous ivory marble Pal Y!)
    R_box(9, 3, 23, 11, TER, 'Y', 'Y')
    # - Central Royal Audience Chamber (FLOOR, majestic crimson-gold damask Pal H!)
    R_box(5, 12, 23, 30, FLOOR, 'H', 'H')
    # - East Private Sovereign's Sanctum Alcove (FLOOR, quiet candlelit ivory Pal Y — Camp Bed, Desk & Eastern Window!)
    R_box(24, 13, 30, 24, FLOOR, 'Y', 'H')
    # - East Gallery Connecting Corridor -> 488 Gallery of Plates (wall rows y=17..19, open lane y=20..21!)
    m.box(30, 17, 31, 21, FLOOR)
    # - South Grand Foyer -> 486 Court of Wardens
    R_box(12, 31, 20, 32, FLOOR, 'H', 'H')
    m.box(15, 33, 17, 34, FLOOR)

    # Wide Ceremonial Marble Steps up to Sovereign's Dais
    m.stairs(14, 11, w=5, n=3, c='.')
    m.plan_cliffs(rows=3)

    # Rich Value-Separated Flooring: Gleaming Ivory Dais + Polished Marble Hall + Warm Walnut Sanctum
    m.floor_zone(9, 3, 23, 11, 'plaza')       # Sovereign's Dais
    m.floor_zone(5, 12, 23, 32, 'pave')       # Grand Audience Chamber
    m.floor_zone(15, 33, 17, 34, 'plaza')
    m.floor_zone(24, 13, 30, 24, 'walnut')    # Private Candlelit Sanctum Alcove
    m.floor_zone(30, 20, 31, 21, 'plaza')     # East Passage to Gallery of Plates

    m.gold_inlay(11, 5, 21, 10)
    m.gold_inlay(7, 15, 21, 29)
    m.sun_mosaic(14, 6)                       # Sovereign Seat Sunburst!
    m.rug('R', 15, 14, 17, 32, medallion=False)
    m.rug('R', 12, 7, 20, 9, medallion=False)
    m.rug('B', 25, 16, 29, 21, medallion=True)

    # Clerestory Windows, Grand Chandeliers, Wardguard Armour & Royal Banners
    for wx in (11, 14, 18, 21):
        m.on('mn_window', wx, 2)
    m.on('mn_oculus', 16, 2)
    for wx in (7, 10, 22):
        m.on('mn_window', wx, 11)
    # Tall Eastern Sanctum Window (where the Zygarde Cell & Sliver sit!)
    m.on('mn_window', 28, 12)
    m.on('mn_window', 26, 12)

    # Sovereign Seat Throne Dais (elevated throne chair + flanking statues, busts & candelabras)
    m.late.append((1, 16, 6, P1('mn_chairR_down')))
    m.on('mn_candelabra', 13, 5)
    m.on('mn_candelabra', 19, 5)
    m.on('mn_statue', 10, 5)
    m.on('mn_statue', 22, 5)
    m.on('mn_bust', 11, 9)
    m.on('mn_bust', 21, 9)
    m.on('lm_banner_w', 12, 4)
    m.on('lm_banner_w', 20, 4)

    # Audience Chamber Colonnade: Wardguard Armour Stands, Royal Observer Benches, Columns & Chandeliers
    m.on('mn_chandelier', 15, 18)
    m.on('mn_chandelier', 15, 26)
    for ay in (16, 20, 24, 28):
        m.on('mn_armour', 8, ay)
        m.on('mn_armour', 20, ay)
    for by in (18, 22, 26):
        m.on('mn_bench', 10, by)
        m.on('mn_bench', 18, by)
    for cy in (15, 23, 29):
        m.on('nr_col', 6, cy)
        m.on('nr_col', 22, cy)
    m.on('mn_candelabra', 13, 30)
    m.on('mn_candelabra', 19, 30)
    m.late.append((1, 15, 33, P1('mn_mat')))
    m.late.append((1, 16, 33, P1('mn_mat')))

    # East Private Sovereign's Sanctum Alcove (Camp Bed, Writing Desk for 3 Letters, Glowing Window Sill!)
    m.on('mn_sofa', 25, 14)                   # Valen's simple camp bed ("A camp bed, not a throne.")
    m.on('mn_console', 26, 22)                # Mahogany Writing Desk (Interlude V: 3 Letters!)
    m.on('mn_candelabra', 24, 14)
    m.on('mn_candelabra', 29, 22)
    m.on('mn_books2', 24, 22)
    m.on('mn_plinth', 28, 14)                 # Eastern Window Sill Plinth (Zygarde Cell & Glassfall Sliver!)

    E = []
    # Bidirectional South Grand Doors -> 486 Court of Wardens (link C486_THRONE)
    for idx, ex in enumerate((15, 16, 17)):
        E.append({
            'type': 'exit', 'name': f'Exit Throne Room {idx + 1}', 'at': [ex, 33],
            'link': 'C486_THRONE', 'arrive': [16, 32, 'up'],
        })
    # Bidirectional East Passage -> 488 Gallery of Plates
    for idx, wy in enumerate((20, 21)):
        E.append({
            'type': 'warp', 'name': f'To Gallery of Plates {idx + 1}', 'at': [30, wy],
            'to': {'map': 488, 'x': 3, 'y': 11 + idx, 'dir': 'right'}, 'se': 'Door enter',
        })

    # (a) KEY EVENT 2: Valen's Audience (`:ch20_audience`, S158, V141 9 -> 10, + `GO_EARLY_CROWN`!) & Ruin Confrontation!
    valen_rb = (
        'if $game_switches[159] || $game_switches[160]\n'
        '  pbMessage(_INTL("The Sovereign Seat stands empty in quiet gold light. No hand turns to glass here anymore."))\n'
        'elsif $game_switches[193] || (Prismfall.ruin_route? rescue false)\n'
        '  pbMessage(_INTL("\\\\pf[VALEN,sad]Sovereign Valen: (He watches his own reflection in the polished marble dais, crystal creeping up his wrist.)"))\n'
        '  pbMessage(_INTL("\\\\pf[VALEN,neutral]Sovereign Valen: You carry twenty-three graves behind your shadow, and something older than the Accord is laughing behind your eyes."))\n'
        '  pbMessage(_INTL("\\\\pf[AURELIUS,smug]Gilded King Aurelius (from the mirrored marble): Ten generations of clerks polishing the bars of their own cage, and calling the bruise \'duty.\'"))\n'
        '  pbMessage(_INTL("\\\\pf[VALEN,angry]Sovereign Valen: Tomorrow on the Ring, we settle whether Velmora belongs to ghosts or the living. Bring everything you have."))\n'
        '  $game_switches[158] = true\n'
        '  $game_variables[141] = 10 if $game_variables[141].to_i < 10\n'
        'elsif $game_switches[158]\n'
        '  pbMessage(_INTL("\\\\pf[VALEN,sad]Sovereign Valen: Go and sleep. One of us should. Tomorrow we meet properly inside the Concordance Ring."))\n'
        '  if $game_variables[141].to_i == 11 && pbConfirmMessage(_INTL("Begin Interlude V — \\"The Last Night\\" (view Valen\'s final vigil before dawn)?"))\n'
        '    $game_variables[119] = 5\n'
        '    pf_interlude_start(5) if defined?(pf_interlude_start)\n'
        '    pbMessage(_INTL("INTERLUDE V — THE LAST NIGHT. Before dawn in the Sanctum. Write the three letters at the mahogany desk, then look out the eastern window."))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("Candlelight. A camp bed beside the throne dais. Sovereign Valen sits on the edge with his crystal arm resting on a cushion, like something borrowed he has to give back."))\n'
        '  pbMessage(_INTL("\\\\pf[VALEN,neutral]Sovereign Valen: Sit. I\'m not going to defend myself. I\'m going to explain. It\'s different. Slightly."))\n'
        '  pbMessage(_INTL("\\\\pf[VALEN,neutral]Sovereign Valen: Every ten years I bring the Plates home to Crownhaven, and every ten years Velmora endures. You noticed I never said \'thrives\'. Nobody ever notices."))\n'
        '  pbMessage(_INTL("\\\\pf[VALEN,sad]Sovereign Valen: Morwen didn\'t cause the Glassfall. I let them say she did, because if the world knew the ceremony could fail, the kings would tear the Plates from the ground and we\'d all drown."))\n'
        '  pbMessage(_INTL("\\\\pf[VALEN,sad]Sovereign Valen: I chose a country over a woman\'s name. I\'d do it again. I hate that I\'d do it again."))\n'
        '  pbMessage(_INTL("\\\\pf[VALEN,neutral]Sovereign Valen: When you beat me tomorrow — and you will — I\'ll put the Crown on you. The splinter in your heart will make it whole. You\'ll be... very lonely. I have no other door."))\n'
        '  ch = pbMessage(_INTL("How do you answer Sovereign Valen?"), [\n'
        '    _INTL("\\"There\'s another door. The Hymn. We give them back.\\""),\n'
        '    _INTL("\\"Then I\'ll wear it. Somebody has to.\\""),\n'
        '    _INTL("\\"You don\'t get to decide that for me. Nobody does.\\"")\n'
        '  ], 1)\n'
        '  if ch == 0\n'
        '    pf_choose(:ch20_audience, :return) if defined?(pf_choose)\n'
        '    pbMessage(_INTL("\\\\pf[VALEN,angry]Sovereign Valen: And let eighteen cities go dark? Rimeholt drowns, Cindervault freezes —"))\n'
        '    if $game_switches[151]\n'
        '      pbMessage(_INTL("You quote the third verse of the Hymn of Return: \\"Not chained, not broken, not bought, not crowned: given back, as a gift is found.\\""))\n'
        '      pbMessage(_INTL("\\\\pf[VALEN,shocked]Sovereign Valen: (Very quietly.) ...Maren wrote that. I thought it was a poem."))\n'
        '    end\n'
        '  elsif ch == 1\n'
        '    pf_choose(:ch20_audience, :keep) if defined?(pf_choose)\n'
        '    pbMessage(_INTL("Valen weeps. Once. He doesn\'t hide it, and he doesn\'t do it again."))\n'
        '  else\n'
        '    pf_choose(:ch20_audience, :refuse) if defined?(pf_choose)\n'
        '    pbMessage(_INTL("\\\\pf[VALEN,happy]Sovereign Valen: Good. Then decide it yourself, tomorrow. That\'s all I ever wanted, and I never had the courage to want it out loud."))\n'
        '  end\n'
        '  $game_switches[158] = true\n'
        '  $game_variables[141] = 10 if $game_variables[141].to_i < 10\n'
        '  pbMessage(_INTL("\\\\pf[VALEN,panic]Sovereign Valen: (Standing too fast, lifting the cracked Crown off his own head.) Wait. Tonight. I could do it tonight. Skip the Final — so I don\'t have to hurt you first."))\n'
        '  early = pbMessage(_INTL("Valen holds the trembling Crown out toward you."), [_INTL("Don\'t let him."), _INTL("Let him set it on your brow tonight.")], 1)\n'
        '  if early == 1\n'
        '    pbMessage(_INTL("(Ilsa\'s voice echoes from the colonnade: \\"Don\'t let him hand you anything tonight. He\'s not thinking — he\'s drowning.\\")"))\n'
        '    if pbConfirmMessage(_INTL("Take the Crown tonight anyway?"))\n'
        '      if defined?(Prismfall) && Prismfall.respond_to?(:game_over)\n'
        '        Prismfall.game_over(:GO_EARLY_CROWN)\n'
        '      else\n'
        '        pbMessage(_INTL("The Crown was whole for one second. Then it was Meridian\'s."))\n'
        '      end\n'
        '    else\n'
        '      pbMessage(_INTL("\\\\pf[VALEN,sad]Sovereign Valen: ...No. You\'re right. Tomorrow. Properly. Go and sleep."))\n'
        '    end\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[VALEN,sad]Sovereign Valen: (Lowering the Crown slowly.) ...No. You\'re right. Tomorrow. Properly. Go and sleep. One of us should."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Sovereign Valen', 'at': [26, 16],
        'pages': [
            {'graphic': {'sprite': 'VALEN', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': valen_rb}]},
            {'cond': {'switch': S_CH21_FINALE}, 'commands': []},
        ],
    })

    # (b) Interlude V — Mahogany Desk: Three Sealed Letters (on solid desk `(26, 22)` -> ZERO over_trigger!)
    desk_rb = (
        'if $game_variables[119].to_i == 5\n'
        '  mask = $game_variables[620].to_i\n'
        '  ch = pbMessage(_INTL("Valen\'s mahogany desk. Three sheets of cream vellum wait by a guttering candle."), [\n'
        '    _INTL("1. Letter to Ilsa"), _INTL("2. Letter to Morwen\'s son"), _INTL("3. Letter to whoever wears it next"), _INTL("Step back")\n'
        '  ], 4)\n'
        '  if ch == 0\n'
        '    if $game_switches[227]\n'
        '      pbMessage(_INTL("Valen looks across at Ilsa, asleep on the camp bed under his coat. He tears the letter cleanly in half. He doesn\'t need it."))\n'
        '    else\n'
        '      pbMessage(_INTL("He writes two careful lines to his daughter, folds the vellum twice, and presses his signet into the warm wax."))\n'
        '    end\n'
        '    $game_variables[620] = mask | 1\n'
        '  elsif ch == 1\n'
        '    pbMessage(_INTL("\\"Kestrel. I\'m not asking you to forgive me. I\'m asking you to be better at this than I was. It won\'t be hard.\\" Sealed."))\n'
        '    $game_variables[620] = mask | 2\n'
        '  elsif ch == 2\n'
        '    pbMessage(_INTL("\\"To whoever wears it next: It\'s heavier on the second day. Nobody tells you that. I\'m telling you.\\" Sealed."))\n'
        '    $game_variables[620] = mask | 4\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("Sovereign Valen\'s writing desk. Neat wax seals, an inkwell, and three folded letters weighted beneath a silver paper-knife."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Sanctum Writing Desk', 'at': [26, 22],
        'pages': [{'trigger': 'action', 'commands': [{'script': desk_rb}]}],
    })

    # (c) Eastern Window Sill: Zygarde Cell (Interlude V close!) & Post-Interlude Glassfall Sliver (`S624`)!
    window_rb = (
        'if $game_variables[119].to_i == 5\n'
        '  pbMessage(_INTL("A single emerald Zygarde Cell glows softly on the cold marble windowsill above Crownhaven."))\n'
        '  pbMessage(_INTL("\\\\pf[VALEN,neutral]Sovereign Valen: Order, not justice. I chose order. Was I wrong?"))\n'
        '  pbMessage(_INTL("The green Cell pulses once in the predawn stillness. Slow gold dawn rises across the caldera rim."))\n'
        '  pf_interlude_end if defined?(pf_interlude_end)\n'
        '  $game_variables[119] = 0\n'
        '  $game_variables[141] = 12 if $game_variables[141].to_i < 12\n'
        '  pbMessage(_INTL("INTERLUDE V COMPLETE — Day 6 dawns over Crownhaven. The Semifinal awaits."))\n'
        'elsif !$game_switches[624] && ($game_variables[141].to_i >= 12 || $game_switches[160])\n'
        '  pbMessage(_INTL("Catching the morning sun on the eastern Sanctum sill where the Zygarde Cell rested: a luminous Glassfall Sliver!"))\n'
        '  pbReceiveItem(:STARPIECE) if !$bag.has?(:STARPIECE)\n'
        '  $game_switches[624] = true\n'
        '  pbMessage(_INTL("You quietly tuck the Sanctum Window Glassfall Sliver away."))\n'
        'else\n'
        '  pbMessage(_INTL("From the tall eastern window, the Prism Arena\'s eighteen glass ribs shine over the cloud-filled caldera."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Sanctum Window Sill', 'at': [28, 14],
        'pages': [{'trigger': 'action', 'commands': [{'script': window_rb}]}],
    })

    # Accord Royal Court Herald & Chamberlains
    court_rb = (
        'if $game_switches[160]\n'
        '  pbMessage(_INTL("Accord Chamberlain: Without the Tuning, the Sovereign Seat serves purely as a council chair for all seven kingdoms — and Nadir holds a voice at the table at last."))\n'
        'else\n'
        '  pbMessage(_INTL("Accord Chamberlain: This hall is the seat of the Accord host court. Every ten years, the Sovereign names Crownhaven\'s colours before the delegations depart for the Ring."))\n'
        '  pbMessage(_INTL("Accord Chamberlain: Sovereign Valen receives private audiences in the candlelit eastern Sanctum beside the Gallery passage."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Accord Chamberlain', 'at': [14, 15],
        'pages': [{'graphic': {'sprite': 'NPC 20', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': court_rb}]}],
    })
    E.append(CC._make_npc('Throne Wardguard', (18, 15), 'trainer_WARDGUARD', 'down', [
        "Throne Wardguard: Through the eastern corridor lies the Gallery of Plates, where all eighteen ceremonial plinths stand between Festival decades.",
    ]))
    E.append(CC._sign('Sovereign Seat', (16, 6),
                      "THE SOVEREIGN SEAT OF VELMORA — Carved of Aurelian white stone and gilded bronze. Its armrests are worn smooth by ten generations of crystal-marked hands."))
    E.append(CC._visible_item((10, 27), 'GOLDENGOLD' if False else 'NUGGET', name='Item Nugget'))

    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR)
    _apply_interior_wall_ao(Lr, TID_MANOR, skip_pts=[(15, 33), (16, 33), (17, 33), (30, 20), (30, 21)])

    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E], "Map 487 Accord Palace - Sovereign's Throne Room")
    CC._verify_map_strict(
        Lr, TID_MANOR, E, start=(16, 32), label="487 Accord Palace - Sovereign's Throne Room",
        check_rubric=False, outdoor=False,
        must_be_clear=[(16, 32), (15, 33), (16, 33), (17, 33), (29, 20), (30, 20), (26, 17)],
        max_cut_pct=2.0,
    )

    spec = {
        'id': 487,
        'name': "Accord Palace - Sovereign's Throne Room",
        'parent': 480,
        'bgm': 'Hall of Fame',
        'map_audio': {'bgm': 'Town - Crownhaven', 'bgs': ''},
        'tone': [8, 4, 2, 0],
        'metadata': {
            'ShowArea': True,
            'MapPosition': CH_POS,
        },
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }
    CC._write_spec(487, Lr, spec, '487_accord_palace_throne_room.yaml',
                   "# GENERATED by mapgen/layouts/crownhaven_palace.py (Batch 5C-1 Grand v2): 487 Accord Palace - Sovereign's Throne Room (33x35, TS 59).\n")
    return Lr


# =================================================================================================
# 10. MAP 488 — ACCORD PALACE - GALLERY OF PLATES (49x23, TS 59 PF Rejuv Manor, :GRAND_STAGE)
#     Panoramic Ivory-Marble Museum Hall Displaying ALL 18 Elemental Plate Plinths & Accord Plaques!
# =================================================================================================
PLATE_LORE_18 = [
    (1, 'Blank Plate', 'Normal', 'Dorian', 'Elowen (Saltmere)',
     "Kept beneath the Pell Playhouse stage. Its uncoloured resonance amplifies every voice that dares stand in the spotlight."),
    (2, 'Insect Plate', 'Bug', 'Tamsin', 'Elowen (Briarwick)',
     "Woven into Briarwick's looms; its amber thread binds silk and forest canopy into living tapestries."),
    (3, 'Splash Plate', 'Water', 'Marisol', 'Isenmar (Ebbmouth)',
     "Guides the two-way tidal Ebb along the southern estuaries — until Meridian's taps made the river stutter."),
    (4, 'Zap Plate', 'Electric', 'Rook', 'Zenith (Lumen City)',
     "Cracked in AF 290 and cradled in steel ever since; its spark powered Zenith's rise from harbour town to neon capital."),
    (5, 'Earth Plate', 'Ground', 'Sahar', 'Ossaria (Duneholt)',
     "Rested beneath the Bone Sands' ancient wells, remembering when the Dry Tide was still a living sea."),
    (6, 'Toxic Plate', 'Poison', 'Corvin', 'Nadir (Mirefen)',
     "Held in the Mirefen Infirmary — proof that the same bitter medicine that poisons a marsh can also heal its fever."),
    (7, 'Flame Plate', 'Fire', 'Brann', 'Ashkaar (Cindervault)',
     "Set beside the Hearthguild anvil, warming Ashkaar's mountain holds — and secretly tapped to heat Isenmar's towers."),
    (8, 'Fist Plate', 'Fighting', 'Kaito', 'Nadir (Ironreach)',
     "Guarded above the Iron Pit; its steady strike teaches that discipline outlasts every gilded chain."),
    (9, 'Meadow Plate', 'Grass', 'Juno', 'Elowen (Verdance)',
     "Roots beneath the Bride Tree in Verdance's Heartgarden, blooming anew each generation for a willing Warden."),
    (10, 'Icicle Plate', 'Ice', 'Anja', 'Isenmar (Rimeholt)',
     "Anchored the northern glacier above Rimeholt until the Lattice overdraw brought the Thaw."),
    (11, 'Sky Plate', 'Flying', 'Odessa', 'Zenith (Skyreach)',
     "Lifted the Gale Post airships above the cloud-sea, carrying honest mail between estranged crowns."),
    (12, 'Mind Plate', 'Psychic', 'Ilsa', 'Antumbra (Lucent)',
     "Reflected in the Speculum glass above Lucent — allowing its bearer to hear every unspoken thought in the hall."),
    (13, 'Stone Plate', 'Rock', 'Bastian', 'Ossaria (Cragholm)',
     "Born in Cragholm's deep crystal seams; its chip sits inside every Warden's ring that wakes Mega and Z-Power."),
    (14, 'Spooky Plate', 'Ghost', 'Ysolde', 'Antumbra (Gravenmoor)',
     "Carried in lantern-light through Gravenmoor's barrows so the living never forget the names carved in ash."),
    (15, 'Iron Plate', 'Steel', 'Magnus', 'Zenith (Cogsworth)',
     "Tempered in Strade Works' foundries — built to forge bridges, though Meridian bent it toward gears and cages."),
    (16, 'Dread Plate', 'Dark', 'Nyx', 'Nadir (Underveil)',
     "Hidden beneath the Moon Market's lanterns; reminds every crown that shadow is the last shelter of the free."),
    (17, 'Pixie Plate', 'Fairy', 'Celestine', 'Elowen (Gloaming)',
     "Kept inside Gloaming's twilight grove where no lie survives, guarding the forgotten third verse of Maren's Hymn."),
    (18, 'Draco Plate', 'Dragon', 'Sigrun', 'Ashkaar (Wyrmrest)',
     "Weighed on Wyrmrest's white-fire brazier; answers only an oath spoken without flinching."),
]


def build_488():
    W, H = 49, 23
    m = CrownhavenHall(W, H, seed=488, wall_pal='Y', floor_pal='Y')
    R_box = m.room_box

    # Sweeping Panoramic Imperial Museum Hall:
    R_box(3, 4, 45, 19, FLOOR, 'Y', 'Y')
    # West Corridor -> 487 Sovereign's Throne Room (wall rows y=8..10, open lane y=11..12!)
    m.box(1, 8, 2, 12, FLOOR)
    # South Grand Doors -> 486 Court of Wardens
    m.box(23, 20, 25, 22, FLOOR)

    m.plan_cliffs(rows=3)

    m.floor_zone(3, 4, 45, 19, 'plaza')
    m.floor_zone(1, 11, 2, 12, 'plaza')
    m.floor_zone(23, 20, 25, 22, 'plaza')

    m.gold_inlay(5, 6, 43, 17)
    m.gold_line([(x, 11) for x in range(4, 45)], kind='h')
    m.gold_line([(x, 12) for x in range(4, 45)], kind='h')
    m.sun_mosaic(22, 9)                       # Central Legend Plate Vitrine Sunburst!

    # Royal Sapphire & Crimson Gallery Runners
    m.rug('B', 6, 10, 20, 13, medallion=False)
    m.rug('B', 28, 10, 42, 13, medallion=False)
    m.rug('R', 23, 14, 25, 21, medallion=False)

    # Tall Clerestory Windows & Three Grand Chandeliers along the Panoramic Vault
    for wx in (6, 10, 14, 18, 22, 26, 30, 34, 38, 42):
        m.on('mn_window', wx, 3)
    m.on('mn_oculus', 23, 3)
    m.on('mn_chandelier', 11, 10)
    m.on('mn_chandelier', 23, 10)
    m.on('mn_chandelier', 35, 10)

    # Flanking Columns, Candelabras & Statues
    for cx in (4, 21, 27, 44):
        m.on('nr_col', cx, 6)
        m.on('nr_col', cx, 17)
    for cx in (4, 44):
        m.on('mn_statue', cx, 9)
        m.on('mn_statue', cx, 14)
    m.on('mn_candelabra', 21, 19)
    m.on('mn_candelabra', 27, 19)
    # Pass 2 Polish: Museum viewing benches & palms along the twin sapphire-carpet halls
    for bx in (11, 16, 30, 38):
        m.on('mn_bench', bx, 12)
    m.on('mn_palm', 7, 11)
    m.on('mn_palm', 41, 11)
    m.late.append((1, 23, 21, P1('mn_mat')))
    m.late.append((1, 24, 21, P1('mn_mat')))

    # ALL 18 Elemental Plate Plinths! (9 along North Row y=6..7, 9 along South Row y=16..17!)
    # Placed at cleanly spaced x-columns with open aisles all around!
    north_xs = [6, 10, 14, 18, 24, 30, 34, 38, 42]   # Plates 1..9 (Blank .. Meadow)
    south_xs = [6, 10, 14, 18, 20, 29, 33, 37, 41]

    E = []
    # Bidirectional South Grand Doors -> 486 Court of Wardens (link C486_GALLERY)
    for idx, ex in enumerate((23, 24, 25)):
        E.append({
            'type': 'exit', 'name': f'Exit Gallery {idx + 1}', 'at': [ex, 21],
            'link': 'C486_GALLERY', 'arrive': [24, 20, 'up'],
        })
    # Bidirectional West Corridor -> 487 Sovereign's Throne Room
    for idx, wy in enumerate((11, 12)):
        E.append({
            'type': 'warp', 'name': f'To Throne Room {idx + 1}', 'at': [2, wy],
            'to': {'map': 487, 'x': 29, 'y': 20 + idx, 'dir': 'left'}, 'se': 'Door enter',
        })

    # Place all 18 Plate Plinths + Individual Lore Plaques (solid base tile -> ZERO over_trigger!)
    for idx in range(9):
        num, pname, ptype, warden, kingdom, lore = PLATE_LORE_18[idx]
        px, py = north_xs[idx], 6
        m.on('lm_cradle_cold', px, py)
        E.append(CC._sign(
            f'Plate {num} ({pname})', (px, py + 1),
            f"PLINTH {num} — THE {pname.upper()} ({ptype}) · {kingdom}.\n"
            f"Warden: {warden}. {lore}\n"
            "(During Festival week, the plinth stands empty while its Plate rests in the Concordance Ring.)",
        ))
    for idx in range(9):
        num, pname, ptype, warden, kingdom, lore = PLATE_LORE_18[9 + idx]
        px, py = south_xs[idx], 16
        m.on('lm_cradle_cold', px, py)
        E.append(CC._sign(
            f'Plate {num} ({pname})', (px, py + 1),
            f"PLINTH {num} — THE {pname.upper()} ({ptype}) · {kingdom}.\n"
            f"Warden: {warden}. {lore}\n"
            "(During Festival week, the plinth stands empty while its Plate rests in the Concordance Ring.)",
        ))

    # Central Legend Plate / Nineteenth Space Vitrine (`lm_cradle_plate` illuminated gold at (24, 11)!)
    m.on('lm_cradle_plate', 24, 10)
    legend_rb = (
        'if $game_switches[160]\n'
        '  pbMessage(_INTL("THE CENTRAL VITRINE — Empty crystal velvet where the Sovereign\'s Crown once rested between decades."))\n'
        '  pbMessage(_INTL("Plaque: \\"Eighteen Plates returned to the sky; the nineteenth space holds only memory.\\""))\n'
        'else\n'
        '  pbMessage(_INTL("THE CENTRAL VITRINE — A golden cradle at the heart of the gallery, bearing no type name at all."))\n'
        '  pbMessage(_INTL("Plaque: \\"Eighteen Plates stand around the wheel. The nineteenth splinter belongs to the Crown — and to the bearer who hears it answer.\\""))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Legend Plate Vitrine', 'at': [24, 11],
        'pages': [{'trigger': 'action', 'commands': [{'script': legend_rb}]}],
    })

    # Gallery Curator, Historian & Collectibles
    E.append(CC._make_npc('Gallery Curator', (21, 13), 'NPC 14', 'right', [
        "Gallery Curator: Welcome to the Gallery of Plates. Between Festival decades, all eighteen ceremonial reliquary plinths stand here in gym order — from Dorian's Blank Plate to Sigrun's Draco Plate.",
        "Gallery Curator: Right now every plinth stands empty because the Wardens carried their Plates down into the Prism Arena's Concordance Ring!",
    ]))
    E.append(CC._make_npc('Accord Historian', (34, 11), 'NPC 20', 'left', [
        "Accord Historian: Look closely at the central golden vitrine. Eighteen Plates make a ring, yet the wheel in Princess Maren's oldest frescoes always had a nineteenth hollow right at the heart.",
    ]))
    E.append(CC._visible_item((43, 12), 'PRISMSCALE', name='Item PrismScale'))
    E.append(CC._hidden_item((8, 12), 'STARPIECE', name='Hidden StarPiece'))

    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR)
    _apply_interior_wall_ao(Lr, TID_MANOR, skip_pts=[(23, 21), (24, 21), (25, 21), (2, 11), (2, 12), (8, 12)])
    Lr[2, 12, 8] = 0

    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E], 'Map 488 Accord Palace - Gallery of Plates')
    CC._verify_map_strict(
        Lr, TID_MANOR, E, start=(24, 20), label='488 Accord Palace - Gallery of Plates',
        check_rubric=False, outdoor=False,
        must_be_clear=[(24, 20), (23, 21), (24, 21), (25, 21), (2, 11), (3, 11), (24, 13)],
        max_cut_pct=2.0,
    )

    spec = {
        'id': 488,
        'name': 'Accord Palace - Gallery of Plates',
        'parent': 480,
        'bgm': 'Hall of Fame',
        'map_audio': {'bgm': 'Town - Crownhaven', 'bgs': ''},
        'tone': [6, 6, 8, 0],
        'metadata': {
            'ShowArea': True,
            'MapPosition': CH_POS,
        },
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }
    CC._write_spec(488, Lr, spec, '488_accord_palace_gallery_of_plates.yaml',
                   '# GENERATED by mapgen/layouts/crownhaven_palace.py (Batch 5C-1 Grand v2): 488 Accord Palace - Gallery of Plates (49x23, TS 59).\n')
    return Lr


def main():
    print('=== Building Batch 5C-1 (Part B): Basilica & Accord Palace (484, 485, 486, 487, 488) ===')
    build_484()
    build_485()
    build_486()
    build_487()
    build_488()
    print('=== Part B Complete (5/5 strict verified!) ===')


if __name__ == '__main__':
    main()
