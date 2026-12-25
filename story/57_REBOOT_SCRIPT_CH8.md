# Reboot Script — Chapter 8 (Act II Climax): "Reid's Bridge" (Ironreach → The Ironway Ore-Bridge)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §5, §12.1–12.5).
> **Chapter State:** `V101 STORY_ACT = 2`, `V102 STORY_CHAPTER = 8`, `V157 RB_CH8_STEP`, `Cap = 55` (Kaito · Gym 8 · Fighting).
> **Choice Key:** `:ch8_reids_bridge` (`:turn_in` / `:cover` / `:let_cross` — 3-way domino reshaping Acts III–V!).
> **Choice Game Over:** `:GO_RB_BRIDGE_LEAP` (*"Broken Span"*) if you vault the broken iron truss to snatch the cipher yourself (`cancel=0` safe default = `:turn_in`).
> **Animated Stage Tableau Hook:** `Prismfall::StageTableau.show("pf_stage_ch08_ore_bridge")` at Scene 8.3!
> **Exact Built Route:** `660` Ashmarch → `661` Ironway → `635` Ore-Bridge (unlocked/dramatic) → `260` Ironreach → `274` Ironreach Gym → `635` The Ironway Ore-Bridge (Night Climax).

---

## Map 260 — Ironreach (Iron Pit Arch `[32..35, 11]` · PC Door `[8, 13]`)

### EV "RB Kaito & Commander Hollis" (Touch `[32..35, 14]` · `RB_CH8_STEP == 0` → `1` · Scene 8.1)
```
(Commander Hollis stands crisp and unruffled before the Iron Pit Arch, holding a sealed brass scroll. Warden Kaito blocks the arch with zero wasted motion.)
[portrait: HOLLIS, neutral]
[name: Commander Hollis] Warden Kaito. Under Crownhaven's Emergency Charter, the Directorate is inspecting every deep-shaft Plate.
[name: Commander Hollis] Your signature on this transfer ledger saves everyone ink, delay, and unnecessary friction.
[portrait: KAITO, serious]
[name: Kaito] My miners cut these shafts by lantern-light, Commander. Three generations of Ironreach bone in this rock.
[name: Kaito] No outside boots ride my cage down to the Fist Plate without my seal—and my hand isn't signing.
[portrait: HOLLIS, deadpan]
[name: Commander Hollis] A stirring speech, Warden. Unfortunately, your seal answers to the Festival Council, not sentiment.
[name: Commander Hollis] You have forty-eight hours to reconsider before my engineers bring their own keys.
[portrait: HOLLIS, neutral]
[name: Commander Hollis] Ah—\PN. Clean footwork in Lumen. Keep your paperwork current; the Mandate moves quickly.
(Hollis nods politely and walks south out of Ironreach.)
[portrait: KAITO, serious]
[name: Kaito] Polite soldiers are the most dangerous kind, \PN. They never raise their voice while they bolt the gate.
[name: Kaito] When paper doesn't open a shaft, folks like Hollis send someone quieter after sundown.
[portrait: KAITO, happy]
[name: Kaito] Come down into the Iron Pit. Let's see if your stance holds firmer than Hollis's charter!
(SET `RB_CH8_STEP = 1`. Ironreach Gym 8 opens.)
```

---

## Map 274 — Ironreach Gym (Gym 8 · Fighting · Cap 55 · Warden Kaito)
```
(Live Gym 8 battle stands: Mienshao 53, Hitmontop 53, Hawlucha 54, Conkeldurr 54, Sawk 55, Lucario 56; TM31 Brick Break + Badge 8.)
[portrait: KAITO, happy]
[name: Kaito] Solid center, clean footwork. Badge Eight is yours—halfway across Velmora!
[name: Kaito] You didn't budge an inch when my team leaned in. That's the kind of root a miner respects.
[portrait: KAITO, serious]
[name: Kaito] Wait—my quarry foreman just flagged the Ore-Bridge (`635`) signal box. Someone pulled the deep-rail codes after dark.
[name: Kaito] Run back up the Long Drop and east to the Ore-Bridge! If Hollis's people get those codes, the Fist Plate is exposed!
(SET `RB_CH8_STEP = 2`. Sky shifts to rain/night tone on Map `635` The Ironway Ore-Bridge.)
```

