# Script: Chapter 5 — "The Night the Light Broke" (Lock Road, Brassfall Union Hall → Lumen City Gala & Zap Plate Shatter Climax)

> **SUPERSEDED (2026-12-26).** This is the story before the December reboot: do not build, cite or review from it. The built story is `story/50` to `70_REBOOT_SCRIPT_*.md`; the story that ships is v8 (`CANON.md` section 3). See `CANON.md` at the repository root.

> **In the game:** Rook's gym (**Gym 4**, Cap 40; `mapgen/layouts/circuit_gym.py`) is fought in this chapter, after the blackout and before the Gala, so the Gala, the Shatter and Valen are played at Sahar's cap 44. This script's "Gym closed" beat is not staged.
> **Levels and caps** in this script are from when it was written (the 12-07 reboot); the game's are in `design/LEVEL_CURVE.md` and `pbs/trainers.txt`.

> **Canonical Lock:** 2026-12-07 Story Reboot Master Bible + 2026-12-10 Story Buff-Up Blueprint (`00_MASTER_SPINE.md`, `01_ACT_I_THE_LAST_FERRY.md`, `story/04_ACT_I.md`, `story/03_CAST.md`, `story/10_CHOICES_ENDINGS.md`, `story/16_SIDEQUESTS_AND_BONDS.md`).
> **Scope:** Chapter 5 (*The Night the Light Broke* — Lock Road `580–595` incl. **Brassfall Union Hall** & **Ebb Hollow**, Lumen City `180/181`, Meridian Spire `185/186`, Spire Vault `187` [Sweetpea evolves `Bounsweet → Steenee`!], Shattered Lowlight `608` [Foreign Starter Beat 2!], **Interlude I: Lamplight** `105/106`).
> **Structural Twist:** **NO GYM 4 YET!** You arrive in dazzling Lumen City expecting Gym 4 — instead, the Zap Plate Shatters first, Rook closes his doors in shock, and **Gym 4 opens in Act II (Chapter 6)** at Cap `44`!
> **Traveling Crew:** **PC + Juno + Tamsin**.
> **World Soul Law:** 100% Pokémon-native threats, Moves, Fields, Plates, Plate Splitters, and canonical Pokédex biology/folklore.
> **Strict No-Jokes Zone:** ZERO jokes, ZERO comic emotes, ZERO speech-bubble pops from the exact instant the Gala lights shudder grey until Interlude I closes.

## Conventions
Same as `20_SCRIPT_CH0-2.md`: `[portrait: NAME, expr]` on first line and expression changes, `[name: Name]` thereafter, rare `[bubble: NAME, expr, emote]` (`<= 3` per conversation; ZERO inside No-Jokes zones), `> option` prompts, `BATTLE:` blocks, bracketed `[stage directions]`, concise `<= 105` char lines per RPG box.

---

# CHAPTER 5 — "The Night the Light Broke"

**Chapter Start:** `V101 = 1`, `V102 = 5`, `Player Cap = 40` (raised to `44` after Gym 3, carrying into Act II!) · `CHAPTER CARD: Chapter 5, "The Night the Light Broke"`

## Maps 580–595 — The Lock Road (`Reedholms → Brassfall Union Hall → Ebb Hollow → Coppice Ride → Arc-Lamp Mile`)

### EV "The Reedholms — Echoes of Ebbmouth" (Map 580 · `:BEACH` / Rain)
```
[Rain hisses across reed islets joined by wet willow boardwalks. If :ebb_teo != :stand_back, a narrow reed-cutter's punt glides quietly out of the rushes beside a patrolling Carvanha.]
[if :ebb_teo == :cover]
  [portrait: TEO, smug] Don't wave. You'll make me look like I've got polite friends.
  [name: Teo] You stepped straight between Marchetti's Houndoom and my neck. The Hollow pay their debts—eventually.
  [portrait: TEO, sad] Tell Mari I'm eating real meals. And tell Wenlow if he loses that dented tin in Mirefen, I'm swimming down there myself.
[if :ebb_teo == :talk_down]
  [portrait: TEO, neutral] Mari let me walk once the Directorate cleared Mill Quay.
  [name: Teo] ...Maybe Uncle Rowan's right. Maybe yanking relays blind isn't fixing a thing. Keep your head up in Lumen.
[if :ebb_teo == :stand_back]
  [WANTED POSTER on a smoke hut: "TEO REYES — SABOTAGE OF THE MERIDIAN TIDAL LATTICE." Someone drew him a fierce moustache and wrote beneath it: "HE PULLED PELLA OUT."]
```

### EV "Brassfall Union Hall — Warm Soup & Old Copper" (Map 582 · Lived-In Lock Road Heart)
```
[A low red-brick union hall straddling the canal lock, smelling of barley soup, wet wool, and ozone. Off-shift Meridian linesmen and retired sluice-hands crowd long pine benches beneath brass lamps. At a corner table, Juno writes furiously on a sheet of green-ink stationery—every line slanting downhill toward the right edge.]
[name: Union Steward] Dry your coats by the stove, kids! Barley soup's two coppers—free if you've got mud on your knees!
[portrait: TAMSIN, happy] Oh, bless you—my fingers were going numb from that marsh wind. Here, \PN, sit before your soup goes cold.
[portrait: JUNO, happy] Hang on, hang on—I'm almost done writing Mum and Dad! Look, Sweetpea's helping hold the corner down!
[Juno's tiny Bounsweet sits proudly on the edge of the slanted green-ink page, leaving a faint berry-smudge beside the word "EBBMOUTH".]
[portrait: TAMSIN, deadpan] Juno, your handwriting's sliding off the table like a sled. Why are you writing in green ink?
[portrait: JUNO, blush] Because Uncle Rowan gave me the bottle when I was ten! Wait—don't read the part where I bragged about you tearing up—or, uh, handling—Briarwick's contract!
[name: Old Linesman] Hold up—did I hear somebody say Professor Imelda Larch sent you up the Lock Road?
[portrait: JUNO, happy] Yes, sir! We came straight from Tidewatch Station!
[name: Old Linesman] Hah! Worked Sluice Number One under Imelda back in AF 289. Finest engineer Velmora ever bred.
[name: Old Linesman] Used to climb the wet gantries herself in that ragged oilskin coat, cussing out loose bolts and pouring kelp tea nobody dared drink.
[name: Young Mill-Hand] Heard she used to work right beside Chairman Voss before he built the Spire.
[name: Old Linesman] Aye. Two peas in a copper pod back then—drawing lamp-maps on the back of tavern menus, swearing no kid in Zenith or Isenmar would freeze in the dark again.
[name: Old Linesman] Funny thing, though. Last spring Meridian bolted new red meters onto every lock-house door.
[name: Young Mill-Hand] Rates went up twice while the lights up on Concourse Plaza got twice as bright.
[name: Old Linesman] You tell Imelda if you see her at that Gala: Sluice Number One still hums crooked after midnight. Like a tooth that needs pulling.
[portrait: TAMSIN, sad] ...Even down here on the canal, people can hear the wire straining.
[portrait: JUNO, neutral] Let's mail my letter at the lock-box and keep moving—Lumen's glow is already painting the clouds!
```

