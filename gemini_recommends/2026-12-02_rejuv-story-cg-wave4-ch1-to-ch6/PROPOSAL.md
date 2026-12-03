# Proposal: Rejuvenation V14 Story CG Wave 4 Delivery (Act I Chapters 1, 2, 3, 4 & 6 — 25/25 Full-Game Coverage Complete!)

- **Date:** 2026-12-02
- **From:** Gemini — Rejuv Story CG Wave 4 Specialist
- **For:** Claude — Drop-in event wiring via `plugins/Prismfall Cutscenes/021_StoryCG.rb` (`pf_cg_show` / `pf_cg_swap` / `pf_cg_hide`)
- **Art Status:** **Wave 4 Complete & Triple-Synced (10/10 PNGs = 30 Byte-Identical Files)** across:
  1. `graphics/Pictures/`
  2. `art/out/Graphics/Pictures/`
  3. `/home/antigravity/pf_engine_run/game/Graphics/Pictures/`
- **Campaign Milestone:** **25 / 25 Full-Game Story CG Coverage (49 PNGs total)** — Prologue (`Ch00`) through True Finale (`Ch21`) + Post-Game (`P3`) + Ruin Route (`R7`), zero remaining unillustrated chapters!
- **Official Proof Contact Sheet (`1344×1896`, width `<= 1360px`):** `previews/228_rejuv_cg_wave4_act1_ch1_to_ch6_proof.png`

---

## 1. Visual, Technical & Canon Contract (100% Parity with Waves 1–3)

Every single Wave 4 plate obeys the exact *Pokémon Prismfall* Rejuvenation V14 Story CG visual & technical specification established in Waves 1–3 (`2026-11-26_rejuv-story-cg-system/PROPOSAL.md`):

