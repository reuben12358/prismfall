# Reboot Script — Chapter 17: "Roots Under Moonlight" (The Blindwater → Gloaming → Ilana's Final Ambush)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §8, §12.7–12.8).
> **Chapter State:** `V101 STORY_ACT = 5`, `V102 STORY_CHAPTER = 17`, `V166 RB_CH17_STEP`, `Cap = 88` (Celestine · Gym 17 · Fairy Doubles).
> **Exact Built Route:** `852` Throat → `840` Blindwater → `841` Gloamwood Verge → `440` Gloaming → `454` Gloaming Gym → `860` Gloamwood → `861` Thornwar Marches.

---

## Map 440 — Gloaming (Great Tree Roots `[23, 16]` · Gym Cloister `[61, 14]`)

### EV "RB Celestine & The Third Way Proof" (Touch `[22..25, 18]` · `RB_CH17_STEP == 0` → `1` · Scene 17.1)
```
--- IF CANON (`!Prismfall::Tallies.ruin?`) ---
(Luminous petals drift beneath the Great Tree where Warden Celestine waits beside the untouched Pixie Plate.)
[portrait: CELESTINE, happy]
[name: Celestine] Welcome to Gloaming, \PN. The Blindwater carried news of Underveil before your boat even tied up.
[portrait: CELESTINE, neutral]
[name: Celestine] I do hope you'll forgive the noise. Crownhaven sent a very loud clerk to collect our roots.
[name: Directorate Officer] Halt! By Emergency Mandate Sub-Clause 14-B, this tree's Pixie Plate is hereby requisitioned!
[name: Directorate Officer] Step aside, barefoot woman, or my three-squad checkpoint will be forced to cite you for—

--- IF LOYAL TESSA (`!Prismfall::Tallies.tessa_splits?`) — DEADPAN JOINT SLAY (CELESTINE & TESSA) ---
[portrait: TESSA, deadpan]
[name: Tessa] Sub-Clause 14-B. Look at that—he even brought a brass clipboard into a fairy wood.
[portrait: CELESTINE, happy]
[name: Celestine] Oh, how terribly thorough. Tell me, Miss Tessa—do you prefer the left flank, or the speech?
[portrait: TESSA, smug]
[name: Tessa] Left flank. You handle the clipboard.
(Celestine and Tessa share one serene, unhurried glance beneath the silver boughs. SE: Anim/Psychic + Battle recall x2.)
(One bell-chime of moonlight, one crisp gale—and three Directorate troopers sit neatly in the clover.)
[name: Directorate Officer] M-my regulation warrant! My brass whistle! We didn't even finish paragraph two!
[portrait: CELESTINE, happy]
[name: Celestine] Not a single ribbon mussed, Captain. Do mind the moss on your walk back to the ferry.
[portrait: TESSA, smug]
[name: Tessa] And tell Orin Gloaming's paperwork is filed under 'no'.
[portrait: CELESTINE, happy]
[name: Celestine] What splendid company you keep, \PN. Now—before the mist brings someone with sharper manners...

--- ELSE (`Prismfall::Tallies.tessa_splits?`) — DEADPAN JOINT SLAY (CELESTINE & MILA) ---
[portrait: MILA, deadpan]
[name: Mila] Twelve pages of fine print, and he still forgot to wipe his boots on the moss.
[portrait: CELESTINE, happy]
[name: Celestine] Oh, how terribly thorough. Tell me, Miss Mila—do you prefer the front row, or the speech?
[portrait: MILA, smug]
[name: Mila] Front row. You handle the paperwork.
(Celestine and Mila share one calm, wordless glance beneath the drifting petals. SE: Anim/Psychic + Battle recall x2.)
(One chime of moonlight, one brisk Frostwick sweep—and three troopers sit politely in a daisy ring.)
[name: Directorate Officer] M-my laminated warrant! My brass whistle! We didn't even finish paragraph two!
[portrait: CELESTINE, happy]
[name: Celestine] Not a single tassel creased, Captain. Do mind the roots on your walk back to the dock.
[portrait: MILA, deadpan]
[name: Mila] Snow-sleds have better brakes than those guys. Sorry for interrupting your tea, Warden.
[portrait: CELESTINE, happy]
[name: Celestine] Never apologize for tidy housework, dear. Now—come look beneath the Great Tree with me.
--- END ---

[portrait: CELESTINE, neutral]
[name: Celestine] Saltmere's quieted Tide Stone. Juno's wild moss on Wormwood Lea. Now look at the roots at our feet.
[name: Celestine] Our Pixie Plate has been drifting into sleep for a century—and not one branch of Gloamwood withered.
[portrait: CELESTINE, happy]
[name: Celestine] Instead, the roots grew deeper to drink ordinary rain. The forest learned to breathe on its own.
[portrait: CELESTINE, serious]
[name: Celestine] Director Orin treats Velmora like a frail child that must be chained to miracles or die. He is wrong.
[name: Celestine] Return all seventeen Plates freely to Arceus, and the land softens gently across generations.
[portrait: CELESTINE, neutral]
[name: Celestine] Nothing breaks overnight. Only cages break when they're pulled too tight.
(SE: Anim/HyperBeam — A razor arc of white light shears cleanly through the drifting petals—stopping an inch from the roots.)
[portrait: ILANA, serious]
[name: Ilana] Lovely bedtime story, Warden. Tell it to a mountain town when the winter lamps flicker out.
[portrait: CELESTINE, deadpan]
[name: Celestine] Ah. Now *here* is a guest who remembers to knock—even if she uses a beam to do it.
[portrait: ILANA, serious]
[name: Ilana] Step away from the Pixie Plate, Celestine. Director Orin requires the outer pair before dusk.
(Proceeds directly to Scene 17.2!)
```