### EV "Optional Landmarks — Voltaic Sluiceworks (584) & Ebb Hollow (588)"
```
[At Voltaic Sluiceworks 584: a brass builder's plate reads "VOLTAIC SLUICE No. 1 — DESIGN: I. LARCH, CHIEF ENGINEER." Scratched tiny beneath it: "SORRY." Beside the door in bright pink paint: "ROOK WAS HERE — EP. 112 'HAUNTED HYDRO' — STAY CHARGED!"]
[At Ebb Hollow 588, :BLEED: an entire river hangs suspended overhead in house-sized floating spheres of water while wild fish swim calmly through mid-air. Along the quiet drowned lane stands empty House No. 9.]
[Chalked in crooked child's letters across House No. 9's wooden front door: "WE'LL BE BACK SATERDAY."]
[portrait: JUNO, sad] ...Look at the chalk on that door. They misspelled Saturday.
[portrait: TAMSIN, sad] They thought they were leaving for a weekend. Look at the kitchen curtains—still pinned open for the breeze.
[name: Ebb Hollow Fisher] [outside the Veil] Seven years ago my neighbour wrote that for the milkman. Still brings a fresh bottle every Tuesday, just in case.
[portrait: JUNO, neutral] Come on, \PN... let's not stay by this hedge too long. My wreath's starting to tingle.
```

### EV "Coppice Ride — First Sight of the Crownwall" (Map 595)
```
[The pine ridge breaks open. Rising sheer across the southern horizon gleams a mountain-tall wall of pale, luminous white stone—the Crownwall ringing Crownhaven.]
[A cold, sharp pulse darts straight through the star-shaped scar beneath your sternum. You catch your breath, hand pressing against your coat.]
[portrait: TAMSIN, panic] Hey—\PN! Stop a second—you just went white as bleach! Are you dizzy?!
[portrait: JUNO, neutral] That's the Crownwall... Crownhaven's right behind it. Where the Decennial Festival happens.
[name: Juno] Remember what your mum wrote in that letter? "Don't go to Crownhaven." ...Good thing we're turning east for Lumen instead!
[portrait: TAMSIN, neutral] Drink some water anyway. And keep your coat buttoned—Zenith's night wind cuts straight off the plateau.
```

---

## Maps 180 / 181 — Lumen City (`Concourse` & `Lowlight` · Pre-Gala Warmth & Chemistry!)

### EV "Big-City Wonder & The Grated Lifts" (Map 180, Lumen Concourse)
```
[Lumen City blazes like a dropped star. Brass-and-glass skybridges soar between neon towers; sleek airships drift overhead; zippy Rotom delivery drones hum past gleaming banners reading: "TEN YEARS OF LIGHT — MERIDIAN CONCORD."]
[portrait: JUNO, happy] WHOA! Look at the streetlamps—even the tram rails are humming gold! And look up there, that's a giant billboard of Rook Calder!
[portrait: TAMSIN, neutral] Ten stories of neon just to sell hair gel and circuit drinks... my whole village runs on less current than that left eyebrow.
[Ten paces off the gleaming Concourse sits a heavy iron freight-lift grate leading straight down into smoky darkness—Nadir.]
[name: Zenith Guard] Move along, Sump-crawler! Freight lifts lock at dusk for the Luminescence Gala! Back downstairs!
[name: Nadir Porter] I've got three crates of fish-oil for the Concourse kitchens—I'm on the schedule!
[name: Zenith Guard] Schedule changed at noon. Down the stairs before I call Directorate!
[portrait: TAMSIN, sad] ...Ten years of light up here, and they bolt an iron grate over everyone holding up the floor.
[portrait: JUNO, sad] Look—there's brick steps down under the skybridge. Smells like warm pretzels and ginger soda! Let's walk down there instead.
```

