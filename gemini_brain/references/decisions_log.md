# Locked Creative, Canon, Balance & Systems Decisions Log

Do NOT re-litigate, undo, or contradict any locked decision below.

---

## 1. Story, Characters & Canon Locks
- **2026-12-07 GROUND-UP STORY REBOOT LOCKS (SUPERSEDES OLD GYM 1–2 ORDER & OLD DIFFICULTY SPLIT!):**
  - **100% Pokémon-World Soul & Pokédex Lore:** Zero Earth firearms, rifles, bullets, knife-fights, or mundane war tropes. All policing, war, WMD tech, tragedies, and character arcs run through **Pokémon, Moves, Fields, Plates, and canonical Pokédex myths/rumors/biology**.
  - **Standard Story Mode ONLY** for now (defer Hard/Classic split); **every major trainer fields a full 6-Pokémon team**; **from Act II onward, key story trainers/bosses CAN and SHOULD have Pokémon leveled PAST the player's level cap** (level cap restricts the player only!).
  - **New 18-Gym Progression & Exact Level Caps:**
    - **Gym 1 (Cap `20`, simple, neutral into all 3 starters):** **Kaito Ren (Fighting)** — features an **in-engine advanced animation** where Kaito sees your `0` badges, recalls his 5 veteran Pokémon, and swaps in 5 rookie Dojo trainees **while his veteran ace `Sawk` (`Sturdy`) stays out unaffected**! **Locked Gym 1 6-Mon Team:** `Tyrogue, Mankey, Riolu, Pawmo (Iron Fist), Combusken (Speed Boost), Ace: Sawk (Sturdy)` (zero early Lucario; Riolu evolves by Festival!).
    - **Gym 2 (Cap `30`):** **Dorian Pell (Normal)** with his full 6-Pokémon Greatest Showman team + **Meloetta (Relic Song)** intact.
    - **Gyms 3–4:** Caps **`35`** (Tamsin) and **`40`** (Marisol). **Rook** shifts to **Gym 5 (Act II opener)** after the Act I Lumen Zap-Plate Shatter!
    - **Gyms 5–18:** Scale cleanly (`44, 48, 52, 56, 60, 64, 68, 72, 76, 80, 83, 86, 88, 90`) so **Gym 18 (Sigrun) is fought AT Cap `90` → beating Badge 18 unlocks Cap `95`**.
    - **Festival of Champions:** Player Cap **`95`**, all Festival opponents **Lv `95`**, **Grand Final opponent Lv `100`**!
    - **Post-Game (Champion):** Unlocks Cap **`100`**.
  - **Main Story FIRST (100% complete before Ruin Route):** Ruin Route will later be rebuilt as an ulterior-motive "bring all 7 kingdoms to ruin" path diverging majorly *before* the Act V War.
  - **~200-Hour Non-Episodic Architecture:** Rotating traveling ensemble, braided multi-chapter threads, immediate + delayed long-term consequences, and deep human relationship webs (family ties, blossoming friendships/romances, found families).
