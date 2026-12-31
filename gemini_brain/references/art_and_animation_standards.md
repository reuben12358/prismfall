# Art, Sprite, Animation, Battleback, CG & UI Standards
**Status:** `ACTIVE-REV2.1` | **Playbook:** `playbooks/sprite_pixel_hygiene.md` | **Archived Pre-Reboot Notes:** `references/archive_pre_reboot.md`

Every technical spec and visual lesson learned from 356+ runs across character sprites, cameos, battlebacks, UI waves 1–11, and Story CGs.

---

## 1. Universal Pixel-Art Hygiene Gate
Every pixel-art PNG delivered to `graphics/` MUST pass:
- **Exact 2× native grid (`exact2x=True`):** Drawn at native `1×` pixel resolution, upscaled `2×` nearest-neighbour so every art pixel is an exact `2×2` block.
- **Hard binary alpha (`semi == 0`):** Every pixel alpha is strictly `0` or `255`. Zero anti-aliased halo fringes.
- **Zero orphan pixels (`orphans == 0`)** and **zero pure `#000000` outlines** where coloured dark line art fits better (especially on overworlds & portraits).
- **Real PNG format:** NEVER rename a `.webp` or `.jpg` to `.png` — `mkxp-z` crashes on map load (caught on 14 cameo charsets during Act I walk!).
- **Triple-sync (`nlink == 1`, SHA-256 identical):**
  1. `graphics/...`
  2. `art/out/Graphics/...`
  3. `/home/antigravity/pf_engine_run/game/Graphics/...`

---

## 2. Exact Asset Format Table

| Asset | File Size | Native Grid | Layout & Anchor Rules | Path |
| :--- | :---: | :---: | :--- | :--- |
| **Trainer Battle Front (Animated)** | `2560×160` (`16× 160×160`) | `80×80` / frame | One-shot intro (1.6s), holds last frame (`F15`). Feet `2–3` native px above bottom, centered. | `Graphics/Trainers/<TYPE>.png` |
| **Trainer / Player Back (5-Frame)** | `800×160` (`5× 160×160`) | `80×80` / frame | `F0` idle, `F1` wind-up, `F2` cocked, `F3` throw, `F4` follow-through. Built from official B/W back templates (`M/official_bw_back_kit/`). | `Graphics/Trainers/<TYPE>_back.png` |
| **Overworld Walk Sheet** | `128×192` (`4×4` of `32×48`) | `16×24` / frame | Rows: Down, Left, Right, Up. Cols: Stand, StepL, Stand, StepR. Foot baseline `y=45` (px). **`Left == mirror(Right)` (`0.0%` pixel diff!)**. | `Graphics/Characters/<NAME>.png` |
| **Player Movement Sheets** | `128×192` (walk/run/bike/surf); `384×320` (fish/surffish) | `16×24` | Run sheets MUST have **forward head-tilt parity** (`v4.0`). Anchor feet identically across walk/run/bike/surf/fish so zero jump on transition. | `Graphics/Characters/PLAYER_<X>_*.png` |
| **4-Pose Acting Sheets** | `128×48` (or `4×4` `128×192`) | `16×24` / cell | Same `32×48` cell & `y=45` baseline as canonical OW; `0` foreign palette colours. Engine auto-detects `4×4` if `h >= 4 * cell_w`. | `Graphics/Characters/pose_<NAME>.png` |
| **Dialogue Portraits** | `96×96` | `48×48` | See **`prismfall-portrait-standard` (v3)**: Study Desolation (`SHIV/NOVA/GARRET`) + `JUNO` art level (`~78%–98%` tight close-up, `#000000`/ink-dark lashes & occlusion + selective colored outlines, `22–32` colors, ZERO blind Python face-repainting) applied to 100% original Prismfall characters (**ZERO Desolation `ImagePaths` reskins**), strictly 1-by-1. Main cast (`CAST`) gets base approved first; **Non-main cast gets ONE file `ID.png`**. | `Graphics/Portraits/<ID>[_<expr>].png` |
| **VS Cut-in Bust** | `256×160` (or `256×136`) | `128×80` | Chest-up with prop/hand; bottom 136px shown (top 24px may crop). **Foes face LEFT** (top-right); **Players face RIGHT** (bottom-left). | `Graphics/EBDX/VS/<ID>.png` |
| **Battlebacks (HD)** | `864×693` (or EBDX HD pair) | Painted/HD | Natural fields = **100% padless** (`PASS_PADLESS`, zero painted rings). Arenas = Frozen-Lake-aligned floorplates. | `Graphics/EBDX/Battlebacks/...` |
| **Story CGs** | `512×384` | Full-screen | Locked-palette `_a` (opening) → `_b` (beat swap) with minimal background drift (`MAE < 1.5`). Keep key focal anatomy above `y=288` (above dialogue box!). | `Graphics/Pictures/cg_*.png` |
| **Dynamic Title Screens** | `512×384` + `512×28` | Full-screen | Act-reactive `title` + `bg` pairs (`Act 1–6` + `Ruin`). | `Graphics/Titles/...` |

---

