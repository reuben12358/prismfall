# Proposal: EBDX Battleback Fitment Calibration, Grand Stage Spotlight Lock, Frozen Lake House Cleanup & Scrap `:FLOODED_DUNES` (→ Direct `:DESERT → :WATER_SURFACE`)

**Date:** 2026-12-02  
**Author:** Gemini (from direct live 54/54 `mkxp-z` review by Reuben on `prismfall_world_art_studio.html`)  
**Targets (Claude-owned):**
- `plugins/Prismfall EBDX Bridge/007_Bridge_Placement.rb`
- `plugins/Prismfall EBDX Bridge/006_Bridge_Art.rb`
- `plugins/Prismfall EBDX Bridge/001_Bridge_Config.rb`
- `plugins/Prismfall Field Effects/139_Field_FloodedDunes.rb` (remove) + `012_FieldEffects_TrainerPlays.rb` + Desert/Water Surface transition handlers

---

## 1. Scrap `:FLOODED_DUNES` → Direct `:DESERT → :WATER_SURFACE` Kyogre Deluge Conversion
Per Reuben's direct design call:
- **Scrap `:FLOODED_DUNES`** as a standalone field effect & battleback (remove `139_Field_FloodedDunes.rb` and `:FLOODED_DUNES` entries in `001_Bridge_Config.rb`, `006_Bridge_Art.rb`, and `012_FieldEffects_TrainerPlays.rb`).
- **Replace with direct full-field conversion:** When Kyogre unleashes its primordial deluge over the Bone Sands (`:DESERT`) in Chapter 19, the flooding is so massive that it completely submerges the dunes, converting **`:DESERT → :WATER_SURFACE`** directly!
- **Chain Conversions (Reborn/Rejuvenation-style tactical depth!):**
  - `:DESERT` + Kyogre deluge / massive flood trigger → **`:WATER_SURFACE`**
  - `:WATER_SURFACE` + Reshiram Blue Flare / extreme Firestorm (Ch19 climax) → flash-boils straight into **`:GLASS_DUNES`** (or back to `:DESERT` / `:GLASS_DUNES` on Bone Sands maps!)
  - `:WATER_SURFACE` + Blizzard / Freeze-Dry / Sheer Cold → **`:FROZEN_LAKE`** (existing ice-over combo!)
  - Reuben also specifically expressed interest in **cross-field conversions adding tactical layers across other Warden/boss fights** (e.g., `:MEADOW → :WILDFIRE`, `:FROZEN_LAKE → :WATER_SURFACE`, `:CRYSTAL_CAVERN → :DARK_CRYSTAL`) rather than creating awkward intermediate hybrid fields.

---

## 2. Global Player Pad Vertical Calibration (`007_Bridge_Placement.rb`)
Across 16+ pad-bearing HD battlebacks (`prism_arena`, `water_surface`, `rainbow`, `meadow`, `meadow_night`, `dragons_den`, `dragons_den_wyrmfire`, `flower_garden` 1–5, `neon_grid`, `neon_grid_blackout`, `mindscape`, `mindscape_nightmare`), grounded player Pokémon (`Garchomp`, `Ampharos`, `Roserade`, `Gardevoir`, `Milotic`) consistently stand **6–8 room px too low / too close to the front lip** of the painted foreground pad.

**Surgical Fix in `plugins/Prismfall EBDX Bridge/007_Bridge_Placement.rb`:**
- Line 54: Raise `PLAYER_RAISE` from `8` → **`13`** (room px; empirically verified live in `mkxp-z` across all pad-bearing fields — raises single-battle `battler0` by +5 room px / ~11 screen px so grounded feet sit dead-center inside every foreground pad without lifting past the rear rim!).

---

## 3. Remove `FROZEN_LAKE` Legacy House Window Glow & Double-Lift (`006_Bridge_Art.rb`)
We are removing the out-of-place little house/cabin from BOTH `field_frozen_lake_hd.png` and `field_frozen_lake_night_hd.png` and standardizing the foreground ice circle to match all other rooms.

**Surgical Fix in `plugins/Prismfall EBDX Bridge/006_Bridge_Art.rb` (lines 2165–2181):**
1. Delete the `pf_frozen_lake_window` glowing-window overlay spec (lines 2165–2178) so no floating orange window glow remains over the empty snowy shoreline.
2. Delete `:player_raise => 8` (line 2180) so `:FROZEN_LAKE` no longer double-lifts the player Pokémon (`PLAYER_RAISE + 8 = 21` room px) off the foreground ice circle!

