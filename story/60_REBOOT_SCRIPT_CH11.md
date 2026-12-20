# Reboot Script — Chapter 11: "Stormwatch Spire" (Mast Glacier → Airship Windcutter → Skyreach → Mila POV)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §6, §12.1–12.2, §12.7–12.9).
> **Chapter State:** `V101 STORY_ACT = 3`, `V102 STORY_CHAPTER = 11`, `V160 RB_CH11_STEP`, `Cap = 67` (Odessa · Gym 11 · Flying Doubles).
> **Playable POV #3:** **MILA (`Loadout 8`, Lv 64 · 5 mons: Frosmoth, Sawsbuck-Winter, Mudsdale, Braviary, Beartic · Bag `{HYPERPOTION: 3, FULLHEAL: 1, REVIVE: 1}`)** climbing Stormwatch Spire (`744 → 745 → 746`)!
> **Exact Built Route:** `720` Thane's Sled-Road → `721` Mast Glacier → `730` Anchorhold → `733` Airship Windcutter Deck → `320` Skyreach Mast Ward → `324` Skybridge Ward → `333` Skyreach Gym → `744–746` Stormwatch Spire (Mila POV) → `740` Conductors' Causeway → `741` Wired Wood → `752` Looking-Glass Wood.

---

## Map 730 — Anchorhold (Windcutter Berth `[27, 13]`)

### EV "RB Windcutter Boarding" (`RB_CH11_STEP == 0`)
```
[name: Windcutter Captain] War-sleds are already clanking down the glacier behind you! Odessa's clipper is the last hull flying out.
[name: Windcutter Captain] Lines are hot and the gale's holding—ready to board the Windcutter for Skyreach, \PN?
> Board the Windcutter for Skyreach.
> Give me a minute.
```

---

## Map 733 — Airship Windcutter - Deck (Mid-Air · `pano_skyreach_clouds` · Spawn `[11, 11]` · Solis `[21, 11]`)

### EV "RB Dr. Solis Mid-Air Boarding Battle" (Autorun on boarding from Anchorhold `730` · `RB_CH11_STEP == 0` → `1` · Scene 11.1)
```
(Open sky clouds race past the deck rail. A gleaming Directorate interceptor descends beside the starboard rail; Dr. Solis steps calmly onto the planks at [21, 11].)
[portrait: MILA, shocked]
[name: Mila] Hold the rail—Directorate interceptor off starboard! Who flies into a sixty-knot crosswind like that?!
[portrait: SOLIS, neutral]
[name: Dr. Solis] Good afternoon, \PN. Excuse the unscheduled boarding—the turbulence at this ceiling is quite bracing.
[portrait: SOLIS, serious]
[name: Dr. Solis] Director Orin would prefer Tessa's incomplete Ossuary rubbings did not reach Skyreach's broadcast tower.
[name: Dr. Solis] Broadcast half-understood ruin texts to seven frightened kingdoms, and you will ignite a border war by dusk.
[portrait: SOLIS, neutral]
[name: Dr. Solis] Hand over the folio peacefully, and my escort will guide your clipper safely into Zenith airspace.
[portrait: MILA, angry]
[name: Mila] Ignite a war?! You just woke a sea god under Lake Rime and wrote it down as FIELD DATA!
[portrait: MILA, serious]
[name: Mila] Not a chance, Doc! Crownhaven's spent ten years burying the truth—you're not shutting us up in mid-air!
[portrait: SOLIS, serious]
[name: Dr. Solis] Pity. I had hoped reason might prevail at altitude. Very well—let us collect a second dataset.

BATTLE: [:DOCTOR_SOLIS, "Dr. Solis", 1] — Field: :MOUNTAIN · 6 mons at Lv 65–68 (canLose = false)

[portrait: SOLIS, shocked]
[name: Dr. Solis] ...Fascinating. Your team's oxygen-thin adaptation exceeds every projection in my ledger.
[portrait: SOLIS, serious]
[name: Dr. Solis] My propulsion fins are icing over—retreating. Enjoy the clouds while Skyreach's airspace remains open.
(Solis's skiff banks sharply away into the storm clouds.)
[portrait: MILA, happy]
[name: Mila] Ha! Let him chew on that dataset! Look ahead, \PN—Skyreach's brass masts are breaking through the fog!
(Transfer to `Map 320` Skyreach - Mast Ward `[20, 32]`. SET `RB_CH11_STEP = 1`.)
```

