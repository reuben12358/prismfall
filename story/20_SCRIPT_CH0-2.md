# Script: Prologue, Chapter 1 & Chapter 2 (The Last Ferry → Kaito Ren → Dorian Pell)

> **SUPERSEDED (2026-12-26).** This is the story before the December reboot: do not build, cite or review from it. The built story is `story/50` to `70_REBOOT_SCRIPT_*.md`; the story that ships is v8 (`CANON.md` section 3). See `CANON.md` at the repository root.

> **In the game (2026-12-14):** the Prologue is the ferry deck (Map 109); Chapter 1 begins on the dock, so Larch, the starter, **K1**, the Orchard and Hesper's lighthouse are Chapter 1. **Dorian is Gym 1** (Cap 25), closing Chapter 2. Kaito's Accord Proving Ring is a dojo with an optional spar against his rookies (`mapgen/layouts/story_kaito_spar.py`); his seal is **Gym 8**, in Ironreach (Chapter 9). The "Gym 1 — Kaito" scenes below are that spar now.
> **Levels and caps** in this script are from when it was written (the 12-07 reboot); the game's are in `design/LEVEL_CURVE.md` and `pbs/trainers.txt`.

> **Canonical Lock:** 2026-12-07 Story Reboot Master Bible (`00_MASTER_SPINE.md`, `01_ACT_I_THE_LAST_FERRY.md`, `story/04_ACT_I.md`, `story/03_CAST.md`, `story/10_CHOICES_ENDINGS.md`, `story/16_SIDEQUESTS_AND_BONDS.md`).
> **Scope:** Prologue (*The Last Ferry*, Lv 1–8), Chapter 1 (*The Weight of a Seal* — **Gym 1: Kaito Ren**, Fighting, Cap `20` → `30`), and Chapter 2 (*Curtain Up, Masks On* — **Gym 1: Dorian Pell**, Normal, Cap `30` → `35`).
> **World Soul Law:** 100% Pokémon-native threats, Moves, Fields, Plates, Synchro-Collars, and canonical Pokédex biology/folklore.