### EV "Meeting Dex & His Yamper — Warmth in Lowlight" (Map 181, Lowlight Steps)
```
[Down a flight of warm, brick-paved alleys beneath the neon skybridges—Lowlight—strings of cozy yellow bulbs sway above corner shops and laundry lines. A loud, beaming twelve-year-old boy juggles clinking green bottles of Fizzbolt Soda while a round, endlessly bouncy YAMPER zooms in lightning-sparking figure-eights around his scuffed sneakers!]
[Pokédex Note: Yamper chases anything that moves in hopes of treats, generating cheerful sparks from the base of its tail.]
SE: cry_yamper_happy
[portrait: DEX, happy] Step right up! Ice-cold Fizzbolt! Best fizz under the skybridges—half what those shiny kiosks topside charge, and twice the bubbles!
[Yamper spots your foreign Starter peeking beside your leg, yips joyfully, and skids straight over to sniff your partner's nose—tail fizzing harmless golden sparks!]
[portrait: DEX, happy] Whoa, easy, Bolt! Down, boy! Hah—look at that, he never walks up to strangers that fast!
[name: Dex] Wait a second—hold everything! Are those FOUR Accord Seals shining in your belt case?!
[portrait: JUNO, happy] Yep! That's \PN—they beat Kaito, Dorian, Tamsin right here, and Marisol!
[portrait: TAMSIN, blush] Oh—hi, I'm not really a celebrity or anything, just—
[portrait: DEX, smug] No WAY! An actual Gym Warden AND a four-badge challenger standing on MY brick steps?!
[name: Dex] Come on, \PN—give me and Bolt five minutes! One quick alley spar before my evening delivery run!
[portrait: JUNO, happy] Aww, look at Bolt bouncing on his paws! Come on, \PN, give them a match!
[portrait: DEX, smug] Don't blink! Bolt's the fastest spark-pup under the third tier—let's go!

BATTLE: TRAINER_DEX (Friendly Lowlight Spar) | Field: :NEON_GRID | Singles | Lv 34–36
  Team: Voltorb (34) · Joltik (35) · Yamper "Bolt" (36, Ball Fetch — Spark, Play Rough, Nuzzle, Crunch)

[After battle, Yamper flops happily across Dex's sneakers, tongue lolling as your Starter nudges a fallen Poké Puff across the bricks toward it! Dex pops four frosty bottles and passes them around.]
[portrait: DEX, happy] Haha, you completely flattened us! Okay, okay—Fizzbolts on the house!
[portrait: JUNO, happy] Mmm! It tastes like tart Pecha berries and thunderstorms!
[portrait: DEX, happy] Secret's a pinch of ginger root—my mum taught me! Wait till my little sister Mira hears I battled a real Accord challenger!
[name: Dex] She's eight, right, and last week she tried to teach a stray Magnemite how to fetch spoons from the sink—
[name: Dex] Nearly magnetized the entire clothesline to Mrs. Osei's roof! Wait—I'm gonna tell you the rest tomorrow, I swear!
[portrait: TAMSIN, happy] You've got quite the arm juggling that crate, Dex. Mind your back on those wet stairs.
[portrait: DEX, smug] Hey, somebody's gotta keep Lowlight fizzy while the bigshots drink fancy bubbles up at Spire!
[portrait: DEX, happy] Catch you right at this corner tomorrow morning, \PN! Bolt—heel! Don't chase the tram again!
[Dex scoops up his rattling crate and dashes down the warm brick alley, waving back over his shoulder while Yamper yaps joyfully right at his sneakers.]
[name: Lowlight Baker] [leaning out a flour-dusted Dutch door with warm rolls] Take a seed-bun for the road, kids! That boy's gonna spill half those bottles before he hits Fourth Street!
[name: Marlo] [hanging yellow bulbs along the brick archway] Leave him be, old man—Dex's soda keeps half this lane laughing when the freight lifts shut early!
[portrait: JUNO, happy] Oh, thank you! Look, Tamsin, they put rosemary right into the crust!
[name: Lowlight Baker] Baked fresh before the Gala crowds hog all the grid-ovens topside! You kids come back tomorrow—I'll save a warm loaf for your little partner there!
[name: Marlo] Careful climbing back up to the Concourse, young ones. Neon gets bright enough up there to make you forget where the stairs drop off.
[portrait: TAMSIN, happy] ...Okay. I take back half of what I said about Lumen. That kid—and this whole alley—has more real light in it than the entire Spire.
[portrait: JUNO, happy] Right?! And did you see how much Bolt liked your partner, \PN? Tomorrow we're definitely coming back for warm bread and another crate!
```

### EV "Rook Calder's Debut & The Measuring Tape Incident!" (Map 180, Concourse Plaza — Comedy Scene Ch5)
```
[Back up on the blazing Concourse Plaza, a piercing synth jingle blasts overhead! A sleek, prankster ROTOM stuffed inside a hovering chrome camera-lens swoops straight down at eye level—Pokédex: plasma body infiltrating motors and lenses!]
[Sliding dramatically down a neon escalator rail lands twenty-year-old Electric Warden ROOK CALDER—bleached undercut, glowing holo-jacket, blinding practiced smile!]
[portrait: ROOK, happy] YO, LUMEN! Welcome back to the pre-Gala walk-around—hit that chime, check the voltage!
[name: Rook] Chat, say hi to the four-badge ferry prodigy live on the Concourse! Chat says hi! Chat says you look tired! Chat says drink water and hydrate your starters!
[portrait: ROOK, smug] And who's the mysterious entourage? Hold the lens right there, Rotom—let's get a crisp close-up for a million viewers—
[Rook's prankster Rotom swoops an inch from Tamsin's nose! Startled, Tamsin flinches backward—and her cloth tailor's measuring tape whips straight around Rotom's chrome lens-fins, tangling them both in yellow linen!]
[bubble: TAMSIN, panic, sweat] Ah—oh no, sorry! Hold still—your floating bug-lamp is pulling my bias tape—wait, why am I apologizing?!
[portrait: ROOK, shocked] Whoa—easy on the gimbal, sweetheart, that custom optic rig costs more than a tram car! Chat, the moth-lady's measuring my drone—
[portrait: TAMSIN, angry] Turn that blinking red light off for five seconds!
[name: Tamsin] Look at the dark circles under your eyes! You're grinning so hard your jaw's shaking, your collar hem's coming undone, and your Rotom's running hot enough to scorch raw silk!
[portrait: TAMSIN, deadpan] Do you ever actually sit down, eat real soup, and breathe when nobody's counting viewers?
[DEAD SILENCE across the plaza. Even Rotom stops buzzing, lens blinking one slow, confused orange beep.]
[For the first time in five years on live broadcast, Rook Calder's dazzling influencer smile drops clean off his face. He stares at Tamsin, completely short-circuited.]
[portrait: ROOK, blush] ...
[portrait: ROOK, shocked] [emote: sweat] ...Chat? Nobody clip that. I think I just got roasted by a cardigan.
[portrait: ROOK, blush] ...Wait. Nobody's actually looked past the lens and talked to me like that since I was fourteen.
[portrait: JUNO, smug] [whispering to PC] Ohhh. Bookmark this moment. Watch this space.
[Rook clears his throat fast, suddenly awkward and human as he gently helps untangle Tamsin's measuring tape from Rotom's casing.]
[portrait: ROOK, happy] Rook Calder. Uh—Circuit Gym's closed tonight for Voss's Gala prep, sorry, \PN! No cameras inside, I swear—wait, no, usually there's twelve cameras, I'll... maybe dim a few.
[name: Rook] Tomorrow morning, though? We melt the circuit! Meet me up at Meridian Spire—Voss gets weirdly quiet when I'm late!
[portrait: TAMSIN, blush] ...Pin that collar seam before you walk onstage, Calder. It looks crooked.
[portrait: ROOK, happy] Yes, ma'am! See you at the Gala!
[Ignites the Rook ↔ Tamsin slow-burn romance flag!]
```

