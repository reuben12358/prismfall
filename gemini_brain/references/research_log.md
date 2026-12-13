# Prismfall Research Log & External Reference Index

> **MANDATORY RESEARCH CAPTURE RULE (Reuben, 2026-12-05):**
> Whenever Reuben asks us to research ANY topic (game design, fangame benchmarks, pixel art techniques, engine mechanics, music/audio sources, sprite references, licensing, etc.):
> 1. Distill the actionable findings, benchmarks, URLs, and gotchas into this file (or the relevant domain reference in `prismfall_brain/references/`).
> 2. Re-save the `prismfall-brain` skill (`save_skill(overwrite=True, skill_dir=...)`).
> 3. Sync the updated `prismfall_brain/` folder to `gemini_brain/` in the repo on the next push so Claude and future sessions share it immediately.

---

## 1. CC0 1.0 / Public Domain BGS v5 Field-Audio Source Provenance (For `docs/CREDITS.md`)
*Extracted from `cc0_bgs_v5_upgrade/BEFORE_VS_AFTER_REPORT.md` (2026-11-24). All 9 loops are `20.000 s` (`882,000` samples @ `44.1 kHz` Stereo Ogg Vorbis `-q:a 6`, `-19.5 LUFS`, `TP <= -2.0 dBTP`, equal-power 4.0s crossfade, `LOOPSTART=0` / `LOOPLENGTH=882000`). 100% CC0 1.0 Universal / Public Domain.*

| BGS File | Verified CC0 1.0 / Public Domain Sources |
| :--- | :--- |
| `Rain.ogg` | Wikimedia Commons `File:Rain (1).ogg` (PD), `File:Rain against the window.ogg` (PD), `File:Rain and thunder (1).ogg` (PD); OpenGameArt `Rain in the Gutter Loop` (CC0 1.0). *(Initial veranda track dropped after ear-audit caught a 1s voice artifact.)* |
| `Machinery - Zenith.ogg` | OpenGameArt `Generator (loop)` (CC0 1.0), `Underwater or Space Engine Rumble` (CC0 1.0); Wikimedia Commons `File:Steam engine.ogg` (PD, pitched 0.62×). |
| `Saltmere Harbor.ogg` | Wikimedia Commons `File:Ocean Waves on a Tropical Beach.ogg` (CC0 1.0), `File:XC707075 - European Herring Gull - Larus argentatus.mp3` (CC0 1.0). |
| `Gossamer Deepwood.ogg` | Wikimedia Commons `File:Gentle breeze and birds singing.ogg` (PD); OpenGameArt `wind1.wav` (CC0 1.0). |
| `Drip - Nadir.ogg` | OpenGameArt `Dripping water loop / atmosbasement.flac` (CC0 1.0), `Loopable Dungeon Ambience` (CC0 1.0). *(Seam fixed 2026-11-26 to 0.1 dB.)* |
| `Wind - Isenmar.ogg` | OpenGameArt `wind1.wav` & `wind2.wav` (CC0 1.0, dual stereo-paired). |
| `Lava - Ashkaar.ogg` | OpenGameArt `Fireplace Sound loop / fire.wav` (CC0 1.0), `Underwater or Space Engine Rumble` (CC0 1.0) + original CC0 physical Minnaert magma-bubble acoustics layer. |
| `War - Distant Battle.ogg` | OpenGameArt `Muffled Distant Explosion / NenadSimic` (CC0 1.0), `Battle at Sea / cannon_fire_1 & cannon_hit_1` (CC0 1.0), `wind1.wav` (CC0 1.0); Wikimedia Commons `File:Rain and thunder (1).ogg` (PD). |
| `Glassfall Bleed.ogg` | Original Prismfall CC0 singing-glass harmonics + OpenGameArt `Loopable Dungeon Ambience` (CC0 1.0). |

---

## 2. Fangame & Official Game Benchmarks Distilled

### A. BigJRA Walkthrough Density Benchmark (Reborn / Rejuvenation / Desolation)
*Source: BigJRA walkthrough corpus (now codified in repo `design/DENSITY_STANDARD.md`).*
- **Key finding:** Top fangames sustain **25–34 route/gym/dungeon trainers**, **`>= 3` EventMons / static encounters**, recurring **hangouts**, and **collectible chains** per chapter (Glassfall Slivers / 6-step Trading Chain / Mystery Egg / badge-tier encounter tables).
- **Applied to Prismfall:** `900/900` non-legendary species + `54/54` regional forms placed across generic trainers (`tools/trainer_gen/coverage.py`); Wave 1 density systems queued.

### B. Fangame Map Scale & Verticality Study (Rejuvenation V14 / B2W2 / Unbound)
*Full report in `M/FANGAME_MAP_SCALE_AND_VERTICALITY_STUDY.md`; rules codified in skill `prismfall-map-v2`.*
- **Key findings:** Flatness stems from zero cast shadows (`depthkit.py`), `<1`-screen `15×11` PCs (upgraded to `25×18` / `21×16` via `pckit.py`), collapsed building heights (fixed via `1:2:3` staggered skylines up to 22 tiles), ruler-straight 2-row cliffs (upgraded to 4–6 row sculpted cliffs + value-separated lower tiers), starry wallpaper voids (upgraded via `Graphics/Panoramas/`), and giant rectangular interiors (fixed by sculpting the black void).

### C. Game Freak B2W2 Trainer Movement Economy Forensic Study
*Full report in `M/previews/TRAINER_MOVEMENT_ECONOMY_TRIAGE.md`.*
- **Key findings:** Official B2W2 animations (Lance, Steven, Cheren) use **1–2 postures max**, **40–81% pixel-locked lower body**, **0–2px head/foot drift**, and a **Hold → Move → Settle → Hold** cadence where only cloth/cape/hair ripples after the gesture lands.

### D. Pokémon Anime Cutscene Pacing Study (XYZ / Horizons / Masters EX)
*Full bible in `M/ANIME_CUTSCENE_PACING_BIBLE.md` (adapted to in-engine `017_AdvancedAnimations.rb` after `.ogv` retirement).*
- **Key findings:** Disaster/scale payoffs need `2.0–3.2s` to register; use `240ms` digital-zero silence vacuums (`RMS == 0.0`) before impact; deploy Pokémon in cutscenes using the **6-Beat Grammar** (Spatial Threat → Trainer Command → Release Beam/Stance → Move Charge → Clash → Aftermath).

### E. Desolation Dialogue Portrait Forensic Study
*Codified in skill `prismfall-portrait-standard`.*
- **Key findings:** Untouched `SHIV`/`NOVA`/`GARRET` portraits (`96×96`, `48×48` native) fill **79–100%** of the canvas in extreme close-up 3/4 view with hair cropped at the top edge, coloured dark line art, 22–32 colours, and crisp `>= 2px` native irises with sclera on both sides.

---

## 3. External Asset & Art Reference URLs
- **Rejuvenation Official Character / CG CDN References (Squarespace):**
  - Melia (Ch1 Redux / Terajuma / GDC / Kugearen / CG Blacksteeple / CG Picnic V14): `https://images.squarespace-cdn.com/content/v1/6a02f3921797c678bb5367d6/5b71c75e-0adf-4faf-a9e7-d7381a1ded3c/CG_Melia_picnic_v14.png`
  - Alexandra official portraits:
    - `https://images.squarespace-cdn.com/content/v1/6a02f3921797c678bb5367d6/5fa156d1-95d0-49dd-937a-49f37139a822/Alexandra.png`
    - `https://images.squarespace-cdn.com/content/v1/6a02f3921797c678bb5367d6/711f54c6-d086-4f77-b649-4844ef85f372/Alexandra.png`
    - `https://images.squarespace-cdn.com/content/v1/6a02f3921797c678bb5367d6/ef9f0db0-522d-4c08-bd8f-0dc1a844d844/Alexandra.png`
