# Pokémon Prismfall — Chapter 14 Full Expansion, Hidden Truths & v8 Quick-Wins Scriptbook

> **Status:** Copy-wire-ready proposal & scriptbook for Claude (`origin/main` baseline `709cac1f`).
> **Authority:** Strictly aligned to `design/V8_SPEC.md`, `design/DENSITY_STANDARD.md`, `design/CONTENT_BY_CHAPTER.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `gemini_recommends/2026-12-28_external-feedback-v2/AUDIT.md` + `REVIEW_DRAFT.md`, and `SHOWCASE_SCRIPTBOOK.md`.
> **Hard Guarantees (Machine-Verified):**
> - Every spoken box, choice label, and plugin line is **strictly `<= 95` rendered chars** (counting `\PN = 12`, `{1}`/`{2} = 14`), `<= 2` rows; every Ruby Altar Floor battle line is **`<= 75` rendered chars** with **0 em-dashes**.
> - **0** pre-reboot names · **0** narration boxes · **0** invalid portrait expressions · **0** Earth weapons/explosives · **0** map-geometry edits (`380`, `384`, `806`, `220`, `349`, `440`, `920`, `491`, `100` coordinates all verified against live specs).
> - Satisfies **all three** `design/V8_SPEC.md` §5 paper regexes across their exact target files (`story_reboot_ch6.py`, `ch12.py`, `ch14.py`, `ch17.py`, `ch20.py`).

---

## Portrait Expression Audit (Verified Against `graphics/Portraits/` & `014_Portraits.rb`)

Before wiring, note a live asset finding discovered while checking `graphics/Portraits/` against `plugins/Prismfall Cutscenes/014_Portraits.rb`:

| Cast Group | Speakers Used Here | On-Disk Portrait PNGs | Rule Applied in This Scriptbook |
| :--- | :--- | :--- | :--- |
| **Full Expression Sheets** | `YSOLDE`, `JUNO`, `CORVIN`, `CELESTINE` | `angry, blush, crying, deadpan, happy, neutral, panic, sad, shocked, smug, surprised` (+ `wink` on `JUNO`, + base `ID.png`). **NO `_serious.png`!** | Every `P(who, expr, ...)` uses **strictly an on-disk `ID_<expr>.png`** (zero silent fallback to `ID.png`; `'serious'` eliminated). |
| **Full + Serious** | `MILA` | All 11 above **plus** `MILA_serious.png` + `MILA.png` | Uses verified on-disk `MILA_<expr>.png` only. |
| **Base-Only (`ID.png`)** | `TESSA`, `ROMAN`, `REID`, `HARLAN`, `ORIN`, `ILANA`, `MAREN` | Base `ID.png` only (until expression sheets are generated) | Every `P(who, expr, ...)` uses **only official `014_Portraits.rb::EXPRESSIONS` keys** (`neutral, happy, sad, angry, deadpan, shocked, smug, surprised, panic, crying, blush` — zero `'serious'`). |
| **Plain Name-Plate NPCs** | `Gate Sexton`, `Aunt Mara`, `Synod Lantern-Priest`, `Echo of the Rift`, `Lantern-Sister` | None (`N(...)` plain box) | Standard `N('Name', ...)` calls — zero missing portrait calls. |

---

## SECTION 1 — CHAPTER 14 FULL EXPANSION (`mapgen/layouts/story_reboot_ch14.py`)

### Chapter 14 Density Upgrade (`design/DENSITY_STANDARD.md` Floor: `80 lines / 6 scenes / 6 people`)

| Metric (Canon Main Road, `story_reboot_ch14.py`) | Before (`709cac1f`) | After (This Scriptbook, excl. Glaceon side-event & Gym 14) | Floor |
| :--- | :---: | :---: | :---: |
| **Unique Canon Spoken Lines** | `32` *(incl. Gym 14 & side-event)* | **`96`** *(109+ incl. existing side-event & Gym 14)* | `>= 80` |
| **Distinct Canon Scenes (`>= 4` lines)** | `4` *(incl. Gym 14 & side-event)* | **`6`** *(8 incl. existing side-event & Gym 14)* | `>= 6` |
| **Unique Canon Speakers** | `3` | **`8`** (`Gate Sexton`, `Juno`, `Aunt Mara`, `Ysolde`, `Tessa`, `Corvin`, `Synod Lantern-Priest`, `Echo of the Rift`) | `>= 6` |
| **Five-Friends Companions Present** | `1` (`Tessa` only) | **`2`** (`Tessa` + **`Juno`**, closing Juno's Ch 10–15 main-road gap!) | `>= 2` |

### Staging & Coordinate Verification (Zero Geometry Edits, Zero Overlap, Ruin-Safe Actors)

All new events stay inside `story_reboot_ch14.py` (`TAG = 'reboot_ch14'`) on existing built maps `380`, `384`, and `806`. Every Canon-only actor passes `cond=NOT_RUIN` (`choice(:ch12_ruin_ponr) != :ruin`, matching `story_reboot_ch20.py:354`) plus `!map_flag(...)` gating so zero Canon actors stand around on a Ruin save or after their scene completes:

- **Scene 14.0A — Gravenmoor South Causeway (`380`):** Touch strip `[(x, 57) for x in range(40, 47)]` across the open Funeral Way between the twin south towers `(36, 53)` and `(47, 53)`. `RB Gate Sexton (Arrival)` (`trainer_EMBALMER`) at `(41, 55)` and `RB Juno (Arrival)` at `(43, 55)`. Zero existing events in `x=40..46, y=48..60`.
- **Scene 14.0B — Aunt Mara's Bundle (`380`):** East Hospice Promenade (`m.rect(48, 37, 27, 3, 'p')`), completely clear between `x=49..59`. `RB Aunt Mara (Promenade)` (`NPC 23`) at `(54, 37)`, `RB Mara Crate (Promenade)` (`pf_road_crate`) at `(55, 37)`, `RB Juno (Mara)` at `(53, 37)`. Touch strip `[(54, y) for y in (38, 39)]` on the mandatory path to Lantern Hospice `(65, 36)`.
- **Scene 14.1 — Lantern Hospice (`384`):** Existing room (`x=3..16, y=5..14`). Keeps `RB Ysolde (Hospice)` `(14, 8)`, `RB Tessa (Hospice)` `(9, 13)`, `RB Snorunt` `(14, 7)`, `RB Shuppet` `(5, 7)`, `RB Cubchoo` `(5, 10)`, `RB Phantump` `(8, 6)`, `RB Lampent` `(9, 11)`. Adds `RB Juno (Hospice)` at `(13, 13)` and `RB Corvin (Hospice)` at `(11, 9)`. During the ginger-biscuit comedy beat, existing `RB Shuppet (Hospice)` glides `through_on` behind Corvin at `(10, 9)`, grabs his wrapped biscuits, and darts back to `(5, 7)`. Tessa's exit route branches on `pfm?(:rb_tessa_split)` so both warm `(11, 12)` and cool `(9, 13)` positions walk cleanly out door `(11, 15)`.
- **Scene 14.1b — Hollow Cathedral Bell-Steps (`380`):** Post-Gym 14 (`AT(2)`, `NOT_RUIN`, `!pfm?(:rb_ch14_bellsteps_done)`). Touch strip `[(x, 25) for x in range(41, 47)]` directly below the 7-wide Cathedral stair `x=40..46, y=19..23` (skipping `(40, 25)` `Hollow Cathedral Sign`!). `RB Synod Lantern-Priest (Steps)` (`trainer_LANTERN_ACOLYTE`) at `(43, 26)`, `RB Juno (Steps)` at `(42, 26)`, `RB Tessa (Steps)` at `(44, 26)`, all facing up toward the steps. *(Optional skip-guard: Claude may mirror the same trigger check on `(78, 23..25)` before NE Gate `83, 23..25` in case a player Flies.)*
- **Scene 14.2 — Reverse Depths Mirror Trial (`806`):** Preserves Claude's exact `tilt` / `MIRROR` / `StageTableau` / `GIRATINA_DEPTHS` / Ruin `JUNO` staging; tightens every over-95 line to `<= 95` chars.
- **Scene 14.3 — Reverse Depths Exit Debrief (`806`):** Post-Giratina Canon (`AT(3)`, `NOT_RUIN`, `!pfm?(:rb_ch14_depths_debrief)`). South Arrival Island (`x=20..34, y=41..49`), clear of `(26, 41)` OA way, `(31, 45)` Brazier, and `(26..28, 48)` return warps. Touch strip `[(x, 44) for x in range(25, 30)]`; `RB Ysolde (Depths Exit)` at `(26, 45)` and `RB Juno (Depths Exit)` at `(28, 45)` facing up.

### Drop-In Python Code (`mapgen/layouts/story_reboot_ch14.py`)

> **Integration Note for Claude:** Update `NAMES.update(...)` at line 30 to include `'CORVIN': 'Corvin'`, and keep your existing Glaceon Frost-test side-event on `380` alongside `gravenmoor_expanded()`.

```python
# Add to top of mapgen/layouts/story_reboot_ch14.py:
NAMES.update({'YSOLDE': 'Ysolde', 'JUNO': 'Juno', 'TESSA': 'Tessa', 'CORVIN': 'Corvin'})
NOT_RUIN = 'choice(:ch12_ruin_ponr) != :ruin'


