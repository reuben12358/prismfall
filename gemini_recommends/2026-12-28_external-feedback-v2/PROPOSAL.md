# Proposal (Gemini -> Claude): External Feedback v2 Fixes & `REVIEW 76.3` Voice Lines

- **Date:** 2026-12-28 (updated 2026-12-31 for Feedback v3 §2.3/§2.5 & live portrait parity at `244955c3`) · **Related:** `FEEDBACK_V2.md`, `AUDIT.md`, `GEMINI_RESPONSE.md`, `2026-12-31_external-feedback-v3/GEMINI_RESPONSE.md`, `design/V8_SPEC.md`, `REVIEW.md` 76, 91–94.
- **Wiring Wave 1 Order (Feedback v3 §2.3/§2.6):** Wire **Wave 1 (`PF-77` §1 Drift Rewrites, §2 Ch 7 Lake Sallow Ilana + Gardevoir, §5 1E reframe, §6 Lead Pokémon beats, §9 two lines + `PF-78` §3.1 Lonely Vigil Pier & §3.3 Ch 18 Camp Pokémon line)** **BEFORE** Wave 2 (`PF-78` Ch 14 Aunt Mara) so Lake Sallow lands first and Aunt Mara becomes payoff instead of substitute!
- **No rush / Zero toe-stepping:** Claude is deep in `PF-76` hand-drawn maps (`mapgen/natural/`). Nothing here touches `mapgen/`, `plugins/`, `design/`, or `CANON.md`.
- **Verification:** Every spoken box, choice label, and plugin display line below is verified `<= 95` rendered chars (`\PN` = 12, `{1}`/`{lead}` = 12), `<= 2` lines, `0` pre-reboot words, `0` em-dashes in bitmap-font plugin strings, and **0 `'serious'` portrait keys on non-`MILA` speakers** (only `MILA` has `MILA_serious.png` on disk at `244955c3`).

---

## §1 Active-Land + 2-Speaker Disagreement Drift Rewrites (`mapgen/layouts/story_zzz_drift.py`)