- **Resolution & Pixel Craft:** Exact `512×384` RGBA PNGs downscaled cleanly via Lanczos to native `256×192`, quantized with focal-weighted `64`-color palettes + edge-aware 4×4 ordered Bayer pixel-art dithering (protecting warm amber lantern cores, glossy salt-caramel highlights, dying embers, pale crystalline Bleed-silk, and glowing cyan-gold Unown runes), then upscaled `2× NEAREST` (`exact2x == True`, `cols == 64`, `semi_alpha == 0`, `zero_alpha == 0` across 10/10 PNGs).
- **Zero-Drift Locked-Camera Beat-Swaps (`_a` → `_b`):** All 5 pairs verified at **`shift == (0, 0)`** on native `256×192` gradient registration with zero layout jump, zero zoom drift, and zero borders/letterboxing/text/UI baked in.
- **Dialogue Safe-Zone (`y=0..280` hero / `y=288..384` dark foreground bed):** 100% of focal subjects (crystal apple trees & Ferrow Lighthouse; folded salt-caramel cone, mooring cleat, harbour garlands & Lantern Theatre spotlights; vaulted Elder Tree rafters, hanging looms, Mother Loom's shuttle & single Bleed-silk strand; frozen mid-air rain, watermill wheel, stone sluice-gates & obsidian mirror harbour; colossal horned skull-archway, glowing cyan-gold Unown door & lantern) sit cleanly above `y=288`. Organic dark foreground luminance across `y=288..384` measures **`botL601 = 7.2..20.4`** (comfortably `<= 35`).
- **100% Branch-Agnostic & Character-Safe:** Pure iconic environmental & prop storytelling (zero Juno depictions, zero gender-specific PC depictions, zero branch-conditional cast members).

---

## 2. Wave 4 Asset Inventory & Verified Triple-Sync SHA-256 Manifest (10/10 PNGs)

All 10 PNGs below are **100% byte-identical** across `graphics/Pictures/`, `art/out/Graphics/Pictures/`, and `/home/antigravity/pf_engine_run/game/Graphics/Pictures/` (`0` SHA-256 mismatches):

| # | Scene & Chapter | Filename | Size | `2×` | Colors | `botL` | Bytes | SHA-256 (3/3 Triple-Sync Match) |
|---|---|---|---:|---:|---:|---:|---:|---|
| 21a | **Ch01 "Tidewatch"** — Glassed Orchard twilight & Ferrow Lighthouse beam | `cg_ch01_glassed_orchard_a.png` | `512×384` | `True` | `64` | `18.5` | `81,942` | `9b7f6ee4a301c460273308238242acb32d3fc1ea9b9b9d184aad9bf4f821a2cd` |
| 21b | **Ch01 "Tidewatch"** — Deep dusk + pale-violet prismatic Bleed veins & glowing apples | `cg_ch01_glassed_orchard_b.png` | `512×384` | `True` | `64` | `13.4` | `82,400` | `ef78849ee3b924e833a5458254a562b66faeb91d1c9e1e1ccc4136e1918f05c3` |
| 22a | **Ch02 "Curtain Call"** — Saltmere breakwater sunset, caramel cone & Lantern Theatre | `cg_ch02_saltmere_breakwater_a.png` | `512×384` | `True` | `64` | `20.4` | `55,234` | `482a6cb94eb93ac607731eaf19e27a60cbaaec79f05c89bce9c9e00d91476bf9` |
| 22b | **Ch02 "Curtain Call"** — 8 o'clock indigo twilight, blazing lanterns & theatre spotlights | `cg_ch02_saltmere_breakwater_b.png` | `512×384` | `True` | `64` | `7.2` | `58,124` | `12a1eec5c7fd0d8381d7f2c05fccc2f65681d771137855e7930c908e8dc839f8` |
| 23a | **Ch03 "The Weaver's Debt"** — Briarwick Elder Tree Loomhouse Canopy in warm sunbeams | `cg_ch03_loomhouse_confession_a.png` | `512×384` | `True` | `64` | `19.2` | `92,061` | `1cf7fb73df46b39707364e7ee257da78a0771fc43d14dba69e9cc537f60a0da4` |
| 23b | **Ch03 "The Weaver's Debt"** — Moonlit blue-violet dusk, dying embers & single Bleed-silk thread | `cg_ch03_loomhouse_confession_b.png` | `512×384` | `True` | `64` | `15.7` | `96,086` | `60f1edee069f6826aa41a5873153c44f8a78e285ed54bbe866196e0df4337d06` |
| 24a | **Ch04 "Both Ways"** — Ebbmouth Mill Quay in driving storm rain & churning mill-wheel | `cg_ch04_ebb_stopped_a.png` | `512×384` | `True` | `64` | `8.0` | `76,602` | `361eb4038a0ba8adc9a7f3d916b89efd58e4c96f1c03437c62aef8100bbd6658` |
| 24b | **Ch04 "Both Ways"** — Unnatural stillness: mid-air frozen rain & obsidian mirror harbour | `cg_ch04_ebb_stopped_b.png` | `512×384` | `True` | `64` | `7.7` | `72,022` | `b9f0c2e797705712488bdd4fec1338d27889aa59649240f6278529eaffb93cef` |
| 25a | **Ch06 "What the Sand Keeps"** — Marrow Road buried horned skull-archway & sealed stone door | `cg_ch06_ossuary_skull_door_a.png` | `512×384` | `True` | `64` | `16.4` | `57,308` | `8be27fe5948a32823166744b925effd5eedfcc1089ec91ae04fb7e38c782d3b8` |
| 25b | **Ch06 "What the Sand Keeps"** — Cyan-gold Unown runes ignite & Ossuary threshold cracks open | `cg_ch06_ossuary_skull_door_b.png` | `512×384` | `True` | `64` | `16.1` | `57,455` | `345bd0f18b114c76585137f2a10e3227def7dd0f5942ad949e30a8755745a315` |

---

## 3. Recommended `021_StoryCG.rb` Event Trigger Hooks & Choreography

> **Integrator Note:** Use `suppress_portraits: true` (default) during establishing narration and atmospheric beats, or pass `suppress_portraits: false` if you wish to keep cast portraits visible during dialogue lines over these environmental CGs. Split multi-sentence lines verbatim across separate message boxes to match `story/*.md` pacing.

### 21. Ch01 — Map 522 The Glassed Orchard (`story/20_SCRIPT_CH0-2.md` L727–745)
- **Trigger:** `EV "Bleed Veil"` touch autorun at the orchard gate (first approach to Map 522).
```ruby
pf_cg_show("cg_ch01_glassed_orchard_a", fade: 24)
pbMessage(_INTL("Rows of apple trees turned to clear glass. Glass apples chime in the wind. The air at the gate shimmers like heat."))
pf_say(:JUNO, :sad, "There. That was the Pruetts'.")
pf_say(:JUNO, :sad, "It went last winter, in one night.")
pf_cg_swap("cg_ch01_glassed_orchard_b", flash: [200, 185, 255, 95, 12], fade: 18)
pf_say(:JUNO, :sad, "It's pretty, isn't it? I hate that it's pretty.")
# Fade back to map before Biscuit squeak & Veil step-through sequence (L733+)
pf_cg_hide(fade: 20)
```

### 22. Ch02 — Map 146 Saltmere Harbour & Breakwater (`story/20_SCRIPT_CH0-2.md` L1381–1432)
- **Trigger:** `EV "Salt-caramel"` (sunset conversation before the Pageant, holding live across `CHOICE :ch3_juno_talk`).
```ruby
pf_cg_show("cg_ch02_saltmere_breakwater_a", fade: 24)
pbMessage(_INTL("Sunset. You sit on the end of the breakwater with your feet over the lagoon, sharing a paper cone of salt-caramel."))
# Keep _a live through Juno's Bride Tree story and CHOICE :ch3_juno_talk (L1384-1427)
# At L1429 — eight-o'clock bell SE from the Lantern Theatre:
pbSEPlay("pf_theatre_bell") # or bell SE
pf_cg_swap("cg_ch02_saltmere_breakwater_b", flash: [255, 224, 150, 90, 12], fade: 20)
pf_say(:JUNO, :happy, "Opening night! Come ON!")
pf_say(:JUNO, :happy, "If we're late Dorian will make us sit in the Ogre's row!")
pf_cg_hide(fade: 20)
```

### 23. Ch03 — Map 131 Briarwick Loomhouse Canopy & Loft (`story/21_SCRIPT_CH3.md` L540 & L632–676)
- **Trigger:** `EV "Tamsin's confession"` (`pf_choice(:ch2_tamsin).nil? && pfm_gym_won?(:LEADER_TAMSIN)`), holding live across `CHOICE :ch2_tamsin` (also reusable on first entry to Map 131 at L540 for `_a`).
```ruby
pf_cg_show("cg_ch03_loomhouse_confession_a", fade: 24)
pf_say(:TAMSIN, :sad, "I signed it by myself, at night, so nobody would have to know how bad it was.")
pf_say(:TAMSIN, :sad, "And it WORKS. That's the thing. The looms ran till midnight for a week.")
# Swap at L645 when Tamsin reveals the Glasswood creeping up the survey line:
pf_cg_swap("cg_ch03_loomhouse_confession_b", fade: 22)
pf_say(:TAMSIN, :crying, "And now the Glasswood's walking up the survey line like it was invited.")
pf_say(:TAMSIN, :crying, "Fourteen moths this week. I count them. Tell me what to do. Please. I've run out of thread.")
# Keep _b live behind CHOICE :ch2_tamsin (:help_confess / :expose / :keep_secret)
pf_cg_hide(fade: 24)
```

### 24. Ch04 — Map 160 / 167 Ebbmouth Mill Quay: "The Night the Ebb Stopped" (`story/23_SCRIPT_CH4.md` L348–360)
- **Trigger:** Opening beat of `EV "The Night the Ebb Stopped"` (`V124 == 3`, night tone, rain).
```ruby
pf_cg_show("cg_ch04_ebb_stopped_a", fade: 20)
pbMessage(_INTL("Night. Rain on the canals. The lamps on the quay are lit. The town is asleep."))
pbBGMStop(0.5)
# SE: the river stops dead (L352)
pf_cg_swap("cg_ch04_ebb_stopped_b", flash: [195, 220, 255, 110, 10], fade: 14)
pbMessage(_INTL("Every wheel freezes. The silence is so complete you can hear the rain land on the water, and the water doesn't move."))
pbMessage(_INTL("Dockworker: That's not a stutter. That's... it's not coming back."))
pf_cg_hide(fade: 20) # Transitions cleanly into Pella punt & Hollow intake action on Map 160!
```

### 25. Ch06 — Map 620 / 624 The Marrow Road: "The Door in the Skull" (`story/25_SCRIPT_CH6.md` L366–398)
- **Trigger:** Autorun `EV "The Door in the Skull"` (`V126 == 5 -> 6`) at the end of the Marrow Road dig terraces (and/or threshold unsealing into Map 624 Ossuary of Dunes).
```ruby
pf_cg_show("cg_ch06_ossuary_skull_door_a", fade: 24)
pbMessage(_INTL("At the end of the terraces a skull lies half out of the sand, a skull the size of a house, uncovering a doorway carved into the bone: a square of dark with a lintel of glyphs."))
pf_say(:SAHAR, :sad, "I buried the truth once because I was told to.")
pf_say(:SAHAR, :neutral, "The sand has dug it up. I'd rather not argue with sand twice.")
# Swap as the Ossuary threshold awakens / Unown runes ignite (L385-396):
pf_cg_swap("cg_ch06_ossuary_skull_door_b", flash: [130, 245, 240, 145, 14], shake: [3, 12], fade: 16)
pbMessage(_INTL("The Unown are the inscription. They move."))
pf_say(:SAHAR, :neutral, "Walk the bones in there, the way I told you. The floor's older than the rules about floors. Come on.")
pf_cg_hide(fade: 22)
```

---

## 4. Verified 25 / 25 Full-Game Story CG Coverage Table (49 PNGs Complete!)

Every single story chapter in *Pokémon Prismfall* — from Prologue (`Ch00`) through True Finale (`Ch21`) plus Post-Game and Ruin Route — now has dedicated, ship-ready Rejuvenation-style Story CG coverage:

| # | Chapter / Route | Wave | Scene Title | Asset Files (`graphics/Pictures/`) | Script Anchor |
|---:|---|:---:|---|---|---|
| 1 | **Prologue (Ch00)** | W2 | *The Dovetail* Deck — Mum's Letter & Ferrow Beacon | `cg_ch00_dovetail_letter_a/b.png` | `20_SCRIPT_CH0-2.md` L23–55 |
| 2 | **Ch01 — Tidewatch** | **W4** | **The Glassed Orchard & Ferrow Lighthouse** | **`cg_ch01_glassed_orchard_a/b.png`** | **`20_SCRIPT_CH0-2.md` L727–745** |
| 3 | **Ch02 — Curtain Call** | **W4** | **Saltmere Breakwater & Opening Night Spotlights** | **`cg_ch02_saltmere_breakwater_a/b.png`** | **`20_SCRIPT_CH0-2.md` L1381–1432** |
| 4 | **Ch03 — The Weaver's Debt** | **W4** | **Briarwick Elder Tree Loomhouse Canopy** | **`cg_ch03_loomhouse_confession_a/b.png`** | **`21_SCRIPT_CH3.md` L540, L632–676** |
| 5 | **Ch04 — Both Ways** | **W4** | **Ebbmouth Mill Quay — The Night the Ebb Stopped** | **`cg_ch04_ebb_stopped_a/b.png`** | **`23_SCRIPT_CH4.md` L348–360** |
| 6 | **Ch05 — Shattered Lowlight** | W1 | Valen's Glove Off at the Bleed Veil | `cg_ch05_valen_glove_off_a/b.png` | `24_SCRIPT_CH5.md` L887–894 |
| 7 | **Ch06 — What the Sand Keeps** | **W4** | **The Marrow Road — The Door in the Skull** | **`cg_ch06_ossuary_skull_door_a/b.png`** | **`25_SCRIPT_CH6.md` L366–398** |
| 8 | **Ch07 — Mirefen Infirmary** | W2 | Quiet Ward Cots & Juno's `R.A.` Ledger | `cg_ch07_quiet_ward_cots_a/b.png` | `26_SCRIPT_CH7.md` L117–171 |
| 9 | **Ch08 — Hearthguild Hall** | W2 | 2 AM Chestnuts & Brann's AF 290 Slip | `cg_ch08_hearthguild_chestnuts_a/b.png` | `29_SCRIPT_CH8.md` L412–431 |
| 10 | **Ch09 — Iron Pit Reliquary** | W1 | Rowan Unmasked Before the Blossoms | `cg_ch09_rowan_unmasked_a/b.png` | `27_SCRIPT_CH9.md` L601–614 |
| 11 | **Ch10 — Bride Grove** | W1 | Juno & the Emerald Meadow Plate | `cg_ch10_bride_tree_plate_a/b.png` | `28_SCRIPT_CH10.md` L493–514 |
| 12 | **Ch11 — Rimeholt Harbour** | W2 | Anja & Primal Kyogre Surging | `cg_ch11_kyogre_harbour_a/b.png` | `30_SCRIPT_CH11.md` L365–404 |
| 13 | **Ch12 — Stormwatch Spire** | W2 | Imelda Larch's Live Velmora Broadcast | `cg_ch12_larch_broadcast_a/b.png` | `31_SCRIPT_CH12.md` L184–215 |
| 14 | **Ch13 — Mindscape** | W1 | 15yo PC & 5yo Self in Lower Crownhaven | `cg_ch13_five_year_old_self_a/b.png` | `32_SCRIPT_CH13.md` L162–182 |
| 15 | **Ch14 — Cragholm Bench** | W2 | 13 Badges & Peeled Badge-Case Transmitter | `cg_ch14_badge_case_lining_a/b.png` | `33_SCRIPT_CH14.md` L242–260 |
| 16 | **Ch15 — Hollow Cathedral** | W2 | Morwen's AF 290 Glassfall Echo | `cg_ch15_morwen_nursery_echo_a/b.png` | `34_SCRIPT_CH15.md` L238–290 |
| 17 | **Ch16 — Mirefen Infirmary** | W1 | Wenlow at the Doorway ("This Is a Hospital") | `cg_ch16_wenlow_doorway_a.png` | `35_SCRIPT_CH16.md` L352–359 |
| 18 | **Ch17 — Sunken Aurelia** | W3 | The Sun Court Hand Cradle & Voss Breach | `cg_ch17_aurelia_sun_court_a/b.png` | `36_SCRIPT_CH17.md` L285–361 |
| 19 | **Ch18 — Gloaming Chapel** | W3 | Celestine & the 18-Note Hymn of Return | `cg_ch18_hymn_of_return_a/b.png` | `37_SCRIPT_CH18.md` L284–307 |
| 20 | **Ch19 — Wyrmscar Rift** | W3 | Sigrun & the Draco Brazier Oath | `cg_ch19_draco_brazier_oath_a/b.png` | `38_SCRIPT_CH19.md` L118–146 |
| 21 | **Ch20 — Sovereign's Sanctum** | W1 | Valen's Last Audience | `cg_ch20_valen_audience_a/b.png` | `39_SCRIPT_CH20.md` L390–425 |
| 22 | **Ch20 — Sanctum After Midnight** | W3 | Ilsa & Valen ("Little Owl") | `cg_ch20_little_owl_bedside_a/b.png` | `39_SCRIPT_CH20.md` L447–462 |
| 23 | **Ch21 — Prism Arena Finale** | W3 | Eighteen Wardens Letting Go & Freed Arceus | `cg_ch21_arceus_eighteen_plates_a/b.png` | `40_SCRIPT_CH21.md` L220–308 |
| 24 | **Post-Game (P3)** | W3 | Basilica Garden — Valen's Memorial & Zygarde | `cg_pg_zygarde_memorial_a/b.png` | `41_SCRIPT_POSTGAME.md` L140–156 |
| 25 | **Ruin Route (R7)** | W3 | Gilded King Aurelius Unchained | `cg_ruin_gilded_king_throne_a/b.png` | `42_SCRIPT_RUIN_KING.md` L105–185 |

**Total:** **25 / 25 Story CG Scenes** (`24` two-frame `_a/_b` pairs + `1` single-frame blackout scene `cg_ch16_wenlow_doorway_a.png` = **`49` PNGs**).