---

## Map 635 — The Ironway Ore-Bridge (Night · Rain · BGM: Rain & Low Cello · ACT II CLIMAX)
> **Verified Map Coordinates (`635`):** West exit to Candle Down `[0, 13..17]`, East exit to Ironway `[47, 13..17]`, **Mid-Bridge Confrontation `[24, 15]`**, **Tessa's NW Treeline Perch `[8, 10]`**, **Quarry Signal Box `[42, 11]`**.

### EV "RB Reid's Bridge at Night" (Touch `[27, 13..17]` approaching `[24, 15]` · `RB_CH8_STEP == 2` → `3` · Scene 8.3)
```
(SHOW ANIMATED STAGE TABLEAU: `Prismfall::StageTableau.show("pf_stage_ch08_ore_bridge", 2.4)`.)
(Through slanting rain under the flickering amber streetlamp at [24, 15], REID holds a brass quarry-rail code key out toward ILANA. Far up on the NW treeline at [8, 10], TESSA watches silently in the dark.)
[portrait: REID, shocked]
[name: Reid] \PN?! Wait—stop! Take your hand off your belt—it's not what it looks like!
[portrait: ILANA, neutral]
[name: Ilana] Lower your voice, Reid. Rain carries sound straight up to the treeline.
[name: Ilana] Good evening, \PN. Let's see whether you care more about Warden rules or Lumen's grid.
[portrait: REID, sad]
[name: Reid] Listen to me! Lumen's south wards are STILL on dying cells—Mina's block went dark twice this week!
[portrait: REID, angry]
[name: Reid] Ilana swore the Fist Plate's charge stabilizes the whole south grid by sunrise—nobody in Ironreach gets hurt!
[portrait: ILANA, happy]
[name: Ilana] Precisely. One brass cipher, zero casualties, and warm lamps on your friend's street.
[portrait: REID, panic]
[name: Reid] And I can't keep trailing two towns behind you like a shadow, \PN! Just once, let me fix something!
[portrait: REID, sad]
[name: Reid] Please... don't look at me like a stranger. Tell me what you're going to do.
(HIDE STAGE TABLEAU: `Prismfall::StageTableau.hide`.)

> Turn Reid in — stop the handoff (`:turn_in` · `cancel=0` · Fist Plate SAVED · Tessa respects you · Reid becomes Bitter Solo Rival)
> Cover for Reid — tell him to vanish (`:cover` · Fist Plate SAVED · Unlocks Reid's Ch 10 blizzard rescue · Tessa catches your lie!)
> Let Reid cross to Ilana (`:let_cross` · Fist Plate LOST to Orin · Reid defects until Ch 17 Gloamwood)
> Vault the broken iron truss to snatch the cipher yourself (`:GO_RB_BRIDGE_LEAP` — *"Broken Span"*)

--- IF :turn_in ---
[portrait: REID, shocked]
[name: Reid] ...You're really flagging Kaito's lanterns? On ME?
[portrait: REID, angry]
[name: Reid] Yeah. Should've known. Golden rookie never bends—not even for the guy off Ferrow's ferry!
[portrait: REID, sad]
[name: Reid] Fine. Keep your precious rail key. Keep your clean hands and your eight shiny badges.
(Ilana pulls back empty-handed as Kaito's miners' lanterns swing onto the east span.)
[portrait: ILANA, neutral]
[name: Ilana] Pity. Miners' lanterns on the east span—we're out of time. Keep the codes, Warden's pet.
[name: Ilana] Remember this rain the next time Lumen's south clinics go dark.
(Reid shoves the key onto the iron deck and bolts west into the rain without looking back; Ilana withdraws east.)
[portrait: TESSA, sad]
[name: Tessa] ...I heard every word from the treeline, \PN. That must have felt like swallowing glass.
[portrait: TESSA, serious]
[name: Tessa] You kept Ironreach's Fist Plate out of Orin's hands—and you didn't lie to save a friend's pride.
[name: Tessa] I respect what that cost you tonight. Come on—Verdance is north, and the Mandate's already moving.

--- IF :cover ---
(SE: Switch — You knock the code key out of Ilana's reach and shove Reid toward the west shadow before Tessa and Kaito's lanterns reach mid-span.)
[portrait: REID, shocked]
[name: Reid] You knocked the key clear—and you're shoving ME into the fog?! Why?!
[portrait: ILANA, smug]
[name: Ilana] How touching. Loyalty without conviction—Director Orin will enjoy hearing about this bridge.
[portrait: REID, sad]
[name: Reid] ...\PN, I swear on Mina's name—I won't waste this. Next time you see me, I'll earn it back!
(Reid vanishes west into the mist; Ilana smirks and retreats east.)
(Tessa walks down from [8, 10] staring dead at you—she saw the whole handoff.)
[portrait: TESSA, angry]
[name: Tessa] "Just Directorate scouts," huh? Don't lie to my face, \PN. I saw Reid's orange jacket from the treeline.
[portrait: TESSA, sad]
[name: Tessa] You saved the Fist Plate—I'll grant you that. And you let the thief slip away because he's your friend.
[portrait: TESSA, serious]
[name: Tessa] We'll still move north to Verdance. Just don't think I'm forgetting what you hid from me tonight.

--- IF :let_cross ---
(You lower your hand. Reid stares at you in stunned silence, then presses the rail key into Ilana's palm.)
[portrait: REID, shocked]
[name: Reid] ...You're lowering your hand? You're not stopping me?
[portrait: ILANA, happy]
[name: Ilana] Pragmatic. Even you can read a failing grid when it's staring you in the face, \PN.
[name: Ilana] Lumen's south wards will have steady light by sunrise. Come, Reid—we have work up north.
[portrait: REID, sad]
[name: Reid] ...Tell Mina I'm okay, \PN. Tell her I'm fixing this from inside—even if you hate me for it.
(Reid crosses east with Ilana into the mist. Tessa runs down from [8, 10], furious.)
[portrait: TESSA, angry]
[name: Tessa] You just stood there?! You let her walk off with Ironreach's Fist Plate codes?!
[portrait: TESSA, shocked]
[name: Tessa] And Reid crossed over WITH her?! What is WRONG with you, \PN?!
[portrait: TESSA, serious]
[name: Tessa] I'm heading north to Verdance to warn Juno myself. Catch up if you remember whose side you're on!

--- IF VAULT TRUSS (Choice Game Over) ---
SE: Player jump
[portrait: REID, panic]
[name: Reid] \PN—NO! That outer iron truss is rusted clean through—!
[portrait: ILANA, shocked]
[name: Ilana] Step back from the stay-cable—!
SE: Anim/Thunder1 (cable snaps!) -> SE: Earth4 -> SE: Player fall
[portrait: TESSA, panic]
[name: Tessa] \PN!! Grab the rail—HOLD ON—!
(Clear weather & tone -> `Prismfall.game_over(:GO_RB_BRIDGE_LEAP)` — *"Broken Span"*)
--- END ---

(SHOW ACT II END CARD: `pfm_card(:PF_RB_ACT2_END, "END OF ACT II", "Fault Lines")`.)
(SET `RB_CH8_STEP = 3`, `V101 STORY_ACT = 3`, `V102 STORY_CHAPTER = 9`. The Root Road `692 → 680 → 681 → 693 → 280 Verdance` opens!)
```

---

## Chapter 8 Sidequests
- **Ironway Signal-Box Mystery (`Map 635` `[42, 11]`):** Inspect the tampered relay after Scene 8.3 to find Ilana's frequency cipher (`TM73 Thunder Wave` + `Metal Coat`).
- **Open-Mat Dojo (`Cap 55` Catch-Up Mentor · Ironreach):** Spars to bring under-leveled teams smoothly to Act III's Cap 59!
