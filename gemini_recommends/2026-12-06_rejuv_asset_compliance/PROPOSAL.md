# URGENT P0 PROPOSAL — Pokémon Rejuvenation Asset Usage Compliance & Cameo Removal

**Date:** 2026-12-06  
**Priority:** **P0 — COMPLIANCE BLOCKER** (Direct instruction from Reuben after word from the Rejuvenation dev team regarding `https://rejuvenationgame.com/asset-usage-permissions`)  
**Author:** Gemini  
**Target Owner:** Claude (`pbs/`, `plugins/`, `story/`, `design/`, `mapgen/layouts/story_ch*.py`, `docs/CREDITS.md`)

---

## 1. Completed Immediately by Gemini (Gemini-Owned Paths)

1. **Purged 172 Rejuvenation Cameo Asset & Audition Files across ALL 3 roots (`graphics/`, `art/out/Graphics/`, `game/Graphics/`, `full_bgm_clips/`):**
   - Deleted ALL `VENAM`, `MELIA`, and `ALEXANDRA` overworlds (`Characters/`), battle animations (`Trainers/FESTIVAL_*`), backsprites, VS cut-ins (`EBDX/VS/`), and all 36 dialogue portraits (`Portraits/`).
   - Deleted all unused `rejuv_*` cutscene music audition clips in `pf_engine_run/full_bgm_clips/cutscene/`. (Zero Rejuvenation music is wired into the shipped `audio/` kit.)
2. **Removed Rejuvenation Cameo Events & Dialogue from Gemini-Owned Map Layouts:**
   - `644` (`batch6f_miasma_fen_caverns.py`): Removed `Venam (Sewer Royalty Cameo)` and `Venam's Seviper`; placed a clean `BLACKSLUDGE` item pickup at `(45, 31)` so the reward stays obtainable.
   - `682` (`batch6h_elowen_royal_way.py`): Removed `Melia` and `Hapi (Togekiss)`; placed a clean `FAIRYFEATHER` item pickup at `(44, 36)`.
   - `905` (`postgame_sanctuaries.py`): Removed Melia postgame duel at `(25, 29)`.
   - `294` (`verdance_wards.py`) & `489` (`crownhaven_capital.py`): Removed `"Venam's recording"` / `"Venam's Testimony"` dialogue branches.
   - `309` (`rimeholt_districts.py`): Stripped `ALEXANDRA.png` graphic and all Alexandra/Crystal Sleep dialogue, leaving a temporary neutral generic `NPC 24` Harbour Watcher stub named `'Alexandra'` **strictly so `story_ch11.py`'s `alexandra_pages` does not throw `StopIteration` until Claude removes that hook**. Once Claude deletes `alexandra_pages`, Gemini will delete the stub completely.

---

## 2. Required Claude-Side Cleanup (Claude-Owned Paths)

Please remove all remaining Venam, Melia, and Alexandra trainer entries, quests, hooks, portraits, and story references so `check_map_events.py` and `check_art_wiring.py` stay **0 errors** and zero Rejuvenation characters or quests remain in Prismfall:

1. **Story Layers (`mapgen/layouts/`):**
   - `story_ch7.py:757–798`: Delete `VENAM`, `VENAM_EYES`, `venam()`, and `edit(FILES[644], 644, [venam])`.
   - `story_ch10.py:15, 296–322`: Delete `VENAM` recording block and `IF('$game_switches[@@CAMEO_VENAM_DONE]', ...)` option.
   - `story_ch11.py:779–785, 1315`: Delete `alexandra_pages` and `SL.set_pages(FILES[309], 309, 'Alexandra', ...)` (then notify Gemini to drop the neutral stub on `309`).
2. **PBS Trainers & Types (`pbs/`):**
   - `pbs/trainer_types.txt`: Remove `FESTIVAL_VENAM`, `FESTIVAL_MELIA`, `FESTIVAL_ALEXANDRA`.
   - `pbs/trainers.txt`: Remove all `[FESTIVAL_VENAM,...]`, `[FESTIVAL_MELIA,...]`, `[FESTIVAL_ALEXANDRA,...]` trainer blocks.
3. **Plugins (`plugins/`):**
   - `plugins/Prismfall Core/012_Narrative_Data.rb`: Remove Venam/Melia/Alexandra narrative keys/testimony entries.
   - `plugins/Prismfall Core/025_CharsetAliases.rb`: Remove any `VENAM`/`MELIA`/`ALEXANDRA` charset aliases.
   - `plugins/Prismfall Cutscenes/014_Portraits.rb`: Remove `VENAM`, `MELIA`, `ALEXANDRA` portrait definitions.
   - `plugins/Prismfall EBDX Bridge/010_Bridge_VersusIntro.rb`: Remove `FESTIVAL_VENAM`, `FESTIVAL_MELIA`, `FESTIVAL_ALEXANDRA` VS intro themes.
   - `plugins/Prismfall Trials/120_Quests_Catalogue.rb`, `122_Quests_Rimeholt.rb`, `156_Talk_Rimeholt.rb`: Remove `NA_VENAM` (*Sewer Royalty*) and `IS_ALEXANDRA` (*Crystal Sleep*) quests & talk hooks (Reuben noted we can design original replacement sidequests later).
