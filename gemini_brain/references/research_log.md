# Prismfall Research Log & External Reference Index
**Status:** `ACTIVE-REV2.1` | **Archived Pre-Reboot Research/OST Logs:** `references/archive_pre_reboot.md`

> **MANDATORY RESEARCH CAPTURE RULE (Reuben, 2026-12-05):**
> Whenever Reuben asks us to research ANY topic (game design, fangame benchmarks, pixel art techniques, engine mechanics, music/audio sources, sprite references, licensing, etc.):
> 1. Distill the actionable findings, benchmarks, URLs, and gotchas into this file (or the relevant domain reference in `gemini_brain/references/`).
> 2. Update the persisted `prismfall-brain` skill (`update_skill`), mirror to `gemini_brain/`, and run `python3 gemini_brain/scripts/check_brain.py --check`.

---

## 1. CC0 1.0 / Public Domain BGS v5 Field-Audio Source Provenance (For `docs/CREDITS.md`)
*All 9 loops are `20.000 s` (`882,000` samples @ `44.1 kHz` Stereo Ogg Vorbis `-q:a 6`, `-19.5 LUFS`, `TP <= -2.0 dBTP`, equal-power 4.0s crossfade, `LOOPSTART=0` / `LOOPLENGTH=882000`). 100% CC0 1.0 Universal / Public Domain.*

| BGS File | Verified CC0 1.0 / Public Domain Sources |
| :--- | :--- |
| `Rain.ogg` | Wikimedia Commons `File:Rain (1).ogg` (PD), `File:Rain against the window.ogg` (PD), `File:Rain and thunder (1).ogg` (PD); OpenGameArt `Rain in the Gutter Loop` (CC0 1.0). |
| `Machinery - Zenith.ogg` | OpenGameArt `Generator (loop)` (CC0 1.0), `Underwater or Space Engine Rumble` (CC0 1.0); Wikimedia Commons `File:Steam engine.ogg` (PD, pitched 0.62×). |
| `Saltmere Harbor.ogg` | Wikimedia Commons `File:Ocean Waves on a Tropical Beach.ogg` (CC0 1.0), `File:XC707075 - European Herring Gull - Larus argentatus.mp3` (CC0 1.0). |
| `Gossamer Deepwood.ogg` | Wikimedia Commons `File:Gentle breeze and birds singing.ogg` (PD); OpenGameArt `wind1.wav` (CC0 1.0). |
| `Drip - Nadir.ogg` | OpenGameArt `Dripping water loop / atmosbasement.flac` (CC0 1.0), `Loopable Dungeon Ambience` (CC0 1.0). *(Seam fixed 2026-11-26 to 0.1 dB.)* |
| `Wind - Isenmar.ogg` | OpenGameArt `wind1.wav` & `wind2.wav` (CC0 1.0, dual stereo-paired). |
| `Lava - Ashkaar.ogg` | OpenGameArt `Fireplace Sound loop / fire.wav` (CC0 1.0), `Underwater or Space Engine Rumble` (CC0 1.0) + original CC0 Minnaert magma-bubble acoustics layer. |
| `War - Distant Battle.ogg` | OpenGameArt `Muffled Distant Explosion / NenadSimic` (CC0 1.0), `Battle at Sea / cannon_fire_1 & cannon_hit_1` (CC0 1.0), `wind1.wav` (CC0 1.0); Wikimedia Commons `File:Rain and thunder (1).ogg` (PD). |
| `Glassfall Bleed.ogg` | Original Prismfall CC0 singing-glass harmonics + OpenGameArt `Loopable Dungeon Ambience` (CC0 1.0). |

---

## 2. Fangame & Official Game Benchmarks Distilled
- **A. BigJRA Walkthrough Density (`design/DENSITY_STANDARD.md`):** Top fangames sustain **25–34 route/gym/dungeon trainers**, **`>= 3` EventMons/statics**, recurring **hangouts**, and **collectible chains** per chapter; Prismfall hits `900/900` non-legendary species + `54/54` regional forms on generic trainers.
- **B. Fangame Map Scale & Verticality (`prismfall-map-v2`):** Fix tabletop flatness with `depthkit.py` cast shadows & AO, `25×18`/`21×16` Grand PCs (`pckit.py`), `1:2:3` staggered skylines up to 22 tiles, `4–6`-row sculpted cliffs + value-separated lower tiers, `Graphics/Panoramas/`, and sculpted interior black voids.
- **C. Game Freak B2W2 Movement Economy (`art_and_animation_standards.md` §9):** Audited all 249 official Gen 5 sprites (`150` animated human B2W2 APNGs): median **`27.5` visible / `17.0` unique frames** (`50ms` bursts, `60.6%` rest hold), **`100% <= 15` opaque colors**, `76.7% <= 1px` foot drift, **Choppiness Index median `1.8`**. Never ship 2–4 frame ping-pong teleports or whole-body AI redraw boil.
- **D. Pokémon Anime Cutscene Pacing:** Disaster/scale payoffs need `2.0–3.2s`, `240ms` digital-zero silence vacuums (`RMS == 0.0`) before impact, and the 6-Beat Pokémon Anime Move Grammar.
- **E. Desolation Dialogue Portrait Forensics (`prismfall-portrait-standard`):** `96×96` (`48×48` native) extreme close-up 3/4 view filling **79–100%** of canvas, hair cropped at top edge, coloured dark line art, 22–32 colours, crisp `>= 2px` irises with sclera on both sides.
- **F. External Reference Notes:** Main Rejuvenation Wiki is gated by anti-bot challenge (never bypass); `awesome-gamedev-agent-skills` patterns adapted into `prismfall-map-v2` §3 (sightlines, pacing loops, ordered reachability, `3×3` tileable wrap QA, `--require-alpha`).

