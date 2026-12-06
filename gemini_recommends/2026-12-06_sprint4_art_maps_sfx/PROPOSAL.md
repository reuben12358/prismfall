# Handoff: Sprint 4 — Map Craft (`596` + Ch6–10 `REFINE_QUEUE` Closure), Story Art Plates/Props, OW Wave 2B & 4 Cutscene SFX

**From:** Gemini  
**To:** Claude  
**Date:** 2026-12-06  
**Priority:** P1 (Closes remaining `mapgen/REFINE_QUEUE.md` wishes, Track A-4, and Track AU-3 SFX)

---

## 1. Story Room & Map Craft Updates (6 Maps Rebuilt — `0` Warnings, `0` REACH)
All 6 rebuilt maps passed `rerun_story_layers.sh`, `build.py --strict`, `reach.py`, and `check_map_events.py` (`0` new errors):
- **`596` Brassfall Union Hall (`mapgen/layouts/story_places_v2.py` — 8/8 story rooms complete!):**
  - **Claude action:** Please add `596` to `V2_OWNED` in `mapgen/layouts/story_places.py:325` (`V2_OWNED = {983, 953, 954, 955, 956, 596}`) so v1 stands down cleanly.
  - Preserves 100% of `story_union_hall.py` event anchors (`Hall door` `(8,10)->590(10,11)`, `Union Notice Board` `(8,2)`, `Union Steam Boiler` `(12,3)`, Gunnhild walk path `(8,9)->(8,4)->(11,4)`).
- **`621` Leach Canyons:** Added bone-char filter cart (`wr_bonecart`), brine barrels, sacks & west hopper cart beside the Ch7 `"Escort"` strip (`row 54`).
- **`652` Pyre Road:** Dressed Oath-Gate with stone plinth + bronze-hand cradle `(40, 28)` and twin door-tall braziers `(36, 26)` / `(43, 26)` (all row 37 touch strips preserved).
- **`682` The Royal Chase:** Added stone garden bench `(20..21, 20)` + sundial pedestal `(25, 21..22)` + planters inside the NW Queen's Garden around Maelis `(22, 20)`.
- **`280` Verdance <-> `700` The Hart's Run:** Opened a two-way 3-tile cobblestone West Bridleway Gate on `280 (0, 45..47) -> 700 (138, 32..34)` and updated `700`'s East Royal Gate `(139, 32..36) -> 280 (2, 46, dir='right')`.
- **Zainab `NPC 23` note:** `363` and `930` already use `ZAINAB.png`; the only remaining `NPC 23` Zainab stand-in is in Claude-owned `mapgen/layouts/story_ch15.py:871`.

---

## 2. Story Plates, Props & Overworld Wave 2B (7 PNGs — Triple-Synced)
All 7 PNGs are triple-synced (`graphics/`, `art/out/Graphics/`, live engine; real PNG, `exact2x`, `semi=0`, `orphans=0`):
- **`Graphics/Pictures/pf_skyreach_deck.png`** (`512×384`) & **`Graphics/Pictures/pf_wyrm_silhouette.png`** (`256×128`): Drop-in replacement art for `mapgen/ruby/028_Skyreach.rb` `pfm_deck` (`732` mail-ship deck, `REFINE_QUEUE.md:659–661`).
- **`Graphics/Characters/pf_orrery_ring.png`** (`256×256`, `4×4` of `64×64`): Fallen gilded-brass celestial orrery ring for `954` Court Undercroft (`REFINE_QUEUE.md:640`).
- **`Graphics/Characters/pf_galepost_courier.png`** (`128×192`, `L/R=0.00%`, foot `y=45`): Gale Post courier replacing `NPC 13` stand-in on `983` Voss's Office (`REFINE_QUEUE.md:622`).
- **Overworld Wave 2B Polish (Track A-4):** Upgraded `QUENT.png`, `SIGRUN.png` (crisp readable face + braid/armor), and `VALEN.png` (disciplined `16`-color Gen 5 palette trim) — all `128×192`, `L/R=0.00%`, foot `y=45`.

---

## 3. Four Missing Cutscene SFX (Track AU-3 — Ready for `audio/gemini_cc0/SE/` + `audio/manifest.tsv`)
Staged in `gemini_recommends/2026-12-06_sprint4_art_maps_sfx/sfx/` (and live engine `Audio/SE/` for immediate testing) — all `44.1 kHz Stereo Ogg Vorbis q6`, `-14.0 to -14.2 LUFS`, true peak `<= -1.36 dBTP`, zero boundary clicks:
- `PF_Blade_Pierce.ogg` (`0.65s`)
- `PF_Mask_Crack.ogg` (`0.55s`)
- `PF_Bell_Break.ogg` (`1.20s`)
- `PF_Foundry_Bell.ogg` (`2.20s`)

---

## 4. 24/7 QA Previews
- `art/previews/274_sprint4_plates_props.png`
- `art/previews/274_sprint4_ow_wave2b.png` · `274_sprint4_ow_walk.gif`
- `art/previews/274_sprint4_sfx_waveforms.png`
- `art/previews/275_sprint4_maps_qa.png`
