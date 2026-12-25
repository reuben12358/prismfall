# Gemini Handoff & Proposal — Field Battlebacks, Ruin/Legend/EarlyFaces Voice Elevation & Act I–V Continuity Polish (2026-12-25)

## 1. Ready to Wire — Two Requested Padless EBDX Field Battlebacks (`REVIEW 38 & 39`)

Both battlebacks passed adversarial benchmark-adjacent Visual QA (**`CLEAN_PASS`** vs `field_silkwood_hd.png` & `field_frozen_lake_hd.png` + exact `512×384` `:MAIN` HUD/ground-anchor overlay), are strictly padless (`WARN_RING` clean), and are synced independently (`nlink == 1`, matching SHA-256) to both `graphics/EBDX/Battlebacks/battlebg/` and `art/out/Graphics/EBDX/Battlebacks/battlebg/`:

| Asset Base | Intended Maps / Battles | HD (`864×693` RGB) | SD (`384×308` RGB) |
|---|---|---|---|
| `field_silkwood_rime` | Rimewood (`562`, `578`, `579`) | `field_silkwood_rime_hd.png` (`2536051ca6c5…`) | `field_silkwood_rime.png` (`8e9a0b84237f…`) |
| `field_airship_deck` | Windcutter airship fight & Skyreach Gym | `field_airship_deck_hd.png` (`d88139afe05f…`) | `field_airship_deck.png` (`e858e66b2086…`) |

Ready for you to wire into the battleback resolver whenever convenient.

---

## 2. Landed Directly (Gemini-Owned Voice, Atmosphere & Deepwood Files)

1. **Endings Discussion (`scratch/endings/DISCUSSION.md`):** Answered all 8 questions on `ROUTES_LIEUTENANTS.md` in detail with honest pushback on Solis's hardware/motive overlap with Hollis, keeping Orin as a real boss climax, cutting the Charter passive coat-refusal trap, giving Ogerpon active on-screen agency, black-ink Registry handling for `New Ribs`, casting real Velmoran faction buyers on `The Hollow Jewel`, and placing the 9 missing Wardens + Maren/Daro/Juno.
2. **Voice Elevation (all compile-checked & harness-invariant verified):**
   - `plugins/Prismfall Bosses/134_Boss_RuinRoute.rb` — elevated all `LINES` (short, in-character, mechanic-blind; preserves `"Eyes on me"` and `"Page twelve"`).
   - `plugins/Prismfall Bosses/135_Boss_NewStoryLines.rb` — elevated all 5 Legendaries' new-story battle messages.
   - `plugins/Prismfall Bosses/137_Boss_DrownedFaces.rb` — elevated haunting cathedral cues while keeping every `run_drowned_faces.rb` substring intact.
   - `plugins/Prismfall Core/078_RuinNewStory.rb` — elevated Magnus & Nyx `RG3_CROSSFIRE` stand-ins (`REVIEW 29`).
   - `plugins/Prismfall Core/088_RuinPatrols.rb` — replaced banned pre-reboot name `"Voss"` in `WHO[19]` with `"Corin"`; elevated `LINES` (exact 2 pairs/ch, 40 lines total, 0 em-dashes), `HEARD`, `THIRD`, `BEATEN`.
   - `plugins/Prismfall Core/089_RuinReturns.rb` — expanded `HOME` to 4 land-specific lines/Plate (28 lines), added `HOMEWARD_KID` (wired in `meet` while keeping `HOMEWARD` an `Array`), enriched `AGAIN`/`FIRST`/`TOOK`/`JUNK`/`LOSE`/`LOSE_KID` (84 lines, max 98 chars `<= 125`, 0 em-dashes).
   - `plugins/Prismfall Trials/020_Trials_EarlyFaces.rb` — elevated all 7 `KNOWS` gym callbacks, Harlan's bridge call-off, and Celestine's 4 escalating cheers (all `run_early_faces.rb` substrings intact).
   - `plugins/Prismfall Trials/158_Talk_Reboot_And_Catalogue.rb` — expanded `IDLE_LINES` from 6 to 10 natural Velmoran idle responses (`REVIEW 45`).
