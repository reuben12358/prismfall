# Script: Chapter 6, part 1 — "Static in the Dark" (Darkened Lumen City, Voltaic Sluiceworks, Gym 4 Rook Calder)

> **SUPERSEDED (2026-12-26).** This is the story before the December reboot: do not build, cite or review from it. The built story is `story/50` to `70_REBOOT_SCRIPT_*.md`; the story that ships is v8 (`CANON.md` section 3). See `CANON.md` at the repository root.

> **In the game:** Chapter 6 opens here, in the Darkened Lumen, and goes on to Duneholt (`26_SCRIPT_CH7.md` is its part 2). Rook's gym is fought in Chapter 5 in the game, so the gym section below is not staged. "Off Camera" and "Sanitation Order" are staged on the Lowlight (608) at dawn, before Juno's goodbye; the Sluiceworks run is not (584 is off the Reedholms in the game), and its Rotom beat is in "Sanitation Order" (`design/REBOOT_PORT.md`). "Off the Air" is the bond quest `CB_ROOK_TAMSIN_2`.
> **Levels and caps** in this script are from when it was written (the 12-07 reboot); the game's are in `design/LEVEL_CURVE.md` and `pbs/trainers.txt`.

> **Final playable script** for Chapter 6, opening **Act II — Imprints** (2026-12-07 Story Reboot).
> **Scope:** Darkened Lumen City (`180` Concourse, `608` Shattered Lowlight, `181` Tenement Steps, `182` Rooftop Lookout), **Voltaic Sluiceworks** (`584/585`, `:SCRAPYARD`), and **Lumen Circuit Gym** (`190–193`, **Gym 4 — Rook Calder**, `:NEON_GRID` emergency half-light).
> **Player Level Cap:** **`44`** (unlocks **`48`** upon earning Badge 5, the **Volt Seal**).
> **Past-Cap Law (Act II+):** First past-cap story clash — **Sabine Kroll's Directorate Enforcers (`Lv 45–46` vs. Cap `44`)**!
> **Traveling Crew:** **PC + Juno + Tamsin**, rallying around shaken **Rook Calder**. At chapter close, **Tamsin** returns to Briarwick braver (carrying Rook's holo-visor & Rotom-relay), and **Rook joins PC + Juno** on the road north to Ossaria!
> **Sources:** `00_OVERVIEW.md`, `03_CAST.md`, `05_ACT_II.md`, `09_MYSTERIES_FORESHADOWING.md`, `10_CHOICES_ENDINGS.md` (`:ch6_lowlight_memorial`), `13_CUTSCENES.md`, `15_COMEDY.md` (Ch6 `"Off Camera"`), `16_SIDEQUESTS_AND_BONDS.md` (`ZE_LOWLIGHT_LAMPS`, `CB_ROOK_TAMSIN_2`, `SQ_GRID_AMPHAROS`, `PD_MAGNEMITE_OUTAGE`, `SQ_DEX_AWNING`).

## Conventions
- **Portrait Cast (Multi-Expression `CAST`):** Juno, Tamsin, Rook, Larch (Gale Post / notes), Kroll (`MERIDIAN_KROLL`, 1-portrait non-main cast).
- **Plain `[name: X]`:** Marlo, Lowlight residents, Mandate officers, Directorate Enforcers, Grid Engineers, Gym Guide, all route/city NPCs.
- **Expressive Dialogue:** Portraits `0px` static; `<= 3` `[emote:]` tags per conversation; **ZERO** emotes or `[bubble:]` tags inside Lowlight shrine scenes or Kroll's confrontation.
- **Gym Call:** `Prismfall.gym_battle(pfm_gym(:LEADER_ROOK), double: false)`.
- **Counter:** `V126` (`CH6_STEP`): `0` waking in darkened Lumen · `1` Lowlight Shrine & Dex's Yamper · `2` "Off Camera" & Rook's Confession · `3` Voltaic Sluiceworks cleared (Rotom healed) · `4` Kroll's Directorate Tag Battle (`Lv 45–46`) & `:ch6_lowlight_memorial` · `5` Gym 4 won (`Volt Seal`, Cap `48`, `Flash`) · `6` Rooftop farewell (`CB_ROOK_TAMSIN_2`, Rook joins crew; `V102 = 7`).

---

# CHAPTER 6 (part 1) — "Static in the Dark"

**Chapter start:** `V101 = 2`, `V102 = 6`, `V126 = 0`.
`CHAPTER CARD: Chapter 6, "Static in the Dark" (ACT II · IMPRINTS).`
The PC wakes in the Lumen Pokémon Center (`183`) three days after the Lowlight Shatter. Outside, Lumen's famous neon billboards are dark.

## Map 180 — Darkened Lumen Concourse (state change; `S115` on)
```
BGM: Lumen City (Dim / Half-Power Acoustic Mix).
(The Concourse is unrecognizably quiet. Giant holographic ads hang dead and black. Along the avenues, Meridian emergency crews escort humming Magnezone and Electrode battery-carts wired to streetlamps. Every freight-lift grille down to Nadir is sealed under a white-and-gold Accord Mandate banner.)
[name: Mandate Officer] Move along. Freight lifts to Nadir are closed under Sovereign Mandate.
[name: Office Worker] My sister lives down in Mirefen. The lifts haven't run since the Shatter.
[name: Office Worker] Nobody will tell us if the lower wards still have power.
[name: Grid Engineer] Half the city's running on backup Electrode banks.
[name: Grid Engineer] Meridian says the Zap Plate is "stabilizing."
[name: Grid Engineer] Then why do my Magnezone keep whining at the Spire?
[name: Pin-Seller] Gala anniversary pins... free. Just take one. I can't look at them.
LIFT-GRILLE (inspect): A brass barrier clamped across the Nadir shaft with a Directorate wax seal.
  Chalked beneath the seal in shaky letters: "WHO BROKE IT?"
```
*(Juno and Tamsin meet the PC at the head of the stairs leading down to Shattered Lowlight.)*
```
[portrait: JUNO, sad] Morning, \PN. Did you sleep at all?
[portrait: TAMSIN, sad] The billboards went out around midnight.
[name: Tamsin] I didn't realize how loud this city was until it stopped humming.
[portrait: JUNO, neutral] We checked the Pokémon Center for Rook. He wasn't in his suite.
[portrait: TAMSIN, neutral] Check Lowlight. He's been sneaking down there before dawn.
[name: Tamsin] I saw kibble dust on his sleeve yesterday.
```

## Map 608 — Shattered Lowlight: **"Three in the Morning"** (autorun on entry, `V126 == 0 → 1`)
```
BGM: none. Only wind, distant Magnezone hum, and a glass chime hanging from a dead wire.
(The amber-glass ring still sleeps beneath Spire's foot. Around the Bleed Veil's edge, residents have built a quiet shrine: stacked Fizzbolt cans, jar-candles, weathered tarps, and twelve names chalked along the curb.)
(Just inside the shimmering Veil stands Dex — frozen mid-wave, Fizzbolt crate on his hip. Curled tightly against his crystallized shoes lies his little Yamper, ears flat, resting its chin on his frozen ankle.)
(Beside the Veil sits a tin bowl of warm kibble, half-eaten. Hooded, unshaven, and stripped of his holo-visor, Rook Calder crouches on the vault step nearby, staring at the ground.)
[portrait: ROOK, sad] ...Hey. You're up early.
[name: Rook] Don't tell the guards I fed him. They say animals near the Veil are a "hazard."
[name: Rook] Little guy won't leave Dex's shoes. Not even when it rains.
SE: Yamper lets out a tiny, stubborn bark and nudges Dex's glass ankle with its nose.
[portrait: TAMSIN, sad] Rook... you've been coming down here at three in the morning?
[portrait: ROOK, sad] Less people awake at three. Less people asking for a selfie.
[name: Rook] Besides... somebody has to feed him.
```
**DEX & YAMPER** (inspect inside the Bleed Veil; the PC steps across untouched)
```
[You step cleanly through the shimmering Veil, your foreign Starter padding quietly at your heel. Yamper lifts its ears, recognizes your Starter from Shatter night, and trots two steps forward to touch noses with a soft, grateful tail-wag—before curling straight back against Dex's frozen shoes.]
[You rest your palm gently on Dex's crystallized shoulder.]
SE: a single low, colorless chime — vibrating right beneath your sternum.
[For three heartbeats, the cold glass turns faintly warm beneath your fingers.]
[Like a windowpane with morning sunlight pressing from the other side.]
WAIT 60.
[You step back. The warmth fades. Dex hasn't moved — yet Yamper presses closer to his shoe, as if it felt the heat too.]
[name: Marlo] [lighting a jar-candle at the curb] You walked right in again—and that little partner of yours didn't even blink.
[name: Marlo] If he can hear anything in there... tell him his mum kept his jacket warm, and Mira's still got his spare bottle caps.
```
*(Homecoming waking seed! Also hooks sidequests **`ZE_LOWLIGHT_LAMPS`** [Marlo's shrine lanterns] and **`SQ_DEX_AWNING`** [building a rainproof awning with Lowlight carpenters over Dex's memorial & Yamper]!)*
```
V126 = 1.
```

## Map 181 — Lowlight Noodle Counter (Safe House): **"Off Camera"** & Rook's Confession (`V126 == 1 → 2`)
*(Warm character comedy BEFORE the Sluiceworks crisis and Kroll's raid — `15_COMEDY.md` Ch6!)*
```
[A shuttered corner café lit by two battery lanterns. Tamsin sets a plate of buttered toast in front of Rook. His cracked Rotom-drone lies dark on the table beside an unopened Poké Ball.]
[portrait: ROOK, sad] Okay, hold on—I'm off-camera. Like, completely off-camera. I haven't eaten a meal without a blinking tally-light since I was fourteen.
[portrait: ROOK, panic] [emote: sweat] What's the angle?! Do I just... chew? No "first bite reaction"? No "hit the chime if you like sourdough"?
> Just eat the toast.
  [portrait: ROOK, neutral] [takes one cautious bite] ...
  [portrait: ROOK, happy] Okay, nine out of ten, golden crust, subtle butter, crunch holds up—wait, stop, I'm doing the cadence again!
> Rate it out of ten.
  [portrait: ROOK, deadpan] Do NOT enable me, \PN. I'm in active recovery from ten million subscribers.
  [portrait: ROOK, neutral] [takes a bite] ...Eight-point-five. Needs bramble jam. Don't clip that.
> ...
  [portrait: ROOK, panic] Why is your silence somehow louder than forty thousand angry chat comments?!
[portrait: TAMSIN, deadpan] It IS good toast, though. Eat it before it goes cold—and stop tapping your foot like a metronome.
[Rook sets the crust down slowly. The bright fast-talk drains out of his shoulders all at once.]
[portrait: ROOK, sad] Look. You guys shouldn't be burning daylight waiting on my Gym.
[name: Rook] You heard Larch on that balcony. I never even held the Zap Plate.
[portrait: JUNO, shocked] [emote: exclaim] Wait—for real?! You're the Electric Warden of Zenith!
[portrait: ROOK, sad] On paper. Five years back my parents' appliance repair shop on fourth tier went under the month Lattice rates doubled.
[name: Rook] Voss's legal office cleared every debt in one afternoon—didn't even raise their voices.
[name: Rook] All I had to do was strap on the visor, yell "Stay charged!" for the feed, and let Spire "store" the Zap Plate under lock.
[portrait: TAMSIN, angry] That's why your Gym cradle felt stone-cold on Gala night. They bought your grin and chained your city's power behind glass.
[portrait: ROOK, sad] Yeah. A cardboard Warden for a neon city.
[He taps the scuffed Poké Ball resting beside his dark chrome drone.]
[name: Rook] And Rotom... Rotom's plasma body took that Zap-Plate arc straight through the lens trying to shield my face.
[name: Rook] Won't come out of its ball since the vault blew. Won't even buzz near a toaster.
[name: Rook] What kind of Electric Warden breaks his own partner for a livestream?
[portrait: JUNO, neutral] Wait—look, Professor Larch sent a Gale Post note this morning! Her handwriting's crooked so you know she ran!
[Juno unfolds a hasty oil-stained diagram stamped VOLTAIC SLUICEWORKS — SUB-LEVEL 2.]
[name: Juno] The Shatter overload tripped the old hydro-grid right under Lowlight.
[name: Juno] A whole nest of wild Ampharos and Magnemite is trapped down there, panicking in live runoff static.
[name: Juno] If they blow the backup breakers, the last warm tenements in Lowlight go freezing dark tonight.
[portrait: TAMSIN, neutral] Stand up, Calder. Leave the holo-visor right here on the table.
[name: Tamsin] Nobody's filming, nobody's rating your posture. Just go help them.
[portrait: ROOK, neutral] ...Yeah. Okay. No visor. No intro. Let's move.
PARTY JOIN: ROOK accompanies PC + JUNO + TAMSIN to the Voltaic Sluiceworks!
V126 = 2.
QUEST LOG: "Static in the Dark" — Descend into the Voltaic Sluiceworks (584/585) with Rook, Juno, and Tamsin to calm the grid nest.
```

## Maps 584/585 — Voltaic Sluiceworks (`:SCRAPYARD`, Emergency Run)
*(Sidequests **`SQ_GRID_AMPHAROS`** [guiding voluntary Ampharos beacons to warm Lowlight tenements] and **`PD_MAGNEMITE_OUTAGE`** [untangling a panicked Magnemite swarm magnetized to a stalled tram] trigger across 584 and the Concourse tram spur!)*
```
BUILDER'S PLATE (dead turbine, 584): "VOLTAIC SLUICE No. 1 — AF 289 — DESIGN: I. LARCH."
  Scratched underneath in tiny letters: SORRY.
[portrait: JUNO, sad] Wait... Professor Larch built this turbine? Why did she scratch "sorry" on it?
[portrait: ROOK, neutral] Ask her when we catch up with her. Watch the water — live busbars ahead.
```
**EV "No Cameras, Just Static"** (585, Generator Hall; `V126 == 2 → 3`)
```
(Sub-level 2 floods ankle-deep with sparking runoff. On the catwalk above the main breaker, a frantic Ampharos flashes blinding distress pulses while a ring of stressed Magnemite snaps blue arcs across the pipes.)
(The wild Pokémon panic at the metallic glare of Rook's jacket zipper — charging a wild Discharge!)
[portrait: TAMSIN, panic] The catwalk's about to short out! Get back!
(Rook steps IN FRONT of Tamsin and Juno, tearing off his metal-zipped jacket and throwing it aside, standing in a plain t-shirt with empty hands raised.)
[portrait: ROOK, angry] Hey! Eyes on me, big guy! Look — no lenses, no collars, no stream!
[name: Rook] Just me! Come on — hit ME if you're scared, not them!
(The Ampharos hesitates — a stray arc jumps off a cracked pipe toward Rook's chest.)
(On Rook's belt, his scuffed Poké Ball rattles violently — pops open on its own!)
SE: Crisp cyan plasma-snap! `Pokemon.play_cry(:ROTOM)`!
(Rotom rockets straight out of the ball, blazing bright clean blue, intercepts the stray arc with its plasma body, and spins happily once around Ampharos's tail-orb!)
[portrait: ROOK, shocked] [emote: exclaim] Rotom?! You came out!
SE: Rotom chirps a bright three-note melody and nudges Rook's cheek, showering harmless sparks.
[portrait: TAMSIN, happy] Look at that. It wasn't waiting for a camera.
[name: Tamsin] It was waiting for YOU.
(You step forward beside Ampharos. Your chest shard hums once; the wild static settles. Ampharos lowers its tail-beacon into a warm, steady lighthouse glow.)
BATTLE (Wild Calm / Multi-Enemy): Static-Panicked AMPHAROS (Lv 43) & MAGNETON (Lv 43) on `:SCRAPYARD`.
  (Calmed cleanly! Ampharos and its Magnemite flock settle around the dry turbines, restoring steady warm amber light to Lowlight's tenement grid!)
[portrait: ROOK, happy] Look at the gauges — Lowlight's block heaters are back in the green!
[name: Rook] Rotom... I'm sorry I ever put you in a studio.
(Rotom zaps Rook's hair straight up on end and giggles in static.)
[portrait: JUNO, happy] [emote: music] Okay, THAT'S adorable.
V126 = 3.
```

## Map 608 — Shattered Lowlight: **"Sanitation Order"** (PAST-CAP TAG BATTLE `Lv 45–46` vs. Cap `44`!)
*(STRICT NO-JOKES ZONE begins as the squad climbs back into Lowlight alley!)*
```
BGM: Meridian Directorate March (tense low strings).
(Four white-and-gold Directorate Enforcers have erected steel crowd-barriers across Dex's alley. A neat, smiling woman in a tailored slate-grey Meridian Special Accounts coat stands beside a clipboard, watching an Enforcer shoo Yamper away from Dex's glass shoes.)
(Yamper growls low, refusing to budge an inch, tiny sparks crackling on its ruff.)
[portrait: KROLL, neutral] Do be careful with the dog, Sergeant.
[name: Sabine Kroll] Public relations is delicate enough without an injured pet on the feeds.
[portrait: ROOK, angry] Hey! Back off! Who are you?!
[portrait: KROLL, happy] Sabine Kroll, Meridian Special Accounts. Lovely to meet you off-air, Warden Calder.
[name: Sabine Kroll] Under Article Four of the Sovereign Mandate, this alley is now a sealed site.
[name: Sabine Kroll] Unlicensed shrines and stray Pokémon interfere with public sanitation.
[name: Sabine Kroll] We'll relocate the glass figures to Spire Storage by dusk.
[portrait: JUNO, angry] "Glass figures"?! His name is DEX! He's twelve years old!
[portrait: KROLL, neutral] A tragic casualty of the Mourner's vandalism, miss.
[name: Sabine Kroll] Which is precisely why Meridian must secure the site properly.
(You step silently between the Enforcer's Synchro-Collared Electivire and Dex's Yamper.)
[portrait: KROLL, happy] Ah. The Unimprinted guest from the Gala.
[name: Sabine Kroll] Chairman Voss asked that you not be harmed.
[name: Sabine Kroll] Fortunately, my Enforcers only need to clear the alley.
[portrait: ROOK, angry] Not while I'm standing here.
[name: Rook] \PN — you with me? Two against two, no cameras, no holding back!
(Rook steps up beside you, Rotom flaring bright cyan beside his shoulder.)
```
```
WARNING: PAST-CAP ENCOUNTER! Directorate Enforcers field Lv 45–46 Pokémon (Player Cap: 44)!
TAG BATTLE: PC + ROOK (Kilowattrel 43, Luxray 44, Rotom-Wash 44)
        vs. MERIDIAN_DIRECTORATE "Enforcer Vance" (Luxray 45, Magnezone 46, Electivire 46 — Synchro-Collared)
          + MERIDIAN_DIRECTORATE "Enforcer Hale" (Kilowattrel 45, Pawmot 45, Heliolisk 46 — Synchro-Collared)
Field: :BLEED (Alley Edge).
```
```
(WIN: The Synchro-Collared squad drops back, collars flickering red as Rook's Rotom disrupts their sync frequency. Lowlight residents crowd the stairs behind Tamsin and Juno, phones held up in silent witness.)
[portrait: KROLL, neutral] ...Hmm. Unfortunate telemetry.
[name: Sabine Kroll] Very well, Warden Calder. The alley stays open — for today.
[name: Sabine Kroll] Do remember who holds the note on your Gym's power line, though.
[name: Sabine Kroll] Good afternoon, children.
(As Kroll turns on her heel, her voice drops half an octave for a fraction of a second — a cadence you almost recognize from a dark vault.)
MOVE: Kroll and the Directorate Enforcers withdraw up the Concourse stairs.
```
**CHOICE `:ch6_lowlight_memorial`** (kneeling beside Dex's shrine & Yamper; `V126 == 3 → 4`)
```
(Yamper trots over, licks your knuckles once, then curls tightly back against Dex's crystal shoes.)
[portrait: ROOK, sad] They called him a "figure." Like he's furniture.
[name: Rook] \PN... when you touched the glass earlier. You looked like you felt something.
> I'm coming back for him. (promise_dex)
  Script: pf_choose(:ch6_lowlight_memorial, :promise_dex)
  [portrait: ROOK, neutral] ...Yeah. Okay.
  [name: Rook] If you're coming back for him, then I'm going with you to find out how.
  [name: Rook] First, though... you owe me a real Gym match.
> We won't let Meridian erase this alley. (defend_alley)
  Script: pf_choose(:ch6_lowlight_memorial, :defend_alley)
  [portrait: TAMSIN, neutral] The Lowlight carpenters are already bringing timber for an awning.
  [portrait: ROOK, neutral] Good. And I'm done hiding behind a visor. Meet me at the Gym.
> ... (silent)
  Script: pf_choose(:ch6_lowlight_memorial, :silent)
  [portrait: ROOK, sad] You don't talk much, huh. Still did more than I did in five years.
  [name: Rook] Meet me at the Circuit Gym. No crowd. Just us.
V126 = 4.
QUEST LOG: "Static in the Dark" — Challenge Warden Rook Calder at Lumen's Circuit Gym (190–193) for the Volt Seal.
```

## Maps 190–193 — Lumen Circuit Gym (**Gym 4 — Warden Rook Calder**, Cap `44`, `:NEON_GRID` Half-Light)
```
(The gleaming neon arena from Act I now runs on dim emergency strips. No audience stands, no floating spotlights, no camera drones. Only the gentle hum of manual breaker switches and the scent of ozone.)
[name: Gym Guide] No livestream today, challenger! Just half-power switches and real voltage!
[name: Gym Guide] Rook rewired the floor puzzles himself. Electric attacks still surge on the Grid!
```
*(Gym 4 Puzzle: Route emergency half-power cleanly across three manual relay junctions without overloading the Lowlight feed — mirroring Rook learning restraint!)*

### Map 193 — Gym Floor: **Warden Rook Calder** (`V126 == 4 → 5`)
```
(Rook stands center-court in his plain hooded jacket. His holo-visor lies powered-off on the judge's bench. Rotom hovers calmly beside his shoulder, glowing clean steady blue.)
[portrait: ROOK, neutral] Welcome to the Lumen Circuit. Population: two.
[name: Rook] Funny, right? Five years of sold-out streams, and this is my first honest match.
[name: Rook] I don't have the Zap Plate in that cradle. You already know that.
[portrait: ROOK, happy] What I DO have is six partners who stuck with me after the lights went out.
[name: Rook] Show me if a real Warden still lives under all that static, \PN!
```
```
BATTLE: LEADER_ROOK "Warden Rook" (Single Battle — Cap 44 — LOCKED 6-MON TEAM)
  Kilowattrel (41) · Pawmot (42) · Heliolisk (42) · Luxray (43) · Toxtricity [Amped] (43) · Ace: Rotom-Wash (44)
Field: :NEON_GRID (Emergency Half-Light).
Ace Line (sending out Rotom-Wash):
  [portrait: ROOK, happy] No studio lights! Just you and me, partner — show 'em real current!
LoseText: "Ha... yeah. That's what a real match feels like."
```
```
(WIN:)
[portrait: ROOK, happy] Whew. Okay. My hands are shaking and nobody clipped it.
[name: Rook] Feels... actually incredible.
[name: Rook] Take this. You earned it twice over — once in that alley, once right here.
(Received: VOLT SEAL — Badge 5! Player Level Cap raised to 48!)
SE: The Meridian Badge Case on your hip chimes FIVE ascending notes — the fifth pulsing unmistakably brighter, vibrating against your hand.
[portrait: ROOK, shocked] [emote: question] Whoa — hold up. Did your case always pulse like that?
[name: Rook] Five notes, all in a chord? That's not standard badge metal.
[name: Rook] Keep an eye on that thing. Voss never builds anything that pretty for free.
[portrait: ROOK, happy] Oh — and take this Field Manual. HM Flash.
[name: Rook] You'll need it in the Static Tunnels north of the Brass Dunes.
(Received: HM FLASH + TM72 Volt Switch!)
V126 = 5.
```

## Map 182 — Darkened Lumen Rooftop Lookout: **`CB_ROOK_TAMSIN_2` ("Off the Air")** & Crew Shift (`V126 == 5 → 6`)
```
BGM: Quiet Rooftop Strings (warm, gentle twilight).
(Dusk over half-lit Lumen City. Warm amber Ampharos-beacons glow softly from Lowlight's tenement roofs below. Rook leans on the parapet beside Tamsin and Juno. One last switchbox hums beside him.)
[portrait: ROOK, neutral] Last billboard breaker. Ready?
(Rook pulls the heavy iron lever down. The massive holo-screen bearing his grinning face clicks black, revealing real stars above Zenith's skyline for the first time.)
[portrait: TAMSIN, happy] Oh... look at the sky. You can actually see the constellations.
[portrait: ROOK, neutral] I'm coming with you guys. North to Ossaria, then down to Nadir.
[name: Rook] If Meridian's hiding my Plate and pulling stunts like Kroll just pulled...
[name: Rook] I'm not sitting in an empty studio waiting for my next script.
[portrait: JUNO, happy] [emote: heart] Yes! Team Compost gains an electrician!
[portrait: TAMSIN, sad] I have to go back to Briarwick.
[name: Tamsin] Queen Maelis's tax barges are due next week, and the weavers need their Warden.
[name: Tamsin] Not an anxious girl hiding behind silk curtains. A real one.
(Rook unclips his cracked holo-visor and his spare pocket Rotom-relay, holding them out to Tamsin.)
[portrait: ROOK, blush] Here. Hold onto these for me.
[portrait: TAMSIN, shocked] [emote: question] Your visor? Rook, that's worth half a loomhouse—
[portrait: ROOK, happy] Hold onto it so I don't put it back on.
[name: Rook] And the relay's tuned to my backup frequency. If Maelis tries anything...
[name: Rook] Or if you just want to roast how badly I pack socks for the desert. Text me.
[portrait: TAMSIN, blush] ...I'm definitely going to roast your packing, Calder.
[name: Tamsin] Don't forget to eat actual soup on the road. Not toast.
[portrait: ROOK, happy] No promises on the soup!
(Tamsin clutches the visor against her moth-wing shawl, smiles softly at you and Juno, and heads down toward the south coach gate.)
COMPANION SHIFT: TAMSIN returns to Briarwick (`ROOK_TAMSIN_BOND += 2`).
PARTY JOIN: ROOK CALDER (plain hooded jacket, incognito) joins PC + JUNO!
[portrait: JUNO, happy] North up the Meridian Mainline to Duneholt!
[portrait: ROOK, neutral] Wait — Duneholt's in a desert, right? Are my sneakers gonna survive sand?
[portrait: JUNO, smug] Absolutely not! Come on!
QUEST LOG: "Eighteen Roads" — Travel north with Juno and Rook along the Brass Road to Duneholt (Gym 5 — Sahar Ostrand, Cap 48).
V126 = 6. V102 STORY_CHAPTER = 7.
```

---

## Sidequests & Map Events Checklist (Chapter 6 — `5` Quests)
1. **`ZE_LOWLIGHT_LAMPS`** (`Map 608`): Marlo & Dex's shrine lanterns (`S164`).
2. **`SQ_DEX_AWNING`** (`Map 608 / 181`): Help Lowlight carpenters build a rainproof cedar awning over Dex's glass figure & faithful Yamper; rewards `SOFT_SAND` / `SOOTHE_BELL` + `+2 Rook`.
3. **`SQ_GRID_AMPHAROS`** (`Map 584 / 181`): Guide three voluntary Ampharos beacons from the Sluiceworks to Lowlight tenement roofs; restores warm rooftop glow across Map `180/181`.
4. **`PD_MAGNEMITE_OUTAGE`** (`Map 180` Tram Spur): Untangle a panicked Magnemite swarm magnetized to a stalled commuter tram; rewards `MAGNET` + `Event Magnemite`.
5. **`CB_ROOK_TAMSIN_2` (*Off the Air*)** (`Map 182`): Built directly into the rooftop shutdown scene; sets `:rook_tamsin_relay = true` for Act II–V Rotom-letter exchanges.

## Trainers & Data Required (Chapter 6)
- **Past-Cap Directorate Enforcers (`Lv 45–46` vs. Cap `44`):** `MERIDIAN_DIRECTORATE` "Enforcer Vance" (`Luxray 45, Magnezone 46, Electivire 46`) & "Enforcer Hale" (`Kilowattrel 45, Pawmot 45, Heliolisk 46`), tag battle with partner `ROOK_ALLY` (`Kilowattrel 43, Luxray 44, Rotom-Wash 44`).
- **Gym 4 `LEADER_ROOK` (`Cap 44`, `:NEON_GRID`):** `Kilowattrel (41), Pawmot (42), Heliolisk (42), Luxray (43), Toxtricity-Amped (43), Rotom-Wash (44)`.
- **Rewards:** **Volt Seal** (Badge 5, unlocks Cap `48`), `HM FLASH`, `TM72 Volt Switch`.
