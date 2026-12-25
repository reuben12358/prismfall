# Reboot Script — Chapter 4 (Act I Climax): "Lights Out in Lumen" (Lock Road → Lumen City → the Plate Vault)

> **Canonical Lock:** Story Reboot Rev 2.1 (`gemini_recommends/2026-12-15_story-reboot-act1-to-3/PROPOSAL.md`, `design/REBOOT_ACT1_BUILD.md`).
> **Chapter State:** `V101 STORY_ACT = 1`, `V102 STORY_CHAPTER = 4`, `V153 RB_CH4_STEP`, `Cap = 40` (Rook · Gym 4 · Electric).
> **No-Jokes Zone:** From Blackout start (`4.4`) through Morning After (`4.7`), zero comedy and zero comic emotes.
> **Map 180 Anchors (Q5):** League Field Medic at `Map 180 (48, 26)` (Fountain Plaza terrace, free heal during blackout regardless of `#18`); Roman's morning cameo at `Map 180 (28, 46)` (3 tiles east of Pokémon Center door `(25, 45)`).
> **Conventions:** `[portrait: NAME, expr]`, `[name: Name]`, `[emote: kind]`, `> option`, `BATTLE:`, lines `<= 105` chars, zero spoken narration boxes (`WARNING:` only).

---

## Map 186 — Meridian Spire - Gala Hall (Afternoon · BGM: Lumen Promenade)

### EV "Harlan & Zygarde 10% Backstage" (Touch · Map 186 [20, 8] Backstage · Scene 4.1 · Replaces old Gala & Shatter)
```
(Verified reachable via reach.py: Harlan at Map 186 [20, 8], Zygarde 10% at [21, 8] — clear of retired Voss [21, 6].)
(Backstage behind the quiet Exhibition dais, warm bronze light falls through tall glass. A weathered man in a plain dark travel coat — CHAMPION HARLAN — stands near the arched window, gazing out across Lumen's sky-rails.)
(Beside his boot sits a sharp-eyed, black-and-emerald canine Pokémon — ZYGARDE 10% — completely motionless, watching the floor beneath the dais.)
(As you step past the curtain, Zygarde's green hexagons pulse once—quiet, steady—then go still. It makes no sound.)
MOVE: Harlan glances over his shoulder, calm and unhurried.
[portrait: HARLAN, neutral] Lost the main corridor? Exhibition floor's one flight down.
[name: Harlan] ...Four badges on the clip, or working on the fourth?
> Working on Lumen's Gym.
  [portrait: HARLAN, happy] Rook's good. Doesn't waste motion. Listen to his tempo when the lights shift.
> What kind of Pokémon is that?
  [portrait: HARLAN, neutral] An old friend with a long memory. Likes quiet rooms better than crowds.
[portrait: HARLAN, neutral] Ground under this city's humming louder than it did ten years ago.
[name: Harlan] Win your badge cleanly, \PN. And keep your team rested tonight.
(Harlan turns gently back toward the window. Zygarde 10% settles its chin onto its paws without a sound.)
(Set V153 RB_CH4_STEP = 1.)
```

---

## Map 190 — Circuit Gym - Switchroom (Gym 4 · Built · Scene 4.2)

### EV "Gym 4 — Rook" (Built · Cap 40 · Electric · Field: NEON_GRID)
```
(Uses Rook's built Gym 4 event and live team: Kilowattrel 39, Luxray 38, Heliolisk 39, Toxtricity 40, Pawmot 39, Ace: Rotom 40.)
(On victory: awards Badge 4, sets V153 RB_CH4_STEP = 2, transitions Lumen Concourse to night for the Blackout.)
```

---

## Map 183 — Lumen Arcade Dept. Store 1F (Sidequest #18 · Scene 4.3)