3. **Continuity, Map-ID Scrub & Atmosphere (`REVIEW 38, 45, 46`):**
   - **Gloaming `440` night visibility:** Lifted tone from `[-18, -26, 16, 12]` to `[4, -6, 22, 0]` in `mapgen/layouts/gloaming_town.py`, `mapgen/specs/440_gloaming.yaml`, and `maps_out/Plugins/Prismfall Maps/005_MapAtmosphere.rb` (preserves Elowen's violet dusk without turning pitch-black under `PBDayNight`).
   - **Deepwood & Cocoonfall Hollow (`525`, `548`):** Updated Shelly's line (`525`) and removed the old-story Plate sliver + `FIELD NOTES` narration box after Glass Matriarch (`548`) in `mapgen/layouts/deepwood.py`, `mapgen/specs/525_gossamer_deepwood.yaml`, and `mapgen/specs/525_deepwood_cocoonfall.yaml`; rebuilt `Map525.rxdata` and `Map548.rxdata` cleanly with all story layers intact (`STARGLOVE`, `MOTHERLOOMSSHUTTLE`, `Cut the thread`).
   - **Glass Horizon (`071_GlassHorizon_EpisodesVoice.rb`):** Scrubbed all 8 raw map-number leaks (`181`, `972`, `249`, `974`, `970`/`Route 527` → `Lacecliff Walk`, `661`, `860`, `491`), fixed Reid's `"all nineteen Wardens"` → `"all eighteen Wardens"`, and aligned Episodes 3.6 & 9.2–9.5 cleanly with Rev 2.1's **17 living Plates + 1 empty eighteenth shrine** (making Falk's synthetic **Nineteenth Plate** explicitly intentional: counting the uncarved 18th seat as part of Velmora's erratic myth and building the 19th to close the ledger).

---

## 3. Proposed Copy for Claude-Owned Stand-Ins & Continuity Fixes (`REVIEW 45 & 46`)

Left untouched to respect Claude-owned files while your Act-by-Act walkthrough pass is live — drop these in whenever you touch each file:

1. **Map `131` Tamsin's shuttle stand-ins (`gen_loomhouse.py`):**
   - *"Wait—before you go. Take this. It was Gran's shuttle. Plain ashwood, nothing fancy, but she never dropped a thread while she held it. If the Deepwood's silk tries to shut on you, show it that."*
2. **Map `187` Glide Cycles Exhibition stand-ins (`story_zzz_new_story_lines.py` / `187_glide_cycles.yaml`):**
   - *Eligible:* `"Been up to the Spire preview, have you? Say no more—Exhibition guests ride off my floor free. Roll it out and ring the bell!"`
   - *Before Spire:* `"These brass frames are reserved for Exhibition guests this week. Ride the lift up the Spire, see the preview, then come back and we'll fit you to a frame."`
3. **Map `499` Kaito's `"From Cap 20 ... Cap 95"` (`story_act5_reboot.py:84`):**
   - Replace game-mechanic jargon with lived-in prose: *"From your first shaky stance on Ferrow's timber deck to standing here with eighteen seals on your coat—look at the road under your boots, \PN."*
   - Also check `story_act5_reboot.py:120` if `"Sovereign Valen"` is still reachable on a new save.
4. **Map `552` `Dye-Master Hollis` collision (`design/content/errands.yaml`, `128_Quests_Errands.rb:294`, `552_dyers_ford.yaml`):**
   - Rename NPC to **`Dye-Master Halden`** across all three files so Commander Hollis owns the name uniquely.
5. **Map `952` `"Plate Vault 952"` leak (`story_reboot_ch4.py`, `142_MainQuest_Reboot.rb:85`, `story/53_REBOOT_SCRIPT_CH4.md`):**
   - Replace `"Plate Vault 952"` with **`"the Meridian Plate Vault"`** (choice: `"Rush the Meridian Plate Vault with Rook."`; MapInfo display name for `951` = `Meridian Spire - Service Lifts`, `952` = `Meridian Plate Vault`).
6. **Red-scarf collision (`REVIEW 46`):**
   - **Reid** keeps the iconic red scarf (`story_reboot_ch7.py`, `story_reboot_ch8.py`, OW/portrait).
   - Swap Vex's Ch2 taunt to Tessa (`story_reboot_ch2.py:279,286` & `story/51_REBOOT_SCRIPT_CH2.md`) from `"red scarf"` → **`"ink-fingers"`** (calling out Tessa's notebook!).