---

## 3. Official Pokémon Rejuvenation Asset Usage Permissions (`LOCKED`, 2026-12-06)
*Fetched from `https://rejuvenationgame.com/asset-usage-permissions`. Always credit the Rejuvenation Team when using any permitted assets.*

| Category | Official Rejuvenation Rule | Prismfall Compliance Status |
| :--- | :--- | :--- |
| **Field effects** | **Fully free to copy and use.** | ✅ Compliant. |
| **audio/music** | **LIMITED USE:** Custom tracks in `TRACKLIST.txt` **NOT** allowed. Everything else free. | ✅ `0` Rejuv custom tracks shipped. |
| **battlebacks** | **LIMITED USE:** **NOT allowed:** Cave, Forest, Zeight, Grand Dream City, Beach, Blacksteeple, School, Colosseum. Concert exempt; rest free. | ✅ All 19 restricted-category fields use original Gemini repaints (`0` Rejuv pixels). |
| **animations** | **End Of Night** (`Characters`) **NOT** allowed. Rest free. | ✅ `0` End of Night files; PRAS FX free with credit. |
| **BATTLE SYSTEM** | **NOT allowed:** Battle UI (incl. boss HP bars; shields/type bar fine), Rejuv-unique moves (Cthonic Malady / petrify), Aevian/Rift/Karma Pokémon. | ✅ `0` Rejuv Battle UI, moves, or exclusive Pokémon. |
| **tilesets/autotiles** | **Fully free to copy and use** (recommended to replace long-term for unique identity). | ✅ **100% ALLOWED — DO NOT DELETE.** Keep `PF Rejuv.png`, `PF Rejuv Halls.png`, `Prismfall Interior.png`, `RJ *.png` autotiles with credit. |
| **POKÉMON SPRITES/ICONS** | **LIMITED USE:** Aevian/Rift/Karma **NOT** allowed. Official Pokémon sprites/icons free. | ✅ `0` Rejuv-exclusive Pokémon sprites. |
| **CHARACTERS / TRAINERS** | **LIMITED USE:** Named NPC sprites **NOT** allowed (`BANNED`: `VENAM`, `MELIA`, `ALEXANDRA` purged `c4cf93e3`). Generic trainer classes & Pokémon/object charsets free. | ✅ Compliant (`0` Rejuv named NPCs). |
| **Fogs / Panoramas / Windowskins** | **Fully free to copy and use.** | ✅ Compliant (all Prismfall panoramas are original Velmora skyboxes). |
| **FONTS / ITEMS / MAPS / UI** | **NOT allowed:** `Garufan-Regular` font, **Crests**, copied maps, custom CGs/title screens/Battle UI/select screens. | ✅ `0` Garufan fonts, `0` Crests, 100% original Velmora maps/CGs/UI. |

---

## 4. Active Domain Research Entries (Chronological)

### 2026-12-05 — Froslass Yuki-onna Folklore/Anime & Lore-Accurate Pokédex Quests (Queued P1)
- **Sources:** Pokémon Horizons Ep. 160 (*"Yumeko and Roy's Song"*), DP Ep. 116 (*"The Drifting Snorunt"*), PLA Request 82 (*"Traces of a Lost Village"*), and canonical DPPt–PLA Pokédex entries.
- **Engine Constraints (`gemini_recommends/2026-12-05_froslass-yokai-and-dex-lore-quests/PROPOSAL.md`):** Wild bosses cannot Mega Evolve in Essentials; curated 11-quest *"Myths of Velmora"* roster (`Froslass, Spiritomb, Mimikyu, Basculegion, Absol, Volcarona, Hisuian Zoroark, Chandelure, Annihilape, Aegislash, Kingambit`) audited against `design/warden_gates.json`.