---

## Map 195 — Lumen City, Spire District: **Spire Bulwark (`:CH05_VALEN_SPIRE_SAKUGA`)** *(Switch-Gated, First Entry Before Gala)*
```
[Crossing the Golden Compass Plaza toward Meridian Spire's grand staircase, Gala guests scatter as three masked Hollow operatives drop out of the storm-drains behind a flaring Chandelure and a snarling Houndoom.]
[name: Hollow Admin] Gala's cancelled! Clear the marble before the Spire's grid blows out from underneath you!
[portrait: TAMSIN, panic] Watch the fire! Get the crowd back toward the fountain—!
[Before your hand even reaches your belt, quiet footsteps descend the Spire steps. In plain white Sovereign's robes with one grey glove over his left hand, CHAMPION VALEN CORRIGAN steps squarely onto the compass medallion — unhurried, eyes flat and calm.]
[portrait: VALEN, neutral] Not on this plaza. Bronzong — Safeguard.
CUTSCENE: pfm_cutscene(:CH05_VALEN_SPIRE_SAKUGA)
  # Live-map Sakuga v4 choreography on Map 195 Golden Compass Plaza (snappy pace, zero forced cut-in):
  # Hollow's Chandelure (Shadow Ball) & Houndoom (Flamethrower) fire a dark-flame barrage; Valen's Bronzong absorbs it
  # behind hexagonal Safeguard, then Valen's Gallade blinks across the plaza with type-accurate twin blades:
  # Night Slash (Dark, 2x SE vs Ghost Chandelure) and Sacred Sword (Fighting, 2x SE vs Dark Houndoom)!
[The Hollow squad recalls its downed Pokémon in panic and bolts east into the tram tunnels. Valen doesn't chase. He adjusts his grey cuff by a fraction of an inch.]
[portrait: VALEN, neutral] The Spire stands on more than stone. Stand down.
[He turns back up the marble steps without once raising his voice or looking back — leaving Juno and Tamsin staring in hushed silence.]
[portrait: JUNO, shocked] ...He didn't even blink. That's the Sovereign?
[portrait: TAMSIN, sad] Not a hair out of place. Somehow that's scarier than shouting.
```

---

## Maps 185 / 186 — Meridian Spire (The Luminescence Gala & The Expanded Voss/Larch Confrontation)

### EV "Gala Reception — Pins, Silk & Champagne Glass" (Map 185, Grand Atrium Floor)
```
[Glass elevators glide silently upward into a ballroom suspended above the clouds. Waiters carry sparkling amber juice beside towering floral arrangements wired with tiny copper filaments. Juno tugs nervously at the let-down hem of her best flower-girl dress while Tamsin drops cleanly to one knee with two brass pins between her lips.]
[portrait: JUNO, panic] [emote: sweat] Ow—wait, don't move, I think my heel caught the hem again! Why is every floor in Zenith waxed like a frozen pond?!
[portrait: TAMSIN, deadpan] Hold still, Juno. Three more stitches and you won't trip straight into a crystal fountain.
[portrait: JUNO, happy] You really carry a sewing kit in your Gala purse? You're a saint, Tamsin!
[portrait: TAMSIN, neutral] I carry two needles, silk thread, and chalk everywhere. Never trust a room where nobody has dirt under their fingernails.
[Near the marble fountain, Calla Wren stands immaculate beside a guest clipboard, quietly scanning a small silver wrist-slate.]
[portrait: CALLA, neutral] Welcome to Meridian Spire, \PN. Warden Loom. Miss Hale.
[name: Calla] Chairman Voss personally requested your names remain above the floor-security line tonight.
[portrait: JUNO, neutral] Hey—wait, aren't you the woman who ran the Porygon scanner back at Ferrow's Landing?
[portrait: CALLA, sad] ...Good memory, Miss Hale. Most people never look past the arch.
[name: Calla] Enjoy the music while it lasts. The Chairman's speeches are always timed to the second.
[By the balcony curtains, old-money Councillor Renata Sallow swirls a glass beside two Meridian board members.]
[portrait: SALLOW, smug] Ten years of Aurelian's glorious grid—and not a single freight-lift vote brought before the Council since autumn.
[name: Zenith Investor] Come now, Renata, our dividends are up forty percent since Isenmar signed the heating lease!
[portrait: SALLOW, deadpan] Lovely dividends, yes. Ask me how our dividends look when the northern ice starts sweating.
[Near the stage wings, Rook paces fast in his gleaming holo-jacket—Rotom hovering dark in his pocket for once—muttering under his breath until Tamsin steps up and hands him a plain cup of water.]
[portrait: ROOK, panic] Okay—big smile, step left on the chime, tell 'em "Stay charged, Lumen," don't look at the Vault vents—
[portrait: TAMSIN, neutral] Drink the water, Calder. You're going to pass out on live broadcast.
[portrait: ROOK, shocked] Whoa—wait, you actually came backstage? Did you check my collar? Is it crooked?!
[portrait: TAMSIN, happy] It's straight. And nobody out there is looking at your collar—they just want to see you breathe once like a real person.
[portrait: ROOK, blush] ...You're weirdly good at cutting straight through static, you know that, Loom?
[portrait: TAMSIN, deadpan] Finish the cup. Voss is stepping up to the brass rail.
```