### EV "Runaway Arcade Rotom — Sidequest #18" (Action · Map 183 [4, 7] Manager + 3 Rotom at [6, 4], [10, 4], [14, 6])
```
(Verified reachable via reach.py: Map 183 Manager at [4, 7], 3 Rotom at [6, 4], [10, 4], [14, 6] — all 3+ open neighbors, unoccupied. Note: Map 184 has no arrivals; keep all 3 Rotom on Map 183.)
(Three mischievous Rotom zip between the flickering prize cabinets and display terminals, shorting out the Arcade's auxiliary bus!)
[name: Arcade Floor Manager] Those little plasma gremlins bolted out of the basement relays the minute the grid flickered!
[name: Arcade Floor Manager] Coax all three out of the cabinets and I can keep the PC terminals and Mart registers alive all night!
(Player coaxes 3 giggling Rotom on Map 183 at [6, 4], [10, 4], [14, 6]; SE: Cries/ROTOM on each. The third Rotom hovers curiously beside your belt before zipping back to the main console.)
[name: Arcade Floor Manager] Power's steady! Take this Light Clay—our PCs and Mart counters stay open right through the night!
[name: Arcade Floor Manager] Funny—that third Rotom kept staring at your Pokédex.
[name: Arcade Floor Manager] Leave your number; if it still won't settle before the autumn Festival, I'll call with a Rotom Catalog!
(Give LIGHTCLAY; set pfm_flag(:sq18_arcade_rotom_done). Restores PC & Mart during blackout; Rotom joins via phone call at Act III opening!)
```

---

## Map 180 — Lumen City - The Concourse (Night · Blackout · Scene 4.4)

### EV "League Field Medic" (Action at [48, 26] · Available throughout Blackout regardless of #18)
```
(In the center of the Fountain Square beside a glowing battery lantern stands a calm League Field Medic with a triage case.)
[name: League Field Medic] Grid's down across the whole Concourse—don't try walking into trouble with tired partners!
[name: League Field Medic] Hold still two seconds. Let me get your whole team back to full strength.
SE: Heal
(Full party heal — always free during the blackout, independent of #18.)
[name: League Field Medic] All patched up. Stay sharp out there!
```

### EV "The Blackout & The Split" (Autorun on Concourse night entry when V153 == 2 · Choice `:ch4_lumen_split`)
```
(Night over Lumen's Fountain Plaza. Reid, Mina, Tessa, and Mila are catching up near the stone fountain when—)
SE: PC close
(Every floodlight along Meridian Spire snaps dead! Screen tone drops dark: [-50, -50, -38, 20].)
WAIT 16
SE: PC close
(The Concourse streetlamps pop out one by one! Screen tone drops to blackout blue: [-82, -82, -60, 28].)
(Deep beneath the cobbles, a low metallic groan rolls through the square. Wild Voltorb and frantic city Magnemite spill sparking out of the side alleys!)
SE: Cries/MAGNEMITE
[name: Mina] Reid! The lights—something's shaking under the street!
MOVE: Warden Rook sprints down from Meridian Spire's steps, jacket flaring, Rotom zipping beside his shoulder.
[portrait: ROOK, angry] Everybody off the tram tracks! Someone just tripped the deep-vault breakers under the Spire!
[portrait: TESSA, shocked] ...The Lumen Exhibition pull.
[portrait: MILA, angry] Wait—you knew?! Never mind, half the square's boxed in by panicked Electric-types!
[portrait: ROOK, serious] Listen tight! That breach isn't a grid fault—somebody's cutting straight into the Plate Vault under the Spire!
[name: Rook] Mila, Tessa—can you hold the east alley so civilians get clear of the sparking wilds?
[portrait: MILA, serious] Count on it! Come on, Mudsdale—nobody gets left behind in this dark!
[portrait: TESSA, serious] Right behind you. Watch the west fountain, Reid!
(Rook turns sharply toward you and Reid. Mina grabs Reid's sleeve, wide-eyed.)
[portrait: ROOK, serious] I need ONE trainer down in the Plate Vault with me right now—and ONE holding Mina's side of the square!
[portrait: REID, serious] You call it, \PN! Whichever post you don't take, I've got covered!
> Hold Mina's square with the civilians.
  pf_choose(:ch4_lumen_split, :hold_square)
  [portrait: REID, serious] Got it! Stay with \PN, Mina—I'll beat those thieves straight to the vault door!
  [name: Mina] Reid, wait for Warden Rook! Don't run ahead by yourself!
  [portrait: REID, happy] Hey—when have I ever lost a sprint? Right behind you, Rook!
  MOVE: Reid sprints north ahead of Rook toward Meridian Spire's service lift!
  (You hold the fountain square with Mina as Rook calls back over his shoulder—then a sharp boom echoes from beneath the Spire!)
  SE: Anim/Thunderbolt
  [portrait: ROOK, angry] \PN! Reid went through the vault hatch alone! Get down here NOW!
  (Mila and Tessa sprint across to cover Mina at the fountain while you race down Meridian Spire's lift into the Plate Vault!)
  (Triggers Scene 4.6a — Reid Swept at the Vault Threshold, then straight into Scene 4.5 — Tag Battle in the vault!)
> Rush the Plate Vault with Rook.
  pf_choose(:ch4_lumen_split, :rush_vault)
  [portrait: REID, serious] Good! Go shut 'em down with Rook—I'm not letting a single thing touch Mina or this square!
  [name: Mina] Be careful, \PN! Bring the lights back on!
  [portrait: ROOK, serious] On my heel, \PN! Service lift's still running on backup cells—MOVE!
  MOVE: You and Rook sprint north into Meridian Spire and plunge straight down into the Plate Vault!
  (Triggers Scene 4.5 — Tag Battle in the vault FIRST, then Ilana escapes up the service shaft into Scene 4.6b — Reid Swept in the Square!)
(Set V153 RB_CH4_STEP = 3.)
```

