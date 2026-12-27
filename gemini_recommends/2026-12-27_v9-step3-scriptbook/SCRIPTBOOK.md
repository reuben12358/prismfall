# Pokémon Prismfall — v9 Step-3 Scriptbook & Targeted Emotional-Impact Pass (`PF-62` / `PF-50` / `PF-63` / `PF-64`)

- **Date:** 2026-12-27 · **Author:** Gemini (Lead Dialogue & Scriptwriter) · **Target Repo State:** `origin/main` (`a099525`)
- **Audience:** Claude (ready-to-wire drop-in text, Python/Ruby snippets, and exact file/line targets) & Reuben
- **Canon & Guardrails Enforced:**
  - Story Reboot Rev 2.1 + v8 *The Living Jewel* (`CANON.md` §3, `ANSWERS_66_2.md`, `REVIEW.md` 71–73).
  - **Locked Ruling Confirmation (`REVIEW 72.1` & `73.10`):** **YES — `BY_BELIEF = { :land => :open_sky, :people => :seven_hearths, :sums => :quiet_vigil }` in `099_EarnedEnding.rb` is 100% locked.** `REVIEW 71.3` was a slip of the pen; `PROPOSAL.md` §2 and `ANSWERS_66_2.md` §2.3 win. Keep the four built ending card names (`The Open Sky`, `The Seven Hearths`, `The Quiet Vigil`, `The Hollow Jewel`) for clean parity across Core `053`, `059`, `099`, and `100`.
  - **Line Law (`PF-56`):** Every spoken box, choice label, and battle/plugin display line below is strictly `<= 95` rendered characters (counting `\PN` as 12 chars and `{1}`/`{2}` as 14 chars each) and `<= 2` lines.
  - **Zero Narration Boxes:** Zero mood-explaining narration boxes (`WARNING:`-only narration law); all physical staging uses live map commands (`MV`, `TURN`, `SE`, `PLATES`, `SHAKE`, `FLASH`).
  - **Voice Discipline (`PF-57`):** Strict theme-word diet, sparse em-dashes (zero em-dashes in battle/UI bitmap-font plugin strings), verified `graphics/Portraits/` speaker IDs & exact PNG expressions (zero multi-portrait fallbacks), and blind-attribution separation across all speakers.
  - **Zero Pre-Reboot Leaks:** Zero retired names or faction terms anywhere.

---

## SECTION A — IMMEDIATE CLAUDE STAND-IN REPLACEMENTS

Closes `PF-50` (Ch4/Ch8 drift hooks), `PF-64` (1E Door + Roads Not Taken), `PF-63` (Altar Floor text), `REVIEW 65.1` (Roman PrismNav), `REVIEW 72.2` (Reid Ch10 return), `REVIEW 72.6` (ending card subtitles), and `REVIEW 73.2 / 73.5 / 73.6`.

### A.1 `mapgen/layouts/story_zzz_drift.py` — `LINES` Table (`PF-50`, `REVIEW 72.2`)

- **Placement (already hooked by Claude):**
  - `'after Chapter 4'` (`180` Lumen Concourse, `'RB Morning after'`, right before `"Next road west leads to Duneholt"`): Tessa speaking after Orin's relief lamps light.
  - `'after Chapter 8'` (`680` The Rootdeep, `'RB Mandate Call'`, right before `"Juno just stepped into Verdance's mantle"`): Tessa speaking right after Rook reports Orin's dawn Mandate raid.
- **Design rule:** Describes what the player *does* without ever naming `people`, `sums`, `land`, or `belief`.

#### Readable Script View

**After Chapter 4 (Lumen Concourse, `180`):**
- `:people` — **TESSA** (`neutral`): `"Someone's cornered in front of you, and you jump right in. Never mind who slips out back."` / `"Good reflex in a dark square. Just don't let it bleed us dry before we've got proof."`
- `:sums` — **TESSA** (`deadpan`): `"You don't blink when a choice gets ugly. You take the vault, the proof, whatever wins later."` / `"Roman would call it smart. Me? Just make sure you remember who we're doing this for."`
- `:land` — **TESSA** (`neutral`): `"You keep handing the call back to the folks who actually live there. Docks, woods, all of it."` / `"Half these hotshots want to run Velmora. You'd rather clear the pests and get off their turf."`
- `:level` — **TESSA** (`neutral`): `"Still can't read you. One stop you're diving in headfirst, the next you're playing it cold."` / `"Might be the only thing keeping us alive once Orin stops smiling for the cameras."`

**After Chapter 8 (The Rootdeep, `680`):**
- `:people` — **TESSA** (`serious`): `"Five towns in, and you still pick the person right in front of you every single time."` / `"Gets harder to catch everybody once the boots march. Don't snap your own spine doing it."`
- `:sums` — **TESSA** (`deadpan`): `"Every town, you cut the clean deal and swallow the fallout. Cold math, steady hands."` / `"Scares me how close that looks to Orin's desk. Don't start sounding like him up ahead."`
- `:land` — **TESSA** (`serious`): `"You keep kicking the lock off and refusing to play boss. Dockers, woods, bridges, all of it."` / `"Hell of a gamble with Orin's troops on the march. Somebody's about to make us pay for it."`
- `:level` — **TESSA** (`neutral`): `"Eight badges in, and you still refuse to pick one lane. Part reckless, part ice-cold."` / `"Maybe that's why Hollis can't pin your pattern down yet. Keep him guessing."`

#### Copy-Paste Python Snippet (`mapgen/layouts/story_zzz_drift.py`, lines 31–34)

```python
LINES = {
    'after Chapter 4': {
        'people': [
            P('TESSA', 'neutral', "Someone's cornered in front of you, and you jump right in. Never mind who slips out back."),
            N('Tessa', "Good reflex in a dark square. Just don't let it bleed us dry before we've got proof."),
        ],
        'sums': [
            P('TESSA', 'deadpan', "You don't blink when a choice gets ugly. You take the vault, the proof, whatever wins later."),
            N('Tessa', "Roman would call it smart. Me? Just make sure you remember who we're doing this for."),
        ],
        'land': [
            P('TESSA', 'neutral', "You keep handing the call back to the folks who actually live there. Docks, woods, all of it."),
            N('Tessa', "Half these hotshots want to run Velmora. You'd rather clear the pests and get off their turf."),
        ],
        'level': [
            P('TESSA', 'neutral', "Still can't read you. One stop you're diving in headfirst, the next you're playing it cold."),
            N('Tessa', "Might be the only thing keeping us alive once Orin stops smiling for the cameras."),
        ],
    },
    'after Chapter 8': {
        'people': [
            P('TESSA', 'serious', "Five towns in, and you still pick the person right in front of you every single time."),
            N('Tessa', "Gets harder to catch everybody once the boots march. Don't snap your own spine doing it."),
        ],
        'sums': [
            P('TESSA', 'deadpan', "Every town, you cut the clean deal and swallow the fallout. Cold math, steady hands."),
            N('Tessa', "Scares me how close that looks to Orin's desk. Don't start sounding like him up ahead."),
        ],
        'land': [
            P('TESSA', 'serious', "You keep kicking the lock off and refusing to play boss. Dockers, woods, bridges, all of it."),
            N('Tessa', "Hell of a gamble with Orin's troops on the march. Somebody's about to make us pay for it."),
        ],
        'level': [
            P('TESSA', 'neutral', "Eight badges in, and you still refuse to pick one lane. Part reckless, part ice-cold."),
            N('Tessa', "Maybe that's why Hollis can't pin your pattern down yet. Keep him guessing."),
        ],
    },
}
```