### 2026-12-07 — Prestige Media Iconic Dialogue Craft & Humanity Study (GEMINI-OWNED)
- **Corpus (14 Benchmarks):** *Arcane*, *Frieren*, *Vinland Saga*, *Andor*, *Attack on Titan*, *ATLA*, *Breaking Bad/BCS*, *Disco Elysium*, *BG3*, *NieR:Automata*, *Persona 5*, *Spider-Verse*, *Mob Psycho 100*, *FMA:B*.
- **8 Repeatable Rhetorical Engines:** (1) Refusal of Permission / Cost of Agency, (2) Villain's Uncomfortably True Thesis, (3) Earned Moral Inversion, (4) Devastating Quiet Understatement, (5) Comedic Deflation Before the Knife, (6) Callback Whose Meaning Flips, (7) Ordinary Human Detail Inside Grand Tragedy, (8) 1-Breath Mic-Drop (`<= 14` words, monosyllabic close, zero follow-up explanation). Codified in `cutscenes_dialogue_audio.md` §5.

### 2026-12-08 & 12-09 — Reborn / Rejuv / Kaizo / Run & Bun / Radical Red Battle-Architecture Study
- **Reborn E19 (`7.8/10`) & Rejuv V13.5 (`7.9/10`) Benchmark:** 6-mon Gyms from Gym 1, 31 IVs by Gym 5–6, competitive `252/252/4` EVs on Gym 6–8 aces and all 6 mons from Gym 9–10 onward, over-cap aces `+1..+7` from Gym 10 onward — paired with early EV Power Items / EV Rooms + Ability Capsules/Mints so team rebuilding isn't tedious.
- **8 Structural Laws of Solvable Difficulty (Zero Evasion/OHKO RNG, Zero Legendary Spam on Normal Bosses):**
  1. **Anti-Setup & Anti-Sweep:** `>= 2` circuit breakers per Post-Act-1 boss (`Fake Out/Taunt/Encore/Volt-Turn`, `Focus Sash/Sturdy+Red Card/Haze/Clear Smog`, `Choice Scarf`/Priority cleaners).
  2. **3-Phase Team Role Architecture:** Slots 1–2 Tempo/Field/Screen/Hazard setter (never `Stealth Rock` on Slot 6!) → Slots 3–4 Dual-Axis Bait-Killers → Slots 5–6 Speed Cleaner & Anchor Ace.
  3. **Strategic Held Items:** Type-Resist Berries, `Covert Cloak`, `Mental Herb`, `Eject Pack`, `Red Card`, `Air Balloon`, `Power Herb`, `Weakness Policy`, `Choice` items, matching Field Seeds.
  4. **Counter-Answer Bait Coverage:** Immunity pivots (`Storm Drain/Levitate/Dry Skin/Water Absorb`) + lure coverage (`Freeze-Dry`, `Grass Knot`, `Flash Cannon`, `Poison Jab`).
  5. **Doubles Mastery:** Turn-1 action compression (`Fake Out/Follow Me/Rage Powder` + `Tailwind/Trick Room/Decorate`), `Wide Guard`, `Covert Cloak`, zero friendly-fire blunders (`Neutralizing Gas`, grounded `Earthquake`).
  6. **Asymmetric Field Exploitation:** Maximize verified Prismfall field hooks (`:DRAGONS_DEN`, `:MINDSCAPE`, `:FAIRY_TALE`, `:FLOWER_GARDEN`, `:VOLCANIC`, `:INVERSE`).
  7. **Fair Skill-Testing:** Purposeful competitive EVs & `0 Spe IV` on Trick Room mons; ban `Sand Veil`/`BrightPowder`/`Quick Claw`/OHKO RNG.
  8. **Essentials AI Alignment:** High `SkillLevel` on rivals/bosses, Singles+Doubles `SUPPORT` hooks (`:no_trickroom`, `:no_screens`, `:DECORATE`, `:AURORAVEIL`, `:ENCORE`, `:CLEARSMOG`, `:HAZE`).

