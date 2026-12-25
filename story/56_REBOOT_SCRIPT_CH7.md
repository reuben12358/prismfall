# Reboot Script — Chapter 7: "Embers on the Ashmarch" (Lake Sallow → Cindervault → Reid's POV)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §5, §12.1, §12.7–12.9).
> **Chapter State:** `V101 STORY_ACT = 2`, `V102 STORY_CHAPTER = 7`, `V156 RB_CH7_STEP`, `Cap = 52` (Brann · Gym 7 · Fire).
> **Playable POV #2:** **REID (`Loadout 7`, Lv 49 · 5 mons: Stoutland, Luxray, Floatzel, Mudsdale, Lycanroc · Bag `{SUPERPOTION: 3, HYPERPOTION: 1, REVIVE: 1}`)** on Map `660` The Ashmarch right after Gym 7!
> **Choice Game Over:** `:GO_RB_ASHMARCH_SIGN` (*"The Fixer's Offer"*) if Reid takes Ilana's hand on the spot (`cancel=0` safe default = refuse).
> **Exact Built Route:** `640` Leechman's Walk → `641` Lake Sallow → `652` Pyre Road → `240` Cindervault → `253` Cindervault Gym → `660` The Ashmarch (Reid POV).

---

## Map 240 — Cindervault - Forge Terraces (Caldera Gate `[28..29, 40]` · Slag Ward `[20, 27]`)

### EV "RB Brann vs. Daro at the Foundry Gate" (Touch `[28..29, 36]` · `RB_CH7_STEP == 0` → `1` · Scene 7.1)
```
(Warden Brann blocks the iron vent-lock with his arms folded as Daro and Ashkaar radicals shout from the forge steps.)
[portrait: DARO, angry]
[name: Daro] Lumen went dark, Brann! Crownhaven bled our vents dry all winter while Ashkaar families burned floorboards!
[name: Daro] Crack the Caldera intake NOW—let the Flame Plate shatter before Orin's clean-coat thieves march down here!
[portrait: BRANN, angry]
[name: Brann] Listen to yourself, Daro! Pull that pin and molten slag floods the Slag Ward in ninety seconds!
[name: Brann] Three hundred miners are eating supper down there—YOUR neighbors, YOUR cousins! You call burying them freedom?!
[portrait: DARO, angry]
[name: Daro] Better buried on our own iron than chained to Zenith's valves!
[name: Daro] And YOU—badge-clipper from Lumen! Keep walking or step onto the grates!
[portrait: BRANN, serious]
[name: Brann] Stand beside me, \PN! Nobody cracks Cindervault's hearth on my shift!

BATTLE: [:RADICAL_DARO, "Daro", 1] — Field: :VOLCANIC · 5 mons at Lv 50–53 (canLose = false)

[portrait: DARO, angry]
[name: Daro] Tch... fine! Keep your precious foundry tonight, Brann! See how long Crownhaven lets you hold it!
[name: Daro] We're taking the Ashmarch west—we'll see how brave your little circuit stars are out in the ash!
(Daro and his crew withdraw west toward Map 660.)
[portrait: BRANN, serious]
[name: Brann] Good iron in your stance, kid. You didn't flinch when the heat climbed.
[name: Brann] Daro's half-right about Crownhaven's winters—and dead wrong about burning his own kin to prove it.
[name: Brann] A smith doesn't crack his own anvil just because he hates the landlord.
[portrait: BRANN, happy]
[name: Brann] The Flame Plate stays bolted in my hearth. Step into Cindervault Gym when you're ready for Badge Seven!
(SET `RB_CH7_STEP = 1`. Cindervault Gym 7 opens.)
```

---

## Map 253 — Cindervault Gym (Gym 7 · Fire · Cap 52 · Warden Brann)
```
(Live Gym 7 battle stands: Torkoal 50, Camerupt 50, Magmortar 51, Arcanine 51, Ceruledge 52, Coalossal 53; TM61 Will-O-Wisp + Badge 7.)
[portrait: BRANN, happy]
[name: Brann] Iron only holds an edge after the fire! Take Badge Seven, \PN.
[name: Brann] You stood right in the furnace draft and never once lost your footing—that's real craft.
[portrait: BRANN, serious]
[name: Brann] Wait—a miner just ran in from the Ashmarch. A kid in an orange jacket walked straight into Daro's ambush alone!
(Fade to black — **CUT TO PLAYABLE POV #2: REID (`Loadout 7`)** on Map `660` The Ashmarch!)
```

---

## Map 660 — The Ashmarch (Playable POV #2 — REID · `Loadout 7` · `RB_CH7_STEP == 1` → `2` · Scene 7.2)

### EV "RB Reid POV — Start on the Ashmarch" (Autorun at `[95, 35]` · `RB_CH7_STEP == 1`)
```
(Title Banner: "SIDE STORY — THE ASHMARCH / REID". Player controls REID with his 5-Pokémon Lv 49 team & own Bag.)
[portrait: REID, sad]
[name: Reid] Six to zero in Lumen. Didn't even scratch Ilana's lead. And Mina saw every second of it.
[portrait: REID, serious]
[name: Reid] Then Roman chewed through my team on Sunbleach Flats without even switching out his opener.
[portrait: REID, angry]
[name: Reid] Everybody keeps looking past me for \PN! 'Sit tight, Reid—\PN will handle it!'
[portrait: REID, serious]
[name: Reid] Not tonight. I clear Daro's ambush off the Ashmarch myself, and nobody calls me dead weight again.
(Reid walks west along the ash road `[95,35] → [60,35]`, fighting optional Ashkaar scouts or walking straight into Daro's squad at `[58, 35]`.)
```

