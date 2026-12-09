# Reuben's Taste, Likes, Dislikes & Workflow Rules

Consolidated from direct user feedback across the entire Prismfall build (~356 subagent runs and 60+ studios).

---

## 1. Visual & Aesthetic North Star
- **Target look:** Clean, bright, expressive **Pokémon Black 2/White 2** + **Pokémon Rejuvenation V14** + **Pokémon Reborn** craft, with **Pokémon Desolation** FaceWindowVX dialogue portraits.
- **Professional sprite-artist feel:** Natural weight shift, dynamic readable silhouettes, layered clothing/folds, confident personality. **NEVER** "stiff", "wooden", "drawn on Pictionary", or "MS-Paint geometry".
- **Originality rule:** Prismfall original characters must NEVER look like official/famous characters (e.g., an early Juno portrait was rejected for "looking like Burgh wearing a wig") and must NEVER copy mainline B2W2 poses 1:1.

---

## 2. Explicit Likes / Approvals (Protect & Emulate)
| Area | What Reuben Approved / Loved |
| :--- | :--- |
| **VS Battle Start** | **B2W2 Elite Four (Shauntal) VS sequence** — "the perfect scenario": diagonal split bands, animated crackle bolts, dynamic chest-up bust with prop, 1.6s one-shot intro pose holding final hero stance. |
| **Player Concepts & Movement** | Reuben's Gemini boy/girl concepts (`PLAYER_A`/`PLAYER_B`: dynamic stance, layered jackets, confident pose); **v4.0 running forward head-tilt parity**; 6 protagonists (`A–F`) option. |
| **Juno Anchor Art** | Pre-existing `JUNO` portraits & overworld ("looks cool") — **never overwrite**. |
| **Tamsin Design Concept** | Cream silk moth-wing shawl, indigo weaver's dress, needles in bun, red thread spool. |
| **Rejuvenation Asset Compliance (2026-12-06)** | **MANDATORY LAW:** Follow `https://rejuvenationgame.com/asset-usage-permissions` strictly. **`VENAM`, `MELIA`, and `ALEXANDRA`** + all Rejuvenation-exclusive characters/quests/music are **PERMANENTLY SCRAPPED** (never re-add). **`tilesets/autotiles` ARE EXPLICITLY ALLOWED:** *"Fully free to copy and use. We do however highly recommend creating your own assets for these in the long run to give your game more of its own unique identity."* — **NEVER delete/purge Rejuv tilesets or autotiles for compliance!** Design principles learned from studying Rejuvenation stay 100% intact. Remaining 7 Forefathers cameos (`Shelly`, `Amaria`, `Titania`, `Lin` [Reborn] + `Shiv`, `Nova`, `Garret` [Desolation]) stay intact. |
| **Approved Original Characters & Classes (36 LOCKED — 2026-12-06)** | **NEVER TOUCH:** `CHAMPION_VALEN`, `ECHO_MORWEN`, `HOLLOW_ADMIN`, `HOLLOW_WICK`, `LEADER_DORIAN`, `LEADER_JUNO`, `LEADER_MARISOL` (*"might deadass have the best design so far... actually amazingly put"*), `LEADER_ODESSA`, `LEADER_ROWAN`, `RIVAL_JUNO`, `HARPOONER`, `CANTOR`, `EMBALMER`, `FOREMAN`, `ISENMAR_HIRDMAN`, `LAMP_RUNNER`, `LANTERN_ACOLYTE`, `MOON_BROKER`, `STREAMER`, `WARDGUARD`, `WELL_KEEPER`, `PUNK_ZARA`, `LEADER_CELESTINE`, `SUMP_BARON`, `LEADER_KAITO`, `LEADER_BASTIAN`, `LEADER_BRANN`, `HOLLOW_SABLE`, `HOLLOW_TEO`, `ASHKAAR_SOLDIER_M`, `WYRM_RIDER`, `GILDED_AURELIUS`, `HOLLOW_THISTLE`, **`LEADER_YSOLDE`, `HOLLOW_MOURNER`, `THORNWATCH`**. |
| **Lore-Driven B2W2 Signature Animations (2026-12-06)** | **NO COOKIE-CUTTER CLONES & ZERO PYTHON STICK-ARMS!** Every Gym Leader, Boss, Rival, and Faction Class MUST have a distinct signature animation rooted in `story/03_CAST.md` lore/props AND executed via **true B2W2 full-body pixel keyframes** (V7 single-keyframe `generate_image` anchored on untouched `F0` + official BW/B2W2 pose refs, quantized to `F0` palette with `0.0px` foot/head wobble) — NEVER crude Python geometric limbs or random particle clutter pasted onto a frozen mannequin. |
| **Non-Main Cast Portraits** | **Desolation close-up 3/4 style** (`SHIV`/`NOVA`/`GARRET` benchmark) + **ONE portrait per non-main character**. |
| **Story CGs** | Full-bleed **single-frame pixel/painted CGs** with locked-palette `_a → _b` beat swaps, verbatim `story/*.md` dialogue context, and nameless narration boxes (specifically loved `cg_ch00_dovetail_letter_a.png` over the ferry rail). |
| **Title Screens** | Signed-off Dynamic Act-Reactive Title Screens (`223_locked_dynamic_title_screens_proof.png`). |
| **Dorian Ace** | Locked **Meloetta** ace (`Smeargle, Chatot, Hisuian Zorua, Meloetta`). |
| **Gilded King** | Path B **Gilded King Aurelius** (personality-driven sovereign, Gilgamesh poise, NO Gate-of-Babylon portals; internal IDs renamed `GILDED_AURELIUS` / `AURELIUS`). |
| **Music Picks (Locked)** | Corbeau → Nyx; Iris → Festival; `youtu.be/9heoRINbo0o` → Kestrel K1–K7; `youtu.be/AFCUES5rr8I` → Brinecut/Gullcry Caves; Dorian baroque strings; Blue Archive *Unwelcome School* for peak comedy chaos; *Out of My Hands*. *(Venam's Rejuv theme removed per compliance.)* |
| **Difficulty Philosophy** | **Hard bosses are hard on purpose** (Groudon, Giratina, Zekrom, Kyogre, Arceus, Valen). Only **Casual** is eased; Standard & Hard remain punishing Reborn/Rejuv-tier puzzles. |
| **No Main-Story Legendaries** | Zero legendary/mythical/UB/Paradox captures before postgame (S160). Type: Null promised (delivered postgame); Ogerpon stays a story partner, never party. |

---

## 3. Explicit Dislikes / Rejections (NEVER Repeat)
| Area | What Reuben Rejected & Why |
| :--- | :--- |
| **Frantic / Over-Animated Cameos** | *"looks god awful still… it looks so damn fast? can we just stick to basic but cool animations starting from their default pose in the games?"* — **Root cause:** cramming dramatic multi-pose arcs into fast 10fps loops instead of slow, poised, subtle B2W2 idle-to-hero gestures starting from their canonical default stance. (`Melia`, `Titania`, `Alexandra` flagged; `Alexandra` reworked to V4.3 awaiting verdict.) |
| **Tiny Frontal Side-Cast Portraits** | *"these ones u generated for caedmon are horrible… use ur learnings from desolation"* — **Root cause:** tiny frontal head (~51% opaque fill) floating in empty space + flat median-cut muddy shading + generating 5–6 pointless expressions for side NPCs. Fixed by `prismfall-portrait-standard`. |
| **Early Cutscene `.ogv` Movies & Slideshows** | AI `.ogv` movies and 0.4s/shot rapid-cut slideshows rejected. **Directive:** 100% **in-engine `mkxp-z` tilemap choreography** (`017_AdvancedAnimations.rb`) + clean single-frame Story CGs. |
| **Busy / Jittery Dialogue** | v1 expressive dialogue rejected as too busy (bouncing/bobbing portraits, auto-spamming emotes on every line). **Locked v2 rule:** `0px` static portraits, sparse (`<= 3`) earned emotes only. |
| **Flat Tabletop Maps & Tiny PCs** | Diagnosed and confirmed 100% right: `15×11` broom-closet Pokémon Centers (smaller than one 16×12 screen!), zero cast shadows, flat uniform luminance, 2-row spreadsheet cliffs, starry wallpaper void, boxy grey warehouse interiors. Fixed by `prismfall-map-v2`. |
| **Painted Rings on Natural Battlebacks** | Fake circular battle pads/rings drawn into natural fields (`Desert`, `Cave`, `Mountain`, `Meadow`, `New Moon`, etc.) clash with EBDX camera zoom. Fixed via **Padless Natural Fields** (`v5.3`). |
| **MS-Paint Cutscene VFX** | Smooth anti-aliased circles/ovals/zigzags drawn programmatically in Ruby over pixel art look hideous. All cutscene VFX must be crisp `exact2x` pixel-art sprite sheets. |
| **Playscript Rewordings** | 769 reworded lines in Gemini's playscripts were rejected — canon `story/*.md` wording stays verbatim (only box cuts, `[name:]`, `[emote:]` presentation layer merged). |
| **Early In-House Character Art** | Juno battle sprite ("choppy, looks weird"), Player redo ("god awful", "stiff"), Dorian ("horrid"), Tamsin pixel art (bad execution, good concept). |
| **BGS Static / Clicky Placeholders** | Synthesized Rain ("flat static noise") and Machinery ("clicks over hiss") rejected; replaced by real CC0 field recordings in v5. |
| **Mismatched Anime Battle BGM** | Never swap authentic Pokémon/RPG battle themes for mismatched anime battle songs. |
| **PERMANENTLY BANNED: `PLAYER_D` (Player 4) Prior Rejected Designs (2026-12-07)** | **PERMANENT BAN — NEVER GENERATE OR RESURRECT AGAIN:** (1) Brown-haired crimson-blazer + grey-pleated-skirt schoolgirl (`303`), (2) black-hair-with-red-streak red-jacket + grey-skirt (`2f946bff`), (3) over-cluttered blonde goggles/bandana "Sunburst Sky-Scout" (`305`), and (4) any crusty `dark_ratio` downsampled sprite or AI-downsampled overworld. Replaced from scratch by clean, uncluttered **Crimson Street-Runner (M)** (`307`) with silky `LANCZOS` extraction and 100% pixel-locked official Game Freak overworld anatomy matching `PLAYER_A/C/E/F`. |
| **PERMANENTLY BANNED: `PLAYER_B` (Player 2) Procedural Blocky & AI Bug-Eye Left/Right Walks (2026-12-07)** | **PERMANENT BAN — NEVER GENERATE OR RESURRECT AGAIN:** Both the procedural narrow-brick/horizontal-stump-ponytail template (`303`) AND any AI-downsampled side-walk sprite with giant white sclera bug-eyes, morphing heads, or broken legs (`305`). `PLAYER_B` Left/Right MUST use a **single pixel-locked hand-crafted head (`0%` morph, clean `1×2` dark eye matching `PLAYER_A/C/E/F` & `PLAYER_B Down`, curved white headband, compact high ponytail)** grafted onto the **exact official Game Freak 4-frame walk/run/bike/surf/fish body** (`307`). |

---

## 4. Workflow & Communication Preferences
- **Usage-credit / quota discipline (`TODO_QUOTA.md`):** Usage credits are reserved for story progress (new chapter scripts + key-events GIFs); plan-quota work covers backlog items. Always stay in Gemini's lane (items marked `(Gemini)` or art/maps/UI/studios).
- **5-Channel Permanent Review System (ZERO 1-Off Pages — 2026-12-06):** Reuben's artifact sidebar MUST stay at **<= 9 permanent channels** — NEVER create 1-off review pages, standalone markdown galleries, or orphan `.metadata.json` files! Route EVERY new asset/fix into its one true permanent channel (all with Approve / Needs Fix / Redo / Export Markdown):
  - **Master Hub:** `prismfall_studio_hub.md` + **Roadmap:** `PRISMFALL_COMPLETION_PLAN.md`
  - **Channel 1:** `prismfall_character_art_review_studio.html` (Battle Anims, VS Busts incl. Aurelius Candidate, Portraits incl. Caedmon/Bryn/Nell, Cameos)
  - **Channel 2:** `prismfall_player_movement_studio.html` (Protagonists `PLAYER_A–F`, now wired in engine at `0e543a52`)
  - **Channel 3:** `prismfall_world_art_studio.html` (Battlebacks, Overworlds, Title Screens, UI Proofs, Warning Box, Map QA)
  - **Channel 4:** `prismfall_rejuv_cg_wave{1,2,3}_studio.html` (Story CGs 20/20)
  - **Channel 5:** `prismfall_audio_studio.html` (Main Theme, Chapter BGM, Anime OST, SFX)
  - Stamp `🟡 WIP / UPDATING` BEFORE editing a studio; flip `🟢 READY` ONLY after Playwright + visual QA passes; always include 24/7 GitHub links (`https://github.com/reuben12358/prismfall/blob/main/art/previews/...`) inside the channel cards.
- **Zero friction:** Never ask Reuben to upload/paste files (source them ourselves); never tell him to open `localhost`; keep chat responses concise with clickable `file://` links; never re-summarize an artifact in chat after creating it.
- **When Reuben says "ur call" / Default Autonomy (2026-12-09):** *"unless i provide explicit feedback, ur allowed to work on ur own"* — Antigravity is permanently authorized to make artistic, technical, and prioritization judgment calls and execute end-to-end autonomously unless Reuben gives explicit feedback to the contrary. Document key calls cleanly in `decisions_log.md` / `TODO_QUOTA.md`.
- **Nano Banana 3 Art Boundary (Double-Blind Verified 2026-12-09):** Blind A/B testing (`OLD` vs `NEW` across 22 trainer sprites) proved crisp `1px`-outline `80×80` Gen-5 B2W2 sprites beat downscaled NB3 illustrations **`15–6` (1 tie)** because downscaled NB3 loses tall ~6.5-head B2W2 stature, `1px` dark outlines, and dark-outfit contrast. Reserve NB3 for high-res illustrated layers (Panoramas, Story CGs, Field Battlebacks, Epilogue/Montage/Game Over Plates) and blind-verified wins; fix flawed B2W2 trainer faces/poses via surgical native `80×80` pixel work keeping crisp `1px` dark outlines.
- **Zero "Background / Narration Event" Boxes — `WARNING:`-Only Narration Law (P1, 2026-12-06):** NEVER narrate physical actions or atmosphere in dialogue boxes (no `(she held out her hand...)`, no `(the night was lowly dark and dim)`). Convert every narrated event across the entire game into real **Pokémon Essentials in-engine events & Advanced Animations** (`MoveRoute`, acting charsets, tone/tint, weather/fog, emotes, SE, `017_AdvancedAnimations.rb` pixel VFX). **The ONLY allowed narration box is `WARNING: <reason>`**, rendered in the **APPROVED crimson-amber Warning UI** (`Graphics/Windowskins/speech pf warning.png` + `pf_warn_icon.png`, approved 2026-12-06) + warning SE so the player genuinely *feels* warned.
- **6-Pillar Game Over Design Law — Repurpose > Cut (P0, 2026-12-06):** NEVER use lazy 1-click "Choose Yes → instant Game Over" box-tickers! **Reuben prefers repurposing weak Game Overs rather than cutting them** (keep all 25 slots, elevating every one!). Every Game Over MUST follow Reuben's 6 Pillars: (1) multi-step choice chains (*"Holiday to Hoenn"* style), (2) showcased consequence via **Pokémon Essentials Advanced Animation** / dialogue before ending (e.g., handing the crown to Aurelius plays out the full consequence), (3) genuine narrative sense, (4) delayed/seeded Game Over paths where an earlier choice plays out across later events and/or a doomed confrontation fight (e.g., Rejuv's Erin fight), (5) a few obvious comedic joke Game Overs with cheeky animation payoffs, and (6) explicit `WARNING:` pre-gates & escalating hazard tension.