### EV "RB Ilana's Final Ambush & Reid's Payoff" (Scene 17.2 · `RB_CH17_STEP == 0` → `1`)
```
--- BRANCH A: REDEEMED / ALLIED REID (`:ch8_reids_bridge == :cover`!) ---
(Reid vaults straight between Celestine and Ilana, Mega-band catching the moonlight on his wrist!)
[portrait: REID, happy]
[name: Reid] Remember Lumen's vault, Ilana?! Six-nothing, right? I replayed every turn you took all winter!
[portrait: REID, serious]
[name: Reid] You told me standing in a doorway wasn't enough. Let's see how you handle BOTH of us now!
[portrait: ILANA, serious]
[name: Ilana] ...You stopped rushing blindly through doorways, Reid. Show me what you built!
BATTLE: Partner [:RIVAL_REID, "Reid", 5] (Lv 86–88) vs. [:FIXER_ILANA, "Ilana", 3] — 6 mons at Lv 87–90 (2 bars on Mega Lucario; Field: :FAIRY_TALE; canLose = false)

--- BRANCH B: DEFECTED REID (`:ch8_reids_bridge == :let_cross`!) ---
(Reid steps out of the silver mist beside Ilana—then turns his Stoutland squarely between her and Celestine!)
[portrait: ILANA, shocked]
[name: Ilana] Reid?! Stand down—that is a direct order!
[portrait: REID, angry]
[name: Reid] I watched you nearly drop a cavern roof on Cragholm's refugees, Ilana! I'm done taking orders!
[portrait: REID, sad]
[name: Reid] ...I know I've got a lot to answer for, \PN. Save the lecture for after we beat her.
[portrait: REID, serious]
[name: Reid] Right now, let's end this together!
BATTLE: Partner [:RIVAL_REID, "Reid", 5] (Lv 86–88) vs. [:FIXER_ILANA, "Ilana", 3] — 6 mons at Lv 87–90 (2 bars on Mega Lucario; Field: :FAIRY_TALE; canLose = false)

--- BRANCH C: BITTER SOLO REID (`:ch8_reids_bridge == :turn_in`!) ---
(Mila plants her boots firmly beside you, scarf snapping in the moonlit wind.)
[portrait: MILA, serious]
[name: Mila] Heard Reid tore straight toward Crownhaven alone—eighteen badges and wouldn't look anyone in the eye.
[portrait: MILA, angry]
[name: Mila] Fine by me! He can brood all the way to the gates—YOU and ME are taking Ilana right here!
[portrait: ILANA, neutral]
[name: Ilana] Frostwick's stubborn streak, right to the last mile. Come on, then.
BATTLE: Partner [:RIVAL_MILA, "Mila", 3] (Lv 86–88) vs. [:FIXER_ILANA, "Ilana", 3] — 6 mons at Lv 87–90 (2 bars on Mega Lucario; Field: :FAIRY_TALE; canLose = false)
--- END ---

[portrait: ILANA, sad]
[name: Ilana] ...Sixteen badges, seventeen—even with everything we prepared, you kept standing back up.
[portrait: ILANA, neutral]
[name: Ilana] I watched you step off that ferry in Ferrow's Landing like any other kid with scuffed boots.
[portrait: ILANA, serious]
[name: Ilana] Keep your Pixie Plate. If you reach Crownhaven's floor, tell Orin I held every line he drew.
[portrait: ILANA, sad]
[name: Ilana] ...Until you walked straight over them.
(Ilana slips quietly back into the silver mist, leaving the Great Tree's clearing undisturbed.)
[portrait: CELESTINE, happy]
[name: Celestine] Well fought, both of you. Gloaming Gym's lantern doors are open—come earn your seventeenth badge.
(SET `RB_CH17_STEP = 1`. Gloaming Gym `454` opens!)

--- IF RUIN ROUTE (`Prismfall::Tallies.ruin?`) ---
(The luminous petals stop drifting as you step beneath the Great Tree.)
(Celestine looks once at the stolen Plates humming cold on your belt—no fairytale wit, no welcome. She closes her eyes in quiet sorrow, then turns her back on you without a single word.)
(After Gym 17, Ilana intercepts you on the Cloister steps—see `70_REBOOT_SCRIPT_RUIN_FINALE.md`.)
```