---

## Map 320 / 333 — Skyreach Mast Ward & Gym (Gym 11 · Flying Doubles · Cap 67 · Warden Odessa)

### EV "RB Odessa & Roman's Evacuation & Cut to Mila POV" (Mast Ward `[20, 13]` · `RB_CH11_STEP == 1` → `2` · Scene 11.2)
```
(Warden Odessa directs civilian skiffs off the gale deck while Roman leans unbothered beside her railing; two loud Directorate Air-Marshals puff up at the approach.)
[portrait: ODESSA, happy]
[name: Odessa] Welcome to Skyreach, \PN! Watch your boots—Mandate warrants are blowing up the Tetherline like gulls.
[portrait: ODESSA, serious]
[name: Odessa] I'm scrambling civilian skiffs off the lower decks before Crownhaven tries to lock my gantries.
[portrait: MILA, shocked]
[name: Mila] Wait—ROMAN?! What on earth are YOU doing standing beside Warden Odessa?!
[portrait: ROMAN, deadpan]
[name: Roman] Relax, Frostwick. I'm not here for a reunion hug. I just prefer my skyways un-drowned.
[portrait: ODESSA, happy]
[name: Odessa] Easy, kid. He talks like a cranky tax auditor, but he cleared three civilian piers before breakfast.
[name: Air-Marshal Vance] HALT, CITIZENS! Directorate Flight Authority! Step clear of the Gym terrace immediately!
[name: Air-Marshal Cragg] You're looking at top graduates of Crownhaven's Sky-Guard! Sixty combined flight hours of elite—
[portrait: ODESSA, deadpan]
[name: Odessa] Sixty hours combined? Cute. That's almost a slow Tuesday up here.
[portrait: ROMAN, deadpan]
[name: Roman] Thirty each. Assuming neither of them got airsick on the Tetherline lift.
[name: Air-Marshal Vance] How DARE—we have regulation brass megaphones AND stamped impound warrants! Stand down or—
(Odessa and Roman share one razor-sharp, completely unbothered sideways glance.)
[portrait: ODESSA, smug]
[name: Odessa] Left collar or right collar, city boy?
[portrait: ROMAN, smug]
[name: Roman] I'll take the one waving the clipboard. You take the louder one.
(SE: Fly, Cries/KILOWATTREL, Cries/WEAVILE — One effortless tailwind gust and one clean slash bisect the megaphone and send both warrants flying into the clouds!)
[name: Air-Marshal Vance] GAAH—MY HAT! MY WARRANT—IT'S BLOWING STRAIGHT INTO ISENMAR!!
[name: Air-Marshal Cragg] WAIT—MY MEGAPHONE'S IN TWO HALVES! TACTICAL DESCENT—RETREAT!!
(Both Air-Marshals bolt down the terrace steps in a panic.)
[portrait: ODESSA, happy]
[name: Odessa] Crisp tailwind, clean clip. Ten out of ten form.
[portrait: ROMAN, deadpan]
[name: Roman] Sloppy dismount from the loud one. Seven out of ten. Do try to keep up, \PN.
[portrait: MILA, shocked]
[name: Mila] ...Did you two just bounce two Mandate Marshals off the terrace without breaking stride?!
[portrait: ROMAN, smug]
[name: Roman] Don't look so impressed, Frostwick. I'll keep the lower skybridge quiet—you have a spire to climb.
[portrait: MILA, serious]
[name: Mila] Warden Odessa, give me Stormwatch Spire! I'll broadcast Tessa's proof to all seven kingdoms while \PN fights you!
[portrait: ODESSA, happy]
[name: Odessa] Bold kid. Catch my master roof key—and watch your tail, Vex's crew was sniffing around the Skybridge lift!
[portrait: MILA, angry]
[name: Mila] Vex can eat a Blizzard if he touches my relay! Hold the deck, \PN—I'm going up!
(Fade to black — **CUT TO PLAYABLE POV #3: MILA (`Loadout 8`)** at `Map 744` Stormwatch Spire 1F `[10, 22]`!)
```

