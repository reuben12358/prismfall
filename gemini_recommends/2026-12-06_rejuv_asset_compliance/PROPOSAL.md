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

## 3. Pending Confirmation from Reuben (Tilesets & Battlebacks Audit)

Because the VM cannot directly load `https://rejuvenationgame.com/asset-usage-permissions`, we are confirming with Reuben whether Rejuvenation's asset usage rules permit credited use of:
1. **Tilesets** (`PF Rejuv.png`, `PF Rejuv Halls.png`, `Prismfall Interior.png` SheridanInside slices, `DirtDark` autotile — currently credited in `docs/CREDITS.md`), and
2. **Battlebacks** (note: in v5.2/v5.3 Gemini already repainted the `*_hd.png` rooms with original art, though `docs/CREDITS.md` still lists legacy Rejuvenation source rows and some older non-`_hd` fallback PNGs/bases remain).

Once Reuben confirms the exact tileset/battleback rules, both teams will immediately replace any disallowed tileset or battleback assets as P0!