---

## Map 454 — Gloaming Gym (Gym 17 · Fairy Doubles · Cap 88 · Warden Celestine)
```
(Live Gym 17 Doubles battle stands: Tinkaton 87, Alcremie 88, Mawile 88, Mimikyu 89, Togekiss 89, Sylveon 91; TM21 Moonblast/Dazzling Gleam + Badge 17.)
[portrait: CELESTINE, happy]
[name: Celestine] Seventeen badges—and one untouched Plate left on Wyrmrest's peak.
[portrait: CELESTINE, serious]
[name: Celestine] Hurry east through the Gloamwood (`860 → 861 → 872 → 460 Wyrmrest`). The Glass Dunes war-front is about to break!
(SET `RB_CH17_STEP = 2`, `V102 STORY_CHAPTER = 18` via `053_StoryReboot.rb` badge hook.)
```

---

## Chapter 17 Sidequests & Octave #8
- **Travelling Octave #8 (Sylveon Specialist · Map `841` Gloamwood Verge `[36, 24]` · graphic `trainer_OCTAVE_SINGER`):** Completes all 8 Kingdom Octaves! Unlocks the postgame Crownhaven Gauntlet (`Eevium Z`)!
- **Mothwell's Underground Lamps (`TM Quiver Dance`) & Gloamwood Shifting Paths (`TM Moonblast` + `Fairy Feather`).**
- **Return to Ferrow's Landing (`Map 100`) — Tessa's Brother (`Choice Scarf`):** Emotional Act V check-in where Tessa's brother asks if you've kept your promise to reach Crownhaven.
- **Mina's Lucky Charm (`Map 180` Lumen):** Changes Reid's Semifinal tunnel dialogue in Chapter 19!
