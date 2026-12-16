# Reboot Script — Chapter 8 (Act II Climax): "Reid's Bridge" (Ironreach → The Ironway Ore-Bridge)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §5, §12.1–12.5).
> **Chapter State:** `V101 STORY_ACT = 2`, `V102 STORY_CHAPTER = 8`, `V157 RB_CH8_STEP`, `Cap = 55` (Kaito · Gym 8 · Fighting).
> **Choice Key:** `:ch8_reids_bridge` (`:turn_in` / `:cover` / `:let_cross` — 3-way domino reshaping Acts III–V!).
> **Animated Stage Tableau Hook:** `Prismfall::StageTableau.show("pf_stage_ch08_ore_bridge")` at Scene 8.3!
> **Exact Built Route:** `660` Ashmarch → `661` Ironway → `635` Ore-Bridge (unlocked/dramatic) → `260` Ironreach → `274` Ironreach Gym → `635` The Ironway Ore-Bridge (Night Climax).

---

## Map 260 — Ironreach (Iron Pit Arch `[32..35, 11]` · PC Door `[8, 13]`)

### EV "RB Kaito & Commander Hollis" (Touch `[32..35, 14]` · `RB_CH8_STEP == 0` → `1` · Scene 8.1)
```
(Commander Hollis stands crisp and unruffled before the Iron Pit Arch, holding a sealed brass scroll. Warden Kaito blocks the arch with zero wasted motion.)
[portrait: HOLLIS, neutral]
[name: Commander Hollis] Warden Kaito. Crownhaven's Emergency Charter authorizes Directorate inspection of all deep-shaft Plates.
[portrait: KAITO, serious]
[name: Kaito] My miners dug these shafts with their own backs, Commander. No outside boots go down without my seal.
[portrait: HOLLIS, deadpan]
[name: Commander Hollis] Your seal answers to the Festival Council, Warden. You have forty-eight hours to reconsider.
[name: Commander Hollis] Ah—\PN. Good form in Lumen. Keep your paperwork current; the Mandate moves quickly.
(Hollis nods politely and walks south out of Ironreach.)
[portrait: KAITO, serious]
[name: Kaito] Polite soldiers are the most dangerous kind. They never raise their voice while they lock the gate.
[portrait: KAITO, happy]
[name: Kaito] Come into the Iron Pit, \PN. Let's see if your stance holds better than Hollis's paperwork!
(SET `RB_CH8_STEP = 1`. Ironreach Gym 8 opens.)
```

---

## Map 274 — Ironreach Gym (Gym 8 · Fighting · Cap 55 · Warden Kaito)
```
(Live Gym 8 battle stands: Mienshao 53, Hitmontop 53, Hawlucha 54, Conkeldurr 54, Sawk 55, Lucario 56; TM31 Brick Break + Badge 8.)
[portrait: KAITO, happy]
[name: Kaito] Solid center, clean footwork. Badge Eight is yours—halfway across Velmora!
[portrait: KAITO, serious]
[name: Kaito] Wait—my quarry foreman just flagged the Ore-Bridge (`635`) signal box. Someone pulled the deep-rail codes after dark.
[name: Kaito] Run west down the Ironway to the Ore-Bridge! If Hollis's people get those codes, the Fist Plate is exposed!
(SET `RB_CH8_STEP = 2`. Sky shifts to rain/night tone on Map `635` The Ironway Ore-Bridge.)
```

---

## Map 635 — The Ironway Ore-Bridge (Night · Rain · BGM: Rain & Low Cello · ACT II CLIMAX)
> **Verified Map Coordinates (`635`):** West exit to Candle Down `[0, 13..17]`, East exit to Ironway `[47, 13..17]`, **Mid-Bridge Confrontation `[24, 15]`**, **Tessa's NW Treeline Perch `[7, 10]`**, **Quarry Signal Box `[41, 11]`**.