## 3. Battle Front Animation Laws (Game Freak B2W2 Movement Economy)
Learned from forensic pixel analysis of official B2W2 APNGs (Lance, Steven, Cheren) and Reuben's cameo feedback:
1. **1–2 Posture Law (One Signature Beat):** Execute **at most ONE clean gesture** (`Pose A → smooth 2–3 frame transition → Pose B → 2–3 frame cloth/hair settle → hold F15`). NEVER jump through 4–5 unrelated poses!
2. **Rock-Solid Structural Anchor (Zero Body Boil):** Legs, feet (`0.0px` foot drift unless taking 1 deliberate step), head height (`0–2px` drift), shoulders, and face stay **pixel-locked** across frames. Never redraw the whole torso every frame.
3. **Hold → Move → Settle → Hold Rhythm:** Hold `F0` long enough for the silhouette to read cleanly, transition smoothly, then animate ONLY secondary motion (cape hem, scarf, hair, single eye/Poké Ball glint) while the body stays frozen.
4. **Slow & Poised, Never Frantic:** Especially for cameos — start from the character's **canonical default in-game pose**, keep the motion **basic, cool, and slow**, and preserve `100%` of their original silhouette/palette.
5. **Eye Iris Check:** Always inspect faces at 1× battle size AND 6× zoom — never leave white eye slits without irises on rest frames.
6. **Zero Random VFX Pop:** Never spawn cartoon 4-point sparkles, vanishing wings, or smoke clouds that pop out of thin air without motivation (subtle, palette-matched glint/aura accents tied to a Poké Ball, steel weapon, or psychic palm are great when restrained).
7. **ABSOLUTE ZERO CODE-GENERATED PIXEL ART LAW — NanoBanana / Image-Gen ONLY (Reuben Final Ultimatum, 2026-12-31):** **ONLY NanoBanana (`generate_image`) or an equivalent visual image-generation tool may create, draw, redraw, or edit ANY pixel art, sprite, face, eye, blink, mouth, scar, Poké Ball, limb, or animation frame.** **PERMANENTLY BANNED:** ANY Python, PIL (`putpixel`, `ImageDraw`), grid/ASCII pixel drawing, "1× pixel-surgical animation", coordinate dictionaries, or per-character `extract_<name>.py` / `build_<name>.py` painting scripts. Generate coherent multi-frame sheets (`3×3` overlapping pairs or `4×4` flipbooks) in NanoBanana so cross-frame self-attention preserves the character's artstyle, face likeness, and line quality across frames, and unpack them ONLY via the single frozen read-only (`chmod 444`) character-blind mechanical slicer (`slice_nanobanana_sheet.py` / `extract_flipbook_4x4.py`). If ANY visual flaw remains after slicing, fix it **ONLY visually in NanoBanana**!
8. **NO CHOPPY SINGLE-KEYFRAME ANIMATIONS — USE OFFICIAL B/W & B2/W2 MOTION CURVES (Reuben, 2026-12-06):** All **159 official Pokémon B/W & B2/W2 animated trainer APNGs** (14 Unova Leaders, 33 PWT Gen 1–4 Leaders, 15 Champions/E4, 19 Rivals/Plasma/Story, 78 Trainer Classes) are cached in `M/bw_refs/` (`M/scratch/bw_b2w2_catalog.json`) and embedded in Channel 1's **`★ Official B/W & B2/W2 Anim Picker`** (`https://reuben12358.github.io/prismfall/channel1-characters.html#bw-picker`).

---

## 4. Cameo Art Permanent Locks (`LOCKED` — NEVER Violate)
- **7 Active Compliant Forefathers Cameos (`LOCKED`, 2026-12-06):** `Shelly`, `Amaria`, `Titania`, `Lin` (Reborn); `Shiv`, `Nova`, `Garret` (Desolation). *(Rejuvenation named NPCs `Venam`, `Melia`, `Alexandra` are `BANNED` / permanently purged per Rejuv compliance `c4cf93e3`; see `references/archive_pre_reboot.md`.)*
- **Portraits:** Reborn cameos use untouched 1:1 VS cut-in crops; `SHIV`/`NOVA`/`GARRET` use untouched Desolation originals.
- **VS Busts (`EBDX/VS/<NAME>.png`):** 100% untouched originals — **never overwrite**.
- **Overworlds:** All 60 cameo OW sprites — **locked, never touch**.
- **2D Battle Anims:** **Approved / Untouchable:** `FESTIVAL_SHELLY`, `FESTIVAL_AMARIA`, `FESTIVAL_LIN`, `FESTIVAL_SHIV`, `FESTIVAL_NOVA`, `FESTIVAL_GARRET` (plus `FESTIVAL_TITANIA` pixel-locked V6/V7).

---

## 5. Back-Sprite Pipeline (`M/official_bw_back_kit/`)
- Use official Game Freak Gen 5 5-frame back templates (`Hilbert`, `Hilda`, `Nate`, `Rosa`, `Cheren`, `Bianca`, `Hugh`, `Juniper`) on chroma-key plates:
  - **Magenta `#FF00FF`** default; switch to **Cyan `#00FFFF`** for characters wearing pink/magenta/purple/crimson (`JUNO`, `SIGRUN`, `MARISOL`, `WENLOW`) so chroma keying never eats clothing!