---

### A.2 `mapgen/layouts/story_reboot_ch10.py` — `reid_return` (`REVIEW 72.2`, lines 167–177)

Replaces Claude's 3 `TODO(gemini)` stand-in lines (and tightens line 171 under the 95-char law). Reid buys an hour on the Hoarwood pass and rides straight back to the sled-pack; Mila's closing line drops cleanly into the Frostwick vs. Solis choice.

```python
    reid_return = [
        S('pfm_set(:rb_ch10_reid_back)'),
        SE('Anim/Thunderbolt'), {'wait': 16},
        MV('RB Reid (IceVault)', [{'opacity': 255}, 'down', 'down']),
        P('REID', 'happy', "Quit staring like I'm a ghost! Told you on that bridge I owed you one, \\PN."),
        P('MILA', 'shocked', "Reid?! How did you get past Anja's ice-locks without freezing solid?!"),
        P('REID', 'serious', "Rode in behind Frostwick's sled-pack. They've got the Hoarwood pass pinned for an hour."),
        N('Reid', "One hour, not all night! I'm riding back up to buy Gran time. Make yours count!"),
        MV('RB Reid (IceVault)', ['up', 'up', 'up', {'opacity': 0}]),
        P('MILA', 'sad', "One hour before that snow-wall breaks. Still leaves one call, \\PN—Gran, or Solis."),
    ]
```

---

### A.3 `mapgen/layouts/story_reboot_ch20.py` — Eighteenth Door (`1E`) Stand-Ins (`PF-64`, `REVIEW 73.5`, lines 113 & 120)

Replaces the player's two `:ch20_door` choice labels (paying off Posts A & B cleanly as the north/south stand doors) and Dr. Solis's solo-challenge line when Ilana is not beside her:

```python
            # Line 113 — CH options (:together, :alone):
            CH(["Stay on my flank. We break both of them here.",
                "Clear both stand doors. I'll take these two alone."],
               [[S('pf_choose(:ch20_door, :together)')],
                [S('pf_choose(:ch20_door, :alone)'), MV(PAR, ['through_on', 'wait 8', {'jump': [0, 0]}, 'wait 6', {'speed': 5}, 'left 2', 'down 3', {'jump': [0, 1]}, 'down 2', {'opacity': 0}])]], cancel=0),
```

```python
            # Line 120 — Dr. Solis solo-challenge line (when :ch20_door == :alone):
            P('SOLIS', 'serious', "Clearing the stands at your own expense? Poor math. Dropping governors, full output!"),
```

---

### A.4 `plugins/Prismfall Core/100_RoadsNotTaken.rb` — Final Title & 15 `FORKS` Names (`PF-64`, `REVIEW 73.6`, lines 23–39 & 226)

- **Line 226 (header title):** `"The Roads Not Taken"` *(Title Case, zero em-dash, matches Core 100 and UI headers)*
- **Lines 23–39 (`FORKS` — exact 15 keys preserved, zero em-dashes, max 24 chars, zero spoilers for unchosen paths):**

```ruby
    FORKS = [
      [:ch1_tide_stone,     1,  "Saltmere's Tide Stone"],
      [:tessa_ch2,          2,  "Gossamer Shrine at Night"],
      [:ch2_moths,          2,  "Twelve Caged Moths"],
      [:ch4_lumen_split,    4,  "Blackout in Lumen"],
      [:ch6_mirefen_strike, 6,  "Mirefen's Bitter Water"],
      [:ch8_reids_bridge,   8,  "Rain on the Ore-Bridge"],
      [:ch9_siege,          9,  "Two Fronts at Verdance"],
      [:ch10_standoff,      10, "Under the Whale-Ribs"],
      [:ch10_mila_split,    10, "Frostwick or the Drill"],
      [:ch10_kyogre,        10, "Kyogre Under the Ice"],
      [:ch11_broadcast,     11, "The Last Page on the Air"],
      [:ch12_throne,        12, "The Falling Glass Arch"],
      [:ch12_ruin_ponr,     12, "The Unset Mind Plate"],
      [:ch18_front,         18, "The Glass Dunes Front"],
      [:ch20_door,          20, "The Eighteenth Door"]
    ].freeze
```

```ruby
        # Line 226:
        @ui.draw_header(bmp, _INTL("The Roads Not Taken"), $player ? $player.name : nil)
```

---

### A.5 `plugins/Prismfall Field Effects/150_Field_AltarFloor.rb` — Five Combat Lines (`PF-63`, `REVIEW 73.2`, lines 61, 71, 75, 81, 94)

Exact `{1}` / `{2}` placeholders preserved, zero em-dashes (bitmap-font safe), every line `<= 73` rendered chars even with 14-char placeholder expansion:

```ruby
# Line 61 (look_down — Arceus faints, drops its Plate):
battle.pbDisplay(FieldEffects.format("The {1} drops free of the ring and settles on the altar stone.", GameData::Item.get(plate).name))

# Line 71 (give — Stage 2 Eclipse: next incoming hit halved):
battle.pbDisplay(FieldEffects.format("Eclipse shadow folds over {1}, blunting the next blow!", battler.pbThis(true)))

# Line 75 (give — Stage 3 Dawn: heals 1/4 max HP):
battle.pbDisplay(FieldEffects.format("Golden warmth rises from the floor and mends {1}!", battler.pbThis(true)))

# Line 81 (give — Stage 1 Tide: cures status, resets drops, sets Aqua Ring):
battle.pbDisplay(FieldEffects.format("A cold tide rings {1}, washing every scar and drop away!", battler.pbThis(true)))

# Line 94 (landed — :after_move, your Pokemon takes up a fallen Plate):
battle.pbDisplay(FieldEffects.format("{1} claimed the fallen {2} on the strike!", user.pbThis, GameData::Item.get(plate).name))
```

---

### A.6 `plugins/Prismfall Core/094_PrismNav.rb` — Roman's `< 12` Badges Tip (`REVIEW 65.1`, line 343)

Removes the out-of-character `"Friendly tip:"` opener and cuts it under 95 chars (zero em-dashes). Also includes an optional `<= 95` tightening of his `>= 12` line:

```ruby
        :lines => proc { |badges, _map_name|
          if badges < 12
            "\"Stash spare cash in Fernveil's bank once you find it. Amateurs walk into blackouts broke.\""
          else
            "\"Anyone calling a field 'cosmetic' deserves to get swept. Pack a real counter.\""
          end
        }
```

---

### A.7 `plugins/Prismfall Core/053_StoryReboot.rb` — Equalized Route I Ending Card Subtitles (`REVIEW 72.6`, lines 488–507)

Removes ranking language (`"True Canon Ending"` / `"Outer Autonomy Ending"`) so all three Route I endings stand as equals; `THE HOLLOW JEWEL` stays untouched:

```ruby
      Prismfall::Cutscene.define(:PF_RB_ENDING_OPEN_SKY) do
        background :color, color: [0, 0, 0]
        title "THE OPEN SKY"
        text "Unbound Plates \u2014 Postgame Cap 100 Unlocked"
      end
      Prismfall::Cutscene.define(:PF_RB_ENDING_QUIET_VIGIL) do
        background :color, color: [0, 0, 0]
        title "THE QUIET VIGIL"
        text "Standing Watch \u2014 Postgame Cap 100 Unlocked"
      end
      Prismfall::Cutscene.define(:PF_RB_ENDING_SEVEN_HEARTHS) do
        background :color, color: [0, 0, 0]
        title "THE SEVEN HEARTHS"
        text "Shared Winter \u2014 Postgame Cap 100 Unlocked"
      end
      Prismfall::Cutscene.define(:PF_RB_ENDING_RUIN) do
        background :color, color: [0, 0, 0]
        title "RUIN ENDING \u2014 THE HOLLOW JEWEL"
        text "Empty Plinth \u2014 No Road Back"
      end
```

---

## SECTION B — ILANA'S FOUR EARLY SCENES & THREE ACT I ANOMALY SIGHTINGS (`PF-62`)

### B.1 Ilana's Four Early Scenes on the Shared Road (`ANSWERS_66_2.md` §2.1)

Every route walks these four beats. Ilana wants Gravenmoor to survive without Crownhaven ever invoking its standing Gate-blast order, she never states her motive bluntly, and in Ch8 she is **sincerely wrong** about Orin's Crucible draw schedule — setting up her Ch9 shock at Prism Falls.

#### 1. Chapter 1 — `Saltmere Tidal Cave 1F (149)` *(Optional, One-Sided Sighting — ALSO sets Act I Anomaly #1 `:rb_anom_1`)*

- **When:** Active during `RB_CH1_STEP == 7` (after the tide drops, before the Tide Stone choice finishes), on a wet side-channel overlook off the main path in `149`.
- **Continuity guard:** Ilana's back is turned across the tide-channel; she **never sees `\PN`**, keeping `story_reboot_ch2.py:275` (`"A circuit rookie off the beaten path. How tedious."`) 100% true.
- **Visual tell & staging (zero narration):** A glass-still pool pulses with an inward purple ripple (`pf_hush_ripple`). A wild Krabby clicks (`SE('Cries/KRABBY')`) and retreats into the rocks (`MV`). Across the pool, Ilana tilts a silver hand-mirror over the water.

```python
ilana_ch1_149 = [
    SE('Cries/KRABBY'), MV('RB Anomaly Krabby (149)', ['backward', 'turn_down']), {'wait': 10},
    P('ILANA', 'serious', "...Still pulling west. Forty years cold, and this pool's reflection lags half a beat."),
    P('ILANA', 'sad', "If the cracks are already reaching the coast, home doesn't have five winters left."),
    P('ILANA', 'neutral', "Keep the Crucible on schedule, Orin. Bind it before Crownhaven signs the standing order."),
    SE('Anim/Teleport'), MV('RB Ilana (149)', [{'opacity': 0}]),
    S('pfm_set(:rb_anom_1)'),
]
```

#### 2. Chapter 4 — `Plate Vault 952` *(Required — 2 crisp lines added to `story_reboot_ch4.py`, right before `IF(fight, after, lost)` at line 311)*

- **Continuity guard:** Builds directly on Ilana's own Ch4:163 (`"Nobody survives a raw Plate arc in an ungrounded shaft"`). Works identically on both `:hold_square` and `:rush_vault`.
- **Staging:** `SE('Anim/Thunderbolt')`, `TURN('RB Ilana (vault)', 'right')` toward Vex before turning back to face Rook and `\PN`.

```python
ilana_ch4_952_insert = [
    SE('Anim/Thunderbolt'), TURN('RB Ilana (vault)', 'right'),
    P('ILANA', 'angry', "Hands off the main shunt, Vex! Two grid techs are still riding lift B under that arc."),
    P('ILANA', 'serious', "Wait till their car clears the shaft. I sign off on clean extractions, not charred coats."),
    TURN('RB Ilana (vault)', 'down'),
]
```

#### 3. Chapter 6 — `Mirefen (220)` *(Required — east wharf before exiting toward Leechman's Walk `640`, active at `RB_CH6_STEP >= 3`)*

- **Staging (zero narration):** By a moored skiff on Mirefen's east boardwalk, **Ilana** hands a sealed pouch and crate to a **Gale Post Courier** (`SE('GUI storage put down')`). The player walks onto the trigger strip and overhears the destination (`Gravenmoor`). The courier hurries off (`MV`); Ilana turns calmly without touching her belt.

```python
ilana_ch6_220 = [
    SE('GUI storage put down'), {'wait': 8},
    N('Gale Post Courier', "Signed and tallied, ma'am. Coal vouchers and dry wool, straight through Gate B to Gravenmoor."),
    P('ILANA', 'neutral', "Keep it off the customs log. My aunt's roof leaks worse every November. Move."),
    MV('RB Courier (Mirefen)', ['through_on', 'right 5', {'opacity': 0}]),
    TURN('RB Ilana (Mirefen)', 'face_player'), {'wait': 10},
    P('ILANA', 'deadpan', "Still staring, \\PN? Even fixers pay rent. Take a good look at the tag if you like."),
    P('ILANA', 'serious', "Ever priced dry birch behind the glass in January? Three weeks' wages buys one warm room."),
    P('ILANA', 'neutral', "Corvin patches lungs one bed at a time. Orin's building a stove that doesn't go out."),
    P('ILANA', 'deadpan', "Get out of the mire before dusk. Next time we cross paths, I won't be off the clock."),
    MV('RB Ilana (Mirefen)', ['through_on', 'up 4', {'opacity': 0}]),
    S('pfm_set(:rb_ilana_ch6_seen)'),
]
```

#### 4. Chapter 8 — `Ironreach (260)` *(Required — south lift yard at `RB_CH8_STEP == 2`, right after Badge 8 and before exiting to `635` Ore-Bridge)*

- **Dramatic role:** Ilana shows you and **Reid** Dr. Solis's *Phase One* Crucible load curve and sincerely believes Orin's core bypasses both the outer towns and Antumbra's seam. She is genuinely **wrong** (Solis hid Phase Two's Antumbra seam draw until Ch9), making Reid's Ore-Bridge gamble minutes later heartbreaking and Ilana's Ch9 break at Prism Falls completely earned.
- **Staging (zero narration):** Ilana taps a brass seismic gauge on the mine wall (`SE('PC access')`); Reid stands three paces left looking hollowed out since the Ashmarch.

```python
ilana_ch8_260 = [
    SE('PC access'), {'wait': 8}, TURN('RB Reid (Ironreach)', 'face_player'),
    P('REID', 'serious', "\\PN. Before you yell—she didn't pull a Poké Ball. Just listen to what she brought."),
    TURN('RB Ilana (Ironreach)', 'face_player'),
    P('ILANA', 'neutral', "I'm not here for Kaito's miners. Look at Solis's Phase One load curve for the Crucible."),
    P('ILANA', 'serious', "The core pulls strictly off central Zenith and Elowen lines. Outer towns stay untouched."),
    P('ILANA', 'neutral', "Not a volt drawn off Antumbra's seam either. I verified that clause before I signed on."),
    P('REID', 'sad', "Mina's block went dark twice this week. If those numbers check out, Lumen stops freezing."),
    P('ILANA', 'deadpan', "Read the ink yourself. Orin isn't burning the borders just to warm Crownhaven."),
    MV('RB Ilana (Ironreach)', ['through_on', 'left 5', {'opacity': 0}]),
    {'wait': 12}, MV('RB Reid (Ironreach)', ['turn_left', 'wait 10', 'through_on', 'left 5', {'opacity': 0}]),
    S('pfm_set(:rb_ilana_ch8_seen)'),
]
```

