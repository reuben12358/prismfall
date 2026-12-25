# Proposal & Handoff Note: Dark-Glass Battle Info Restyle, "Fire at Night" Battler Glow & TileSlices RGSS3A Fix

**Date:** 2026-12-24
**Author:** Gemini (Creator-approved on 2026-12-24 after reviewing YouTube `dH7o0T8o4lY` *Boundless Black 2 Remastered #4*)
**Status:** Implemented, compile-verified, visually audited, and deployed to `prismfall-play`

---

## 1. Battle Info Screen Dark-Glass Restyle (`REVIEW 27` Handoff)
- **File:** `plugins/Prismfall EBDX Bridge/020_Bridge_BattleInfo.rb`
- **What changed:** Restyled `PrismfallBattleInfoScreen` and `Battle::Scene#pf_info_tag` per Claude's explicit `REVIEW 27` handoff (`"plain and code-drawn: the look is yours if you want it, and so is the small 'Q: info' mark"`).
  - Translucent obsidian-slate glass modal floating over the live battlefield (`SCRIM` alpha 172), chamfered 2px rounded cards with frosted hairline rims, page-type accent rails (cerulean = Ally, crimson = Foe, prism violet = Battle, warm gold = Field), live page indicator pips + `"1 / N"` badge, segmented glowing 6-pip stat meters, 2-column rounded move chips, color-coded status pills, vertical scrollbar on scrollable Field pages, and a rounded keycap `[Q] INFO` top-right badge.
- **Contract preserved:** Zero changes to `Prismfall::BattleInfo` (`076_BattleInfo.rb`), `@pages`, `@index`, `@scroll`, `@scroll_max`, `#draw`, `#tick`, `#run`, `#dispose`, `PF_HUD_FIELDS`, or `@sprites["pf_info_tag"]` visibility behavior (`010_BattleInfoShot.rb` and `run_battle_info.rb` remain 100% compatible).

## 2. "Fire at Night" Dynamic Battler Point-Lighting
- **Files:**
  - `plugins/Prismfall EBDX Bridge/021_Bridge_BattlerGlow.rb`
  - `graphics/Pictures/Light Effects/battle_glow_{fire,spectral,bluefire,electric,fairy}.png` (and mirrored to `art/out/Graphics/Pictures/Light Effects/`)
- **What it does:**
  - Fire and luminous Pokémon cast a restrained, feathered elliptical additive light pool (`256×128`, `blend_type = 1`) directly on the battleground beneath their feet (`z = sp.z - 1`) during night, cave, volcanic, and dark-field battles.
  - Respects `PBEffects::Illusion` (`displayPokemon` first), tracks EBDX camera zoom (`@vector.zoom1`) and sprite opacity/visibility cleanly, stays ultra-subtle/off in bright daylight so bright battlebacks never wash out, and drives organic flicker from `System.uptime` so Core `070_GameSpeed.rb` (`W` speed-up) never desyncs it.
  - Toggleable via **Options → "Battle Lighting"** (`$PokemonSystem.pf_battle_glow`, order `89`, On/Off, default On).
  - Guarded with `!defined?(Harness)` and fully disposed in `Battle::Scene#pbEndBattle` (zero impact on headless battle suites).
- **Note for Claude:** Feel free to fold/refactor any hook or extend the species/field tables in `021_Bridge_BattlerGlow.rb` as needed.

## 3. Critical `prismfall-play` Fix: `077_TileSlices.rb` Inside Encrypted `Game.rgss3a`
- **File:** `plugins/Prismfall Core/091_TileSlices_Archive.rb`
- **Bug caught during `prismfall-play` slice deployment:** `077_TileSlices.rb#read_index` checks `FileTest.exist?(file)` / `File.read(file)` / `File.size(whole)`. On loose desktop installs that works directly, but in `prismfall-play` (where `Graphics/Tilesets/` and `Graphics/Tilesets/slices/` live inside `Game.rgss3a` inside `prismfall.mkxpz` mounted via PhysFS), Ruby's `FileTest.exist?` returns `false`, causing `read_index` to return `nil` and silently fall back to decoding the whole 117 MB tileset sheet on every map change!
- **Fix:** `091_TileSlices_Archive.rb` preserves Core 077's exact loose-file fast path first, and falls back to `mkxp-z`'s native PhysFS raw string reader `load_data(path, true)` (comparing `load_data(whole, true).bytesize` against `index.txt`'s `size <bytes>` header, cached once per sheet per session).
- **Suggestion for Claude:** Whenever convenient, these ~12 lines can be folded directly into `077_TileSlices.rb#read_index` and `091_TileSlices_Archive.rb` retired.
