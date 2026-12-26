# Script: Chapter 4 — "The Two-Way Tide" (Hoar Road → Ebbmouth Causeway & Mill Quay · Gym 3 Marisol Reyes)

> **SUPERSEDED (2026-12-26).** This is the story before the December reboot: do not build, cite or review from it. The built story is `story/50` to `70_REBOOT_SCRIPT_*.md`; the story that ships is v8 (`CANON.md` section 3). See `CANON.md` at the repository root.

> **In the game:** Marisol is **Gym 3** (Cap 35).
> **Levels and caps** in this script are from when it was written (the 12-07 reboot); the game's are in `design/LEVEL_CURVE.md` and `pbs/trainers.txt`.

> **Canonical Lock:** 2026-12-07 Story Reboot Master Bible (`00_MASTER_SPINE.md`, `01_ACT_I_THE_LAST_FERRY.md`, `story/04_ACT_I.md`, `story/03_CAST.md`, `story/10_CHOICES_ENDINGS.md`, `story/16_SIDEQUESTS_AND_BONDS.md`).
> **Scope:** Chapter 4 (*The Two-Way Tide* — Hoar Road `566, 577, 570, 578, 562`, Gullcry Cliffs `561` **K2 Full 6-Mon**, Ebbmouth & Mill Quay `160, 167` **Wenlow's Early Act I Debut**, **Gym 3: Marisol Reyes**, Water, `:WATER_SURFACE`, Cap `40` → `44`!).
> **Traveling Crew:** **PC + Juno + Tamsin**.
> **World Soul Law:** 100% Pokémon-native threats, Moves, Fields, Plates, Synchro-Collars, and canonical Pokédex biology/folklore.
> **No-Jokes Zone:** Zero jokes from the instant the River Ebb stops dead until Commander Marchetti leaves the quay, or during Professor Larch's tide-table confession.

## Conventions
Same as `20_SCRIPT_CH0-2.md`: `[portrait: NAME, expr]` on first line and expression changes, `[name: Name]` thereafter, rare `[bubble: NAME, expr, emote]` (`<= 3` per conversation), `> option` prompts, `BATTLE:` blocks, concise `<= 105` char lines per RPG box.

---

# CHAPTER 4 — "The Two-Way Tide"

**Chapter Start:** `V101 = 1`, `V102 = 4`, `Player Cap = 40` · `CHAPTER CARD: Chapter 4, "The Two-Way Tide"`

## Maps 566 / 577 / 570 / 562 — The Hoar Road (`Spinners' Rise → Frostwick Pass → Frostwick → Rimewood`)

### EV "Border Crossing — The Handfast Arch" (Map 577, Frostwick Pass · `:SNOWY_MOUNTAIN`)
```
(Snowflakes whirl between two fused half-arches: white whale-jawbone on the north, living frosted briar on the south. Bolted gleaming across the keystone is a fresh brass Meridian sunburst.)
[portrait: TAMSIN, neutral] Here—put these on before your ears turn blue.
(Tamsin hands Juno and you freshly stitched wool mittens lined with warm moth-silk.)
[portrait: JUNO, happy] Silk-lined mittens! Tamsin, you're officially the best traveler in Velmora!
[portrait: TAMSIN, blush] Don't make a fuss. My hands need something to do when I'm nervous.
(As you walk beneath the Handfast Arch, the mountain wind drops for one heartbeat. Your hand brushes your chest scar—neither cold nor warm, simply awake.)
```

### EV "Frostwick Rumors — Kestrel & The Grey Cloaks" (Map 570, Frostwick Square)
```
(Six giant trees glazed in clear ice shelter turf-roofed longhouses with whalebone gables. Frozen curtains of silk chime softly overhead.)
[name: Fishmonger] Boy in a big black coat bought one smoked eel and asked after a woman in an Ogre mask.
[name: Fishmonger] I said, love, Thawfeast's in a fortnight—half Isenmar's in a mask! He didn't laugh. Bought a second eel.
[name: Brazier Woman] Three folk in ash-grey cloaks warmed their hands by my fire last night.
[name: Brazier Woman] When I woke, my twelve-year hole in my shawl was darned neat as silk. Didn't take a coin.
[portrait: TAMSIN, shocked] ...Darned neat as silk? That's Thistle's stitch. The Hollow came straight up the Hoar Road.
```

---

## Map 561 — Gullcry Cliffs & Ebbmouth Causeway (Hesper's Gift, `K2` Full 6-Mon & Ines Memory #3!)

### EV "K2 — Hesper's Gift, The Recoiling Sash & Ines Memory #3" (Autorun on the misty causeway)
```
[Sea-fog curls over basalt causeway stones leading down toward Ebbmouth Harbor. Ahead beside a waiting salt-cart stands white-haired HESPER VANE in a salt-stiff lighthouse coat, pressing an antique iron-latched Poké Ball into Kestrel's gloved palm.]
[name: Hesper Vane] She bred that blade from her own Aegislash the autumn before Crownhaven, Kestrel.
[name: Hesper Vane] Don't treat it like a club. That line judges the hand that lifts it.
[portrait: KESTREL, angry] I don't need a lecture on my own mother, Gran. I just need enough strength to reach the truth.
[Hesper sees you, Juno, and Tamsin climbing off the mist-road. Her weather-carved jaw tightens instantly.]
[portrait: KESTREL, angry] Slow as ever, Team Compost. And now you're collecting Wardens?
[portrait: TAMSIN, deadpan] Hello to you too. You still haven't hemmed your coat sleeves, and you're going to trip on a stair one day.
[portrait: KESTREL, angry] Stay out of my lane. Hollow runners crossed this causeway last night—I'm tracking their leader.
[portrait: JUNO, sad] Kestrel, wait—are you seriously still chasing the Mourner from Saltmere?!
[Kestrel snaps Hesper's antique Poké Ball open—a pale, steel-bladed HONEDGE floats free into the salt gale, its trailing blue cloth sash rippling like a live ribbon.]
[portrait: KESTREL, neutral] Grandmother finally gave me one of my mother's line. Born straight from Morwen's own Aegislash.
[Pokédex Note: Honedge wraps its blue cloth around unworthy wrists and drains their spirit—testing whether a hand is worthy to lead.]
[portrait: KESTREL, angry] Honedge—front and center! Cut them!
[As Kestrel reaches sharply for its hilt in anger, Honedge's blue sash tests his grip—hesitates—and VISIBLY FLINCHES BACKWARD away from his fingers with a brittle metallic chime!]
SE: steel_recoil_chime
[portrait: KESTREL, shocked] ...What? Don't pull back—I'm your trainer!
[portrait: JUNO, sad] Kestrel... it's flinching from how angry your hands are.
[portrait: KESTREL, angry] Shut up, Hale! You don't know a single thing about her!
[name: Kestrel] Step up, \PN! Six against six—let's see if those three seals mean anything!

BATTLE: RIVAL_KESTREL (K2 — Full 6-Mon) | Field: :MOUNTAIN | Singles | Lv 36–39
  1. Sneasel (Lv 36, Inner Focus) — Ice Shard, Knock Off, Metal Claw, Hone Claws
  2. Misdreavus (Lv 36, Levitate) — Hex, Confuse Ray, Mystical Fire, Pain Split
  3. Staraptor (Lv 37, Intimidate) — Aerial Ace, Take Down, Quick Attack, Feather Dance
  4. Scyther (Lv 37, Technician) — Wing Attack, X-Scissor, Pursuit, Focus Energy
  5. Counter-Starter Mid-Evo (Lv 38) — Signature STAB set + Coverage
  6. ACE: Honedge (Lv 39, No Guard) — Shadow Sneak, Iron Head, Sacred Sword, Swords Dance

[Mid-battle, when Kestrel barks an overly harsh command, Honedge's sash tests his wrist again and trembles back half an inch before striking.]

[After Battle:]
[Kestrel recalls Honedge silently, staring at the closed antique sphere for one heavy second. His knuckles are white.]
[portrait: KESTREL, sad] ...Fine. Tell me I'm crazy, \PN.
[name: Kestrel] That doubled voice on Saltmere's stage... you think there's any chance at all it was my mother?
> "I hope you find real answers about her, Kestrel—whatever they are."
  pf_choose(:ch4_kestrel_mourner, :kind)
  pf_bond_add(:KESTREL, +2)
  [portrait: KESTREL, sad] ...Tch. Watch it talking like that. You're starting to sound like Hale.
> "Don't chase a voice in a mask. It'll break you if it isn't her."
  pf_choose(:ch4_kestrel_mourner, :blunt)
  pf_bond_add(:KESTREL, +1)
  [portrait: KESTREL, angry] Better broken knowing than living under a neat Accord lie!
> Say nothing.
  pf_choose(:ch4_kestrel_mourner, :silent)
  [portrait: KESTREL, deadpan] ...Yeah. Figures.

[Kestrel stalks ahead toward Ebbmouth's gate. Before climbing back into the south-bound salt-cart, old HESPER VANE pauses beside you—her sharp eyes catching the tarnished silver Choir tuning-fork glinting at your strap.]
[name: Hesper Vane] ...Still carrying Ines's silver fork, eh?
[name: Hesper Vane] You've got no business in this fog, child. Your mother paid too dear to buy you out of it.
[Her stern voice drops half an octave—rough, salty, and unexpectedly aching.]
[name: Hesper Vane] Sent me one single smuggled letter from across the strait, back in AF 294.
[name: Hesper Vane] Told me she'd stopped singing altogether—let her Choir voice go thin and rusty on purpose, wilting quiet in a fishing village so no Accord spy would ever glance twice at her kitchen door.
[name: Hesper Vane] Wrote: "If I stay small enough, Hesper, maybe my child gets one ordinary summer by the water."
[name: Hesper Vane] ...And here you are, marching straight back into the storm with her fork at your hip.
[name: Hesper Vane] Keep clear of my grandson when the glass starts breaking. He's got enough ghosts without yours.
[Hesper climbs onto the salt-cart and snaps the reins south into the sea-fog.]
```

### EV "Comedy Scene — He Followed You Here" (Ebbmouth Harbor Gate, moments later)
```
[Descending off the causeway into Ebbmouth's bustling harbor market, Kestrel strides ahead pretending he doesn't know you.]
[portrait: KESTREL, angry] Stay out of my way. I work alone.
[A booming foghorn laugh rings out from behind a smoking fish-grill. Broad-shouldered Warden Marisol Reyes leans on the counter, sleeves rolled up over dock-union tattoos.]
[portrait: MARISOL, smug] That your crew-mate, kid? The scowling one who's been lurking behind my eel stall since noon?
[bubble: KESTREL, shocked, shock] I was conducting surveillance!
[portrait: MARISOL, smug] You bought four smoked eels. Paid in exact change, too.
[portrait: KESTREL, blush] ...They're good eels.
[portrait: MARISOL, happy] Tides take it, he's adorable. Tell me true, does he bite?
> Yes.
  [bubble: KESTREL, angry, anger] I do NOT—
> Only Juno.
  [portrait: KESTREL, panic] That was ONE TIME and she was HUGGING me!
[portrait: JUNO, happy] You were shivering! And you still ate two of my mum's Pecha tarts!
[Kestrel pulls his collar clear over his nose and stalks rapidly down toward the breakwater.]
```

---

## Maps 160 / 167 — Ebbmouth Harbor & Mill Quay (Stuttering River, Sleeping Whale & Wenlow's Debut!)

### EV "The Stuttering Ebb & Sleeping Whale Shanties" (Harbor Quay)
```
(Ebbmouth is built straddling a roaring tidal river that famously runs inland at dawn and seaward at dusk. Suddenly—the entire river STOPS DEAD.)
SE: water_stall_groan
(The massive timber mill-wheels creak to a sickening halt. Along the stone pilings, wild Wailmer bob in confused circles while Pelipper and Lanturn crowd the steps.)
(Forty eerie seconds pass. Then the river slams back into motion!)
[portrait: MARISOL, angry] Forty-two seconds this time. Yesterday it was thirty.
[name: Marisol] Meridian swears their tidal Lattice is "within tolerance."
[name: Marisol] My millers can't grind flour on tolerance!
(At the Anglers' Guild tavern, grizzled Isenmar fishers tap mugs to a deep, rolling shanty:)
[name: Old Fisher] "Oh, sleep below the white ice, Whale, don't turn your heavy tail..."
[name: Old Fisher] "When Lake Rime cracks, the ocean walks, and drowns the mountain trail!"
[name: Dockhand] Hear the news from Ossaria's dunes? Ashkaar dragon-riders torched an Isenmar salt caravan last week!
[name: Dockhand] Thane Eirik's fit to burst—and here's Meridian squeezing our river dry!
[name: Angler Guildmaster] Good Rod for anyone brave enough to fish a river that forgets which way to flow!
(Received: GOOD ROD!)
```

### EV "Wenlow's Early Act I Debut & Teo Reyes" (Map 167, Mill Quay Steps)
```
[Down by the wet mooring steps, a lanky nineteen-year-old with Marisol's sharp jaw—Teo Reyes—is arguing furiously with a Meridian toll clerk. Beside him kneels a bright-eyed, clumsy seventeen-year-old boy with flour on his nose, clutching a dented tin box brimming with rolled gauze and Oran salve.]
[portrait: TEO, angry] Tell Voss his toll clerk can swim home! You stop our river again and we're pulling every sluice pin!
[portrait: WENLOW, panic] [emote: sweat] Teo, wait—don't shout right next to the Wingull, I JUST got the willow splint knotted on its wing and if it sneezes the whole knot pops—!
[The bruised Wingull flaps happily, knocking Wenlow's dented bandage tin—pf_wenlow_tin—clattering straight across the cobbles to your boots!]
[portrait: WENLOW, happy] Oh! Hey! Thanks for catching my kit—watch your thumb, the lid sticks because I dropped it off the herring pier twice! I'm Wenlow!
[name: Wenlow] Ignore Teo—he's got saltwater where his patience should be, and he skips breakfast when he's mad.
[name: Wenlow] We grew up diving off these pilings together!
[portrait: TEO, deadpan] I'm standing right here, Wen.
[portrait: WENLOW, happy] See? Still alive and grouchy! Hey—wait, are you \PN?! You're the trainer who calmed Briarwick's hive!
[portrait: TAMSIN, happy] You're patching up wild Pokémon all by yourself? That figure-eight wrap on the Wingull's wing is actually neat work.
[portrait: WENLOW, blush] Aw, shucks—it's nothing yet, I still tape my own fingers together half the time! Next month I'm taking the ferry down to Nadir to apprentice under Dr. Corvin Mott!
[name: Wenlow] Everybody says Mirefen's Quiet Ward is gloomy, and Dr. Mott scares away every helper in a week.
[name: Wenlow] Somebody's gotta make him sit down and eat actual dinner, right?
[portrait: JUNO, happy] Oh, I already like him ten times more than Kestrel!
[portrait: TEO, neutral] [glancing hard at your badge case, voice dropping] Don't get cozy on Mill Quay tonight, Accord kids.
[name: Teo] Tide's going to break sooner or later.
MOVE: Teo ducks into the foggy net-lofts. Wenlow sighs fondly, tucking his dented bandage tin under his arm.
```

### EV "NEW — Wenlow & Happiny: The Tide-Flat Wailmer Rescue" (Playable 5-Minute Sequence · Map 167 Lower Tide-Flats)
```
[Before Wenlow can finish waving goodbye, the upstream Lattice whine spikes—and the River Ebb drops six feet in ten seconds! Wet basalt flats groan exposed to the dusk air.]
SE: water_stall_groan
SE: cry_wailmer_distress
[Down in the shallow basalt sluice, a terrified young WAILMER CALF thrashes helplessly on its side—one bruised pectoral fin wedged beneath a snapped mooring timber while two territorial wild Krabby snap nervously near its tail!]
[portrait: WENLOW, panic] [emote: exclaim] Oh no—a Wailmer calf got caught by the drop! Come on, come on—
[Wenlow bolts down the wet stone steps—catches his bootlace on an iron ring—and skids straight onto his knees! His dented bandage tin bursts open across the wet kelp, scattering clean gauze rolls everywhere!]
[portrait: WENLOW, panic] [emote: sweat] Ow! Stars—sorry, sorry! I swear I usually only have two left feet, today I brought three—
[The stranded Wailmer calf lets out a thin, high, breathless cry as the timber groans heavier across its bruised fin.]
[INSTANT SHIFT: Every trace of nervous chatter vanishes from Wenlow's face. His breathing goes slow, quiet, and rock-steady.]
[portrait: WENLOW, neutral] ...Okay. Stop shaking. It's hurt.
[He scoops up the clean gauze inside his tin, pops a scuffed Poké Ball off his belt, and whistles one gentle note.]
SE: ball_open_happiny
[Out bounces Wenlow's tiny, beaming baby HAPPINY—cradling a smooth round river pebble tightly in its pouch! Pokédex Note: Happiny mimics Chansey by carrying a round white stone and sharing kindness with injured friends.]
[portrait: WENLOW, neutral] Happiny—stay by its nose and keep it calm. \PN, help me clear those snapping Krabby before they spook it harder!
[PLAYABLE MINI-SEQUENCE (5 minutes across Map 167 Tide-Flats):]
  [1. Quick Wild Encounter: Calm/Defeat two agitated wild Krabby (Lv 34) snapping near the stranded calf on :WATER_SURFACE.]
  [2. Interactive Sluice Lift: Your foreign Starter braces its shoulder beside Tamsin's Leavanny and Juno's Sweetpea while you pry the snapped mooring timber clear off the calf's fin!]
  [3. Interactive Splint Aid: Hand Wenlow the smooth driftwood slat and fresh Oran-soaked gauze from his tin as Happiny presses warm Refresh/Soft-Boiled glow straight onto the bruised fin!]
[Kneeling waist-deep in freezing surf, Wenlow's hands don't tremble a millimeter. Three brisk, neat surgeon's knots lock the willow-and-gauze wrap cleanly over the Wailmer calf's fin.]
[portrait: WENLOW, neutral] Easy, little guy. Nice and smooth... breathe through your spout... there we go.
[portrait: TAMSIN, shocked] ...Look at his hands. Not a single knot slipped in freezing tidewater.
[A deep rolling roar echoes down the channel—the stalled River Ebb rushes back in! Rising foam lifts the Wailmer calf cleanly off the basalt stones. It lets out one joyful, booming spout, nudges Happiny's smooth oval pebble with its nose, and bounces cleanly out toward deep harbor water!]
SE: cry_wailmer_happy
[The second the calf vanishes safely into the swell, Wenlow exhales huge, grins ear-to-ear—and promptly slips on a strand of wet kelp climbing back up the stone ladder, dropping his bandage tin lid right back into your hands!]
[portrait: WENLOW, happy] [emote: sweat] Ha! Totally meant to rinse my boots! Here—Happiny, high-five!
[Happiny cheers softly, patting Wenlow's muddy cheek with both tiny paws.]
[portrait: JUNO, happy] Wenlow, you were AMAZING down there! Dr. Mott is going to be SO lucky to have you!
[portrait: WENLOW, blush] Aw, it was all you guys—and Happiny! She's practicing for when she evolves into a real nurse Chansey!
[portrait: WENLOW, sad] Just... Teo's right about one thing. If that river keeps stopping, next calf might not be so lucky.
[name: Wenlow] Hey, promise you'll come visit me and Happiny in Mirefen sometime, okay?
[pf_bond_add(:WENLOW, +2) · Received: ORAN SALVE PACK ×2!]
```

---

## Map 167 — The Night the Ebb Stopped (100% Pokémon-Native Raid · NO-JOKES ZONE!)

### EV "Midnight Draw & The Mill-Race Rescue" (Autorun at Midnight)
```
(NO-JOKES ZONE BEGINS.)
(Midnight fog wraps Mill Quay. Deep beneath the pilings, Meridian's upstream tidal Lattice kicks into high export draw—a low copper whine vibrates through the stone. The River Ebb STOPS COLD.)
SE: lattice_drain_hum
(Across the intake locks, ash-grey Hollow cloaks move fast. A masked youth—Teo's build, Teo's boots—commands his Excadrill and Lanturn to pry the copper Lattice intake relays clean out of the stone!)
[portrait: TEO, angry] (behind an Ogre-bark mask) Cut the draw! Let the river breathe!
[portrait: MARISOL, shocked] Stop! If you yank all three relays at once, the back-surge will—
[portrait: TEO, angry] Get back, Accord! You won't stop us!

BATTLE: HOLLOW_TEO (Pallbearer — Full 6-Mon) | Field: :WATER_SURFACE | Singles | Lv 36–39
  1. Lombre (Lv 36, Swift Swim) — Giga Drain, Scald, Fake Out, Rain Dance
  2. Quagsire (Lv 36, Water Absorb) — Muddy Water, Earthquake, Yawn, Recover
  3. Poliwhirl (Lv 37, Damp) — Waterfall, Brick Break, Hypnosis, Belly Drum
  4. Croagunk (Lv 37, Dry Skin) — Poison Jab, Sucker Punch, Drain Punch, Taunt
  5. Nuzleaf (Lv 38, Chlorophyll) — Leaf Blade, Knock Off, Extrasensory, Fake Out
  6. ACE: Crawdaunt (Lv 39, Adaptability) — Crabhammer, Crunch, Aqua Jet, Swords Dance

(As Crawdaunt falls, the last Lattice pin snaps free! With a deafening roar, a solid wall of pent-up river water slams back down the channel!)
SE: tidal_surge_roar
[name: Dock Mother] PELLA! MY LITTLE GIRL'S IN THE PUNT BY THE MILL-RACE!
(A tiny wooden punt spins helplessly toward the jagged Guild Mill sluice—the exact race that claimed Marisol and Teo's father ten years ago!)
(Teo freezes in horror—then tears his mask off and vaults straight onto the sluice wheel beside Marisol and you!)
[portrait: TEO, panic] Mari—grab the chain!
[portrait: MARISOL, angry] PULL, TEO! \PN—ON THREE!
(Together—Warden, Hollow brother, and Unimprinted challenger—you wrench the timber floodgate shut! Marisol's Gyarados coils beneath the punt and lifts little Pella safely onto the stones!)
SE: cry_gyarados
(Heavy, synchronized steel footsteps echo down the foggy quay. Five Meridian Security Directorate officers march into view behind a gleaming shield-wall of Synchro-Collared BASTIODON—flanked by a snarling, fire-wreathed HOUNDOOM!)
(Stepping between the iron shields comes Commander Helene Marchetti—fifty, crisp Directorate coat, cold ex-Wardguard discipline.)
[portrait: MARCHETTI, neutral] Nobody moves. Houndoom—hold Flamethrower on the relay dock.
(Houndoom's throat glows bright orange; the iron Bastiodon lock shields across the only exit—pure, terrifying Pokémon force!)
[portrait: MARCHETTI, angry] Meridian Security Directorate. Sabotage of a regional Lattice intake.
[name: Marchetti] Stand aside, Warden Reyes. We saw the masked ringleader pull those pins.
(Teo stands soaked and shaking beside the wheel, his mask clutched in one hand. Behind the barrels, Wenlow stares wide-eyed in terror. Marisol's hand hovers over Gyarados's Poké Ball—looking straight at you.)
[portrait: MARCHETTI, neutral] You—the Unimprinted challenger from the bridge. You were two feet from his face.
[name: Marchetti] Name him, or step aside so my Bastiodon can clear the quay.

> Cover Teo's escape—step into Marchetti's line and swear the saboteur jumped upstream.
  pf_choose(:ebb_teo, :cover)
  pf_bond_add(:MARISOL, +3)
  pf_standing_add(:HOLLOW, +2)
  pf_standing_add(:MERIDIAN, -2)
  (You step squarely between Houndoom's glare and the sluice steps while Marisol's Pelipper whips a blinding wall of coastal Mist across the pilings! Teo grabs Wenlow's shoulder once, whispers "Tell Mari I'm eating," and vanishes into the fog.)
  [portrait: MARCHETTI, deadpan] ...Noted in your dossier, \PN. Meridian doesn't forget interference.
  [portrait: MARISOL, sad] (quietly, once the shields march off) ...Thank you, kid. You didn't owe him that.

> Talk Teo down peacefully—ask him to set the relay tools down and face his sister honestly.
  pf_choose(:ebb_teo, :talk_down)
  pf_bond_add(:MARISOL, +2)
  pf_bond_add(:ROWAN, +1)
  (You step slowly between them, hands open, and speak quietly to Teo about Pella—and the boat that nearly broke.)
  [portrait: TEO, sad] ...I didn't see the punt. Stars, Mari—I didn't see her.
  (Teo drops the pry-iron onto the planks. Wenlow exhales in trembling tears. Marisol invokes Warden's Sanctuary right on the quay—forcing Marchetti to log a probation writ instead of dragging Teo in irons!)
  [portrait: MARCHETTI, neutral] Sanctuary holds till sunrise, Warden. Keep your brother off Meridian property.

> Stay back and let Marchetti arrest him.
  pf_choose(:ebb_teo, :stand_back)
  pf_bond_add(:MARISOL, -3)
  pf_standing_add(:MERIDIAN, +2)
  (Silently flags :ruin_seed_ebbmouth if player later refuses to calm the dock strike.)
  (You step out of the way. Bastiodon's shield-wall closes in; Marchetti snaps iron cuffs over Teo's wrists while Wenlow begs her to stop.)
  [portrait: TEO, angry] Remember who pulled that kid out of the race, Accord!
  [portrait: MARISOL, sad] ...Get off my quay, \PN. Come back when you want your badge.
(NO-JOKES ZONE ENDS at dawn.)
```

---

## Maps 170–174 — Ebbmouth Tidelock Gym (Gym 3 — Marisol Reyes · `:WATER_SURFACE` · Cap `40`)

### EV "GYM 3 — Marisol Reyes: The Turning Tide" (`:WATER_SURFACE` · Cap `40`)
```
(Gym Puzzle: Massive timber sluice gates flood and reverse the arena channels between bouts, forcing challengers to read which way the current turns next.)
(At the center dock platform stands Marisol Reyes, sea spray misting her shoulders, union pin gleaming on her lapel.)
[portrait: MARISOL, neutral] Ebbmouth runs two ways, \PN—in with the sea, out with the meltwater.
[name: Marisol] Any fool can swim with the current. Let's see how you hold when the tide turns right in your teeth!
[portrait: MARISOL, happy] All six hands on deck! Pelipper, call the squall!

BATTLE: LEADER_MARISOL (Gym 3 — Water) | Field: :WATER_SURFACE | Singles | Cap 40
  1. Pelipper (Lv 37, Drizzle) — Surf, Hurricane, U-turn, Roost
  2. Lanturn (Lv 37, Volt Absorb) — Discharge, Scald, Ice Beam, Confuse Ray
  3. Gastrodon (Lv 38, Storm Drain) — Muddy Water, Earth Power, Recover, Clear Smog
  4. Floatzel (Lv 38, Swift Swim) — Liquidation, Ice Fang, Crunch, Aqua Jet
  5. Palafin (Lv 39, Zero to Hero) — Flip Turn, Jet Punch, Drain Punch, Ice Punch
  6. ACE: Gyarados (Lv 40, Intimidate) — Waterfall, Crunch, Ice Fang, Dragon Dance

(Mid-battle, as Gyarados erupts from the churning dock basin:)
[portrait: MARISOL, smug] Raised him from a Magikarp everybody on Mill Quay laughed at! Show 'em what you learned, big guy!

(After Victory:)
[portrait: MARISOL, happy] Ha! You rode out the whole flood without losing your footing!
[name: Marisol] The Tide Seal's yours—and I don't hand it out cheap.
SE: badge_get
(Received: TIDE SEAL — Badge 4! Level Cap raised from 40 to 44!)
(Voss's Meridian Badge Case rings a rich, haunting FOUR-NOTE CHORD that vibrates straight across the water!)
SE: badge_case_note_4
```

---

## Map 162 — Marisol's Kitchen & Ebbmouth Towpath Gate (Aftermath & Gala Invitations!)

### EV "Smoked Eel & Professor Larch's Confession" (Autorun post-Gym)
```
(NO-JOKES ZONE during Larch's confession.)
(Steam rises from a plate of smoked eel on Marisol's scarred kitchen table. Juno and Tamsin sit quietly while Professor Imelda Larch spreads yellowed tide-chart ledgers across the oilcloth.)
[portrait: MARISOL, sad] Here's the riddle of Ebbmouth, \PN.
[name: Marisol] Meridian pays my people. Meridian's killing my river.
[portrait: MARISOL, angry] Pick one, kid. I dare you.
(Larch lays a brass ruler across the jagged black drop-lines on the tide graph. Her voice is flat and terribly quiet.)
[portrait: LARCH, sad] Every stutter matches Meridian's Lumen export draw to the exact second.
[name: Larch] I should know.
[portrait: LARCH, neutral] I lit up this whole region, you know. Eleven cities on my design.
[portrait: JUNO, shocked] Professor... YOU built the Lattice?!
[portrait: TAMSIN, shocked] You and Aurelian Voss—?!
[portrait: LARCH, sad] Twenty years ago we thought we were ending winter hunger forever.
[name: Larch] Then I saw what it was doing to the Plates, and I walked out. He didn't.
(A sharp knock rattles the kitchen door! A breathless Gale Post courier in Zenith brass bows and hands over four heavy cream envelopes embossed with GOLD SUNBURSTS!)
[name: Gale Post Courier] Express from Lumen City! Personal invitations from Chairman Aurelian Voss!
(Received: LUMINESCENCE GALA INVITATIONS — addressed to \PN, Juno Hale, Tamsin Loom, and Kestrel Vane!)
(Tucked quietly beneath the stack is a single folded scrap of rough lighthouse paper with no signature:)
NOTE: "Stay away from my grandson. — H."
[portrait: TAMSIN, angry] Aurelian Voss wants us at his Gala? Good.
[name: Tamsin] I've got a few things to ask him without a contract between us.
[portrait: JUNO, happy] Lumen City! We're really going to Zenith—and Rook Calder's Circuit Gym is right there!
```

### EV "Wenlow's Goodbye at the Towpath Gate" (Map 160 East Exit)
```
(At the Lock Road towpath gate, Wenlow runs up waving wildly, his dented bandage tin clanking against his hip.)
[portrait: WENLOW, happy] Hey! Wait up! I brought extra Oran salve for the road to Lumen!
[name: Wenlow] My ferry down to Nadir leaves next week!
[name: Wenlow] Dr. Corvin Mott actually wrote back and accepted my apprenticeship!
[portrait: JUNO, happy] Congratulations, Wenlow! Don't drop his medicine trays!
[portrait: WENLOW, blush] Hey, no promises! Next time you see me in Mirefen, I'll have a real apothecary coat!
[name: Wenlow] Stay safe up in the bright lights, \PN!
(Wenlow waves until the mist hides him. Set V102 = 5. Lock Road opens toward Lumen City!)
```

### Chapter 4 Sidequest Hooks (`story/16_SIDEQUESTS_AND_BONDS.md`)
- **`EL_REHEARSAL`:** Investigate the eerie `:BLEED` time-loop road (`568`) off the Hoar Road where travelers repeat the same five minutes.
- **`EL_DROVERS_BELL`:** Recover a lost Wooloo herd bell along Spinners' Rise (`566`).
- **`IS_TWO_HEARTHS`:** Deliver warm peat-coals between Elowen foresters and Isenmar huscarls sharing Frostwick (`570`).
- **`IS_OATH_PARCEL`:** Carry a sealed border keepsake through Frostwick Pass (`577`) without opening it.
- **`IS_SKALDS_SAGA`:** Help an elderly Frostwick skald remember three forgotten verses of the Sleeping Whale shanty.
- **`IS_EGG_THIEF`:** Catch the nimble Sneasel snatching Pelipper eggs off Gullcry Caves (`564`).
- **`IS_OCTAVE_DROWNED_NOTE`:** Meet **Aria** (the Isenmar Eevee Octave singer with `Vaporeon`) humming beneath Ebbmouth's tide-arch.
- **`ZE_LATTICE_HUM`:** Measure abnormal copper-wire harmonics along Ebbmouth's intake sluice for a worried apprentice engineer.
- **`AS_LITTLE_CRUCIBLE`:** Aid a stranded Ashkaar caravan smith warming his shivering Growlithe near the Rimewood (`562`).
- **`CB_WENLOW_DOCKS` (*The Bandage Tin*):** Help 17-year-old dock-medic **Wenlow** patch up tide-stranded Spheal and bruised Pelipper along Mill Quay — he shares his dream of studying under Dr. Corvin Mott and shows you his dented bandage tin (`+2 Wenlow`, `ORANBERRY x5` / `HYPERPOTION`).
- **`PD_WAILMER_TIDE`:** Guide a playful stranded `Wailmer` pod (*Pokédex: bounces like a ball on beaches when happy*) safely past the stalled Ebb sluice — rewards `LUREBALL x3` + `Event Wailmer`!