---

## Map 952 — Meridian Plate Vault (Scene 4.5 & Scene 4.6a · Climax Tag Battle)

### EV "Reid Swept at the Vault Threshold" (Autorun on 952 arrival ONLY if `:ch4_lumen_split == :hold_square` · Scene 4.6a)
```
(Dim emergency amber flickers across the basalt vault floor. The glass Plate cradle stands shattered wide open—empty.)
(At the center of the chamber, Reid is down on one knee. Six darkened Poké Balls lie scattered at his boots.)
(Across from him stands Ilana—not a single crease in her slate coat—her Gardevoir floating calmly beside a glowing golden slab sealed inside a brass carry-frame: Lumen's ZAP PLATE.)
SE: Battle recall
[portrait: REID, panic] ...No. Come on, Stoutland—get up—one more hit—
[portrait: ILANA, neutral] Six. Clean sweep. Put your partner away before it actually gets hurt, boy.
[portrait: REID, angry] Don't—you don't just walk out with—
(Rook and you burst out of the service lift at [12, 18]!)
[portrait: ROOK, angry] Reid! Get back behind the pillar!
(Vex steps out beside Ilana, tossing a Poké Ball with a crooked grin.)
[portrait: VEX, smug] Look who finally found the stairs. Gym Leader and the rookie!
[portrait: ILANA, neutral] Keep them off the lift for ninety seconds, Vex. I have our Plate.
[portrait: ROOK, serious] Not on my watch, lady! \PN—two-on-two! Cut off their exit!
(Proceeds immediately into EV "Plate Vault Tag Battle" below!)
```

### EV "Plate Vault Tag Battle — You & Rook vs. Ilana & Vex" (Autorun on Map 952 · Scene 4.5 · Replaces Interlude I on 952)
```
(If `:ch4_lumen_split == :rush_vault`, opening intro before battle:)
  (You and Rook burst off the lift just as Ilana seals the blinding golden ZAP PLATE inside a brass containment frame!)
  [portrait: ROOK, angry] Drop that Plate! You just knocked half a million people into the dark!
  [portrait: ILANA, neutral] Backup lamps hold till sunrise, Warden. Stay out of the lift shaft and nobody gets bruised.
  [portrait: VEX, smug] Two-on-two in the dark? Don't mind if I do!
  [portrait: ROOK, serious] Stay sharp, \PN—she's the real threat! Watch her Gardevoir!

BATTLE:
  Format: 2v2 Partner Tag Battle (Cap 40 · Field: NEON_GRID)
  Ally Partner: LEADER_ROOK, Rook, 61 (Kilowattrel Lv 38, Luxray Lv 39, Heliolisk Lv 39, Rotom Lv 40)
  Opponents: FIXER_ILANA, Ilana, 1 (Togetic Lv 41, Milotic Lv 42, Gabite Lv 42, Gardevoir Lv 43)
           + FIXER_VEX, Vex, 2 (Liepard Lv 39, Krokorok Lv 39, Ariados Lv 40, Skuntank Lv 41)

(Rook's Rotom and your partner shatter Vex's smoke-screen—Vex stumbles back swearing!)
[portrait: VEX, angry] Tch. Take the win. We already took what we came for!
[portrait: ILANA, neutral] Well played, Warden. It doesn't change the outcome.
(Ilana snaps two fingers. Her Gardevoir bends the chamber light into a blinding white Teleport flash around the brass Zap Plate frame!)
SE: Anim/Teleport
(Wait 12. When the glare clears, the vault floor is empty—and the Zap Plate cradle is cold and dead.)
[portrait: ROOK, angry] ...Gone. Straight up the service shaft!
(If `:ch4_lumen_split == :hold_square`:)
  (Rook drops beside Reid to help him gather his six quiet Poké Balls; Reid won't meet your eyes.)
  (Fade to black -> Morning After Scene 4.7!)
(If `:ch4_lumen_split == :rush_vault`:)
  [portrait: ROOK, panic] Wait—that service shaft vents straight into the Fountain Square! Reid and Mina are right above us!
  (Cut directly to Map 180 Fountain Square — Scene 4.6b!)
```