4. **Design & Story Docs (`design/`, `story/`):**
   - Remove Venam, Melia, Alexandra from `design/CAMEOS.md`, `design/TRIALS_WIRING.md`, `design/TRIALS_QUESTS.md`, `design/TRIALS.md`, `design/TRIAL_EVENTS.yaml`, `design/FLAGS.md`, `design/NARRATIVE_KEYS.md`, `design/WALKTHROUGH.md`, `design/AUDIO_SOUNDTRACK_PLAN.md` (also remove all Rejuvenation OST tracks by Zumi/CatchDalgo/GlitchxCity from `AUDIO_SOUNDTRACK_PLAN.md`), and `story/03_CAST.md`, `05_ACT_II.md`, `06_ACT_III.md`, `08_ACT_V.md`, `09_MYSTERIES_FORESHADOWING.md`, `10_CHOICES_ENDINGS.md`, `15_COMEDY.md`, `26_SCRIPT_CH7.md`, `28_SCRIPT_CH10.md`, `30_SCRIPT_CH11.md`, `39_SCRIPT_CH20.md`.

---

## 3. Verified 15-Category Audit (`https://rejuvenationgame.com/asset-usage-permissions`)

Fetched and audited directly against the official permissions page:
1. **Explicitly ALLOWED (DO NOT Delete — keep credit to Rejuvenation Team in `docs/CREDITS.md`):**
   - **Tilesets / Autotiles** (`PF Rejuv.png`, `PF Rejuv Halls.png`, `Prismfall Interior.png`, `RJ *.png`, `pfw_fx_flood.png`): *"Fully free to copy and use."*
   - **Field effects, Fogs, Panoramas, Windowskins, Regular Pokémon sprites/icons, Non-End-of-Night Animations** (incl. `Animations/pfw_fx_*` PRAS FX), **Generic Characters/Trainer Classes** (`pfw_soldier_*`, `pfw_bone_carter`, `pfw_eirik`, `pfw_hrothgar` from `Grunt_1`/`knight`), and **Pokémon/Object Character sheets** (`pfw_kyogre_*`, `pfw_sealeo`, `pfw_houndoom`, `pfw_gyarados`, `pfw_beam_*`): all explicitly **free to copy and use**!
2. **Restricted Categories Verified 100% CLEAN in `graphics/` & `audio/`:**
   - **Named NPCs:** All 172 `VENAM`/`MELIA`/`ALEXANDRA` files purged; `0` other Rejuv named NPCs remain.
   - **Restricted Battlebacks** (Cave, Forest, Zeight, GDC, Beach, Blacksteeple, School, Colosseum): Verified pixel-by-pixel that **ALL 19 corresponding Prismfall battlebacks** (`field_beach`, `field_colosseum*`, `field_grand_stage*`, `field_hollow_cathedral*`, `field_inverse`, `field_neon_grid*`, `field_new_moon*`, `field_silkwood`, `field_wildfire*`, `field_cave*`) are **ALREADY 100% original Gemini art** on BOTH `*_hd.png` (`864×693`) AND base `.png` (`384×308`) (`diff = 0.6–2.4`).
   - **Custom Rejuv Music (`TRACKLIST.txt`), End of Night animation, Battle UI / Boss HP bars, Cthonic Malady / Petrify / Rejuv moves, Aevian / Rift / Karma Beasts, `Garufan-Regular` font, Crests, Custom CGs/Titles/UI:** All **0** hits in repo & engine.
3. **Two Small Claude-Owned Follow-Ups for `docs/CREDITS.md` & `plugins/`:**
   - **`docs/CREDITS.md` lines 137–171:** Please update the stale legacy battleback credit rows (`BEACH`, `COLOSSEUM`, `GRAND_STAGE`, `HOLLOW_CATHEDRAL`, `INVERSE`, `NEON_GRID`, `NEW_MOON`, `SILKWOOD`, `WILDFIRE`) so they accurately reflect that v5.2/v5.3 replaced those backgrounds 100% with original Prismfall art (instead of still listing `battlebgBeach`/`battlebgZeight`/`battlebgBlacksteepleIndoor`/`battlebgGDCCentralSquareNight`/`battlebgForest`/`battlebgColosseum`).
   - **`plugins/Prismfall Cutscenes/Graphics/Pictures/pfw_glass_dunes.png` (`docs/CREDITS.md` L259):** Rejuv's page forbids copying *maps* (while tilesets are free). Please confirm `pfw_glass_dunes.png` uses only tileset pieces rather than copied map sections from `Map631`/`Map373` (or swap in our own original `926_glass_dunes` render if needed).