- **Note on Rejuvenation Wiki:** Main wiki is gated by anti-bot challenge — never try to bypass; use official CDN/mirrors or in-repo assets.
- **Game-Dev Agent Skills Reference:** `awesome-gamedev-agent-skills` (adapted into `prismfall-map-v2` §3: sightline guidance, pacing loops, ordered reachability, `3×3` tileable wrap QA, `--require-alpha` checks).

---

## 4. Future Research Entries (Append Chronologically Below)

### 2026-12-05 — Pokémon Rejuvenation Melia Forms & Alexandra Cut-In Lore/Asset Audit
*Triggered by Reuben's cameo review: "melia is a weird case coz she has so many 'forms' that we need to find a good one which thematically/lore wise fits our need" + Alexandra's animated cut-in art.*
- **Melia's 5 Official Rejuvenation V13.5/V14 Forms (verified in `scratch/official_rejuv_v14_cameos/`):**
  1. `CharPosterMelia` / `trainer009` / `vsTrainer9` — Early Act 1 Gearen (short bob, white off-shoulder sunflower sweater). *Too early in her arc.*
  2. `CharPosterMelia_1` / `trainer165` / `vsTrainer165` — Terajuma / Mid-Story (blonde ponytail, white blouse, dark suspender skirt).
  3. `CharPosterMelia_2` — Late GDC mature (loose side-swept blonde hair, white shirt, tie, suspender skirt).
  4. `CharPosterMelia_3` / `trainer231` / `vsTrainer231` (`MELIA_AWAKEN`) — Awakened Archetype celestial form (white-and-gold robe, floating sigils). *Violates `design/CAMEOS.md` Rule of the Glass ("anything bound to their home world's gods stays behind").*
  5. **`CharPosterMelia_4` — Post-Ch15 / `.Karma Files` / V14 Melia** (long flowing golden hair, charcoal sunflower-buckle overalls over dark grey tee, brown leather wristband).
- **Locked Lore Choice ("your call", 2026-12-05):** **`CharPosterMelia_4` (Karma Files / V14 Melia)** — exact match for Prismfall's timeline (Ch7 Venam already recalls being petrified & restored by the Spring of Rejuvenation in Ch14/15; Ch10 Melia looks for *that* Venam and asks *"Everyone keeps telling you what you're for. Have you decided yet?"*, reflecting her post-Archetype identity reclamation while obeying Rule of the Glass).
- **Alexandra (`FESTIVAL_ALEXANDRA`):** Rejuvenation V14 has `CharPosterAlexandra.png` (high-res anime bust art — finger at chin, dark skin, long black hair, plum coat with scalloped purple claw-cuffs & twin lavender V-stripes), `vsPlayer198.png` (side profile), and `trback198.png`, with no native front `trainer*.png`. Built V5 front animation + crisp exact-2× cropped VS cut-in directly from `CharPosterAlexandra.png` (showing both Option A poster-portrait and Option B vs198-portrait in Review Studio).
- **Garret (`FESTIVAL_GARRET`) & Shiv (`FESTIVAL_SHIV`) Directives:** Garret starts from his exact Desolation pose (keeping his short waist-length brown jacket, NEVER a long trench coat) and slowly performs official B2W2 Clay's hat-tip sequence. Shiv never uses N's pose — starts from his exact Desolation open-arms pose and seamlessly transposes into his Desolation VS cut-in cheeky beckoning hand (`come-hither` fingers curled, thumb out).

### 2026-12-05 — Froslass Yuki-onna Folklore/Anime & Lore-Accurate Pokédex Quests Research
*Triggered by Reuben's request: Froslass quest loosely based on its Japanese yokai myth / anime arc + lore-accurate quests for powerful Pokémon based on their Pokédex entries.*
- **Froslass Anime & Folklore Sources:**
  1. **Pokémon Horizons Ep. 160 (*"Yumeko and Roy's Song"*, aired Dec 4, 2026):** Lost in a blizzard, Roy is guided by Misdreavus/ghost-lanterns to a warm hidden mountain cabin kept by *"Yumeko"* (Froslass disguised via telepathy & illusion) who tries to force an eternal "bond" to keep him forever (even Mega-evolving into Mega Froslass). Shattered when told *"a true bond isn't forcing someone to stay, it's genuine care and trust"*; cabin vanishes into driven snow leaving only a **stone cairn and a white flower**.
  2. **Pokémon DP Ep. 116 (*"The Drifting Snorunt"*):** Froslass lures lost travelers in a blizzard with illusions and freezes hostages in ice.
  3. **Pokémon Legends: Arceus Request 82 (*"Traces of a Lost Village"*):** Classic Japanese *Yuki-onna* mountain-hut shelter & broken-vow legend.
  4. **Canonical Pokédex Entries (DPPt / HGSS / SM / SwSh / PLA):** Born from lingering regrets of a woman lost on a snowy mountain; −60 °F breath; knocks on doors in blizzards (*"do not open it"*); freezes beloved humans/Pokémon as neat ice sculptures in her den.
- **Prismfall Engine / Canon Constraints Audited (`gemini_recommends/2026-12-05_froslass-yokai-and-dex-lore-quests/PROPOSAL.md`):**
  - `design/MEGA_EVOLUTION.md` §3.4–3.5: Wild bosses cannot Mega Evolve in Essentials, and Gen 9 Pack 3.2.5 harness doesn't place Legends Z-A Megas yet (`FROSLASSITE` / `CHANDELURITE` reserved as Phase 2 post-Badge 12 hooks once harness upgrades to 3.3.8).
  - `design/EVENT_POKEMON.md` (52 entries) & `design/TRIALS_QUESTS.md` (111 entries): Zero overlap — Gimmighoul (`AN_GIMMIGHOUL_COINS`), Charcadet, Deino, and G-Yamask already have quests, while `POKEMON_AVAILABILITY.md` L48's bare `Spiritomb` and `Larvesta` statics can be cleanly elevated into full Pokédex-lore quests.
  - `design/warden_gates.json` (SPINE Rev 16): Curated 11-quest *"Myths of Velmora"* roster (`Froslass`, `Spiritomb`, `Mimikyu`, `Basculegion`, `Absol`, `Volcarona`, `Hisuian Zoroark`, `Chandelure`, `Annihilape`, `Aegislash`, `Kingambit`) audited against Warden `b+1`/`b+2` type-answer horizons across all 8 kingdoms.

### 2026-12-06 — Official Pokémon Rejuvenation Asset Usage Permissions (Verbatim 15-Category Audit)
*Fetched directly from `https://rejuvenationgame.com/asset-usage-permissions` via `curl -A` (Squarespace requires a browser User-Agent; `google:browse` is blocked on this domain). Always credit the Rejuvenation Team when using any permitted assets.*

