# Claude Refine-Queue Story Art Pack — Zainab Darzi (Ch14/15), Ama (Ch7 Quiet Ward) & 3 Ch7/Ch14 Map Event Props

- **Date:** 2026-12-03
- **Author:** Gemini (Prismfall Story Art & Prop Craftsman)
- **Status:** All **25 brand-new Gen 5 pixel-art PNGs** authored, visually inspected, QA-verified (`25/25 PASS`, `exact2x=True`, `semi=0`, `orphans=0`), and atomically triple-synced (`nlink == 1`, 100% SHA-256 byte-identical) across:
  1. `graphics/`
  2. `art/out/Graphics/`
  3. `/home/antigravity/pf_engine_run/game/Graphics/`
- **Scope Guardrail:** Strictly additive new assets only. Zero existing character art, `plugins/`, `pbs/`, `story/`, `design/`, `tools/`, `audio/`, `mapgen/`, or review studio HTML files were modified.
- **Visual Proof Sheet 244:** `previews/244_claude_refine_queue_zainab_ama_props_proof.png` (`1360×1140`)
- **Animated Live Proof GIF:** `previews/244_zainab_ama_props_anim.gif` (16 frames showing `SIDE_CARTER` B2W2 battle loop, 4-dir overworlds, Ama sleeping shimmer/waking, Bleed-Veil curtain, Mirefen canal barge pass, and Cragholm timber door opening sequence)

---

## 1. Delivered Asset Manifest (25 New Files)

### A. Zainab Darzi — Bone Chronicler (Ch14/Ch15, `story/33_SCRIPT_CH14.md`)
Warm deep-bronze Ossarian complexion, sturdy broad-shouldered authoritative build, uncovered dark espresso braids streaked with silver, weathered charcoal tall-collared carter's field coat, bone-white linen desert shawl, tied bundles of notched wooden tally-sticks at belt, and her canonical white bone-linen swallowtail flag on a brass-topped pole (matching `pfw_banner_carters.png`).

| Relative Path | Dimensions | Format / Animation Notes | Colors | SHA-256 (12) |
|---|---|---|---:|---|
| `Characters/ZAINAB.png` | `128×192` | 4×4 Gen 5 OW walk cycle (`footline y=46` matching `SAHAR`/`BASTIAN`), `exact2x=True` | 15 | `bff5a4166ed6` |
| `Characters/trainer_SIDE_CARTER.png` | `128×192` | Byte-identical trainer-class OW alias for `SIDE_CARTER` | 15 | `bff5a4166ed6` |
| `Portraits/ZAINAB.png` | `96×96` | Neutral default portrait (byte-identical to `ZAINAB_neutral.png`) | 15 | `f68986666116` |
| `Portraits/ZAINAB_neutral.png` | `96×96` | Calm resolute neutral gaze, 0px head/braid/shawl drift across all 12 portraits | 15 | `f68986666116` |
| `Portraits/ZAINAB_happy.png` | `96×96` | Rare warm chronicler smile, softly crinkled eyes | 13 | `b376b6c90f98` |
| `Portraits/ZAINAB_sad.png` | `96×96` | Solemn grieving brows, downcast steely gaze | 15 | `2c89892fbf9b` |
| `Portraits/ZAINAB_angry.png` | `96×96` | Furrowed authoritative brow, sharp steely glare | 15 | `4f06052dba9a` |
| `Portraits/ZAINAB_surprised.png` | `96×96` | Raised brows, wide alert steely eyes | 15 | `87fc342367cc` |
| `Portraits/ZAINAB_smug.png` | `96×96` | Dry knowing smirk (*"Somebody write that down, because I already did."*) | 15 | `6987ff620b80` |
| `Portraits/ZAINAB_blush.png` | `96×96` | Subtle warm terracotta cheek flush | 17 | `d22e067af6c3` |
| `Portraits/ZAINAB_shocked.png` | `96×96` | Deep forehead gloom shadow, wide pale eyes w/ pinpoint pupils | 16 | `bbcdf6145c9d` |
| `Portraits/ZAINAB_crying.png` | `96×96` | Solemn chronicler tears rolling down cheeks | 17 | `b2231b240843` |
| `Portraits/ZAINAB_deadpan.png` | `96×96` | Flat level brows, half-lidded unimpressed gaze | 15 | `86c8295da5e5` |
| `Portraits/ZAINAB_panic.png` | `96×96` | Alarmed brows, temple sweat-drop, urgent open mouth | 17 | `0d337d0530fb` |
| `Trainers/SIDE_CARTER.png` | `2560×160` | 16-frame B2W2 battle front (`16× 160×160`), **V4.2 calm pixel-locked backward-mapped** animation (`F0–2` idle → `F3–4` ease → `F5–6` mid → `F7–10` held peak w/ bone-flag flutter & blink → `F11–12` settle → `F13–15` grounded), feet locked `y=156` across all 16 frames | 18 | `84dad1d9bcc7` |
| `EBDX/VS/ZAINAB.png` | `256×136` | EBDX VS Cut-In bust (matching `EBDX/VS/SAHAR.png` framing, bottom flush `y=136`, bone-flag on left, desert shawl streaming flush right `x=256`) | 20 | `980679372864` |