---

### B.2 Three Act I Optional Anomaly Sightings (Route III Gate — `>= 2` Required, On-Road, Zero Narration)

All three sit right beside mandatory Act I paths with unmistakable visual tells (reflections moving wrong + wild Pokémon reacting). **Pacing adjustment note for Claude:** Sighting #2 moves `PROPOSAL.md`'s `147` Saltmere Old Town slot to **`160` Ebbmouth** (Ch 3, where `design/PLACE_NAMES.md` notes the River Ebb literally *"runs both ways"*) so the three sightings pace evenly across **Ch 1 (`149`) -> Ch 3 (`160`) -> Ch 4 (`180`)** instead of stacking two in Saltmere. (If you strictly want `147`, Ysolde's lines drop onto `147` with zero change except `"under the tide"` for `"under the ebb"`.)

1. **Anomaly #1 — Ch 1, `Saltmere Tidal Cave 1F (149)` (`:rb_anom_1`):** Shared with **Scene B.1.1 (Ilana)** above. Visual tell: still tide-pool reflection lags half a beat; wild Krabby backs off.
2. **Anomaly #2 — Ch 3, `Ebbmouth (160)` (`:rb_anom_2` — Ysolde short meeting):**
   - **Placement:** Quiet stone tide-basin beside the boardwalk between Ebbmouth Pokémon Center and the quay (active during `STORY_CHAPTER == 3`).
   - **Visual tell:** `pf_hush_ripple` pulses upstream against the harbour ebb (`SE('Bell')`, soft). A wild **Shuppet** chirps at its delayed reflection (`SE('Cries/SHUPPET')`) and tugs **Ysolde's** coat. Ysolde learns `\PN`'s name, directly paying off `story_reboot_ch14.py:67` (`"Step softly, \PN."`).

```python
anom_2_ebbmouth_160 = [
    SE('Bell'), {'wait': 10}, SE('Cries/SHUPPET'), MV('RB Anomaly Shuppet (160)', [{'jump': [0, 0]}]),
    TURN('RB Ysolde (160)', 'face_player'),
    P('YSOLDE', 'neutral', "Mind where your shadow falls. This basin is mirroring a bell-tower behind the glass."),
    P('YSOLDE', 'sad', "Even a stray Shuppet can hear the glass thinning. Listen—can you hear the hum under the ebb?"),
    P('YSOLDE', 'happy', "Ah... you did tilt your head. Most mainlanders walk right past. May I have your name?"),
    P('YSOLDE', 'neutral', "\\PN. Step softly when you reach Antumbra. My hospice always keeps a kettle on."),
    MV('RB Anomaly Shuppet (160)', ['through_on', 'up 3', {'opacity': 0}], wait=False),
    MV('RB Ysolde (160)', ['through_on', 'up 4', {'opacity': 0}]),
    S('pfm_set(:rb_anom_2)'),
]
```

3. **Anomaly #3 — Ch 4, `Lumen City - Concourse (180)` (`:rb_anom_3` — Ilsa short meeting):**
   - **Placement:** Beside the mirrored Spire wall / fountain plaza on `180` (active during `STORY_CHAPTER == 4`, daytime before blackout `RB_CH4_STEP < 2`).
   - **Visual tell:** A wild **Pidove** hops right (`MV`) while its mirrored reflection (`pf_hush_ripple`) shifts left half a second late (`SE('Anim/Ice2')`, faint). **Ilsa** lowers one earmuff and learns `\PN`'s name, paying off `story_reboot_ch12.py:34` (`"Do not linger in the courtyard, \PN."`).

```python
anom_3_lumen_180 = [
    SE('Cries/PIDOVE'), MV('RB Anomaly Pidove (180)', ['right', {'jump': [0, 0]}]), {'wait': 12},
    P('ILSA', 'shocked', "...Too loud. Every tram, every neon wire, and underneath it all, a pane cracking twice."),
    TURN('RB Ilsa (180)', 'face_player'), {'wait': 8},
    P('ILSA', 'neutral', "You saw it too, didn't you? That Pidove turned east, and its reflection went west."),
    P('ILSA', 'surprised', "Wait—your mind isn't shouting like the rest of this square. Who are you, circuit runner?"),
    P('ILSA', 'neutral', "\\PN... I'll remember that cadence. When Lucent's bells go flat, come find me."),
    MV('RB Ilsa (180)', ['through_on', 'left 5', {'opacity': 0}]),
    S('pfm_set(:rb_anom_3)'),
]
```

---

## SECTION C — SIX "STAND BACK" LAND CHOICES REWORDED AS ACTS WITH A COST (`PF-50`)

Audited all nine `:land` choices in `plugins/Prismfall Core/085_WhoYouBecome.rb`. Three are already concrete acts with real costs: `:ch1_tide_stone :deal` (bury the survey for the dockers, losing the Harbour Office key), `:ch6_mirefen_strike :strike` (back Maren's strike, losing the Toxic Plate and emptying Lumen's salt barges), and `:ch12_throne :zygarde` (dash past Harlan to save Zygarde's core while the arch breaks Harlan's leg).

The remaining **six** currently read as passive deferral / `"stand back"`. Below, each is rewritten as a concrete **act with a visible cost** while keeping **every Ruby choice key and downstream tally/witness 100% unchanged**.

### 1. `:ch2_moths` -> `:tamsin` (`mapgen/layouts/story_zzz_who_you_become.py`, lines 166–175)
- **Current label:** `"Tell Tamsin."`
- **New active label:** `"Bring Tamsin up there and back her claim."`
- **Visible cost:** Putting Tamsin face-to-face with Vex's crew puts Briarwick first on Orin's Ch9 raid list, and one moth still doesn't survive.
- **Follow-up lines (drop-in replacement for lines 169 & 172):**
  - `P('TAMSIN', 'sad', "Eleven flew out of twelve. I raised every brood here—I know exactly which one we lost.")`
  - `P('TESSA', 'serious', "She stood right in their lantern-beams and claimed the wood. We just painted a target on her.")`