### EV "Zekrom's Dark Stone & Aurelian Voss's Speech" (Map 185, Grand Atrium)
```
[Crystal chandeliers float three stories high around a towering central glass shaft. Suspended inside the shaft hums a colossal, jagged OBSIDIAN CORE—dark cyan lightning rolling lazily beneath its skin.]
[name: Gala Guest] Don't stare at the black stone too long, dear. Swear on my life, I heard it breathe.
[name: Gala Guest] My cousin works Strade's third shift in Cogsworth—swears they found it dredged out of an old quarry before the Accord even existed.
[portrait: JUNO, sad] ...That stone inside the glass makes my teeth ache. Even Sweetpea won't peek out of my satchel near it.
[At the brass lectern stands Aurelian Voss in tailored charcoal, gold sunburst gleaming on his lapel. The ballroom hushes naturally—he never once raises his voice.]
[portrait: VOSS, neutral] Ten years ago, half of Zenith burned coal by candlelight, and Isenmar's children froze in March.
[name: Voss] Mothers in Rimeholt counted their winters by how many cradles stayed warm till thaw.
[name: Voss] The Accord will tell you light is a sacred gift—something fragile you beg the sky to leave alone.
[portrait: VOSS, happy] Light is not a gift. Light is engineering. Light is work.
[portrait: VOSS, neutral] You do not ask permission from the dark to strike a match.
[Warm, thunderous applause sweeps the ballroom. Even skeptical guests lean forward—because every single word sounds dangerously, painfully reasonable.]
[portrait: TAMSIN, sad] ...Look at them clapping. He makes it sound so clean you almost forget the frost creeping into our woods.
[portrait: JUNO, neutral] Look up on the second terrace, \PN—Professor Larch just stepped outside onto the cold balcony! And Voss is following her!
```

### EV "The Balcony Duel — Voss & Professor Larch (20 Years of Shared Notebooks)" (Map 186, Upper Balcony)
```
[Out on the cool night balcony overlooking Lumen's neon sea, Professor Imelda Larch stands in her salt-worn coat with her arms crossed. Aurelian Voss steps quietly through the glass doors beside her, carrying two mugs—one cut crystal, one chipped enamel linesman's tin.]
[portrait: VOSS, neutral] You actually came, Imelda. After eight years of unread letters, I wasn't sure you would.
[portrait: LARCH, deadpan] Somebody had to check whether you'd finally forgotten what a safety margin looks like, Aurelian.
[portrait: VOSS, happy] [holding out the chipped tin mug] Kelp-free Darjeeling. Still remember you hate sugar.
[portrait: LARCH, neutral] Keep it. You're the one who still drinks out of Cogsworth's old repair-crew tin like you're still twenty-six.
[portrait: VOSS, sad] ...Twenty years ago, on a sleet-slick roof in Cogsworth, you handed me that exact mug while our frost-bitten fingers couldn't hold a wrench.
[name: Voss] We filled six notebooks together by candle-stub, Imelda. Margin notes in two handwritings.
[name: Voss] You looked me straight in the eye and swore we'd end Velmora's winter hunger forever.
[portrait: LARCH, angry] We meant to light cottages, Aurelian! Not tap sleeping Plates past redline to build a glass monument with your crest on the door!
[portrait: VOSS, neutral] Every bridge carries load. Every turbine wears its bearings. You drew a red curve in AF 292 and walked out the door with your conscience spotless—
[name: Voss] While I stayed in the engine room deciding which coastal wards stayed warm when the coal barges stopped!
[portrait: LARCH, sad] Don't you dare rewrite AF 292 into martyrdom. You buried my Bleed report because slowing the grid would have cost you the Zenith Council chair!
[name: Larch] You put a meter on a dying miracle, Aurelian. The Plates aren't coal seams—they're pieces of something alive, and they're cracking under your boots!
[portrait: VOSS, neutral] Then give me a better answer than praying in the dark, Imelda.
[name: Voss] Because until someone hands Velmora a lamp that doesn't burn out, I will keep the switches thrown.
[portrait: LARCH, sad] ...You used to sketch little coastal lighthouses in the corners of my math tables. Do you even remember what you were trying to save?
[portrait: VOSS, sad] Every single night. That's why I haven't stopped.
[Ten full seconds of terrible, aching silence stretch between them—heavy with twenty years of shared notebooks, quiet affection, and an uncrossable chasm. Voss sets the chipped mug gently on the stone railing and walks back inside without another word.]
[Larch exhales shakily, wiping mist off her spectacles as she turns to you, Juno, and Rook—who just stepped out onto the balcony behind you, his stage grin completely gone.]
[portrait: LARCH, neutral] Rook. Tell \PN the truth before the music starts up again.
[name: Larch] The Zap Plate isn't resting inside your Circuit Gym, is it? It's straight beneath our shoes. Clamped inside Meridian's vault.
[Rook freezes against the stone rail, staring down at his glowing holo-jacket sleeves.]
[portrait: ROOK, sad] ...Yeah. Five years ago my parents' repair shop down on fourth tier went under when the Lattice rates spiked.
[name: Rook] Voss's accountants paid every copper off in one afternoon. All I had to do was keep smiling for the feed and let Spire "safeguard" the Zap Plate.
[portrait: ROOK, sad] I've been holding matches over an empty cradle for five years. Just a neon billboard with hair gel.
[portrait: JUNO, sad] Rook... that's awful. Why didn't you tell anyone?
[portrait: ROOK, deadpan] Who's gonna listen to a guy whose whole job is yelling "stay charged"?
```

---

## Maps 186 → 187 — THE LOWLIGHT SHATTER (`SHAT-1` · STRICT NO-JOKES ZONE!)

```
[STRICT NO-JOKES ZONE BEGINS — ZERO JOKES, ZERO COMIC BUBBLES, ZERO EMOTES UNTIL INTERLUDE I CLOSES.]
```