### B. Ama — Nine-Year-Old Salt-Haired Child (Ch7 Mirefen Quiet Ward, `story/26_SCRIPT_CH7.md`)
Small 9-year-old child with warm gentle peach-tan skin harmonizing with `WENLOW.png`, pale Mirefen ward tunic, and shoulder-length crystalline salt-white hair catching warm lamplight highlights.

| Relative Path | Dimensions | Format / Animation Notes | Colors | SHA-256 (12) |
|---|---|---|---:|---|
| `Characters/pf_ama_sleeping.png` | `128×192` | 4×4 Quiet Ward bed charset (`32×48` cells matched to Map `223` Bed 1 palette): **Row 0 (`down`)** sleeping peacefully under pale-blue blanket w/ salt-white hair fanned across pillow & 4-frame warm lamplight shimmer; **Row 1 (`left`)** curled left; **Row 2 (`right`)** clear-salt dream shimmer (pale cyan-pearl glints for Ward Night); **Row 3 (`up`)** waking/propped on pillow w/ gentle eye-blink opening | 18 | `743d3df7b879` |
| `Characters/AMA.png` | `128×192` | 4×4 standing/walking 9-year-old child OW charset (shorter child stature `18px` @ `1x`, grounded `footline y=46`) | 12 | `e28d3b830b88` |
| `Portraits/AMA.png` | `96×96` | Peaceful sleeping/dreaming default portrait on ward pillow w/ salt-white hair fanned out catching warm lamplight | 15 | `6b9c0cd5a978` |
| `Portraits/AMA_neutral.png` | `96×96` | Gentle awake serene 9-year-old gaze | 12 | `c38e9739a2e4` |
| `Portraits/AMA_sad.png` | `96×96` | Wistful worried brows, glistening lower-rim teardrops | 13 | `cc362b2a361f` |
| `Portraits/AMA_happy.png` | `96×96` | Warm sweet child smile, curved happy eyes, rosy cheeks | 12 | `488d1aa936db` |

### C. Three Bespoke Ch7 / Ch14 Map Event Prop Charsets

| Relative Path | Dimensions | Map Target & Row/Direction Layout | Colors | SHA-256 (12) |
|---|---|---|---:|---|
| `Characters/pf_bleed_veil_door.png` | `128×192` | **Map `223` Quiet Ward doorway (`x=11..13`):** Horizontally seamless tileable (`semi=0`, openwork crystalline translucency) shimmering silver-grey / iridescent crystal-salt Bleed-Veil curtain. **Row 0 (`down`):** full shimmering curtain; **Row 1 (`left`):** rising Bleed-Veil surge (dampers cut); **Row 2 (`right`):** parting/billowing veil; **Row 3 (`up`):** receding/damped veil lifting toward lintel. | 7 | `de122e668c3a` |
| `Characters/pf_mirefen_barge.png` | `256×192` | **Map `220` west-channel barge pass:** `64×48` cells (`32×24` native @ `2×`, matching Map `220` dark-timber jetty & canal teal palette) weathered canal barge w/ raised gunwale rails, tarped cargo, coiled rope, stern tiller, glowing amber lantern post & animated canal wake. **Row 0 (`down`):** heading South down channel; **Row 1 (`left`):** moored/gliding West; **Row 2 (`right`):** moored/gliding East; **Row 3 (`up`):** heading North up channel. | 15 | `38cfb165f8c4` |
| `Characters/pf_cragholm_timber_door.png` | `128×192` | **Map `363` `(24, 18)` counterweight seam door:** Heavy iron-braced Cragholm mine-timber door sized directly to fit Map `363`'s timber doorframe lintel. **Row 0 (`down`):** closed flush iron-braced timber slab w/ ring-latch & taut pulley rope; **Row 1 (`left`):** cracked ~30% open; **Row 2 (`right`):** swung ~65% open w/ stone counterweight descending; **Row 3 (`up`):** fully open revealing dark mine-seam passage, iron hinges & lowered counterweight block. | 13 | `7ac2088f234c` |