- Run `extract_official_bw_backs.py` and verify all 5 frames anchor identically on the bottom edge.

---

## 6. UI Reskin Rules (Waves 1–11 Lessons)
- **Strict size parity:** Every replaced PNG under `Graphics/UI/`, `Graphics/EBDX/Pictures/UI/`, and `Graphics/Windowskins/` MUST have the **exact pixel dimensions** of the stock file in `/home/antigravity/pf_engine_run/base/`.
- **Gen 9 Pack Status Rows (CRITICAL):** Gen 9 Pack adds **Drowsy (pos 5)** and **Frostbite (pos 6)**, shifting `FAINTED`, `PKRS`, and `TOX` down by 2 rows!
  - `Graphics/UI/statuses.png` = **`44×144`** (9 rows of 16px: `SLP, PSN, BRN, PAR, FRZ, DRW, FRB, FNT, PKRS`).
  - `Graphics/UI/Battle/icon_statuses.png` = **`44×128`** (8 rows of 16px: `SLP, PSN, BRN, PAR, FRZ, DRW, FRB, TOX`). Note pill outline sits at `x=0/21` native on `icon_statuses` vs `1/20` on `statuses` (letters `+1px`).
- **EBDX Move Buttons:** `Graphics/EBDX/Pictures/UI/moveSelButtons.png` = **`396×1406`** (19 types × `74px` row = `72px` button + `2px` gap; stock is `396×1478` / 20 rows). Being 2px short clips Fairy!
- **Speech Windowskin:** `Windowskins/speech hgss 1.png` (`96×48`) must have its white interior panel **centered** (16px border slice) so Essentials doesn't stretch a grey band down the right 60px.

---

## 7. Original Prismfall Portrait Standard v3 (Reuben Lock, 2026-12-27 / 12-31 — Full Spec in `prismfall-portrait-standard`)
- **Art-Level North Star (Study, Never Reskin):** Study **what makes Desolation (`SHIV / NOVA / GARRET`) and `JUNO` look awesome** — NEVER pass `SHIV / NOVA / GARRET` in `ImagePaths` to reskin them, AND NEVER flee from high-contrast anime craft into flat/soft/zoomed-out art!
- **6 Empirical Pixel Laws of `SHIV / NOVA / GARRET / JUNO` (`96×96` = `48×48` `exact2x`, `22–32` colors):**
  1. **Tight Face-and-Collar Close-Up (`~78%–98%` fill, chin at `y=39..45`):** Head commands the box (NO zoomed-out shoulders/chest!).
  2. **Big `6–7px` Anime Eyes (`24–36` native px each):** Pure `#000000` / `Y<=12` upper lashes, `#ffffff` sclera & catchlights, vivid multi-tone irises, brows hugging `0–1px` above lashes.
  3. **True Black / Ink-Dark Value Anchors (`DR = 249–255`):** DO NOT ban `#000000` on portraits — all 4 gold benchmarks use `40–269` `#000000` px + `236–351` `Y<20` px paired with hue-shifted selective colored outlines!
  4. **Layered Hair Ribbons:** Distinct locks across forehead/temples with crisp 1px dark interior creases & cast forehead shadows.
  5. **Clean Facial Planes + Bold Chin-Cast Shadow:** Pops cleanly in 3D at `1×`.
  6. **NanoBanana-Only Native-Grid Pipeline (ZERO Python Pixel-Painting, ZERO Median-Blur, ZERO Mixels):** Build an anti-trace card (`Trainers` F0 + `Characters` D0 + RGB swatches ONLY; omit `EBDX/VS` headshot & `SHIV/NOVA/GARRET`), generate `48×48`–`64×64` native-grid concepts visually in NanoBanana (`generate_image`) until clean, extract 1:1 purely mechanically (ZERO code pixel-painting!), and pass **FOUR gates**: (a) 0.2s visual appeal inline beside `SHIV / NOVA / GARRET / JUNO`, (b) **Greyscale Inner-Face-Only Same-Face Gate**, (c) **Warm Cream `#f6f0e0` `brightEdge == 0`**, and (d) **Periodic-Mixel Gate (`dup_rows_opq == 0`, zero `40→48` resize aliasing)**!

---

