#!/usr/bin/env python3
"""mapgen/layouts/batch6d_accord_archive.py — Act IV Batch 6D (Part C): Crownhaven Sealed Archive + Proof Sheet 231
(Map 838 Accord Archive — 35x30, TS 59 PF Rejuv Manor, :MINDSCAPE).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard:
  - 838 Accord Archive (35x30, TS 59 PF Rejuv Manor, Interior Vaulted Library, :MINDSCAPE):
      Grand mathematically symmetrical (`W=35, H=30, cx=17`) marble-and-mahogany vaulted library & historical
      Coastwatch archive exposed dry for the first time in three hundred years:
      * 100% LIVE WARP SYNCED with built 821 The Drownings:
          - 821 Coastwatch Archive Door (71, 18) warps directly to 838 at EXACT `(17, 27)` facing `up`!
          - South Coastwatch Bulkhead Stairs `(16..18, 28)` warp LIVE back to 821 at `(71, 19)` facing `down`!
      * Grand Ivory-Marble Elevated Concordance Dais (`TER`, `x=10..24, y=4..12`, 5-wide ascending stair `15..19`)
        crowned by a centered stained-glass rose oculus (`mn_oculus` 16..18), Concordance banners, vitrine display
        cases holding Princess Maren's original Secret Articles (`16..18, 6`), and centered mahogany reading desk!
      * Canon Ch17 Branch Scene (`story/36_SCRIPT_CH17.md` L231-257): **Warden Brann Holloway** (`BRANN.png` at
        exact `(17, 8)` facing `down`!) delivering his gentle early confession about the Tuning, resetting the Crown
        a splinter short, Valen's crystal arm, and handing over **MAREN'S HYMN PAGE** (`V138 5 -> 6`)!
      * Twin Symmetrical Mahogany Oilskin-Case Reading Galleries (`x=4..12` West & `x=22..30` East) + Sealed NW & NE
        Relic Alcoves housing Crownhaven's historical Accord ledgers, reading tables, brass globes, candelabras,
        chandeliers, cathedral light shafts, warm tea-kettle rest point, and archival treasures!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6d_accord_archive.py
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
ROOT = os.path.dirname(HERE)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import rkit as K
from rkit import P1
from cavekit import FLOOR, TER
import rcompose as RC
import render as R
import passguard as PG
import rmarshal as M

import batch6c_war_fortresses as P6A
from gravenmoor_town import GothicManor

TID_MANOR = 59
V_CH17_STEP = 138
S_ARCHIVE_BRANN = 772    # 838 Brann Holloway confession & Maren's Hymn Page claimed (100% free repo-wide!)

PROOF_231_PATH = (
    '/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/'
    '35a0eb5b-dca3-4ebf-8927-6f6312c8e5f0/previews/231_batch6d_antumbra_giratina_waystations_proof.png'
)


# =================================================================================================
# 11. MAP 838 — ACCORD ARCHIVE (35x30, TS 59 PF Rejuv Manor, Vaulted Library & Relic Vault, :MINDSCAPE)
# =================================================================================================
def build_838():
    """Accord Archive (Crownhaven — Branch Map reached from 821 The Drownings):
    Grand symmetrical (`cx=17`) marble-and-mahogany vaulted library & historical Coastwatch vault!"""
    W, H = 35, 30
    cx = 17
    m = GothicManor(W, H, seed=83801, tid=TID_MANOR)
    R_ = m.room_box

    # --- 1. Mathematically Symmetrical Marble-and-Mahogany Vaulted Library (`cx = 17`!) ---
    # North Elevated Concordance Sanctum Dais (TER): gleaming ivory marble 'Y' under stained-glass oculus!
    R_(10, 4, 24, 12, TER, 'Y', 'H')
    # Central Vaulted Mahogany Archive Nave & Twin Oilskin-Case Reading Galleries (FLOOR): mahogany 'H'
    R_(4, 13, 30, 24, FLOOR, 'H', 'H')
    # NW & NE Sealed Relic Alcoves (FLOOR): mahogany 'H'
    R_(4, 8, 9, 13, FLOOR, 'H', 'H')
    R_(25, 8, 30, 13, FLOOR, 'H', 'H')
    # South Coastwatch Bulkhead Entry Vestibule (FLOOR): x=13..21, y=24..28 -> arrival `(17, 27)`, exit `(16..18, 28)`!
    R_(13, 24, 21, 28, FLOOR, 'H', 'H')

    # Sculpted vaulted library chamfers (100% symmetric about cx=17!)
    m.mass_at([
        (10, 4), (24, 4),
        (4, 8), (30, 8),
        (4, 23), (4, 24), (5, 24),
        (29, 24), (30, 24), (30, 23),
        (13, 28), (14, 28), (15, 28), (19, 28), (20, 28), (21, 28),
    ])

    # Grand 5-Wide Ascending Marble Library Staircase (x=15..19, y=12..14 -> exact center cx=17!)
    m.stairs(15, 12, w=5, n=3, c='.')
    m.plan_cliffs(rows=3)

    # --- 2. Multi-Zone Marble & Mahogany Floor Craft + Royal Runners ---
    m.floor_zone(10, 6, 24, 11, 'plaza')     # Luminous Ivory Concordance Dais
    m.marble_inlay(12, 6, 22, 10)
    m.floor_zone(13, 15, 21, 28, 'pave')     # Central Vaulted Nave Marble Pavement
    m.floor_zone(4, 15, 12, 23, 'walnut')    # West Reading Gallery Rich Walnut Parquet
    m.floor_zone(22, 15, 30, 23, 'walnut')   # East Reading Gallery Rich Walnut Parquet
    m.floor_zone(4, 10, 9, 13, 'mahogany')   # NW Sealed Relic Alcove
    m.floor_zone(25, 10, 30, 13, 'mahogany') # NE Sealed Relic Alcove

    # Symmetrical Royal Sapphire & Crimson Library Runners (`cx = 17`!)
    m.rug('B', 16, 15, 18, 27, medallion=True)
    m.rug('R', 14, 6, 20, 10, medallion=True)
    # Clear carpet tiles strictly under Brann's reading desk `(16..18, 9)` so desk lamp & ledgers sit crisp on z=2!
    desk_cells = {(x, 9) for x in (16, 17, 18)}
    m.late = [(z, x, y, t) for (z, x, y, t) in m.late if not (z == 1 and (x, y) in desk_cells)]

    # South Coastwatch Bulkhead Exit Stairs `(16..18, 28)`
    for sx, part in ((16, 'l'), (17, 'm'), (18, 'r')):
        m.late.append((1, sx, 28, P1('mn_stair_' + part)))

    # --- 3. Centered Concordance Vitrine, Brann's Reading Desk, Oilskin Bookcases & Chandeliers ---
    # North Dais: Rose Oculus (`x=16`, spans 16..18 -> exact center 17!), Royal Accord Banners & Original Vitrine!
    m.on('mn_oculus', 16, 4)
    for bx in (12, 14, 20, 22):
        m.on('fw_ban_i', bx, 4)
    # Original Secret Articles Display Vitrine (`16..18, 6` -> centered on 17!)
    m.late.append((1, 16, 6, P1('mn_case_l')))
    m.late.append((1, 17, 6, P1('mn_case_m')))
    m.late.append((1, 18, 6, P1('mn_case_r')))
    # Centered Mahogany Reading Desk right in front of Brann Holloway `(16..18, 9)`!
    m.table(16, 9, 18, 9)
    m.late.append((2, 16, 9, P1('mn_dt_cand')))   # Warm oil-lamp candle on Brann's desk!
    m.late.append((2, 18, 9, P1('mn_globe')))     # Brass Concordance globe!
    # Flanking Dais Bookcases, Mirrors, Braziers & Candelabras (100% left-right symmetric!)
    m.on('mn_books2', 11, 6)
    m.on('mn_books2', 22, 6)
    m.on('fw_brazier', 13, 7)
    m.on('fw_brazier', 21, 7)
    m.on('mn_candelabra', 11, 9)
    m.on('mn_candelabra', 23, 9)

    # Twin Vaulted Mahogany Oilskin-Case Reading Galleries (West `x=5..12` & East `x=22..29` — mirror-symmetric!)
    for bx, by in (
        (5, 15), (8, 15), (11, 15),
        (5, 20), (8, 20),
        (22, 15), (25, 15), (28, 15),
        (25, 20), (28, 20),
    ):
        m.on('mn_books2', bx, by)
    # Symmetrical Study Tables with Brass Globes & Chairs in West & East Galleries!
    m.table(10, 19, 11, 21)
    m.late.append((2, 11, 20, P1('mn_dt_cand')))
    m.on('mn_chair_up', 10, 22)
    m.table(23, 19, 24, 21)
    m.late.append((2, 23, 20, P1('mn_dt_cand')))
    m.on('mn_chair_up', 24, 22)

    # NW & NE Sealed Relic Alcoves: Historical Concordance Vitrines & Mahogany Archive Cases!
    m.on('mn_books2', 5, 10)
    m.on('mn_books2', 28, 10)
    m.on('pf_shrine', 7, 9)    # NW Concordance Founding Stele (base (7..8, 11))
    m.on('pf_shrine', 26, 9)   # NE Coastwatch Seal Stele (base (26..27, 11))
    m.on('mn_candelabra', 5, 13)
    m.on('mn_candelabra', 29, 13)

    # Central Vaulted Nave Colonnade (`x=13` & `x=21`), Braziers, Candelabras, Chandeliers & Light Shafts!
    for x in (13, 21):
        for y in (16, 20, 24):
            m.on('nr_col', x, y)
    for bx, by in ((14, 26), (20, 26)):
        m.on('fw_brazier', bx, by)
    for cx0, cy0 in ((14, 15), (20, 15), (12, 23), (22, 23)):
        m.on('mn_candelabra', cx0, cy0)
    for ch_y in (17, 23):
        m.stamps.append(('mn_chandelier', 16, ch_y))
    for sx, sy in ((15, 6), (19, 6), (15, 18), (19, 18)):
        m.stamps.append(('cv_shaft', sx, sy))

    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 4. Canonical Ch17 Branch Events (Live Return -> 821, Brann Confession + Maren's Hymn Page, Ledgers!) ---
    E = []
    # LIVE SOUTH COASTWATCH BULKHEAD RETURN -> 821 The Drownings `(71, 19, 'down')`!
    P6A._warp_strip(E, 'Exit to The Drownings', [(x, 28) for x in (16, 17, 18)], 821, 71, 19, 'down', se='Door exit')

    # CENTERED CANON HERO EVENT: WARDEN BRANN HOLLOWAY (`BRANN.png` at `(17, 8)` behind his desk `(17, 9)`!)
    # Note: Desk at `(17, 9)` has solid table; place Brann directly accessible OR interactable across `(17, 9)`!
    # To guarantee zero counter-bit issues across `m.table`, place Brann at `(17, 8)` AND attach the same Brann
    # conversation script onto `(17, 9)` (solid desk front!) so talking directly across the reading desk OR walking
    # around to `(17, 8)` BOTH seamlessly trigger Brann's confession!
    brann_838_rb = (
        f'if $game_switches[{S_ARCHIVE_BRANN}]\n'
        '  pbMessage(_INTL("\\\\pf[BRANN,neutral]Brann: Keep Maren\'s Hymn Page dry, kid. The Hollow have most of the rest — nobody has all of it yet."))\n'
        '  pbMessage(_INTL("\\\\pf[BRANN,sad]Brann: Valen\'s arm is crystal to the shoulder. Whatever waits under Aurelia\'s drowned spires, face it with your eyes open."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[BRANN,neutral]Brann: Ilsa said you\'d be along, if you were the sort to be let in here. You\'re the sort. Sit."))\n'
        '  pbMessage(_INTL("\\\\pf[BRANN,neutral]Brann: I\'ll tell you, and then you can hit me if you like."))\n'
        '  pbMessage(_INTL("\\\\pf[BRANN,sad]Brann: The Concordance\'s Secret Articles. These are the originals. Maren\'s hand. Read them, or let me read them to you — it\'s quicker."))\n'
        '  pbMessage(_INTL("\\\\pf[BRANN,neutral]Brann: The Tuning is real. Every Festival, the Crown sings the Plates into tune, and it costs the one who wears it. It kills Sovereigns. Slowly. That\'s what the Accord\'s for. Not peace. Replacement."))\n'
        '  pbMessage(_INTL("\\\\pf[BRANN,sad]Brann: After the Fracture I reset the Crown\'s stone. I\'m the only man alive who can. I knew it was short. A splinter short. I never asked where the rest went. I made very sure I never asked."))\n'
        '  pbMessage(_INTL("(He looks at your chest. You haven\'t told him. He looks anyway.)"))\n'
        '  pbMessage(_INTL("\\\\pf[BRANN,sad]Brann: Valen\'s arm is crystal to the shoulder. He has weeks. Maybe the Festival."))\n'
        '  pbMessage(_INTL("\\\\pf[BRANN,neutral]Brann (drawing old vellum from an oilskin case — notes written as colours): The Hymn of Return. Maren\'s own copy. The Hollow have most of it. Nobody has all of it. Now you\'ve got the first page. Keep it dry."))\n'
        '  pfm_item(:MAREN_HYMN_PAGE, 1, "Maren\'s Hymn Page") if defined?(pfm_item)\n'
        '  pbMessage(_INTL("Obtained MAREN\'S HYMN PAGE! (Now you know what you\'ve been carrying.)"))\n'
        f'  $game_switches[{S_ARCHIVE_BRANN}] = true\n'
        f'  $game_variables[{V_CH17_STEP}] = 6 if $game_variables[{V_CH17_STEP}].to_i == 5\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Warden Brann Holloway', 'at': [17, 8],
        'pages': [{'graphic': {'sprite': 'BRANN', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': brann_838_rb}]}],
    })
    E.append({
        'type': 'event', 'name': 'Brann Reading Desk', 'at': [17, 9],
        'pages': [{'trigger': 'action', 'commands': [{'script': brann_838_rb}]}],
    })

    # Warm Hearth-Smith's Brazier beside Brann's Dais (Free Full Heal!)
    E.append({
        'type': 'event', 'name': 'Archive Vigil Brazier', 'at': [21, 8],
        'pages': [{'trigger': 'action', 'commands': [{'script': (
            'pbMessage(_INTL("Brann\'s smithy-lamp brazier keeps the damp three-hundred-year-old vault warm and dry."))\n'
            'if pbConfirmMessage(_INTL("Rest beside the Archive flame and restore your party\'s HP and PP?"))\n'
            '  pbSEPlay("Heal party", 80, 100)\n'
            '  pbFadeOutIn do\n'
            '    $player.heal_party if $player\n'
            '  end\n'
            '  pbMessage(_INTL("Your Pokémon look completely refreshed inside the quiet Accord Archive."))\n'
            'end'
        )}]}],
    })

    # Interactive Historical Accord Ledgers & Sealed Relic Vitrines (0 over_trigger — all on solid bases!)
    E.append(P6A._sign('Secret Articles Original Vitrine', [17, 6],
                       'THE SECRET ARTICLES (AF 1, MAREN\'S HAND) — Oilskin-sealed vellum bearing eighteen painted seals and one blank circle in the center: "Article XIX — One in Keeping."'))
    E.append(P6A._sign('NW Founding Ledger Stele', [7, 11],
                       'CONCORDANCE FOUNDING LEDGER — "Eighteen Kingdoms, eighteen Wardens, one Sovereign to bear the Choir\'s chord. Signed in Crownhaven\'s ashes, Year One After Fall."'))
    E.append(P6A._sign('NE Coastwatch Vault Log', [26, 11],
                       'COASTWATCH SEAL LOG — "Vault 838 submerged under the Sump tides in AF 14. Dry for the first time in three centuries following the Lucent Fault."'))
    E.append(P6A._sign('West Oilskin Ledger Table', [11, 20],
                       'WEST OILSKIN CASES — Crownhaven Sovereign Succession Rolls: fourteen Sovereigns listed, every term ending in the same curt marginal note: "Crystallization complete."'))
    E.append(P6A._sign('East Oilskin Ledger Table', [23, 20],
                       'EAST OILSKIN CASES — Hearthguild Ring Registry: "Cut from Crown grind, one ring to each seated Warden. One spare cut AF 290 — sulks on every hand; sent to B. Ore, Cragholm."'))

    # Archival Treasures tucked in the Sealed NW & NE Relic Alcoves
    E.append(P6A._item_ball([6, 12], 'WISEGLASSES', 'Item 838 WiseGlasses'))
    E.append(P6A._item_ball([28, 12], 'LIGHTCLAY', 'Item 838 LightClay'))
    E.append(P6A._hidden_item([11, 23], 'STARPIECE', 'Hidden 838 StarPiece'))

    P6A._seal_cells(Lr, TID_MANOR, [(17, 9), (17, 6), (16, 6), (18, 6), (21, 8), (7, 11), (26, 11), (11, 20), (23, 20)])
    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_MANOR, E, start=(17, 27), label='838 Accord Archive',
        check_rubric=False, outdoor=False,
        must_be_clear=[(17, 27), (17, 28), (17, 20), (17, 14), (17, 10), (15, 8), (19, 8), (7, 12), (26, 12)],
    )

    spec = {
        'id': 838,
        'name': 'Accord Archive',
        'parent': 821,
        'bgm': 'Cave',
        'field': 'MINDSCAPE',
        'tone': [-4, -4, 8, 8],
        'fog': {'name': 'prismfall_glass', 'opacity': 18, 'blend': 1, 'zoom': 200, 'sx': 0, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'SnapEdges': True,
            'MapPosition': [0, 14, 10],
            'BattleBack': 'indoor3',
        },
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }
    P6A._write_spec(838, Lr, spec, '838_accord_archive.yaml',
                    '# GENERATED by mapgen/layouts/batch6d_accord_archive.py (Batch 6D): 838 Accord Archive (35x30, TS 59, :MINDSCAPE, live from 821 at 17,27).\n')
    return Lr


# =================================================================================================
# Proof Sheet 231 Renderer (All 11 Overviews + 14 Live 1:1 512x384 Arrival & Hero-Landmark Viewports!)
# =================================================================================================
def _render_live_map(mid):
    """Render built MapNNN.rxdata with live character/follower sprites and ZERO magenta debug boxes."""
    os.environ['PRISMFALL_GFX'] = '/home/antigravity/pf_engine_run/game/Graphics'
    R.GFX = '/home/antigravity/pf_engine_run/game/Graphics'
    R._CHARS.clear()
    path = os.path.join(ROOT, 'maps_out', 'Data', f'Map{mid:03d}.rxdata')
    m = M.loads(open(path, 'rb').read())
    ts = R.tilesets()[m.tileset_id]
    tc = R.TileCache(ts)
    W, H = m.width, m.height
    data = m.data.data
    pri = ts['priorities']
    img = Image.new('RGBA', (W * 32, H * 32), (0, 0, 0, 255))
    high = []
    for z in range(3):
        for y in range(H):
            for x in range(W):
                tid = int(data[z, y, x])
                if tid <= 0:
                    continue
                t = tc.tile(tid)
                if t is None:
                    continue
                if tid < len(pri) and pri[tid] > 0:
                    high.append((x, y, z, t))
                img.alpha_composite(t, (x * 32, y * 32))
    # Composite live character & object sprites cleanly (skip graphic-less trigger/sign events -> 0 magenta boxes!)
    for ev in sorted(m.events.values(), key=lambda e: e.y):
        pg = R.initial_page(ev)
        if pg is None:
            continue
        g = pg.graphic
        if g.tile_id and g.tile_id >= 384:
            t = tc.tile(g.tile_id)
            if t is not None:
                img.alpha_composite(t, (ev.x * 32, ev.y * 32))
        elif g.character_name:
            f = R.charframe(g.character_name, g.character_hue, g.direction, g.pattern)
            if f is not None:
                if getattr(g, 'opacity', 255) < 255:
                    f = f.copy()
                    a = f.split()[3].point(lambda v: int(v * g.opacity / 255))
                    f.putalpha(a)
                px = ev.x * 32 + 16 - f.width // 2
                py = ev.y * 32 + 32 - f.height
                img.alpha_composite(f, (max(0, px), max(0, py)))
    for x, y, z, t in high:
        img.alpha_composite(t, (x * 32, y * 32))
    return img, W, H


def _crop_viewport_512x384(img, W, H, cx, cy):
    """Exact Pokémon Essentials 512x384 (16x12 tile) camera crop centered on tile (cx, cy), clamped to map bounds."""
    vw, vh = 512, 384
    mw, mh = W * 32, H * 32
    x0 = int(cx * 32 + 16 - vw // 2)
    y0 = int(cy * 32 + 16 - vh // 2)
    x0 = max(0, min(max(0, mw - vw), x0))
    y0 = max(0, min(max(0, mh - vh), y0))
    return img.crop((x0, y0, min(mw, x0 + vw), min(mh, y0 + vh)))


def render_proof_231():
    """Compose Proof Sheet 231 (width <= 1360px): all 11 full-map overviews + 14 live 1:1 512x384 viewports!"""
    mids = [743, 768, 804, 805, 806, 808, 770, 771, 850, 851, 838]
    titles = {
        743: '743 Antumbra Threshold',
        768: '768 Dreaming Quarter',
        804: '804 Barrow of Wardens',
        805: '805 Barrow Sanctum',
        806: '806 Giratina Reverse Depths',
        808: '808 The Hush',
        770: '770 Vigil',
        771: '771 Vigil PC',
        850: '850 Mothwell',
        851: '851 Mothwell PC',
        838: '838 Accord Archive',
    }
    rendered = {}
    for mid in mids:
        rendered[mid] = _render_live_map(mid)

    # 14 crisp 1:1 512x384 arrival & hero-landmark camera viewports!
    viewports = [
        (743, 38, 17, '743 Antumbra Threshold - Monolith Gateway & Uphill Falls (38, 17)'),
        (768, 34, 15, '768 The Dreaming Quarter - Exact 360 Cragholm Arrival (34, 15)'),
        (804, 24, 24, '804 Barrow of the Wardens - Sunken Nave & 18 Alcoves (24, 24)'),
        (804, 10, 15, '804 Barrow of the Wardens - Sableye Gem-Niche SABLENITE (10, 15)'),
        (805, 19, 13, '805 Barrow Sanctum - Nameless Altar GENGARITE & Sky-Door (19, 13)'),
        (806, 27, 11, "806 Giratina's Reverse Depths - Centered Origin Trial Arena (27, 11)"),
        (806, 27, 29, "806 Giratina's Reverse Depths - Reversal Bell & Walkways (27, 29)"),
        (808, 34, 28, '808 The Hush - Silent Mirror Pond & Dusk Monoliths (34, 28)'),
        (770, 38, 13, '770 Vigil - The Grave Glass & Twin Watchtowers (38, 13)'),
        (770, 23, 16, '770 Vigil - PC Forecourt & Siege News Board (23, 16)'),
        (771, 10, 10, '771 Vigil PC - Exact 512x384 Arrival (10, 10, 0px Void)'),
        (850, 29, 17, '850 Mothwell - PC Terrace, Bakery & Amber Canal Quay (29, 17)'),
        (851, 10, 10, '851 Mothwell PC - Exact 512x384 Arrival (10, 10, 0px Void)'),
        (838, 17, 11, '838 Accord Archive - Vaulted Library & Brann Dais (17, 11)'),
    ]

    try:
        font_h = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 15)
        font_s = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 12)
    except Exception:
        font_h = ImageFont.load_default()
        font_s = ImageFont.load_default()

    # Canvas width = 1280px (<= 1360px!)
    CW = 1280
    pad = 14
    # Overview grid: 6 cards on row 1 (743, 768, 804, 805, 806, 808) + 5 cards on row 2 (770, 771, 850, 851, 838)
    ov_cols = 6
    ov_w = (CW - pad * (ov_cols + 1)) // ov_cols  # 197px
    ov_h = 152
    ov_cap = 22
    header_h = 40
    sec2_h = 34
    vp_w, vp_h = 512, 384
    vp_cap = 22
    vp_rows = (len(viewports) + 1) // 2
    vp_gap_x = (CW - 2 * vp_w) // 3

    CH = (
        header_h
        + 2 * (ov_h + ov_cap + pad) + 10
        + sec2_h
        + vp_rows * (vp_h + vp_cap + pad) + pad
    )
    canvas = Image.new('RGB', (CW, CH), (18, 22, 32))
    draw = ImageDraw.Draw(canvas)

    draw.text((pad, 11),
              'POKEMON PRISMFALL - ACT IV/V BATCH 6D: ANTUMBRA CRYPTS, GIRATINA DEPTHS & WAYSTATIONS (11 MAPS -> 387 CERTIFIED)',
              fill=(232, 238, 250), font=font_h)

    # Draw 11 full-map overviews across 2 rows
    for idx, mid in enumerate(mids):
        r, c = (0, idx) if idx < 6 else (1, idx - 6)
        x = pad + c * (ov_w + pad)
        y = header_h + r * (ov_h + ov_cap + pad)
        draw.rectangle([x - 1, y - 1, x + ov_w, y + ov_h + ov_cap], fill=(28, 34, 48), outline=(66, 78, 104))
        img, mw, mh = rendered[mid]
        lbl = f'{titles[mid]} ({mw}x{mh})'
        draw.text((x + 4, y + 4), lbl[:28], fill=(214, 224, 245), font=font_s)
        thumb = img.convert('RGB')
        thumb.thumbnail((ov_w - 6, ov_h - 6), Image.Resampling.LANCZOS)
        tx = x + (ov_w - thumb.width) // 2
        ty = y + ov_cap + (ov_h - thumb.height) // 2
        canvas.paste(thumb, (tx, ty))

    y_sec2 = header_h + 2 * (ov_h + ov_cap + pad) + 12
    draw.rectangle([0, y_sec2 - 4, CW, y_sec2 + 24], fill=(26, 32, 46))
    draw.text((pad, y_sec2 + 2),
              'LIVE 1:1 512x384 (16x12 TILE) ARRIVAL & HERO-LANDMARK CAMERA VIEWPORTS (ZERO DOWNSCALING, LIVE SPRITES)',
              fill=(235, 240, 252), font=font_h)

    y_vp0 = y_sec2 + sec2_h
    for idx, (mid, cx0, cy0, cap) in enumerate(viewports):
        r, c = divmod(idx, 2)
        x = vp_gap_x + c * (vp_w + vp_gap_x)
        y = y_vp0 + r * (vp_h + vp_cap + pad)
        draw.rectangle([x - 2, y - 2, x + vp_w + 1, y + vp_h + vp_cap + 1], fill=(28, 34, 48), outline=(78, 92, 122))
        draw.text((x + 6, y + 4), cap, fill=(224, 232, 248), font=font_s)
        img, mw, mh = rendered[mid]
        crop = _crop_viewport_512x384(img, mw, mh, cx0, cy0).convert('RGB')
        canvas.paste(crop, (x, y + vp_cap))

    os.makedirs(os.path.dirname(PROOF_231_PATH), exist_ok=True)
    canvas.save(PROOF_231_PATH, optimize=True)
    print(f'  -> Saved Proof 231 ({CW}x{CH}px) to {PROOF_231_PATH}')


if __name__ == '__main__':
    print('=== Building Batch 6D Part C: Crownhaven Sealed Archive (838) ===')
    build_838()
    print('=== Part C COMPLETE (838 Accord Archive built & verified!) ===')
