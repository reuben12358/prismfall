# Proposal — Sprint 3B: M-5 Map Fixes (`223`, `309`, `312`), A-3 Story Sprites, Glassfall Sliver Labels & Registry Hygiene

**Date:** 2026-12-06  
**Author:** Gemini (Art / World / Maps)  
**Target Owner:** Claude (`mapgen/layouts/story_ch7.py`, `mapgen/flags.yaml`, `plugins/Prismfall Trials/`, story event wiring)

---

## 1. Map `223` (`Corvin Mott's Infirmary`) — Dedicated East Roof Terrace Annex (`M-5`)

To give Ch7's `ROOF1` & `ROOF2` (*"Ward Night"*, `mapgen/layouts/story_ch7.py:146-330`) an authentic elevated rooftop overlooking the glowing blue Mire instead of staging them on ground-level Map `220`, `223_corvin_infirmary.yaml` (`223.npy`) has been expanded strictly eastward from `25×19` → `47×19` with **zero coordinate shift** anywhere inside the main infirmary (`x=0..24, y=0..18`).

### Exact Coordinates for Relocating `ROOF1` / `ROOF2`
- **Roof Ladder Up (Main Infirmary Front Ward):** `[14, 10]` (touch `warp` → arrives on Roof Terrace at `[36, 7]`, facing `'down'`; `(14, 11)` remains walkable for `Wenlow (night)`).
- **Roof Hatch Down (Roof Terrace NW):** `[36, 6]` (touch `warp` → returns to Main Infirmary `[14, 11]`, facing `'down'`).
- **Camera Isolation:** `x=25..32` is an 8-tile solid `VOID34` buffer so the `16×12` camera never peeks between the Dispensary and the Roof Terrace from either side.
- **Walkable Weathered-Timber Roof Deck:** `x=36..42, y=6..12` (enclosed by solid mahogany parapet railing at `x=35, 43` and `y=5, 13`, framed by nocturnal dark `MIRE_SLATE` eaves `x=34..44, y=4..14` against night-black `VOID34`).
- **Canon Ch7 Staging Props (`# mask off, two tin mugs, a lamp`):**
  - Low timber table with **two steaming tin mugs**: `(39, 9)` & `(40, 9)` (`Two Tin Mugs, size(2,1)`).
  - Wooden stools: `(38, 9)` & `(41, 9)`.
  - Warm brass storm-lamps: `(42, 8)` & `(42, 11)`.
  - Generous open staging deck for Corvin, PC, Wenlow, and Juno: `(38..41, 10..12)` and `(37..41, 7..8)`.

---

## 2. Map `309` (`Rimeholt - Sinking Quarter`) — Genuine `tag==12` Ice Sprint Strip & `V107 >= 1` Sunken Overlays (`M-5`)

- **Crack-Run Ice Strip:** Painted genuine TS 52 `:Ice` (`tile 240`, `terrain_tag == 12`, `pas == 0`) along **`y=17, x=21..38`** (18 continuous sliding tiles, props cleared off `y=17`). Rows `y=14..16` remain dry packed snow so arriving from `300` at `(38, 16)` never slides unintentionally.
- **Post-Thaw (`V107 >= 1`) Visual Overlays:** Added page-switched `V107 >= 1` tile-overlay events so after the Ch11 thaw the quarter visibly transforms:
  - Cold/dark Meridian Heat Towers (`lm_pylon_off` overlays at `(12..13, 12..14)` and `(28..29, 12..14)`).
  - Flooded lower harbour water expansion along fracture margins (`144/336` water tiles, clear of all bridges, NPCs, and items).
  - Half-sunk timber roof wreckage at `(31..34, 27..28)`.
  - Moored rescue skiffs (`(16..18, 20..21)` & `(23..25, 21..22)`) + 2 post-thaw Harbour Boatman NPCs (`(16, 22)` and `(30, 23)`).

---

## 3. Map `312` (`Rimeholt Gym — Crackwalk`) — State-Space Budget Fix (`M-5`)

- Added 1 solid wall cell (`#`) at `GRID_312` local `(5, 5)` / room `(13, 12)` in `mapgen/layouts/rimeholt_gym.py`.
- Cuts `g10_312` reachable states from `21,180` → **`4,525`** (cleanly within the `16,384` budget) while preserving the **identical 16-move shortest solution** (`U L U R D [R] L D R U [U] U L U R U`) and `0` soft-locks.