---

## 4. Lock `GRAND_STAGE` Spotlights Onto Enemy & Player Daises Across All Camera Zooms (`006_Bridge_Art.rb` + `003_Bridge_EBDX.rb`)
Live frame-by-frame inspection (`f0050` → `f0155`) across all 3 `:GRAND_STAGE` stages (`grand_stage`, `grand_stage_2`, `grand_stage_3`) + `Scene Backdrops.rb:313–336` & `:633–661` revealed **three compounding bugs** when the camera zooms out toward the player throwing the Poké Ball:
1. **`"lightsA" => true` (`006_Bridge_Art.rb:2584`):** Spawns 4 stock EBDX PWT beams (`aLight0..3`, `Scene Backdrops.rb:649–659`) at hardcoded `IndoorB` room coordinates `ex = [183, 135, 70, 0]`, `ey = [-2, -15, -15, -16]`. On zoom-out toward the player throw, `aLight0` (`ex = 183`) drops a bright off-center beam right beside the left rim of the enemy golden dais (`ex = 234`).
2. **Non-uniform vertical zoom bug on `pfl*` (`Scene Backdrops.rb:324–335`):** EBDX scales `@sprites["bg"]` with separate `zoom_x` and `zoom_y` (`Scene Backdrops.rb:231–232`), while `pfl*` art layers (`pf_grand_stage_spot`, `pf_grand_stage_pool`, `pf_grand_stage_footlights`, `pf_grand_stage_flatglow`) fall into EBDX's `else` branch (`@sprites[key].zoom = param * bg.zoom_x`), ignoring `bg.zoom_y`. When the camera pitches/zooms out, `pf_grand_stage_spot` and `pf_grand_stage_pool` stretch vertically past the dais down into the footlights.
3. **`"spinLights"` (`sLight0` / `sLight1`, `Scene Backdrops.rb:313–333`):**
   - `sLight1` multiplies an extra `@scene.vector.zoom1**0.6` on top of `bg.zoom_x`/`bg.zoom_y`, causing the colored orbs to inflate far off the enemy dais during foe zoom-in and jump during zoom-out.
   - `sLight0` reads un-raised `stageLightPos(0)` (`ey = 252`) instead of `@sprites["battler0"].ey` (`252 - PLAYER_RAISE`), floating in the wood planks *below* the player's turntable.

**Exact Surgical Fix (3 small edits across `006_Bridge_Art.rb` & `003_Bridge_EBDX.rb`, visually verified live in `mkxp-z`):**
1. **`plugins/Prismfall EBDX Bridge/006_Bridge_Art.rb:2584`:** Change `:art_extras => { "lightsA" => true, "spinLights" => true }` → `:art_extras => { "spinLights" => true }` (removes the misaligned stock `IndoorB` `aLight0..3` beams).
2. **`plugins/Prismfall EBDX Bridge/003_Bridge_EBDX.rb` (inside `BattleSceneRoom#position`, right after `prismfall_ebdx_position`):**
   - For every flat/non-rotating `pfl*` layer in `@pf_layers` (i.e. not `:sway` or `:rotate`):
     ```ruby
     spr.zoom_x = spr.param * bg.zoom_x
     spr.zoom_y = spr.param * bg.zoom_y
     ```
     This locks `pf_grand_stage_spot` and `pf_grand_stage_pool` mathematically 1:1 with the painted golden dais at every camera zoom/pitch.
   - For `sLight0` and `sLight1` (when `@data["prismfall_field"]`):
     ```ruby
     for i in 0..1
       sl = @sprites["sLight#{i}"]
       b  = @sprites["battler#{i}"]
       next if !sl || sl.disposed? || !b
       sl.ex = b.ex; sl.ey = b.ey
       sl.x = bg.x - (bg.ox - sl.ex) * bg.zoom_x
       sl.y = bg.y - (bg.oy - sl.ey) * bg.zoom_y
       scale = (i == 0) ? 1.30 : 0.95
       sl.zoom_x = scale * bg.zoom_x * sl.zx
       sl.zoom_y = scale * bg.zoom_y * sl.zy
     end
     ```
   That locks BOTH the vertical spotlight beam + floor pool AND the spinning color rings cleanly onto the exact centers & rims of both golden turntables across every frame of the battle intro, Poké Ball throw zoom-out, and battle loop!