### EV "RB Reid's Bridge at Night" (Touch `[27, 13..17]` approaching `[24, 15]` · `RB_CH8_STEP == 2` → `3` · Scene 8.3)
```
(SHOW ANIMATED STAGE TABLEAU: `Prismfall::StageTableau.show("pf_stage_ch08_ore_bridge")` → `hold(2.4)`.)
(Through slanting rain under the flickering amber streetlamp at [24, 15], REID holds a brass quarry-rail code key out toward ILANA. Far up on the NW treeline at [7, 10], TESSA watches silently in the dark.)
[portrait: REID, shocked]
[name: Reid] \PN?! Wait—stop! It's not what it looks like—
[portrait: ILANA, neutral]
[name: Ilana] Calm down, Reid. Let your friend decide whether they care more about rules or Lumen's grid.
[portrait: REID, sad]
[name: Reid] Look, Ilana promised the Fist Plate power restores Lumen's south wards—Mina's whole block is still on backup lamps!
[portrait: REID, panic]
[name: Reid] And I'm tired of losing to you, \PN! Please—don't look at me like that!
(HIDE STAGE TABLEAU: `Prismfall::StageTableau.hide`.)
(Camera pans briefly to NW treeline `[7, 10]`: Tessa steps into the lamplight's edge, hand on her Poké Ball, waiting to see what YOU do.)
(If Plates Lost Ledger == 7, display `WARNING: Letting Ilana take the Fist Plate will give Orin 8 Plates and trigger Premature Crucible Ignition at the end of Act IV!`)

> Turn Reid in — stop the handoff (`:turn_in` · Fist Plate SAVED · Tessa respects you · Reid becomes Bitter Solo Rival)
> Cover for Reid — tell him to vanish (`:cover` · Fist Plate SAVED · Unlocks Reid's Ch 10 blizzard rescue · Tessa catches your lie!)
> Let Reid cross to Ilana (`:let_cross` · Fist Plate LOST to Orin · Reid defects until Ch 17 Gloamwood)

--- IF :turn_in ---
[portrait: REID, angry]
[name: Reid] ...Yeah. Should've known. Golden rookie never bends, even for the guy who walked off the ferry with you!
(Ilana pulls back empty-handed as Kaito's miners' lanterns swing onto the east span.)
[portrait: ILANA, neutral]
[name: Ilana] Pity. Keep the codes, Warden's pet.
(Reid shoves the key onto the iron deck and bolts west into the rain without looking back.)
[portrait: TESSA, sad]
[name: Tessa] (stepping down from `[7, 10]`) That hurt to watch, \PN... but you didn't lie to save a friend's pride. I respect that.

--- IF :cover ---
(You knock the code key out of Ilana's reach and shove Reid toward the west shadow before Tessa and Kaito's lanterns reach mid-span.)
[portrait: REID, shocked]
[name: Reid] You're—covering for me?! Why?!
[portrait: REID, sad]
[name: Reid] ...I owe you everything, \PN. Next time you see me, I'll earn it back. I swear!
(Reid vanishes west into the mist; Ilana smirks and retreats.)
(Tessa walks down from `[7, 10]` staring dead at you—she saw the whole handoff.)
[portrait: TESSA, angry]
[name: Tessa] "Just Directorate scouts," huh? Don't lie to my face, \PN. I saw Reid's scarf from the treeline.
[portrait: TESSA, serious]
[name: Tessa] We'll keep moving north to Verdance. But don't think I'm forgetting you hid that from me.

--- IF :let_cross ---
(You lower your hand. Reid stares at you in stunned silence, then presses the rail key into Ilana's palm.)
[portrait: ILANA, happy]
[name: Ilana] Pragmatic. Lumen's south wards will have light by sunrise. Come, Reid.
[portrait: REID, sad]
[name: Reid] ...Tell Mina I'm okay, \PN. I'll fix this from inside.
(Reid crosses east with Ilana into the mist. Tessa runs down from `[7, 10]`, furious.)
[portrait: TESSA, angry]
[name: Tessa] You just let her walk off with Ironreach's Fist Plate codes?! What is WRONG with you?!
--- END ---

(SHOW ACT II END CARD: `pfm_card(:PF_RB_ACT2_END, "END OF ACT II", "Fault Lines")`.)
(SET `RB_CH8_STEP = 3`, `V101 STORY_ACT = 3`, `V102 STORY_CHAPTER = 9`. The Root Road `692 → 680 → 681 → 693 → 280 Verdance` opens!)
```

---

## Chapter 8 Sidequests
- **Ironway Signal-Box Mystery (`Map 635` `[41, 11]`):** Inspect the tampered relay after Scene 8.3 to find Ilana's frequency cipher (`TM73 Thunder Wave` + `Metal Coat`).
- **Open-Mat Dojo (`Cap 55` Catch-Up Mentor · Ironreach):** Spars to bring under-leveled teams smoothly to Act III's Cap 59!