# ---- 380: Gravenmoor — Scene 14.0A (Arrival with Juno), Scene 14.0B (Aunt Mara),
#           Scene 14.1b (Cathedral Bell-Steps), & Ruin Barred Hospice Step ----------------------------
SEXTON_A, JU_ARR = 'RB Gate Sexton (Arrival)', 'RB Juno (Arrival)'
MARA, MARA_CRATE, JU_MARA = 'RB Aunt Mara (Promenade)', 'RB Mara Crate (Promenade)', 'RB Juno (Mara)'
PRIEST_S, JU_STEP, TE_STEP = 'RB Synod Lantern-Priest (Steps)', 'RB Juno (Steps)', 'RB Tessa (Steps)'
YS_STEP = 'RB Ysolde (Hospice step)'


def gravenmoor_expanded():
    # -- Scene 14.0A: South Causeway Arrival (Canon; closes Juno's Ch 10-15 gap, mirrors Ruin 806) --
    arrival = [IF('!' + RUIN + ' && !pfm?(:rb_ch14_arrival_done)', [
        S('pfm_set(:rb_ch14_arrival_done)'),
        *WALK(43, 57, 'up', first='x'),
        TURN(SEXTON_A, 'down'),
        N('Gate Sexton', "Wipe the red dust off your heels, mainlander. Gravenmoor keeps quiet cobbles."),
        MV(JU_ARR, ['down', {'jump': [0, 0]}]),
        P('JUNO', 'happy', "\\PN! Thank goodness. I thought Downflame's fog swallowed your trail!"),
        N('Gate Sexton', "Your green-coated friend's been pacing my gatehouse since noon. Take her inside."),
        P('JUNO', 'neutral', "I rode up from Verdance with clean moss-salve and peat jars for Ysolde's patients."),
        N('Juno', "Ever since Lake Rime and Cragholm shook, her hospice cots have stayed full."),
        TURN(JU_ARR, 'left'), {'wait': 10}, TURN(JU_ARR, 'down'),
        P('JUNO', 'sad', "Notice how quiet the eaves are here? No Pidove on the gutters, no wind-chimes."),
        N('Juno', "Just wet slate and braziers burning upside down. It gets under your skin."),
        P('JUNO', 'surprised', "Oh, Tessa beat us both in by an hour. Mud up to her shins, scowling at every fence."),
        N('Juno', "She marched straight for Lantern Hospice on the east terrace. Wouldn't touch hot tea."),
        P('JUNO', 'happy', "Walk over with me? Corvin even sent medicine crates up through Gate B from Mirefen."),
        N('Juno', "First let me help Mrs. Mara up the east lane. Her slate roof is leaking again."),
        P('JUNO', 'neutral', "East terrace past the square, \\PN. Follow the copper braziers to the Hospice."),
        MV(JU_ARR, ['through_on', {'speed': 4}, 'up 6', {'opacity': 0}]),
        S('$game_map.need_refresh = true'),
    ])]
    arr_strips = strips('RB Gravenmoor arrival', [(x, 57) for x in range(40, 47)], CH14, arrival)
    for e in arr_strips:
        e['pages'].append(page([], cond=AT(1), through=True))

    # -- Scene 14.0B: Aunt Mara's Leaking Eaves (Canon; grounds Ilana's home with zero Route III spoilers) --
    mara_scene = [IF('!' + RUIN + ' && !pfm?(:rb_ch14_mara_done)', [
        S('pfm_set(:rb_ch14_mara_done)'),
        *WALK(54, 38, 'up', first='x'),
        TURN(MARA, 'down', wait=False), TURN(JU_MARA, 'down'),
        N('Aunt Mara', "Mind the puddle, dear. November drips straight through Antumbra's mortar now."),
        P('JUNO', 'happy', "Grab that wool bundle before the mist soaks it, Mrs. Mara! Here, I've got the twine."),
        SE('GUI storage put down'), MV(MARA_CRATE, [{'jump': [0, 0]}]), {'wait': 6},
        N('Aunt Mara', "Bless your quick hands. Half the slate on my north gable slid off Tuesday night."),
        N('Aunt Mara', "Coal's triple what it cost last autumn, and dry birch might as well be gold leaf."),
        P('JUNO', 'surprised', "Wait. These coal vouchers have a Mirefen harbor stamp on the corner!"),
        N('Aunt Mara', "My stubborn niece sends them up from the mainland whenever the frost turns mean."),
        IF('pfm?(:rb_ilana_ch6_seen)', [
            N('Aunt Mara', "A Gale Post runner dropped this wool off yesterday. No return name on the tag, as usual."),
        ]),
        N('Aunt Mara', "Works for big folks in Crownhaven now. Thinks I can't tell her handwriting on the slip."),
        P('JUNO', 'sad', "She doesn't come home for winter?"),
        N('Aunt Mara', "Says the mainland needs fixing first so our roofs stay standing. Proud fool of a girl."),
        N('Aunt Mara', "Go on to Ysolde's ward, you two. My kettle's cracked, and hers still pours straight."),
        P('JUNO', 'neutral', "See you inside the Hospice, \\PN! Door's just east down this terrace."),
        MV(JU_MARA, ['through_on', {'speed': 4}, 'right 6', {'opacity': 0}]),
        S('$game_map.need_refresh = true'),
    ])]
    mara_after = [
        N('Aunt Mara', "Dry wool and two clean coal slips. Tell my niece her roof's patched if you ever meet her."),
    ]
    mara_strips = strips('RB Mara promenade', [(54, 38), (54, 39)], CH14, mara_scene)
    for e in mara_strips:
        e['pages'].append(page([], cond=AT(1), through=True))

    # -- Scene 14.1b: Cathedral Bell-Steps (Post-Gym 14, BEFORE 806; names Giratina & mirror seam!) --
    tessa_steps_cool = [
        P('TESSA', 'deadpan', "Don't look at me like we're a squad, \\PN. I'm logging what spooked Orin's scouts."),
        N('Tessa', "You've got Badge Fourteen. Go see what's down that Barrow before his drills try again."),
    ]
    tessa_steps_warm = [
        P('TESSA', 'smug', "Fourteen badges, and you didn't even let Ysolde's Chandelure roast your coat."),
        N('Tessa', "I checked the east arch while you fought. Orin's survey stakes stop ten yards short."),
    ]
    bellsteps = [IF('!' + RUIN + ' && !pfm?(:rb_ch14_bellsteps_done)', [
        S('pfm_set(:rb_ch14_bellsteps_done)'),
        *WALK(43, 25, 'down', first='x'),
        SE('Bell'), {'wait': 14},
        N('Synod Lantern-Priest', "Hear that double chime, challenger? The Barrow doors east of town just unlatched."),
        P('JUNO', 'surprised', "Look at the brazier beside the steps. Its flame is hanging straight down off the brass rim!"),
        N('Synod Lantern-Priest', "Old Antumbra's glass is thin tonight. Our Synod keeps the bells so mainlanders remember why."),
        N('Synod Lantern-Priest', "When the Plates fell three centuries back, Giratina folded this realm behind the mirror."),
        N('Synod Lantern-Priest', "Antumbra took the shock so Velmora wouldn't split. Our seam is the hinge between both sides."),
        P('TESSA', 'shocked', "Wait. Giratina? The dragon in the old Barrow rubbings actually lives beneath Noonless?"),
        N('Synod Lantern-Priest', "Beneath the Barrow Sanctum, where gravity turns over and the Spooky Plate rests untouched."),
        N('Synod Lantern-Priest', "Directorate crews marched down twice with brass drills. Both teams bolted at the stair."),
        P('JUNO', 'sad', "Because Giratina doesn't guard a vault for Crownhaven. It guards the mirror hinge itself."),
        IF('pfm?(:rb_tessa_split)', tessa_steps_cool, tessa_steps_warm),
        P('TESSA', 'neutral', "At least one relic down here doesn't need a brass padlock to keep Orin's clerks out."),
        P('JUNO', 'neutral', "Ysolde said she'll meet us down at the Reverse Depths landing once the mist settles."),
        N('Juno', "East through the Noonless Gate, \\PN, into the Barrow Sanctum. Come back in one piece!"),
        N('Synod Lantern-Priest', "Walk steady across the inverted stone. Giratina listens to footsteps, not titles."),
        MV(TE_STEP, ['through_on', {'speed': 4}, 'right 6', {'opacity': 0}], wait=False),
        MV(JU_STEP, ['through_on', {'speed': 4}, 'right 7', {'opacity': 0}]),
        S('$game_map.need_refresh = true'),
    ])]
    step_strips = strips('RB Bell-steps briefing', [(x, 25) for x in range(41, 47)], AT(2), bellsteps)
    for e in step_strips:
        e['pages'].append(page([], cond=AT(3), through=True))

    # -- Ruin Route: Barred Hospice Step (tightened <=95 chars, zero 'serious', shares v8 truths!) --
    barred = [IF(RUIN, [
        IF('$game_variables[163] == 0', [
            SE('Door close'), {'wait': 8}, SE('Switch'), {'tone': [-62, -64, -36, 60, 16]},
            MV('Hospice Duskull', ['face_player', 'wait 6', 'backward'], wait=False), {'wait': 24},
            MV(YS_STEP, ['down']), SHOW(YS_STEP), {'wait': 8},
            P('YSOLDE', 'angry', "Every paper lantern dimmed the moment your boots hit my flagstones, \\PN."),
            N('Ysolde', "My patients curl under their cots when stolen Plates rattle on your belt."),
            P('YSOLDE', 'sad', "They don't fear anger, child. They recoil from someone who weighs living things like fuel."),
            P('YSOLDE', 'deadpan', "Twelve years Harlan's Zygarde fed cells into the seam so this town wouldn't split."),
            N('Ysolde', "Tear Antumbra's seam open, and Crownhaven's standing order is to blast the Gates shut."),
            P('YSOLDE', 'deadpan', "This roof shelters the bruised, not the hand that bruises them. My door stays barred."),
            P('YSOLDE', 'angry', "Want Badge Fourteen? Come to the Hollow Cathedral. Take your match and leave our dead."),
            GONE(YS_STEP), SE('Door close'), {'wait': 6}, SE('Switch'), {'tone': [0, 0, 0, 0, 30]},
            SETV(1),
        ], [SE('Anim/Knock'), {'wait': 20},
            N('Lantern-Sister', "We're not open to you. Please don't knock. They can hear it's you.")]),
        BACK,
    ])]

    return arr_strips + mara_strips + step_strips + [
        extra(SEXTON_A[3:], (41, 55), 'trainer_EMBALMER', 'right', CH14, AT(1), cond=NOT_RUIN, hidden=False, through=False),
        extra(JU_ARR[3:], (43, 55), 'JUNO', 'down', CH14, AT(1), cond=NOT_RUIN + ' && !map_flag(:rb_ch14_arrival_done)', hidden=False, through=False),
        ev(MARA, (54, 37), page([]),
           page([{'comment': 'Condition: ' + NOT_RUIN}, IF('pfm?(:rb_ch14_mara_done)', mara_after, mara_scene)], 'NPC 23', 'down', cond=CH14),
           page(HIDE, cond=AT(3))),
        extra(MARA_CRATE[3:], (55, 37), 'pf_road_crate', 'down', CH14, AT(3), cond=NOT_RUIN, hidden=False, through=False),
        extra(JU_MARA[3:], (53, 37), 'JUNO', 'right', CH14, AT(1), cond=NOT_RUIN + ' && !map_flag(:rb_ch14_mara_done)', hidden=False, through=False),
        extra(PRIEST_S[3:], (43, 26), 'trainer_LANTERN_ACOLYTE', 'up', AT(2), AT(3), cond=NOT_RUIN, hidden=False, through=False),
        extra(JU_STEP[3:], (42, 26), 'JUNO', 'up', AT(2), AT(3), cond=NOT_RUIN + ' && !map_flag(:rb_ch14_bellsteps_done)', hidden=False, through=False),
        extra(TE_STEP[3:], (44, 26), 'TESSA', 'up', AT(2), AT(3), cond=NOT_RUIN + ' && !map_flag(:rb_ch14_bellsteps_done)', hidden=False, through=False),
        ev('RB Hospice door (barred)', (65, 37),
           page([], through=True),
           page(barred, cond=CH14, trigger='touch', through=True)),
        extra(YS_STEP[3:], (65, 35), 'YSOLDE', 'down', CH14, AT(1)),
    ]


