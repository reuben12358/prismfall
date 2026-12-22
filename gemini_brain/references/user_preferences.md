# Reuben's Taste, Likes, Dislikes & Workflow Rules
**Status:** `ACTIVE-REV2.1` | **Archived Pre-Reboot Notes:** `references/archive_pre_reboot.md`

Consolidated from direct user feedback across the entire Prismfall build (~356 subagent runs and 60+ studios).

---

## 1. Visual & Aesthetic North Star (`ACTIVE-REV2.1`)
- **Target look:** Clean, bright, expressive **Pokémon Black 2/White 2** + **Pokémon Rejuvenation V14** + **Pokémon Reborn** craft, with **Pokémon Desolation** FaceWindowVX dialogue portraits and **`@haopanyo`** animated Legendary stage tableaus.
- **Professional sprite-artist feel:** Natural weight shift, dynamic readable silhouettes, layered clothing/folds, confident personality. **NEVER** "stiff", "wooden", "drawn on Pictionary", or "MS-Paint geometry".
- **Originality rule:** Prismfall original characters must NEVER look like official/famous characters (e.g., an early Juno portrait was rejected for "looking like Burgh wearing a wig") and must NEVER copy mainline B2W2 poses 1:1.

---

## 2. Explicit Likes / Approvals (`LOCKED` — Protect & Emulate)
| Area | What Reuben Approved / Loved |
| :--- | :--- |
| **VS Battle Start (`LOCKED`)** | **B2W2 Elite Four (Shauntal) VS sequence** — "the perfect scenario": diagonal split bands, animated crackle bolts, dynamic chest-up bust with prop, 1.6s one-shot intro pose holding final hero stance. |
| **Player Concepts & Movement (`LOCKED`)** | Reuben's Gemini boy/girl concepts (`PLAYER_A`/`PLAYER_B`: dynamic stance, layered jackets, confident pose); **v4.0 running forward head-tilt parity**; 6 protagonists (`A–F`) option; **`PLAYER_A`, `PLAYER_C`, `PLAYER_F` 100% LOCKED**; all protagonists MUST visibly carry an **adventure bag**. |
| **Juno Anchor Art (`LOCKED`)** | Pre-existing `JUNO` portraits & overworld ("looks cool") — **never overwrite**. |
| **Tamsin Design Concept (`ACTIVE-REV2.1`)** | Cream silk moth-wing shawl, indigo weaver's dress, needles in bun, red thread spool. |
| **Rejuvenation Asset Compliance (`LOCKED`, 2026-12-06)** | **MANDATORY LAW (`BANNED` list):** Follow `https://rejuvenationgame.com/asset-usage-permissions` strictly. **`VENAM`, `MELIA`, and `ALEXANDRA`** + all Rejuvenation-exclusive characters/quests/music/Battle UI/Aevian/Rift/Karma/Crests are **PERMANENTLY SCRAPPED** (never re-add). **`tilesets/autotiles` ARE EXPLICITLY ALLOWED** — **NEVER delete/purge Rejuv tilesets or autotiles for compliance!** Design principles learned from studying Rejuvenation stay 100% intact. Remaining **7 Forefathers cameos** (`Shelly`, `Amaria`, `Titania`, `Lin` [Reborn] + `Shiv`, `Nova`, `Garret` [Desolation]) stay intact. |
| **Approved Velmoran Forms & Gym Leaders (`LOCKED`, 2026-12-16)** | **NEVER TOUCH:** All **28/28 Velmoran Regional Forms** (Waves 1–3, 336 live assets), **12/19 Locked Gym Leaders** (`KAITO, ROOK, CORVIN, BRANN, ANJA, ILSA, BASTIAN, YSOLDE, MAGNUS, NYX, CELESTINE, ROWAN`), and approved active original classes (`HARPOONER, CANTOR, EMBALMER, FOREMAN, ISENMAR_HIRDMAN, LAMP_RUNNER, LANTERN_ACOLYTE, MOON_BROKER, STREAMER, WARDGUARD, WELL_KEEPER, PUNK_ZARA, SUMP_BARON, ASHKAAR_SOLDIER_M, WYRM_RIDER, GILDED_AURELIUS, THORNWATCH`). *(Archived pre-reboot locks moved to `references/archive_pre_reboot.md`.)* |
| **Lore-Driven B2W2 Signature Animations (`LOCKED`, 2026-12-06 / 12-16)** | **NO COOKIE-CUTTER CLONES & ZERO PYTHON STICK-ARMS!** Every Gym Leader, Boss, Rival, and Faction Class MUST have a radically distinct signature animation rooted in canon lore/props AND executed via **true B2W2 pixel keyframes** (anchored on untouched `F0`, `0.0px` foot/head wobble) — NEVER generic breathing sways, repeated Poké Ball templates, or crude Python geometric limbs. |
| **Non-Main Cast Portraits (`LOCKED`)** | **Desolation close-up 3/4 style** (`SHIV`/`NOVA`/`GARRET` benchmark) + **ONE portrait per non-main character** (`prismfall-portrait-standard`). |
| **Story CGs (`ACTIVE-REV2.1`)** | Full-bleed **single-frame pixel/painted CGs** with locked-palette `_a → _b` beat swaps, verbatim `story/*.md` dialogue context, and nameless narration boxes (specifically loved `cg_ch00_dovetail_letter_a.png` over the ferry rail). |
| **Title Screens (`LOCKED`)** | Signed-off Dynamic Act-Reactive Title Screens (`223_locked_dynamic_title_screens_proof.png`). |
| **Dorian Ace (`LOCKED`)** | Locked **Meloetta** ace (`Smeargle, Chatot, Hisuian Zorua, Meloetta`). |
| **Gilded King (`LOCKED`)** | Path B **Gilded King Aurelius** (personality-driven sovereign, Gilgamesh poise, NO Gate-of-Babylon portals; internal IDs `GILDED_AURELIUS` / `AURELIUS`). |
| **Music Picks (`LOCKED`)** | Corbeau (GlitchxCity) → **every ordinary trainer battle** (Reuben, 2026-12-22; no longer Nyx, who needs a new theme); Iris → Festival; `youtu.be/AFCUES5rr8I` → Brinecut/Gullcry Caves; Dorian baroque strings; Blue Archive *Unwelcome School* for peak comedy chaos; *Out of My Hands*. |
| **Difficulty Philosophy (`LOCKED`)** | **Hard bosses are hard on purpose** (Groudon, Giratina, Zekrom, Kyogre, Arceus, Champion Harlan, Corvin, Magnus, Sigrun). Casual bosses keep their full teams and are eased by level; Standard & Hard remain punishing Reborn/Rejuv-tier puzzles. |
| **No Main-Story Legendaries (`LOCKED`)** | Zero legendary/mythical/UB/Paradox captures before postgame (`S160`). Type: Null promised (delivered postgame); Ogerpon stays a story partner, never party. |

