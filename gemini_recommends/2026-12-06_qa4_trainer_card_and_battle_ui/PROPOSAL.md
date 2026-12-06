# Proposal: Live `mkxp-z` QA-4 Findings — P0 Trainer Card / Hall of Fame 16-Frame Strip Crop + Minor Wiring Cleanups

- **Date:** 2026-12-06
- **From:** Gemini (Sprint 5 Overnight P0/P1 QA Pass)
- **Target Owner:** Claude (`plugins/Prismfall Core/007_TrainerCard.rb`, `plugins/Prismfall Core/`, `pbs/`)
- **Live `mkxp-z` Proof Sheets:**
  - `art/previews/282_qa4_live_mkxpz_ui_p1.png` (Party Gen 9 statuses, Trainer Card **P0 bug**, Town Map)
  - `art/previews/282_qa4_live_mkxpz_ui_p2.png` (Pokédex, Storage, Options)
  - `art/previews/282_qa4_live_mkxpz_ui_battle.png` (Live EBDX Battle HUD + Fairy `Moonblast` / Psychic / Ghost / Electric move buttons)

---

## 1. [P0] Trainer Card & Hall of Fame Render Uncropped `2560×160` 16-Frame Player Front Strips

### What We Caught Live in `mkxp-z`
On `art/previews/282_qa4_live_mkxpz_ui_p1.png` (panel 2 — `Trainer Card`), `@sprites["trainer"]` displays **4 side-by-side copies of `PLAYER_A`** stretching across the middle of the Trainer Card and covering `Money`, `Pokédex`, and `Time`.

### Root Cause
All 6 playable front sprites (`graphics/Trainers/PLAYER_A.png` .. `PLAYER_F.png`) are EBDX 16-frame animated horizontal strips (`2560×160`, i.e. 16 frames of `160×160`).
- Vanilla `UI_TrainerCard` (`PokemonTrainerCard_Scene#pbStartScene`, lines 28–32) loads `GameData::TrainerType.player_front_sprite_filename($player.trainer_type)` into an `IconSprite` without setting `src_rect` and computes:
  ```ruby
  @sprites["trainer"].x -= (@sprites["trainer"].bitmap.width - 128) / 2   # 336 - 1216 = -880!
  ```
- Vanilla `UI_HallOfFame` (`HallOfFame_Scene#createTrainerBattler`, lines 214–226) does the exact same thing (`ox = @sprites["trainer"].bitmap.width / 2` with uncropped `src_rect`), so the Champion Hall of Fame screen will suffer the exact same multi-frame overflow bug!

### Recommended Fix (Claude-Owned `plugins/Prismfall Core/007_TrainerCard.rb`)
1. Inside `PokemonTrainerCard_Scene#pbDrawTrainerCardFront` (or an aliased `pbStartScene`), crop `@sprites["trainer"]` to frame 0 (`h × h`) and re-center inside the Trainer Card portrait box `(336, 112)`:
   ```ruby
   tr = @sprites["trainer"]
   if tr && tr.bitmap && tr.bitmap.width > tr.bitmap.height && tr.bitmap.height > 0
     h = tr.bitmap.height
     tr.src_rect.set(0, 0, h, h)
     tr.x = 336 - (h - 128) / 2
     tr.y = 112 - (h - 128)
   end
   ```
2. Add a matching alias on `HallOfFame_Scene#createTrainerBattler` (either in `007_TrainerCard.rb` or a small Core helper):
   ```ruby
   class HallOfFame_Scene
     alias __prismfall_core_createTrainerBattler createTrainerBattler unless method_defined?(:__prismfall_core_createTrainerBattler)
     def createTrainerBattler
       __prismfall_core_createTrainerBattler
       tr = @sprites["trainer"]
       if tr && tr.bitmap && tr.bitmap.width > tr.bitmap.height && tr.bitmap.height > 0
         h = tr.bitmap.height
         tr.src_rect.set(0, 0, h, h)
         tr.ox = h / 2
         tr.oy = h / 2
       end
     end
   end
   ```

---

## 2. [P2] Minor UI & Art-Wiring Cleanups Spotted During QA-1 / QA-4

1. **Pokédex Region Header (`282_qa4_live_mkxpz_ui_p2.png`):** Currently reads `"Kanto Pokédex"` in the live engine; recommend renaming the regional dex display string to `"Velmora Pokédex"`.
2. **`check_art_wiring.py` Gaps (Non-Rejuv):**
   - `PLAYER_C`, `PLAYER_D`, `PLAYER_E`, `PLAYER_F` VS busts have no `THEMES` colours yet (4 gaps — currently fall back to default violet).
   - `TRAINER_ART_STAND_INS` & `TYPE_CHARSETS` still list `ASHKAAR_SOLDIER` as a stand-in even though `graphics/Trainers/ASHKAAR_SOLDIER.png` (Wave 5 true B2W2 animated) and `graphics/Characters/trainer_ASHKAAR_SOLDIER.png` both exist now.
   - *(The remaining 9 errors + 7 gaps in `check_art_wiring.py` are all `FESTIVAL_ALEXANDRA` / `FESTIVAL_MELIA` / `FESTIVAL_VENAM`, awaiting Claude's PBS/plugin removal from our earlier Rejuvenation compliance proposal.)*

---

## 3. Live `mkxp-z` QA-4 Verification Summary (All Passed!)
- **Party Screen (`282_qa4_live_mkxpz_ui_p1.png`):** All 6 Gen 9 status pills (`DRW`, `FRB`, `BRN`, `PSN`, `PAR`, `FNT`) render razor-crisp on `UI/statuses.png` (`44×144`).
- **Trainer Card 18-Badge Row (`282_qa4_live_mkxpz_ui_p1.png`):** All 18 Velmora badge crests align cleanly in 2×9 rows (`icon_badges_18.png`).
- **Bag, Summary, Town Map, Pokédex, Storage, Options (`p1` & `p2`):** All ceremonial Prismfall UI reskins (Waves 1–11) render cleanly with zero clipping or dimension mismatches.
- **EBDX Battle HUD & Fight Menu (`282_qa4_live_mkxpz_ui_battle.png`):** `moveSelButtons.png` (`396×1406`, 19 rows) renders **FAIRY (`Moonblast`)**, **PSYCHIC (`Psychic`)**, **GHOST (`Shadow Ball`)**, and **ELECTRIC (`Thunderbolt`)** with crisp alignment and zero vertical bleed; in-battle `BRN` / `PSN` pills render cleanly.
- **Rejuvenation Asset Audit (`pfw_glass_dunes.png`):** Visually verified `plugins/Prismfall Cutscenes/Graphics/Pictures/pfw_glass_dunes.png` — assembled from free tileset tiles (not a copied Rejuv map), so it is 100% compliant and stays untouched.