### EV "The Breach — Sweetpea's Evolution & PC + Juno Tag Battle" (Spire Service Lift Corridor)
```
SE: power_drop_thud
[Every crystal chandelier in Meridian Spire shudders—and drops flat, cold grey! Emergency amber strobes spin across the smoke-filled corridor.]
[name: Spire Intercom] SECURITY BREACH — LOWER FREIGHT LIFTS! HOLLOW INTRUSION IN SECTOR FOUR!
[portrait: LARCH, panic] Sector Four—that's the sub-vault! If anyone wrenches those copper clamps under full load, the Zap Plate will blow back into the whole city grid!
[portrait: JUNO, panic] The lights just died! \PN—come on! We have to stop them before the Plate cracks!
[portrait: TAMSIN, neutral] I'll guide the ballroom guests down the east fire-stairs—Rook, take \PN and Juno straight down the service lift!
[The iron lift slams down to Sub-Level Four. Emergency bulbs flicker dimly over steel pipes. Outside the vault blast-doors stand two Bereaved Hollow defenders beside a snarling Dusknoir and Breloom!]
[name: Hollow Defender] Nobody passes until the Mourner frees the Zap Plate! Dusknoir—Shadow Sneak the girl!
[Out of the pitching dark, a jagged black Shadow Sneak darts straight toward Juno's chest! Juno freezes in the strobing gloom—]
[From Juno's arms, timid little BOUNSWEET "SWEETPEA" leaps straight forward into the dark path of the blow!]
SE: cry_bounsweet_brave
[portrait: JUNO, panic] SWEETPEA—NO!!
[Instead of tumbling back, Bounsweet plants its tiny feet in front of Juno's knees—and ERUPTS in dazzling emerald-and-white evolution light!]
SE: evolution_fanfare_midscene
[The dim corridor floods warm spring-green as Sweetpea grows tall, nimble, and fierce—EVOLVING INTO STEENEE—spinning cleanly on its heel to bat Dusknoir's shadow straight into the steel wall!]
[portrait: JUNO, shocked] Sweetpea...?! You evolved! You jumped right in front of me!
[Steenee spins once, twirls its leafy twin pigtails defiantly, and plants itself squarely beside your foreign Starter!]
[portrait: JUNO, angry] Okay—okay, no shaking now! \PN—with me! Back to back!

TAG BATTLE: PC + JUNO vs. HOLLOW VAULT DEFENDERS | Field: :NEON_GRID | Tag Double | Cap 40
  Juno Partner Team: Whimsicott (38), Roselia (39), Steenee "Sweetpea" (40)
  Opponents: Bereaved Pair — Dusknoir (38), Breloom (38), Ariados (38), Gourgeist (39), Cacturne (39), Shiftry (40)

[After Tag Battle, the Bereaved defenders drop back as the heavy vault blast-doors groan ajar.]
[portrait: JUNO, neutral] Good girl, Sweetpea... thank you. Rook, \PN—inside!
```

### EV "The Spire Vault — Sable's Plate Splitter!" (Map 187, Meridian Plate Vault)
```
[The vault doors groan wide. Inside a towering lattice of humming copper clamps floats the blazing golden ZAP PLATE—veins of stressed hairline cracks already spidering across its face.]
[Before the cradle stands THE MOURNER, ash-bark mask glowing gold, Trevenant carefully bracing its pale roots to ease the Meridian clamps open—NOT break the Plate.]
[portrait: MOURNER, neutral] Stop! Keep back from the conduits! I'm releasing Voss's clamps so Lumen sees what he chained down here!
[portrait: ROOK, angry] That's MY Plate! Get your hands off it—
[portrait: MOURNER, sad] Yours? It's been screaming in iron for ten years, boy!
[From the shadow behind the relay rack steps a second figure in a Hollow ash-bark mask—smooth, unhurried, carrying a sleek obsidian-and-brass MERIDIAN PLATE SPLITTER!]
[portrait: SABLE, smug] Oh, we're way past polite speeches, boss. Let's make sure the whole continent hears it crack!
[SABLE LUNGES PAST THE MOURNER AND SLAMS THE PLATE SPLITTER DIRECTLY ONTO THE ZAP PLATE JUST AS THE MOURNER REACHES OUT TO CATCH IT!]
SE: plate_shatter_scream
[A BLINDING WHITE-VIOLET SHOCKWAVE RIPS THROUGH THE VAULT! The Zap Plate CRACKS straight across its heart—bleeding howling arcs of raw lightning into every city conduit!]
[The Mourner catches the fracturing Plate barehanded to keep it from hitting the steel floor—his left leather glove bursts instantly into black smoke!]
[portrait: MOURNER, shocked] NO—! WHAT DID YOU DO?! YOU SWORE NOBODY WOULD—!
[Sable laughs lightly and vaults cleanly into the upper maintenance shaft before anyone can grab her!]
[portrait: SABLE, smug] Keep the ashes, old man! Zenith's awake now!
[portrait: MOURNER, angry] [clutching his scorched, smoking left palm, staring in horror at the bleeding conduits] That wasn't—we never wanted this—!
[Trevenant wraps him in shadow and vanishes—leaving only scorched ash, the faint scent of crushed lilies, and the howling, fractured Zap Plate!]
[Sparks arc wildly off the cracked Plate at your feet. You can feel it calling sharply to the scar beneath your sternum...]
[portrait: ROOK, panic] \PN, DON'T TOUCH IT! THAT'S RAW PLATE VOLTAGE!
> Step back from the cracked Plate!
  [You leap clear just as a massive copper conduit explodes overhead!]
> Reach out and grab the cracked Zap Plate barehanded!
  Prismfall.game_over(:GO_LIVE_WIRE)
  [Epitaph: "Even you weren't made to hold lightning bare."]
```

### EV "MULTI-BAR BOSS — Overcharged Electivire (`:NEON_GRID` → `:BLEED`!)"
```
[A vault-guardian ELECTIVIRE bursts through the ruptured copper cage—swollen with blinding violet-gold Bleed feedback, roaring in agonizing frenzy!]
SE: cry_electivire_overcharge
[Rook's Rotom camera-drone darts forward trying to shield Rook—a stray jagged arc of violet Bleed SLAMS STRAIGHT INTO ROTOM, frying its chrome casing mid-air!]
SE: rotom_fry_spark
[portrait: ROOK, shocked] ROTOM!! No, no—get back in your ball, buddy!
[The Electivire slams both fists onto the deck—VIOLET BLEED LIGHT SURGES ACROSS THE FLOOR!]

BOSS BATTLE: OVERCHARGED ELECTIVIRE (Multi-Bar Boss — 3 HP Bars!) | Cap 40–44
  Lv 42 · Field starts :NEON_GRID → FLIPS MID-FIGHT ON BAR 2 BREAK TO :BLEED!
  Ability: Motor Drive (Bar 1) → Static Overload (Bar 2) → Crystal Surge (Bar 3)
  Moves: Wild Charge, Thunder Punch, Cross Chop, Discharge / Bleed Arc (Bar 2+)

[After breaking all 3 bars, Electivire collapses panting as its violet static drains away. Above you, every screen, billboard, and streetlight across Lumen City dies at once—leaving only sirens and an eerie, ringing amber glow rising from the Lowlight alleys below.]
[portrait: ROOK, sad] ...The whole Concourse went black. Wait—where's that amber glow coming from?!
[portrait: JUNO, panic] That's Lowlight—right down by the brick steps! Come on!
```