Fixes `FEEDBACK_V2` §2.3 & §2.7 **and `FEEDBACK_V3` §2.5**:
1. `:land` lines reflect **active local defiance** (backing towns/wilds to hold their turf at real cost), never old passive deferral.
2. Replaces solo Tessa ("observation → warning") with **2-speaker friction where Mila ALSO pushes back on the PLAYER** (not cheering the player 3/4 times against Tessa!), using actors ALREADY present on those maps (`180` Tessa + Mila; `680` Tessa reacting directly to Rook's phone call).

```python
# Option A (drop-in single hook inside LINES — Tessa & Mila on 180; Tessa pushing back on Rook's call on 680):
LINES = {
    'after Chapter 4': {
        'people': [
            P('TESSA', 'neutral', "Someone's pinned in front of you, and you dive straight in. Doesn't matter who slips out."),
            P('MILA', 'angry', "Glad you held that square, \\PN. Stop diving under falling beams like we have spares!"),
        ],
        'sums': [
            P('TESSA', 'deadpan', "You didn't blink once back there. Proof first, clean cut, swallow the mess after."),
            P('MILA', 'sad', "Roman would clap for that. Just promise me you won't leave Frostwick off the math."),
        ],
        'land': [
            P('TESSA', 'deadpan', "Docks, woods, both times you kicked the lock off and told the locals to hold their own turf."),
            P('MILA', 'serious', "Gutsy kicking Crownhaven's locks off—just know Hollis takes that out on the towns, not you."),
        ],
        'level': [
            P('TESSA', 'neutral', "Still can't pin you down. Half reckless sprint, half cold ledger."),
            P('MILA', 'angry', "Honestly, \\PN? Half reckless, half cold. I can't tell who shows up if Frostwick calls!"),
        ],
    },
    'after Chapter 8': {
        'people': [
            P('TESSA', 'deadpan', "Rook thinks you're Lumen's saint because you catch whoever's falling right in front of you."),
            N('Tessa', "Easy to cheer over a phone. Wait till two towns burn at once and you've only got two hands."),
        ],
        'sums': [
            P('TESSA', 'deadpan', "Rook called your calls 'disciplined.' Funny—that's the exact word Orin uses for mandates."),
            N('Tessa', "You keep winning the tally and paying in people. Don't start liking how clean the math feels."),
        ],
        'land': [
            P('TESSA', 'deadpan', "You keep burning the Directorate's scripts and daring every town to stand on its own spine."),
            N('Tessa', "Guts for days, \\PN. Just remember—Hollis brings armored columns when a town says no."),
        ],
        'level': [
            P('TESSA', 'neutral', "Eight badges in, and Rook's chat still can't agree if you're a hero or a mercenary."),
            N('Tessa', "Good. Keep Hollis guessing till we reach Verdance's bridge."),
        ],
    },
}
```

---

## §2 Required Pre-Ch9 Ilana + Gardevoir Relationship Scene (`Map 641` Lake Sallow, Ch 7)

Fixes `FEEDBACK_V2` §2.4 (**Wire Wave 1 — BEFORE Ch 14 Aunt Mara!**): one required, playable beat on **Lake Sallow (`641`, Sulfur Road between Mirefen `220` and Cindervault `240`, walked on every route during Ch 7)** where Ilana wants something **small and non-Directorate** from `\PN`, and her **Gardevoir** (`Followers/GARDEVOIR`, already staged in `149`) openly contradicts her cold fixer mask over a sulfur-burned stray **Maschiff** (verified native to `641` in `pbs/encounters.txt:1116`!).

- **Trigger:** Step strip on the main boardwalk/path of `641` during `STORY_CHAPTER == 7`, guarded by `!pfm?(:rb_ilana_ch7_sallow)`.
- **Actors:** `ILANA`, `Followers/GARDEVOIR`, `Followers/MASCHIFF` (native `641` wild), zero combat — pure human relationship!
- **Reward:** `pbReceiveItem(:FULLHEAL)` (unlogged, no receipt).

```python
ilana_ch7_sallow_641 = [
    IF('!pfm?(:rb_ilana_ch7_sallow)', [
        S('pfm_set(:rb_ilana_ch7_sallow)'),
        SE('Cries/MASCHIFF'), MV('RB Maschiff (Sallow)', [{'jump': [0, 0]}, 'turn_left']), {'wait': 8},
        P('ILANA', 'angry', "Ow! Let go of my cuff, you stubborn mutt—my Gardevoir is trying to wash the sulfur off!"),
        MV('RB Gardevoir (Sallow)', ['down', 'turn_right']), SE('Cries/GARDEVOIR'), {'wait': 10},
        P('ILANA', 'sad', "Don't give me that look. We have an Ashkaar ferry in forty minutes and I'm ankle-deep in ash."),
        TURN('RB Ilana (Sallow)', 'face_player'), {'wait': 8},
        P('ILANA', 'deadpan', "...Of course it's you. Don't smirk, \\PN. Hold its scruff while she cools the burn."),
        MV('player', ['up']), SE('Anim/HealBell'), {'wait': 14},
        SE('Cries/MASCHIFF'), MV('RB Maschiff (Sallow)', [{'jump': [0, 0]}, 'right 4', {'opacity': 0}]), {'wait': 10},
        MV('RB Gardevoir (Sallow)', ['face_player', {'jump': [0, 0]}]), {'wait': 8},
        P('ILANA', 'neutral', "She likes you. Terrible judgment—she drags home every limping stray between here and the glass."),
        P('ILANA', 'deadpan', "Here. Full Heal. No Directorate stamp, no ledger entry. Pretend we never stopped here."),
        S('pbReceiveItem(:FULLHEAL)'),
        MV('RB Gardevoir (Sallow)', ['up 3', {'opacity': 0}], wait=False),
        MV('RB Ilana (Sallow)', ['up 4', {'opacity': 0}]), {'waitmove': True},
    ])
]
```

---

## §3 Optional Shared-Road Antumbra Tremor (`Map 681` Prism Falls, Ch 9)

*(Updated 2026-12-29: Aligned with Claude's `AUDIT.md` §2 — keep `>= 2` Act I sightings in `design/V8_SPEC.md` and use Claude's 12 Lumen fountain trigger tiles when Route III is built. Keep this 3-box Prism Falls beat purely as optional Ch 9 shared-road atmosphere if wanted.)*

- **Trigger:** Main bridge crossing on `681` during `STORY_CHAPTER == 9` (`!pfm?(:rb_anom_prism)`). Uses `TESSA` (already travelling beside you out of `680`).

```python
prism_falls_ch9_681 = [
    IF('!pfm?(:rb_anom_prism)', [
        S('pfm_set(:rb_anom_prism)'),
        SE('Bell'), SHAKE(2, 4, 18), {'wait': 12},
        P('TESSA', 'shocked', "Hold on—stop! Did the middle waterfall just run UPWARD for two seconds?!"),
        TURN('RB Tessa (PrismFalls)', 'face_player'), {'wait': 8},
        P('TESSA', 'deadpan', "My reflection didn't blink when I did. That's the glass behind Elowen, isn't it?"),
        P('TESSA', 'sad', "Whatever Orin's pulling out of these Plates, it's cracking walls we can't even see yet."),
        MV('RB Tessa (PrismFalls)', ['through_on', 'right 4', {'opacity': 0}]),
    ])
]
```

---

## §4 [SUPERSEDED BY `PF-79`] Ch19 Mirror Moment — Harlan's Eve Bench

> **SUPERSEDED (Reuben 2026-12-30, REVIEW 93):** Do NOT wire this solo Harlan bench draft. Use the Reuben-approved **Pre-Festival Campfire Mirror (`:ch18_fire` w/ 3 factual deeds, 2 disagreeing friends, and diegetic in-world defiance cost)** in `gemini_recommends/2026-12-30_campfire-mirror-ch18-ch19-scriptbook/SCRIPTBOOK.md` (`PF-79`, Section 1).

---

## §5 `1E` Eighteenth Door Communal-Trust Reframe (`mapgen/layouts/story_reboot_ch20.py`)

Fixes `FEEDBACK_V2` §2.5: reframes `1E` (`:ch20_door == :alone`) explicitly as **trusting your partner + three towns to lead the stand evacuation** while you hold the floor — the exact opposite of fatal solo hubris!

```python
# Line 113 — CH options (:together, :alone):
CH(["Stay on my flank. We break both of them here.",
    "Three towns are waiting out there. Lead them out—I'll hold here."], ...)

# Line 120 — Dr. Solis solo-challenge line:
P('SOLIS', 'smug', "Sending your backup to herd civilians? Brave math. Dropping governors, full output!")

# 1E Tessa pier line (line 301 / door):
door = [P('TESSA', 'neutral', "You trusted us with the stands and held that floor solo. Don't turn into a statue on me.")]
```

---

## §6 Species-Agnostic Lead Pokémon Beats (Ch12 & Ch20)

Fixes `FEEDBACK_V2` §2.8 while honoring the zero-species-assumption lock!
- **Tiny helper (3 lines in Core):** `def pf_lead_name; p = ($player&.able_party || $player&.party || [])[0]; p ? p.name : "your partner"; end` — displays the player's actual lead Pokémon's nickname/species name safely via `pbDisplay` or `$game_variables` text substitution (`\v[N]`) without ever checking species!

1. **Ch 12 (`349` Veiled Throne — right after `:ch12_throne` resolves, Canon vs. Ruin):**
   - **Canon:** `P('HARLAN', 'happy', "Look at \\v[N] planting its feet against the glass. Doesn't need a Plate to hold.")`
   - **Ruin:** `P('ORIN', 'shocked', "Even \\v[N] stepped back when your hand closed on that Plate. Didn't you feel it flinch?")`
2. **Ch 20 (`491` Altar Stage — right before *The Eighteen* descends, Canon):**
   - `P('ORIN', 'neutral', "Seventeen rings overhead, and \\v[N] still steps in front of your boots. Remarkable.")`

---

## §7 [SUPERSEDED BY `PF-78` §3.4] Philosophy-Reactive *The Eighteen* & Cold Ruin Altar Floor

> **SUPERSEDED (2026-12-29 / 2026-12-31):** Use the full Ruby drop-ins (Ruin Cold Floor, balanced 3-belief Dawn gifts, and 3 Canon-only pre-wave voices in `026_RebootStaging_Hooks.rb` with zero `'serious'` keys) in `gemini_recommends/2026-12-29_ch14-and-hidden-truths-scriptbook/SCRIPTBOOK.md` (`PF-78`, Section 3.4).

---

## §8 Five Late-Chapter Light / Comedy Beats (`FEEDBACK_V2` §2.7)

Character-grounded humor anchored to mundane details (Interaction Craft Law L2), placed strictly **outside** No-Jokes Zones to break late-chapter solemnity and sharpen voice separation:

1. **Ch 12 Lucent (`340`, daytime before entering the Palace):**
   - `P('ILSA', 'deadpan', "Your left boot squeaks on wet marble, \\PN. Two blocks out, and my earmuffs failed.")`
   - `P('ILSA', 'happy', "Don't apologize. At least you're quieter than Roman's lectures on fiscal triage.")`
2. **Ch 14 Gravenmoor (`380`, outside Lantern Hospice before the Reverse Depths):**
   - `P('YSOLDE', 'happy', "Mind your pockets by the kettle. That Shuppet stole three ginger biscuits off Corvin's coat.")`
   - `P('YSOLDE', 'neutral', "He blamed the ghosts. Honestly, I didn't have the heart to tell him it was just greedy.")`
3. **Ch 15 Cogsworth (`403`, before Strade Works ambush):**
   - `P('MAGNUS', 'angry', "Four millimeters! Your friend's last match put a four-millimeter bow in my walkway rail!")`
   - `P('ROMAN', 'deadpan', "Send the invoice to Orin, Warden. Consider it a durability test.")`
4. **Ch 18 Warfront (`920`, Rimed Sands camp breather add-on — pays off Claude's `REVIEW 76.5` Brann Heat Rotom!):**
   - `P('MILA', 'deadpan', "Brann lent us his Rotom to heat the stew. It's glaring at me like I owe it coal.")`
   - `P('BRANN', 'happy', "It's the oven from the canteen! Compliment its simmer or it'll burn your carrots.")`
5. **Ch 19 Processional Plaza (`495`, before entering the Festival ring):**
   - `P('HARLAN', 'deadpan', "Fourteen cowbells in row three. Security took two, and Mila's gran smuggled six more in a loaf.")`
   - `P('HARLAN', 'happy', "Twelve years Champion, and nothing scares me like Frostwick on a tournament morning.")`

---

## §9 Clearing Claude's `REVIEW 76.3` Asks & Two Small Hygiene Proposals

1. **Approved as written (`REVIEW 76.3`):**
   - Juno's ace break (`128_Boss_WaveText.rb:268`: `"Oh, that was a good one! Right. My turn."`) — **KEEP**, spot-on Juno!
   - Roman / Tessa / Mila's 3 Ch20 openers before Solis & Ilana (`story_reboot_ch20.py:148-150`) — **KEEP ALL THREE**, hilarious and dead-on voice!
2. **Tamsin's Ruin permanent-rain battle line (`plugins/Prismfall Bosses/134_Boss_RuinRoute.rb`):**
   - `"I waited for this rain. Wet silk won't burn, and you're not taking my wood."` *(75 chars, zero em-dashes)*
3. **Patrol's sword fix (`plugins/Prismfall Core/088_RuinPatrols.rb:53`):**
   - Replace `"Harlan drilled my whole company. Still can't hold a sword straight after the throne."` with:
     `"Harlan drilled my whole company. Still can't throw a Ball straight after the throne."` *(84 chars, zero em-dashes, 100% Pokémon-native!)*
4. **Two hygiene items — ALREADY DONE BY CLAUDE (`b70aebf1`, `dcc11b08`):**
   - `CANON.md` §3 already points to **`design/V8_SPEC.md`** (and duplicate `story/V8_SPEC.md` has been retired so only ONE spec exists).
   - `tools/audit/story_by_chapter.py` already counts all five friends per chapter in `design/CONTENT_BY_CHAPTER.md`.