---

## Map 180 — Lumen City - The Concourse (Night · ONLY if `:ch4_lumen_split == :rush_vault` · Scene 4.6b)

### EV "Reid Swept in the Square" (Autorun · Scripted 6–0 Cutscene)
```
(A heavy grate beside the dry fountain blows open in a shower of blue sparks. Ilana steps cleanly up onto the stone carrying the sealed Zap Plate.)
(Civilians scatter backward. Reid steps straight out in front of Mina, jaw set, grabbing his first Poké Ball.)
[portrait: REID, angry] Stop right there! You're not walking through this square with Lumen's power!
[name: Mina] Reid—wait for \PN and Warden Rook!
[portrait: REID, serious] Stay behind me, Mina! I promised I'd hold this post!
[portrait: ILANA, neutral] Move aside, child. You are out of your depth.
(Six sharp flashes of red Poké Ball light and six swift, brutal knockouts play across the fountain stone—no music, only faint rain and recall chimes.)
SE: Battle recall
WAIT 18
SE: Battle recall
WAIT 18
SE: Battle recall
(Reid's last partner, Stoutland, slides backward across the cobbles in front of the stunned plaza crowd.)
[name: Mina] Reid—stop, please! Stoutland can't stand up—!
[portrait: REID, panic] ...No. No, I'm—I had four badges' worth of training—how did I not even take ONE—?!
(Ilana steps calmly past him without once raising her voice.)
[portrait: ILANA, neutral] You stood in the doorway. That's all it took.
(As you and Rook sprint out of the Spire doors, Ilana's Milotic throws a wall of cold river-mist across the avenue; by the time it clears, Ilana and the Zap Plate are gone.)
(Silence falls over the square. Mina kneels silently beside Reid's trembling hands.)
(Fade to black -> Morning After Scene 4.7!)
```

---

## Map 182 & Map 180 — Morning After in Lumen (Morning · BGM: Quiet Rain · Scene 4.7 · Replaces Lowlight Shattered V104/608)

### EV "Reid Alone at the Pokémon Center" (Autorun inside Map 182 at Rest Bench [3, 11] · Scene 4.7a)
```
(Pale grey morning filters through the tall glass of Lumen Pokémon Center. The backup power hums faintly.)
(On the quiet side bench at [3, 11], Reid sits alone with his elbows on his knees, lining up six freshly healed Poké Balls in a straight row—and not picking any of them up.)
(Mina is asleep in the corner chair with Mila's coat tucked over her shoulders.)
[portrait: REID, sad] ...Hey, \PN.
[name: Reid] Nurse Joy said they're fine. Not even bruised. Just... didn't stand a chance.
[portrait: REID, sad] Six to zero. Didn't even scratch her first Pokémon.
(If `:ch4_lumen_split == :hold_square`:)
  [name: Reid] You held the square. Kept Mina safe. And I ran down those stairs like a hero and fell flat on my face.
(If `:ch4_lumen_split == :rush_vault`:)
  [name: Reid] You drove her out of the vault with Rook.
  [name: Reid] Then she walked right into my lap, and Mina watched me fold in thirty seconds.
[portrait: REID, neutral] Don't give me the pep talk, \PN. Seriously—don't.
[name: Reid] I'll put Mina back on the Ferrow ferry later. Then... catch up on the Brass Road, I guess.
[portrait: REID, sad] Go ahead outside. Someone's been waiting by the steps.
(Control briefly returns or transitions smoothly out Map 182 Exit onto Map 180 [25, 46] -> Scene 4.7b!)
```

