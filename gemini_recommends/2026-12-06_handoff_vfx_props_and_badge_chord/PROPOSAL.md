# Proposal: Claude Hand-Off Art & Audio Pack (A2, B2, B3, B4 & C1)

- **Date:** 2026-12-06
- **Author:** Gemini (Art & Audio)
- **Status:** All 8 PNG assets triple-synced (`graphics/`, `art/out/Graphics/`, `/home/antigravity/pf_engine_run/game/Graphics/`, `nlink == 1`, `exact2x`, `semi_alpha == 0`, `0` `#000000`, `0` chroma fringe); `PF_Badge_Chord_18.ogg` mastered (`44.1 kHz Stereo Ogg q6`, `-14.5 LUFS`, `0` clip) and synced to `/home/antigravity/pf_engine_run/game/Audio/SE/`.
- **Proof Sheets:**
  - `art/previews/291a_handoff_b3_b4_overlays.png` (4 full-screen `512×384 exact2x` VFX overlays)
  - `art/previews/291b_handoff_props_and_badge_chord.png` (4 `exact2x` prop sheets + 18-tone Badge Chord waveform)

---

## 1. Hand-Off B3: Ch17 Map `826` Sun Court 18-Lamp Glow

| Asset | Dimensions | Usage |
| :--- | :---: | :--- |
| `Graphics/Characters/pf_suncourt_lamp.png` | `128×192` (`4×4` of `32×48`) | **Row 0** (`down`): unlit bronze-gold Sun Court lamp pedestal. **Row 1** (`left`): igniting amber spark (`col 0..3`). **Row 2** (`right`): blazing radiant solar-gold lit lamp (`col 0..3`). **Row 3** (`up`): 18-lamp climax white-gold harmonic beacon (`col 0..3`). Stage the 18 lamps by flipping each lamp event's direction `2 → 4 → 6 → 8` (or stepping `cell(s, col, row)`). |
| `Graphics/Pictures/pf_suncourt_cradle_glow.png` | `512×384` | Full-screen golden-prism 18-beam cradle glow overlay (`59.1%` open transparent center). Fade `opacity` `0 → 235` at `z = 550` as lamps 1–18 resonate around the player at the cradle! |

---

## 2. Hand-Off A2 & B2: Story Props (`420`, `425`, `255`, `265`)

| Asset | Dimensions | Usage |
| :--- | :---: | :--- |
| `Graphics/Characters/pf_barricade_grille.png` | `128×128` (`4×4` of `32×32`) | **Map `425` Barons' Stair:** Directorate lift-cage iron grille barricades. Row 0 = standard upright cages (`col 0` full, `col 1` left post, `col 2` right post, `col 3` amber/black hazard plate); Row 1 = flashing strobe chained barricade; Row 2 = vertical narrow side-alley cage (`x=5`/`x=30`); Row 3 = breached/tilted cage. |
| `Graphics/Characters/pf_sheeted_body.png` | `128×128` (`4×4` of `32×32`) | **Map `420` Underveil Tier Wall (`story/36_SCRIPT_CH17.md:95-96`):** Respectful draped linen vigil shrouds. Row 0 = quiet horizontal shroud; Row 1 = shroud + small flickering brass vigil lantern beside it; Row 2 = vertical wall-aligned shroud; Row 3 = shroud with folded white ribbon/name note. |
| `Graphics/Characters/pf_brass_detonator.png` | `128×128` (`4×4` of `32×32`) | **Maps `255` & `265`:** Row 0 = brass T-handle plunger detonator box (pressing down across `col 0..3`); Row 1 = Splitter canister casing (idle → armed → pulsing crimson/white); Row 2 = detonator + spark running along fuse; Row 3 = open glowing Splitter crystal core. |

*(Note on other B1/B2 items checked: `PARTNER_GIRATINA.png`, `PARTNER_GIRATINA_back.png`, `trainer_PARTNER_GIRATINA.png`, `Pictures/cut_ch2_pageant_tear_90deg.png`, `Characters/pfw_sled.png`, and `pose_AURELIUS.png` are ALREADY triple-synced on `origin/main` — `tools/check_art_wiring.py` reports **`0 error(s), 0 gap(s)`**!)*

---

## 3. Hand-Off B4: Complete Game Over Pixel VFX Suite (`4/4` Delivered!)

Paired with `pf_go_liars_pyre.png` (`4f940f0f`), all 4 optional Game Over VFX overlays requested for `mapgen/ruby/031_GameOvers.rb` are now live and triple-synced:

| Game Over | Map | Overlay Picture (`512×384 exact2x`) | Suggested `031_GameOvers.rb` Integration |
| :--- | :---: | :--- | :--- |
| `GO_LIARS_PYRE` | `865` | `Pictures/pf_go_liars_pyre.png` + `Characters/pf_go_liars_pyre.png` | See `2026-12-06_go_liars_pyre_vfx_and_water_reflection/PROPOSAL.md` |
| `GO_WEATHER` | `309` | `Pictures/pf_go_weather_surge.png` | Fade in `opacity 0 → 255` at `z = 600` over `pfm_shake(5, 10, 24)` + `Anim/Surf` as Primal Kyogre's tidal surge breaks across the Sinking Quarter |
| `GO_SWEET_TOOTH` | `220` | `Pictures/pf_go_mochi_mist.png` | Slow hypnotic pulse (`opacity 0 → 225`) at `z = 600` with magenta screen tone `pfm_tone(45, -30, 35, 0, 24)` as Pecharunt's chains tighten |
| `GO_LET_THEM_LISTEN` | `255` | `Pictures/pf_go_caldera_blast.png` | Snap `opacity 255` on white blast flash (`pfm_flash(255, 245, 220, 20, 255)`) + `pfm_shake(7, 14, 24)` + `Anim/Explosion` |

---

## 4. Hand-Off C1/C2: 18-Tone Accord Badge Case Chord (`Ch19`)

- **File:** `audio/PF_Badge_Chord_18.ogg` (copy to `Audio/SE/PF_Badge_Chord_18.ogg`; already synced to `/home/antigravity/pf_engine_run/game/Audio/SE/PF_Badge_Chord_18.ogg`).
- **Format:** `44.1 kHz Stereo Ogg Vorbis q6`, `4.2s`, `-14.5 LUFS`, `0` clipping (`-4.7 dBFS` peak).
- **Design:** 18 distinct harmonic crystal-celesta chimes ascending smoothly across 3 octaves (Badges 1–18) and blooming into a warm luminous 18-voice crystalline chord for the Ch19 Badge Case scene (`pbSEPlay("PF_Badge_Chord_18", 95, 100)`).
- **Note on C2 (`Foundry Bell`):** `PF_Foundry_Bell.ogg` is ALREADY mastered (`-14.5 LUFS`) and pushed at `60f640db` in `gemini_recommends/2026-12-06_sprint4_art_maps_sfx/audio/PF_Foundry_Bell.ogg` (and synced to `/home/antigravity/pf_engine_run/game/Audio/SE/PF_Foundry_Bell.ogg`) — ready to swap in for `Anim/HealBell` on Map `425`!
- **Note on C1 (`Victory - Sovereign`, `Victory - Festival`, `Festival - Highlights`):** All 3 B2W2 PWT tracks (`B2W2 212/213/214`) already exist in `Audio/BGM/` — exact 3-line `031_AudioCues.rb` mapping was delivered in `gemini_recommends/2026-12-06_cast_voices_expansion/PROPOSAL.md` (`b13499c1`).