## 8. Coherent NanoBanana Sheet Pipeline & Crisp Integer Studio Law (Updated 2026-12-31)
- **PERMANENT BAN on ALL Code-Generated Pixel Art (`putpixel`, `ImageDraw`, `paint_pixel_limb`, `stamp_art`, `refine_*face*`, `ball_map`, `scar_coords`, ASCII bitmaps):** NEVER draw, patch, or touch up ANY human face, eye, mouth, scar, Poké Ball, limb, shoe, or clothing pixel in Python!
- **Coherent Multi-Frame NanoBanana Sheet Pipeline (ZERO Code-Painting):**
  1. Generate coherent **`3×3` overlapping sheet pairs** (for `24` frames = `3840×160` ON 1s @ `15.0 fps` native in Prismfall's `1.6s` engine: `Sheet 1 = F00..F08`, `Sheet 2 = F08..F16` anchoring Cell 0 directly onto `Sheet 1`'s rendered Cell 8) OR a coherent **`4×4` flipbook** (`16` frames = `2560×160`) in NanoBanana (`generate_image`) on a strict unused chroma key (`#00FF00` green, `#FF00FF` magenta, or `#00FFFF` cyan), anchored to the character's canon art & gold proportion references (`ROOK #1`, `BRANN #1`).
  2. Unpack **strictly via the ONE frozen read-only (`chmod 444`) character-blind mechanical slicer** (`slice_nanobanana_sheet.py` / `extract_flipbook_4x4.py`) — cell border trim → flood-fill chroma key → single uniform global scale → floor-anchored alignment (ZERO `head_cx = 40` chicken-gimbal floor skating!) → inner-core mode downsample → unified whole-strip distinct-cluster palette quantization → 1px orphan dust removal → `exact2x` PNG + GIF + benchmark QA proof sheet.
  3. Inspect EVERY sliced frame visually beside gold benchmarks (`ROOK #1`, `BRANN #1`, `TAMSIN`, Portrait, VS Cut-In) inside a fresh subagent; **if ANY frame, face, eye, prop, or motion beat looks off, regenerate visually in NanoBanana — NEVER write code to paint pixels!**
- **Official Rejuvenation Sprite Cropping Rule:** Any `180×180` (`90×90` native) battle sprite MUST be **trimmed/cropped 1:1 into `80×80` native (`160×160` `exact2x`)** — NEVER downsampled `90×90 -> 80×80`!
- **Crisp 1:1 Integer Review Studio Rendering Law:** Never render pixel art in HTML review studios with fractional CSS dimensions (`148px` on `256×136` = `1.088×`, `124px` on `96×96` = `1.292×`). Always enforce exact integer CSS sizes (`256×136` VS, `96×96` Portrait, `160×160` live `<canvas>`, exact `2×`/`3×` lightbox zoom), `-webkit-optimize-contrast; crisp-edges; pixelated`, and integer HiDPI `<canvas>` backing stores (`DPR = Math.max(1, Math.round(devicePixelRatio))`, `imageSmoothingEnabled = false`).

---

## 9. Official B/W & B2/W2 Animation Craft Standard (249-Sprite Forensic Study, 2026-12-06)

*Distilled from full programmatic forensic analysis (`M/scratch/analyze_bw_b2w2_anims.py`, `bw_b2w2_forensics.csv`, `prismfall_forensics.csv`, `forensic_summary.json`) and visual keyframe/heatmap inspection (`M/previews/292a_bw_b2w2_archetypes_keyframes.png`, `M/previews/292b_bw_b2w2_vs_prismfall_forensics.png`) across all **249 official Gen 5 trainer PNGs** in `M/bw_refs/` (`150` animated human B/W & B2/W2 trainers + `9` animated Pokéstar props + `1` transparent-rest fog + `89` static BW base sprites) vs **12 target / 91 total** Prismfall strips.*

### A. Quantitative Benchmarks: Official Gen 5 vs Legacy Prismfall Strips

| Forensic Metric | Official B2W2 Human (`n=150`) | Official All Anim (`n=159`) | Prismfall 12 Targets | Prismfall All 91 | Takeaway for Prismfall |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Canvas `80×80`** | `74.7%` (taller/wider for capes/leaps, e.g. Elesa `93×80`, Roxie `80×91`) | `70.4%` | `100.0%` | `100.0%` | Keep `80×80` native (`160×160` `exact2x`) and compose arcs cleanly inside `80×80`. |
| **Visible / Unique Frames (Median)** | **`27.5` vis / `17.0` uniq** *(IQR `12–20`, max `35`)* | `28.0` / `17.0` | **`16.0` / `4.0`** | `16.0` / `4.0` | **#1 Gap:** B2W2 draws **`4.25×` more unique cel frames** (`17` vs `4`)! |
| **Frame Timing & Rhythm** | **`50ms` (20 fps) motion bursts** + **`1000ms` rest hold** (`3.79s` loop) | `50ms` / `1000ms` (`3.80s`) | Flat `100ms` (10 fps), `1.60s` | Flat `100ms`, `1.60s` | Variable rhythm (hold → fast snap → slow settle → long hold) creates weight. |
| **Rest-Pose Hold % / Total Held Time %** | **`60.6%` rest** / **`78.5%` total held** | `60.5%` / `77.5%` | `31.2%` / `56.2%` | `31.2%` / `56.2%` | B2W2 spends **`>=60%`** of its loop poised on a crisp hero silhouette. |
| **Palette Colors (Opaque, Whole Anim)** | **Med `15` (Max `15`, `100.0% <= 16`)** *(DS 4bpp)* | Med `15` (`100% <= 16`) | **Med `27` (`0.0% <= 16`)** *(20–32)* | Med `28` (`0.0% <= 16`) | Strict `<=15`–`16` colors eliminates sub-tone shimmer & outline chatter. |
| **Foot Ground Anchor (`y_bot` range)** | **Med `0.0px`** (`58.7% == 0px`, `76.7% <= 1px`) | Med `0.0px` (`73.6% <= 1px`) | Med `0.0px` (`100% == 0px`) | Med `0.0px` (`98.9% == 0px`) | Only explicit athletic leaps (`Roxie 34px`, `Bianca 12px`) ever lift feet. |
| **Step Diff Median % (Active Steps)** | `30.6%` *(grounded icons: Colress `6.5%`, Grimsley `10.5%`, Drayden `11.9%`, Cynthia `16.3%`)* | `31.4%` | **`46.2%`** *(up to `81.2%` on legacy strips)* | `24.0%` | Grounded B2W2 moves in silky `6–25%` steps; buggy strips jump `51–92%` per frame! |
| **Choppiness Index (`StepDiff / Uniq`)** | **Med `1.8`** *(Colress `0.4`, Cynthia `0.5`, Alder `0.5`, Drayden `0.6`)* | `1.8` | **Up to `37.0`** *(legacy `17.6–37.0`)* | `6.0` | **Exact mathematical signature of choppiness:** `< 4.5` = fluid; `> 10` = jarring teleport! |
| **Eye-Blink Micro-Animation** | `34.0%` (`Colress` has 8 micro-blinks before moving!) | `33.3%` | `41.7%` | `35.2%` | Subtle `1–3%` localized blinks keep rest holds alive without body boil. |
| **Pixel Hygiene (`semi=0`, `orphans=0`)** | `100.0%` clean (`0.00` orphans/frame) | `100.0%` clean | `100.0%` clean (`exact2x=True`) | `100.0%` clean | Hygiene is already solved; motion craft is the real differentiator. |