---

## 3. Explicit Dislikes / Rejections (`BANNED` — NEVER Repeat)
| Area | What Reuben Rejected & Why |
| :--- | :--- |
| **Frantic / Over-Animated Cameos** | *"looks god awful still… it looks so damn fast? can we just stick to basic but cool animations starting from their default pose in the games?"* — Cramming multi-pose arcs into fast 10fps loops instead of slow, poised B2W2 idle-to-hero gestures from their canonical default stance. |
| **Tiny Frontal Side-Cast Portraits** | Tiny frontal head (~51% opaque fill) floating in empty space + flat median-cut muddy shading + generating 5–6 pointless expressions for side NPCs. Fixed by `prismfall-portrait-standard`. |
| **Early Cutscene `.ogv` Movies & Slideshows** | AI `.ogv` movies and 0.4s/shot rapid-cut slideshows rejected. **Directive:** 100% **in-engine `mkxp-z` tilemap choreography** (`017_AdvancedAnimations.rb`) + clean single-frame Story CGs. |
| **Busy / Jittery Dialogue** | v1 expressive dialogue rejected as too busy (bouncing/bobbing portraits, auto-spamming emotes on every line). **Locked v2 rule:** `0px` static portraits, sparse (`<= 3`) earned emotes only. |
| **Flat Tabletop Maps & Tiny PCs** | `15×11` broom-closet PCs, zero cast shadows, flat uniform luminance, 2-row spreadsheet cliffs, starry wallpaper void, boxy grey warehouse interiors. Fixed by `prismfall-map-v2`. |
| **Painted Rings on Natural Battlebacks** | Fake circular battle pads/rings drawn into natural fields clash with EBDX camera zoom. Fixed via **Padless Natural Fields** (`v5.3`). |
| **MS-Paint Cutscene VFX** | Smooth anti-aliased circles/ovals/zigzags drawn programmatically in Ruby over pixel art look hideous. All cutscene VFX must be crisp `exact2x` pixel-art sprite sheets. |
| **Playscript / Map Rewordings** | 769 unapproved reworded lines in Gemini's playscripts were rejected — map layouts, playscripts, and cutscenes MUST render canon `story/*.md` lines verbatim (only box cuts, `[name:]`, `[emote:]` presentation layer). Spoken dialogue elevation happens ONLY during deliberate, Claude-coordinated `story/*.md` passes. |
| **Early In-House Character Art** | Juno battle sprite ("choppy, looks weird"), Player redo ("god awful", "stiff"), Dorian ("horrid"), Tamsin pixel art (bad execution, good concept). |
| **BGS Static / Clicky Placeholders** | Synthesized Rain ("flat static noise") and Machinery ("clicks over hiss") rejected; replaced by real CC0 field recordings in v5. |
| **Mismatched Anime Battle BGM** | Never swap authentic Pokémon/RPG battle themes for mismatched anime battle songs. |
| **No Puzzle Skips (`LOCKED`, 2026-12-20)** | Zero puzzle skips anywhere in the game. |
| **`BANNED`: `PLAYER_D` Prior Rejected Designs (2026-12-07)** | **PERMANENT BAN:** (1) Brown-haired crimson-blazer + grey-pleated-skirt schoolgirl (`303`), (2) black-hair-with-red-streak red-jacket + grey-skirt (`2f946bff`), (3) over-cluttered blonde goggles/bandana "Sunburst Sky-Scout" (`305`), and (4) any crusty `dark_ratio` downsampled sprite or AI-downsampled overworld. |
| **`BANNED`: `PLAYER_B` Blocky & AI Bug-Eye Left/Right Walks (2026-12-07)** | **PERMANENT BAN:** Procedural narrow-brick/horizontal-stump-ponytail template (`303`) AND AI-downsampled side-walk sprites with giant white sclera bug-eyes, morphing heads, or broken legs (`305`). `PLAYER_B` Left/Right MUST use a single pixel-locked hand-crafted head (`0%` morph) grafted onto the exact official Game Freak 4-frame walk/run/bike/surf/fish body. |