| Category | Official Rejuvenation Rule (`rejuvenationgame.com/asset-usage-permissions`) | Prismfall Repo Audit (2026-12-06) |
| :--- | :--- | :--- |
| **Field effects** | **Fully free to copy and use.** | ✅ Compliant. |
| **audio/music** | **LIMITED USE:** Custom tracks listed in `TRACKLIST.txt` are **NOT** allowed. Everything else is free. | ✅ `0` Rejuv custom tracks in `audio/` or live engine; unused `rejuv_*` audition clips purged; Claude proposal cleans `AUDIO_SOUNDTRACK_PLAN.md`. |
| **battlebacks** | **LIMITED USE:** **NOT allowed:** Cave, Forest, Zeight, Grand Dream City, Beach, Blacksteeple, School, Colosseum battle backgrounds. Concert field backgrounds are exempt. Everything else (incl. enemy/player bases) is free. | ✅ **ALREADY 100% COMPLIANT:** All 19 fields across those restricted categories (`Beach`, `Colosseum`, `Grand Stage`, `Hollow Cathedral`, `Inverse`, `Neon Grid`, `New Moon`, `Silkwood`, `Wildfire`, `Cave`) have `diff 0.6–2.4` between base `.png` and our original Gemini `*_hd.png` repaints (zero Rejuv pixels shipped). Only stale legacy rows in `docs/CREDITS.md` need updating by Claude! |
| **animations** | **End Of Night** animation (in `Characters`) is **NOT** allowed. Everything else is free. | ✅ `0` End of Night files. War cutscene PRAS FX (`pfw_fx_*`) are explicitly free (with credit). |
| **BATTLE SYSTEM** | **NOT allowed:** Battle UI (incl. boss HP bars; shields/type bar fine), Rejuv-unique moves (in name / Cthonic Malady & petrify effect), Rejuv-exclusive Pokémon (Aevian, Rift, Karma Beasts). Field effects free. | ✅ `0` Rejuv Battle UI (all UI Waves 1–11 original Prismfall), `0` Cthonic Malady/petrify/Arenite Wall/Desert's Mark, `0` Aevian/Rift/Karma Beasts. |
| **tilesets/autotiles** | **Fully free to copy and use** (recommended to create your own in the long run for unique identity). | ✅ **100% ALLOWED — DO NOT DELETE.** Keep `PF Rejuv.png` (120+ hero buildings already replaced with original Gen 5 art), `PF Rejuv Halls.png`, `Prismfall Interior.png`, `RJ *.png` autotiles, and credit Rejuvenation Team. |
| **POKÉMON SPRITES/ICONS** | **LIMITED USE:** Rejuv-exclusive custom Pokémon (Aevian, Rift, Karma Beasts) **NOT** allowed. Regular/official Pokémon sprites & icons free (incl. newer gens). | ✅ `0` Aevian/Rift/Karma Beast sprites. |
| **CHARACTERS / TRAINERS** | **LIMITED USE:** **Named NPC sprites (VS/Battle/Overworld) NOT allowed** to be directly copied (must be mostly unrecognizable if edited as base). **Generic characters & trainer classes (Battle/Overworld)** and **other `Characters/` assets (Pokémon, objects/animations)** are **free to copy and use**. | ✅ **PURGED (`c4cf93e3`):** All 172 `VENAM`, `MELIA`, `ALEXANDRA` files removed; `0` other Rejuv named NPCs in `graphics/`. War cutscene generic soldiers (`Grunt_1`/`knight`) and Pokémon followers (`pkmn_*`) are explicitly free (with credit). |
| **Fogs** | **Fully free to copy and use.** | ✅ Compliant. |
| **FONTS** | **LIMITED USE:** Do **NOT** copy `Garufan-Regular`. Everything else is free. | ✅ `0` Garufan font files (only standard Essentials `power *.ttf`). |
| **ITEMS** | **LIMITED USE:** **Crests** (name/icons/terminology) **NOT** allowed. Everything else is free. | ✅ `0` Crests in `pbs/items.txt` or `graphics/Items/`. |
| **maps** | **NOT allowed to be copied.** Map your own areas. | ✅ All 485 Velmora maps are 100% original. *(Flagged Claude's `plugins/Prismfall Cutscenes/Graphics/Pictures/pfw_glass_dunes.png` for Claude to confirm it uses only tiles rather than copied map layouts.)* |
| **panoramas** | **Fully free to copy and use** (recommended not to use location-based panoramas). | ✅ All Prismfall panoramas are original Velmora skyboxes. |
| **windowskins** | **Fully free to copy and use.** | ✅ Compliant. |
| **Pictures / Custom UI** | **NOT allowed:** Custom character/CG artwork (incl. title screens), Battle UI, Character select, Intro cutscene, Difficulty select graphics. | ✅ 100% original Prismfall title screens, CGs, UI, and character select. |

### 2026-12-06 — Official Pokémon B/W & B2/W2 Trainer Animation Forensic Study (All 249 Sprites vs Current Prismfall Strips)
*Triggered by Reuben's request to analyze all official Black/White & Black 2/White 2 trainer animations and codify exact craft standards so Prismfall animations match B2W2 caliber instead of jittery/choppy slideshows. Full rules & QA table integrated into `art_and_animation_standards.md` §9.*
- **Corpus Audited (`M/bw_refs/*.png` = 249 files):** `157` animated `Spr_B2W2_*` + `3` animated `Spr_BW_*` (`Bianca`, `Cheren`, `N`) = **`160` animated APNGs** (`150` human trainers, `9` Pokéstar non-human props, `1` transparent-rest `Midnight_Red_Fog`) + `89` static `Spr_BW_*` base sprites; compared head-to-head against **12 target Prismfall strips** (`LEADER_JUNO`, `MARISOL`, `ROOK`, `SIGRUN`, `ANJA`, `CORVIN`, `NYX`, `RIVAL_KESTREL`, `MERIDIAN_QUENT`, `GILDED_AURELIUS`, `PLAYER_A`, `PLAYER_D`) + aggregate metrics on all **91** front strips in `graphics/Trainers/`. *(Technical APNG catch: `151/160` Bulbapedia APNGs store a `0ms` IDAT thumbnail pose on frame 0 — filtered out before temporal metrics so only visible playback frames are measured.)*
- **Headline Official B2W2 Human Benchmarks (`n=150`):**
  - **Frames & Rhythm:** Median **`27.5` visible / `17.0` unique frames** (IQR `12–20`, max `35`) running at **`50ms` (20 fps)** motion bursts inside a **`3.79s`** loop, spending **`60.6%`** holding the resting keypose (`78.5%` total held time).
  - **Palette & Hygiene:** **`100.0%` use `<= 15` opaque colors** (strict DS 4bpp indexed palette, median `15`, max `15`), `0` semi-alpha, `0.00` orphans/frame.
  - **Ground Anchor & Motion Economy:** **`76.7%`** have `<= 1px` foot Y drift (`58.7%` strictly `0px`); **Choppiness Index (`step_diff_median / n_unique_frames`) median = `1.8`** (`Colress 0.4`, `Cynthia 0.5`, `Alder 0.5`, `Drayden 0.6`).
- **Exact Root Causes of Prismfall Jitter (`n=12` Targets / `n=91` All):**
  1. **2–4 Frame Ping-Pong Teleport (`0,0,0 → 1,1 → 2,2,2,2 → blink → 1,1 → 0,0`):** Median **`4` unique frames** (4.25× fewer than B2W2!) with **`70%–92%`** single-frame full-body AI redraw jumps (`LEADER_NYX` `92.2%`, `RIVAL_KESTREL` `90.9%` / `0.0%` outline lock, `LEADER_SIGRUN` `89.3%`, `MERIDIAN_QUENT` only `2` unique frames / `74.1%` teleport; Choppiness Index **`14.1–37.0`** vs B2W2's `1.8`).
  2. **Whole-Body Boil & Strobing:** `47.5%–61.3%` lower-body pixel boil on `SIGRUN`/`NYX`/`KESTREL`; `LEADER_JUNO` strobes `3↔4` (`29.3%` diff) 4× mid-strip.
  3. **Unindexed Palette Bloat (`0.0% <= 16` colors, med `27–28`, up to `32`)** + opposite extreme **"Static Blink Statue"** (`PLAYER_D`: `99.9%` locked, `0.5%` max diff) vs cleanest Prismfall reference **`PLAYER_A`** (`7` unique, `98.4%` lower lock, `9.7%` median step diff, Choppiness `1.4`).
- **Artifacts & Scripts:**
  - Script & Data: `M/scratch/analyze_bw_b2w2_anims.py`, `M/scratch/render_bw_forensic_sheets.py`, `M/scratch/bw_b2w2_forensics.csv`, `M/scratch/prismfall_forensics.csv`, `M/scratch/forensic_summary.json`
  - Visual Proof Sheets (verified via `view_file`): `M/previews/292a_bw_b2w2_archetypes_keyframes.png` (`1320×2672`), `M/previews/292b_bw_b2w2_vs_prismfall_forensics.png` (`1320×1815`)

### 2026-12-07 — Prestige Media Iconic Dialogue Craft & Humanity Study (GEMINI-OWNED)
*Triggered by Reuben's creative directive (2026-12-07): Gemini takes explicit ownership of the **Iconic Dialogue Elevation Pass** — crafting hard-hitting, unforgettable, deeply human lines that ignite a spark, draw genuine laughs, force a moral rethink, or make players pause and go "wow" (Arcane-caliber one-liners organically forged for each character's wound/theme, never pasted to tick a box). Full study, 24-character Voice DNA Bible, Wave 1 `story/36_SCRIPT_CH17.md` ready-to-apply spotlight, and 28 exact `story/*.md` drop-in targets in `gemini_recommends/2026-12-07_iconic_dialogue_craft_elevation/PROPOSAL.md`.*
- **Corpus Analyzed (14 Prestige Benchmarks):** *Arcane* (Silco, Viktor, Jayce, Vi, Jinx, Ekko, Vander), *Frieren: Beyond Journey's End*, *Vinland Saga*, *Andor* (Luthen, Maarva, Nemik), *Attack on Titan* (Erwin, Kenny), *Avatar: The Last Airbender* (Iroh, Zuko, Sokka), *Breaking Bad / Better Call Saul*, *Disco Elysium*, *Baldur's Gate 3*, *NieR:Automata*, *Persona 5*, *Spider-Verse*, *Mob Psycho 100*, and *Fullmetal Alchemist: Brotherhood*.
- **The 8 Repeatable Rhetorical Engines Distilled:**
  1. **The Refusal of Permission / Cost of Agency** (*Arcane* Viktor/Silco, *Spider-Verse*, *Persona 5*): power/change framed as something seized at visible personal cost, never granted politely.
  2. **The Villain's Uncomfortably True Thesis** (*Arcane* Silco, *Andor* Luthen, *AoT* Kenny/Erwin, *Breaking Bad* Walt): an antagonist diagnoses a real systemic wound with chilling clarity, making the player agree with the premise before recoiling from the conclusion.
  3. **The Earned Moral Inversion** (*Vinland Saga* Thorfinn/Askeladd, *FMA:B*, *Better Call Saul*): flips an accepted virtue or grievance upside down in one clause.
  4. **The Devastating Quiet Understatement** (*Frieren*, *NieR:Automata*, *Andor* Nemik): refuses melodrama at the peak; uses plain domestic verbs so the player supplies the weight.
  5. **The Comedic Deflation Before the Knife** (*ATLA* Iroh/Zuko, *Mob Psycho 100* Reigen, *Disco Elysium*, *BG3*): character-specific warmth and absurdity *before* or *between* tragedies (never *during* No-Jokes Zones) so losses hurt twice as hard.
  6. **The Callback Whose Meaning Flips** (*Arcane* Vander→Silco→Jinx, *Frieren* 10-year journey, *Breaking Bad*): a line spoken defensively or playfully in Act I returns in Act IV/V inverted by growth or tragedy.
  7. **The Ordinary Human Detail Inside Grand Tragedy** (*Andor* Maarva's brick, *Frieren* blue-moon weed, *FMA:B* rain, *BG3* Karlach): anchors cosmic stakes in one tangible object (chipped mug, kelp tea, four smoked eels, a kettle, a frying pan, three soup trays).
  8. **The 1-Breath Mic-Drop** (*Arcane*, *Vinland Saga*, *AoT*, *ATLA*): `<= 14` words, monosyllabic close, zero follow-up explanation — ends the box and lets silence hit.
- **Ownership & Zero-Collision Rollout (Reuben, 2026-12-07):**
  - **Wave 1 (Immediate, BEFORE Claude stages Ch17+):** `story/36_SCRIPT_CH17.md` → `story/42_SCRIPT_RUIN_KING.md` elevated directly in `story/*.md` before Claude builds `story_ch17..21.py` (zero rework).
  - **Wave 2 (Synced after Wave 1):** Ch0–Ch16 (`story/20..35_SCRIPT_*.md`) delivered with exact `old → new` line diff tables so already-walked `story_early.py` & `story_ch4..16.py` never break a flag/anchor.
  - **Hard Safety Guarantees:** Never alter plot outcomes, switch/variable IDs, choice keys, trainer IDs, battle triggers, item grants, or stage coordinates. Codified in `cutscenes_dialogue_audio.md` §5.

### 2026-12-08 — Pokémon Reborn (E19) & Rejuvenation (V13.5) Difficulty Study vs. Prismfall Audit
*Triggered by Reuben's directive: study Reborn & Rejuvenation's exact difficulty levers and quantitatively evaluate Prismfall live post-Reboot (`M/REBORN_REJUV_VS_PRISMFALL_DIFFICULTY_AUDIT.md`).*
- **Benchmark Architecture (Reborn E19 = `7.8/10`, Rejuv V13.5 Classic = `7.9/10`):**
  - **6-Pokémon Gyms from Gym 1** (`Julia`, `Venam`), **31 IVs** by **Gym 5–6** (`Aya` / `Crawli`), **competitive `252/252/4` EVs** starting on Gym 6–8 aces (`Serra`/`Noel`/`Radomus`, `Crawli`/`Amber`) and **all 6 mons from Gym 9–10 onward** (`Luna`, `Flora`), **over-cap aces `+1..+7`** from Gym 10 onward (`Samson +1`, `Charlotte +2`, `Ciel +3`, `Adrienn +4`, `Titania +5`, `Hardy +7`, `Saphira +5`; `Flora/Adam +3`), plus **E4/Lin `252×6 = 1,512` EVs**.
  - **Player Gating & QoL Pairing:** Both games strictly gate early sweepers/pseudos (Gyarados ~B13, 600-BST pseudos B12–17 in Reborn) while providing **EV Power Items at B4–5 (Reborn Dept Store 4F) or EV Rooms before Gym 2 (Rejuv Chrisola Hotel)** + early Ability Capsules/Mints so rebuilding counter-squads isn't tedious.
- **Prismfall Quantitative Verdict (Pre-Fix Live Dec 8 Build):**
  - **Standard Live = `6.1/10`** (Act I `4.5`, Act II `6.0`, Act III `5.8`, Act IV–V `6.2`, Festival `7.5`, Ruin `8.2`) — ~1.6 points below Reborn/Rejuv Classic. Root causes: `0/18` Standard Gyms had competitive EV spreads (flat `85×6`), IV 31 waited until Gym 16 (`+35..39` stat advantage to prepared players), `+0` over-cap aces across all 18 Gyms, Switch Mode + infinite Mart Revives (Seg 4), Badge-0 `OLDROD` Lv 20 Gyarados + 11 bird/fairy lines vs Kaito's zero Rock/Ice coverage, pre-reboot `badges >= 1` Fighting/Ghost leaks unlocking *before* Gym 2 Dorian while `111_Boss_DorianMatinee.rb` still applied `×0.80`, and 3 wild 600-BST pseudos at Badge 8 (`m681`/`m685`).
  - **Hard Intended = `8.2/10`** (true Reborn/Rejuv+ tier), but hit by **4 critical post-Reboot sync bugs**: (1) Ruin Hard Wardens `v101` stuck 8–14 levels *below* Standard `v01`; (2) Hard Gym 2 Dorian `v100` kept old Lv 15 moves/Oran Berry/EV=0; (3) 34 Hard trainers had EV underflow (`Hard EV < Standard default`) + Hard Kaito ace Sawk `EV=None`; (4) Casual Kaito `v200` kept 6-mon Standard team, `FESTIVAL_SHELLY v01` stuck at Lv 20–21, Valen/Aurelius/Quent blind `126/128/0/128/128/0` EVs (giving Gyro Ball Bronzong 128 Spe!), and unevolved Kestrel `K2`/`K3` (`v20`/`v30`).
  - **QoL & Spike Fixes Identified:** Zero Power EV items / Macho Brace anywhere & Mints/Capsules locked until B17–18; Standard Dorian Chatot Hyper Voice double-stacking to 228–304 BP on Grand Stage; Ch11 `:KYOGRE_ISENMAR` over-sustained Bar-1 Calm Mind + Aqua Ring on Frozen Lake.

### 2026-12-09 — Kaizo (EK / CK+), Run & Bun & Radical Red v4.1 Battle-Architecture Study + Prismfall Field-Synergy Synthesis
*Triggered by Reuben's directive: analyze Emerald Kaizo, Crystal Kaizo+, Run & Bun, and Radical Red v4.1 for how "hard fights" are engineered from first principles, then apply that architecture directly through Prismfall's Field Effects to elevate all Post-Act-1 bosses (`M/KAIZO_RUNBUN_RADRED_DIFFICULTY_STUDY.md`, 1,000 lines, 298 PBS-validated sets).*
- **The 8 Structural Laws of Solvable Difficulty (Zero Evasion/OHKO RNG, Zero Legendary Spam on Normal Bosses):**
  1. **Anti-Setup & Anti-Sweep Engineering:** Zero passive setup-fodder leads; every Post-Act-1 boss carries `>= 2` independent circuit breakers (`Fake Out`/`Taunt`/`Encore`/`Volt-Turn`/`Explosion` lead tempo + `Focus Sash`/`Sturdy+Red Card`/`Disguise`/`Haze`/`Clear Smog`/`Roar`/`Destiny Bond` mid-game stops + `Choice Scarf`/Weather-or-Field Speed/`Extreme Speed`/`Sucker Punch`/`Bullet Punch`/`Ice Shard` cleaners).
  2. **3-Phase Team Role Architecture:** Slots 1–2 Tempo/Field/Screen/Hazard Setter (NEVER `Stealth Rock` on Slot 6!) → Slots 3–4 Dual-Axis Bait-Killers & Wallbreakers → Slots 5–6 Speed Cleaner & Anchor Ace.
  3. **Strategic Held Item Discipline:** End `Sitrus Berry`/`Black Sludge` monotony; deploy **Type-Resist Berries** (`Shuca`, `Rindo`, `Passho`, `Yache`, `Occa`, `Coba`, `Chople`, `Colbur`, `Babiri`, `Kebia`, `Roseli`, `Wacan`, `Charti`, `Payapa`), `Covert Cloak`, `Mental Herb`, `Eject Pack`, `Red Card`, `Air Balloon`, `Power Herb`, `Weakness Policy`, `Choice` items, and matching **Field Seeds**.
  4. **Counter-Answer Bait Coverage:** Neutrality/Immunity pivots (`Storm Drain`, `Levitate`, `Dry Skin`, `Water Absorb`, `Air Balloon`) + lure coverage (`Grass Knot`/`Surf` on Electrics, `Fire Fang` on Grounds, `Freeze-Dry` on Ice/Rock, `Flash Cannon`/`Poison Jab` on Dragons) + check-overload pairs.
  5. **Run & Bun Doubles Mastery:** Turn-1 action compression (`Fake Out` / `Follow Me` / `Rage Powder` + `Tailwind` / `Trick Room` / `Decorate` / spread sweep), `Wide Guard` anti-spread, `Covert Cloak`/`Inner Focus` anti-Fake-Out, and zero friendly-fire blunders (`Neutralizing Gas`, `Earthquake` next to grounded allies, `Boomburst` next to non-Ghost allies).
  6. **Asymmetric Prismfall Field Exploitation:** Maximize each arena's verified engine hooks (e.g., `:DRAGONS_DEN` `Amulet Coin` status immunity + `Multiscale` Ice/Fairy neutrality + `+1 Atk/+2 Spe` `Dragon Dance`; `:MINDSCAPE` `Own Tempo` confusion-immune `+2 SpA` `Magical Seed` + `Psychic Surge` `×3.8` `Expanding Force`; `:FAIRY_TALE` `Decorate` + `Mega Mawile` + `×2.0` `Draining Kiss`; `:FLOWER_GARDEN` `Telluric Seed` +1 stage auto-bloom; `:VOLCANIC` zero-downside `Elemental Seed` `+1/+1/+1` on Fire types; `:INVERSE` zero-resistance `Flame Orb Guts Ursaluna` `Facade`).
  7. **Fair Skill-Testing vs. Artificial RNG Cheese:** Purposeful competitive EVs (`128/128` G5–G6 → `180/180` G7 → `252/252` G8+ Std, `252/252` Hard) & `0 Spe IV` on TR mons; banish `Sand Veil`/`BrightPowder`/`Quick Claw`/OHKO RNG.
  8. **Essentials v21.1 AI Alignment:** `SkillLevel = 100` on `RIVAL_JUNO` (was `64`), `85` on `HOLLOW_ADMIN`/`MERIDIAN_ADMIN`, `:HARD :ai_skill_min = 64`, fix Odessa `:RAINBOW => 18` self-sabotage in `012_FieldEffects_TrainerPlays.rb`, expand `SUPPORT` to Singles+Doubles (`:no_trickroom`, `:no_screens`, `:opp_boosted`, `:DECORATE`, `:AURORAVEIL`, `:ENCORE`, `:CLEARSMOG`, `:HAZE`), and register 4 additional Act-Climax Hard 2-Bar Aces (`Brann`, `Anja`, `Magnus`, `Sigrun`) in `104_Boss_HardWardens.rb`.
- **12 Live P0 Bugs Caught & Fixed in `pbs/trainers.txt`:** Dead `MAGICALSEED` on Juno J2/J3; physical `Electabuzz @ SYNTHETICSEED` on Rook; self-sabotaging `NEUTRALIZINGGAS` on Hard Corvin Weezing; ally-killing `EARTHQUAKE` on Corvin Drapion; broken EVs on Quent v99/v199 (`128 Spe` TR Bronzong, `252 Atk` Modest Archaludon); Slot-6 `STEALTHROCK` on Hard Anja Mamoswine; Singles `QUASH` on Dask Sableye; self-sabotaging `TRICKROOM` on Valen Bronzong & `DD + Dragon Tail` on Valen Zygarde; Dragon-subtyped `MYSTICALFIRE` on Hard Celestine Alcremie; downgraded `AUTOTOMIZE` on Hard Magnus Klinklang; Adamant Special `HEATWAVE` on Std Nyx Honchkrow; free-setup `Leftovers + Protect` Regigigas on Aurelius.

### 2026-12-10 — Pokémon Rejuvenation V14 "Deux Finalis" & Damien/Nym Setpiece Analysis → `:ECLIPSE_FINALIS` Crucible Design
*Triggered by Reuben's directive: study Rejuvenation V14's Deux Finalis high-stakes field & Damien/Nym advanced animation setpiece structure, and design a bespoke high-stakes endgame field + 3-act intermission for Kestrel's Act 5 Hidden Crypts / Eighteen Gates superboss.*
- **Deux Finalis (Rejuvenation V14) Structural Takeaways:**
  - Positioned as Rejuv's high-stakes climactic crucible ("a sibling to Reborn's New World") used in the Damien / Vitus & Storm-Nym climax: stakes are **immediate from Turn 1**, heavily supercharging signature offensive identities (Dark, Dragon, boss signature moves), neutralizing cheap Fairy sweeps into Dark/Dragon bosses, punishing passive stall/recovery, and demanding proactive team-building counterplay (weather override / Seed / positioning) rather than attrition.
  - **Damien/Nym Climax Pacing Blueprint:** Transitioning between phases should NOT be a bare single image or fade-to-black — it builds an unmistakable 3-act rhythm: **Advanced Animation #1** (live-arena power surge, camera focus, escalating particle/orbital spectacle converging to flash) → **Full-Screen Pic Text CG** (dialogue overlaid directly on full-screen art with ZERO portrait, ZERO black cut, ZERO narration) → **Advanced Animation #2** (aftermath/awakening transform, emblem/beam crescendo, anime VS overdrive cut-in) directly into the next battle phase.
- **Prismfall Synthesis — `:ECLIPSE_FINALIS` ("Eclipse Finalis", `148_Field_EclipseFinalis.rb`):**
  - **Immediate Boss-Tailored Synergy:** Slicing/blade moves `×1.5` & `+1` crit (Absol `Night Slash`/`Psycho Cut`, Scizor `X-Scissor`/`Iron Head`, Mawile `Iron Head`, Gallade `Sacred Sword`/`Psycho Cut`/`Leaf Blade`/`Night Slash`, Aegislash `Shadow Claw`/`Sacred Sword`); Prism/Aura focus `×1.25`; Dark/Steel/Ghost non-blade `×1.3`; Dragon `×1.25`; Z-Moves `×1.2`; `King's Shield` heals `1/8` HP; `Stance Change`/`Sharpness`/`Super Luck`/`Justified` gain Focus Energy on entry.
  - **High-Stakes Tempo & Anti-Cheese:** **Knockout Surge** (`+1` Attack or Sp. Atk immediately on any KO — snowball tension for BOTH sides!); **Fairy Neutrality** (`1.0×` vs Dark & Dragon unless Rain is falling); **Bloodied Edge** (direct healing moves lose `1/4` max HP back to the eclipse unless Rain is falling).
  - **Clean Counterplay:** Bringing **Rain** purifies the sky (Water `×1.3`, restores Fairy SE damage vs Dark/Dragon, lifts Bloodied Edge healing penalty), while **Magical Seed** grants `+1 Sp. Def, +1 Speed, Focus Energy` to let a prepared player swing tempo back. Verified `19/19` headless engine checks (`tools/harness/run_eclipse_finalis.rb`).

### 2026-12-10 — Pokémon Climax Battle Theme Architecture + Rejuvenation Tiempa Rewind Twist & Global EBDX 2v2 Animation Diagnostics
*Triggered by Reuben's directives: (1) study how iconic Pokémon battle themes are constructed across B2W2/ORAS/PLA/Rejuvenation + Kestrel's own canon archives and compose a custom Last Stand theme; (2) model Phase 3 Aegislash ("Morwen") on Rejuvenation's Tiempa Rewind "I will not lose!" climax; (3) diagnose and fix EBDX 2v2 double-battle move animation targeting/camera/zoom defects.*
- **Pokémon Climax Battle Theme Craft (Gen 5 B2W2 Hugh/N/Iris + ORAS Wally/Zinnia + PLA Volo + Rejuv GlitchxCity/Zumi):**
  - **Tempo & Pulse:** `168–180 BPM` (`174 BPM` chosen) with crisp 16th-note momentum (slap/picked rock bass ostinato + syncopated kick/snare/double-kick rock drums + classical 16th-note piano/harpsichord arpeggios inspired by Cynthia/Volo).
  - **Timbral Narrative:** Distorted/Overdriven Electric Guitar carries aggressive rival clash; Solo Violin + Orchestral Strings carry tragic memory/brotherhood (Zinnia/Wally); French Horns/Brass stabs anchor heroic stakes; subtle Gen-5 Square Lead glitter preserves B2W2 DNA; Timpani & Choir elevate endgame weight.
  - **Leitmotif Continuity:** Analyzed Kestrel's archive MIDIs (`audio/nmm_lequietriot/mus_vs_rival.mid`: `172–182 BPM`, C minor chromatic descent `B5→D5` + bass riff `C-C-C-Eb-F-C-F#-F-Eb-C`; `mus_encounter_johto_shady.mid`: C-diminished `C-Eb-F#-A-C`).
  - **4-Section Dramatic Arc (`Battle - Kestrel Last Stand.ogg`, `93.80s`, `44.1 kHz Stereo Ogg q6`, `-13.7 LUFS`, `LOOPSTART=243310`, `LOOPLENGTH=3892966`, `0.000000` seam diff):**
    - `Bars 0–3` (Pre-loop Intro): Chromatic slash sting + Kestrel diminished-7th motif + brass swell into dominant G7 pickup.
    - `Bars 4–19` (Section A — *The Iron Shatters*, C minor): Quotes Kestrel's bass hook under blazing Overdrive Guitar + Square Lead + Volo piano arps.
    - `Bars 20–35` (Section B — *Wayfarer Meadow Remembered*, Abmaj7/Eb→Cm): Tragic-heroic Solo Violin + Guitar unison duet.
    - `Bars 36–51` (Section C — *Eclipse Finalis*, C Phrygian/Harmonic Minor): 4-bar quiet breath (piano/violin/choir/timpani) exploding into Phrygian violin-vs-guitar duel + diminished callback → A7 modulation launch!
    - `Bars 52–67` (Section D — *I Will NOT Lose!*, **D Minor `+2` Semitone Heroic Climax Lift** → 4-bar `Gm→Fm→Ab→G7` turnaround back into C minor at `LOOPSTART` with 0.35s folded reverb tail crossfade!).
- **Rejuvenation Tiempa Rewind Pattern:** Freezes the player's apparent victory frame into cold monochrome → boss refuses defeat (`"I will NOT lose!"`) → colossal golden-violet clockwork eclipse dial spins violently counter-clockwise with temporal tear scanlines & strobe pulses → restores color and summons the true 4-Bar / 3-Shield Rift climax (**Custom Eclipse Sovereign Aegislash "Morwen"**) directly against the player's surviving team (zero heal).
- **Global EBDX 2v2 Move Animation Root Causes (`015_Bridge_DoublesAnimFix.rb`):**
  1. `Battle::Scene#getRealVector` divided by `@battle.pbParty(side).length` (`6` in a 6v6!) instead of active side anchor `battlebg.battler(idx).ex` vs single center (`116`/`234`) scaled by target vector room zoom — shoving 2v2 battlers `-96px` off-screen or panning the wrong direction!
  2. `DynamicPokemonSprite#getCenter`/`#getAnchor` used raw untrimmed canvas half-height instead of cached visible opaque bbox center `[vis_cx, vis_cy]` relative to grounded `@ox/@oy` & live zoom.
  3. Hardcoded single-battle `defaultvector` trajectories (`DARKPULSE`, `AURASPHERE`, `VACUUMWAVE`, `FORCEPALM`), uncapped `9.6×` sky overshoot (`ECHOEDVOICE`/`BUGBUZZ`), unscaled `+0.04*2` zoom blow-up (`PSYCHIC`), 81% premature fade (`FOCUSBLAST`), and mid-screen charging (`SHADOWBALL`) fixed globally via `015_Bridge_DoublesAnimFix.rb` + full `ensure` sprite/camera state restoration in `pbAnimation` & `pbAnimationCore`.

### 2026-12-10 — GlitchxCity / CatchDalgo / Zumi Battle Remix Spectral Analysis & Hybrid DSP Production Standard (`v8`)
*Triggered by Reuben's feedback: "music needs to be better, look at some of the remixes by glitch, catchdialgo, zumi, etc for maybe something along those lines."*
- **Root Cause Measured via Welch 5-Band FFT on Real Reference Clips from Channel 5 `AUDIO_POOL`:**
  - `GlitchxCity — GSC Rival v.II`: `sub(20–90Hz)=35.0% | bass(90–250Hz)=41.6% | mid(250–2k)=21.9% | hi(2k–6k)=1.2%` (`crest=11.4 dB`).
  - `GlitchxCity & CatchDalgo — Battle of the Soul`: `sub=47.9% | bass=22.7% | mid=26.0% | hi=3.3%` (`crest=12.7 dB`).
  - `CatchDalgo — Battle! Gladion`: `sub=52.2% | bass=27.4% | mid=11.8% | hi=8.5%` (`crest=12.1 dB`).
  - `Zumi (Honnojis) — Inconsistent_sea`: `sub=61.9% | bass=29.0% | mid=6.5% | hi=2.4%` (`crest=10.6 dB`).
  - **Why Raw General MIDI (`FluidR3_GM.sf2`) Sounded Thin/Tinny (`v7`):** `sub=5.4% | bass=16.5% | mid=26.3% | hi=49.8%` (`10×` under-powered sub-bass and `49.8%` harsh metallic 2–6 kHz GM buzz!).
- **Production Standard (`Battle - Kestrel Last Stand.ogg` v2, `170 BPM`, `90.35s`, `-13.5 LUFS`, `0.000000` seam diff):**
  - **Hybrid Engine:** Python `numpy`/`scipy` studio electronic-rock DSP engine (pitch-drop EDM/rock kick `185→46 Hz`, crack/wire layered snare, metallic hats, **true kick-triggered sidechain ducking** `-5.5 dB` on bass/chords, pure Sine Sub + warm filtered Reese saw bass, 7-voice stereo detuned supersaw chords, expressive portamento+vibrato hybrid lead, 25%-pulse chiptune arpeggiator, white-noise filter-sweep risers, 808 sub-drop impact booms, lush stereo FDN reverb + ping-pong delay) layered with cleanly band-filtered **MuseScore General Full (`MuseScore_General_Full.sf3`)** Grand Piano, Solo Violin, String Ensemble, and Brass stems (`HPF 145–260 Hz`, `LPF 3.6–5.2 kHz` to remove GM mud/fizz).
  - **Zero-Latency Mastering & Exact Loop Seam:** Avoid lookahead `ffmpeg alimiter` AFTER loop seam blending (adds ~132-sample lookahead latency shift!). Apply zero-latency Python gain + soft-knee ceiling (`-1.0 dBFS`) BEFORE the final 96-sample loop seam crossfade -> verified **`sub=41.7% | bass=27.8% | mid=25.1% | hi=4.8% | air=0.5%`**, `-13.5 LUFS`, `0` clips, **`Seam Diff = 0.000000`** (`LOOPSTART=498071`, `LOOPLENGTH=3486494`).

### 2026-12-10 — Seamless In-Game `mkxp-z` Self-Loop Engineering for Studio Remix Tracks (GlitchxCity / CatchDalgo / Rejuvenation V14)
*Triggered by Reuben's feedback: "we can do better for the last stand theme, also make the theme such that it can loop on itself in the game."*
- **Key Discovery — SoundCloud `yt-dlp` works where YouTube fails:** YouTube `yt-dlp` blocks on GVS PO Token (`HTTP 403`), whereas SoundCloud (`soundcloud.com/glitchxcity`, `soundcloud.com/catchdalgo-367046504`, `soundcloud.com/christian-horton-295986745`) downloads clean HQ streams natively.
  - **⚠️ CORRECTION (2026-12-11, v9):** This entry originally claimed `view_file` "plays audio for true ear auditioning". **That is false — the agent cannot hear audio.** Every "ear-audited / ear-verified" claim in this log and in RC report Entry 22 was really measurement-only. Judge audio objectively (LUFS, true peak, band spectrum, loop-seam metrics via `tools/audio/check_loop_seams.py`) and always tell Reuben he must judge musical quality by ear.
- **11 Unused Contenders Audited (Zero Primary Overlap across 168 Channel 5 Slots):**
  - **#1 Winner — GlitchxCity: *Pokémon Rejuvenation — Battle! VS Madame X*** (`165.0 BPM`): `5.87s` crystalline piano arpeggio intro → massive dark choir + symphonic metal guitars + soaring strings → `2:50` tragic violin/piano bridge → 3 war-drum hits into exact `128`-bar reprise at `3:12.06` (`192.0600s - 5.8709s = 186.1890s`, exact `128.005` bars @ `165 BPM`) right before the SoundCloud slow outro fade!
  - **Runner-Up #1 — CatchDalgo: *Pokémon S/V — Battle! Professor Sada & Professor Turo*** (`160.0 BPM`, 100% public non-Rejuvenation remix): exact `216.0000s` (`144` bars @ `160 BPM`, `wf_corr = 0.7957`) native phase-locked cycle (`0:27.00 → 4:03.00`).
  - **Runner-Up #2 — CatchDalgo: *Pokémon Rejuvenation — Battle! Kneel***: cathedral pipe organ + choir + war drums with exact `153.12s` native loop (`0:14.00 → 2:47.12`, `wf_corr = 0.7716`).
  - **Runner-Up #3 — CatchDalgo: *Battle! Magma Rival Vulcan***: high-BPM rival guitar shred (`93.20s` loop cycle).
- **Zero-Click `mkxp-z` Loop Engineering Recipe (Applies to ALL Future Remix Loops):**
  1. **Find exact pre-attack valley (~4–6ms BEFORE downbeat impact)** at both `LOOPSTART` (`s1`) and matching reprise `LOOPEND` (`s2`) using 4ms RMS threshold + zero-crossing valley search (avoids double-hitting kick/crash transients across the splice!).
  2. **Pre-Downbeat Equal-Power Fold (`45 ms`):** Trim audio cleanly at `s2` (discarding any YouTube/SoundCloud fade-out outro!), and replace `[s2 - fade : s2]` with `x[s2 - fade : s2] * cos(t) + x[s1 - fade : s1] * sin(t)` (`t ∈ [0, π/2]`). Result: Pass 1 plays the untouched intro `0..s1` + full body, and at the instantaneous hard `mkxp-z` jump `(s2 - 1) → s1`, sample `s2 - 1` equals `x[s1 - 1]` (`0.00000001` PCM discontinuity, ZERO runtime crossfade needed!).
  3. **Pure Linear Loudness Gain (Never Dynamic `loudnorm` Pass-2!):** Measure `input_i` / `input_tp` via `ffmpeg loudnorm` pass-1, then scale by constant scalar gain to `-14.0 LUFS` (`TP <= -1.5 dBTP`). Preserves original mastering dynamics & guarantees seam continuity!
  4. **Exact Post-Vorbis `LOOPSTART`/`LOOPLENGTH` Tags:** Encode `44.1 kHz Stereo Ogg Vorbis q6`, decode the encoded `.ogg` to count exact `total_samples`, write `LOOPSTART = s1` and `LOOPLENGTH = total_samples - s1` (`LOOPSTART + LOOPLENGTH == total_samples`, matching official `B2W2` OGGs!), then splice decoded `[end - 9s .. end] + [s1 .. s1 + 9s]` with ZERO extra fade and **verify by ear via `view_file`**!


### 2026-12-11 — v9 Original Kestrel OST (Echoes / Last Stand / Dawn) & Objective Loop-Seam QA
*Triggered by Reuben: "we need a special battle theme for both the first and second fight, madame X theme is cool but im trying to have an original banger" + "after the 2nd fight ends, there needs to be a different song playing, something hopeful, somber".*
- **Composer:** `tools/audio/compose_kestrel_v9_ost.py` (stems cached under scratch; `--remaster "<base>"` re-finalizes a cached master without re-mixing). Tracks: `Battle - Kestrel Echoes.ogg` (Fight #1, `LOOPSTART=261333` / `LOOPLENGTH=4181333`, -14.5 LUFS), `Battle - Kestrel Last Stand.ogg` (Fight #2, `492279` / `3938233`, -15.0 LUFS), `Mood - Kestrel Dawn.ogg` (aftermath, `557053` / `3342316`, -16.3 LUFS). All decoded peaks ≤ -1.74 dBFS.
- **Seam smoothing:** 512-sample equal-power crossfade of `[LE-n, LE)` toward `[LS-n, LS)` so the hard engine jump `LE-1 → LS` continues the waveform.
- **True-peak guard:** 4× oversampled limiter at **-2.0 dBTP** — Vorbis q6 overshoots ~0.3 dB on decode, so -2.0 master keeps decoded peaks ≤ -1.5. Cost: integrated loudness lands 0.5–1 LU under the -14 / -15.5 targets (accepted; report honestly).
- **Seam QA tool:** `tools/audio/check_loop_seams.py` compares the wrap discontinuity (sample jump + HF energy across `LE-1 → LS`) against the track's **own natural `LS-1 → LS` transition**. LOOPSTART usually sits on a downbeat transient, so an absolute HF threshold false-fails; the relative metric (wrap ≤ ~1.1× natural) is the right test. Also writes 8s wrap clips for human listening.
- **Honesty rule:** the agent cannot hear audio. Present every track as "measured, not auditioned" and ask Reuben to judge by ear.

### 2026-12-13 — Sakuga In-Engine NPC Fight Engine (`025_SakugaCombatEngine.rb`), 24 Iconic Anime SFX Pack & Kestrel `v10` Unified Beat-Droppy Theme
*Triggered by Reuben's directives: (1) beat-droppy unified Kestrel theme with a genuine post-0:45 drop (`youtu.be/9heoRINbo0o` arc reference, "1 song for both is perfectly fine"); (2) real in-engine RPG Maker XP Advanced Animations like Rejuvenation Ch16 Damien instead of NB3 picture slides; (3) extract iconic anime SFX (`youtu.be/bxSAva3hq9U` Yasumasa Koyama / Fire Force / JoJo / JJK / Bleach / DBZ / Naruto compilation) and wire them across the game; (4) build viewer-watchable Sakuga NPC Pokémon fight sequences stretching RPG Maker XP to its limits (starting with shadow-ops broker Nyx inspired by Sasuke vs. Kinshiki).*
- **24 Iconic Anime SFX Pack (`tools/audio/master_anime_sfx_pack.py`):**
  - YouTube compilation blocked by anti-bot sign-in gate (never bypassed); sourced individual pure-SFX clips legitimately from `myinstants.com` (`HTTP/2 200`), visually audited spectrograms across 42 candidates to discard voice/music bleed, and mastered 24 clean SFX (`PF_SFX_*.ogg`, `44.1 kHz Stereo Ogg q6`, `-1.5 dBTP`, 25 Hz highpass, silence-trimmed) wired into `017_AdvancedAnimations.rb`, `025_SakugaCombatEngine.rb`, `005_Bosses_Effects.rb` (`PF_SFX_BlackFlash` on overdrive boss shield breaks), and `117_Boss_KestrelK5Memory.rb`.
- **Sakuga Combat Engine (`plugins/Prismfall Cutscenes/025_SakugaCombatEngine.rb`) + Flagship NPC Fight #1 (`:CH17_NYX_SAKUGA`):**
  - Adds reusable live-map anime choreography primitives: `AfterimageGhost` (`dash_afterimage`), `GroundScar` (`stamp_ground_scar`), `AttachedAura` (`attach_aura`/`detach_aura`), `speedlines!`, `spawn_pokemon`, `substitution_swap!` (Amenotejikara 1-frame position swap + shatter), `impact_frame!` (2-frame high-contrast hit-stop flash), `punch_zoom!`, `eye_cutin!` (sleek horizontal speed-streaks — never vertical stripes), `spawn_slash`, and `cues.tsv` frame-exact capture telemetry.
  - **Canon check:** Confirmed **Nyx Calloway** is Gym 16 Warden of Underveil (`Dark`, `:NEW_MOON`, Hall of Whispers Maps `430–434`, shadow-ops broker; roster includes Weavile, Zoroark, Mega Absol, Umbreon, Grimmsnarl, Honchkrow). Staged `:CH17_NYX_SAKUGA` live on Map `433` (6 acts, Act VI camera `ty=10.2` showing Nyx on dais + Weavile/Zoroark + floor craters; `507` live `mkxp-z` frames, `36` cues).
  - **Kestrel v10 Live-Map Anims (`play_k5_overdrive_anim_1` / `_2`):** Replaced still-plate animations with live Map `485`/`482` choreography on Kestrel's event tile using custom 8-frame `exact2x` acting sheet `act_k5_kestrel_unbound.png` + 6 orbiting pixel Poké Ball orbs `pf_vfx_k5_orbs.png` (`153` + `94` frames), coordinating cleanly with `117_Boss_KestrelK5Memory.rb`'s `z = 100_020` curtain viewport.
- **Unified Beat-Droppy Kestrel OST (`Battle - Kestrel Unbound.ogg`, `tools/audio/compose_kestrel_v10_theme.py`):**
  - `180 BPM`, `-11.6 LUFS` (intentional high-impact battle master; peak `-2.06 dBFS`), breakdown sub dips to `-55 dB` (`stereo width 0.71`) into a razor silence chasm followed by `+48 dB` sub return at Drop 1 (`0:42.7`) and a second key-up Drop 2; exact loop `LOOPSTART=470400`, `LOOPLENGTH=4233600`, `SEAM QA: ALL OK`. Wired for BOTH Fight #1 (past+present) and Fight #2 (Unbound 6v6 + 3-shield Aegislash); retired `Echoes` & `Last Stand`, kept `Mood - Kestrel Dawn.ogg`. *Measured/spectrogram-audited only — requires Reuben's ear judgment.*
- **Engine Gotcha Logged:** `/home/antigravity/pf_engine_run/game/PBS/trainer_types.txt` is stock Essentials; Prismfall's `pbs/trainer_types.txt` MUST sync to `PBS/trainer_types_prismfall.txt` (never overwrite base `PBS/trainer_types.txt`, or `mkxp-z` throws duplicate trainer-type errors).