---

## Maps 744 → 745 → 746 — Stormwatch Spire (Playable POV #3 — MILA · `Loadout 8` · Wilds OFF · Scene 11.3)

### EV "RB Mila POV Start" (Map `744` 1F `[10, 22]`)
```
[portrait: MILA, serious]
[name: Mila] Alright... Tessa's rubbings tucked dry, Gran's stove pin on my collar. Two flights to the roof switchboard.
[portrait: MILA, happy]
[name: Mila] Hear that gale outside, Frosmoth? Feels just like Frostwick's ridge. Stay sharp—let's climb!
```

### EV "RB Mila vs. Vex at the Switchboard" (Map `746` Roof `[17, 20]` · `RB_CH11_STEP == 1` → `2`)
```
(Title Banner: "SIDE STORY — STORMWATCH SPIRE / MILA". Mila climbs 744 → 745 → 746 Roof where Vex is wiring a siphon clamp onto the Sky Plate relay!)
[portrait: VEX, smug]
[name: Vex] Well, well—the frost-kid from the ridge! All by yourself without your shiny circuit escort?
[portrait: VEX, smug]
[name: Vex] Figured I'd clamp a siphon onto Skyreach's Sky Plate relay while Odessa's busy playing ferry captain!
[portrait: MILA, angry]
[name: Mila] Get your greasy hands off that switchboard, Vex! I didn't hike out of a whiteout to watch you mute seven kingdoms!
[portrait: MILA, serious]
[name: Mila] Crownhaven treated Frostwick like a footnote my whole life. Tonight EVERY receiver in Velmora hears the truth!
[portrait: VEX, angry]
[name: Vex] Big mouth for a kid standing on an icy roof! Fine—let's see if your frost holds up in a stormfront!

BATTLE: [:FIXER_VEX, "Vex", 4] — Field: :STORMFRONT · 5 mons at Lv 64–67 (canLose = true!)

(WIN OR LOSE: SE: Anim/Blizzard — Mila blasts Vex's siphon clamp to frosted scrap and slams Odessa's master relay switch!)
[portrait: MILA, angry]
[name: Mila] Frosmoth—BLIZZARD right onto the siphon clamp! Now flip Odessa's master relay!
(SE: Phone — Tessa's Ossuary survey proofs surge live across every Velmora receiver!)
[name: Broadcast Relay] Tessa's Ossuary proofs surge live across every Velmora receiver—from Ferrow's docks to Ashkaar's forts!
[portrait: VEX, shocked]
[name: Vex] Crazy frost-brat! You just froze my siphon clean through the housing!
[portrait: VEX, angry]
[name: Vex] Laugh while you can! Orin's already hijacking the carrier wave—by midnight you're ALL wanted fugitives!
(Vex leaps onto a zip-glider off the spire.)
(Fade to black — **RETURN CONTROL TO PLAYER** outside Skyreach Gym on `Map 320` `[20, 14]`, `RB_CH11_STEP = 2`!)
[portrait: ODESSA, happy]
[name: Odessa] Mila's broadcast hit every mast in Velmora like a thunderclap! Half the region's finally wide awake.
[portrait: ODESSA, serious]
[name: Odessa] Of course, Orin stole the frequency thirty seconds later to brand our whole crew Mandate fugitives.
[portrait: ODESSA, smug]
[name: Odessa] Good thing you fly well under pressure. Step inside Skyreach Gym—you still owe me a Doubles match for Badge Eleven!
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
- **Travelling Octave #5 (Jolteon Specialist · Map `324` Skybridge Ward `[26, 13]`):** High-altitude storm duel (`Jolteon 66`); banks the **Thunder Stone** for Act IV's Gift Eevee!
- **Skyreach Airship Fast-Travel Pass (`Map 320` Gale Post Hall `[31, 18]`):** Unlocks fast skiff hops between unlocked Act I–III ports!