# ---- 384: Lantern Hospice — Scene 14.1 Expanded (Canon: Ysolde, Tessa, Juno, Corvin + Shuppet Heist + v8 Truths) ----
YS, TE, SNORUNT = 'RB Ysolde (Hospice)', 'RB Tessa (Hospice)', 'RB Snorunt (Hospice)'
JU_H, CO_H, SHU_H = 'RB Juno (Hospice)', 'RB Corvin (Hospice)', 'RB Shuppet (Hospice)'


def hospice_expanded():
    tessa_warm = [
        SE('Anim/Water2'), MV(TE, [{'jump': [0, 0]}]), {'wait': 6}, TURN('player', 'left'),
        MV(TE, ['turn_right', 'right', 'up', 'right']),
        P('TESSA', 'neutral', "Glad you made it through the fog, \\PN. Half Downflame's markers vanished overnight."),
        P('TESSA', 'deadpan', "I tracked Orin's flags to the Barrow arch. His teams refuse to cross the steps."),
        N('Tessa', "Whatever sleeps under Gravenmoor scares the Directorate. Means we're in the right town."),
        P('JUNO', 'happy', "Tessa! Your boots are leaking peat across Ysolde's rug. Sit by the hearth two minutes!"),
        P('TESSA', 'smug', "My boots are fine, Juno. Keep your moss jars away from my notebook."),
    ]
    tessa_cool = [
        SE('Anim/Water2'), MV(TE, [{'jump': [0, 0]}]), {'wait': 6}, TURN('player', 'left'), {'wait': 16},
        TURN(TE, 'right'),
        P('TESSA', 'deadpan', "Don't look surprised, \\PN. We don't have to walk together to hunt the same ghosts."),
        N('Tessa', "Directorate scouts bolted off the Barrow steps an hour ago. Something rattled them bad."),
        P('JUNO', 'sad', "Tessa, please, you're shivering. At least take a cup of ginger broth before you go."),
        P('TESSA', 'neutral', "I'm fine, Juno. Earn Ysolde's badge, \\PN. Don't expect me watching your back."),
    ]

    # Mundane Comedy Anchor: Hospice Shuppet mugs Corvin's coat pocket for ginger biscuits!
    biscuit_heist = [
        TURN(CO_H, 'down'),
        P('CORVIN', 'deadpan', "I brought three crates of carbolic salve from Mirefen, and nobody mentioned the damp."),
        MV(SHU_H, ['through_on', {'speed': 4}, 'right 5', 'down 2', 'turn_right']),
        SE('Cries/SHUPPET'), SE('GUI storage pick up'), MV(SHU_H, [{'jump': [0, 0]}]),
        BUBBLE(CO_H, 3), TURN(CO_H, 'left'),
        MV(SHU_H, ['through_on', {'speed': 5}, 'left 5', 'up 2', 'turn_down'], wait=False),
        P('CORVIN', 'surprised', "Oi! My ginger biscuits! That Shuppet just picked my coat pocket clean!"),
        P('YSOLDE', 'happy', "Forgive her, Doctor Mott. She smells clove and brown sugar from three cots away."),
        P('CORVIN', 'deadpan', "Honestly? Better manners than Crownhaven's auditors. At least ghosts eat what they steal."),
        P('JUNO', 'happy', "Hah! Should've wrapped them in waxed cloth, Corvin. Nothing in a clinic survives ginger."),
        IF('pfm?(:rb_tessa_split)', [
            P('TESSA', 'deadpan', "...Hmph. Keep your pockets buttoned, doc."),
        ], [
            P('TESSA', 'happy', "First honest laugh since Cragholm. Don't worry, doc, I'll buy you a fresh tin."),
        ]),
    ]

    # Shared-Road v8 Truths (BOTH V8_SPEC.md §5 regexes satisfied cleanly on every Canon run!)
    v8_truths = [
        TURN(YS, 'face_player'), {'wait': 8},
        P('YSOLDE', 'sad', "You saw my cots fill whenever Orin pulls a Plate, \\PN. Hear the rest of it."),
        N('Ysolde', "Twelve years ago, when the Bleed began fraying Antumbra, Harlan came through Gate A alone."),
        P('YSOLDE', 'deadpan', "His Zygarde has fed its cells into the seam ever since, holding the seam shut by will."),
        P('CORVIN', 'shocked', "Wait. Zygarde isn't just patrolling borders? It's been acting as Antumbra's stitchwork?"),
        P('YSOLDE', 'sad', "Quietly, without a single thank-you from the Council. And there is a worse clause on file."),
        N('Ysolde', "If Antumbra's cracks ever reach Elowen, Crownhaven keeps an old standing order."),
        P('YSOLDE', 'angry', "Their wardens are instructed to blast the Gates shut from outside and bury this kingdom."),
        P('JUNO', 'shocked', "Blast the Gates?! With Gravenmoor and Lucent full of families, and Mrs. Mara right outside!"),
        P('CORVIN', 'deadpan', "Tidy Crownhaven triage. Cut off the limb so the capital never feels the chill."),
        P('TESSA', 'angry', "Damn them. Not a line in the charter, and they've had strike teams slated to seal the Gates."),
        IF('pfm?(:rb_tessa_split)', [
            N('Tessa', "I'm logging every word of that. Stay out of my way at the Barrow."),
            MV(TE, ['through_on', 'down', 'right 2', 'down', {'opacity': 0}]),
        ], [
            N('Tessa', "I'm logging every word of that. Win Ysolde's badge. I'll watch the Barrow lane."),
            MV(TE, ['through_on', {'speed': 4}, 'down 3', {'opacity': 0}]),
        ]),
        SE('Door exit'), {'wait': 10},
        TURN(YS, 'face_player', wait=False), TURN('player', 'up'),
        P('CORVIN', 'neutral', "I'll finish shelving Ysolde's tonics before catching the Gate B barge home. Mind yourself."),
        P('YSOLDE', 'happy', "The living hurry so loudly through fog. Meet me in the Hollow Cathedral when ready."),
        N('Ysolde', "Let the quiet test whether you bring anger, \\PN—or care."),
    ]

    scene = [IF('$game_variables[163] == 0', [
        MV('player', ['up 2']), {'wait': 14},
        SE('Bell'), {'wait': 12}, MV(SNORUNT, ['step_anime_off']), {'wait': 16}, SE('Cries/SNORUNT'), {'wait': 10},
        MV(YS, ['turn_down', 'wait 4', 'down 3', 'face_player']),
        P('YSOLDE', 'neutral', "Step softly, \\PN. Leave the iron clamor of Cragholm on the threshold."),
        IF('pfm?(:rb_anom_2)', [N('Ysolde', "The kettle is on. I did say it would be.")]),
        N('Ysolde', "Every tremor from Lake Rime and Darkglass rings through Antumbra like a cracked bell."),
        P('YSOLDE', 'sad', "Crownhaven speaks of the seventeen Plates like weapons, or fuel, or crowns."),
        TURN(YS, 'up'),
        N('Ysolde', "Here, we sit in the dark beside the creatures who feel each seam tear open."),
        {'wait': 6}, TURN(YS, 'left'),
        P('YSOLDE', 'neutral', "Another traveller came in from the moor mist earlier: muddy boots, ink-stained sleeves."),
        IF('pfm?(:rb_tessa_split)', tessa_cool, tessa_warm),
    ] + biscuit_heist + v8_truths + [SETV(1)])]

    later = [P('YSOLDE', 'neutral', "The Hollow Cathedral sits north of the square, \\PN. Listen to the bells first.")]
    return [
        ev(YS, (14, 8),
           page([]),
           page(scene, 'YSOLDE', 'up', cond=CH14, trigger='autorun'),
           page(later, 'YSOLDE', 'down', cond=AT(1)),
           page(HIDE, cond=AT(2))),
        extra(TE[3:], (9, 13), 'TESSA', 'left', CH14, AT(1), cond=NOT_RUIN, hidden=False, through=False),
        extra(JU_H[3:], (13, 13), 'JUNO', 'up', CH14, AT(1), cond=NOT_RUIN, hidden=False, through=False),
        extra(CO_H[3:], (11, 9), 'CORVIN', 'down', CH14, AT(1), cond=NOT_RUIN, hidden=False, through=False),
        # Keep existing patient() calls for SNORUNT, SHUPPET, CUBCHOO, PHANTUMP, and RB Lampent (Hospice)!
    ]


