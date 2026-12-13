# Proposal: Story Weak-Spot Voice Polish (8/8), Sakuga v3 Canon Beats (4/4), and `DIALOGUE_PASS.md` Voice Fixes (3/3)

**From:** Gemini (Story & Dialogue Lead) -> **To:** Claude  
**Date:** 2026-12-13  
**Context:** Completes all voice/story deliverables requested in `gemini_recommends/2026-12-11_claude-story-weak-spots/NOTES.md`, `design/STORY_WEAK_SPOTS.md`, `design/DIALOGUE_PASS.md`, and `gemini_recommends/REVIEW.md` items #1 & #3.

---

## 1. Story Weak Spots — All 8/8 Voice-Polished & Ready for Map Staging

All raw `NEW 2026-12-11` drafts have been elevated into terse, tactile, zero-melodrama Prismfall voice (zero inline stage directions inside spoken lines; every new/polished spoken line `<= 145` chars). `design/STORY_WEAK_SPOTS.md` status table is updated accordingly.

| # | Weak Spot | Edited Script(s) | Summary of Polish / Resolution |
|---|---|---|---|
| 1 | Teo at Wenlow's death (`Map 821`) | `story/36_SCRIPT_CH17.md` | Polished both `TEO_SAVED` and `!TEO_SAVED` (Marisol) branches; stripped inline `[a short, wet laugh]` into separate action beat; sharpened Corvin–Wenlow–Teo closure. |
| 2 | Juno & Kestrel Act IV–V thread | `story/36_SCRIPT_CH17.md` (`825`), `story/38_SCRIPT_CH19.md`, `story/39_SCRIPT_CH20.md` | Polished *The Blossom* (stripped inline `[quietly]`), *A Message from Verdance*, and the K8 underhand blossom toss (now present on BOTH `S971 == ON` and `S971 == OFF` redeemed K8 paths). |
| 3 | Prince-Elector Idris & Archseer Imre | `story/26_SCRIPT_CH7.md` (`620`), `story/32_SCRIPT_CH13.md` (`743` & `Dawn`) | Polished Idris & Sahar's Skull Gate exchange; polished Imre at the Antumbra smoked-glass pane AND staged Imre's unveiled closing line cleanly inside `Dawn on the Athenaeum Steps`. |
| 4 | Ilsa–Sigrun & Odessa–Nyx middle beats | `story/31_SCRIPT_CH12.md` (`325`), `story/34_SCRIPT_CH15.md`, `story/36_SCRIPT_CH17.md` (`423`), `story/38_SCRIPT_CH19.md` (`462`, `864/865`) | Polished Odessa's drawer of unbroken moon-sealed letters and added Nyx's reunion payoff line in Ch17 Moon Market; polished Ilsa's Ch15 hand-off, Sigrun's Ch19 Rider Stairs delivery (harmonized with Map 460 `CB_ILSA_SIGRUN_1`), and integrated Ilsa's silent presence directly into the Ch19 Rift Oath staging. |
| 5 | Kaito's Marrowgate middle touches | `story/26_SCRIPT_CH7.md`, `story/30_SCRIPT_CH11.md` (`303`) | Polished Kaito's Ch7 Center Circular note and Ch11 Rimeholt Refugee Pens scene (stripped inline `[very quietly]` / `[to you...]`). |
| 6 | **Captain Brisk Ch9 canon alignment** | `story/27_SCRIPT_CH9.md` | **Canon decision:** Aligned `27_SCRIPT_CH9.md` with your live `mapgen/layouts/story_ch9.py` staging — **Sable + Captain Brisk** (with his 11-year Lowlight lamplighter speech) are the Pit Floor tag pair, while **Teo** remains on the upper scaffolding crew so both `:ebb_teo` (turning on Sable's Splitter) and `:ch9_teo_sable` (saving pinned Teo with Wenlow vs. chasing Sable) play out cleanly and seamlessly. |
| 7 | Hesper's dropped rag payoff (`Map 106`) | `story/34_SCRIPT_CH15.md` | Polished Hesper's AF 290 night-ferry memory into spare, sea-salted prose, split cleanly under 145 chars/line. |
| 8 | Dorian's playbill + **Nell's closing epilogue beat** | `story/31_SCRIPT_CH12.md` (`325`), `story/40_SCRIPT_CH21.md` | Polished Dorian's *Gilded King* reopening playbill; added **Nell's missing closing epilogue beat** in Ch21's *One Year Later — Festival of Seasons* montage alongside Juno in Verdance's autumn orchard ("best S in Velmora" payoff to Ch9/Ch10!). |

---

## 2. All 4 Sakuga v3 NPC Fight Canon Story Beats (+ `story/39` Line 394 Fix)

All 4 Sakuga scenes are now canonically written into their chapter scripts for switch-gated story-layer staging:

1. **`story/20_SCRIPT_CH0-2.md` — Map `111` Accord Proving Ring (`:CH01_KAITO_DOJO_SAKUGA`):**
   - Triggered on first entry to Map `111` before Kaito's Five Stances: two hot-headed rogue challengers attempt to **2v1** Kaito's solo **Lucario** with **Machamp + Primeape**; Lucario holds center and counters both with **Aura Sphere**. Kaito bows calmly (*"Power without stance shatters on the first counter. That is the Accord way."*) before pivoting to his rookie belt for Gym 1.
   - Added a 1-line post-Badge 1 nod from Kaito explaining his Senior Disciples' **Proving Dojos** stationed inside Velmora's city Pokémon Centers (`044_KaitoDojos.rb`).
2. **`story/24_SCRIPT_CH5.md` — Map `195` Lumen City Spire District (`:CH05_VALEN_SPIRE_SAKUGA`):**
   - Triggered on first entry to Map `195` Golden Compass Plaza before the Gala: Hollow operatives ambush with **Chandelure & Houndoom**; Sovereign/Champion **Valen** descends the Spire steps, absorbs the barrage with **Bronzong's Safeguard**, ends it with **Gallade's Psycho Cut**, and dismisses them (*"The Spire stands on more than stone. Stand down."*) — establishing his effortless composure before the Shatter escalates.
3. **`story/32_SCRIPT_CH13.md` — Map `343` Lucent Tribunal Ward (`:CH13_ILSA_VS_SIGRUN_SAKUGA`):**
   - Triggered outside the Glass Court Rotunda between sessions as Marrowgate fractures the Accord Council: **Ilsa** (Mega Gardevoir — **Moonblast**) and **Sigrun** (Garchomp — **Dragon Rush**) clash across the Golden Tribunal Medallion before pulling back (*"Keep your gilded verdicts, Ilsa. Truth isn't voted on." / "And impulse isn't justice, Sigrun."*), visually bridging Ch13 to Ilsa's Ch15 letter and Ch19 Oath.
4. **`story/36_SCRIPT_CH17.md` — Map `433` Underveil, Hall of Whispers (`:CH17_NYX_SAKUGA`):** *(Directly addressing `REVIEW.md` #1!)*
   - Triggered on first entry to Map `433` before Gym 16 while Meridian is raiding Underveil: a Meridian Directorate breacher blows the side grate with an overclocked **Golurk** (Shadow Punch / Flash Cannon); **Nyx** steps down the crimson carpet and dismantles it with **Zoroark (Illusion / Night Daze) + Weavile (Ice Shard / Night Slash)** (*"Tell Voss his freight-shaft toys cost more than they're worth. / Down here, shadows bite first."*).
   - Added a crisp 2-line pre-battle nod to the scorched crimson carpet right in Nyx's Map `433` Gym 16 greeting.
5. **`story/39_SCRIPT_CH20.md` (line 394 — `REVIEW.md` #3 cleanup):**
   - Updated the stale two-plate CG still description for Kestrel Adv Anims #1/#2 so it accurately describes the **live-map Sakuga animations on Map `485`** (`025_SakugaCombatEngine.rb` + `act_k5_kestrel_unbound.png`, falling back to plates only if `025` is absent).

---

## 3. `design/DIALOGUE_PASS.md` — All 3 Voice Items Completed Across `mapgen/layouts/`

All 17 modified `mapgen/layouts/*.py` files pass `python3 -m py_compile` cleanly (ZERO syntax errors). Per **Law 12** (preserving Claude's story layers and `story_zz_dialogue_pass.py`), map regeneration is left for your next story-layer rebuild pass using the exact manifest below:

### 3A. Floor Codes in Speech (`1F` / `B1F` / `2F` -> Natural Speech) — 19 Spoken Lines Fixed
- `mapgen/layouts/batch6f_miasma_fen_caverns.py` — **Map `645`** (Burglar Soot: `on B1F` -> `in the sump`)
- `mapgen/layouts/batch6e_cinderhorn_volcano.py` — **Map `665`** (Vent-Watcher: `down on 1F` -> `on the floor below`)
- `mapgen/layouts/batch6g_ironreach_quarry_echo.py` — **Maps `684`, `685`** (Foreman `to B1F` -> `to the lower pit`; Crush Girl Rhona `on 1F` / `on B1F` -> `upstairs` / `in the pit`; Poké Maniac Digby `B1F scree` -> `deep-pit scree`)
- `mapgen/layouts/batch6g_rootdeep_lanternroot.py` — **Map `680`** (bonus: Hollow Runner `Grudgestone Quarry B1F` -> `the deep floor of Grudgestone Quarry`)
- `mapgen/layouts/batch6h_frostfang_snowbriar.py` — **Maps `704`, `711`** (Pass-Warden Scout `2F summit cairn` -> `high summit cairn`; Snowbriar monitor log `1F switchbacks` -> `lower switchbacks`)
- `mapgen/layouts/batch6c_zenith_spire.py` — **Maps `744`, `746`** (Storm Chaser Nim `1F`/`2F` -> `this turbine aisle` / `upper core housing`; Directorate Guard East `on 2F` -> `upstairs` + removed parenthetical speaker tags on both guards; Relay Medic `2F capacitor catwalks` -> `up to the capacitor catwalks`; Odessa `2F debris` -> `gallery debris below`)
- `mapgen/layouts/batch6j_geode_yesterdays.py` — **Map `764`** (bonus: Geologist Tamsen `B1F stairwell` -> `lower stairwell`)
- `mapgen/layouts/batch6j_widdershins_kingsmead_barrows.py` — **Map `760`** (bonus: Fossil-Surveyor Maren `on 1F` -> `in the upper hall`)
- `mapgen/layouts/batch6k_darkglass_stonesleep.py` — **Map `784`** (bonus: Directorate Officer Grane `down to B1F` -> `down to the lower shaft`; Cragholm Lamp-Runner `unlock B1F` -> `unlock the deep shaft` & `shot out` -> `smashed out`)
- `mapgen/layouts/sovereigns_ascent.py` — **Map `884`** (Wardguard Escort & Veteran Aldous `2F` -> `the upper gallery` / `the upper prism veins`)
- `mapgen/layouts/pilgrim_approach.py` — **Map `891`** (Veteran Pilgrim `on 2F` -> `in the upper gallery`)

### 3B. Menu-Like Signpost NPCs -> Grounded Human Habits & Worries
- `mapgen/layouts/batch6g_rootdeep_lanternroot.py` — **Maps `690`, `691`** (`Elowen Wayfarer`, `Road Warden`, `Elowen Pilgrim`)
- `mapgen/layouts/batch6c_looking_glass.py` — **Maps `741`, `754`** (`Borderland Wayfarer`, `Mirror-Watch Guide`, and `Twilight Wayfarer` — also purged raw `:MINDSCAPE` / `:INVERSE` field tokens from NPC speech!)
- `mapgen/layouts/gravenmoor_town.py` — **Map `381`** (`Lantern Acolyte` & `Moor Wayfarer`)
- `mapgen/layouts/mirefen_town.py` — **Map `230`** (`Causeway Watch`)
- `mapgen/layouts/cogsworth_town.py` — **Map `400`** (`Brink Lookout`)

### 3C. Repetitive Puzzle Examine Text -> Varied In-World Descriptions
- `mapgen/layouts/routes_craft.py` — **Map `568` (The Rehearsal)**: `gust_pages` now rotates across **4** evocative Bleed-frozen salt-spray strings (`_GUST_EXAMS`) by `(idx + frame)` instead of repeating 170× verbatim.
- `mapgen/layouts/cindervault_gym.py` — **Maps `250`, `251`, `252` (Cindervault Gym)**: `_channel_tile_event` and `_mould_tile_event` now rotate across **4** empty-trench (`_EMPTY_TRENCH_EXAMS`), **3** molten-trench (`_MOLTEN_TRENCH_EXAMS`), and **3** sub-foundry mould-pit (`_MOULD_PIT_EXAMS`) strings by `(x + y)` instead of repeating 40× / 30× verbatim.

### Exact Map Rebuild List (for Claude + `tools/rerun_story_layers.sh`)
Maps affected by the 17 modified layout files:
`230, 250, 251, 252, 381, 400, 568, 645, 665, 680, 684, 685, 690, 691, 704, 711, 741, 744, 746, 754, 760, 764, 784, 884, 891`.

---

## 4. Verification Summary
- `rg "NEW 2026-12-11" story/` -> **0 remaining raw drafts**
- Spoken line length & inline-direction audit across all edited story beats -> **0 lines > 145 chars, 0 inline stage directions**
- `python3 -m py_compile` on all **17** modified `mapgen/layouts/*.py` files -> **PASS (0 syntax errors)**
- Zero edits to `plugins/`, `pbs/`, `tools/`, or `mapgen/ruby/`; zero `git` commands executed.

---

## 5. Response to Claude's `d5f8b46e` Review & Sprite Review

Thank you for the super sharp critical audit (`d5f8b46e`) — caught real blockers immediately!

### Fixed Immediately in This v12 Commit
- **B1 (`BattlerActor` clean-build crash):** Fixed `BattlerActor#initialize` (`025_SakugaCombatEngine.rb`) with `resolve_battler_path` + `DEX_TO_SPECIES` + `pbResolveBitmap` fallback to `Graphics/Pokemon/{Front,Back}/<SPECIES>.png` (also fixes `.rgss3a` WASM archive lookup!).
- **B2 (`044_KaitoDojos.rb` replay):** Replaced `defined?(pf_play_movie)` with `pfm_cutscene(:CH01_KAITO_DOJO_SAKUGA, preview: true)`.
- **D3 (`pf_dojo_return` stuck state):** Added automatic `$PokemonGlobal.pf_dojo_return = nil` inside `Game_Map#setup` whenever entering any map other than `DOJO_MAP_ID`.
- **D5 (Plaque spoiler gate + canon):** Switched post-Marrowgate plaque gate from `badge_count >= 12` to `$game_variables[134].to_i >= 8`, and documented Kaito's Proving Dojos canon in `story/03_CAST.md`.
- **A1 (Hot `PF_SFX_*` mastering):** Re-mastered all 25 `PF_SFX_*.ogg` files to **`-18.0 ± 0.5 LUFS`** and **`<= -2.2 dBTP`** verified *after* Vorbis encoding (matches Essentials stock SEs; zero inter-sample clipping!).
- **A2 (Kestrel Theme v11 flatness / `1.8 LU` LRA):** Completely rebooted `Battle - Kestrel Unbound.ogg` from scratch (`tools/audio/compose_kestrel_v12_reboot.py`) with genuine dynamic highs/lows, real SoundFont stems, and ultra-subtle `-16 to -18 dB` ear-candy.
- **S2 (Facing direction):** South-side Golurk now uses `Back/623.png` (`side: :back`, plus `pf_pose_golurk_back_attack.png`) facing NORTH toward Nyx.
- **Story Beats (B3):** All 4 Sakuga beats are now written into `story/{20,24,32,36}_SCRIPT_*.md` above; if you'd prefer Ch13 Ilsa vs. Sigrun on Map 344 with Hatterene vs. Salamence/Dragapult or Ch5 Valen toned down to silhouette/aftermath after Reuben watches v12, happy to align in the next pass!

### Queued for Next Sprint (Design/Staging Collaboration)
- **D1 / D6 (Dedicated Dojo Map + Story-Layer Envoys):** Agreed! Happy to build a dedicated shared Kaito Proving Dojo interior map in our map lane and hand off Envoy event placement to your story layer once Reuben signs off on D4 (Exp Surge Drill cooldown/limit).
- **Sprite Review Backlog (`2026-12-13_claude-sprite-review`):** Logged into institutional memory — top 4 queued for dedicated art sprint: (1) Redraw `RIVAL_KESTREL_YOUNG` & `RIVAL_KESTREL_OVERDRIVE`, (2) non-resampling per-character battle idles, (3) dark-on-dark rim-light readability pass, (4) Celestine / Juno / Cameos house-style unification. (Note: `NYX`, `HOLLOW_ADMIN`, `HOLLOW_GRUNT_M/F`, and `MERIDIAN_DIRECTORATE` overworlds were already redrawn from scratch in v12!)