> **Crucial Nuance Discovered Across All 150 Official Sprites:** Game Freak actually uses **two distinct animation disciplines**, and BOTH look buttery-smooth for exact mathematical reasons:
> 1. **Grounded Surgical / Isolated-Part Anchors (`~77%` of cast, `foot_y <= 1px`):** e.g. `Colress` (`33%` 100%-locked, `72%` lower-body lock, `6.5%` median step diff), `Scientist_M` (`98.9%` locked), `Liza` (`76%` never-change), `Cynthia` (`0px` foot drift, 25-frame hair deceleration), `Caitlin` (`0px` foot drift, `58%` lower lock), `N` (`0px` foot drift, `70%` lower lock).
> 2. **Full-Body Theatrical Choreography (`~23%`, `foot_y >= 2px`):** e.g. `Roxie` (`25` unique frames, `250ms` crouch → parabolic bass jump → `+2px` squash landing), `Elesa` (`17` unique frames, `900ms` crouch anticipation → explosive fur-coat throw → 8-frame settle), `Bianca` (`35` unique frames), `Skyla` (`26` unique frames). These NEVER feel jittery because they run **17–35 hand-drawn unique frames** with strict 15-color palette consistency, Disney timing curves, and `100%` rock-solid freeze on arrival!

### B. Game Freak's 7 Core Animation Archetypes (Mapped to Prismfall Rev 2.1 Roles)

| # | Archetype | Official `M/bw_refs/` Benchmarks | Motion Grammar | Best Prismfall Cast Fit |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **Stoic Micro-Flourish / Surgical Anchor** | `Colress`, `Scientist_M`, `Giovanni`, `Gentleman`, `Rich_Boy`, `Liza`, `Norman` | `60–99%` body pixel-locked, `0px` foot drift, micro eye-blinks + ONE sharp hand/visor/lapel beat + long `1–2s` lock. | Directorate scientists (`DR. SOLIS`), strategists (`ORIN VEY`, `AURELIUS`), Professors, stoic Wardens, Civilians. |
| **2** | **Signature Hero / Rival Turn or Lunge** | `N`, `Hugh`, `Cheren`, `Bianca`, `Blue`, `Benga` | Poised starting stance → 1 crisp turn, step-in point, or glasses-push (`10–19` unique frames) → confident battle hold. | Rivals (`REID`, `TESSA`, `MILA`, `ROMAN`), Protagonists (`PLAYER_A–F`). |
| **3** | **Champion / Boss Regal Authority** | `Cynthia`, `Alder`, `Ghetsis`, `Iris`, `Lance`, `Steven`, `Drayden` | Slow deliberate anticipation → 1 sweeping signature command (staff raise, cape fling, hair toss, arm unfold) → long cloth/hair settle. | Act Bosses, Champion (`HARLAN`), Sovereigns (`AURELIUS`), late-game Wardens. |
| **4** | **Fashion / Cape / Hair Secondary Motion** | `Elesa`, `Caitlin`, `Grimsley`, `Skyla`, `Wallace`, `Fantina` | Body locks early while cape hem, fur coat, scarf, or long hair lags 1–3 frames behind and decelerates smoothly (`30% → 15% → 6% → 0%`). | Caped/cloaked/long-haired Wardens (`SIGRUN`, `NYX`, `MARISOL`, `CORVIN`, `JUNO`). |
| **5** | **Prop / Tool / Poké Ball Flourish** | `Ace_Trainer_F`, `Ace_Trainer_M`, `Fisherman`, `Baker`, `Artist`, `Doctor` | Torso & legs stay grounded (`0–1px` foot drift) while a clear prop arc (Poké Ball toss/spin, brush, rod, tray) carries 80% of the visual energy. | Protagonists, Ace/Elite classes, Field Specialists, tool-wielding Wardens. |
| **6** | **Athletic / Musical / Combat Beat** | `Roxie`, `Marshal`, `Black_Belt`, `Battle_Girl`, `Chuck`, `Brawly`, `Crasher_Wake` | Explicit crouch/wind-up anticipation hold → fast burst leap/punch/strum → landing squash (`+1–2px`) → grounded rebound hold. | High-energy physical Wardens (`KAITO`, `ROOK`, `ANJA`), Fighter/Athletic classes. |
| **7** | **Arcane / Psychic / Floating-Aura Isolation** | `Caitlin`, `Psychic_F`, `Sabrina`, `Shauntal`, `Morty` | Lower body & feet frozen (`0px`), eyes open or palm lifts while floating hair/orbs/palette-matched aura pulses slowly. | Psychic/Ghost/Glassfall Wardens (`ILSA`, `YSOLDE`, `CELESTINE`), Rift-touched bosses. |