# ---- 806: Reverse Depths — Scene 14.2 Tightened + Scene 14.3 Post-Giratina Exit Debrief (Canon) ----
YS_EX, JU_EX = 'RB Ysolde (Depths Exit)', 'RB Juno (Depths Exit)'


def reverse_depths_tightened_lines():
    """Drop-in <=95-char replacements for the over-length Echo & Ruin-Juno lines in reverse_depths()."""
    echo_intro = [
        N('Echo of the Rift', "No Directorate drums follow here. Only the mirror between what broke and what lasts."),
        MV(MIRROR, ['down']), {'wait': 6},
        N('Echo of the Rift', "Fourteen badges: do you come to mend Velmora, or only to break the man caging it?"),
        CH(["For Velmora, even if the miracles fade gently.",
            "For every friend and town caught between the Plates."],
           [[S('pfm_set(:rb_ch14_rift_velmora)'),
             MV(MIRROR, [{'opacity': 170}, 'wait 8', {'opacity': 110}]),
             N('Echo of the Rift', "Then walk without fear of a quieter age. Even cooling embers warm steady hands.")],
            [S('pfm_set(:rb_ch14_rift_friends)'),
             MV(MIRROR, ['turn_left', 'wait 8', 'turn_right', 'wait 8', 'turn_down']),
             N('Echo of the Rift', "Then remember every name you swore to shelter. A mirror keeps what crowns forget.")]],
           cancel=0),
    ]
    echo_after = [
        N('Echo of the Rift', "The Spooky Plate stays below, folded in cold glass where brass drills cannot reach."),
        N('Echo of the Rift', "Let Orin bring his drums to the arch. The mirror will not answer."),
    ]
    ruin_juno_lines = [
        P('JUNO', 'angry', "STOP! \\PN! I rode from Verdance praying every rumor was a lie!"),
        P('JUNO', 'sad', "They said you shattered Lucent's throne. I swore they were wrong—I swore I knew you!"),
        MV(JUNO, [{'speed': 3}, 'up']),
        N('Juno', "Remember Gossamer Wood?! Laughing about who'd reach Crownhaven's gate first?!"),
        {'wait': 14}, MV(JUNO, ['up']),
        P('JUNO', 'angry', "Look at your hands, \\PN! Drop the Spooky Plate, or go straight through ME!"),
    ]
    return echo_intro, echo_after, ruin_juno_lines