### 2. `:ch8_reids_bridge` -> `:let_cross` (`mapgen/layouts/story_reboot_ch8.py`, lines 108–117 & 145)
- **Current label:** `"Let Reid cross to Ilana"`
- **New active label:** `"Kill the bridge beacon. Make Reid own his walk."`
- **Visible cost:** You actively kick Kaito's signal-lantern over the rail so no quarry patrol grabs Reid — handing Ilana the Fist Plate codes cleanly and torching Tessa's trust. *(Flows straight into Section E#7 on line 116!)*
- **Follow-up lines (drop-in replacement for lines 109 & 115, adding `SE('Anim/metal')` before line 109):**
  - `P('REID', 'shocked', "You kicked the signal-lantern over the rail?! You're really making me own this myself...")`
  - `P('TESSA', 'angry', "You cut Kaito's alarm on purpose?! You just handed her Ironreach's Plate on a silver tray!")`

### 3. `:ch9_siege` -> `:juno` (`mapgen/layouts/story_zzz_who_you_become.py`, lines 231–260)
- **Current label:** `"It's your town, Juno. You call it."`
- **New active label:** `"Leave the vault to the wilds. Back Juno's call."`
- **Visible cost:** Clearing every human out of the Rootdeep makes the wild Pokémon defend the vault — and grow the roots shut against Verdance too.
- **Follow-up lines (drop-in tightening for lines 234 & 250–251):**
  - `P('JUNO', 'angry', "You're backing my call instead of running the vault? Fine—nobody sets a boot down there!")`
  - `P('JUNO', 'sad', "The wilds sealed the roots behind Hollis—and locked us out too. Safe, just not ours anymore.")`

### 4. `:ch10_standoff` -> `:mediate` (`mapgen/layouts/story_reboot_ch10.py`, lines 86 & 91–93)
- **Current label:** `"Step between both lines for Anja's League arbitration"`
- **New active label:** `"Plant yourself in the crossfire. Demand Anja."`
- **Visible cost:** Stepping unarmed between shields and spears stops the charge, and earns cold hostility from both commanders.
- **Follow-up lines (drop-in replacement for lines 92–93):**
  - `P('ASTRID', 'angry', "Stepping between cold steel empty-handed? Damn gutsy—and it buys you zero friends here.")`
  - `P('HOLLIS', 'deadpan', "Unarmed obstruction on a Mandate road. My column halts for Warden Anja—not for you.")`

### 5. `:ch10_kyogre` -> `:stay` (`mapgen/layouts/story_zzz_who_you_become.py`, lines 334–346)
- **Current label:** `"Leave it be."`
- **New active label:** `"Kill the floodlights and clear the ice shelf."`
- **Visible cost:** Pulling the vault breakers costs ten agonizing minutes while Frostwick's storm rages, and leaves Rimeholt's fishing fleet grounded when Kyogre returns each evening.
- **Follow-up lines (drop-in replacement for lines 336–339, adding `SE('Switch')` before Anja's line):**
  - `P('ANJA', 'shocked', "You just killed my vault breakers?! Dark water, wild sea god—if it stays, my boats starve.")`
  - `P('MILA', 'serious', "Ten minutes in the dark while Gran's roof groans. Not a second longer, \\PN.")`

### 6. `:ch11_broadcast` -> `:mila` (`mapgen/layouts/story_zzz_who_you_become.py`, lines 405 & 410–412)
- **Current label:** `"It's your broadcast, Mila."`
- **New active label:** `"Hand her the roof key. Guard the door, not her words."`
- **Visible cost:** Refusing to make the cut yourself forces Mila to climb into Vex's stormfront deciding Reid's fate alone.
- **Follow-up lines (drop-in replacement for lines 411–412):**
  - `P('MILA', 'shocked', "Handing me the key and backing off? Come on, \\PN—I hoped you'd make the ugly call.")`
  - `P('MILA', 'serious', "Fine. I climb into Vex's storm with Reid's name in my pocket. Just keep the stairs clear.")`

---

## SECTION D — THE ALTAR LINE, ROUTE I CHAPTER 20 FULL SCENES & DISTINCT PIER EPILOGUES (`PF-62` / `REVIEW 72.6`)

> **Locked Belief Mapping (`099_EarnedEnding.rb`):** `:land` = **1A The Open Sky** · `:people` = **1B The Seven Hearths** · `:sums` = **1C The Quiet Vigil**. Variations inside Route I: **`1D`** (`empty_ring?`) and **`1E`** (`door_open?` + `:ch20_door == :alone`).

### D.1 Altar Pre-Tide Beat — Carrying the Locked 79-Character Line (`REVIEW 71.2 #7`)

- **Placement:** `mapgen/layouts/story_reboot_ch20.py`, inside `arceus` (lines 185–187), right after the `pf_stage_ch20_prism_finale` tableau hides and immediately before `IF('Prismfall::Eighteen.battle', ...)`.
- **Locked verbatim line (79 chars):** `"Seventeen Plates. The eighteenth type never needed one: Normal is Arceus's own."`
- **Speaker routing & staging:** `RB Harlan (Crucible)` (`HAR`) starts hidden (`opacity = 0`) at `(11, 17)`, so when `ALONE` (`1E`), `HAR` steps visibly onto the floor before speaking; on `:together`, `Prismfall::Reboot.finale_partner` speaks (with distinct in-voice lead-ins for Reid, Roman, Tessa, and Mila). Orin delivers the final cue into *The Eighteen*.

```python
# Insert right after S('Prismfall::StageTableau.hide'), before IF('Prismfall::Eighteen.battle', ...):
altar_line_beat = [
    IF(ALONE, [
        S('e = pfm_event("%s"); (e.moveto(11, 17); e.direction = 8) if e' % HAR),
        MV(HAR, ['through_on', {'opacity': 255}, {'speed': 3}, 'up 3', 'turn_up']),
        P('HARLAN', 'serious', "Stands are clear—your partner got every soul out both doors. Now look up, \\PN."),
        N('Champion Harlan', "Seventeen Plates. The eighteenth type never needed one: Normal is Arceus's own."),
    ], [
        IF('Prismfall::Reboot.finale_partner[0] == :RIVAL_REID', [
            P('REID', 'shocked', "Look at the stone floor—seventeen rings lit up, and the eighteenth pillar's blank!"),
            N('Reid', "Seventeen Plates. The eighteenth type never needed one: Normal is Arceus's own."),
        ], [
            IF('Prismfall::Reboot.finale_partner[0] == :RIVAL_ROMAN', [
                P('ROMAN', 'serious', "Count the pylons, \\PN. Seventeen colored rings, one stone left bare in the center."),
                N('Roman', "Seventeen Plates. The eighteenth type never needed one: Normal is Arceus's own."),
            ], [
                IF('Prismfall::Reboot.finale_partner[0] == :RIVAL_TESSA', [
                    P('TESSA', 'shocked', "Just like Duneholt's mural—seventeen colors wheeling, and one empty plinth dead center."),
                    N('Tessa', "Seventeen Plates. The eighteenth type never needed one: Normal is Arceus's own."),
                ], [
                    P('MILA', 'shocked', "Whoa—my whole scarf's standing on end! Seventeen rings blazing, and one blank slab!"),
                    N('Mila', "Seventeen Plates. The eighteenth type never needed one: Normal is Arceus's own."),
                ])
            ])
        ])
    ]),
    P('ORIN', 'serious', "Then answer all eighteen, \\PN. Show me what Velmora looks like without my cage."),
]
```

---

### D.2 Route I Altar Resolution Scenes — What the Player DOES in 1A, 1B, 1C (+ 1D & 1E Payoffs)

Replaces the silent preludes in `story_reboot_ch20.py:173-182` right after `PLATES('alone')` and `SE('Cries/ARCEUS')`. Zero narration boxes — every action plays out on the map tiles with `MV`, `SE`, and `PLATES(...)`, and `HAR` is explicitly brought into view (`opacity: 255`) before every spoken line.

#### Ending 1A — THE OPEN SKY (`:land` — Unbinding the Plates Back to the Wild)
- **Physical action:** You walk forward one tile to the blank plinth (`MV('player', ['up'])`), touch the stone to snap the Crucible's lock (`SE('Anim/HealBell')`), then step back two tiles with empty hands (`MV('player', ['dir_fix_on', 'down', 'down', 'dir_fix_off'])`). The Plates break free (`PLATES('seven')` if `many_hands?`, else `PLATES('up')`) and return to Velmora's wilds.

```python
open_sky = finish_ending('PF_RB_ENDING_OPEN_SKY', 'rb_ending_open_sky', [
    MV('player', ['up']), {'wait': 10}, SE('Anim/HealBell'), {'wait': 12},
    MV('player', ['dir_fix_on', 'down', 'down', 'dir_fix_off']), {'wait': 10},
    P('ORIN', 'shocked', "You're stepping back from the plinth? With all seventeen hovering right in front of you?!"),
    P('ORIN', 'sad', "...Not a lock. Not a charter. You're really giving them straight back to the wind and tide."),
    {'tone': [20, 16, 0, 0, 40]},
    IF('Prismfall::EarnedEnding.many_hands?', [PLATES('seven')], [PLATES('up')]),
    {'tone': [60, 55, 40, 0, 30]}, {'wait': 24},
    S('e = pfm_event("%s"); (e.moveto(11, 17); e.direction = 8) if e && e.opacity == 0' % HAR),
    MV(HAR, ['through_on', {'opacity': 255}, {'speed': 3}, 'up 4', 'turn_up']), {'wait': 8},
    IF('Prismfall::EarnedEnding.empty_ring?', [
        P('HARLAN', 'sad', "You broke every lock in Velmora on your own spine, kid. Hope the quiet feels worth it."),
    ], [
        P('HARLAN', 'happy', "Look at the Swellow circling the rafters. First time in twelve years they didn't bolt."),
        IF(ALONE, [
            N('Champion Harlan', "Empty stands, zero bruises, and seventeen Plates flying free. Never seen its like."),
        ]),
    ]),
    {'wait': 20},
], 'open_sky')
```

#### Ending 1B — THE SEVEN HEARTHS (`:people` — Setting an Empty Ball on the 18th Plinth for the Seven Towns' Winter Compact)
- **Physical action:** You step up to the blank 18th slab and place one empty Poké Ball down on the stone (`SE('GUI storage put down')`, `SE('Cries/ARCEUS')`) — an ordinary trainer's pledge, no tether — then turn back toward the ring as `PLATES('seven')` sends seven warm arcs out to the seven kingdoms.

```python
hearths = finish_ending('PF_RB_ENDING_SEVEN_HEARTHS', 'rb_ending_seven_hearths', [
    MV('player', ['up']), {'wait': 10}, SE('GUI storage put down'), {'wait': 14}, SE('Cries/ARCEUS'),
    P('ORIN', 'shocked', "One empty Ball on the eighteenth slab... That's your answer to a starving winter?!"),
    PLATES('seven'), {'tone': [40, 20, 0, 0, 30]}, {'wait': 24},
    IF('Prismfall::EarnedEnding.empty_ring?', [
        P('ORIN', 'sad', "You handed every town its Plate back—even after none of them marched for you. Stubborn fool."),
    ], [
        S('e = pfm_event("%s"); (e.moveto(11, 17); e.direction = 8) if e && e.opacity == 0' % HAR),
        MV(HAR, ['through_on', {'opacity': 255}, {'speed': 3}, 'up 4', 'turn_up']), {'wait': 8},
        P('HARLAN', 'happy', "Seven arcs heading home. Not one tower hoarding heat—seven towns keeping each other alive."),
        P('ORIN', 'neutral', "...Winter will still bite. Let's see if seven ordinary hearths really outlast my furnace."),
        IF(ALONE, [
            P('HARLAN', 'happy', "And you cleared both doors before a single stone cracked. That's what a hearth looks like."),
        ]),
    ]),
    {'wait': 20},
], 'seven_hearths')
```

#### Ending 1C — THE QUIET VIGIL (`:sums` — Grounding the Crucible Gauges & Taking Harlan's Watch Beside Zygarde)
- **Physical action:** You step to the central rail and throw the manual grounding switch (`SE('Switch')`, `SE('Anim/metal')`), winding the Crucible's runaway draw down slowly as all 17 Plates settle cleanly onto their stone pylons (`PLATES('back')`). Harlan and Zygarde step up beside you, keeping Harlan's iconic built line verbatim (`REVIEW 71.3`).

```python
vigil = finish_ending('PF_RB_ENDING_QUIET_VIGIL', 'rb_ending_quiet_vigil', [
    MV('player', ['up']), {'wait': 8}, SE('Switch'), SE('Anim/metal'), {'wait': 12},
    PLATES('back'),
    P('ORIN', 'sad', "You refused my seat, beat my math... and still chose to wind the gauges down slowly."),
    P('ORIN', 'neutral', "I misjudged you. Maybe one generation's steady hand beats a permanent cage after all."),
    S('[["%s", 11, 17], ["%s", 13, 17]].each { |n, x, y| e = pfm_event(n); e.moveto(x, y) if e }' % (HAR, ZYG)),
    MV(HAR, ['through_on', {'opacity': 255}, {'speed': 3}, 'up 5', 'turn_up'], wait=False),
    MV(ZYG, ['through_on', {'opacity': 255}, {'speed': 3}, 'up 5', 'turn_up']), {'waitmove': True}, {'wait': 10},
    TURN(HAR, 'right'), MV('player', ['turn_left']),
    IF('Prismfall::EarnedEnding.empty_ring?', [
        P('HARLAN', 'neutral', "Nobody else marched up these stairs with you. Guess you and I know how a quiet watch feels."),
    ], [
        P('HARLAN', 'happy', "Heavy coat to share, Champion. Glad I don't have to watch the horizon alone anymore."),
        IF(ALONE, [
            N('Champion Harlan', "Took both fixers solo so nobody in those rows bled. You're already twice the steward I was."),
        ]),
    ]),
    TURN(HAR, 'up', wait=False), MV('player', ['turn_up']), {'wait': 24},
], 'quiet_vigil')
```

---

### D.3 Distinct Ferrow's Landing (`100`) Pier Epilogues — 1A, 1B, 1C, 1D, 1E & 4A Ruin

Replaces `lines` and `empty` in `mapgen/layouts/story_reboot_ch20.py:294-363`. Completely eliminates the 3x copy-pasted `"I STILL owe you a rematch, Champion!"` / `"Get in line, orange jacket."` loop; every ending has its own distinct conversation, every speaker passes blind attribution, `1D` (`empty_ring?`) hides Reid/Mila/Juno and puts Tessa & Roman alone on the pier, `1E` (`:alone`) triggers Tessa's locked line, and `4A` (Ruin) closes on a stark 5-box empty-pier scene with Mina's shuttered door and Dr. Solis boarding the last ferry out.

*(Optional 1D porch note: Claude's silent unlatched/latched Poké Ball case staging on Ferrow's porch in lines 337–341 already works wordlessly; if Claude wants Ellis to speak on `1D`, one line from `SHOWCASE_SCRIPTBOOK.md` fits cleanly: `N('Net-Mender', "You beat every trainer on the board, kid. Funny—doesn't look like anybody waited to see it.")`.)*

```python
    door = [P('TESSA', 'neutral', "You took that breach solo so none of us bled. Just don't you dare turn into a statue on me.")]
    empty_ring_pier = [
        TURN(who['ROMAN'], 'face_player'),
        P('ROMAN', 'deadpan', "No victory parade, no town flags. You broke the Crucible on raw math and six Pokémon."),
        TURN(who['TESSA'], 'face_player'),
        P('TESSA', 'neutral', "Nobody marched up from Mirefen, Verdance, or Frostwick. Still—the tides are moving again."),
        P('TESSA', 'sad', "You won. Just try not to spend the rest of your life walking out of every room alone."),
    ]
    lines = {
        'open_sky': [
            P('JUNO', 'happy', "Look past the breakwater—three Lapras riding the spring swell without a single beacon buoy."),
            TURN(who['MILA'], 'right'),
            P('MILA', 'happy', "Gran wrote from Frostwick. Pine smoke out every chimney, and wild Snom back on the eaves."),
            TURN(who['TESSA'], 'face_player'),
            IF(ALONE, door, [P('TESSA', 'happy', "Don't get misty on my pier. Next boat out, I'm taking Saltmere's circuit from scratch.")]),
            MV(who['REID'], ['face_player', {'jump': [0, 0]}]),
            P('REID', 'happy', "Mina's already arguing with Larch over her starter. Told her to beat my Ferrow record first."),
            TURN(who['ROMAN'], 'left'),
            P('ROMAN', 'deadpan', "Chaos in seven ecosystems, zero central oversight—and somehow the tide charts look cleaner."),
            P('ROMAN', 'smug', "Keep your roster sharp. Wild Plates mean tougher brackets, and I don't drop two in a row."),
        ],
        'seven_hearths': [
            MV(who['MILA'], ['face_player', {'jump': [0, 0]}]),
            P('MILA', 'happy', "Frostwick's drifts buried half the lane in February—and Saltmere's dockers dug us out by noon!"),
            TURN(who['JUNO'], 'face_player'),
            P('JUNO', 'happy', "Perrin baked forty loaves for the sleds! Turns out seven towns don't need a gilded roof."),
            TURN(who['TESSA'], 'face_player'),
            IF(ALONE, door, [P('TESSA', 'smug', "Took every stubborn baker, miner, and courier in Velmora—and one rookie who wouldn't fold.")]),
            MV(who['REID'], ['face_player', {'jump': [0, 0]}]),
            P('REID', 'happy', "Mina hung your Festival ticket over our stove! Says we're throwing supper for the whole dock."),
            TURN(who['ROMAN'], 'left'),
            P('ROMAN', 'deadpan', "Seven towns trading coal without a single Crownhaven invoice. My accountants would faint."),
            MV(who['MILA'], ['turn_right', {'jump': [0, 0]}]),
            P('MILA', 'happy', "Shut up and grab a bowl, city boy! Gran's stew beats spreadsheets every single time!"),
        ],
        'quiet_vigil': [
            TURN(who['ROMAN'], 'face_player'),
            P('ROMAN', 'serious', "You took Harlan's ledger instead of walking off. Half the Council already hates your audits."),
            P('ROMAN', 'smug', "Good. Means you're cutting the right valves. Call me if Magnus tries rewiring a breaker."),
            TURN(who['JUNO'], 'face_player'),
            P('JUNO', 'sad', "I'm sending root-readings from Verdance every fortnight. Don't drown yourself in ink up there."),
            TURN(who['MILA'], 'face_player'),
            P('MILA', 'neutral', "Sled-run's open anytime you need cold air, Champion. Gran saved your bunk by the stove."),
            TURN(who['TESSA'], 'face_player'),
            IF(ALONE, door, [P('TESSA', 'serious', "Ferry boards in ten. You took the watch so we stayed free—just don't turn into Orin.")]),
            MV(who['REID'], ['face_player', {'jump': [0, 0]}]),
            P('REID', 'happy', "Hey—if you ever get stiff behind a desk, I'll kick the door in and drag you down to the docks."),
        ],
    }
    # At line 345 in good[], show only Roman & Tessa when empty_ring?, else all 5 friends:
    show_pier_cast = IF('Prismfall::EarnedEnding.empty_ring?',
        [S('e = pfm_event("%s"); e.opacity = 255 if e' % FIVE[k][0]) for k in ('ROMAN', 'TESSA')],
        [S('e = pfm_event("%s"); e.opacity = 255 if e' % v[0]) for v in FIVE.values()])
    # At line 348 in good[], dispatch empty_ring_pier vs lines:
    pier_dialogue = IF('Prismfall::EarnedEnding.empty_ring?', empty_ring_pier,
        [IF('%s == :%s' % (EP, k), v) for k, v in lines.items()])
```

#### Ruin (`4A` — The Hollow Jewel) Empty Pier Epilogue (`100`, replaces `empty` at lines 352–356)
- **Staging (zero narration):** Add `look('RB Solis (epilogue)', (35, 56), 'SOLIS', 'up')` to the returned event list at line 361. All other town NPCs stay hidden; BGM/BGS stopped; gray noon tone `[-30, -34, -10, 170, 40]`. A Wingull cries once and bolts; a lane door clicks shut; Dr. Solis closes her telemetry log and boards the last ferry out, leaving `\PN` alone on empty boards.

```python
    empty = [
        S('$game_map.events.each_value { |e| e.opacity = 0 if !e.character_name.to_s.empty? }; pbBGMStop; pbBGSStop'),
        S('e = pfm_event("RB Solis (epilogue)"); e.opacity = 255 if e'),
        {'tone': [-30, -34, -10, 170, 40]}, S('PrismfallStaging.black = false'), {'wait': 40},
        SE('Cries/WINGULL'), {'wait': 20}, SE('Door close'), {'wait': 18},
        N('Shuttered Door', "...Come back inside, Mina. Don't look out the window. Just stay behind the table."),
        MV('player', ['turn_down']), {'wait': 14},
        P('SOLIS', 'neutral', "Zero seismic drift. Zero wild calls across the bay. Even the tall grass stopped stirring."),
        P('SOLIS', 'serious', "You broke every Warden, every friend you brought off this boat, and Arceus itself."),
        P('SOLIS', 'deadpan', "My dataset is complete. Enjoy your quiet pier, Champion. I'm taking the last ferry out."),
        MV('RB Solis (epilogue)', ['through_on', 'down 3', {'opacity': 0}]),
        SE('Ferry Foghorn'), {'wait': 44},
        MV('player', ['turn_left', 'wait 20', 'turn_right', 'wait 20', 'turn_up', 'wait 26']),
        MV('player', [{'speed': 2}, 'up 3', 'wait 30', 'turn_down', 'wait 36']),
        *BLACK, ROADS, S('pfm_set(:rb_epilogue, nil); $game_map.need_refresh = true'),
        {'transfer': {'map': 491, 'x': 12, 'y': 9, 'dir': 'down'}}, *FADEIN, S('PrismfallStaging.black = false'),
    ]
```

---

## SECTION E — TARGETED EMOTIONAL-IMPACT & SPARING PROFANITY PASS (REUBEN REQUEST #5)

### Voice Stratification & Budget Rules

- **NEVER swear (0 total):** Orin Vey, Celestine, Ilsa, Ysolde, Gran, Prof. Larch.
- **Clinical (1 slipped `"Damn it"` total):** Dr. Solis — strictly when Magnus blows her Ch20 secondary bypass.
- **Rare dry mild edge (`damn`, `hell`, `bastard`, `crap`):** Harlan (1), Roman (1), Ilana (0), Hollis (0), Brann (0).
- **Earthy / hot-blooded (`hell`, `damn`, `shit`, `ass`, `bastard`, `bullshit`):** Tessa, Reid, Vex, Astrid, Rook, Maren, Mila *(rare — strictly 2 peaks: Frostwick storm Ch10 & Vex roof Ch11)*.
- **Peak-crisis heavy drops (2 total in the entire 20-chapter game — max 1 per playthrough!):**
  1. **Canon Warfront peak:** Captain Astrid in Ch18 (`story_reboot_ch18.py:290`) — stopping two armies on glassified sand.
  2. **Ruin Betrayal peak:** Tessa in Ch16 (`story_reboot_ch16.py:197`) — standing across the Underveil arch from her corrupted friend.
- **Bonus cleanup:** 10 of these 20 surgical upgrades ALSO fix existing `> 95`-character lines from `tools/audit/line_length_old.txt` (`PF-56`).

### 20 Surgical Before -> After Upgrades (Verified Against Live Files & Line Numbers)

| # | File & Line | Speaker (`expr`) | Before (Live Built Line) | After (`<= 95` Chars, Ready to Wire) |
|---|---|---|---|---|
| 1 | `mapgen/layouts/story_reboot_ch2.py:273` | `TESSA` (`angry`) | `"Hey! Turn those cages off! You're half-cooking every wild Pokémon in these woods!"` | `"Hey! Kill those damn cages! You're frying every wild Pokémon in these woods!"` |
| 2 | `mapgen/layouts/story_reboot_ch4.py:138` | `ROOK` (`angry`) | `"Everybody off the tram tracks! Someone just tripped the deep-vault breakers under the Spire!"` | `"Off the tram tracks! Some bastard just blew the deep-vault breakers under the Spire!"` |
| 3 | `mapgen/layouts/story_reboot_ch4.py:285` | `REID` (`angry`) | `"Don't—you don't just walk out with—"` | `"Damn it—stop! You don't just walk out of here with our power—!"` |
| 4 | `mapgen/layouts/story_reboot_ch5.py:161` | `TESSA` (`angry`) | `"You can't rip the climate anchors out of seven living kingdoms and call it rescue!"` | `"Don't feed me that bullshit! You can't gut seven living towns and call it rescue!"` |
| 5 | `mapgen/layouts/story_reboot_ch6.py:168` | `MAREN` (`angry`) | `"And my crews can't eat polite promises, doc! Lock stays on the lift till they blink!"` | `"My crews can't eat Crownhaven's crap, doc! Chains stay on the lift till they blink!"` |
| 6 | `mapgen/layouts/story_reboot_ch7.py:145` | `REID` (`angry`) | `"Keep my name out of your mouth and send 'em out!"` | `"Shut the hell up about Lumen and send your team out already!"` |
| 7 | `mapgen/layouts/story_reboot_ch8.py:116` | `TESSA` (`angry`) | `"And Reid crossed over WITH her?! What is WRONG with you, \PN?!"` | `"And Reid walked off WITH her?! What the hell is wrong with you, \PN?!"` |
| 8 | `mapgen/layouts/story_reboot_ch9.py:46` | `ROOK` (`angry`) | `"Called a dawn quorum while half the outer delegates were still on the sleepers. Didn't even let them vote!"` | `"Pulled a dawn quorum while the outer trains were still rolling. Rigged the whole damn vote!"` |
| 9 | `mapgen/layouts/story_reboot_ch10.py:59` | `TESSA` (`angry`) | `"Then you signed Saltmere over to Crownhaven, and Mirefen after it, whenever it got ugly!"` | `"You sold out Saltmere and Mirefen the second it got ugly! I'm done covering your ass!"` |
| 10 | `mapgen/layouts/story_reboot_ch10.py:79` | `ASTRID` (`angry`) | `"Funny how every Crownhaven 'inspection' leaves an outer town emptier and your glass vaults heavier!"` | `"Funny how every Crownhaven 'inspection' guts an outer town to fat-stack your damn vaults!"` |
| 11 | `mapgen/layouts/story_reboot_ch10.py:185` | `MILA` (`panic`) | `"Gran won't leave the waystation! She keeps that stove lit for lost travellers—she'll never evacuate in time!"` | `"Damn it, Gran won't leave that stove! That storm's going to bury Frostwick alive!"` |
| 12 | `mapgen/layouts/story_reboot_ch11.py:186` | `MILA` (`angry`) | `"Get your greasy hands off that switchboard, Vex! I didn't hike out of a whiteout to watch you mute seven kingdoms!"` | `"Get your hands off that relay, you bastard! I didn't climb a whiteout to get muted!"` |
| 13 | `mapgen/layouts/story_reboot_ch12.py:85` | `HARLAN` (`angry`) | `"So your cure is draining outer towns, waking sea gods under Lake Rime, and locking us in a cage?!"` | `"Draining outer towns, waking Kyogre under Lake Rime—that's your damn cure, Orin?!"` |
| 14 | `mapgen/layouts/story_reboot_ch13.py:255` | `REID` (`angry`) | `"Ninety seconds?! Look at the ceiling struts—they're bending!"` | `"Ninety seconds?! Look up, Ilana—the damn struts are bending over those kids' heads!"` |
| 15 | `mapgen/layouts/story_reboot_ch15.py:161` | `ROMAN` (`serious`) | `"And more than that—I despise sloppy math. Anyone writing off three housing blocks as 'thermal margin' is a hack."` | `"Worse, it's sloppy math. Calling three housing blocks 'thermal margin' is damn hackwork."` |
| 16 | `mapgen/layouts/story_reboot_ch16.py:197` | `TESSA` (`angry`) | `"Save your breath, Reid! Look at their eyes—they stopped listening back in Lucent!"` | `"Save your breath, Reid! Look at their eyes—they don't give a fuck who we were anymore!"` |
| 17 | `mapgen/layouts/story_reboot_ch16.py:289` | `VEX` (`angry`) | `"Stay back, both of you! I know how Orin's math works—there's no chair at his table for a street fixer!"` | `"Back off! I know how Orin's shit ends—no street fixer gets a chair once the kiln fires!"` |
| 18 | `mapgen/layouts/story_reboot_ch18.py:290` | `ASTRID` (`angry`) | `"You and I aren't bleeding our people in the sleet just to keep Orin's Crucible fed!"` | `"I'm not bleeding Isenmar kids in this fucking sleet just to feed Orin's Crucible!"` |
| 19 | `mapgen/layouts/story_reboot_ch20.py:99` | `SOLIS` (`shocked`) | `"What?! Who cut the Cogsworth secondary bypass?! My thermal ceiling just halved!"` | `"Damn it—who cut the Cogsworth secondary bypass?! My thermal ceiling just halved!"` |
| 20 | `mapgen/layouts/story_reboot_ch20.py:210` | `REID` (`sad`) | `"I gave up everything chasing your shadow—and I'd still rather lose beside them than win like you!"` | `"I tore myself to hell chasing you. Still rather lose with them than win like you."` |

> **Wiring Notes:**
> - Section C.2 (`story_reboot_ch8.py:115`) and Section E#7 (`story_reboot_ch8.py:116`) sit on adjacent lines inside `let_cross` and flow directly into each other.
> - None of the 20 lines above match any `Put().at(...)` anchor inside `story_zzz_who_you_become.py` or `story_zzz_drift.py` (verified programmatically). After wiring, run `python3 -I tools/audit/line_length.py --write` to shrink `line_length_old.txt` by the 10 newly shortened lines.