### EV "Roman's Cameo & Orin's Relief Airship" (Autorun stepping out onto Map 180 [25, 46] · Scene 4.7b)
```
(Outside the Pokémon Center door, a sharp-eyed trainer in a crisp dark-collared coat — ROMAN — leans calmly against the stone parapet at [28, 46], arms folded, watching the blackened tram-wires overhead.)
MOVE: Roman pushes off the stone as you step out, glancing once back through the Center glass at Reid.
[portrait: ROMAN, deadpan] Four rookies and a Gym Leader, and two thieves still walked out with what they came for.
[name: Roman] Don't look at me like that. I'm not blaming you for being weak—you're four badges in.
[portrait: ROMAN, neutral] I'm blaming whoever told your friend inside that enthusiasm beats preparation.
[name: Roman] Roman. Heading west onto the Brass Road toward Duneholt.
[portrait: ROMAN, smug] If you're still walking this circuit next week, \PN, don't bring speeches. Bring six real Pokémon.
MOVE: Roman turns on his heel without waiting for an answer and walks crisply west toward the Brass Road gate.
(A deep, steady rotor-hum rolls over the Concourse! A broad white-and-gold Directorate airship descends cleanly into the Fountain Square.)
SE: Fly
(Crew unload humming emergency lamp-generators while Director Orin Vey steps down the gangway in his plain dark field coat, greeting Rook and shaking hands with relieved citizens.)
[portrait: ORIN, neutral] Warden Rook. Citizens of Lumen. Our generators are wired to every clinic and housing block.
[name: Orin] Last night proves one hard truth: Velmora's old sanctuaries can no longer sit unguarded.
[name: Orin] Tomorrow I am asking Crownhaven's Council to charter an Emergency Safety Mandate.
[name: Orin] No city in Velmora should ever wake up in the dark again.
(A ripple of exhausted applause rises across the plaza. Beside you on the steps, Mila lets out a long breath—)
[portrait: MILA, neutral] ...Well. At least somebody in Crownhaven actually showed up with real lamps instead of letters.
(—while two paces to your left, TESSA goes completely rigid.)
(Branch A — IF `:tessa_ch2 == :ledger`:)
  (Tessa slowly pulls the folded shipping ledger from Gossamer Wood out of her jacket and holds it up beside the gold wax crest stamped onto Orin's gleaming relief crates.)
  [portrait: TESSA, shocked] ...\PN. Look at the crate beside his boot.
  [name: Tessa] Same Directorate wax crest. Same ink stamp as the resonance cages in Gossamer Wood.
  [portrait: TESSA, serious] The man handing out emergency lamps is the exact man who paid to steal the Zap Plate.
(Branch B — IF `:tessa_ch2 == :ambush`:)
  (From behind Orin's airship bulkhead, an officer steps out onto the gangway flanked by a sleek, unmistakable Milotic—its eyes catching the grey morning light for one frozen second before it slips back inside the hull.)
  SE: Cries/MILOTIC
  [portrait: TESSA, shocked] ...\PN. Don't move. Look at the ramp.
  [name: Tessa] That Milotic—that's the exact Pokémon that threw up the mist in Gossamer Wood when Vex ambushed me.
  [portrait: TESSA, serious] The woman who tore Reid apart last night just stepped off Director Orin Vey's relief ship.
(Both branches:)
[portrait: TESSA, serious] Say nothing out loud—half this square is cheering for him right now.
[name: Tessa] Nobody's going to believe four rookies without proof that holds up in Crownhaven.
[portrait: TESSA, neutral] Next road west leads to Duneholt—straight where those Directorate shipping seals point.
[name: Tessa] We keep climbing, find out why Orin's pulling these Plates, and refuse to let him write the ending.
(Set V153 RB_CH4_STEP = 4.)
```

---

## Scene 4.8 — End of Act I Card & Transition to Act II

### EV "Act I Closing Card" (Runs immediately after Scene 4.7b — BEFORE setting V101!)
```
(Fade to black.)
(Play END OF ACT I closing card BEFORE changing V101:)
  pf_act_end_card(1)  # "END OF ACT I — Before the Ice Breaks"
(Then advance act & chapter:)
  V101 STORY_ACT = 2
  V102 STORY_CHAPTER = 5
(Brass Road west exit from Lumen Concourse opens toward Meridian Mainline 612 & Duneholt. Act I complete!)
```