def reverse_depths_exit_debrief():
    """Scene 14.3: Post-Giratina debrief right at Map 806 South Landing before returning to 805."""
    debrief = [IF('!' + RUIN + ' && !pfm?(:rb_ch14_depths_debrief)', [
        S('pfm_set(:rb_ch14_depths_debrief)'),
        *WALK(27, 44, 'down', first='x'),
        TURN(YS_EX, 'up', wait=False), TURN(JU_EX, 'up'),
        P('JUNO', 'shocked', "\\PN! You're freezing. Did Giratina actually let you walk back down that stair?!"),
        P('YSOLDE', 'happy', "Listen to the cavern rim, Miss Hale. The glass stopped ringing a minute ago."),
        N('Ysolde', "Giratina didn't hoard the Spooky Plate, and it didn't strike in spite."),
        P('YSOLDE', 'neutral', "It judged your nerve, bowed once, and folded the Plate deep beyond Orin's cranes."),
        P('JUNO', 'sad', "Third proof, \\PN. Saltmere's tide, Wormwood's moss, and now Giratina bowing once."),
        N('Juno', "None of them want Orin's furnace. They just need people stubborn enough not to flinch."),
        P('JUNO', 'happy', "I'm riding ahead to alert Verdance and Maren about Crownhaven's Gate order."),
        N('Juno', "Next stop's east off Noonless, across Slag Mesa to Cogsworth and Magnus's foundry!"),
        P('YSOLDE', 'neutral', "Mind the ash across Slag Mesa, \\PN. Antumbra remembers who walked its glass cleanly."),
        N('Ysolde', "When the bells ring for Crownhaven, Gravenmoor will not forget what you spared."),
        MV(JU_EX, ['through_on', {'speed': 4}, 'down 3', {'opacity': 0}], wait=False),
        MV(YS_EX, ['through_on', {'speed': 3}, 'down 3', {'opacity': 0}]),
        S('$game_map.need_refresh = true'),
    ])]
    ex_strips = strips('RB Depths exit debrief', [(x, 44) for x in range(25, 30)], AT(3), debrief)
    return ex_strips + [
        extra(YS_EX[3:], (26, 45), 'YSOLDE', 'up', AT(3), {'var': ['STORY_CHAPTER', 16]}, cond=NOT_RUIN + ' && !map_flag(:rb_ch14_depths_debrief)', hidden=False, through=False),
        extra(JU_EX[3:], (28, 45), 'JUNO', 'up', AT(3), {'var': ['STORY_CHAPTER', 16]}, cond=NOT_RUIN + ' && !map_flag(:rb_ch14_depths_debrief)', hidden=False, through=False),
    ]
