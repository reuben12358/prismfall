# Reboot Script — Chapter 17: "Roots Under Moonlight" (The Blindwater → Gloaming → Ilana's Final Ambush)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §8, §12.7–12.8).
> **Chapter State:** `V101 STORY_ACT = 5`, `V102 STORY_CHAPTER = 17`, `V166 RB_CH17_STEP`, `Cap = 88` (Celestine · Gym 17 · Fairy Doubles).
> **Exact Built Route:** `852` Throat → `840` Blindwater → `841` Gloamwood Verge → `440` Gloaming → `454` Gloaming Gym → `860` Gloamwood → `861` Thornwar Marches.

---

## Map 440 — Gloaming (Great Tree Roots `[23, 16]` · Gym Cloister `[61, 14]`)

### EV "RB Celestine & The Third Way Proof" (Touch `[22..25, 18]` · `RB_CH17_STEP == 0` → `1` · Scene 17.1)
```
--- IF CANON (`:ch12_ruin_ponr != :ruin`) ---
(Luminous petals drift beneath the Great Tree where Warden Celestine waits calmly beside the untouched Pixie Plate.)
[portrait: CELESTINE, happy]
[name: Celestine] Welcome to Gloaming, \PN. The Blindwater carried news of Underveil before your boat even docked.
[portrait: CELESTINE, neutral]
[name: Celestine] Saltmere's quieted Tide Stone. Juno's wild moss on Wormwood Lea. Look at the roots beneath this tree.
[name: Celestine] The Pixie Plate has been resting quieter every year for a century—and our forest didn't wither. It learned to breathe on its own.
[portrait: CELESTINE, serious]
[name: Celestine] Director Orin believes Velmora must be chained to permanent miracles or die. He is wrong.
[name: Celestine] Return all seventeen Plates freely to Arceus, and the land softens gently across generations—never breaking overnight.
(SE: Anim/DazzlingGleam — A sharp volley of blades slices the outer canopy!)
[portrait: ILANA, serious]
[name: Ilana] Touching botany lesson, Warden. Step away from the Pixie Plate—Director Orin requires the outer pair before dusk.
(SET `RB_CH17_STEP = 1`. Proceeds directly to Scene 17.2!)
```

### EV "RB Ilana's Final Ambush & Reid's Payoff" (`RB_CH17_STEP == 1` → `2` · Scene 17.2)
```
--- BRANCH A: REDEEMED / ALLIED REID (`:ch8_reids_bridge == :cover`!) ---
(REID leaps between Celestine and Ilana, Mega-band gleaming on his wrist!)
[portrait: REID, happy]
[name: Reid] Remember Lumen's vault, Ilana?! Six-nothing, right? Let's see how you handle BOTH of us now!
[portrait: ILANA, serious]
[name: Ilana] ...You've grown, Reid. Show me!
BATTLE: Partner [:RIVAL_REID, "Reid", 5] (Lv 86–88) vs. [:FIXER_ILANA, "Ilana", 3] — 6 mons at Lv 87–90 (2 bars on Mega Lucario; Field: :FAIRY_TALE; canLose = false)

--- BRANCH B: DEFECTED REID (`:ch8_reids_bridge == :let_cross`!) ---
(Reid steps out beside Ilana—then turns his Stoutland squarely BETWEEN Ilana and Celestine!)
[portrait: ILANA, shocked]
[name: Ilana] Reid?! Stand down—that's an order!
[portrait: REID, angry]
[name: Reid] I watched you nearly drop a roof on Cragholm's refugees, Ilana! I'm done taking orders!
[portrait: REID, serious]
[name: Reid] \PN—let's end this together!
BATTLE: Partner [:RIVAL_REID, "Reid", 5] (Lv 86–88) vs. [:FIXER_ILANA, "Ilana", 3] — 6 mons at Lv 87–90 (2 bars on Mega Lucario; canLose = false)

--- BRANCH C: BITTER SOLO REID (`:ch8_reids_bridge == :turn_in`!) ---
(Mila steps up beside you instead.)
[portrait: MILA, serious]
[name: Mila] Heard Reid tore straight to Crownhaven alone with eighteen badges—he won't talk to anyone.
[portrait: MILA, angry]
[name: Mila] That's fine—YOU and ME are taking Ilana right here!
BATTLE: Partner [:RIVAL_MILA, "Mila", 3] (Lv 86–88) vs. [:FIXER_ILANA, "Ilana", 3] — 6 mons at Lv 87–90 (2 bars on Mega Lucario; canLose = false)
--- END ---

[portrait: ILANA, sad]
[name: Ilana] ...Even with everything we prepared, you kept standing up.
[portrait: ILANA, neutral]
[name: Ilana] Keep your Pixie Plate. If you reach Crownhaven, tell Orin I held the line as long as I could.
(Ilana withdraws quietly into the mist. Celestine opens Gloaming Gym `454`!)

--- IF RUIN ROUTE (`:ch12_ruin_ponr == :ruin`) ---
(You break past Celestine's wardens after Gym 17 and claim the Pixie Plate by force—see `70_REBOOT_SCRIPT_RUIN_FINALE.md`.)
```

---

## Map 454 — Gloaming Gym (Gym 17 · Fairy Doubles · Cap 88 · Warden Celestine)
```
(Live Gym 17 Doubles battle stands: Tinkaton 87, Alcremie 88, Mawile 88, Mimikyu 89, Togekiss 89, Sylveon 91; TM21 Moonblast/Dazzling Gleam + Badge 17.)
[portrait: CELESTINE, happy]
[name: Celestine] Seventeen badges—and one untouched Plate left on Wyrmrest's peak.
[portrait: CELESTINE, serious]
[name: Celestine] Hurry east through the Gloamwood (`860 → 861 → 872 → 460 Wyrmrest`). The Glass Dunes war-front is about to break!
(SET `RB_CH17_STEP = 2`, `V102 STORY_CHAPTER = 18`.)
```

---

## Chapter 17 Sidequests & Octave #8
- **Travelling Octave #8 (Sylveon Specialist · Map `841` Gloamwood Verge `[36, 24]`):** Completes all 8 Kingdom Octaves! Unlocks the postgame Crownhaven Gauntlet (`Eevium Z`)!
- **Mothwell's Underground Lamps (`TM Quiver Dance`) & Gloamwood Shifting Paths (`TM Moonblast` + `Fairy Feather`).**
- **Return to Ferrow's Landing (`Map 100`) — Tessa's Brother (`Choice Scarf`):** Emotional Act V check-in where Tessa's brother asks if you've kept your promise to reach Crownhaven.
- **Mina's Lucky Charm (`Map 180` Lumen):** Changes Reid's Semifinal tunnel dialogue in Chapter 19!