---

## Map 608 — Shattered Lowlight Alley (THE GUT-PUNCH & STARTER BEAT 2 · `:BLEED` · ZERO JOKES!)

### EV "Twelve in Amber Glass — Dex, Yamper & Starter Beat 2" (Autorun entering Map 608)
```
[BGM cuts to dead silence—only the low, hollow wind and soft crystal chiming.]
[Lowlight is unrecognizable. A towering dome of smoking violet-amber Bleed static swallows the brick alley. Inside it stand TWELVE ordinary citizens—frozen solid in clear amber glass mid-motion.]
[A mother reaching toward a clothesline. An old baker mid-laugh. And five paces down the bricks—DEX.]
[Fizzbolt crate tucked under one arm. Mouth open mid-sentence, smiling toward the corner where he promised to finish his story about his little sister tomorrow. Completely, utterly frozen in shining amber glass.]
[CURLED TIGHTLY AGAINST DEX'S FROZEN GLASS SHOES LIES HIS LITTLE YAMPER.]
SE: cry_yamper_whine
[It presses its nose against his crystallized ankle, whining softly, trembling in the soot—refusing to move a single inch.]
[No one else can cross the blinding Veil at the alley mouth. You step straight through the static untouched.]
[At your hip, your foreign Starter's Poké Ball pops open all on its own!]
SE: ball_open_starter
[Without a command, your Starter pads quietly through the swirling Lowlight ash right beside your boots. It drops down onto its front paws beside Dex's crying Yamper and gently touches noses with it—resting its head warm against the trembling pup's shoulder.]
[Yamper lets out one tiny, hitching whimper and leans its cheek against your Starter's nose, still refusing to leave Dex's frozen shoes.]
[You kneel beside them both and lay your bare palm gently against Dex's glass sleeve.]
[Beneath the crystal... a faint, impossible warmth pulses back.]
[At the edge of the alley, Rook stumbles to a halt clutching his scorched, flickering Rotom. He stares past the smoke at Dex—at the frozen soda crate—and at the little Yamper crying beside your Starter.]
[Rotom's cracked red recording light blinks weakly one last time.]
[Rook's voice collapses—bare, hollow, stripped of every camera in the world.]
[portrait: ROOK, crying] ...Turn it off.
[name: Rook] Rotom. Turn it off.
[The red light clicks dark.]
```

### EV "Sovereign Valen Corrigan & The Mandate" (Autorun, Alley Mouth)
```
[The weeping crowd parts in hushed awe. Walking calmly through the ash in plain white Sovereign's robes comes VALEN CORRIGAN—broad-shouldered, close-cropped white hair, a SINGLE GREY GLOVE pulled tight over his left hand.]
[Valen stops at the Veil's edge and extends his gloved left hand toward the static. Where the linen cuff shifts a fraction of an inch—a cold glint of solid crystal gleams beneath.]
[Then Valen's eyes lift—and lock straight onto YOU, kneeling completely untouched in the center of the blinding Bleed dome beside Dex's Yamper and your foreign Starter.]
WAIT 60
[He stares one beat too long. Something ancient and bone-tired passes behind his eyes.]
[portrait: VALEN, neutral] ...Every ten years Velmora endures.
[He turns away from you toward Aurelian Voss, who waits respectfully behind Commander Marchetti's iron Bastiodon line.]
[portrait: VALEN, neutral] Chairman Voss. Meridian Concord is granted the Emergency Security Mandate.
[name: Valen] Keep the lights burning across Zenith and the northern roads. Keep the peace.
[portrait: VOSS, neutral] You have my word, Sovereign. Not another street will fall dark on my watch.
[A Directorate officer steps forward with a brass clipboard as you walk quietly back out of the Veil, your Starter staying tight against your knee.]
[name: Directorate Officer] Challenger—you were inside Spire Vault when the Zap Plate broke.
[name: Directorate Officer] For the official Accord record: who shattered it?

> "The Mourner broke the Plate."
  pf_choose(:ch5_lowlight_testimony, :mourner)
  pf_standing_add(:MERIDIAN, +2)
  pf_standing_add(:HOLLOW, -2)
  [Silently flags :ruin_seed_lumen for future Ruin Route tracking.]
  [Larch lowers her eyes in quiet pain. Marchetti makes a brisk check on her slate.]
> "Someone else in a mask slammed a Meridian-built Splitter onto it—the Mourner tried to stop them."
  pf_choose(:ch5_lowlight_testimony, :splitter)
  pf_standing_add(:HOLLOW, +2)
  pf_standing_add(:MERIDIAN, -2)
  [Larch exhales one quiet breath: "Good. Somebody finally told the truth." Commander Marchetti's eyes narrow sharply—noting the word "Splitter" inside her private pocket book.]
> "I don't know. It happened too fast."
  pf_choose(:ch5_lowlight_testimony, :unknown)
  [The officer closes his slate without comment.]
```

### EV "Gym 4 Closed & 3 A.M. in the Ruined Vault" (Autorun)
```
[Outside Lumen's darkened Circuit Gym, Rook pulls the heavy steel shutters down himself and turns the deadbolt. His shoulders shake once—Tamsin steps quietly up beside him in the dark and rests her steady hand on his sleeve without a word.]
[portrait: ROOK, sad] Sorry, \PN... I can't battle. Not tonight. Not while that kid's still standing in the alley holding a soda crate.
[name: Rook] He asked me last Tuesday for an autograph on a bottle cap, and I told him to catch the stream instead because I was late for a sponsor shoot.
[name: Rook] Now he's glass, and I'm standing here in a glowing jacket that won't even turn off.
[portrait: TAMSIN, sad] Take your time, Rook. Take the jacket off if it hurts to wear. We're not leaving you alone tonight.
[portrait: JUNO, sad] I brought a spare blanket from our pack for his Yamper... if the Directorate guards look away for five minutes, we'll leave it by the curb.
[portrait: ROOK, neutral] ...Yeah. Thanks, guys. Come back when the lights stop shaking, \PN. I'll owe you a real match—no cameras, I promise.
[Gym 4 — Rook Calder — remains locked until Act II, Chapter 6!]
[Cut to 3:00 a.m. in the smoking ruins of Meridian's Plate Vault. Alone by flashlight, Professor Imelda Larch kneels over a shard of cracked lattice glass, her scanner whispering thin static. In the doorway behind her, Calla Wren waits silently with a folded umbrella.]
[portrait: LARCH, sad] ...No. Look at the stress fractures along the edge.
[name: Larch] The Zap Plate was already fracturing months before tonight. Sable's Splitter only finished what the conduits started.
[portrait: LARCH, shocked] Something I built has been drinking from it for ten years...
[portrait: CALLA, neutral] Professor Larch. The elevator clears at 03:15. If you're still in this vault at 03:20, Directorate logs your name.
[portrait: LARCH, deadpan] You work for Aurelian, Miss Wren. Why are you checking the clock for me?
[portrait: CALLA, sad] Because I scanned a fifteen-year-old on Ferrow's pier last week, and the Chairman smiled like an auctioneer.
[name: Calla] Take the service stair. And keep the kid away from Spire.
```

