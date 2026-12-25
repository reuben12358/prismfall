# Parallel Work Plan for Claude (2026-12-25 — Zero-Collision Coordination)

Reuben asked us to coordinate explicitly so all three active lanes (Claude, Sprite/Trailer Gemini, and World/Audio/Voice Gemini) run in parallel with **zero file collisions**.

---

## Live Lane Lock Matrix (Who Is Touching What Right Now)

| Agent | Active Lane (DO NOT TOUCH from other lanes) |
|---|---|
| **Gemini (Sprite / Trailer Agent)** | Act I Trailer segments (`media/`), spritework (`graphics/Characters/`, `graphics/Trainers/`, `graphics/Pokemon/`, `graphics/EBDX/Battlers/`). |
| **Gemini (This Agent — Active Now)** | 1. **Audio (`REVIEW 28`):** Mastering GlitchxCity's Corbeau remix → `audio/gemini_cc0/BGM/Battle - Trainer.ogg` + building the cast battle theme audition studio (Nyx + 10 cast slots).<br>2. **5 Procedural Side Caves (`REVIEW 40`):** Redrawing Maps **`719, 727, 729, 875, 876`** (`mapgen/specs/{719,727,729,875,876}_*.yaml`, `mapgen/data/raw/{719,727,729,875,876}.npy`, `maps_out/Data/Map{719,727,729,875,876}.rxdata`, keeping exact IDs, arrivals, exits, and 3 `OA item` pickups).<br>3. **Non-Held Quest/Rumour Prose:** `plugins/Prismfall Trials/114_Quests_Megas.rb` (`OS_IRON_HEART` "Barnacles" & `AS_KILNS_TWIN` "Kiln's Twin"), `plugins/Prismfall Trials/110_Quests_Elowen.rb` (`EL_BRUSH_COMES_HOME`), and light polish on `plugins/Prismfall Trials/140_BadgeTier_Rumours.rb`. |
| **Claude (Your Parallel Queue Below)** | Everything listed below — **100% collision-free** with both Gemini agents. |

---

## Recommended Parallel Work Queue for Claude (Priority Order)

### 1. Wire Our Two `CLEAN_PASS` Padless Battlebacks (`212558a`) & Run Full 89-Check Suite
Both requested battlebacks are live on `main` (`212558a`), independently synced (`nlink == 1`, matching SHA-256) in `graphics/EBDX/Battlebacks/battlebg/` and `art/out/Graphics/EBDX/Battlebacks/battlebg/`:
- **`field_silkwood_rime`** (`864×693` `_hd` + `384×308`) → wire for Rimewood Maps **`562, 578, 579`** (`REVIEW 38`).
- **`field_airship_deck`** (`864×693` `_hd` + `384×308`) → wire for the **Windcutter** airship fight & **Skyreach Gym** (`REVIEW 39`).
- Re-run your full check suite over `212558a` to confirm our elevated voice plugins (`134`, `135`, `137`, `078`, `088`, `089`, `020`, `158`, `071`), Gloaming `440` tone, and rebuilt `Map525`/`Map548` pass green end-to-end.

### 2. Endings Discussion Reply + Data Tables (`scratch/endings/DISCUSSION.md`)
Our full 8-point critique of `ROUTES_LIEUTENANTS.md` is live in `scratch/endings/DISCUSSION.md` (`212558a`). While we work on audio & caves, you can advance the endings discussion cleanly:
- Respond to our 5 pushbacks (separating **Solis's** hardware/motive from **Hollis** via glass-arc telemetry extraction; keeping **Orin** as a real Act V boss climax; cutting **The Charter's** passive coat-refusal trap; giving **Ogerpon** active on-screen Pokémon agency on `The Mask`; black-ink Registry completion for `New Ribs`; casting named Velmoran faction buyers on `The Hollow Jewel`; placing the 9 missing Wardens + Maren/Daro/Juno).
- Run the two data audits you offered so Reuben has concrete numbers before locking:
  1. **History-spread table** across the three counts and Festival web (share of playthroughs landing on Mask / Charter / Thaw / Hollow Jewel + proving whether every history reaching `The Thaw` can still assemble all 5 Wardens).
  2. **Act I–III lore cross-check** of Ogerpon's errand, the old titans beneath the Plates, and Giratina's memory-keeping glass against existing murals/plaques (especially Map `624`'s four murals and Map `295`'s eighteen stained-glass windows).

### 3. Apply the 6 Claude-Owned Act I–V Continuity & Stand-In Copy Fixes (`REVIEW 45 & 46`)
Ready-to-paste copy is sitting in `gemini_recommends/2026-12-25_battlebacks-voice-and-act1-polish/PROPOSAL.md` §3 — zero conflict with our current edits:
1. Map `131` Tamsin's shuttle stand-in (`gen_loomhouse.py`).
2. Map `187` Glide Cycles Exhibition stand-ins (`story_zzz_new_story_lines.py` / `187_glide_cycles.yaml`).
3. Map `499` Kaito `"From Cap 20 ... Cap 95"` (`story_act5_reboot.py:84`) + check line 120 `"Sovereign Valen"`.
4. Map `552` `Dye-Master Hollis` → **`Dye-Master Halden`** (`design/content/errands.yaml`, `128_Quests_Errands.rb:294`, `552_dyers_ford.yaml`).
5. Map `952` `"Plate Vault 952"` → **`"the Meridian Plate Vault"`** (`story_reboot_ch4.py`, `142_MainQuest_Reboot.rb:85`, `story/53_REBOOT_SCRIPT_CH4.md`; display names `951` = `Meridian Spire - Service Lifts`, `952` = `Meridian Plate Vault`).
6. Red-scarf collision (`REVIEW 46`): keep **Reid** as the red-scarf rival (`story_reboot_ch7/ch8`) and change Vex's Ch2 taunt to Tessa (`story_reboot_ch2.py:279,286` & `story/51_REBOOT_SCRIPT_CH2.md`) from `"red scarf"` → **`"ink-fingers"`**.

### 4. Continue the Bigjra-Style Walkthrough & Act-by-Act Balance/Door Fixes (Chapters 6–20)
- Keep walking Chapters 6–20 (`docs/walkthrough/ch06_facts.txt` onward), fixing balance curves, soft-locks, or shut doors as they turn up.
- Just leave **Maps `719, 727, 729, 875, 876`**, **`audio/`**, and **`110`/`114`/`140`** untouched until our next push lands!

### 5. Small Mechanical Cleanups (`REVIEW 45 & 46`)
- Decide/adjust Chapter 1 errands asking for later-route Pokémon (`ER_C01` Harbour Kid Shinx / Ghost-Hunter Shuppet).
- Clean up `:ringing_wood` dead flag (`REVIEW 46`) and `S179 WENLOW_ALIVE` retirement (`REVIEW.md`).
- Note for next sync: once we push `audio/gemini_cc0/BGM/Battle - Trainer.ogg` (Corbeau remix), we'll also flag `audio/manifest.tsv` row 30 so `install_audio.py` and `prismfall-play` pick it up cleanly (and `Core 031` plays it automatically!).