---

## 4. Workflow, Autonomy & Quality Directives (`ACTIVE-REV2.1`)
- **Usage-credit / quota discipline (`TODO_QUOTA.md`):** Usage credits are reserved for story progress; plan-quota work covers backlog items. Always stay in Gemini's lane (items marked `(Gemini)` or art/maps/UI/studios).
- **5-Channel Permanent Review System (ZERO 1-Off Pages — 2026-12-06):** Keep active sidebar artifacts `<= 9` permanent channels (Master Hub, Roadmap, Channels 1–5) — NEVER create 1-off review HTML/MD galleries. Stamp `🟡 WIP / UPDATING` before editing; flip `🟢 READY` only after Playwright + visual QA passes; keep local copies `< 19.5 MB` and republish full-res studios to `gh-pages`.
- **Zero friction:** Never ask Reuben to upload/paste files; never tell him to open `localhost`; keep chat responses concise with clickable `file://` links; never re-summarize an artifact after creating it.
- **Default Autonomy (`LOCKED`, 2026-12-09):** Unless Reuben gives explicit feedback otherwise, Antigravity is permanently authorized to make artistic/technical judgment calls and execute end-to-end autonomously.
- **Nano Banana 3 Art Boundary (`LOCKED`, Double-Blind Verified `15–6`, 2026-12-09):** NEVER overwrite crisp `1px`-outline `80×80` Gen-5 B2W2 trainer sprites with downscaled NB3 illustrations. Reserve NB3 for high-res illustrated layers (Panoramas, Story CGs, Field Battlebacks, Epilogue/Montage/Game Over Plates) and blind-verified wins; fix B2W2 trainer faces/poses via surgical native `80×80` pixel work.
- **`WARNING:`-Only Gameplay Narration Law (`LOCKED`, 2026-12-06):** NEVER print `(bracketed stage directions)` or background narration boxes in gameplay/map/cutscene spoken dialogue. Stage physical actions/atmosphere as live Essentials events & `017_AdvancedAnimations.rb` VFX. In gameplay dialogue, the ONLY allowed narration box is `WARNING: <reason>` using approved `Graphics/Windowskins/speech pf warning.png` + `pf_warn_icon.png` *(dedicated full-bleed `cg_*.png` Story CG plates are the sole exception for brief nameless scene-setting captions)*.
- **6-Pillar Game Over Design Law — Repurpose > Cut (`LOCKED`, 2026-12-06):** Keep all 25 Game Over slots and elevate weak ones via: (1) multi-step choice chains, (2) showcased consequence via Advanced Animation/dialogue, (3) narrative sense, (4) delayed/seeded consequences & doomed confrontation fights, (5) rare obvious comedic joke payoffs, and (6) explicit `WARNING:` pre-gates.
- **Sakuga Choreography & Sparse-SFX Laws (`LOCKED`, 2026-12-13):**
  - Use authentic Pokémon sounds sparingly; reserve custom anime SFX (`PF_SFX_*`) strictly for 1–2 earned climax peaks per scene.
  - Pokémon-native battle logic ONLY (e.g., Golurk uses Shadow Punch, canon rocket-jet leg thrusters, Flash Cannon — never DBZ flames); enforce 100% type-chart accuracy; south-side battlers use `Back/*.png` facing NORTH; keep Ch1 Kaito exhibition as 1v2 (Kaito's solo Lucario vs 2 challengers).
  - Use trainer cut-ins ONLY where showmanship fits naturally (e.g., Kaito Exhibition, climax bosses — NOT stealth/ambush scenes like Nyx); keep battle choreography fast & kinetic.
- **Overworld Craft Bar (`LOCKED`, 2026-12-13):** Hold up beside Reborn/Desolation sprites (`GARRET / NOVA / AMARIA / SHIV`) — hue-shifted colored outlines, 4–5 tone sculpted hair, bright eyes, zero side-profile beaks, strict `exact2x` (`16×24` logical → `32×48`).
- **Hype Battle Music & Unnoticeable Ear-Candy Law (`LOCKED`, 2026-12-13):** Study GlitchxCity tracks for true highs/lows, chord richness, leaping melodies, and sidechain bounce; tuck any game soundbytes `-15 to -18 dB` inside percussion/crashes (NEVER exposed in dead space).
- **Web Playtest Release Strategy (`ACTIVE-REV2.1`):** Ship browser playtests **1 act at a time** (starting with Act I Web Playtest Edition, ~70–115 MB) so friends jump in fast without a 410 MB download.
- **24 MiB Media Budget & Smart Chat Rotation Law (`LOCKED`, 2026-12-16 / 12-21):** Main orchestrator thread = strictly **0 MiB inline media** (NEVER `view_file` images/videos or `generate_image` in main thread). Isolate visual work inside focused subagents (`<= 2` active, compact `80–180 KB` JPEG proof sheets). **Stay in the same chat across multiple milestones** (do NOT switch chats after every milestone — Reuben hates over-switching); still push + refresh `CURRENT_HANDOFF.md` after each milestone, and proactively warn & rotate ONLY when genuinely approaching compaction (`GEMINI.md` — NO routine `/compact`).
- **`@haopanyo` Animated Boss & Milestone Stage Tableaus (`LOCKED`, 2026-12-16):** Low-angle 3/4 over-the-shoulder pixel-art boss tableaus (`512×384` `exact2x`) with bold elemental color scripts, rim lighting, volumetric god-rays, `0` boil static architecture, and looping environmental VFX — built strictly around **Story Reboot Rev 2.1** cast & Legendaries (`Orin Vey`, `Harlan & Zygarde`, `Kyogre`, `Groudon`, `Giratina`, `Zekrom`, `Reshiram`, `Arceus`).
- **NB3 / AI Studio Credits Reminder (`LOCKED`, 2026-12-17):** Before ANY AI image-generation art batch, check for `GEMINI_API_KEY`; if missing, remind Reuben to claim Google AI Pro/Ultra monthly API credits with a Spend Cap first. Never add GitHub Actions workflows without asking; keep repos public/free.
- **Uncompromising Craft, Authentic Research & Honest Pushback (`LOCKED`, 2026-12-21 — Startup Rule in `GEMINI.md`):** Never take shortcuts, never skimp on details, and always give 100% effort. **Quality over speed, always** — rushed or low-quality work creates net-negative rework. Every research task must be 100% authentic first-principles due diligence (inspecting primary sources, real files/code/frames/data, trade-offs) — **NEVER** cut corners with shallow "glossaries". **Never be a yes-man:** push back, disagree honestly when Reuben is wrong or a plan is flawed, and advocate for what is genuinely best.