### EV "RB Reid POV — Daro's Ambush & Ilana's Hand" (Touch `[58, 34..37]` · `RB_CH7_STEP == 1` → `2`)
```
[portrait: DARO, smug]
[name: Daro] Well, look who wandered off the leash! Didn't you fold in Lumen, orange jacket?
[name: Daro] Heard some grey-coat kid flattened you on Sunbleach Flats too. Looking for a third beating?
[portrait: REID, angry]
[name: Reid] Keep my name out of your mouth and send 'em out!

BATTLE: [:RADICAL_DARO, "Radical Squad", 2] — Field: :VOLCANIC · 3 mons at Lv 47–50 (winnable! canLose = true)

(WIN OR LOSE: Six MORE radicals step down from the ash ridge, surrounding Reid's exhausted team.)
[portrait: REID, panic]
[name: Reid] Wait—there's six more on the ridge?! Stoutland—hold on—don't drop now—!
(SE: Anim/Psychic — A brilliant crescent barrier flashes between Reid and the radicals. Ilana steps calmly out of the ash fog beside her Gardevoir.)
[portrait: ILANA, neutral]
[name: Ilana] Step back. Your quarrel is not with a circuit runner.
[portrait: DARO, angry]
[name: Daro] Directorate fixer?! Tch—pull back, boys! We're not tangling with her Gardevoir in open ash!
(Daro's squad retreats north into the ash.)
[portrait: REID, angry]
[name: Reid] ...I didn't ask for your help! You're the one who wrecked my team in Lumen—in front of my sister!
[portrait: ILANA, neutral]
[name: Ilana] I didn't wreck your team, Reid. I showed you the gap between enthusiasm and preparation.
[name: Ilana] And just now you stood down six armed radicals with an exhausted team without taking a step back.
[portrait: ILANA, happy]
[name: Ilana] Look at the road behind you. Crownhaven already picked \PN as its favorite story.
[name: Ilana] Roman barely remembers your name. Meanwhile Mina's block in Lumen still flickers dark every midnight.
[portrait: ILANA, neutral]
[name: Ilana] The Wardens hand out speeches and tin badges. Director Orin hands out power—and I deliver results.
[portrait: ILANA, happy]
[name: Ilana] Stop being \PN's warm-up act, Reid. Take my hand, and come work where results actually matter.

> Refuse Ilana — walk back to Cindervault alone (`cancel=0` safe default)
  [portrait: REID, sad]
  [name: Reid] ...No. I'm not trading my friends for a clean coat.
  [portrait: REID, serious]
  [name: Reid] Whatever's broken in Lumen, I'll fix it without selling out \PN.
  [portrait: ILANA, neutral]
  [name: Ilana] Admirable. And exhausting.
  [portrait: ILANA, happy]
  [name: Ilana] Nobody asked you to betray anyone tonight, Reid. Just remember who actually showed up on this road.
  [name: Ilana] When tin badges stop feeling like enough, you know which frequency to call.
  (Ilana turns and vanishes into the drifting ash.)
  [portrait: REID, sad]
  [name: Reid] ...Shut up. I don't need her. I don't need ANY of them...
  (Fade to black — `pf_interlude_end` — **RETURN CONTROL TO PLAYER** outside Cindervault Gym `240`, `RB_CH7_STEP = 2`, `V102 STORY_CHAPTER = 8`! Ashmarch `660` → Ironway `661` → Ore-Bridge `635` → Ironreach `260` open!)
> Take Ilana's hand on the spot
  [portrait: REID, sad]
  [name: Reid] ...Mina's block is still dark. And I'm sick of losing with nothing to show for it.
  [portrait: REID, serious]
  [name: Reid] If Orin can put Lumen's lights back on—fine. Give me the coat.
  [portrait: ILANA, happy]
  [name: Ilana] A sensible choice, Reid. Come—we have a great deal to prepare before \PN reaches Ironreach.
  (`pf_interlude_end` -> `Prismfall.game_over(:GO_RB_ASHMARCH_SIGN)` — *"The Fixer's Offer"*)
```

---

## Chapter 7 Sidequests & Octave #3
- **Travelling Octave #3 (Flareon Specialist · Map `641` Lake Sallow, `[18, 27]`):** Volcanic sulfur-pool test (`Flareon 51`); banks the **Fire Stone** for Act IV's Gift Eevee!
- **Cindervault Move Relearner & Nature Mint Clerk (`Map 240` Slag Ward):** Unlocks Heart Scale relearning and Battle-Only Nature Mints before Ironreach.
- **Open-Mat Dojo (`Cap 55` Catch-Up Mentor):** Available in Cindervault's sparring yard for fast team leveling.
