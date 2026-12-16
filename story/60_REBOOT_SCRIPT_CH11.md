# Reboot Script — Chapter 11: "Stormwatch Spire" (Mast Glacier → Airship Windcutter → Skyreach → Mila POV)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §6, §12.1–12.2, §12.7–12.9).
> **Chapter State:** `V101 STORY_ACT = 3`, `V102 STORY_CHAPTER = 11`, `V160 RB_CH11_STEP`, `Cap = 67` (Odessa · Gym 11 · Flying Doubles).
> **Playable POV #3:** **MILA (`Loadout 8`, Lv 64 · 5 mons: Frosmoth, Sawsbuck-Winter, Mudsdale, Braviary, Beartic · Bag `{HYPERPOTION: 3, FULLHEAL: 1, REVIVE: 1}`)** climbing Stormwatch Spire (`744 → 745 → 746`)!
> **Exact Built Route:** `720` Thane's Sled-Road → `721` Mast Glacier → `730` Anchorhold → `733` Airship Windcutter Deck (new Gemini map!) → `320` Skyreach Mast Ward → `324` Skybridge Ward → `333` Skyreach Gym → `744–746` Stormwatch Spire (Mila POV) → `740` Conductors' Causeway → `741` Wired Wood → `752` Looking-Glass Wood.

---

## Map 733 — Airship Windcutter - Deck (Mid-Air · `pano_skyreach_clouds` · Spawn `[11, 11]` · Solis `[22, 11]`)

### EV "RB Dr. Solis Mid-Air Boarding Battle" (Autorun on boarding from Anchorhold `730` · `RB_CH11_STEP == 0` → `1` · Scene 11.1)
```
(Open sky clouds race past the deck rail. A gleaming Directorate interceptor descends beside the starboard rail; Dr. Solis steps calmly onto the planks at [22, 11].)
[portrait: SOLIS, neutral]
[name: Dr. Solis] Good afternoon, \PN. Director Orin would prefer Tessa's Ossuary rubbings didn't reach Skyreach's broadcast tower.
[portrait: SOLIS, serious]
[name: Dr. Solis] Hand over the folio peacefully, and we'll escort your ship safely into Zenith airspace.
[portrait: MILA, angry]
[name: Mila] Not a chance! You just cracked half of Isenmar's coast—you're not shutting us up in mid-air!

BATTLE: [:DOCTOR_SOLIS, "Dr. Solis", 1] — Field: :MOUNTAIN / :SKY · 6 mons at Lv 65–68 (Porygon-Z 65, Beheeyem 65, Klinklang 66, Vikavolt 66, Reuniclus 67, Archaludon 68; canLose = false)

[portrait: SOLIS, shocked]
[name: Dr. Solis] ...Remarkable tactical adaptation at altitude. My thrusters are icing over—retreating!
(Solis's skiff banks sharply away into the storm clouds; the Windcutter drops cleanly toward Skyreach's lower gantries!)
(Transfer to `Map 320` Skyreach - Mast Ward `[20, 32]`. SET `RB_CH11_STEP = 1`.)
```

---

## Map 320 / 333 — Skyreach Gym (Gym 11 · Flying Doubles · Cap 67 · Warden Odessa)

### EV "RB Odessa's Evacuation & Cut to Mila POV" (First entry to Skyreach Gym `[20, 10]` · `RB_CH11_STEP == 1` → `2` · Scene 11.2)
```
(Warden Odessa directs two sky-couriers off the gale deck as you and Mila arrive.)
[portrait: ODESSA, serious]
[name: Odessa] Mandate warrants are coming up the Tetherline—I'm scrambling evacuation skiffs for civilians right now.
[portrait: MILA, serious]
[name: Mila] Warden Odessa, give me access to Stormwatch Spire (`744–746`)! I'll broadcast Tessa's Ossuary proof across all seven kingdoms while \PN challenges you!
[portrait: ODESSA, happy]
[name: Odessa] Bold kid. Take my roof switchboard key—and watch out, Vex's crew was spotted near the Skybridge lift!
(Fade to black — **CUT TO PLAYABLE POV #3: MILA (`Loadout 8`)** at `Map 744` Stormwatch Spire 1F `[10, 22]`!)
```

---

## Maps 744 → 745 → 746 — Stormwatch Spire (Playable POV #3 — MILA · `Loadout 8` · Wilds OFF · Scene 11.3)

### EV "RB Mila vs. Vex at the Switchboard" (Map `746` Roof `[17, 21]` · `RB_CH11_STEP == 1` → `2`)
```
(Title Banner: "SIDE STORY — MILA · STORMWATCH SPIRE". Mila climbs 744 [9,5] → 745 [15,5] → 746 Roof [17,21] where Vex is wiring a siphon clamp onto the Sky Plate relay!)
[portrait: VEX, smug]
[name: Vex] Well well—the frost-kid from the ridge! Thought I'd snag Skyreach's Sky Plate while Odessa's busy!
[portrait: MILA, angry]
[name: Mila] Get your hands off that relay, Vex! Every kingdom in Velmora is about to hear what Orin's really doing!

BATTLE: [:FIXER_VEX, "Vex", 4] — Field: :SKY / :WINDY · 5 mons at Lv 64–67 (canLose = true!)

(WIN OR LOSE: Mila slams her Frosmoth's Blizzard straight into Vex's siphon clamp—shattering it—and flips Odessa's master broadcast switch!)
(SE: radio_chime — Across Velmora's receivers, Tessa's Ossuary survey proofs broadcast live!)
[portrait: VEX, angry]
[name: Vex] Crazy frost-brat! You just fried my siphon! Wait till Orin spins this—you're ALL wanted fugitives!
(Vex leaps onto a zip-glider off the spire.)
(Fade to black — **RETURN CONTROL TO PLAYER** inside Skyreach Gym `333` for Odessa's live Gym 11 Doubles battle!)
```

### EV "RB Odessa Post-Gym — Fugitives to Antumbra" (`RB_CH11_STEP == 2` → `3`)
```
(Live Gym 11 Doubles battle stands: Pelipper 65, Noivern 65, Pidgeot 66, Oricorio 67, Kilowattrel 67, Corviknight 69; TM51 Roost + Badge 11.)
[portrait: ODESSA, serious]
[name: Odessa] Well flown, \PN—Badge Eleven is yours!
[portrait: ODESSA, serious]
[name: Odessa] Bad news: Orin hijacked the same frequency thirty seconds after Mila's broadcast. He branded your whole crew Mandate fugitives.
[portrait: ODESSA, happy]
[name: Odessa] Take my Mirror Mere Gate A key. Slip through Conductors' Causeway (`740`) and Looking-Glass Wood (`752`) into Antumbra—Warden Ilsa in Lucent will hear you out.
(SET `RB_CH11_STEP = 3`, `V102 STORY_CHAPTER = 12`.)
```

---

## Chapter 11 Sidequests & Octave #5
- **Travelling Octave #5 (Jolteon Specialist · Map `324` Skybridge Ward `[22, 11]`):** High-altitude storm duel (`Jolteon 66`); banks the **Thunder Stone** for Act IV's Gift Eevee!
- **Skyreach Airship Fast-Travel Pass (`Map 320` Gale Post Hall `[31, 18]`):** Unlocks fast skiff hops between unlocked Act I–III ports!
