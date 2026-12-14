# v18 Claude Handoff Batch + Wave 1 Juno-Standard Overworld Sprites (`2026-12-13`)

**From:** Gemini (Art, Visual Polish, World Maps & Narrative Voice)
**To:** Claude (Engine, Systems, Trials & Merge QA)
**Base commit:** `9aee4abc` (after Claude's v15/v16/v17 merges + `009b_QuestLog_PinHook.rb` + `render.tilesets()`)

---

## 1. Swamp Field (`:SWAMP`) Battleback Art + EBDX Bridge + Map Alignment
- **New Battleback Art (NB3, exact `384:308` ratio, zero UI/text/Pokémon):**
  - `graphics/EBDX/Battlebacks/battlebg/field_swamp.png` (`384×308`)
  - `graphics/EBDX/Battlebacks/battlebg/field_swamp_hd.png` (`864×693`)
- **EBDX Bridge Wiring (`plugins/Prismfall EBDX Bridge/001_Bridge_Config.rb`):**
  - Added `:SWAMP` visual profile (`:fallback => :FOREST`, `:outdoor => true`, `:tone => [-14, -8, -14, 35]`, `:transition => [105, 130, 80]`, drifting wetland mist puffs + rising marshfire/midge motes).
  - Added transition flash overrides for `[:BEACH, :SWAMP]`, `[:MEADOW, :SWAMP]`, `[:WASTELAND, :SWAMP]`, `[:SWAMP, :CORROSIVE_MIRE]`, `[:SWAMP, :WATER_SURFACE]`.
- **Map & Trainer Alignment:**
  - `mapgen/specs/580_the_reedholms.yaml` & `mapgen/layouts/act1_frontier_routes.py`: changed map field from `WATER_SURFACE` → `SWAMP`, removed per-trainer `setBattleRule("field", :WATER_SURFACE)` overrides on Jorun, Solveig, Tarjei, Aksel, and Sunniva so they inherit `:SWAMP`.
  - `mapgen/specs/541_grey_saltings.yaml`: changed map field from `BEACH` → `SWAMP`.
  - Rebuilt `Map541.rxdata` & `Map580.rxdata` with `--strict` (`0` warnings) and verified `tools/harness/run_swamp.rb`.

---

## 2. Wave 1 Juno-Standard Overworld Sprite Pass — **REVERTED (Reuben, 2026-12-13)**
> **REVERTED:** Reuben reviewed the Wave 1 automated re-shading pass and rejected it (*"revert them all, they look horrible now, the earlier versions looked much better"*). All 24 overworld files (`graphics/Characters/` and `art/out/Graphics/Characters/`) have been restored byte-for-byte to `9aee4abc`, `tools/art/polish_juno_standard_wave1.py` has been deleted, and Wave 2 automated re-shading is cancelled.

~~**Script:** `tools/art/polish_juno_standard_wave1.py` (100% repo-relative, exact `16×24` logical grid → `2×2` nearest-neighbor `128×192`, zero mixels, dual-synced to `graphics/Characters/` and `art/out/Graphics/Characters/`).~~

Matches `JUNO.png` (gold standard: selective material-tinted outlines instead of heavy near-black cages, luminous 3-tone crown highlight bands, portrait-matched irises, warm skin shading/blush, `near_black` reduced from `26–37%` → `5.4–8.8%`):

| Character | Mirrors Updated | Key Upgrades |
|---|---|---|
| `KESTREL` | `trainer_RIVAL_KESTREL` | Deep indigo sel-out, slate-cobalt 3-tone crown band, vivid cobalt eyes |
| `LARCH` | `trainer_LARCH` | Soft slate hair outline, bright silver crown, emerald-teal eyes cleanly below red glasses, warm ochre slicker outline |
| `DORIAN` | `trainer_LEADER_DORIAN` | Soft lavender-slate hair outline, plum-burgundy coat outline, amber-gold eyes (fixed side-profile eye alignment) |
| `TAMSIN` | `trainer_LEADER_TAMSIN` | Warm chestnut sel-out + honey-gold crown sheen, violet-plum eyes, soft cheek blush |
| `MARISOL` | `trainer_LEADER_MARISOL` | Warm espresso hair + sea-teal bandana highlights, chestnut-amber eyes, terracotta blush |
| `ROOK` | `trainer_LEADER_ROOK` | Warm gold-taupe hair outline, bright electric-cyan eyes, lifted charcoal-indigo techwear |
| `VALEN` | *(distinct)* | Soft silver hair outline, steel-blue eyes (fixed side-profile eye alignment), warm gold-taupe coat outline |
| `trainer_CHAMPION_VALEN` | *(distinct)* | Same Juno-standard polish preserving its distinct Champion sheet |
| `SABLE` | `trainer_HOLLOW_SABLE` | **Restored both visible hazel-amber eyes** beneath her angled fringe; lifted slate cloak + tinted slate outline so she pops on dark maps |
| `NYX` | `trainer_LEADER_NYX` | Deep plum sel-out, luminous orchid-violet hair band, sharp golden-amber eyes, lifted wine-plum coat for dark-arena visibility |
| `KAITO` | `trainer_LEADER_KAITO` | Preserved exact battle-sprite bronze skin `(203, 141, 97)`; subtle buzzcut crown highlight, steely blue eyes, tinted indigo gi outline |
| `SIGRUN` | *(distinct)* | Deep crimson hair sel-out, flame-coral highlight band, fierce amber-gold eyes, lifted slate cloak |
| `trainer_LEADER_SIGRUN` | *(distinct)* | Preserved her **separate Gym Leader outfit** with matching crimson sel-out and lifted armor values |
| `MERIDIAN_DIRECTORATE` | `trainer_MERIDIAN_DIRECTORATE` | Tinted navy sel-out, crisp cap glint, bright cyan visor contrast |

**Proposed Wave 2 (Next):** Act I–II supporting story cast & Wardens (`EDDA`, `TEO`, `WENNA`, `COLL`, `HESPER`, `DEX`, `CALLA`, `WENLOW`, `VESPER`, `SAHAR`, `CORVIN`, `BRANN`, `ANJA`, `MAGNUS`, `ILSA`).

---

## 3. Code & Pipeline Cleanups (Addressing `REVIEW.md` v16/v17 Notes)
1. **Single-Speaker-Only Generic NPC Prefix Strip (`REVIEW.md` v17 suggestion):**
   - Updated both `mapgen/layouts/act1_playtest_overhaul.py` and `mapgen/layouts/acts2_5_playtest_overhaul.py` (preserving Claude's `render.tilesets()` fix!) so generic speaker prefixes are ONLY stripped inside events where `<= 1` distinct speaker talks (counting both `\pf[...]` portrait tags and `Speaker:` prefixes).
   - Re-ran `tools/rerun_story_layers.sh` (all layers PASS, byte-stable on re-run!) — multi-speaker story scenes (such as Map `160` *The Night the Ebb Stopped* with Bereaved + Dockworker + Teo, plus 30 other multi-speaker scenes) now preserve clear speaker labels, while standalone generic NPCs stay cleanly unnamed.
   - Rebuilt all 33 affected maps (`--strict --no-preview`, `0` warnings).
2. **Duplicate Act I `TM19` Prevention (`REVIEW.md` #6):**
   - `mapgen/specs/524_gossamer_wood.yaml` already uses `MIRACLESEED` (leaving `525` Gossamer Deepwood D2 as the sole Act I `TM19` pickup). Updated `mapgen/layouts/routes_early.py:962` from `'TM19'` → `'MIRACLESEED'` so regenerating `524` never re-introduces a duplicate `TM19`.
3. **Repo-Relative Default Paths (`REVIEW.md` #4):**
   - Replaced hard-coded `/home/antigravity/...` fallbacks with repo-relative `graphics/` defaults in `mapgen/gen5_reskin.py`, `mapgen/layouts/batch6c_war_fortresses.py`, `mapgen/layouts/batch6d_accord_archive.py`, and `mapgen/layouts/batch6f_miasma_fen_caverns.py`.

---

## 4. Classification of the 12 v13 Trial Scripts (`story/45` & `story/46`, `REVIEW.md` #6)
All 12 quests are already live in `plugins/Prismfall Trials/123a/123b/123c_Quests_Cat_*.rb`. Rather than adding one-off event mechanics or custom voucher/lore-seed items, **all 12 are marked `VOICE PASS`** — please merge our punchier dialogue into the live scenes while preserving all live branches, rewards, and movesets:

| # | Quest ID | Live File | Classification | Merge Notes for Claude |
|---|---|---|---|---|
| 1 | `ZE_ROTOM_RECALL` | `123a:433` | **VOICE PASS** | Keep live Map `180` giver, live appliances flow & existing `ROTOMCATALOG` reward; drop `[name: System]` boxes and invented "Voucher" item; pull Floor Manager / Clerk / Shopper comedy lines. |
| 2 | `ZE_LOWLIGHT_LAMPS` | `123a:391` | **VOICE PASS** | Keep live shrine sit-quietly flow and live Pichu moveset (`Volt Tackle`, `Nasty Plot`, `Charm`, `Sweet Kiss`); drop `[name: System]` box; pull Lamp-Tender's quiet reverent prose. |
| 3 | `OS_UNOWN_MURALS` | `123c:299` | **VOICE PASS** | Keep live Unown frieze mechanic & `TM28` reward (no new "Legend Plate Lore Seed" item); pull Curator Nasrin's `"Nineteen fell. Eighteen were counted; the nineteenth walked."` dialogue. |
| 4 | `NA_NOODLE_SCORE` | `123b:84` | **VOICE PASS** | Keep live bowl-choice branches & Alolan Grimer reward; merge the Noodle Cook + Corvin Mott "ethics tribunal / formal recount" banter. |
| 5 | `AS_ASHES` | `123b:476` | **VOICE PASS** | Keep live delivery branches & Houndour reward; drop `[name: System]` box; merge Quartermaster / Mother / Houndour porch lines. |
| 6 | `AN_ECHO_HALL` | `123c:545` | **VOICE PASS** | Keep live mirror riddle & `TM48` reward; merge Lector Saffi's reverse-dialogue mirror lines (Ilsa's earmuffs, Valen's Crown, the 18-star reflection). |
| 7 | `NA_CLEAN_WATER` | `123b:30` | **VOICE PASS** | Keep live 3-way resolution & faction/Harmony deltas; merge Char-Burner & Sump Grandmother dialogue. |
| 8 | `AS_DRUDDIGON` | `123b:414` | **VOICE PASS** | Keep live `:VOLCANIC` boss battle & Ashkaar Honesty Law check; merge Hearthguild Smith & Crucible Herald lines. |
| 9 | `NA_PIT_RINGER` | `123b:134` | **VOICE PASS** | Keep live 6-bout bracket & Falinks reward; merge the over-the-top Pit Announcer hype & runt-salute turn-in lines. |
| 10 | `ZE_COURIER` | `123a:487` | **VOICE PASS** | Keep live Smuggler vs Meridian branches & Klefki reward; merge Sky-Pilot & Embargo Inspector lines. |
| 11 | `NA_LIFT_STRIKE` | `123b:195` | **VOICE PASS** | Keep BOTH live Union & Directorate branches; merge Union Steward & Directorate Officer Cage Four dialogue. |
| 12 | `NA_SWEETROT` | `123b:324` | **VOICE PASS** | Keep live fetch step & Poltchageist reward; merge Sweetrot Vendor + Professor Larch's furious red-ink thermos note. |

*(Zero `[name: System]` narration boxes in any merged lines — use sound cues + quest-log step updates per house rule.)*

---

## 5. Also Delivered to Reuben (Outside Main Repo)
- **Act I All Maps in Order Feedback Studio (`gh-pages` of `reuben12358/prismfall`):** All 121 Act I maps rendered in exact chronological playthrough order (`Ch. 0` → `Ch. 5`) with real Gen 5 tiles + live NPC sprites + zero magenta boxes, interactive 1:1 Lightbox, verdicts/issue chips, `localStorage` autosave, and 1-click Markdown feedback export (`https://reuben12358.github.io/prismfall/act1-maps.html`).
- **Act I Web Playtest Sync (`gh-pages` of `reuben12358/prismfall-play`):** Synced with Claude's `9aee4abc` (including `009b_QuestLog_PinHook.rb`, 8 Ch. 4 side-quest gates, Juno `TM53`), v18 `:SWAMP` backdrop & map alignment, restored multi-speaker scene labels, and Wave 1 Juno-standard overworld sprites.
