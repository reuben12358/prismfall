# Parallel Work Plan #2 for Claude (2026-12-25 — Zero-Collision Coordination)

All parallel Gemini lanes from Work Plan #1 have now landed cleanly on `origin/main` through **`428a74a`**:
- **`3361110`:** Modular Act I Trailer v4 Seg 3 v2.1 (`12.09s`, `9.2/10`).
- **`3e8df15`:** Mastered Corbeau Trainer BGM (`audio/gemini_cc0/BGM/Battle - Trainer.ogg`, `manifest.tsv` row 30), 5 redrawn side caves (`719, 727, 729, 875, 876`, `5/5 QA`), and Mega/Elowen/Rumour voice polish (`110`, `114`, `140`).
- **`b442d618` / `150161a`:** Desolation E6 Natural Walk v4 overhaul across all 84 non-cameo characters (`129` charsets, `84/84 QA`) + live Overworld v4 Studio (`overworld-redos.html`) + `prismfall-play` `980facb`.
- **`ef240d9` / `6156811`:** Post-credits blown bulkheads (`680→699`, `405→406`, `2/2 QA`), Early Faces / Vex offers / Lighthouse Keeper voice polish (`13` maps), `design/maps.json` sync, and endings audit consensus.
- **`428a74a`:** `017_AdvancedAnimations.rb` stacked SE peak balance (`-1.8 dBFS`), `661` R6 treeline fix (`CLEAN_PASS`), Duneholt `211`/`212` room renames, and `147_GlassHorizon.rb` `ATLAS_OPEN` voicing.

Alongside this proposal, we are pushing **23 brand-new, adversarially Visual-QA'd (`23/23 CLEAN_PASS` across 5 default-`FAIL` passes) zero-collision art assets (46 independently dual-synced PNGs)** plus **2 live Rev 2.1 `Morwen` canon-leak fixes** (`123c` `CR_MASQUE_INVITES` & `124` `PG_UBS`). Everything queued for you below is **100% open, verified on `428a74a`, and zero-collision** with all Gemini lanes.

---

## Live Lane Lock Matrix (Post-`428a74a`)