## Conventions
- `[portrait: NAME, expr]` = Desolation-style face window (tagged on a cast member's first line and on expression changes; later lines use `[name: Name]`).
- `[bubble: NAME, expr, emote]` = rare speech bubble for marked comic or dramatic beats (`<= 3` emotes per conversation; zero in No-Jokes zones).
- `[emote: kind]` = small overworld balloon (`exclaim`, `question`, `dots`, `anger`, `sweat`, `music`, `jolt`).
- `> option` = player choice prompt; `→` / indented block = branch outcome.
- `BATTLE:` = structured battle block with exact trainer ID, Field, format, cap, and full team.
- Every spoken RPG dialogue box stays crisp (`1–2` lines, `<= 105` characters per line).

---

# PROLOGUE — "The Last Ferry"

**Chapter State:** `V101 STORY_ACT = 0`, `V102 STORY_CHAPTER = 0`, `Player Cap = 20`.

## Map 109 — The *Dovetail*, Deck (Dusk · BGM: Sea Wind & Low Strings)

### EV "Prologue Intro" (Autorun)
```
(Black screen.)
SE: ship_horn_long
TEXT (center, white on black): Spring, AF 300.
TEXT: The Concert of Regions has sealed the borders of Velmora.
TEXT: This is the final civilian crossing.
(Fade in: the port rail of the Dovetail. Salt spray drifts across worn planks. On the horizon, eighteen colored glows sit low above the fog.)
(Below the rail, three wild Lapras glide through the grey swell, humming a low chord that parts the mist.)
SE: cry_lapras_soft
[name: Deckhand] Twenty minutes to Ferrow's Landing!
[name: Deckhand] Mind your bags, mind your boots, and stay off the Captain's rail!
MOVE: Deckhand walks aft.
(Control returns to player. Gangway aft stays roped off until S101 PRO_FERRY_DONE.)
```

### Key Item (Starting Bag): Mum's Letter
```
ITEM DESCRIPTION: A folded letter in your mother's neat hand. Salt mist blurred the bottom corner.
USE →
"Go to Imelda Larch at Ferrow's Landing, before they close the strait."
"Don't let anyone scan you. Don't go to Crownhaven."
"I'm sorry I never told you why. I wanted one of us to have an ordinary life. — Mum."
```

### Key Item (Starting Bag): Ines's Tuning-Fork
```
ITEM DESCRIPTION: A tarnished silver Prism Choir tuning-fork wrapped in salted linen. Etched along the stem: "I. & M."
USE →
[You tap the fork lightly against your palm. A clear, gentle note hums through the salt air.]
[Ines pressed it into your hand the night before she died: "Give this back to M. for me, love—and go listen to Velmora's sea once more."]
```

### EV "Port Rail & Lapras Pod" (Action at the rail)
```
SIGN: DO NOT LEAN ON RAIL. — Capt. E. Morrow
[You lean your elbows straight onto the salt-worn timber. Beneath the bow, a wild Lapras tilts its head and sings a gentle rising fifth.]
[Pokédex Note: Lapras understands human speech and guides vessels safely through heavy fog with song.]
```

### EV "Captain Edda — Do Not Lean & Ines Memory #1" (Touch trigger at the rail)
```
MOVE: Captain Edda Morrow stomps down from the wheelhouse, boots thudding against wet planks.
[bubble: EDDA, angry, anger] Oi! Sprog! Can you read that board, or is the salt in your eyes?
> Yes.
  [portrait: EDDA, deadpan] Then you're leaning on my rail on purpose. That's worse.
> No.
  [portrait: EDDA, shocked] [emote: sweat] ...Oh. Oh, stars. Right.
  [name: Edda] That's a D. That one's an O. We'll work on it before you drown.
> ...
  [portrait: EDDA, deadpan] Strong silent type. Wonderful. Just what my deck needed.
  [name: Edda] Rail! Tell the sprog to get their elbows off you!
[A quiet, amused chuckle rises two paces down the deck. A silver-templed man in a plain wool coat holds a chipped tin mug.]
[portrait: VOSS, happy] I believe the rail has no objection, Captain.
[portrait: EDDA, angry] Nobody asked the passengers in the nice coats, Mister Voss!
MOVE: Edda steps closer to shoo you off—then stops dead. Her gaze drops from your face to the tarnished silver tuning-fork tucked into your coat strap.
[emote: dots, Edda]
WAIT 40
[portrait: EDDA, shocked] Don't lean on my rail like that, you'll— ...huh.
[portrait: EDDA, sad] ...Stars and tide. That's a Choir fork. Still got the salt-mark on the stem.
[name: Edda] Ten years back, on a night crossing with zero moon, a woman stood right where your boots are.
[name: Edda] Hummed wildly off-key into the fog the whole strait across—couldn't hold a tune in a bucket whenever her hands shook.
[portrait: EDDA, neutral] Swore blind she was singing to keep my Lapras company so nobody'd notice she was terrified.
[name: Edda] ...Never mind. You stand how you like, sprog. Rail's yours.
[name: Edda] Mind the gap when we dock. And don't stare at the water after dark.
> Why not?
  [portrait: EDDA, neutral] Because I said, and it's my boat.
> ...
  [portrait: EDDA, sad] ...Good. Your mum used to ask me that every crossing, too.
MOVE: Edda returns to the wheelhouse door, glancing back once over her shoulder.
```

### EV "Aurelian Voss at the Rail" (Action / Auto-approach aft)
```
[Aurelian Voss leans beside you, steam curling from a chipped linesman's mug. A single gold sunburst pin catches the lantern light on his lapel.]
[portrait: VOSS, neutral] First crossing?
[name: Voss] Everyone goes quiet when they see eighteen lights burning through the fog.
[portrait: VOSS, happy] Aurelian Voss. I run Meridian Concord's grids—though today I was mostly arguing with the Concert.
[name: Voss] They believe sealing the strait keeps Velmora safe. Locking the front door never patched a leaking roof.
[He studies your single travel bag and the linen-wrapped fork at your strap, then draws a gleaming brass-and-glass case from his coat.]
[portrait: VOSS, neutral] Here. Take this.
SE: item_get
[Received: MERIDIAN BADGE CASE! Its inner velvet gleams with a hairline thread of clear glass.]
[portrait: VOSS, happy] Somebody should be kind to you on a day like this.
[name: Voss] We forge them for Accord challengers anyway. Think of it as an engineer's welcome home.
[portrait: VOSS, neutral] And if you'd rather not sleep on wet piers, Meridian runs a rookie Fellowship.
[name: Voss] Mart discounts, warm bunks at our halls. No strings—just bright trainers keeping the roads lit.
> Accept the Fellowship.
  pf_choose(:pro_fellowship, :accept)
  pf_standing_add(:MERIDIAN, +2)
  [portrait: VOSS, happy] Practical. A continent runs on practical people. Show that card at any Meridian counter.
> Politely decline.
  pf_choose(:pro_fellowship, :decline)
  pf_bond_add(:VOSS, +2)
  [portrait: VOSS, smug] Independent. Good. Velmora has enough favors already; it could use more spines.
> Say nothing.
  pf_choose(:pro_fellowship, :silent)
  [portrait: VOSS, neutral] Fair enough. I'll leave the card on the rail. Keep it or let the Wingull file a claim.
[The ferry bell clangs twice. Ferrow's Landing rises out of the salt mist ahead.]
SE: ship_bell
[name: Deckhand] Lines out! Ferrow's Landing, starboard side!
[Set S101 PRO_FERRY_DONE. Gangway opens.]
```

---

# CHAPTER 1 — "The Weight of a Seal" (in the game it begins here: the Dock Scanner sets STORY_CHAPTER 1 and plays the Chapter 1 card)

## Map 100 — Ferrow's Landing, Dock & Town (Evening · BGM: Harbor Strings)

### EV "The Dock Scanner" (Autorun on stepping off gangplank)
```
(Stilt-houses smell of tar and kelp. Beside a weathered bronze Accord plaque—"Eighteen in Concord, One in Keeping"—hums a sleek brass arch wired to a hovering Porygon.)
[name: Tech Calla] Step through the arch, please. Routine Imprint logging for the quarantine ledger.
(Ahead of you, a fisherman walks through. The Porygon chimes soft blue: "WATER — 14%". A berry farmer chimes soft green: "GRASS — 22%".)
(You step under the arch.)
SE: porygon_shriek_static
(The Porygon jolts backward, polygons flashing jagged white! The brass screen flickers blank and prints four stark letters: NULL.)
[portrait: CALLA, shocked] [emote: exclaim] What—? Hold still. That buffer can't be right.
(Calla taps the dial. The Porygon scans you a second time. Same shriek. Same white readout: NULL.)
(Quiet footsteps. Aurelian Voss steps smoothly between Calla and the screen, resting one calm hand on the brass frame.)
[portrait: VOSS, neutral] Sea salt ruins the Porygon buffer, Calla. I told Engineering to shield these arches.
[portrait: CALLA, panic] Sir, the telemetry isn't corrupted—it's reading absolute zero—
[portrait: VOSS, happy] Let our young traveler through. They've had a long crossing.
(Voss steps aside and smiles warmly. His eyes linger on your sternum for one quiet heartbeat.)
[portrait: VOSS, neutral] Mind the cobbles, \PN. I have a feeling Velmora will remember your name.
MOVE: Voss walks up the harbor ramp. Calla hesitates, then discreetly snaps a photo of the NULL readout before hurrying after him.
```

### EV "Edda at the Gangplank" (Optional — `GO_HOMEWARD` Warning)
```
[portrait: EDDA, neutral] Still got your sea legs, sprog?
[name: Edda] Last chance before I cast off for the outer strait. You sure you're staying?
> I'm staying.
  [portrait: EDDA, happy] Good. Tell Imelda her kelp tea still tastes like anchor rope.
> Take me back across the strait.
  [portrait: EDDA, shocked] Hold on. Once I cast off, the Concert shuts the chain. There's no coming back.
  > Turn around anyway.
    Prismfall.game_over(:GO_HOMEWARD)
    (Epitaph: "You went home. The lights went out one by one, and you watched them from the other shore.")
  > Never mind. I'm staying.
    [portrait: EDDA, deadpan] Thought so. Off my planks, then.
```

### EV "Town Flavor & Foreshadowing Seeds" (Ferrow's Landing Square)
```
(Three children skip rope under drying kelp lanterns, chanting the Eighteen-Plate Counting Rhyme:)
[name: Skip-Rope Kids] One for the Fist and two for the Stage, three for the Silk in a silver cage!
[name: Skip-Rope Kids] ...Seventeen Oaths and eighteen Flame—none for the Chain, and none for the King!
(FESTIVAL POSTER on the pier wall: "THE DECENNIAL FESTIVAL OF CHAMPIONS — CROWNHAVEN, AUTUMN EQUINOX." The painted Sovereign's Crown has a tiny dark fleck missing from its center stone.)
[name: Pier Angler] Printing fault on the Crown, they say. Funny how the same fault's on every poster since AF 290.
[name: Pier Angler] New in town? Take my spare Old Rod. Half the fish here are smarter than the taxes.
(Received: OLD ROD!)
```

---

## Map 101 — Tidewatch Station & Wayfarer Sanctuary (Prof. Imelda Larch)

### EV "Meeting Professor Larch" (Autorun)
```
(A timber lighthouse-lab packed with tide charts, glass jars of colored sand, and sea-worn books. Professor Imelda Larch—grey braid, oilskin coat, spectacles on a chain—turns from a kettle.)
[portrait: LARCH, neutral] Door sticks. Kick it at the bottom, not the—
(She stops as you hold out Mum's Letter. Her hands go completely still. She breaks the seal, reads every line twice, and sets the paper down with trembling care.)
[portrait: LARCH, sad] ...Ines.
[portrait: LARCH, neutral] Sit down. Both hands on the mug.
(She pours thick dark-green liquid into two cracked cups.)
[portrait: LARCH, deadpan] Your mother was the bravest coward I ever knew. Drink. It's disgusting.
> (Sip the kelp tea.)
  [portrait: LARCH, smug] Ha! Didn't even spit it out. You're definitely hers.
> (Politely set it down.)
  [portrait: LARCH, deadpan] Smart. Most people only make that mistake once.
[portrait: LARCH, neutral] Listen closely, \PN. Velmora's eighteen Plates bend the land—and the Pokémon born here.
[name: Larch] Overseas professors send me foreign starter eggs to study why outside Pokémon resist the Bleed.
[portrait: LARCH, happy] Come on. If you're walking these roads, you don't walk them alone.
(Larch opens the rear sunroom into the Wayfarer Sanctuary—warm cedar terrariums humming with Gen 1–9 starter Pokémon!)
[The door bangs open behind you. A freckled girl with frizzy auburn hair and a tilted wreath of never-wilting white blossoms skids in, nearly launching a tray of Oran Berries across the cedar planks.]
[bubble: JUNO, panic, sweat] I'm not late! I swear I wasn't late, the orchard latch frosted over and then a Skwovet stole my glove—oh!
[portrait: JUNO, happy] Oh, you're the ferry kid! Hi! I'm Juno—Juno Hale! I help Professor Larch log berry yields and tide-soil and—look, my wreath didn't even slip!
[portrait: LARCH, deadpan] Juno, inhale. Let \PN pick a partner before you lecture them on mulch.
[PC inspects the Sanctuary table and selects their foreign Starter Pokémon! `Prismfall.record_starter(...)`]
SE: fanfare_starter
[Your new Starter trots straight across the cedar table, sniffs the tarnished silver tuning-fork at your belt, and presses its head warmly against your wrist.]
[portrait: JUNO, happy] Aww, look at those eyes—it already picked you right back! Oh, I don't need a Sanctuary starter, I brought my own partner from Uncle Rowan's greenhouse!
[name: Juno] Say hi, Sweetpea! Come on, \PN—let's give your new partner its very first spar right here!
BATTLE: RIVAL_JUNO (J0) | Field: :NONE | Singles 1v1 | Lv 5 (can_lose; full heal afterward)
  Team: Bounsweet "Sweetpea" (5)
[A shadow drops lightly from the wooden loft rafters. A lean sixteen-year-old in a too-big black coat lands without a sound, unconsciously tapping two fingers over the center of his sternum.]
[portrait: KESTREL, deadpan] Greenhouse tag doesn't count as a battle, Hale.
[portrait: JUNO, angry] Kestrel! Have you been roosting in the rafters for twenty minutes?!
[portrait: KESTREL, smug] Better air up there. Fewer lectures. And while Larch was brewing seaweed, I trained five of my own up on the basalt cliffs.
[He walks past you, picks the Poké Ball holding the counter-starter, and weighs it once on his palm.]
[portrait: KESTREL, neutral] Fair fights are for people with a safety net.
[name: Kestrel] Meet me past the gate when you think you can handle six at Level 20.
```

### EV "Rival Battle K1 — Sanctuary Gate" (Autorun / Deferrable outside Tidewatch)
```
[portrait: KESTREL, smug] Fair warning, ferry kid—I brought a full squad of six trained up to Level 20. Fight now, or go hide in the tall grass first?
BATTLE: RIVAL_KESTREL (K1) | Field: :NONE | Singles 6v6 | Lv 18–20 (Novae-1 style early skill check; can defer to train or can_lose)
  Team: Corvisquire (18) · Mightyena (18) · Sandile (19) · Pawniard (19) · Kirlia (20) · Counter-Starter Stage-1 (20)
[After battle:]
[portrait: KESTREL, angry] ...Tch. Beginner's luck.
[portrait: KESTREL, neutral] You really came in on the last ferry? Brilliant timing.
[name: Kestrel] Velmora's sinking inch by inch and they're still letting tourists onto the planks.
[He taps two fingers over his sternum again, turns his mother's coat collar up against the wind, and stalks toward the coast road.]
[portrait: JUNO, neutral] Ugh—don't mind him! That's Kestrel Vane. His grandma keeps the lighthouse, and he acts like smiling costs rent.
[portrait: JUNO, happy] Come on—Mum baked bramble tarts, Uncle Rowan's visiting from Verdance, and I promised Sweetpea extra berries!
```

---

## Map 104 / 522 — Hale's Bramble & The Glassed Orchard (`:BLEED` Tutorial)

### EV "Dinner at Hale's Bramble" (Autorun)
```
[A warm berry-farm kitchen smelling of cinnamon and warm bramble jam. Wenna and Coll Hale pile tarts onto your plate. Across the table sits a gentle, weathered man with rich soil under his nails—and a shy, shivering Phantump perched beside his teacup.]
[name: Wenna Hale] Eat up, love! You've got sea-wind in your bones.
[portrait: ROWAN, happy] So this is Imelda's guest from across the strait. Rowan Ashby.
[name: Rowan] Forgive my little companion here—found him shivering along the Glasswood fringe last week.
[The Phantump peeks out from behind Rowan's sleeve, whispering a soft, hollow chime.]
[Pokédex Note: According to old tales, Phantump is a tree stump inhabited by the spirit of someone lost in the woods.]
[portrait: JUNO, happy] Uncle Rowan's the Grass Warden of Verdance! He brought me these Ever-Blooms for my wreath!
[Rowan's smile softens into something quiet and aching as he brushes one white petal behind Juno's ear.]
[portrait: ROWAN, sad] Everything that grows has to be allowed to die, Juno.
[name: Rowan] That isn't cruel. That's what makes room for spring.
[Suddenly, a sharp crystalline chime rattles the orchard windowpanes! Outside, a terrified cry cuts across Windfall Row.]
SE: crystal_chime_bleed
[name: Coll Hale] Stars above—the Bleed pocket crept past the south hedge! That's a wild Shinx trapped inside!
```

### EV "The Glassed Orchard — First Bleed Miracle & Starter Beat 1" (Map 522, `:BLEED`)
```
[Three apple trees stand frozen in clear, chiming rainbow glass. Behind a shimmering prismatic Veil, a wild Shinx—its fur bristling with pale crystal sparks—backs against a glass trunk while a panicked Skwovet clings above.]
[portrait: LARCH, panic] Stop right there! Nobody crosses a live Bleed Veil!
[portrait: JUNO, panic] [emote: jolt] Ow—just standing near the hedge makes my fingers sting like frostbite!
[Optional branch if Juno asks to come with you:]
[portrait: JUNO, sad] Wait—if you go in, hold my hand so I don't get turned around?
[portrait: LARCH, angry] Never pull a tinted person across a Veil, \PN! Never!
> Pull Juno across the Veil anyway.
  Prismfall.game_over(:GO_ORCHARD)
  [Epitaph: "She trusted you. That was the whole problem."]
> Tell Juno to stay behind the line—step inside alone.
[You step straight through the prismatic curtain. Zero sting. Zero glass-itch. The shimmer parts around your coat like tide-water around a smooth stone.]
[On your belt, your foreign Starter's Poké Ball shakes sharply—pops open on its own!]
SE: ball_open_starter
[Without a flicker of hesitation, your Starter bounds straight across the blinding Bleed Veil right beside your boot! The rainbow mist bends harmlessly off its fur and scales, leaving it completely untouched!]
[portrait: JUNO, shocked] What—?! Wait, it jumped straight in after you—and the Veil didn't burn it either?!
[Professor Larch goes utterly motionless at the orchard edge, spectacles slipping halfway down her nose.]
[portrait: LARCH, shocked] ...Impossible. Foreign starters resist slow drift, not a live Veil wall...
[name: Larch] Your quiet aura isn't just shielding you, \PN. It's wrapping around your partner too.
[Your Starter plants itself fiercely beside your ankle, gazing back at you once before facing the trembling Shinx.]
[The Bleed-panicked Shinx snarls—sparks crackling violet!]
BATTLE: WILD BLEED-PANICKED SHINX (Lv 6) | Field: :BLEED | Tutorial (Calm / Catch / Defeat)
[After battle, you kneel and lay your bare palm gently against the Shinx's forehead while your Starter lowers its head beside it in quiet trust. The crystalline tremor melts away into steady breathing. The Skwovet hops safely onto your shoulder.]
SE: calm_chime
[Field Notes updated: :BLEED — "Overlapping Plate energy that crystallizes land and nerves alike."]
```

### EV "Lecture One — Team Compost" (Comedy Scene Ch1, back at Tidewatch Porch)
```
[portrait: LARCH, neutral] So. You walked through a Bleed Veil.
[name: Larch] Into a Bleed zone. On your first day. To fetch a Skwovet.
> It was stuck.
  [bubble: LARCH, angry, anger] IT LIVES IN A TREE! IT IS ALWAYS STUCK!
  [name: Larch] THAT IS ITS ENTIRE ARRANGEMENT WITH TREES!
[portrait: JUNO, happy] Technically Skwovet are scansorial, so—
[portrait: LARCH, angry] Juno.
[bubble: JUNO, panic, sweat] Shutting up!
[portrait: LARCH, crying] Your mother wrote me one instruction. One! "Keep them out of trouble, Imelda."
[name: Larch] It has been NINE HOURS.
[name: Larch] I'm not crying. It's the tea. The tea is very strong.
[portrait: JUNO, happy] We should have a team name! For next time!
[bubble: LARCH, shocked, shock] Next—?!
[portrait: JUNO, happy] Team Compost! Because we break things down and make them better!
[portrait: KESTREL, deadpan] (from the loft doorway) I'm not in it.
[portrait: JUNO, happy] He's in it.
```

### EV "Hesper's Lighthouse & Prologue Close" (Map 105, Dusk)
```
(Passing beneath the lighthouse cliff, white-haired Hesper Vane steps out wiping a brass lamp. She catches sight of your face in the lantern glow—and drops her oil-rag straight into the dirt.)
[name: Hesper Vane] ...No. No, Ines swore she'd keep you across the water.
(Inside her doorway hangs a cracked wall-mirror splitting the lamplight in two.)
[name: Hesper Vane] Don't stare at the mirror. Shows the truth crooked, same as everything else in Velmora.
[name: Hesper Vane] Stay clear of my grandson, child. He's got enough ghosts already.
(Cut to Tidewatch Station, midnight. Rain ticks on the glass. Larch writes in a locked leather journal by lamplight:)
[portrait: LARCH, sad] "Subject reads NULL. Second such reading in my life."
[name: Larch] "The first was in Crownhaven, AF 290. God help us, Ines."
```

### Prologue Sidequest Hooks (`story/16_SIDEQUESTS_AND_BONDS.md`)
- **`EL_STOWAWAYS`:** Pier crates at Ferrow's Landing dock — soothe two mischievous stowaway Zigzagoon/Wingull before the harbormaster impounds Edda's cargo.
- **`SQ_LAPRAS_SONG`:** Listen beside Captain Edda at the *Dovetail* rail (or pier dusk revisit) to the fog-singing Lapras pod — unlocks Velmora sea-shanty lore + `MYSTICWATER` shard / `PEARL`.
- **`SQ_INES_TRUNK`:** Unpack your mother's travel trunk in Tidewatch's spare bunk — find a faded AF 289 Prism Choir concert ticket bearing both *Ines* and *Morwen Vane's* signatures!

---
---

## Chapter 1, continued — the road north

**Chapter Start:** `V101 = 1`, `V102 = 1`, `Player Cap = 20` · `CHAPTER CARD: Chapter 1, "The Weight of a Seal"`
**Traveling Crew:** **PC + Juno** (Kestrel racing ahead on the coastal cliff path).
**Geography:** Direct inland road north to Briarwick is corded off by creeping Glasswood vines; challengers follow **Ferrymen's Mile (520)** → **Cliffwatch Steps** → **Accord Proving Ring** (Gym 1 — Kaito Ren).

## Map 520 — Ferrymen's Mile & Cliffwatch Steps (`:MEADOW` / `:MOUNTAIN`)

### EV "Road Cordoned & Team Roll-Out" (Autorun leaving Ferrow's Landing)
```
[portrait: JUNO, happy] Look! The inland road to Briarwick's sealed off by Glasswood frost-vines!
[name: Juno] So every challenger starts at the Accord Proving Ring up on the cliffs!
[portrait: JUNO, smug] Warden Kaito Ren's stationed there this season! Everybody says he's the finest teacher in Velmora!
[name: Juno] Kestrel already sprinted past the gate twenty minutes ago. Let's catch him!
```

### EV "The First Synchro-Collar — Kaito's Debut" (Cliffwatch Terraces)
```
(Ahead on the limestone terrace, two Meridian Lattice surveyors stand beside an orange survey tripod. Clamped around the neck of a trembling, visibly distressed Machoke is a humming brass-and-violet Synchro-Collar.)
[name: Meridian Foreman] Come on, Machoke! Brick Break the bluff! Those Mankey nests are blocking line-of-sight!
(The Machoke groans, fists shaking as the collar pulses violet—wild Mankey and Gossifleur shriek from the gorse bushes above!)
[portrait: JUNO, angry] Hey! Stop that! Can't you see it doesn't want to smash their nests?!
[name: Meridian Foreman] Back off, kids. Meridian Grid Charter gives us right-of-way—
(Sea-mist parts along the upper stone stair. Calm, heavy footsteps. A broad-shouldered man of thirty-nine in wrapped knuckles and a weathered dojo jacket steps straight between the Machoke and the nests.)
(He doesn't raise his voice. He simply lays one steady, calloused hand onto the Machoke's trembling forearm.)
[portrait: KAITO, neutral] Take that iron off him. Now.
[name: Meridian Foreman] W-Warden Ren! This is an authorized Meridian Lattice—
[portrait: KAITO, angry] Six words, foreman. I don't repeat myself.
(A low rumble rolls behind Kaito's heel. A towering, stoic Sawk steps out of the mist, tightening its black belt with one sharp crack.)
SE: belt_snap
[name: Meridian Foreman] ...Release the collar! Pack the tripod! We're filing a compliance memo!
(The collar clicks open. The Machoke exhales deeply and bows its forehead to Kaito's palm before lumbering back down the road.)
[portrait: JUNO, happy] [emote: exclaim] Warden Kaito! That was incredible!
[portrait: KAITO, neutral] A collar forces a strike. It never teaches a stance.
[name: Kaito] You're Larch's rookies. Climb the steps when your partners are rested.
[portrait: KAITO, smug] Your loud friend in the black coat is already bruising my floorboards.
```

---

## Map 111 — Accord Proving Ring (Sunlit Coastal Dojo · Gym 1)

### EV "Courtyard & 80-Hour Marrowgate Pokédex Rumors"
```
(Cedar eaves open to sea-wind and gulls. Wooden training posts line the sunlit yard. Near the tea-porch, two young Dojo apprentices sweep fallen cherry petals.)
[name: Apprentice Renji] Warden Kaito's the best teacher in the Accord, hands down.
[name: Apprentice Renji] Just... don't slam the iron storeroom gate when his Riolu's nearby.
[name: Apprentice Mei] Yeah. Riolu reads Aura ripples—fear, grief, all of it.
[name: Apprentice Mei] He refuses to sleep in any room with an iron latch, and flinches hard if a gate clangs shut.
[name: Apprentice Renji] And his old Sawk? Ties its black belt every dusk.
[name: Apprentice Renji] Sits silent watch outside Kaito's bedroom door all night.
[name: Apprentice Mei] Nobody asks Kaito why. You just learn to close doors gently around here.
```

### EV "Kestrel Outside the Proving Ring" (Touch trigger before Dojo doors)
```
[The sliding cedar doors slam open. Kestrel stalks out wiping a smudge of chalk dust from his cheek, clutching a glittering brass Promise Seal.]
[portrait: KESTREL, angry] Tch. He swapped out his veterans for rookies and still nearly took my knees out.
[portrait: JUNO, happy] You won! Oh, wait, here—Mum packed extra Pecha tarts and I wrapped two in wax paper so they wouldn't squish—
[portrait: KESTREL, deadpan] I don't take charity, Hale.
[He swats the wrapped parcel aside—then, thinking she turned toward the stone steps, snatches it off the rail and shoves it deep into his black coat pocket.]
[portrait: KESTREL, neutral] Watch his Sawk, ferry kid. It doesn't go down on the first hit.
[name: Kestrel] Meet you in Saltmere. Try not to trip over your own feet.
MOVE: Kestrel heads west down the Strand Road steps.
```

### EV "Sakuga Set-Piece — Accord Center-Ring (`:CH01_KAITO_DOJO_SAKUGA`)" (Map 111 · First Entry, Switch-Gated)
```
[First entry into Map 111 — Accord Proving Ring, before Kaito's Five Stances. Two hot-headed rogue challengers shove past the chalk line together, ignoring the dojo etiquette plaque.]
[name: Rogue Challenger] One badge-holder, two of us! Your fancy Accord rules don't say we have to queue like schoolchildren!
[name: Rogue Partner] Machamp, Primeape — box his Lucario in and break its guard!
[Kaito doesn't raise his voice or step back half an inch. His solo LUCARIO plants both heels on the center chalk, calm as cold iron.]
[portrait: KAITO, neutral] Two against one on borrowed footing. Hold center, Lucario.
CUTSCENE: pfm_cutscene(:CH01_KAITO_DOJO_SAKUGA)
  # Live-map Sakuga v3 choreography on Map 111: Machamp & Primeape rush Lucario 2v1 from both flanks;
  # Lucario holds center, parries both lunges, charges an Aura Sphere, and drops both challengers cleanly!
[Both rogues recall their stunned Pokémon in flustered silence. Kaito bows once — crisp, unhurried — and waits until they bow back and clear the mat.]
[portrait: KAITO, neutral] Power without stance shatters on the first counter. That is the Accord way.
[He glances toward you at the sliding cedar door and taps the five rookie Poké Balls clipped neatly behind his sash.]
[portrait: KAITO, smug] Don't look nervous, ferry kid. I save Lucario for fools who rush the ring. You get the rookie belt — once you earn the chalk.
```

### EV "Kaito's Five Stances — The Dojo Rookie Ladder & Riolu's Trust" (Dojo Courtyard & Side Mats · Bridging Lv 5 → Lv 20)
```
[Inside the sunlit cedar training hall, five numbered wooden plaques hang along the eaves: FOOTING, BREATH, LISTENING, WEIGHT, RETURNING. Kaito Ren leans against a wooden post with his arms folded while four apprentices spar briskly on straw mats.]
[portrait: KAITO, neutral] You came off a ferry yesterday with a Level 5 partner.
[name: Kaito] Step onto my main chalk line right now and Sawk puts you through the wall.
[portrait: KAITO, smug] Five Stances. Five quick rounds across my courtyard before we face each other.
[name: Kaito] My apprentices don't hold back, and the tea kettle stays hot between bouts. Start on the first mat.
[portrait: JUNO, happy] Ooh! A real Proving Ring training ladder! Sweetpea and I are cheering from the porch—don't forget to stretch!

[STANCE ONE — FOOTING (Lv 11–12): Apprentice Renji — Makuhita (11), Meditite (12) on :COLOSSEUM.]
[name: Apprentice Renji] First Stance is Footing! Never throw a punch while your heels are floating!
[After Stance One:]
[name: Apprentice Renji] Nice balance! Hey—did Mei tell you Warden Kaito once split a cliff boulder clean in two because a wild Mankey looked sad?
[portrait: KAITO, deadpan] [from the porch] The boulder was blocking its sun. Next mat.

[STANCE TWO — BREATH (Lv 13–14): Apprentice Mei — Mienfoo (13), Machop (14) on :COLOSSEUM.]
[name: Apprentice Mei] Second Stance is Breath! Watch how your partner breathes between moves—don't panic when you take a hit!
[After Stance Two:]
[name: Apprentice Mei] Your foreign partner watches your hands instead of the crowd. You two trust each other already.

[STANCE THREE — LISTENING (Riolu's Flinching-Pup-to-Trust Beat):]
[Mid-montage, a gust of sea-wind blows down the breezeway—and SLAMS the iron storeroom gate shut with a harsh metallic CLANG!]
SE: iron_gate_clang
[From behind Kaito's heel, his young RIOLU bolts backward with a sharp, panicked yelp—ears pinned flat, trembling hard as it presses itself deep behind a cedar pillar!]
SE: cry_riolu_whine
[portrait: JUNO, sad] Oh—oh no, poor thing! It's shaking like a leaf!
[Kaito's jaw sets hard. His hand drifts unconsciously to the old burn-scar along his jawline before he catches himself.]
[portrait: KAITO, sad] Leave him. Don't crowd him when iron clangs.
[Before anyone can step forward, YOUR foreign Starter trots quietly off the training mat—no bark, no rush—and sits calmly in a patch of afternoon sun two paces from the trembling Riolu, lowering its head to the floor.]
[WAIT 40]
[Riolu's Aura frills stop quivering. Slowly, inch by cautious inch, the blue pup creeps out from behind the pillar, sniffs your Starter's nose—and lets out one soft, startled puff of breath as its ears rise again.]
[portrait: KAITO, shocked] ...Huh. Took me three months to get him to calm down after a latch slams.
[portrait: KAITO, neutral] Good partner you've got there. Third Stance is Listening—and you just passed it without throwing a single punch.

[STANCE FOUR — WEIGHT (Lv 15–16): Senior Apprentice Daichi — Croagunk (15), Timburr (16), Mankey (16) on :COLOSSEUM.]
[name: Apprentice Daichi] Fourth Stance is Weight! Learn to take a heavy blow and answer on the recoil!
[After Stance Four:]
[name: Apprentice Daichi] Whew! You're hitting like a real Accord rookie now! Only one stance left!

[STANCE FIVE — RETURNING (Lv 17–18): Courtyard Spar vs. Juno & Dojo Helper — plus Riolu's Greeting:]
[As golden late-afternoon light spills across the cedar floor, Kaito's young Riolu trots straight across the yard on its own, taps your boot lightly with one blue paw, and leaps happily onto Kaito's chalk line—ready for a real match.]
[portrait: JUNO, happy] Look at Riolu! It's not scared anymore—it wants to fight you for real!
[portrait: KAITO, happy] Five Stances complete. Rest at the porch kettle—your team's finally tempered for Level 20.
[Full party heal at the Dojo tea-porch. Doors to the Main Proving Floor slide wide!]
```

### EV "GYM 1 — Kaito Ren: Zero Seals (5-Ball Veteran Swap)" (Dojo Main Floor · `:COLOSSEUM`)
```
[Sunlight pours across plain, honest cedar floorboards. No gimmicks, no traps—just two white chalk lines and sea breeze through open shoji screens.]
[Standing behind Warden Kaito Ren in a formidable semicircle are ALL SIX of his veteran titans: Machamp, Conkeldurr, Hawlucha, Mienshao, Breloom, and Sawk.]
[portrait: KAITO, neutral] Step onto the chalk, challenger. Show me your case.
[You hold up Aurelian Voss's gleaming Meridian Badge Case. Every velvet slot inside is empty.]
[portrait: KAITO, neutral] Zero seals.
[name: Kaito] You don't temper new iron under a master's hammer.
```
```
ADVANCED ANIMATION: pf_kaito_veteran_swap ("Zero Seals — The 5-Ball Veteran Swap")
  1. Camera pans across Kaito's 6 veteran titans (Machamp, Conkeldurr, Hawlucha, Mienshao, Breloom, Sawk).
  2. Kaito lifts five worn Ultra/Great Balls in one calm arc—FIVE CRISP CRIMSON RECALL BEAMS snap Machamp, Conkeldurr, Hawlucha, Mienshao, and Breloom smoothly back into their spheres!
  3. Kaito clips the five veteran balls behind his obi and fans five fresh rookie Poké Balls forward in one fluid sweep.
  4. Five bursts of sunlit sparks release his young Dojo trainees onto the cedar floor: Tyrogue, Mankey, Riolu, Pawmo, and Combusken!
  5. Veteran SAWK refuses to step back. It marches forward onto the chalk line, yanks its black belt tight with a sharp crack (Sturdy aura flaring!), and locks eyes with you.
SE: belt_snap_echo
```
```
[portrait: KAITO, happy] Sawk stays.
[name: Kaito] He wants to see if you stand back up when he hits you.
[portrait: KAITO, neutral] Six against six. Clean stance. Begin!

BATTLE: LEADER_KAITO (Gym 1 — Fighting) | Field: :COLOSSEUM | Singles | Cap 20
  1. Tyrogue (Lv 17, Steadfast) — Fake Out, Low Sweep, Foresight, Mach Punch
  2. Mankey (Lv 17, Vital Spirit) — Fury Swipes, Karate Chop, Focus Energy, Pursuit
  3. Riolu (Lv 18, Steadfast) — Quick Attack, Force Palm, Counter, Feint
  4. Pawmo (Lv 18, Iron Fist) — Spark, Arm Thrust, Bite, Mach Punch
  5. Combusken (Lv 19, Speed Boost) — Flame Charge, Double Kick, Peck, Quick Attack
  6. ACE: Sawk (Lv 20, Sturdy) — Bulk Up, Low Sweep, Rock Tomb, Counter

(Mid-battle, when Sawk survives on 1 HP via Sturdy:)
[portrait: KAITO, smug] Stand up. Again.

(After Victory:)
[portrait: KAITO, happy] ...Good footwork. You didn't flinch when Sawk held the line.
[name: Kaito] Take the Promise Seal. Earn what comes after it.
SE: badge_get
(Received: PROMISE SEAL — Badge 1! Level Cap raised from 20 to 30!)
(As the badge clicks into Voss's Meridian Badge Case, the velvet lining emits ONE clear, resonant glass note.)
SE: badge_case_note_1
[portrait: KAITO, neutral] ...Odd chime on that case. Meridian craftsmanship, I suppose.
```

### EV "Aftermath — Riolu Reads Silence" (Autorun post-battle)
```
(Before Kaito recalls his rookies, his young Riolu trots straight across the cedar mat, stops two inches from your sternum scar, and tilts its ear-frills.)
SE: cry_riolu_whine
(Riolu lets out a low, startled Aura whine—not fear, but sudden, hushed astonishment—and gently presses one blue paw against your coat.)
[portrait: KAITO, shocked] ...Easy, boy. What did you feel?
[portrait: KAITO, neutral] He's never read an Aura like silence before...
(Kaito studies your face quietly, then folds his arms.)
[portrait: KAITO, neutral] Tell me something, \PN. Now that you wear a seal—why are you fighting?
> To protect the people around me.
  pf_choose(:ch1_kaito_stance, :protect)
  pf_bond_add(:KAITO, +2)
  [portrait: KAITO, sad] ...Hold onto that. Protecting people is harder when someone hands you an order.
> To grow strong enough for anything.
  pf_choose(:ch1_kaito_stance, :strong)
  pf_bond_add(:KAITO, +1)
  [portrait: KAITO, smug] Honest answer. Strength keeps your voice from shaking.
> To find the truth about Velmora.
  pf_choose(:ch1_kaito_stance, :truth)
  pf_bond_add(:KAITO, +1)
  [portrait: KAITO, neutral] Careful what doors you push open, kid. Some were bolted for a reason.
(All branches:)
[portrait: KAITO, neutral] Head west down the Strand Road to Saltmere. Dorian Pell's stage will teach you rhythm.
[name: Kaito] My Senior Disciples keep Proving Dojos inside every major city's Pokémon Center — spar them whenever your footing slips.
[name: Kaito] I'm transferring down to Nadir's Ironreach Pit before summer.
[portrait: KAITO, sad] Trouble's coming to the lower wards—and Nadir only listens to fists that don't lie.
[portrait: KAITO, happy] Train hard, \PN. Next time we meet in a ring, I won't swap my belt.
```

### Chapter 1 Sidequest Hooks (`story/16_SIDEQUESTS_AND_BONDS.md`)
- **`EL_FIRST_LESSON`:** Help a nervous Proving Ring novice land their first clean type-neutral sparring win.
- **`EL_TART_THIEF`:** Track the cheeky berry-bandit raiding Wenna Hale's cooling rack at Hale's Bramble.
- **`EL_SCARECROW`:** Investigate a "haunted" orchard scarecrow that turns out to be a lonely Cacturne/Murkrow shelter.
- **`EL_MASTER_OF_NOTHING`:** Outwit a boastful retired monk on Ferrymen's Mile teaching "zero-move stance."
- **`ZE_FORM_7B`:** Untangle an absurd Meridian survey-permit form loop for a stranded dock clerk.
- **`CB_KAITO_1` (*Stance of the Belt*):** Sunset cliffside spar with Kaito & veteran `Sawk` — learn why Sawk ties its black belt before every bout (`+2 Kaito`, `BLACKBELT` fragment, `EXPCANDYS x3`).
- **`PD_MANKEY_ORCHARD`:** Calm a furious wild Mankey troop (*Pokédex: one angry Mankey sets off the whole colony*) agitated by a humming Lattice marker near Hale's Bramble (`PECHABERRY x5` + `Event Mankey`).

---
---

# CHAPTER 2 — "Curtain Up, Masks On"

**Chapter Start:** `V102 = 2`, `Player Cap = 30` · `CHAPTER CARD: Chapter 2, "Curtain Up, Masks On"`
**Traveling Crew:** **PC + Juno** (hauling forty of Wenna's bramble tarts for the Saltmere Pageant!) + **Kestrel** swept into shelter by a coastal squall.

## Maps 527 / 528 — The Strand Road (`Lacecliff Walk` & `Marram Down` · `:BEACH`)

### EV "Hale Bell Checkpoint — Crownhaven's White Seal" (Map 527)
```
[name: Accord Guard] Papers for the Strand Road—wait. You're the null one from the dock?
[name: Accord Guard] Funny. Courier brought a white wax seal from Crownhaven this morning saying let you pass.
[portrait: JUNO, shocked] Crownhaven?! Why does the Sovereign's office already know our names?!
[name: Accord Guard] Above my pay grade, miss. Move along—squall's rolling off the headland!
```

### EV "Marram Down — The Prompter's Box" (Map 528, Optional Foreshadowing)
```
(Beside the touring players' wagons sits a salt-warped wooden prompter's box. Tucked inside is a yellow AF 140 Accord censor slip:)
SIGN / NOTE: "BY ORDER OF SOVEREIGN ODO PRELL — DELETE STANZA IV ('THE RETURN') FROM ALL REGIONAL PAGEANTS."
```

---

## Maps 540 / 546 / 547 — Thistledown Manor (Haunted Theatre Romp · Pure Pokédex Lore!)

### EV "Driven Inside by the Squall" (Autorun at Manor Foyer)
```
(Rain hammers the chalk cliffs. You and Juno duck through tall iron gates—straight into a soaked, furious Kestrel wringing water out of his black coat.)
[portrait: KESTREL, angry] Are you two FOLLOWING me?!
[portrait: JUNO, panic] It's pouring! And these tarts are getting soggy!
(The velvet foyer curtains draw shut by themselves with a theatrical WHOOSH. Candles flare violet!)
SE: ghost_laugh_chime
(Three giggling Shuppet float down from the chandelier—Pokédex: feeding eagerly on Kestrel's simmering jealousy and spite! A cracked teacup hops across the carpet, spilling a cheeky Sinistea, while a lonely Mimikyu in a patched velvet cape bows desperately for applause.)
[portrait: JUNO, happy] Aww, look! It's a retired theatre house! They want an audience!
[portrait: KESTREL, deadpan] I am NOT acting in a ghost play with Team Compost.
(A mischievous Gastly drops a cardboard paper crown squarely onto Kestrel's head. Every Shuppet claps wildly!)
[bubble: KESTREL, angry, anger] GET THIS OFF ME!
(Trio performs three chaotic Pokémon-theatre scenes through the Manor wings—dodging Sinistea ambush teacups and cheering Mimikyu's dramatic pratfalls!)
```

### EV "Act III — The Crack in Kestrel's Armor" (Manor Main Stage)
```
(Spotlights snap onto center stage. The Mimikyu nudges a parchment cue-card toward Kestrel: "THE PRINCE SPEAKS TO THE MISSING QUEEN.")
[portrait: KESTREL, deadpan] Ridiculous. Just read the stupid line so the door unlocks.
[name: Kestrel] "They broke your name in the square, and called it justice."
(His voice drops—suddenly stripped of sarcasm, raw and quiet in the echoing hall.)
[portrait: KESTREL, sad] "They left me your coat, and told me not to ask where you went."
(Dead silence. Even the Shuppet stop giggling. Mimikyu lowers its painted disguise and gently pats Kestrel's boot.)
[portrait: KESTREL, shocked] ...What are you staring at?! That—that wasn't even the line on the card!
(Juno doesn't laugh. She doesn't tease. She quietly lifts a dry wool cloak off a prop rack and drapes it over his soaked shoulders.)
[portrait: JUNO, neutral] Here. You're shivering.
[portrait: KESTREL, sad] ...Tch. Whatever.
(The ghostly Matriarch of the house bows gracefully and gestures toward the open stage wings.)
[name: Matriarch Phantom] Bravo! Stay with our company, dear players... stay onstage forever!
(Beside her, a trembling ghost-butler furiously mouths: DON'T.)
> Politely bow and decline—the rain has cleared.
  (The Mimikyu cheers, presenting a gleaming SPELL TAG, and a friendly wild Litwick hops along behind you! Foyer doors swing open.)
> Accept her offer to stay onstage forever.
  Prismfall.game_over(:GO_CURTAIN_CALL)
  (Epitaph: "Your notices were excellent. The run has not closed. It never will.")
```

---

## Maps 140 / 146 / 147 — Saltmere Free Port (Breakwater & Rival Beats)

### EV "Arrival — The Ceremonial Booing" (Map 146, Harbour)
```
(Saltmere sparkles in plain, bright sea-air—no neon, no frost, no creeping glass. A gilt royal tax barge bearing Elowen's crown rows into the cove.)
(Up on the harbor balustrade leaps a silver-haired showman in a plum velvet coat, flourishing a silver-topped cane!)
[portrait: DORIAN, happy] Citizens of Saltmere! Queen Maelis's tax collectors have graced our humble bay!
[name: Dorian] Sopranos, on my downbeat! Basses, hold the vowel! A-one, a-two—
[name: Harbor Crowd] BOOOOOOOOOOO! (In pristine four-part harmony!)
[portrait: DORIAN, smug] Magnifique! Truly, the Blank Plate keeps our miracles modest, so we must invent our own!
[portrait: DORIAN, happy] Ah! Fresh challengers with Juno's mother's bramble tarts!
[name: Dorian] Tonight is the Pageant at the Lantern Theatre—and tomorrow, my Pell Playhouse awaits your challenge!
```

### EV "Prop Room Seed & Rival Spar J1" (Map 140, Promenade Green · `:MEADOW`)
```
(In the Lantern Theatre prop room, fresh Accord blueprints for the Festival show the Sovereign's Crown with a visibly smaller center stone—Crown Seed 2/3.)
(Outside on the sunlit green, Juno bounces on her toes beside her tiny Bounsweet.)
[portrait: JUNO, happy] Before we face Dorian's troupe, spar with me, \PN!
[name: Juno] My little Bounsweet's been practicing all week—show us what Kaito taught you!

BATTLE: RIVAL_JUNO (J1) | Field: :MEADOW | Singles | Lv 23–25
  Team: Cottonee (23) · Petilil (23) · Roselia (24) · Ace: Bounsweet "Sweetpea" (25)

(After battle:)
[portrait: JUNO, happy] Whew! You really did learn Kaito's stance!
[name: Juno] Come on—salt-caramel on the breakwater before curtain up!
```

### EV "Breakwater Sunset — Aunt Elin, Authored PC Speech & The Clash" (Map 146, Dusk)
```
[Waves lap against sea-salt stone. You and Juno share warm salt-caramel while gulls wheel orange against the clouds. Sweetpea nibbles a sugar crumb right beside your Starter.]
[portrait: JUNO, sad] Ever wonder why my flower wreath never wilts, \PN? Like, not even one browned petal at the tip?
[name: Juno] It's from the Bride Tree in Verdance. My Aunt Elin... she was Fixed into it when I was three.
[portrait: JUNO, neutral] Uncle Rowan says the tree keeps blooming because the Meadow Plate won't let go—like winter forgot our address.
[name: Juno] Everybody in Velmora carries a secret like that tucked under their sleeve.
[name: Juno] What about you? On the dock... what did that machine actually print?
> Tell Juno the truth—it printed NULL.
  pf_choose(:ch2_juno_null, :tell)
  pf_bond_add(:JUNO, +2)
  [portrait: JUNO, shocked] NULL...? Wait—blank? Like the orchard Veil didn't touch you or your partner at all?!
  [portrait: JUNO, happy] Okay. Locked in the vault. Team Compost keeps its secrets, cross my heart!
> Deflect—"Just a salty Porygon."
  pf_choose(:ch2_juno_null, :deflect)
  [portrait: JUNO, sad] ...Okay. You don't have to tell me till you're ready. I ramble enough for both of us anyway.
> Say nothing.
  pf_choose(:ch2_juno_null, :silent)
  [portrait: JUNO, neutral] Fair enough. More salt-caramel for both of us, then.
[Juno's eyes catch the tarnished silver Choir tuning-fork peeking from your coat strap as dusk glints off the etched initials: "I. & M."]
[portrait: JUNO, neutral] Hey... that silver fork you keep checking whenever we pass the water. Was that your mum's?
[name: Juno] Why'd you really get on the last ferry, \PN? Nobody rides into a quarantine just for badges.
[AUTHORED PC SPEECH — Breakwater Dusk:]
> "She asked me to give this back to 'M.'—and hear Velmora's sea once more."
  \pf[PLAYER, sad] She asked me to give this back to "M."—and listen to Velmora's sea once more for her.
  [portrait: JUNO, sad] ...Oh, \PN. Whoa—you really do talk when it matters, don't you?
  [portrait: JUNO, happy] Then we're finding "M." together. I'm really good at asking strangers way too many questions!
> "She told me not to come here. I need to know why."
  \pf[PLAYER, neutral] She told me to stay away from Velmora. I need to know what she was running from.
  [portrait: JUNO, neutral] ...Yeah. Secrets get heavier the longer people hide them. You've got me on your side.
[Bootsteps scrape the sea wall. Kestrel leans against a mooring post, scowling toward the Lantern Theatre.]
[portrait: KESTREL, deadpan] You two done trading bedtime stories? The theatre bells are ringing.
[portrait: JUNO, angry] You know, you could try talking like a human being once in a while, Kestrel!
[name: Juno] You act like letting anybody stand within five feet of you is going to break your ribs!
[portrait: KESTREL, angry] Better than smiling at a rotting continent and pretending bramble tarts fix it, Hale!
[portrait: JUNO, sad] ...I smile because if I don't, I'll start crying and never stop.
[Kestrel's mouth snaps shut. His fingers tap twice against his sternum. He turns away fast.]
[portrait: KESTREL, neutral] ...Just don't be late for the play.
```

---

## Map 145 — Lantern Theatre (The Hijacked Pageant)

### EV "The Loyal Three & The Gossamer Ogre" (Autorun)
```
[Velvet seats packed wall to wall. Onstage, papier-mâché heroes dressed as Okidogi, Munkidori, and Fezandipiti strike noble poses over a crouching actor in a horned Ogre mask.]
[portrait: DORIAN, happy] Behold, fair Elowen! The Loyal Three—noble guardians driving the wicked Gossamer Ogre back into the dark!
[MID-ACT: Every oil lantern in the theatre SNAPS cold grey!]
SE: lights_cut_chime
[Through the painted forest backdrop steps a tall figure in an ash-grey cowl and carved bark mask shaped like Ogerpon. Beside them looms a towering, eerie Trevenant, pale roots groaning across the floorboards.]
[Pokédex Note: Trevenant controls the trees of the forest and traps anyone who exploits the woods.]
SE: phantom_force_tear
[Trevenant sweeps one ghostly bough—Phantom Force slices the painted Accord banner cleanly in half!]
[portrait: MOURNER, neutral] Three hundred years of applause!
[name: The Mourner] [voice eerily doubled by a hidden Chimecho resonance] Ask your Warden why nothing in Verdance ever rots!
[Juno gasps—her hand flies straight to her never-wilting wreath!]
[name: The Mourner] Ask your Sovereign why the old capital sleeps underwater!
[name: The Mourner] Ask why your noble Loyal Three wore POISON on their collars!
[portrait: MOURNER, angry] Let the land grieve!
[High in the catwalks, a grey-cloaked woman—Thistle—gestures sharply. Her Scyther slices the fly-ropes with one clean X-Scissor! The heavy velvet curtain drops safely BETWEEN the cast and the audience—hurting nobody.]
[portrait: THISTLE, neutral] Keep the civilians back! Nobody bleeds tonight!
[Two Bereaved Hollow trainers vault onto the apron to block the Accord guards—and challenge you!]

BATTLE: HOLLOW_GRUNT (Pair) | Field: :GRAND_STAGE | Singles/Double | Lv 25–27
  Team: Phantump (25), Ariados (26), Shiftry (26), Duskull (27)

[After battle, the Mourner turns toward the aisle—and locks eyes straight onto YOUR face.]
[portrait: MOURNER, shocked] ...You.
[A burst of thick white Cotton Spore floods the stage! When it clears, the Mourner, Trevenant, and Thistle are gone—leaving only one handful of bare, dark soil on the boards.]
```

### EV "Backstage — Vesper, Ines Memory #2 & The Gilded King" (Autorun backstage)
```
[Backstage is breathless chaos. A poised young woman in Prism Choir robes kneels beside you with a gentle Leafeon at her heel.]
[name: Vesper Lindqvist] You didn't flinch when the roots moved. I'm Vesper—keeper of the Eevee Octave.
[name: Vesper Lindqvist] My eight singers walk every kingdom in Velmora. Find them, and you'll hear the whole song.
[Optional double spar vs. Vesper & Lyra unlocks CR_OCTAVE!]
[Dorian pulls you into his dressing room and clicks the brass latch. For five haunting seconds, his booming showman smile vanishes completely—leaving only a tired, sharp-eyed man in plum velvet.]
[portrait: DORIAN, sad] He wasn't lying about the capital, darling.
[From beneath a false mirror-frame, Dorian draws a brittle, banned quarto—Act I of "The Gilded King" by Ansel Crewe, AF 52.]
[portrait: DORIAN, neutral] Take the Prologue. Read the line on page four: "If heaven will not kneel, we'll build a chain."
SE: key_item_get
[Received: BANNED PLAY — THE GILDED KING, ACT I!]
[As you tuck the quarto into your pack, Ines's tarnished silver tuning-fork slips halfway out of its salted linen. Dorian freezes completely—one ringed finger hovering over the silver tines.]
[portrait: DORIAN, shocked] ...Wait. Don't move a muscle, darling. May I?
[He taps the fork lightly against his silver cane. A pure, luminous Choir pitch rings across the silent dressing room.]
SE: tuning_fork_chime
[portrait: DORIAN, sad] ...Ines. Oh, stars above, that is Ines's pitch.
[name: Dorian] AF 288—the autumn Choir gala right here in my playhouse. Still the finest alto I ever hosted.
[name: Dorian] After curtain, your mother and Morwen Vane crept backstage in their white Choir robes and raided my prop kitchen—stole an entire warm tray of Saltmere salt-caramel right off the stove!
[portrait: DORIAN, happy] Two dignified luminaries of Crownhaven giggling like pickpockets with caramel stuck to their cuffs, swearing they'd come back to sit on our breakwater when the noise died down.
[portrait: DORIAN, sad] ...Neither of them ever got their quiet afternoon. Keep that fork safe, darling—and don't tell Crownhaven whose initials are scratched on the stem.
[Dorian draws a deep breath, straightens his silk cravat, and snaps his silver cane against the boards—the grand showman grin roaring back into place!]
[portrait: DORIAN, happy] Now! No masked melodrama cancels MY matinee!
[name: Dorian] The curtain STILL rises, darling! Meet me at Pell Playhouse—Meloetta's already warming up her high C!
[Outside the stage door, Kestrel stands white-faced in the damp alley, clutching his coat collar.]
[portrait: KESTREL, shocked] That doubled voice... no. She'd never—she couldn't still be—
[He bolts north toward the Weavers' Road before Juno can call his name.]
```

---

## Maps 150 / 154 — Pell Playhouse (Gym 1 — Dorian Pell · `:GRAND_STAGE` · Cap `30`)

### EV "GYM 1 — Dorian Pell: The Greatest Showman" (`DOR-1`)
```
CUTSCENE: DOR-1 ("Curtain Up!")
  1. Heavy crimson velvet curtains sweep open on cue. Gold footlights snap up across the polished boards (:GRAND_STAGE).
  2. From the royal box drifts MELOETTA, humming a luminous harmonic phrase that turns the air gold.
  3. Juno waves wildly from the front stalls with a paper cone of salt-caramel.
  4. Dorian steps into the center spot, bows with his velvet hat sweeping the boards, and snaps his cane!
```
```
[portrait: DORIAN, happy] Ladies, gentlemen, and one remarkable ferry child—WELCOME TO THE GRAND STAGE!
[name: Dorian] Six artists! Every mask, every mirror, every song—and my dearest muse!
[portrait: DORIAN, smug] Show the spotlight who you are, \PN!

BATTLE: LEADER_DORIAN (Gym 1 — Normal) | Field: :GRAND_STAGE | Singles | Cap 30
  1. Smeargle (Lv 27, Technician) — Spore, Sticky Web, Sketch / Quick Attack, Encore
  2. Chatot (Lv 28, Tangled Feet) — Chatter, Hyper Voice, Sing, Roost
  3. Hisuian Zorua (Lv 28, Illusion) — Bitter Malice, Shadow Sneak, Swift, Nasty Plot *(echoes the Mourner!)*
  4. Ditto (Lv 28, Imposter) — Transform
  5. Kecleon (Lv 29, Protean) — Fake Out, Shadow Sneak, Sucker Punch, Dizzy Punch
  6. ACE: Meloetta (Lv 30, Serene Grace) — Relic Song (Aria ↔ Pirouette!), Teeter Dance, Psybeam, Acrobatics

(Mid-battle, when Meloetta casts Relic Song and pirouettes onto her toes:)
[portrait: DORIAN, happy] SECOND ACT! Change the tempo, my darling!

(After Victory:)
(The stalls erupt in thunderous applause. Meloetta curtsies gracefully and drifts down to pat your shoulder.)
[portrait: DORIAN, happy] BRAVO! STANDING OVATION!
[name: Dorian] The Spotlight Seal is yours—wear it loud enough to wake Crownhaven!
SE: badge_get
(Received: SPOTLIGHT SEAL — Badge 2! Level Cap raised from 30 to 35!)
(As the second seal clicks into Voss's badge case, it chimes a TWO-NOTE HARMONIC INTERVAL!)
SE: badge_case_note_2
(Dorian's booming laugh stops dead. His eyes widen.)
[portrait: DORIAN, shocked] ...Darling.
[name: Dorian] In Saltmere, under the Blank Plate, nothing is supposed to do ANYTHING.
[portrait: DORIAN, neutral] Keep a careful eye on whoever gave you that case.
```

### EV "Gift Eevee 'Understudy' & Comedy Scene 'Tree #3'" (Playhouse Lobby)
```
[portrait: DORIAN, happy] Enter, stage left, our brave challenger! And—what is THAT glorious creature?!
(A fluffy brown Eevee with a tiny red velvet bow trots out carrying a wooden branch in its teeth.)
[name: Dorian] Forty auditions! Never cast! Tonight, little one, you shall play... TREE NUMBER THREE!
[emote: music, Eevee]
[portrait: DORIAN, sad] ...Ah. My stage manager informs me Tree Number Three has been cut for pacing.
[emote: dots, Eevee]
[portrait: DORIAN, crying] Don't look at me like that! It's a cruel business! I was cut from my own biography!
[bubble: JUNO, angry, anger] You cut a TREE? From a play about a FOREST?!
[portrait: DORIAN, smug] There are still two trees, darling. It's a very efficient forest.
[portrait: DORIAN, happy] Take Understudy with you, \PN! In Velmora, an Eevee's shifting DNA answers every Plate it walks across.
(Received: EEVEE "Understudy"!)
```

### EV "Chapter 2 Close — The Torn Proclamation" (Saltmere North Gate)
```
(At Saltmere's charter stone, a royal herald in Queen Maelis's green-and-gold nails a fresh parchment: "BY ROYAL DECREE — SALTMERE FREE PORT HELD LIABLE FOR THE HOLLOW OUTRAGE.")
(Dorian strolls up, smiles dazzlingly at the herald, and tears the decree cleanly down the middle.)
[portrait: DORIAN, smug] Tell Her Majesty her grammar was atrocious.
[portrait: JUNO, happy] North Gate's open! Briarwick's just up the Weavers' Road—and I have silk-moth eggs for Uncle Rowan!
(Set V102 = 3. North Gate opens to the Grey Saltings!)
```

### Chapter 2 Sidequest Hooks (`story/16_SIDEQUESTS_AND_BONDS.md`)
- **`EL_LAST_PLANK`:** Help Saltmere's aging shipwright salvage seasoned driftwood off Lacecliff Walk.
- **`EL_TIDE_POOL_FEUD`:** Settle a comic territorial turf war between rival Krabby and Clauncher pools.
- **`EL_LANTERNS`:** Relight Saltmere's harbour beacon lanterns dimmed by prankster Chinchou.
- **`EL_PAINT_LOFT`:** Gather natural cliff-ochre and berry pigments for the Playhouse Smeargle set-painters.
- **`EL_SOUND_OF_SALTMERE`:** Record three harbor melodies for a deaf-in-one-ear composer on the Promenade.
- **`EL_GLASS_FOAL`:** Calm a startled Ponyta spooked by a glass-chiming salt drift on Marram Down.
- **`EL_SAND_CROWN`:** Solve the children's Sandygast castle riddle on Saltmere Beach.
- **`ZE_FIELD_SURVEY`:** Assist a nervous Zenith graduate logging Blank Plate vs. Beach field readings.
- **`CR_OCTAVE` (Start):** Begin Vesper Lindqvist's 8-kingdom **Eevee Octave** questline backstage at Lantern Theatre.
- **`CB_JUNO_KESTREL_1` (*Two Seats on the Breakwater*):** Optional twilight hangout mediating Juno and Kestrel's first honest clash beneath the harbor lanterns (`+1 Juno, +1 Kestrel`).
- **`PD_MIMIKYU_CURTAIN`:** Return to Thistledown Manor with Dorian's scrap velvet to sew a stage cloak for the applause-hungry `Mimikyu` (*Pokédex: desperate to be loved*) — rewards `SPELLTAG` & plants Celestine's Ch18 theme!