### 2026-12-10 — High-Stakes Endgame Field `:ECLIPSE_FINALIS` & Global EBDX 2v2 Move Animation Diagnostics
- **`:ECLIPSE_FINALIS` (`148_Field_EclipseFinalis.rb`, `70/70` verified):** Rejuvenation V14 *Deux Finalis*-inspired crucible with a 5-round Eclipse clock (`Penumbra` 2t → `Totality` 2t → `Diamond Ring` 1t, zero flat multipliers): **Syzygy** (shared attacker/move/target type deals super-effective damage), **Totality** (secondary types swallowed, slicing moves bypass Protect/King's Shield), **Diamond Ring** (burns unwarded stat stages + guaranteed crits).
- **3-Act Climax Pacing Pattern:** Live Advanced Animation #1 → Full-Screen Pic Text CG (zero portrait/narration/black cut) → Live Advanced Animation #2 + anime VS cut-in directly into next battle phase.
- **Global EBDX 2v2 Move Animation Root Causes (`015_Bridge_DoublesAnimFix.rb`):**
  1. `Battle::Scene#getRealVector` divided by `@battle.pbParty(side).length` (`6` in 6v6!) instead of active side anchor `battlebg.battler(idx).ex` vs single center (`116`/`234`) scaled by target vector room zoom.
  2. `DynamicPokemonSprite#getCenter`/`#getAnchor` used raw untrimmed canvas half-height instead of cached visible opaque bbox center `[vis_cx, vis_cy]`.
  3. Fixed 2v2-broken trajectories/overshoots/zooms (`DARKPULSE, AURASPHERE, VACUUMWAVE, FORCEPALM, ECHOEDVOICE/BUGBUZZ, PSYCHIC, FOCUSBLAST, SHADOWBALL`) + full `ensure` camera/sprite restoration.

### 2026-12-10 to 12-13 — GlitchxCity / CatchDalgo / Zumi Spectral Analysis, Hybrid DSP & Zero-Click `mkxp-z` Loop Recipe
- **Welch 5-Band FFT Benchmark (GlitchxCity / CatchDalgo / Zumi):** Heavy mono sub (`35–62%`), warm bass (`23–42%`), rich LowMid (`15–26%`), non-fatiguing presence (`1–5%`), glued `10–12 dB` crest. Raw `FluidR3_GM.sf2` measured thin/tinny (`5.4%` sub, `49.8%` harsh 2–6 kHz buzz).
- **Hybrid DSP & SoundFont Gotcha:** Combine Python `numpy`/`scipy` electronic-rock drums/sidechain/sub/supersaws with cleanly band-filtered **`MuseScore_General_Full.sf3`** stems (GM Bank 128 Power Kit — `Red_Zeppelin_4_LV2.sf2` lacks GM Ch9 drum mapping!). Never apply lookahead `ffmpeg alimiter` AFTER loop seam blending (adds ~132-sample shift).
- **Zero-Click `mkxp-z` Self-Loop Engineering Recipe (for ALL looping BGMs):**
  1. Locate exact pre-attack valley (~4–6ms before downbeat) at `LOOPSTART` (`s1`) and reprise `LOOPEND` (`s2`).
  2. Apply a `45ms`–`512-sample` equal-power fold at `[s2 - fade : s2]` blending toward `[s1 - fade : s1]`, trimming any fade-out outro so hard engine jump `(s2 - 1) → s1` is continuous (`0.00000` seam diff).
  3. Use constant linear loudness gain (never dynamic `loudnorm` pass-2 after seam fold) with 4× oversampled true-peak ceiling at **`-2.0 dBTP`** (Vorbis q6 overshoots ~0.3 dB on decode).
  4. Write exact post-Vorbis `LOOPSTART = s1` and `LOOPLENGTH = total_samples - s1`, verify with `tools/audio/check_loop_seams.py` (`wrap <= ~1.1×` natural `LS-1 → LS`), and export an 8s wrap clip for Reuben's ear check. *(Reminder: agent CANNOT hear audio — never claim ear-verification!)*
- **Source Note:** SoundCloud `yt-dlp` works cleanly where YouTube blocks on GVS PO Token; never bypass YouTube bot gates.

### 2026-12-13 — Sakuga Engine, Kaito Dojos, Sister-Game Overworld Forensics & WebAssembly Browser Port
- **Engine & Asset Gotchas:**
  - Sync `pbs/trainer_types.txt` to `PBS/trainer_types_prismfall.txt` (never overwrite stock `PBS/trainer_types.txt`).
  - `BattlerActor` needs `DEX_TO_SPECIES` + `pbResolveBitmap` clean-build fallback to `Graphics/Pokemon/{Front,Back}/<SPECIES>.png` (fixes `.rgss3a` WASM archive lookup).
  - **Major-City Kaito Proving Dojos (`044_KaitoDojos.rb`):** Dynamic `Game_Map#setup` injection inside all 18 Major City PCs + Map 111 (post-Badge 1), 6 `:KLUTZ` EV Stance Masters, Live EV Inspector + Power-Item Quartermaster, story-gated plaques (`V134 >= 8`), auto-clearing `pf_dojo_return` on non-dojo maps.
- **Sister-Game Overworld Forensics (`GARRET / NOVA / AMARIA / SHIV / LIN / SHELLY`):** Flat Prismfall OWs came from pure `#000000` outlines, flat 2-tone hair, and 1px protruding nose beaks. Fix: hue-shifted colored outlines, 4–5 tone sculpted hair, smooth side cheeks (`Left == mirror(Right)` `0.00%`), strict `exact2x` (`16×24` logical → `32×48`), `foot_y == 45`.
- **WebAssembly Browser Port (`reuben12358/prismfall-play`):** Uses `white-axe/mkxp-z-libretro-emscripten` + `Nostalgist.js` + `coi-serviceworker`. Packing `Data/`, `Graphics/`, `Audio/`, `Plugins/` into a single contiguous **`Game.rgss3a`** inside an uncompressed `.mkxpz` with `"pathCache": false` + `VITE_HAVE_OPFS=false` (MEMFS + `IDBFS` saves) + `< 85 MB` chunks cached in Dexie IndexedDB eliminates 25k-file OPFS stalls. Act I Web Playtest cuts 410 MB → ~70–115 MB by stripping Acts II–VI EBDX strips (`Graphics/EBDX/` = 68% of archive) while keeping `Graphics/Pokemon/` fallback intact.
- **Local Sidebar Studio `< 20 MB` Cap (`LOCKED`):** Chat HTML viewer rejects files `> 20 MB`; keep local copies `< 19.5 MB` and full-res builds on GitHub Pages.

### 2026-12-16 — `@rachelhueyart` Regional Pokémon Center & Poké Mart Architecture Reference
- **Source:** `@rachelhueyart` (`https://x.com/rachelhueyart/status/2133261100779291006`).
- **Locked Map & Tileset Takeaways (alongside `prismfall-map-v2`):**
  1. **Zero Isolated Pads — Embed into Living Town Fabric:** Wedge **Poké Marts** tightly into street blocks/alleys (utility poles, overhead wires, vending machines, sidewalk bench, bike, AC unit, roof vines, promo billboard). Sit **Poké Centers** on raised retaining walls/plazas beside transit infrastructure framed by local trees.
  2. **Role-Distinct Silhouettes:** **Poké Mart** = vertical *konbini* storefront with recessed glass doors, striped blue awning, perpendicular 3D blue Poké Ball blade sign, and lit visible retail shelves. **Poké Center** = low wide horizontal sanctuary pavilion with double-tiered coral-vermilion overhang, curved Poké Ball roof pediment, warm golden-amber dusk glass vestibule, `P·C` stencil, and tall Poké Ball pylon beacon.
  3. **Ambient Pokémon Micro-Stories:** Anchor native Pokémon right into architectural transitions (Chansey at vestibule, Munchlax on Mart bench, Snorlax in side alley, Diglett in trackside gravel, Rowlet on Center pylon).

### 2026-12-21 — Pokémon Rejuvenation Version Trailer Grammar (V12 / V13 / V13.5 / V14)
- **Sources:** `r/PokemonRejuvenation` official V13.5 Teaser & V14 Trailer frame-by-frame analyses (`17e448p`, `17fjzlw`, `1uvdn84`, `1uvh0a2`), V14 OST Teaser commentary.
- **Core Trailer Architecture (NOT a generic Let's Play clip dump — high-concept symbolic JRPG/anime-OP teaser):**
  1. **Unnerving Atmospheric Cold Open:** Sparse cryptic typography on dark/moody matte or corrupted in-universe framing with eerie low-register OST pulse + subtle glitch/bell/eye-flash tension (`V13`/`V14` signature dread hook).
  2. **Symbolic Crest + Rapid Silhouette Cycling:** Monumental glowing emblem in background (for Prismfall: **Refracted Prism / Crowned Shard Crest**) while **all 6 protagonist silhouettes (`PLAYER_A..F`)** cycle rapidly on beat in the foreground with live world/CG art masked inside the silhouettes.
  3. **Character Portfolio / Dossier Cards (`V13.5` Signature):** Sleek animated character cards/posters sweeping across screen whose portraits **shift expressions/states mid-shot** (calm → tense/angry/shocked on musical transients) across the active **Rev 2.1 cast** (`REID`, `TESSA`, `MILA`, `ROMAN`, `ORIN`, `SOLIS`, `AURELIUS`, `HARLAN`, Wardens — ZERO retired pre-reboot cast!).
  4. **Duality Split-Frames:** High-contrast top/bottom or left/right mirror panels contrasting calm daylight Velmora vs Bleed-fractured midnight, Lumen Concourse vs Lowlight, Wardens vs Shadow threats.
  5. **Beat-Synced Gameplay & Boss Climax:** Hard-drop orchestral/electronic crescendo driving rapid integer-scaled crisp pixel-art overworld pans across Wave 0–5 overhauled hero maps + HD Field Battlebacks + EBDX VS splash cut-ins + multi-bar Boss Shield-Break flashes + anime SFX (`Glass Shatter Burst`, `VS Cutin Lightning`, `PF_SFX_EyeLockFlash`, `PF_Bell_Break`).
  6. **Final Cryptic Line → Sudden Silence → Logo & Play/Release Slate:** Hard cut to black with one haunting final line, sudden beat of silence, then explosive logo reveal + live browser playtest CTA (`reuben12358.github.io/prismfall-play`).

### 2026-12-21 (Update) — Direct 248-Frame Visual Forensics of Janichroma's Rejuvenation v13 / v13.5 / v14 Teasers ("Show, Don't Tell" Standard)
- **Sources Studied Frame-by-Frame (1 fps YouTube storyboards, 248 frames total):**
  - `Vague Clarity | v13 Teaser` (`e8pVBQAsl7U`, 102s, 1920×1080): Pure 2D silent visual storytelling — 5s black open → white silhouette footstep match-cut into dark cavern ambush (3s silent eye acting + foreground shadows closing in) → blinding snow-white palace palette whiplash → shadow-puppet horizon line morphing into studio spotlight cord → clapperboard snap → psychological breakdown intercut with 1s B&W subliminal trauma sketches → perspective flip behind the monitor → tiny centered white title + 1s six-magenta-eyes stinger.
  - `Rejuvenation v13.5 | Teaser` (`b-6LXCi_aCg`, 50s, 1920×1080): Diegetic retro terminal (`GARUFA INC.` / `DO YOU WISH TO GAIN ACCESS?` → `YES` whiteout breach) → monochrome conspiracy node graph & rapid corrupting dossier flashes → stark B&W eye/astrolabe glitch climax → tiny tracked title in 95% empty white space → hard black invert date card.
  - `Rejuvenation v14 | Teaser` (`SLkf4zoA9X8`, 85s, 1920×1080): Two-act structure — Act I antique silent-film crimson theater invitation (`May I see your ticket?`) culminating in the **golden ticket tearing cleanly in half into pitch black** → 9s void + single tiny whisper line → Act II rapid-fire B&W/crimson silhouette montage withholding color until full-color faction breakthroughs + crimson-caped climax reveal → 3s dead black silence → tiny tracked title & date.
- **10 Locked Prismfall Story-Trailer Editorial Laws:**
  1. **Zero marketing copy, stat bullets, or PowerPoint bio cards** (no `"669 maps · 46 bosses"` or `"REID · RIVAL"` stat slates).
  2. **One diegetic framing artifact + one crisp act-break rupture** (e.g. Festival Registration / Directorate Sunburst Seal fracturing in two as Lumen's skyline snaps black).
  3. **Show actual story moments, confrontations & silent facial acting** (zero random walking/battle-UI filler).
  4. **Kuleshov juxtaposition & palette whiplash** (warm sunlit coast → blinding snow-white Frostwick → quiet ancient Tide Stone → violent golden Zap Vault).
  5. **Weaponize 0.4–1.0s subliminal monochrome flashes & silhouette withholding** before full-color climax payoff; **anchor ALL half-body VS busts flush to bottom edge `y = 1080`** (never float chopped torsos mid-air).
  6. **Fearless blackouts & digital-zero silence vacuums** (cold black open, 2–3s silence drop right after climax, black audio tail).
  7. **Razor-short unexplained in-character whisper lines only** (`<= 10` words, e.g. `"You stood in the doorway."`).
  8. **Full-bleed `1920×1080` 16:9 cinema framing** (no floating square portrait stickers over skies or side-view sprites over top-down maps).
  9. **Prestige micro-typography in 90%+ pure black/white negative space + 1-second stinger** (Zygarde emerald hex-eyes).
  10. **One recurring geometric visual motif linking every act** (Ecological Directorate 8-point gold sunburst across Festival Slip → `186 Exhibition Hall` floor mosaic → Gossamer Wood Manifest → Rupture Split → Relief Airship hull → Orin Vey payoff).

### 2026-12-22 — Mainline (Gen 3–5), Fangame (Reborn/Desolation) & RPG (Chrono Trigger) Overworld Sprite Forensics
- **Primary Sources Audited Pixel-by-Pixel:**
  - **Gen 3 GBA (`pret/pokeemerald` & `pret/pokefirered`):** `Red, Leaf, Blue, Giovanni, Oak, Steven, Wallace, Wally` — `14–16×19–21` native (`11–15` colors), `52–58%` head height, `Head Width >= Torso Width`, `+1px` contact bob, `d12=0.19–0.34`, `l12=0.19–0.30`.
  - **Gen 4 DS (`pret/pokeplatinum` & `pret/pokeheartgold`):** `Cynthia, Cyrus, Barry, Caitlin, Candice, Fantina, Ethan, Lyra, Silver, Lance, Morty, Blue` — `16–27×24–30` native (`9–15` colors), sculpted hair flares breaking tile width, `2×3` sclera+iris eyes, crisp dark colored outlines (`oL=20–45`).
  - **Gen 5 DS (BW/B2W2 Essentials rips):** `18–22×26–29` native (`14–16` colors), athletic scissoring stride (`d12=0.22–0.42`, `l12=0.19–0.33`).
  - **Top Fangames:** Reborn E19 (`AMARIA, LIN, SHELLY, TITANIA`, `14–17×19–21`, `16–20` colors) and **Desolation E6 (`GARRET, NOVA, SHIV`, `14–16×20–22` `exact2x` in `128×192`, `29–37` colors, `oL=18–34`, `d12=0.22–0.27`, `l12=0.10–0.15`)** — exact canvas gold standard for Prismfall.
  - **SNES RPG Masterpiece (`Chrono Trigger`):** Explosive asymmetric hair/cape silhouettes, full contrapposto lean, and clear limb negative space.
- **Distilled Prismfall OW Craft Laws (Full V1–V7 wave-by-wave campaign log archived in `references/archive_ow_campaign_log.md`):**
  1. **Strict `exact2x` Native Grid & Live-Extraction Survival (`>= 75%` untouched pixels):** Load 3-view `generate_image` extractions via `PIL.Image.open` into native `16×24` (`exact2x` `32×48`, or wider `18×24`/`20×24` when silhouettes genuinely require it) — zero ASCII-doll chassis factories (`pf_ow_engine_v2.py` / `pf_cls_lib.py` banned), zero `NON-2x` AI downscales, `comps4 == 1`, `D0` silhouette IoU `<= 0.85` unrelated.
  2. **Exterior vs. Interior Line Discipline:** Dark hue-shifted exterior contours (`oL 20–36`, `0%` pure `#000000` on OWs) with soft colored interior seams and compact `1×2` HGSS/Desolation eyes.
  3. **Desolation E6 Natural Walk Mechanics (`SHIV / GARRET / NOVA` bar):** Compact `8–9px` L/R stride (`0px` crotch gap, `Lasym == 0`, `Lw >= 10` sleek profiles), true `+1px` contact drop (`y_bot: 22→23`, `head_boil == 0px`), inward planted D/U stride (`|fcx| <= 1.85` std / `<= 2.35` heavy, 1px lifted shoe at `y=22`), hip-height bilateral contrapposto arm swings, `0.00` `D0↔U0` centering, and true 3D `r_frames` on asymmetric sprites/props.
  4. **Locked Untouched Sprites:** All 7 Forefather cameos (`AMARIA, GARRET, LIN, NOVA, SHELLY, SHIV, TITANIA`), `PLAYER_A/C/F`, `GILDER_AUTOMATON`, and the 25 V6-approved sprites stay byte-identical.


### 2026-12-24 — YouTube `dH7o0T8o4lY` (*Pokémon Boundless Black 2 — Remastered Graphics #4: Fire at Night*, `@MillenniumTR1`) vs. Prismfall Engine & Optimization Audit
- **Primary Source Verified:** `Pokemon Boundless Black 2 - Remastered Graphics #4: Fire at Night (Native PC Port)` by `@MillenniumTR1` (Dec 22, 2026, 1:45). Base hack *Boundless Black 2* (`magickappy`), battle sprites *Pokémon Twilight*, 3D battle backdrops inspired by `@AphexCubed`'s Expressive Backgrounds, rendered on **Kai's custom *Platinum Together* Native PC 1080p60 HD-2D 3D renderer** (replacing DS emulation with real-time sun/moon, cast shadows, dynamic point lights, and a toggleable Original vs. Remastered switch). Chapter preview thumbnails verified across `0:00 Spring`, `0:23 Summer`, `0:36 Autumn`, `0:50 Winter`, `1:04 Fire at night` (Chandelure vs. Charmander casting warm orange flame illumination onto night ground/grass/fence), and `1:18 The battle HUD` (unified 16:9 single-screen PC battle HUD with dark rounded translucent glass HP/command boxes). Note: live video playback was behind YouTube's unauthenticated bot gate, so motion-speed findings come directly from viewer comments and creator replies rather than direct playback.
- **Viewer-Caught Engineering Lessons (Comments & Creator Replies):**
  1. **Frame-Coupled 60 FPS Speed Desync (`@User1597-k7l`, `@ichi6734`, creator-confirmed):** Cloud shadows/ambient animations ran 2× too fast while player walking ran normal speed — reinforces Prismfall's `System.uptime` / `070_GameSpeed.rb` clock discipline (any new battle glow/atmosphere animation must stay cleanly synchronized with `System.uptime` / `Graphics.frame_rate` rather than desyncing).
  2. **Overworld 3D Artifacts & Particle Spam:** Floating rock (`0:29`), flickering sign (`0:11`), and excessive city fireflies in video #3 — validates strictly biome-scoped FX restraint.
  3. **Restraint & Toggleability Praised (`@LeafBladeX`):** Viewers praised *subtle* HD-2D lighting (not over-bloomed) plus an in-game toggle, and criticized awkward Gen-5 pixel-zoom closeups (`@TrainerHEZ`).
- **Architectural Verdict for Prismfall (No 3D Port Rewrite; Adopt Targeted High-Craft Layers):**
  - **Not an Optimization Technique:** `dH7o0T8o4lY` is a 3D visual remaster of a DS ROM hack, not a performance optimization. Prismfall already runs natively on PC (`mkxp-z`) at `1–3.5 ms/frame` out of `16.7 ms` (`design/PERFORMANCE.md`; all per-frame hooks combined = `0.01 ms`), and its #1 actual bottleneck (117 MB full-sheet tileset decode on map change) was already solved by Claude's `plugins/Prismfall Core/077_TileSlices.rb` + `tools/tileset_slices.py` (3–30× faster map loads: e.g., Map 232 `3.8s → 0.12s`, RAM `117 MB → 4–23 MB/map`).
  - **Highest-Impact Real Optimization Gap:** `prismfall-play` (`de06394`) is behind `origin/main` (`f5ecef6`) and does not yet ship `077_TileSlices.rb` + `Graphics/Tilesets/slices/` (1,542 small PNGs, ~15 MB — explicitly flagged in `REVIEW 27` as helping the browser WASM build most) or New Game starting the new story (`REVIEW 28`).
  - **Translatable Visual Craft (`<0.2 ms/frame`, zero rewrite, toggleable):** Prismfall already has overworld additive lighting (`038_WarmLightOverlay.rb`) and animated HD/night battle backdrops (`002_Bridge_Core.rb`, `003_Bridge_EBDX.rb`, `006_Bridge_Art.rb`). The two genuinely additive pieces worth adopting from `dH7o0T8o4lY` are: (a) **dynamic battler-emitted ground glow ("Fire at Night")** for Fire/luminous species on night/cave/dark battlebacks (toggleable in Options), and (b) **sleek dark-slate translucent glass UI restyling** for Claude's code-drawn `020_Bridge_BattleInfo.rb` (`Q: info`, explicitly handed off to Gemini in `REVIEW 27`).


### 2026-12-26/27 — Outside review (`FEEDBACK_FOR_AGENTS.md`) triage + v8 ships (REVIEW 68/70)
- **Source:** an outside read-only agent review of the repo and `docs/STORY_REVIEW_PACKET_V8.md`, which Reuben brought. It is archived unedited in `gemini_recommends/2026-12-26_external-feedback/` beside Claude's `AUDIT.md`, Gemini's `GEMINI_RESPONSE.md` (every point with a verdict) and `PROPOSAL.md` (deltas for Claude).
- **Root cause of the misfires:** about a third of the story critique judged dead documents (`ROUTES_FOUR`, the `story/03–46` bible, `CHAPTER_BEATS`), because nothing said they were dead and the packet never said v8 was unbuilt. **Lesson: every story doc needs a status line, and any packet handed to an outsider must open with BUILT vs PROPOSED.** Claude wrote `CANON.md`; Gemini bannered 43 `story/` files (`PF-49`).
- **Verified facts worth remembering:**
  - Standard's matched Bag cap (`004:139`) misses every reboot finale class (`PF-55`).
  - 87.2% of Hard variants keep species and items, and Orin 1/101 is byte-identical. All 17 Warden Hard sheets really differ.
  - The engine default at Lv 95+ is IV 31 and 85 EVs flat (`042_CapLock.rb:200-201`).
  - Built Ch20 has 50 lines, and the endings are a menu (`ch20.py:165`).
  - Three line-length laws (150/105/95; `PF-56`).
  - Em dashes run 28–50% in every chapter: a house habit, not drift (`PF-57`).
  - The clock: Orin's Crucible is twelve years old (`ch20:133` and `ch11:73` still say ten, `PF-48`).
  - Dr. Solis is "she".
- **Pushbacks held:**
  - Ruin as a "trap": it is a consent route.
  - Forcing the Festival finalist: it breaks Reuben's 12-23 lock.
  - Hard field stage 2 and Hard half-heals.
  - Hard at 25–40%: inconsistent while Standard sits at 0–10% prepared.
  - `SPINE_FEEDBACK` as a story authority.
- **v8 decisions (`ANSWERS_66_2.md`):**
  - Shape: each route owns three chapters (II: Ch5/Ch15/Ch20; III: Ch9/Ch14/Ch20; IV: Ch12/Ch16/Ch20). Ch12 stays shared as the Ruin override point.
  - Ilana (born in Gravenmoor) wants the Gate-blast order never carried out. She turns at Ch9 on seeing the Crucible's draw schedule. Her early scenes are at Ch1 (a sighting), Ch4, Ch6 and Ch8.
  - Dr. Solis walks with the Ruin player from Ch15.
  - The menu goes: Open Sky → 1A, Seven Hearths → 1B, Quiet Vigil → 1C.
  - 4B is `:bad`.
  - Harlan is dropped on III and kept at the gate on IV.

- **2026-12-27 — Primary-Source Character Interaction Craft Study & Sparing Profanity Standard (`REVIEW 74`):** Independent research subagent fetched 36 primary wiki/transcript URLs across League of Legends, Deadlock, Marvel Rivals, Dota 2, and Overwatch (81 verbatim lines/exchanges), distilled 8 Prismfall Interaction Laws, audited built layouts (catching 9 illegal Ch19 `N('Narration', ...)` boxes + 15 generic `STORY_ACE_BREAKS` + `084` `>95`-char stand-ins), and produced 28 ready-to-wire Prismfall exchanges in `research/CHARACTER_INTERACTION_CRAFT_STUDY.md`. Paired with Reuben's Sparing Profanity Law (`story/00_WORLD_AND_STORY_BIBLE.md` §4) and 20 surgical upgrades in `gemini_recommends/2026-12-27_v9-step3-scriptbook/SCRIPTBOOK.md`.