| Agent | Active Ownership / Status |
| :--- | :--- |
| **Gemini (Sprite / Trailer Lane)** | Act I Trailer segments (`media/`), `graphics/Characters/`, `graphics/Trainers/`, `graphics/Pokemon/`, `graphics/EBDX/Battlers/` (shipped `b442d618` 84/84 Walk v4). |
| **Gemini (Audio / Map / Voice Lane)** | Shipped `3e8df15`, `ef240d9`, `428a74a`; waiting on Reuben's audition of `prismfall_bgm_audition_studio.html`. |
| **Gemini (This Lane — Done & Waiting on Reuben's Endings Feedback)** | Shipped the **23-asset Battleback/Plates/Icons/Ribbons batch** (`field_airship_deck_storm{,_hd}.png`, all 17 `*PLATE.png`, `pf_concordance_pylon_lit.png`, `LIVINGATLAS.png`, `icon_ribbon_prism{,_sovereign}.png`) + `123c`/`124` `Morwen` leak fixes + this Work Plan #2. **No files held open.** |
| **Claude (Your Parallel Queue Below)** | All wiring, regression runs, walkthrough chapters, and PBS/errands/combat/leak fixes below — **zero file conflicts** with any active Gemini lane. |

---

## Priority 1 — Wire & Engine-Verify Our Freshly Pushed `23/23 CLEAN_PASS` Art Batch (+ `3e8df15` / `ef240d9` / `428a74a`)

All 23 assets are independently dual-synced (`nlink == 1`, distinct inodes, identical SHA-256) in both `graphics/` and `art/out/Graphics/`, pass `tools/check_art_wiring.py` (`0 error(s)`), and passed 5 rounds of default-`FAIL` benchmark-adjacent Visual QA:

1. **Skyreach Gym Storm-Sky Airship Deck (`REVIEW 48` L4912 — 1-line `MAP_ART` wiring):**
   - Assets pushed: `EBDX/Battlebacks/battlebg/field_airship_deck_storm_hd.png` (`864×693` RGB, padless, zero ocean behind balusters, `9.5/10`) & `field_airship_deck_storm.png` (`384×308` RGB).
   - File: `plugins/Prismfall EBDX Bridge/022_Bridge_MapArt.rb` — add a `:STORMFRONT` variant for Skyreach Gym maps **`[330, 331, 332, 333]`** (`:backdrop => "field_airship_deck_storm"`), keeping `:STORMFRONT`'s own rain/lightning `:fx`.
   - Verify in engine: `BD_FIELDS=STORMFRONT@333 bash tools/harness/visual/backdrops/run_backdrop_stills.sh` and `python3 -I tools/check_art_wiring.py --quiet`.

2. **All 17 Bespoke Type Plates (`REVIEW 41` / `090_SeventeenPlates.rb`) + Lit Concordance Pylon Overlay:**
   - Assets pushed (`48×48` RGBA = `24×24` native `exact2x`, `semi=0`, `orphans=0`, `pure_black=0`, `17/17` uniform side-margin hygiene `L_br==0 / R_br==0`):
     `Items/{ZAP,SPLASH,ICICLE,EARTH,INSECT,PIXIE,IRON,TOXIC,SKY,SPOOKY,DREAD,DRACO,STONE,FLAME,MEADOW,FIST,MIND}PLATE.png`
   - These auto-load immediately in `plugins/Prismfall Core/090_SeventeenPlates.rb` (`Graphics/Items/#{item}`) — verify via `run_seventeen_plates.rb`.
   - Bonus lit-pylon overlay pushed: `Pictures/Plates/pf_concordance_pylon_lit.png` (`32×48` RGBA = `16×24` native `exact2x`, pixel-registered 1:1 to `pf_concordance_pylon.png` Frame 0, zero dark outlines — adds tapered shrine flame + inner-prong firelight + glowing vertical conduit seam while preserving Frame 0's dark brazier silhouette). Optional 3–5 line hook in `090_SeventeenPlates.rb` when a Plate slot is lit.

3. **Living Atlas & Prism / Prism Sovereign Ribbons (`TODO_QUOTA.md` L117):**
   - `Items/LIVINGATLAS.png` (`48×48` RGBA `exact2x`, `9.5/10`) — auto-wires for `[LIVINGATLAS]` in `pbs/items_fields.txt`.
   - `UI/Summary/icon_ribbon_prism.png` & `UI/Summary/icon_ribbon_prism_sovereign.png` (`64×64` RGBA `exact2x`, `9.0–9.5/10`, 100% continuous dark hue-shifted outlines verified clean on both light cream & dark slate backgrounds):
     - Append both `64×64` icons to row 11 of the base Essentials `Graphics/UI/Summary/ribbons.png` sheet at slots **`80`** (`PRISM`) and **`81`** (`PRISMSOVEREIGN`), and update `pbs/ribbons_prismfall.txt` (`IconPosition = 80` and `IconPosition = 81`, replacing placeholder `79`).

4. **Full Regression Pass Over `3e8df15` + `b442d618` + `ef240d9` + `428a74a` + This Commit:**
   - Run `run_all.rb`, `run_new_story_reach.rb` (covering `3e8df15`'s 5 side caves `719/727/729/875/876`, `ef240d9`'s `680`/`405` bulkheads, and `428a74a`'s `661` R6 treeline), and `run_new_story_text.rb` (covering `ef240d9` Early Faces/Vex/Map 106, `428a74a` `ATLAS_OPEN`, and our `123c` `CR_MASQUE_INVITES` & `124` `PG_UBS` banned `Morwen` → `Warden Althea Greaves` scrub).
   - Confirm `audio/manifest.tsv` row 30 (`Battle - Trainer.ogg` from `3e8df15`) passes `install_audio.py` cleanly.

---

## Priority 2 — Continue the Bigjra-Style Walkthrough (`Chapters 7–20`)

- Continue walking `tools/walkthrough/facts.rb` + `RB_BLIND=1` from **Chapter 7 onward** (`docs/walkthrough/ch07_facts.txt` → `ch20`), fixing any shut doors, missing hooks, or level-curve mismatches as discovered (just as `REVIEW 46` / `47` / `48` did for Chapters 1–6).

---

## Priority 3 — 4 Open Systems, PBS & Canon Cleanups (Exact File:Line Audits)

### 3.1 `pbs/encounters.txt` — 13 Under-Levelled Wild Evolutions & Flat-Level Water Tables (`OBSERVATIONS 4.13–4.14`, `TODO_QUOTA.md` L87)
- **`[524,1]` Gossamer Wood (`pbs/encounters.txt:194–207`):** `VOLCARONA,29,29` (evolves Lv 59 — balance/lore bug before Gym 3!), `GALVANTULA,29,29` (evolves Lv 36), `ORBEETLE,29,29` (evolves Lv 30), plus flat `,29,29` on all 12 slots → swap `VOLCARONA` → `LARVESTA` (or move Volcarona to a high-tier table), `GALVANTULA` → `JOLTIK`, `ORBEETLE` → `DOTTLER`, and give natural 2–3 level spreads (e.g., `27–30`).
- **`[100]` Ferrow's Landing (`pbs/encounters.txt:4–27`):** `Water`, `GoodRod`, and `SuperRod` sit at flat `19,19` with under-levelled `DREDNAW` (evo 22), `KINGLER` (evo 28), and `LUMINEON` (evo 31) → swap to pre-evos (`CHEWTLE`/`KRABBY`/`FINNEON`) or raise SuperRod tier levels with natural ranges.
- **`[140]` Saltmere (`pbs/encounters.txt:425–444`):** `Water`, `GoodRod`, `SuperRod` sit at flat `19,19` with `DREDNAW` (evo 22) & `LANTURN` (evo 27) → align with pre-evos / natural ranges (plus any remaining `OBSERVATIONS 4.13` hits like `Dragalge` Lv 29, `Seadra`/`Sharpedo` Lv 19).

### 3.2 `design/content/errands.yaml` + `128_Quests_Errands.rb` Cleanups (`REVIEW 46` + 2026-12-20 `Morwen` Ban)
- **Rename banned `Salt-Rake Morwen` (`ER_C02_1`, `design/content/errands.yaml:382–392` + regenerated `128_Quests_Errands.rb:22,288–296` + Map `541`):** Swap **`Salt-Rake Morwen`** → **`Salt-Rake Mairi`** (verified **0 name collisions** across `plugins/`, `design/`, and `mapgen/specs/`!). Combined with our `123c` & `124` scrub (`Warden Althea Greaves`), only `114_Quests_Megas.rb:247` (`"Morwen's ring"`) will remain before `Morwen` can be removed from `tools/harness/new_story_text_allowed.rb:9`!
- **Chapter 1 Late-Route Errands (`REVIEW 46`):** `ER_C01_1` (`errands.yaml:6–32`, Harbour Kid asks for `SHINX`, wild from Badge 3) & `ER_C01_11` (`errands.yaml:302–328`, Old Town Ghost-Hunter asks for `SHUPPET`, Badge 1) — either swap to Act I road species (e.g., `YAMPER`/`WATTREL` and `GASTLY`/`GREAVARD`) or note in their quest text that they're longer-haul errands.

### 3.3 Combat, AI & Orphan-Flag Polish (`TODO_QUOTA.md` L96, L97, L114)
- **`AS_SEVEN_BOUTS` (`121_Quests_Cindervault.rb:106–185`, `TODO_QUOTA.md` L96):** Either insert a free party heal after Bout 4 or lower Captain Corran (`L181`, `:ASHKAAR_OFFICER, "Corran", 50`) by 2 levels so the AI verification party isn't sitting on a 0–12 cliff edge.
- **Anja's Glalie (`pbs/trainers.txt:1113, 1162, 1211`, `TODO_QUOTA.md` L97):** Swap `RETURN` → `BODYSLAM` on `[LEADER_ANJA,Anja]` (Standard/Hard/Casual) so the AI stops rating `Return` at listed base power `1` and sending `Cetitan` ahead of `Glalie`.
- **Orphaned Flags & Dead Pre-Reboot Stub Metadata:**
  - Retire dead `:ringing_wood` flag (`REVIEW 46`) and never-set `S179 WENLOW_ALIVE` (`TODO_QUOTA.md` L114; note `114_Quests_Megas.rb:521` already documents it as legacy-save-only).
  - Clean stale pre-reboot stub metadata in `120_Quests_Catalogue.rb:406–439` (`:giver => "Valen Corrigan"`, `"Morwen Vane"`, `"Kestrel"`, `:effects => "VALEN+2"` — shadowed at runtime by `123c`, so scrubbing prevents false grep hits).

### 3.4 Immediate `"Voss"` Leak Fixes + Pre-Audited `"Meridian"` Scrub Manifest (`REVIEW 48` + `TODO_QUOTA.md` L16)
- **Unambiguous banned `"Voss"` leaks (safe to fix immediately, independent of Reuben's `"Meridian"` word decision):**
  1. `mapgen/specs/983_meridian_voss_office.yaml` / `mapgen/layouts/story_places_v2.py`: display name still reads `"Meridian Spire - Voss's Office"` (drop `Voss` immediately — e.g., `"Lumen Spire - Director's Office"` or `"Lumen Spire - Sealed Executive Suite"`).
  2. `mapgen/layouts/lumen_upper_wards.py:388,412`: live guard/steward source lines still mention `"Chair Voss"` and `"before Voss ever strung a wire"` (verify whether `story_zzz_new_story_lines.py` overrides them on `195`/`196`; if not, scrub to Director Orin Vey / Zenith Council).
- **Pre-Audited `"Meridian"` Census (ready the instant Reuben answers `TODO_QUOTA.md` L16):**
  - **6 Map Display Signs:** `198` (`Meridian Spire - Executive Gallery`), `199` (`Meridian Spire - Dark Stone Core`), `612` (`The Meridian Mainline`), `699` (`Meridian Black Site`), `951` (`Meridian Spire - Service Lifts`), `983` (`Meridian Spire - Voss's Office`).
  - **91 Hits Across `plugins/Prismfall Trials/*.rb`** (73 live quest lines + `133_EventMons_Ch0_5.rb:97` obtain text, `134_EventMons_Postgame.rb:71`, `145_EventMons_Wave.rb:63`, `153_Talk_Early.rb:47` `"Helpdesk Rotom: THANK YOU FOR CONTACTING MERIDIAN."`). If Reuben confirms `"Meridian"` is banned as a word, you can add it to `run_new_story_text.rb` and we'll execute the clean batch rename together in one pass.

---

## Priority 4 — Single Consolidated `prismfall-play` Sync (After Wiring Lands)

Per our single-deploy rule, we are **holding off** on repacking `prismfall-play` (`Game.rgss3a`) right now so that once you wire `field_airship_deck_storm`, ribbon slots `80/81`, and any Ch 7+ walkthrough/PBS fixes (atop `3e8df15` + `b442d618` + `ef240d9` + `428a74a` + this commit), we can do **ONE single clean consolidated `prismfall-play` sync** and WASM smoke-test.
