# Reboot Script — Chapter 7: "Embers on the Ashmarch" (Lake Sallow → Cindervault → Reid's POV)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §5, §12.1, §12.7–12.9).
> **Chapter State:** `V101 STORY_ACT = 2`, `V102 STORY_CHAPTER = 7`, `V156 RB_CH7_STEP`, `Cap = 52` (Brann · Gym 7 · Fire).
> **Playable POV #2:** **REID (`Loadout 7`, Lv 49 · 5 mons: Stoutland, Luxray, Floatzel, Mudsdale, Lycanroc · Bag `{SUPERPOTION: 3, HYPERPOTION: 1, REVIVE: 1}`)** on Map `660` The Ashmarch right after Gym 7!
> **Exact Built Route:** `640` Leechman's Walk → `641` Lake Sallow → `652` Pyre Road → `240` Cindervault → `253` Cindervault Gym → `660` The Ashmarch (Reid POV).

---

## Map 240 — Cindervault - Forge Terraces (Caldera Gate `[28..29, 40]` · Slag Ward `[20, 27]`)

### EV "RB Brann vs. Daro at the Foundry Gate" (Touch `[27..30, 35]` · `RB_CH7_STEP == 0` → `1` · Scene 7.1)
```
(Warden Brann blocks the iron vent-lock with his arms folded as Daro and two Ashkaar radicals shout from the forge steps.)
[portrait: DARO, angry]
[name: Daro] Lumen went dark, Brann! Crownhaven's bleeding our vents dry while Ashkaar freezes every winter!
[name: Daro] Blow the Caldera intake now—let the Flame Plate shatter before Orin's thieves walk down here!
[portrait: BRANN, angry]
[name: Brann] Use your head, Daro! Blow that vent and molten slag buries three hundred miners in the Slag Ward!
[portrait: DARO, angry]
[name: Daro] Better buried free than chained to Zenith! Hey—you! Badge-clipper from Lumen! Get out of my way!

BATTLE: [:RADICAL_DARO, "Daro", 1] — Field: :SUPERHEATED · 5 mons at Lv 50–53 (canLose = false)

[portrait: DARO, angry]
[name: Daro] Tch... fine! Keep your precious foundry tonight, Brann!
[name: Daro] We're taking the Ashmarch west—we'll see how tough your circuit kids are out in the ash!
(Daro and his crew withdraw west toward Map 660.)
[portrait: BRANN, serious]
[name: Brann] Good fight, kid. Daro's half-right about Crownhaven, and dead wrong about burning his own neighbors.
[portrait: BRANN, happy]
[name: Brann] The Flame Plate stays locked in my hearth. Step into Cindervault Gym when you're ready for Badge Seven!
(SET `RB_CH7_STEP = 1`. Cindervault Gym 7 opens.)
```

---

## Map 253 — Cindervault Gym (Gym 7 · Fire · Cap 52 · Warden Brann)
```
(Live Gym 7 battle stands: Torkoal 50, Camerupt 50, Magmortar 51, Arcanine 51, Ceruledge 52, Coalossal 53; TM61 Will-O-Wisp + Badge 7.)
[portrait: BRANN, happy]
[name: Brann] Iron only holds an edge after the fire! Take Badge Seven, \PN.
[portrait: BRANN, serious]
[name: Brann] Wait—a miner just ran in from the Ashmarch. A kid in a red scarf walked straight into Daro's ambush alone!
(Fade to black — **CUT TO PLAYABLE POV #2: REID (`Loadout 7`)** on Map `660` The Ashmarch!)
```

---

## Map 660 — The Ashmarch (Playable POV #2 — REID · `Loadout 7` · `RB_CH7_STEP == 1` → `2` · Scene 7.2)

### EV "RB Reid POV — Start on the Ashmarch" (Autorun at `[95, 35]` · `RB_CH7_STEP == 1`)
```
(Title Banner: "SIDE STORY — REID · THE ASHMARCH". Player controls REID with his 5-Pokémon Lv 49 team & own Bag.)
[portrait: REID, serious]
[name: Reid] Five badges behind \PN. Swept by Ilana. Swept by Roman.
[portrait: REID, angry]
[name: Reid] If I clear Daro's ambush off the Ashmarch myself, nobody gets to call me dead weight again.
(Reid walks west along the ash road `[95,35] → [60,35]`, fighting 2 optional Ashkaar scouts or walking straight into Daro's squad at `[58, 35]`.)
```

### EV "RB Reid POV — Daro's Ambush & Ilana's Hand" (Touch `[56..60, 34..37]` · `RB_CH7_STEP == 1` → `2`)
```
[portrait: DARO, smug]
[name: Daro] Look who wandered off the leash! Didn't you lose in Lumen, kid?
[portrait: REID, angry]
[name: Reid] Shut up and send 'em out!

BATTLE: [:RADICAL_DARO, "Radical Squad", 2] — Field: :SUPERHEATED · 3 mons at Lv 47–50 (winnable! canLose = true)

(WIN OR LOSE: Three MORE radicals step down from the ash ridge, surrounding Reid's exhausted team.)
[portrait: REID, panic]
[name: Reid] Wait—there's six more?! Stoutland, hold on—!
(SE: Anim/Psychic — A brilliant crescent barrier flashes between Reid and the radicals. Ilana steps calmly out of the ash fog beside her Gardevoir.)
[portrait: ILANA, neutral]
[name: Ilana] Leave him. Your fight isn't with a circuit runner.
[portrait: DARO, angry]
[name: Daro] Directorate fixer! Tch—pull back, boys! We're not tangling with her!
(Daro's squad retreats north into the ash.)
[portrait: REID, angry]
[name: Reid] ...I didn't ask for your help! You're the one who wrecked my team in Lumen!
[portrait: ILANA, neutral]
[name: Ilana] I tested your team in Lumen. And just now you held off three radicals alone without flinching.
[portrait: ILANA, happy]
[name: Ilana] Look around, Reid. Crownhaven already picked \PN as its favorite story.
[name: Ilana] If you're tired of being someone else's warm-up act, come work where results actually matter.
[portrait: REID, sad]
[name: Reid] ...I'm not selling out my friends.
[portrait: ILANA, neutral]
[name: Ilana] Nobody asked you to. Just think about who actually showed up on this road tonight.
(Ilana turns and vanishes into the drifting ash. Reid stands alone, clenching his fist around his Poké Ball.)
(Fade to black — **RETURN CONTROL TO PLAYER** outside Cindervault Gym `240`, `RB_CH7_STEP = 2`, `V102 STORY_CHAPTER = 8`! Ashmarch `660` → Ironway `661` → Ore-Bridge `635` → Ironreach `260` open!)
```

---

## Chapter 7 Sidequests & Octave #3
- **Travelling Octave #3 (Flareon Specialist · Map `641` Lake Sallow, `[32, 24]`):** Superheated sulfur-pool test (`Flareon 51`); banks the **Fire Stone** for Act IV's Gift Eevee!
- **Cindervault Move Relearner & Nature Mint Clerk (`Map 240` Slag Ward):** Unlocks Heart Scale relearning and Battle-Only Nature Mints before Ironreach.
- **Open-Mat Dojo (`Cap 55` Catch-Up Mentor):** Available in Cindervault's sparring yard for fast team leveling.