- **Geography v2 (SPINE Rev 18):** Ossaria north, Elowen centre, Lumen/Zenith/Nadir south, Isenmar west, Ashkaar east. War fought on land in Ossaria's **Glass Dunes** (not north sea). Zero generic "Route 1/Route 2" names.
- **Dorian's Ace (Locked 2026-11-23, updated 2026-12-07):** **Meloetta** (now Gym 2 at Cap `30` with full 6-mon artist team + Relic Song fair at Cap 30; Pageant Bout v90/Festival Lv 95).
- **Gilded King Rename & Identity (Locked 2026-11-23/24):** Renamed from Theodric → **Gilded King Aurelius** (`GILDED_AURELIUS` / `AURELIUS`). Personality-driven sovereign (Gilgamesh poise, NO Gate-of-Babylon portals).
- **Kestrel's Bespoke Class (Locked 2026-11-22):** **"Lone Blade"** (NOT "Fallen Heir", which spoils `KESTREL_FALLEN`).
- **Juno's Design (SPINE Rev 12):** **Ever-Bloom** (never-wilting blossoms from her aunt's Bride Tree, wreath, veil-train, white dress).
- **No Main-Story Legendary Captures (Locked 2026-11-23):** Zero Legendary/Mythical/UB/Paradox captures before postgame (`S160`, enforced by Core `027_LegendaryGate.rb`). Ch10 Type: Null is promised (`NULL CRADLE KEY`, delivered postgame `PG_TYPENULL`); Ogerpon stays a story partner (`S223`, never in party; enters Juno's J4 team if `OGERPON_TRUSTED`).
- **Festival of Champions Rule (SPINE Rev 5):** Every entrant met `>= 2` times by Act IV; sister-game cameos strictly optional sidequests (`design/CAMEOS.md`).
- **Act & Chapter Cards (Locked 2026-11-26 & 2026-12-01):** Keep `END OF ACT` closing cards; drop redundant act-opening cards; Chapter Cards have **3 centered lines, NO location subtitle**; no `:CH22` Fallmorn card; `:CH23` Ruin card reads `RUIN ROUTE / — GILDED KING — / Every Type and None`.
- **Plain-Speaker Portraits (Locked 2026-11-26):** Show portrait where art exists (`Coll`, `Calla`, `Hrothgar`, etc.); plain box where no art exists (`Hallgerd`, `Tavi`).
- **Auto-Facing in Dialogue (Locked 2026-11-26):** `auto_face = :context` default (NPCs speaking to each other turn to face each other; lines answering PC keep facing PC; PC never auto-turned).

---

## 2. Combat, Fields, Bosses & Economy Locks
- **`:FLOODED_DUNES` scrapped (`2026-12-06`, `a93eab02`):** `:WATER_SURFACE` carries the Ch19 chain (`DESERT → WATER_SURFACE → GLASS_DUNES`).
- **Gemini Owns Iconic Dialogue Elevation Pass (Locked `2026-12-07`):** Reuben explicitly assigned Gemini ownership of elevating Prismfall's spoken dialogue across `story/*.md` and map events — inspired by the rhetorical architecture, humanity, humor, and emotional resonance of modern prestige media (*Arcane*, *Andor*, *Frieren*, *Vinland Saga*, *AoT*, *ATLA*, *Breaking Bad*, *Disco Elysium*, *BG3*, *NieR*, *Spider-Verse*) while keeping every line 100% Velmora-native and character-faithful. Zero-collision rollout with Claude: Wave 1 (`Ch17–Ch21`, Post-Game, Ruin) first before Claude stages `story_ch17..21.py`, then Wave 2 (`Ch0–Ch16`) synced cleanly with exact line diffs. Never alter plot beats, switches, choice keys, or triggers.
- **Mega Evolution & Z-Moves (SPINE Rev 19–23 + 2026-11-26):**
  - One shared ring (Mega Ring from Bastian after Badge 13 + Z-Power on the same ring).
  - **One Mega per *trainer*** in tag battles (`PrismfallMega::LIMIT = :trainer`, lore added in Bastian/Trials 114), **one Z-Move per *side***.
  - Kestrel only Megas after receiving Morwen's Ring.
- **Boss Difficulty & Tuning (Locked 2026-11-24 & 2026-11-26):**
  - Multi-bar story bosses (Kyogre, Groudon, Giratina, Zekrom, Valen, Voss, Arceus) are **hard on purpose**; only **Casual** is eased.
  - Perish Song, Destiny Bond, Endeavor, Pain Split blocked against multi-bar bosses; Leech Seed & Curse stay legal.
  - Arceus & Valen retuned (2026-11-26/27) so a **prepared** team can win reliably (`Standard 15–40%`, `Hard 9–22%`, `Casual 82–100%`).
- **Trainer Species Coverage (Reuben Rule 2026-11-25):** All **900/900** non-legendary species and **54/54** regional forms appear on generic trainers at plausible levels (`tools/trainer_gen/coverage.py`).
- **Economy (Locked 2026-11-22):** Badge-gated stone/evo-item clerk + seeds in Marts + EXP Share at Tidewatch. `RARE_CANDY_EVOLVES_AT_CAP = false` by default (password-only).
- **Post-Game Registry Rules (Locked 2026-11-26):** Tier 3 opens at 3 Tier-2 clears; T1-8 clears at 8 settled rumours; The Hush (Map 808) mutes battles too (`HUSH_MUTES_BATTLES = true`).

---

## 3. Art, Portraits & Pipeline Locks
- **Non-Main Cast = ONE Portrait (`ID.png`) in Desolation Close-Up 3/4 Style** (Locked 2026-12-03, `prismfall-portrait-standard`).
- **Cameo Portraits = Option 1** (untouched 1:1 VS cut-in crops for 7 cameos; untouched originals for `SHIV`/`NOVA`/`GARRET`).
- **Approved / Untouchable Cameo Battle Anim:** `Nova` (`FESTIVAL_NOVA`). All other 9 cameos upgraded to **V5 True B2W2 Keyframe Pipeline** (2026-12-05 feedback: Melia Karma Files V14 `CharPosterMelia_4` lore lock; Alexandra full 2D overhaul + `CharPosterAlexandra` cut-in Options A/B; Shiv Deso open-arms → seamless VS cut-in pose, NO N; Garret Deso → slow official B2W2 Clay hat-tip; Venam fiery energy; Shelly/Amaria/Titania/Lin elevated B2W2).
- **In-Engine Cutscenes Only:** Zero `.ogv` movies (`017_AdvancedAnimations.rb` + single-frame Story CGs).
- **Dynamic Title Screens:** Signed off (`223_locked_dynamic_title_screens_proof.png`); `Scene_Intro` hook still pending Claude wiring.
- **Playable Protagonists `PLAYER_C`–`PLAYER_F`:** Art suite 100% complete (`3bc44fd8`); wiring deferred pending Reuben's call on the 6-way intro selection UI.
- **City Identity / Relics Proposal (`2026-12-02`):** Parked for Reuben's decision (new held-item system + Pokémon-only sanctuary).
- **Alexandra (`FESTIVAL_ALEXANDRA`) Cut-In & Portrait Locked (`2026-12-05`):** Restored old `vsPlayer198` VS cut-in + locked **Option A Poster portrait (`CharPosterAlexandra` crop)**.
- **V6 Golden Law (`2026-12-05`): Preserve Original Sprite First — ZERO AI Redraw on Frames 1–15:** V5's AI-generated frames ruined artstyle/identity/proportions after F0. Permanently banned `generate_image` for animation frames 1–15 of existing pixel sprites; all 9 cameos rebuilt via native `80×80` pixel-surgical rigging preserving 100% of original artstyle & proportions (`Studio v3.8`).
- **Froslass Yuki-onna Quest & Pokédex-Lore Quests Proposal (`2026-12-05`):** Proposed `IS_YUKI_HEARTH` (*The Hearth in the Whiteout*, blending `HZ160`/`DP116`/`PLA Req 82` with Velmora's Fixing theme) + 10 curated Warden-gate-clean Pokédex quests (`gemini_recommends/2026-12-05_froslass-yokai-and-dex-lore-quests/PROPOSAL.md`). Deferred to **P1** (main game stays P0).
- **V7 Full Cameo Redo + Updated Venam (`179`) + Classic Melia (`165`) (`2026-12-05`):** Permanently scrapped V6 Python stick-arms and Archetype Melia (`231`). Switched **Venam** to her updated late-game biker look (`trainer179` + `vsTrainer179` + 1:1 VS portrait) and **Melia** to Classic Non-Archetype Rejuv (`trainer165` + `vsTrainer165` + 1:1 VS portrait). Rebuilt all 9 non-Nova cameos via the **V7 Single-Keyframe `1:1` Palette-Locked B2W2 Pipeline** (`F0 == ORIG`, zero stick-arms, zero style drift; `Nova` untouched) with crisp `1:1` integer Studio rendering (`Studio v4.0`).
- **Act V Hidden Basilica Crypts Kestrel Gauntlet `v4` Locks (`2026-12-09/10`):**
  - **Hidden Location & Hard Festival Lockout:** Kestrel is NOT in the open plaza; he is hidden on the secluded southern reflection-pool stone catwalk behind Princess Maren's Tomb in **`Map 485` (Basilica Crypts, `[18, 32]`)** below the AF 290 Morwen Vane inquest archive (`[31, 18]`), available strictly *before* Festival Day 1 (`S156=OFF`) and vanishing cleanly once opening bells ring (`S156=ON` → empty alcove). Zero meta/quest-giver dialogue (`"no refs / Level 100 / Life Orb"` banned); 100% lore-grounded AF 290 dialogue explaining why he refuses Voss's Festival dais.
  - **Exact 9-Beat Stage 1A Battle Start & `Past Kestrel`:** (1) `"Kestrel wants to settle the score once and for all!"` (stationary, zero ball throw) → (2) `"Kestrel sent out Absol and Scizor!"` → (3) prism-materialize (zero ball throw) → (4) `"Go! <Mon1> and <Mon2>!"` → (5) player leads thrown → (6) `:PRISM_ARENA` Field → (7) Entry Abilities → (8) Kestrel dialogue → (9) **Resonance Guard** aura VFX (`+1 Def/+1 SpD`). Always refer to flashback Kestrel as **`Past Kestrel`** (never `"Young Kestrel"`). Dedicated switches **`970`/`971`** (avoiding Gym 16 Vault `481/482` collision).
  - **Phase 2 (`6v6` Singles Lv 100 vs Cap 90–95):** Full-screen Shatter CG plays dialogue directly over the art (no portrait, no narration, no cut to black) + 6-Orb Surge animation; all 6 Present mons Lv 100 with live Mega Evolution + stat boosts on entry (`117_Boss_KestrelK5Memory.rb`); target-centered Rift Shield Break VFX (`005_Bosses_Effects.rb`).
- **Gen-5 EBDX Battle Presentation Locks (`2026-12-10`):**
  - **No Stretched Doubles Stadium Pills (`USE_LEGACY_DOUBLE_OVERLAYS = false` in `007_Bridge_Placement.rb`):** Doubles and Singles share clean circular platforms and padless natural fields with centered anchors (`DOUBLE_FOE`, `DOUBLE_ALLY`).
  - **Global Gen-5 Battle Sprite Scaling & Screen-Coverage Clamp (`012_Bridge_BattlePresentation.rb`):** Globally lowered battle Pokémon scale (`front_single 0.85, front_double 0.78, back_single 0.56, back_double 0.48`) + cached visible-bbox clamp so large Pokémon never swallow the battle viewport.
  - **Gen-5 Heavy Pokémon Landing (`>= 100.0 kg` grounded):** 26px airborne hang + 8-frame quadratic slam + `"EBDX/Drop Heavy"` SE + damped vertical viewport micro-shake + pixel shockwave ring, 8 twin dust puffs, and 4 clods (`:MILOTIC => false` overrides EBDX's bogus `BattlerAltitude = 3`).
- **Holistic Story Buff-Up & 18-Plate Prism Arena HUD Locks (`2026-12-10`):**
  - **18-Plate Prism Arena Ring HUD (`013_Bridge_PrismArenaHUD.rb`):** Ceremonial obsidian/gold top-right HUD (`HUD_X = 222`, `16px` clear of Doubles HP bars) mounted directly on EBDX's `z = 99_999` battle viewport (`@hud.z = 95`, `@fx.z = 94`), reading `FieldEffects.prism_ring(battle)` live and animating **Plate Flares**, **6-Plate Ascension bursts**, and **Harmonic Chords**.
  - **3 New Claude Field Battlebacks + FX (`001_Bridge_Config.rb`):** Triple-synced bespoke NB3 padless battlebacks (`384×308` SD + `864×693` HD) & ambient FX for **`:STARLIGHT`** (alpine midnight summit + twinkling stars & shooting stars), **`:CHESS_BOARD`** (Accord Palace checkered marble + cool clerestory motes), and **`:DEEP_EARTH`** (crushing-gravity dark basalt cavern with red/lodestone-blue veins + vertical zero-sway falling grit).
  - **Story Buff-Up & Canon Locks:** All 25 `story/*.md` scripts scrubbed & expanded (`+1,064` spoken lines: Standard/Hard/Casual + Ruin Route live; K1 `Honedge → Pawniard`; Juno phantom `Starter-Evo` & early `Gardevoir` purged; `END_GOLDEN_DAWN` uncoupled from Hour-1 K1 loss trap to `choice(:ch21_final) == :return && bond(:KESTREL) >= 8 && flag(:ILSA_RECONCILED)`; dynamic Day-6 `K8` continuity if Day-0 `S971` cleared; 11 Act I–IV signature scenes + Ch20 Eve of Day 7 Terrace + Ch21 18-memory Arceus finale + Postgame `PG_TYPENULL` & Corvin beach Sunday + Ruin deja-vu horror & Hero-Kestrel Last Stand).
  - **5 Partner-Pokémon Story CG Upgrades:** Added canon Partner Pokémon (`exact2x 512×384`, locked `_a → _b`, triple-synced) into `cg_ch05_valen_glove_off` (Bronzong), `cg_ch15_morwen_nursery_echo` (Chandelure + Aegislash), `cg_ch16_wenlow_doorway` (Chansey casting hexagonal Protect dome), `cg_ch20_valen_audience` (grounded dusk-shaded Gallade sentry), and `cg_ruin_gilded_king_throne` (stern eclipse-lit Gholdengo "Gilt" + Aegislash "Regalia").