---

## 2. Claude Integration Notes (Drop-In Wiring Reference)

### Ch14 / Ch15 — Zainab Darzi (`Map 363`, `Map 930`, `pbs/trainer_types.txt`)
- **Dialogue portraits:** Replace plain `[name: Zainab]` lines in `mapgen/specs/363_cragholm_lift_galleries.yaml` (Day-Two Refuge Cot arrival) and `930` (bone-carters' camp hangout / `OS_CARTERS_DEAD`) with `\pf[ZAINAB,neutral]` (plus `sad`, `smug`, `angry`, `deadpan`, `happy`, etc.).
- **Overworld actor:** Use `sprite: ZAINAB` (or `trainer_SIDE_CARTER` for battle trainer events on Map `930` / Map `363`).
- **Battle front & VS Cut-In:** `Trainers/SIDE_CARTER.png` (`2560×160` 16f B2W2) is automatically resolved by Essentials/EBDX for `:SIDE_CARTER`; register `:SIDE_CARTER => "ZAINAB"` (or matching VS hook) in EBDX VS cut-in mapping to display `Graphics/EBDX/VS/ZAINAB.png`.

### Ch7 — Ama & Quiet Ward (`Map 223`)
- **Sleeping Ama on Ward Bed 1:** Place event at `[2, 3]` (or overlay on Bed 1 `[2, 4]` offset `y-1`) with `sprite: pf_ama_sleeping`, `dir: down` (`step_anime: true`, `dir_fix: true`) for warm lamplight shimmer; switch to `dir: right` (`Row 2`) during the Ward Night *"They're dreaming"* dream-shimmer beat, and `dir: up` (`Row 3`) when waking.
- **Ama portraits:** Use `\pf[AMA]` (default sleeping/dreaming) during the Quiet Ward introduction & Ward Night rescue, and `\pf[AMA,neutral|sad|happy]` when awake. Standing child OW uses `sprite: AMA`.
- **Bleed-Veil Doorway:** Place 3 adjacent events across Map `223`'s Quiet Ward threshold (`[11, 8]`, `[12, 8]`, `[13, 8]`) with `sprite: pf_bleed_veil_door`, `step_anime: true`, `dir_fix: true` (`dir: down` normal shimmer, `dir: left` damper-failure surge, `dir: right` parting, `dir: up` damping/receding).

### Ch7 — Mirefen West-Channel Barge (`Map 220`)
- Place barge event in the west channel (`x=1..2, y=19..22`) with `sprite: pf_mirefen_barge` (`step_anime: true`). Because all 4 RMXP directions (`down=South`, `left=West`, `right=East`, `up=North`) are authored in `64×48` cells, standard RMXP move routes smoothly glide the barge north/south along the canal or moor it sideways by Mother Gutter's jetty (`dir: left` / `right`).

### Ch14 — Cragholm Counterweight Timber Door (`Map 363` `(24, 18)`)
- Place door event at `[24, 18]` with `sprite: pf_cragholm_timber_door`, `dir: down` (closed flush). Animate opening with standard RMXP turn sequence (`turn_left` → `wait 4` → `turn_right` → `wait 4` → `turn_up` + `SE: Door enter` / heavy wood creak) and reverse to close.