### C. Root-Cause Diagnosis: Why Legacy Prismfall Strips Looked Jittery / Buggy

Forensic inspection of legacy strips (`292b_bw_b2w2_vs_prismfall_forensics.png`) exposed **5 exact failure modes**:
1. **The 2–4 Frame "Ping-Pong Teleport" Anti-Pattern:** Several legacy strips shared the broken sequence `seq=[0,0,0, 1,1, 2,2,2,2, 3,3, 2, 1,1, 0,0]` (`2–4` unique frames). Playing a giant pose jump backward (`0 → 1 → 2 → 1 → 0`) looks robotic, choppy, and weightless (`Choppiness Index = 14.1–37.0` vs B2W2's `1.8`!).
2. **Whole-Body Per-Frame AI Redraw Drift ("Body Boil"):** Re-generating the face, torso, legs, boots, and silhouette outline from scratch per keyframe caused `89–92%` max step diffs and `47–61%` lower-body boil.
3. **Mid-Action Strobing & Flat Monotonous Timing:** Rapid `3 ↔ 4` back-and-forth strobing (`29.3%` diff) 4× in 500ms creates jitter; flat `100ms` spacing with zero anticipation hold or asymmetric follow-through removes physical weight.
4. **Bloated Unindexed Palettes (`20–32` colors):** Extra stray mid-tone shades cause pixel shimmer across consecutive frames even when shapes barely move.
5. **The Opposite Extreme — "Static Blink Statue":** Legacy `PLAYER_D` (`99.9%` pixel-locked, `0.5%` max diff) only blinked its eyes with zero arm, hair, or clothing gesture — lifeless next to `PLAYER_A` (`7` unique frames, `98.4%` lower lock, `9.7%` median step diff, `Choppiness = 1.4` — our cleanest Prismfall reference!).

### D. Mandatory Prismfall Production & Numeric QA Pipeline for B2W2-Caliber Animations

1. **Production Architecture (NanoBanana Coherent Sheets + Blind Mechanical Slicer ONLY):**
   - **Coherent Multi-Frame Generation:** Generate coherent **`3×3` overlapping sheet pairs** (`24` frames = `3840×160` ON 1s @ `15.0 fps`) or **`4×4` flipbooks** (`16` frames = `2560×160`) visually inside NanoBanana (`generate_image`) so cross-frame self-attention naturally keeps face, body proportions, and palette locked while animating authentic weight shift, arms, hair, and cloth.
   - **Blind Mechanical Slicing ONLY:** Unpack exclusively with the frozen read-only (`chmod 444`) character-blind slicer (`slice_nanobanana_sheet.py` / `extract_flipbook_4x4.py`). **NEVER** write Python pixel-painting code to draw or patch faces, eyes, mouths, scars, Poké Balls, or limbs, and **NEVER** set synthetic pixel-count assertions that reward code cheats!
   - **Natural Battle Strip Rhythm (`24f` @ `15.0 fps` or `16f` @ `10.0 fps`):**
     - Opening poise hold (`2` frames) → anticipation & primary signature gesture ON 1s (ZERO mid-action `×2` 6fps stutter!) → asymmetric cloth/hair/prop follow-through & settle → crisp final battle stance hold (`3–6` frames, with any blink/glint drawn natively by NanoBanana).

2. **Hard Automated Pass/Fail QA Gates (Run Before Any Strip Enters Review Studio or `graphics/Trainers/`):**

| QA Gate | Hard Pass Threshold | Fails Immediately If... |
| :--- | :--- | :--- |
| **Pixel Hygiene** | `exact2x == True`, `semi_alpha == 0`, `orphans_mean == 0.0` | Any fractional pixel, anti-aliased fringe, or stray dot. |
| **Palette Discipline** | **`<= 16` opaque colors** *(hard ceiling `<= 20` for multi-prop heroes; `0` new stray colors on `F1–F15`)* | Bloated `26–32` color shimmer ramps. |
| **Foot Ground Anchor** | **`foot_y_range_px == 0`** (`<= 1px` for subtle weight-shift; `>1px` ONLY for Archetype 6 leaps/steps) | Unintentional vertical foot bobbing or floating boots. |
| **Unique Frame Floor** | **`n_unique_frames >= 7`** *(target `8–14` unique frames across 16 cells)* | `2–4` frame choppy slideshows. |
| **Choppiness Index** | **`step_diff_median / n_unique_frames <= 4.5`** AND **`step_diff_max <= 45%`** *(grounded)* | `> 10` choppiness or `> 70%` single-frame full-body teleports. |
| **Zero Body Boil (Grounded)** | **`lower_lock80_pct >= 65%`**, **`outline_lock80_pct >= 55%`**, **`head_cy_range_px <= 1.2px`**, **`lower_boil_pct <= 5%`** | Whole-body AI redraw boil or `A↔B↔A↔B` mid-strip strobing. |
| **Minimum Life (Anti-Statue)** | **`peak_vs_rest_pct >= 8%`** | Blink-only static statues (`PLAYER_D` `0.5%`). |
| **Visual Heatmap Sign-Off** | Render **Pixel-Lock / Churn Heatmap** (`292b` format) & inspect inside subagent | Red/crimson boil visible on static legs, face, or core torso! |

---

## 10. Mandatory Anti-Regression Art QA Protocol (Zero Repeat Mistakes — 2026-12-08)

Passing technical metrics (`exact2x=True`, `semi=0`, `0.00%` L/R mirror diff) is **NOT** a visual pass. Every single art asset or redo MUST pass these hard anatomy & side-by-side comparison gates **before** touching `graphics/`, studios, or `origin/main`:

### A. 5-Frame Back Throw Handedness & Continuity Gate (NEVER Repeat Hand-Swapping!)
- **Trace the EXACT throwing hand (`Left` vs `Right`) and Poké Ball position across all 5 frames (`F1 → F2 → F3 → F4 → F5`) before extracting:**
  - **NEVER** allow the Poké Ball to swap hands mid-throw.
  - **NEVER** allow dead-square flat backs that ping-pong arm poses.
  - Maintain a **continuous 3/4 back-profile trajectory** with ONE consistent throwing arm from grab → wind-up → cock → overhead release → follow-through.
  - **Mandatory check:** Render all 5 frames numbered `F1..F5` directly above `PLAYER_A_back` + official B/W back ref, explicitly annotate which arm holds the ball on each frame, and reject immediately if any frame breaks handedness or torso continuity.

### B. Overworld Walk & Run Full-Roster Side-by-Side Gate (NEVER Check in Isolation!)
- **NEVER inspect a protagonist walk/run sprite alone or against only 1 frame.**
- Before accepting ANY protagonist overworld edit, inspect inside a subagent (compact JPEG sheet) the **full 8-row side-by-side comparison sheets**:
  1. **Walk L/R (3×):** `Official May`, `Official Leaf`, `Official Red`, `PLAYER_A`–`PLAYER_F` (all 4 Left + all 4 Right frames).
  2. **Run L/R (3×):** `boy_run`, `girl_run`, `PLAYER_A_run`–`PLAYER_F_run` (all 4 Left + all 4 Right frames).
- **Hard instant-fail triggers for Overworld Left/Right Walk & Run:**
  1. **Missing forward head-tilt on Run.**
  2. **Skin-colored / kneeling leg blobs on Run.**
  3. **Back-spine fin / wing / collar protrusion.**
  4. **Oversized detached hair/ponytail tumour** outside the compact `16×24` head envelope.
  5. **Mushy silhouette** where arms/sleeves blend into torso with no outline separation.

### C. Mandatory "Name the Flaws First" Self-Critique Rule
- When inspecting a proof JPEG inside a subagent, **explicitly check for and list any silhouette, anatomy, handedness, head-tilt, leg-stride, or proportion flaw first** before claiming a pass.

### D. Never Abandon Proven Winning Pipelines When Fixing Existing Characters (2026-12-08)
- **5-frame back throws:** ALWAYS anchor directly on `M/official_bw_back_kit/pose_plates_4x_cyan/official_<template>_5f_cyan.png` (`Hugh, Hilbert, Hilda, Nate, Rosa, Cheren, Bianca`).
- **Protagonist overworlds (`Walk`/`Run`/`Bike`/`Surf`/`Fish`):** ALWAYS transfer directly from our approved Game Freak pixel structure (e.g. `PLAYER_E` for light/bright hair) and graft minimal hair/headband accents cleanly inside `16×24`. NEVER hand-type whole ASCII heads from scratch.

---

## 11. Sister-Game & JUNO Overworld Standard + Universal HGSS Followers (`LOCKED`, Updated 2026-12-27)
- **STRICT JURISDICTION & 1-BY-1 SOLO CRAFT LAW (`LOCKED`, Reuben 2026-12-27):**
  - The Overworld & Portrait art lane owns **ONLY** `graphics/Characters/` and `graphics/Portraits/` — **NEVER edit `graphics/Trainers/` (2D Battle Fronts)** and **NEVER display 2D Battle Fronts** in OW/Portrait review studios.
  - **ZERO Factories / ZERO Batch Fixing:** Permanently ban multi-character pack scripts (`build_pack_*.py`, `craft_tweak*.py`), shared multi-character walk/outline/pose helpers, and batch artist subagents. Treat every single character independently as its own child — 1 character at a time.
- **GENUINE `JUNO` / DESOLATION / HGSS PIXEL-ART CRAFT (`LOCKED` — ZERO ASCII DOLL FACTORIES):**
  - **PERMANENT BAN on Shared Parametric ASCII Chassis Factories & Python Pixel Painting** (`pf_ow_engine_v2.py`, `pf_cls_lib.py`, shared `ch_jacket` / egg-head templates, `seal_strict()` black cages, and ANY Python pixel drawing). Every character overworld MUST be crafted from its canonical Battle Front / Portrait silhouette using **NanoBanana (`generate_image`) anchored on `JUNO / GARRET / NOVA / SHIV` style plate + canonical character art → pure mechanical `1×` native grid extraction ONLY** so hair volume, hats, cloaks, dresses, armor, builds, and expressions match real hand-painted Desolation/HGSS pixel art.
  - **Authentic `JUNO` / Desolation Anatomy & Proportions:** `128×192` (`32×48` cells, `16×24` native `exact2x=True`; or wider RPG Maker XP `exact2x` cells like `40×48`/`48×48` for genuinely massive non-human builds like `GILDER_AUTOMATON` when `16px` clips their silhouette), `14–16px` dynamic width utilizing full canvas (hair/hats/capes break the silhouette!), compact expressive **`1×2` dark/tinted HGSS/Desolation eyes** (NEVER uniform `2×2` Funko-Pop bug-eyes!), clean **`15–26` directional-lit color clusters** (top-left lighting, selective colored dark outlines, `0%` pure `#000000`), `foot_y == 45`, `semi == 0`, `orphans == 0`, natural stride + cloth/hair sway.
  - **Hard Anti-Clone & Benchmark-Adjacent QA Gate:** Reject any unrelated character pair with `D0` silhouette IoU **`> 0.85`** (Desolation `GARRET/NOVA/SHIV` max is `0.814`; `<= 0.88` for M/F same-uniform grunts). Every QA sheet MUST include **Row 1 = `JUNO / GARRET / NOVA / SHIV`** at identical zoom + a **Solid-Black Silhouette Row** beside Battle Fronts, graded by an independent adversarial Art Director (`default verdict = FAIL`).
  - **Compliant Collab & Beloved Sprites Untouched:** NEVER overwrite Reborn/Desolation collab sprites (`GARRET`, `NOVA`, `AMARIA`, `SHIV`, `LIN`, `SHELLY`, `TITANIA`) or revert Reuben's beloved `JUNO`.
- **Zero 3-Hand / Extra-Limb Rule:** When repainting a Pokémon's arms for any custom pose sheet, surgically erase ALL original resting arms cleanly down to the torso outline BEFORE drawing new arms, verifying strictly 2 arms at `4×` zoom.
- **Universal Native HGSS Pokémon Follower Sprites Across ALL Advanced Animations (`LOCKED`):**
  - NEVER bolt painted arms onto static battle sprites (`pf_pose_*` deprecated) AND NEVER use static `Graphics/Pokemon/Front/*.png` cutouts when a native 4-directional `4×4` **HGSS Follower Sprite** (`Graphics/Characters/Followers/<SPECIES>.png`) exists (`Followers/AEGISLASH`, `Followers/TREVENANT`, `Followers/KYOGRE`, `Followers/RESHIRAM`, `Followers/ARCEUS`, etc.).
- **Channel 1 Art Studio (`channel1-characters.html` v7.6+):** Always embed live 4-dir Overworld sprites (`ow_strip`) alongside VS Cut-In, 2D Battle Anim, and Portrait.

### Animated Boss & Milestone Stage Tableaus (`@haopanyo` North Star, `LOCKED`, 2026-12-16)
- **Visual Reference:** `@haopanyo` (波比👾pixelart) looping Legendary Pokémon RPG boss tableaus (`https://x.com/haopanyo/status/2133178590082789654`).
- **Composition & Lighting Rules:**
  - **Low-angle 3/4 over-the-shoulder RPG framing:** Protagonist + partner silhouette on foreground ledge/cliff/stair gazing up at a towering Legendary or Plate landmark.
  - **Committed Elemental Color Script:** Strong value contrast, deep cavern/night shadows, luminous rim lighting, diagonal volumetric god-rays.
  - **Strict `exact2x` Pixel Hygiene:** `256×192` native doubled `2×` to **`512×384` (`exact2x=True`, `semi=0`)**, `48–64` quantized colors, crisp `1px` dark outlines, zero text/UI boxes.
- **Native `mkxp-z` 3-Layer Animation Spec:**
  1. **Base Key Plate:** `Graphics/Pictures/pf_stage_<id>.png` (`512×384` RGBA).
  2. **Seamless 8-Frame Loop Strip:** `Graphics/Pictures/pf_stage_<id>_anim.png` (`4096×384` RGBA = `8 × 512×384`, ~`7.5 FPS`): **0% background boil**, `1–2px` native centerpiece idle + pulsing runes, periodic-wrap environmental loops (frame 7 → 0 seamless).
  3. **Optional 60 FPS Ruby Overlay** in `022_RebootAnimations_And_StoryCG.rb` + **24/7 Preview GIF** (`art/previews/stage_<id>_loop.gif`, `loop=0`).