---

## INTERLUDE I — "Lamplight" (Playable as Kestrel · Ferrow's Landing Lighthouse `105/106`)

### EV "The Sea-Chest & The Blazing Light" (Autorun — Control shifts to KESTREL!)
```
[Same night. Sea-rain lashes the windows of Ferrow's Landing Lighthouse. Upstairs, Hesper Vane sleeps in her chair beside a cooling kettle. Down in the lamp-room, Kestrel kneels beside an old iron-bound sea-chest he was forbidden to touch since he was six.]
[portrait: KESTREL, neutral] Ten years locked up in the dark. You didn't even nail the hasp shut, Gran.
[He lifts the creaking lid. Folded neatly beneath brass tide-charts lies a sheer black Ghost Warden's veil smelling faintly of dried lavender and cold rain.]
[portrait: KESTREL, sad] ...Still smells like the hallway outside your study.
[FLASHBACK — SILENT WHITE LIGHT:]
[Six-year-old Kestrel stands on wide marble steps. Blazing prismatic light tears down from a shattered dome! His veiled mother—Morwen Vane—sprints straight into the blinding glare toward a tiny, five-year-old child clutching a Choir ribbon—]
SE: glass_shatter_echo
[Kestrel gasps awake on the timber floor, hand pressed hard over his sternum.]
[portrait: KESTREL, shocked] ...Again. That same kid in the light. Every time I close my eyes.
[name: Kestrel] Why were you running toward THEM, Mum? Why didn't you look back at the stairs?!
[A sudden, chill crystalline screech echoes up the lighthouse stairwell! A Bleed-touched wild HAUNTER phases straight through the stone wall, eyes flashing jagged violet!]
[portrait: KESTREL, angry] Get back! Don't wake Grandmother—!
[Kestrel snaps his antique Poké Ball open—Honedge floats into the lamplight. His gloved fingers start to snatch its hilt in panic—then stop dead half an inch away.]
[portrait: KESTREL, neutral] ...Hey. Sorry. No shouting this time.
[name: Kestrel] Just you and me, all right? Watch my left.
[Honedge's blue sash stays completely still—zero recoil—and settles gently beside his wrist for the very first time.]

MINI-BATTLE (Playable as Kestrel): KESTREL'S HONEDGE (Lv 39) vs. BLEED-TOUCHED HAUNTER (Lv 37) | Field: :BLEED

[After battle, the calmed Haunter dissolves into harmless mist outside the lantern glass. Upstairs, a floorboard creaks.]
[name: Hesper Vane] [faintly from the landing] ...Kestrel? Is the west shutter loose again?
[portrait: KESTREL, neutral] Just the wind, Gran! Go back to sleep!
[Kestrel folds Morwen's sheer black veil carefully inside his travel pack, lays a quiet tin of smoked fish beside Hesper's kettle, and pulls his mother's too-big black coat over his shoulders.]
[portrait: KESTREL, sad] Look south through the glass, Honedge. Lumen's lights just went dead across the whole horizon.
[name: Kestrel] Nobody else is going to tell me what happened in Crownhaven.
[name: Kestrel] If you're still alive under that ash-bark mask, Mum... I'll find you myself.
```

### END OF ACT I
```
[Fade to black. Soft piano chords.]
pfm_card: END OF ACT I — "THE LAST FERRY"
[Act II opens in Chapter 6 — "Static in the Dark" — with Player Level Cap 44 unlocked!]
```

---

### Chapter 5 Sidequest Hooks (`story/16_SIDEQUESTS_AND_BONDS.md`)
- **`EL_LAMP_LENS`:** Deliver a hand-ground Briarwick glass lens to a struggling Lock Road beacon-keeper.
- **`IS_EBB_HOLLOW`:** Explore optional `:BLEED` zone Ebb Hollow (`588`) and return a lost keepsake from House No. 9 to the fisher outside the Veil.
- **`ZE_OCTAVE_OFF_BEAT`:** Meet **Cadence** (the Zenith Eevee Octave singer with `Jolteon`) busking beneath Lumen's neon skybridge.
- **`ZE_FIZZBOLT`:** Help Lowlight's soda-bottler retrieve three runaway Voltorb powering the carbonation press before Gala night.
- **`ZE_CUSTOMER_SUPPORT`:** Out-argue an absurdly polite Meridian automated Porygon complaint kiosk on the Concourse.
- **`ZE_ROTOM_RECALL`:** Track down four mischievous prankster Rotom hiding inside Concourse vending machines before they crash the Gala lights.
- **`CB_ROOK_TAMSIN_1` (*Tape & Lens*):** Optional pre-Gala Lumen plaza scene where Tamsin stitches Rook's torn holo-jacket hem while roasting his camera persona — locks in the **Rook ↔ Tamsin** romance spark (`+2 Rook, +2 Tamsin`).
- **`PD_DEX_YAMPER_SPARK`:** Play fetch along Lowlight's brick steps with Dex and his energetic `Yamper` (*Pokédex: chases moving things for treats, tail sparks with static*) before the Gala — rewards `MAGNET` + `FIZZBOLT SODA x3`, making the Shatter thirty minutes later hit ten times harder!