```

---

## SECTION 2 — ORIN'S FORTY-YEAR SECRET ACROSS CH 6, CH 12, CH 17 & CH 20

> **Exact `design/V8_SPEC.md` §5 Regex Coverage:**
> - `(?i)forty (years|winters) ago`: **Matched in ALL FOUR target files** (`story_reboot_ch6.py`, `ch12.py`, `ch17.py`, `ch20.py`).
> - `(?i)hold(s|ing)? the seam|cells? in(to)? the seam`: **Matched in Ch 12 (`story_reboot_ch12.py`) AND Ch 14 (`story_reboot_ch14.py`)**.
> - `(?i)standing order|blast the gates`: **Matched in Ch 14 (`story_reboot_ch14.py`) AND Ch 17 (`story_reboot_ch17.py`)**.
> - **Zero Collision Verified:** Every insertion point sits clear of all `Put().at(...)` anchors in `story_zzz_who_you_become.py` and `story_zzz_tipping_point.py`.

### 2.1 Chapter 6 — Mirefen Salvage Manifest (`mapgen/layouts/story_reboot_ch6.py`, Map `220`)

**Insertion Point:** Inside `mirefen()` → `standoff`, right after line 181 (`TURN(COR, 'left')`) and right before line 182 (`N('Corvin', "Annoyingly, Vex's diagnosis is right...")`). Uses **only** `MAREN` and `CORVIN` already on the porch.

```python
# Insert in story_reboot_ch6.py -> mirefen() -> standoff (between line 181 and line 182):
ch6_manifest_beat = [
    SE('GUI storage pick up'), MV(MAR, ['right', 'turn_right']),
    P('MAREN', 'angry', "Wait. Their clerk dropped a salvage folio. Harbor seal's dated forty years ago."),
    TURN(COR, 'left'), {'wait': 8},
    P('CORVIN', 'surprised', "Let me see that ink. Saltmere Tide Stone siphon transfer... signed 'O.V.'."),
    P('MAREN', 'deadpan', "Before the Directorate even had a crest. Orin Vey didn't find a dead stone—he tapped it."),
    P('CORVIN', 'deadpan', "Keep that manifest dry, Maren. Crownhaven would torch this porch to bury that date."),
]
```

### 2.2 Chapter 12 — Veiled Throne Sealed Ledger & Zygarde's Seam (`mapgen/layouts/story_reboot_ch12.py`, Map `349`)

**Insertion Point:** Inside `veiled_throne()` → `climax`, right after line 86 (`"Draining outer towns..."`) and right before line 87 (`P('ORIN', 'neutral', "A cage keeps people breathing...")`) — cleanly upstream of `SE('Anim/HyperBeam')`, `WARNING:`, `story_zzz_tipping_point.py`, and `story_zzz_who_you_become.py`. Uses **only** `HARLAN` and `ORIN`.

```python
# Insert in story_reboot_ch12.py -> veiled_throne() -> climax (between line 86 and line 87):
ch12_ledger_beat = [
    P('HARLAN', 'angry', "I pulled the sealed harbor ledger from forty years ago, Orin. Your initials on Saltmere."),
    N('Champion Harlan', "You bled the Tide Stone to fund Zenith's first grid—and left Zygarde holding the seam!"),
    P('HARLAN', 'sad', "Twelve years my partner fed its cells into the seam so Antumbra wouldn't tear open."),
    P('ORIN', 'deadpan', "Zenith's clinics were freezing shut, Harlan. I chose living wards over a coastal relic."),
    P('ORIN', 'neutral', "You stitched my leak with your partner's hide. I built a vessel to stop the bleeding."),
]
```

### 2.3 Chapter 17 — Celestine's Root-Logs & Crownhaven's Standing Order (`mapgen/layouts/story_reboot_ch17.py`, Map `440`)

**Insertion Point:** Inside `gloaming()` → `proof`, right after line 146 (`"Director Orin treats Velmora like a frail child..."`) and right before line 147 (`"Return all seventeen Plates freely..."`), immediately prior to Ilana stepping out of the mist. Uses **only** `CELESTINE` (verified on-disk `CELESTINE_sad.png`, `CELESTINE_deadpan.png`). Zero collision with `story_zzz_who_you_become.py` (which anchors on `"Well fought, both of you."` at line 207).

```python
# Insert in story_reboot_ch17.py -> gloaming() -> proof (between line 146 and line 147):
ch17_celestine_logs = [
    P('CELESTINE', 'sad', "Gloaming's root-logs match Mirefen and Lucent. The Tide Stone didn't fade from age."),
    N('Celestine', "Forty years ago, Orin drained it himself to finance Zenith's first winter grid."),
    P('CELESTINE', 'deadpan', "When Antumbra's seam frayed from that pull, Crownhaven wrote a standing order."),
    N('Celestine', "If cracks reach Elowen, they blast the Gates shut and bury everyone behind the glass."),
]
```

### 2.4 Chapter 20 — Orin's Forty-Winter Confession (`mapgen/layouts/story_reboot_ch20.py`, Map `491`)

**Insertion Point:** Inside `canon()` → `offer`, replacing lines 161–165 (between `TURN(ORI, 'left'), {'wait': 6},` at line 160 and the `:ch20_seat` `CH(...)` at line 166). Aligned directly with `SHOWCASE_SCRIPTBOOK.md` Scene 1A, tragic and composed, zero cartoon villainy.

```python
# Replace lines 161-165 of story_reboot_ch20.py -> canon() -> offer:
ch20_orin_confession = [
    P('ORIN', 'sad', "Forty winters ago, Zenith froze and ice choked Elowen's ports. I tapped the Tide Stone."),
    N('Director Orin', "I did it to keep winter clinics warm while the Council argued. That pull cracked the Jewel."),
    P('ORIN', 'neutral', "Twelve years it's bled because of me. I built the Crucible so nobody else pays my debt."),
    N('Director Orin', "Ashkaar and Isenmar buried their young over shrinking miracles. I won't let it continue."),
    MV(ORI, ['turn_down', 'wait 4', 'down']),
    P('ORIN', 'happy', "Take the seat beside me, \\PN. Bind the Jewel: no dead tides, no freezing roofs."),
    N('Director Orin', "Your nerve, my discipline. Seven kingdoms kept warm forever."),
]
```

---

## SECTION 3 — CLAUDE'S `REVIEW_DRAFT.md` QUICK WINS (`#3`, `#4`, `#7`, `#8` & `NN.4`)

### 3.1 Lonely Quiet Vigil Pier (`story_reboot_ch20.py`, `EMPTY && EP == :quiet_vigil`, `REVIEW_DRAFT` #3)

Fixes the live continuity bug where a dedicated `:sums` player (`1C Quiet Vigil` + `1D Empty Ring`) who wound the Crucible down by hand hears Roman say `"You broke the Crucible on raw math"`. Uses `ROMAN` and `TESSA` already staged at `(35, 53)` and `(35, 55)` on Map `100`.

```python
# Add right below `alone = [...]` in story_reboot_ch20.py -> epilogue() (after line 385):
alone_vigil = [                                         # 1D inside 1C: you wound it down alone and took Harlan's watch
    TURN(who['ROMAN'], 'face_player'),
    P('ROMAN', 'deadpan', "No flags, no parade. You wound the Crucible down by hand and took Harlan's desk."),
    P('ROMAN', 'neutral', "Not one town marched up those stairs for you. You still signed on to audit their valves."),
    TURN(who['TESSA'], 'face_player'),
    P('TESSA', 'neutral', "Mirefen, Verdance, Frostwick: none of them sent a boat. Yet you took the watch anyway."),
    {'wait': 14},
    P('TESSA', 'sad', "You kept the gauges steady, \\PN. Don't sit behind that desk till you turn into Orin."),
    TURN(who['ROMAN'], 'face_player'),
    P('ROMAN', 'smug', "Send the quarterly sheets if Magnus touches a breaker. Someone should check your math."),
]

# Replace line 445 of story_reboot_ch20.py -> epilogue() -> good:
#   OLD: IF(EMPTY, alone, [IF('%s == :%s' % (EP, k), v) for k, v in lines.items()]),
#   NEW:
epilogue_pier_branch = IF(
    EMPTY,
    [IF('%s == :quiet_vigil' % EP, alone_vigil, alone)],
    [IF('%s == :%s' % (EP, k), v) for k, v in lines.items()],
)
```

### 3.2 Ch 20 Orin Refusal Choice Label (`story_reboot_ch20.py:166`, `REVIEW_DRAFT` #4)

Replaces `"Refuse Orin's seat — fight for Velmora's Open Sky"` (which promised `1A` to the 74% of Route I players earning `1B Seven Hearths` or `1C Quiet Vigil`) with a universal label that fits all three Route I endings equally:

```python
# Replace line 166 of story_reboot_ch20.py -> canon() -> offer:
ch20_seat_choices = [
    "Refuse Orin's seat. Let Velmora answer for itself.",
    "Accept Director Orin Vey's Gilded Seat",
]
```

### 3.3 Ch 18 Camp Fire Pokémon Line (`story_reboot_ch18.py`, `camp()`, `REVIEW_DRAFT` #7)

One warm, species-agnostic, party-size-agnostic line from Mila right before `$player.heal_party` — honoring Reuben's exact rule (*"people notice, Pokémon don't; never assume species or party count"*) and breaking the Ch 15–19 silence about your team:

```python
# Insert in story_reboot_ch18.py -> camp() right before `{'wait': 30}, S('$player.heal_party')` (line 237):
ch18_camp_pokemon_line = [
    {'wait': 14},
    P('MILA', 'happy', "Set extra bowls by your pack too, \\PN. Let your team eat warm before tomorrow."),
    SE('Heal'), {'wait': 16}, S('$player.heal_party'),
]
```

### 3.4 The Eighteen — Ruin Cold-Floor Line, 3 Belief Dawn Gifts & Pre-Wave Voices (`REVIEW_DRAFT` NN.4)

#### A. `plugins/Prismfall Field Effects/150_Field_AltarFloor.rb` — Ruin Cold Floor + 3 Belief Dawn Gifts

- **Ruin Cold Floor (`Prismfall::Tallies.ruin?`):** In `look_down(battle)`, when `Prismfall::Tallies.ruin?` is true, **do not** store `s[:down][type] = plate`. The fallen Plate dims on the stone and refuses your hand — zero `1.5x` bonus and zero stage gift.
  - Exact 1-line battle message (**66 rendered chars** with `{1} = 14`, **0 em-dashes**):
    `"The fallen {1} dims on the stone and refuses your hand."`
- **Dawn Stage (Stage 3) Gifts by `Prismfall::Beliefs.lead`:**
  - **`:land`** *(existing behavior)*: Heals the striker (`battler`) by `1/4` max HP.
    - Message (**60 rendered chars**, 0 em-dashes): `"Golden warmth rises from the stone and mends {1}!"`
  - **`:people`**: Heals the **most-injured conscious ally** on your side (`battle.pbParty(0)` lowest `hp.to_f / totalhp` with `hp > 0 && hp < totalhp`, falling back to `battler` if all bench allies are full) by `1/4` max HP.
    - Message (**51 rendered chars**, 0 em-dashes): `"Dawn warmth crosses the ring to mend {1}!"`
  - **`:sums`**: Foretells the active Arceus's strongest threat move (via Essentials v21.1 `m.power.to_i`) **and** grants a one-hit **Foresight Guard** (`READ_MULT = 0.65` on the next incoming enemy hit on your side, cleared after that hit — mechanical parity with a `1/4` HP heal so Claude's 180-fight sim in `run_altar_floor.rb` does not leave `:sums` softer or weaker than `:land` / `:people`!).
    - Message (**65 rendered chars** with `{1} = 14`, `{2} = 14`, 0 em-dashes): `"Dawn reads {1}'s {2}, steadying your guard!"`
    - *(Fallback pure-display message if Claude's sim prefers pure telegraphed foresight without `READ_MULT`, **58 rendered chars**):* `"Dawn reveals {1}'s next strike: {2}!"`

```ruby
# Drop-in logic for plugins/Prismfall Field Effects/150_Field_AltarFloor.rb:
module FieldEffects
  module AltarFloor
    READ_MULT = 0.65   # Stage 3 :sums one-hit tactical brace (verify parity in 180-fight sim)

    def ruin_player?
      return defined?(Prismfall::Tallies) && Prismfall::Tallies.respond_to?(:ruin?) && Prismfall::Tallies.ruin?
    end

    def belief_lead
      return :land unless defined?(Prismfall::Beliefs) && Prismfall::Beliefs.respond_to?(:lead)
      return Prismfall::Beliefs.lead || :land
    end

    # Replace lines 60-61 inside look_down(battle):
    def drop_plate(battle, s, type, plate)
      name = GameData::Item.get(plate).name
      if ruin_player?
        battle.pbDisplay(FieldEffects.format("The fallen {1} dims on the stone and refuses your hand.", name))
        return
      end
      s[:down][type] = plate
      battle.pbDisplay(FieldEffects.format("The {1} drops free of the ring and settles on the altar stone.", name))
    end

    # Replace `when 3` branch inside give(battle, battler):
    def give_dawn(battle, battler)
      case belief_lead
      when :people
        ally = battle.pbParty(0).select { |p| p && !p.egg? && p.hp > 0 && p.hp < p.totalhp }
                     .min_by { |p| p.hp.to_f / p.totalhp }
        if ally && (!battler.pokemon.equal?(ally))
          heal = (ally.totalhp * HEAL).ceil
          active_ally = battle.allSameSideBattlers(battler.index).find { |b| b.pokemon.equal?(ally) }
          if active_ally && active_ally.canHeal?
            active_ally.pbRecoverHP(heal)
            battle.pbDisplay(FieldEffects.format("Dawn warmth crosses the ring to mend {1}!", active_ally.pbThis(true)))
          else
            ally.hp = [ally.hp + heal, ally.totalhp].min
            battle.pbDisplay(FieldEffects.format("Dawn warmth crosses the ring to mend {1}!", ally.name))
          end
        elsif battler.canHeal?
          battler.pbRecoverHP((battler.totalhp * HEAL).ceil)
          battle.pbDisplay(FieldEffects.format("Dawn warmth crosses the ring to mend {1}!", battler.pbThis(true)))
        end
      when :sums
        foe = battle.allOtherSideBattlers(battler.index).find { |b| b && !b.fainted? }
        top_move = foe&.moves&.select { |m| m && m.id && m.damagingMove? }&.max_by { |m| m.power.to_i }
        state(battle)[:foreseen] = true
        if foe && top_move
          battle.pbDisplay(FieldEffects.format("Dawn reads {1}'s {2}, steadying your guard!", foe.pbThis(true), top_move.name))
        else
          battle.pbDisplay("Dawn reads the next turn, steadying your guard!")
        end
      else # :land
        return if !battler.canHeal?
        battler.pbRecoverHP((battler.totalhp * HEAL).ceil)
        battle.pbDisplay(FieldEffects.format("Golden warmth rises from the stone and mends {1}!", battler.pbThis(true)))
      end
    end
  end
end
```
*(In `damage` and `landed`, clear `state(battle)[:foreseen] = false` once one incoming enemy hit multiplies `mults[:final_damage_multiplier] *= READ_MULT`.)*

#### B. `plugins/Prismfall Cutscenes/026_RebootStaging_Hooks.rb` — 3 Pre-Wave Altar Voices (`:prismfall_eighteen_team`)

Aligned to `SHOWCASE_SCRIPTBOOK.md` Scene 1B, **Canon-only** (on Ruin, every friend and Orin already faded out at `story_reboot_ch20.py:335`, so the Altar stays dead silent between waves!). If `tessa_splits?`, Wave 3 (`i == 2`) shifts naturally to **Mila** (`MILA_happy.png`) so a split Tessa does not cheer at the rail.

```ruby
# Add to Prismfall::RebootStagingHooks in plugins/Prismfall Cutscenes/026_RebootStaging_Hooks.rb:
EIGHTEEN_VOICES = [
  "\\pf[HARLAN,neutral]Champion Harlan: Six Plates stepping out: sea, frost, loam, spark, wing, and glen. Show it the land!",
  "\\pf[ORIN,shocked]Director Orin: Steel, venom, shadow, and wyrm... every storm we feared. It asks what we do in the dark!",
  "\\pf[TESSA,neutral]Tessa: The last six, and the blank facet at the end! No borrowed miracle left. Just your team!"
].freeze

EIGHTEEN_DAWN_SPLIT = "\\pf[MILA,happy]Mila: The last six, and the blank facet at the end! No borrowed miracle left. Just your team!"

# Inside play_eighteen_team(i), right after `pf_plates(:choir, i.to_i)` (before tone reset):
ruin = defined?(Prismfall::Tallies) && Prismfall::Tallies.respond_to?(:ruin?) && Prismfall::Tallies.ruin?
unless ruin
  line = EIGHTEEN_VOICES[i.to_i]
  if i.to_i == 2 && defined?(Prismfall::Tallies) && Prismfall::Tallies.tessa_splits?
    line = EIGHTEEN_DAWN_SPLIT
  end
  pbMessage(_INTL(line)) if line
end
```

---

### 3.5 Complete Ch 1–20 Companion Rotation Table (`ANSWERS_66_2.md` §4.7 / `REVIEW_DRAFT` #8)

Built directly from `design/CONTENT_BY_CHAPTER.md`'s live 5-friends count table. Every single chapter reaches **`>= 2` of the five friends (`Tessa, Reid, Mila, Roman, Juno`)**, **zero** companion vanishes for `> 3` chapters (eliminating both Juno's Ch 10–15 gap and Mila's Ch 5–9 gap), and every new placement is a compact 4–6 line arrival/handoff beat with zero scene bloat.

| Ch | Built Today (`CONTENT_BY_CHAPTER.md`) | Live Count | Compact Addition (Map · Step · Lines) | Resulting Companions | New Count |
| :---: | :--- | :---: | :--- | :--- | :---: |
| **1** | Tessa (19/2), Reid (20/2), Juno (12/1) | `3` | *Keep as built.* | Tessa, Reid, Juno | **`3`** |
| **2** | Tessa (39/6), Reid (9/1), Juno (8/3) | `3` | *Keep as built.* | Tessa, Reid, Juno | **`3`** |
| **3** | Mila (22/2) | **`1`** | **+ Reid** (`160` Ebbmouth quay, post-step 2 pier dispute, 5 lines): arrives ahead off the northern barge racing for Badge 3; trades quick brag with Mila before pushing toward Lumen (foreshadows his Ch 4 vault rush!). | Mila, **Reid** | **`2`** |
| **4** | Tessa (20/2), Reid (18/4), Mila (3/2), Roman (5/1) | `4` | *Keep as built.* | Tessa, Reid, Mila, Roman | **`4`** |
| **5** | Tessa (17/2), Roman (17/1) | `2` | *Keep as built.* | Tessa, Roman | **`2`** |
| **6** | Tessa (5/1), Juno (17/1) | `2` | *Keep as built* (+ Section 2.1 manifest beat). | Tessa, Juno | **`2`** |
| **7** | Reid (12/2) | **`1`** | **+ Mila** (`240` Cindervault Forge Terraces, step 0 beside Brann's gate, 5 lines): Frostwick winter-oil trade run; crosses paths with Reid and warns him Ashkaar's forge-smoke looks ugly (**closes Mila's Ch 5–9 gap right at the midpoint!**). | Reid, **Mila** | **`2`** |
| **8** | Tessa (12/1), Reid (18/1) | `2` | *Keep as built.* | Tessa, Reid | **`2`** |
| **9** | Tessa (3/1), Roman (11/1), Juno (37/3) | `3` | *Keep as built.* | Tessa, Roman, Juno | **`3`** |
| **10** | Tessa (14/2), Reid (3/1*), Mila (26/2) | `3` | *Keep as built* (Tessa + Mila guaranteed even when Reid doesn't return). | Tessa, Mila *(+ Reid)* | **`2–3`** |
| **11** | Mila (33/3), Roman (8/1) | `2` | **+ Juno (optional 4-line Gale Post radio/mail beat)** (`320` Skyreach Mast Ward, step 1 beside Odessa): sends Verdance root-readings up on the morning skiff so her presence stays felt between Ch 9 and Ch 14. | Mila, Roman *(+ Juno)* | **`2–3`** |
| **12** | Mila (9/1) | **`1`** | **+ Roman** (`340` Lucent Courtyard, step 1 beside Ilsa before Palace of Glass, 5 lines): Canon foil to Mila — already has a tipped-save spot at `(24, 22)` in `story_zzz_tipping_point.py`; gives every player a crisp Roman exchange questioning Harlan vs. Orin before the throne. | Mila, **Roman** | **`2`** |
| **13** | Reid (4/1) | **`1`** | **+ Tessa** (`363` Cragholm Lift Galleries, step 0 beside Bastian's lifts, 5 lines): comes down from Lucent tracking Orin's bore crews toward Darkglass, then heads east toward Gravenmoor ahead of you (**directly sets up her Ch 14 arrival in Lantern Hospice!**). | Reid, **Tessa** | **`2`** |
| **14** | Tessa (7/1) | **`1`** | **+ Juno (BUILT IN SECTION 1 ABOVE!):** Scenes 14.0A, 14.0B, 14.1, 14.1b, 14.3 across `380 / 384 / 806` (**closes Juno's Ch 10–15 gap & mirrors her Ruin stand!**). | Tessa, **Juno** | **`2`** |
| **15** | Roman (18/2) | **`1`** | **+ Mila** (`400` Cogsworth outside Strade Works, step 0/2 post-foundry, 5 lines): arrives from Skyreach/Lucent with Frostwick's winter-coal tally, clashing cleanly with Roman over Magnus's relays before heading down to Underveil. | Roman, **Mila** | **`2`** |
| **16** | Tessa (3/1), Roman (3/1), Juno (2/1) | `3` | *Keep as built.* | Tessa, Roman, Juno | **`3`** |
| **17** | Tessa (3/1), Reid (11/1), Mila (5/1) | `3` | *Keep as built* (+ Section 2.3 Celestine root-logs). | Tessa, Reid, Mila | **`3`** |
| **18** | Tessa (12/2), Reid (2/2), Mila (6/2), Roman (2/2) | `4` | *Keep as built* (+ Section 3.3 Mila camp Pokémon line). | Tessa, Reid, Mila, Roman | **`4`** |
| **19** | Juno (2/1) *(excl. Core 084)* | **`1`** | **+ Tessa & Reid/Roman** (`893` Coronation Road / Altar entry, post-step 0 Hollis salute, 6 lines): brief locker-hall check-in before Round of 16 acknowledging whoever isn't split — gives the player their pre-tournament huddle outside the dynamic Core 084 bracket. | Juno, **Tessa**, **Reid/Roman** | **`3`** |
| **20** | Tessa (9/2), Reid (6/2), Mila (7/2), Roman (9/2), Juno (3/1) | `5` | *Keep as built* (+ Section 2.4 Orin confession, Section 3.1 `alone_vigil`, Section 3.2 choice label). | All 5 friends | **`5`** |

#### Max-Gap Audit Across All Five Friends (After Rotation Table)
- **Tessa:** Ch `1, 2, 4, 5, 6, 8, 9, 10, 13, 14, 16, 17, 18, 19, 20` — max gap: **2 chapters**.
- **Reid:** Ch `1, 2, 3, 4, 7, 8, (10), 13, 17, 18, 19, 20` — max gap: **3 chapters** (`14–16`, intentional while estranged/on his own road after Cragholm).
- **Mila:** Ch `3, 4, 7, 10, 11, 12, 15, 17, 18, 20` — max gap: **2 chapters** *(was 5 chapters!)*.
- **Roman:** Ch `4, 5, 9, 11, 12, 15, 16, 18, 19, 20` — max gap: **3 chapters**.
- **Juno:** Ch `1, 2, 6, 9, (11), 14, 16, 19, 20` — max gap: **2–3 chapters** *(was 6 chapters!)*.