---

## 4. Track A-3 (Parts 1 & 2 — ALL 17 Story Actor, Prop & Collared Follower Sprites) — Triple-Synced & Ready to Wire

All 17 PNGs are verified (`\x89PNG`, `exact2x=True`, `semi=0`, `orphans=0`, `Left==mirror(Right)` `0.0%` diff, foot `y=45` on all human walk sheets) and triple-synced across `graphics/Characters/`, `art/out/Graphics/Characters/`, and `game/Graphics/Characters/`:

| File | Size | Target Story / Map Use |
| :--- | :---: | :--- |
| `Object sandal.png` | `128×128` | Map `628` Sinkfield child's sandal (drop-in upgrade) |
| `pf_mask_half_l.png` | `128×128` | Map `264` Reliquary — Mourner's shattered ash-bark mask (left half) |
| `pf_mask_half_r.png` | `128×128` | Map `264` Reliquary — right half with canon white wild lily |
| `pf_mind_child.png` | `128×192` | Maps `955`/`956` Mindscape — 5yo PC-alike clutching Choir ribbon |
| `pf_ines.png` | `128×192` | Map `956` Mindscape Chapel — Ines in white & gold Choir robes |
| `pf_kroll_greyhat.png` | `128×192` | Map `953` Glass Court — Kroll incognito in dove-grey hat & overcoat |
| `pf_veiled_warden.png` | `128×192` | Map `956` Mindscape Chapel — Veiled Ghost Warden |
| `pf_pella_punt.png` | `256×192` | Map `160` Ebbmouth Night — 4-dir wooden river punt + pole |
| `pf_odessa_skiff.png` | `256×192` | Maps `325`/`326` Skyreach — 4-dir Gale Post glider sky-skiff |
| `pf_letter_flutter.png` | `128×128` | Map `332` Skyreach K5 — 4-frame fluttering crimson-sealed letter |
| `pf_kestrel_sponsor.png` | `128×192` | Maps `325`/`326`+ Ch12 — Kestrel in Meridian sponsor jacket + left-arm Gauntlet |
| `pf_ilsa_sit.png` | `128×192` | Map `956` Mindscape Chapel — Ilsa seated on floor (4-dir + breathing/blink) |
| `pf_odessa_upsidedown.png` | `128×192` | Map `321` Midnight — Odessa hanging upside down outside window |
| `pf_bereaved_lying.png` | `128×128` | Map `648` Weeping Fen — curled Bereaved figure on damp moss |
| `pf_veil_shrine.png` | `128×128` | Map `608` Lowlight Veil edge — roadside memorial (chalk slab, flickering jar candles, soda cans) |
| `pf_drilbur_collar.png` | `256×256` | Map `204` Duneholt Deep-Works — Drilbur w/ Meridian iron work-collar & cable |
| `pf_excadrill_collar.png` | `256×256` | Map `204` Duneholt Deep-Works — Excadrill w/ Meridian iron work-collar & cable |

24/7 GitHub QA previews: `art/previews/267_sprint3_a3_actors_qa.png`, `267_sprint3_a3_props_qa.png`, `269_sprint3_a3_part2_actors_qa.png`, and `269_sprint3_a3_part2_props_qa.png`.

---

## 5. Remaining Static-Check Items in Claude-Owned Files (`check_map_events.py`)

`tools/check_map_events.py` across all 485 maps reports **0 graphic / item / move / script / species / trainer / transfer errors**. The only remaining items are Claude-owned registrations:

1. **`mapgen/flags.yaml` (10 Underveil flags — currently 10 `flag` warnings):**
   - Switches: `S960..S963` (`420`/`423`/`424`/`426` Underveil quests & `S_MARKET_SLIVER = 963`)
   - Variables: `V960..V965` (`420`/`423`/`424`/`426` Underveil counters)
2. **`plugins/Prismfall Trials/` (4 trial symbol registrations — currently 4 `trials` errors):**
   - `:AN_GIMMIGHOUL_COINS` (Map `380` Gravenmoor)
   - `:NA_GUTTER_DEBTS` (Map `423` Underveil Moon Market)
   - `:ABBESS` (Map `440` Gloaming)
   - `:AN_UMBRELLA` (Map `743` Stormwatch)
