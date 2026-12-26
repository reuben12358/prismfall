# Reboot Script — Chapter 1: "Low Tide, Open Road" (Ferrow's Landing → Ferrymen's Mile → Saltmere)

> **Canonical Lock:** Story Reboot Rev 2.1 (`gemini_recommends/2026-12-15_story-reboot-act1-to-3/PROPOSAL.md`, `design/REBOOT_ACT1_BUILD.md`).
> **Chapter State:** `V101 STORY_ACT = 1`, `V102 STORY_CHAPTER = 1`, `V150 RB_CH1_STEP`, `Cap = 25` (Dorian · Gym 1 · Normal).
> **World Soul Law:** 100% Pokémon-native stakes, Moves, Fields, Plates, and biology. Zero `NULL` scanner, zero Chosen-One bloodline, zero narrated-action message boxes (`WARNING:` boxes only).

## Answers to Claude's Build-Sheet Questions (`design/REBOOT_ACT1_BUILD.md`)
1. **The opening:** Keep the *Dovetail* arrival (`110 → 109 → 100`), minus Voss, the badge case, and the `NULL` scanner. You arrive on the spring packet ferry as an ordinary rookie entering Velmora's 18-Gym circuit toward the decennial **Festival of Champions**; Captain Edda Morrow sees you off at the rail, and Reid & Mina meet you on Ferrow's pier right after you pick your starter at Larch's field station (`103`).
2. **Mina's art:** Gemini will draw Mina (`MINA.png` 1-portrait Desolation standard + Gen-5 overworld) in the Reboot Cast Art pass. Until then, use a stock child overworld (`NPC 07` / Lass-child) and plain `[name: Mina]` dialogue boxes (no portrait tag yet).
3. **Commander Hollis:** Reuse the existing retired Chancellor Hollis Desolation portrait set (`HOLLIS_*.png`) and overworld (`HOLLIS.png` / `pose_HOLLIS.png`) — his stern, silver-haired burgundy-and-gold coat fits Commander Hollis cleanly. Gemini will build the matching `COMMANDER_HOLLIS` battle strip.
4. **Dr. Solis's gender:** **Female** (`Gender = Female` in `pbs/trainer_types.txt`). Softly spoken, clinical Plate researcher — balances the 4-Lieutenant core 2–2 (`Ilana/Solis` + `Vex/Hollis`).
5. **Field medic & Roman's Ch4 cameo (Lumen):** Both on **`Map 180` (Lumen City - The Concourse)** — **League Field Medic at `(48, 26)`** facing down (open Fountain Plaza terrace, immediately visible during the blackout) and **Roman's morning cameo at `(28, 46)`** facing left/down (open sidewalk 3 tiles east of the Pokémon Center door `(25, 45)`).
6. **Sea-cave exits (Map 149):** Fixed in `mapgen/layouts/reboot_new_maps.py`, `mapgen/specs/149_saltmere_tidal_cave_1f.yaml`, and rebuilt `Map149.rxdata` — both exits now land at `146 (53, 61)` and `(54, 61)` facing `down`, one tile south of the cave mouth events.

## Conventions
- `[portrait: NAME, expr]` = Desolation face window on first appearance & expression shifts; `[name: Name]` after.
- `[emote: kind]` = sparse overworld balloon (`<= 3` per conversation; zero in serious/grief beats).
- `> option` = player choice; `BATTLE:` = exact `pbs/trainers.txt` trainer ID, field, cap, and Standard team.
- Every spoken dialogue line is `<= 95` rendered characters, two lines (it was 105 until 2026-12-27; `tools/audit/line_length.py`). Stage directions `( ... )` / `MOVE:` / `SE:` are choreography, never spoken boxes.

---

## Map 110 — The *Dovetail* - Cabin (Morning · BGM: Sea Wind & Low Strings)

### EV "Opening — Cabin Wake-Up" (Autorun · Scene 1.1a · Replaces old Dovetail prologue)
```
(Black screen.)
SE: ship_horn_long
(Fade in: the narrow packet-ferry cabin. Morning sunlight swings across the porthole.)
(On the wooden bunk sits your travel pack and a folded blue Festival Circuit registration slip.)
[name: Captain Edda] (from the deck above) Five minutes to Ferrow's Landing!
[name: Captain Edda] All circuit rookies, get your boots on and haul up to the rail!
(Control returns to player. Examining the slip on the bunk reads:)
SIGN: VELMORA FESTIVAL CIRCUIT — DECENNIAL REGISTRATION. Eighteen Badges. Crownhaven, Autumn Equinox.
(Climbing the stairs at [7, 11] moves to Map 109.)
```

---

## Map 109 — The *Dovetail* - Deck (Morning · BGM: Sea Wind & Low Strings)

### EV "Opening — Captain Edda at the Rail" (Autorun on arrival · Scene 1.1b · Replaces Voss & badge case)
```
(Salt wind sweeps the open deck. Ahead through lifting sea-mist, Ferrow's stilt-houses and headland cliffs rise above the bay.)
(Below the port rail, two wild Lapras glide through the swell, humming a low note that parts the fog.)
SE: Cries/LAPRAS
MOVE: Captain Edda Morrow strolls down from the wheelhouse, hands tucked into her oilskin coat.
[portrait: EDDA, happy] There's the mainland, kid. Smell that? Kelp, tar, and bad decisions.
[name: Edda] First time crossing into Velmora?
> Starting the Gym circuit.
  [portrait: EDDA, happy] Figured. Every ten years the Festival brings fresh boots off my gangplank.
  [name: Edda] Eighteen Gyms across seven kingdoms. Most folks stop counting around six.
> Just seeing the region.
  [portrait: EDDA, deadpan] Nobody rides a salt-soaked packet ferry in spring just for the fog.
  [name: Edda] You've got that circuit itch in your shoulders. I know the look.
[portrait: EDDA, neutral] Take one piece of free advice before the bell rings.
[name: Edda] Stop by Imelda Larch's field station up on the headland first—get your starter registered.
[name: Edda] Town's half-asleep till noon, and the Ferrymen's Mile's no place to walk empty-handed.
SE: ship_bell
[name: Deckhand] Lines out! Ferrow's Landing, starboard side!
[portrait: EDDA, happy] Mind the gap, \PN. And don't let the harbor kids talk you out of your lunch.
(Set V150 RB_CH1_STEP = 1. Gangway at [9, 15] opens to Map 100 Ferrow's Landing.)
```

---

## Map 100 — Ferrow's Landing (Morning · BGM: Harbor Strings)

### EV "Pier Arrival" (Autorun when V150 == 1 · Scene 1.1c · Replaces Dock Scanner / NULL / Voss)
```
(Player steps off the gangplank onto Ferrow's timber quay. Wingull wheel overhead.)
SE: Cries/WINGULL
(No scanner arch, no Meridian inspection. Just salt air, drying nets, and a bright Festival banner snapping in the breeze.)
[name: Harbor Guide] Welcome to Ferrow's Landing!
[name: Harbor Guide] Heading up to Professor Larch's field station? Follow the east lane up the headland!
(Set V150 RB_CH1_STEP = 2. North Exit gates [31..35, 1] and Accord Proving Ring guard remain active until starter is chosen.)
```

### EV "Pre-Starter Gate Guard" (Touch at North Exit while V150 < 3)
```
[name: Lookout] Hold up, rookie—you've got empty belt clips!
[name: Lookout] Wild Pokémon on the Ferrymen's Mile don't wait for introductions.
[name: Lookout] Head up the east hill to Larch Research Station and pick your partner first.
MOVE: Player steps one tile south.
```

---

## Map 103 — Larch Research Station (Interior · BGM: Field Station)

### EV "Field Station — Starter Pick" (Action · Scene 1.2 · Replaces old Larch & Juno J0 lab scene)
```
(Sunlit headland field station. Sample jars of sea-moss and coastal soil line the shelves; three Poké Balls rest on the worktable.)
[portrait: LARCH, happy] Ah—there's our ferry arrival! Come in, come in. Mind the wet boots on the kelp samples.
[name: Prof. Larch] Imelda Larch. I run the coastal field station here and handle rookie circuit kits.
[portrait: LARCH, neutral] Velmora's seven kingdoms haven't hosted a Festival of Champions in ten years.
[name: Prof. Larch] Eighteen Wardens, eighteen very different ways of raising Pokémon.
[name: Prof. Larch] And right now, the whole coast is waking up early—spring blooms three weeks off schedule.
[portrait: LARCH, happy] Which is a headache for my notebooks, and a wonderful year to walk the road!
[name: Prof. Larch] Step up to the table, \PN. Your first partner's waiting.
(Built starter picker triggers. Player selects starter.)
SE: item_get
[portrait: LARCH, happy] Good eye. Look how steady they are already—that one's going to keep up with you.
[name: Prof. Larch] Take these before you bolt out the door: five Poké Balls and a fresh Pokédex.
SE: item_get
[portrait: LARCH, neutral] Saltmere's Playhouse is your first stop north up the Ferrymen's Mile—Gym One, Dorian Pell.
[name: Prof. Larch] Careful down on the pier before you leave; Reid's been pacing the planks since dawn.
[portrait: LARCH, happy] Try not to let him talk your ear off. Good luck out there, \PN!
(Set V150 RB_CH1_STEP = 3. Town north exits unlock.)
```

---

## Map 100 — Ferrow's Landing (Pier & Edge)

### EV "Reid and Mina on the Pier" (Touch on quay/pier when V150 == 3 · Scene 1.3 · Replaces K1)
```
(Down near the timber pier, a tall local kid in a rolled-sleeve jacket is tossing kelp pebbles for a bright-eyed Lillipup.)
(A younger girl sits swinging her heels off a mooring bollard, watching the road.)
[name: Mina] Reid! Look! Fresh belt clip—that's the ferry kid!
MOVE: Reid spins around with an easy grin and jogs over, Lillipup trotting at his heels.
[emote: exclaim, Reid]
[portrait: REID, happy] Hey! You made it off Edda's boat in one piece. I'm Reid—grown up two streets over.
[name: Mina] And I'm Mina. Tell them you're already going to win the Festival, Reid.
[portrait: REID, blush] Mina, come on—let them breathe first!
[name: Mina] You practiced your speech in the mirror for twenty minutes.
[portrait: REID, happy] That was—look, ignore my sister. I just registered this morning too.
[name: Reid] Got my partner Lillipup ready to roll, and I've been itching for a real first match.
[portrait: REID, neutral] What do you say, \PN? One-on-one, right here on the boards before we hit the road?
[name: Mina] Go easy on them, Reid! Their shoes aren't even scuffed yet!
[portrait: REID, happy] Hey, nobody gets better if you pull your punches. Ready? Let's see what you've got!

BATTLE:
  Trainer: RIVAL_REID, Reid, 1 (Standard: Lillipup Lv 5 · Singles · Cap 25 · Loss allowed)
  Field: DEFAULT

(If player wins:)
  [portrait: REID, shocked] Whoa—okay! Did NOT see that coming!
  [portrait: REID, happy] Ha! Nice work, \PN! Lillipup, shake it off—you did great, buddy.
  [name: Mina] Wait, you lost?! You literally just told Mum you were undefeated!
  [portrait: REID, blush] I WAS undefeated! That was ten minutes ago!
  [portrait: REID, happy] Seriously though—that felt awesome. If you're that sharp on day one, this circuit's gonna be fun.
(If player loses:)
  [portrait: REID, happy] Yes! Nice finish, Lillipup!
  [name: Mina] See?! Told you! Ferrow's finest, right here!
  [portrait: REID, neutral] Hey, don't sweat it—you had me sweating half the fight.
  [name: Reid] Here, let me patch your partner up quick so you're fresh for the Ferrymen's Mile.
  (Heal player's party.)
(Both branches:)
[portrait: REID, happy] I'm heading north through the Ferrymen's Mile toward Saltmere—gonna catch a couple more partners on the way.
[name: Mina] Bring me back a Playhouse ticket stub! And don't forget to eat real food!
[portrait: REID, happy] Yeah, yeah, boss. See you in Saltmere, \PN—don't fall behind!
MOVE: Reid waves once and jogs north toward the Ferrymen's Mile exit. Mina watches him go, beaming.
(Set V150 RB_CH1_STEP = 4.)
```

### EV "Closed Case on Tessa's Porch — Sidequest #7" (Action · Hidden discovery on Ferrow's west edge · Scene 1.4 · Replaces Hesper lighthouse beat)
```
(A quiet wooden porch overlooking the kelp flats. A broad-shouldered young man in his twenties sits mending a heavy trawl net.)
(Beside his boot rests a weathered League six-Ball travel case—latched shut, a thin coat of salt dust along the brass hinge.)
[name: Net-Mender] ...Afternoon.
[name: Net-Mender] Careful of the hooks by the rail. Tide brings in half the bay's driftwood.
(If player inspects the closed 6-Ball case:)
[name: Net-Mender] Don't mind the box. Old habit—easier to keep it by the door than throw it out.
[name: Net-Mender] You starting the circuit?
> Yes.
  [name: Net-Mender] ...Keep your own pace. Crownhaven's loud enough without letting it tell you what you're worth.
  [name: Net-Mender] My little sister's already up the road somewhere. Red scarf, sharp mouth.
  [name: Net-Mender] If she acts like she doesn't care whether she wins, don't buy it.
> Just passing through.
  [name: Net-Mender] Smartest thing anyone's said on this porch all week.
(Set pfm_flag(:sq07_tessa_porch_found). Unlocks extra Act II Tessa scene + Expert Belt later; zero exposition here.)
```

### EV "Missing Ferryman's Storm-Logs — Sidequest #3 Intro & Turn-In" (Action · Map 100 [44, 45] East Quay Piling)
```
(Verified reachable via reach.py: Map 100 [44, 45], 4 open neighbors, unoccupied. Four Storm-Log pickup events:)
(  Log 1: Map 520 [11, 96] — The Ferrymen's Mile, coastal rocks beside Ferryman's Rest [9, 95])
(  Log 2: Map 527 [77, 46] — Lacecliff Walk, wedged beside the coastal Tide-rock [78, 46])
(  Log 3: Map 528 [43, 63] — Marram Down, coastal dune edge just west of the Sand-sculptor [44, 63])
(  Log 4: Map 146 [74, 60] — Saltmere Harbour & Breakwater, snagged on east pilings beside Tide Bench E [72, 60])
(An old harbor master squints at a torn waterproof oilskin folder pinned to a piling.)
(Before starting:)
[name: Harbor Master] Four storm-logs washed out of Old Bram's skiff last autumn—all up the west coast.
[name: Harbor Master] Bring me all four and I'll mark the hidden cove where his Lapras still shelter.
[name: Harbor Master] First one's snagged down by Ferryman's Rest on the Ferrymen's Mile if you've got sharp eyes.
(Set pfm_flag(:sq03_storm_logs_started).)
(While 1..3 logs collected:)
[name: Harbor Master] Still missing pages—check Lacecliff's tide-rock after dark, Marram's dunes, and Saltmere's pier.
(Once all 4 logs collected:)
[name: Harbor Master] All four oilskins, dry enough to read! Old Bram's Lapras still sing off that south cove.
[name: Harbor Master] Take this Mystic Water—and keep an ear out whenever the sea-fog rolls past the headland.
(Give MYSTICWATER; set pfm_flag(:sq03_storm_logs_done).)
```

### EV "RB Storm-Log 1..4" (Action · Verified Pickups on 520 [11, 96], 527 [77, 46], 528 [43, 63], 146 [74, 60])
```
(Each oilskin folio uses a visible sparkling/parcel tile graphic, active once :sq03_storm_logs_started is set; erases via Self Switch A on pickup and increments :sq03_logs_found.)
(Log 1 — Map 520 [11, 96]:)
[name: Storm-Log #1] "Oct 4 — Swell rose past the Rest stones. Two Lapras guided the skiff clear of the reef."
(Log 2 — Map 527 [77, 46]:)
[name: Storm-Log #2] "Oct 11 — Chalk arches hummed before the tide turned. Not wind—something deeper."
(Log 3 — Map 528 [43, 63]:)
[name: Storm-Log #3] "Oct 19 — Wild Wingull refuse the eastern shoal. Saltmere's old stone is quiet as glass."
(Log 4 — Map 146 [74, 60]:)
[name: Storm-Log #4] "Oct 26 — Leaving the last chart by Saltmere's east wall. The cove stays safe without lamps."
```

---

## Map 520 — The Ferrymen's Mile (Day · BGM: Ferrymen's Mile)

### EV "Stray Wooloo — Sidequest #5" (Action · Map 520 [46, 20] Shepherd + 3 Wooloo at [40, 14], [48, 26], [30, 78])
```
(Verified reachable via reach.py — reuses/replaces the 4 built Map 520 events, 4 open neighbors each:)
(  Shepherd: Map 520 [46, 20] · Wooloo 1: [40, 14] · Wooloo 2: [48, 26] · Wooloo 3: [30, 78])
(Before all 3 Wooloo nudged home:)
[name: Coastal Shepherd] Three of my Wooloo rolled straight under the stile and won't come back for whistles!
[name: Coastal Shepherd] Check the upper ridge, the mid-pasture, and down by the south bend—nudge 'em back!
(Each Wooloo event at [40, 14], [48, 26], [30, 78]: plays Pokemon.play_cry(:WOOLOO), hops toward the pen, sets Self Switch A, increments :sq05_wooloo_count:)
[name: Wooloo] Baa-baa!
(After herding all 3 Wooloo events back to the pen:)
[name: Coastal Shepherd] Bless your boots! Not a burr on 'em. Take this Silk Scarf and a pocket of Oran Berries!
(Give SILKSCARF + 3 ORANBERRY; set pfm_flag(:sq05_wooloo_done).)
```

---

## Map 521 — Windfall Row (Optional Early Branch · Day · BGM: Orchard Breeze)

### EV "Juno J0 — Early Bloom" (Touch / Action · Scene 1.5a · Replaces Glassed Orchard Bleed tutorial)
```
(Beside a white-blossomed apple row, a girl with woven greenery tucked into her satchel kneels by a fallen branch, sketching in a field journal.)
[portrait: JUNO, neutral] Three weeks early... and the nectar's twice as sweet as last spring.
MOVE: She glances up, spots your starter clip, and smiles warmly.
[portrait: JUNO, happy] Oh! Hullo! Another new circuit face—and you actually took the side road!
[name: Juno] I'm Juno Hale. Botanical courier out of Elowen—mostly hauling seed-slips and arguing with weather charts.
[portrait: JUNO, neutral] The orchards along Windfall Row are blooming way ahead of the frost calendar.
[name: Juno] My Petilil's been bouncing off the baskets all morning.
[portrait: JUNO, happy] Want a quick friendly spar before you head back to the coast? Great way to stretch your legs!
> Sure, let's battle!
  [portrait: JUNO, happy] Lovely! Don't mind the petals—they get everywhere once we start!

  BATTLE:
    Trainer: RIVAL_JUNO, Juno, 5 (Standard: Petilil Lv 8, Bounsweet Lv 9 · Singles · Cap 25 · Optional)
    Field: MEADOW

  [portrait: JUNO, happy] Ooh, crisp footwork! My aunt would've handed you two jars of pear jam for that.
  [name: Juno] Take a couple of Super Potions for the road—Saltmere's sea-wind bites harder than you'd think.
  (Give 2 SUPERPOTION; set pfm_flag(:ch1_juno_j0_done).)
  [portrait: JUNO, neutral] I'm heading up toward Gossamer Wood next to check Tamsin's silk-groves. See you around, \PN!
> Maybe later.
  [portrait: JUNO, happy] No rush! I'll be right here arguing with these apple blossoms whenever you're ready.
```

### EV "Orchard Heracross — Sidequest #8" (Action · By the battered honey tree · Scene 1.5b)
```
(A massive Heracross slams its horn against a weeping apple trunk, shaking loose bruised fruit while two orchard hands keep back.)
[name: Orchard Keeper] That bruiser's been hogging our sap-row since sunrise!
[name: Orchard Keeper] Careful—it's way too keyed up for a Poké Ball, just drive it back up into the canopy!
SE: Cries/HERACROSS

BATTLE:
  Wild Boss: HERACROSS Lv 10 (1 bar · :catch => false · Field: MEADOW)

(Heracross shakes its head, spreads its wings, and rockets high over the northern treeline toward the deep woods.)
[name: Orchard Keeper] Whew! Look at it go—bet it won't settle down till much deeper in the season.
[name: Orchard Keeper] You just saved half our spring press, kid!
[name: Orchard Keeper] From now on, berries and honey at our stall are half off—and I'll teach any partner Headbutt free!
(Set pfm_flag(:sq08_heracross_driven). Heracross returns catchable here at 12 badges in Act IV.)
```

---

## Map 520 / 527 — Ferrymen's Mile Junction (Ferrymen's Mile → Lacecliff Walk · Scene 1.6)

### EV "Tessa and the Bruised Wild" (Touch on road bridge · Replaces act1_overhaul road beats)
```
(A girl in a worn crimson scarf kneels off the cobbles, dabbing a potion spray onto a trembling wild Wingull's wing.)
(Footsteps pound up behind you—Reid jogs into view, grinning wide.)
[portrait: REID, happy] Hey, \PN! Beat you to—oh. Hey, Tessa! Didn't know you were running the circuit this year!
(Tessa doesn't look up until she finishes wrapping the wing clean. The Wingull chirps and hops onto a fencepost.)
SE: Cries/WINGULL
[portrait: TESSA, deadpan] I'm not "running" anything, Reid. I'm walking north.
[name: Tessa] And one of your bright-eyed Ferrow rookies left a bruised Wingull in the ditch ten minutes ago.
[portrait: REID, shocked] Hey, that wasn't me! I heal my wilds if I knock 'em out!
[portrait: TESSA, angry] Didn't say it was you. Said it's what happens when everyone treats the road like a scoreboard.
(She stands, dusts her knees, and sizes you up with one cool glance.)
[portrait: TESSA, neutral] You're the ferry kid. \PN, right?
[name: Tessa] If you're going to fight your way to Saltmere, carry spare potions and watch where you step.
[portrait: REID, neutral] Come on, Tessa, loosen up a little! We're finally on the circuit together—
[portrait: TESSA, deadpan] We're heading to the same town. That's not "together."
[name: Tessa] Saltmere's tide is acting weird past Marram Down anyway. Try not to get washed off the rocks.
MOVE: Tessa shoulders her pack and walks east toward Lacecliff Walk without looking back.
[portrait: REID, sweat] ...Okay, yeah. Still prickly.
[portrait: REID, happy] She's alright once you get past the glare, promise. Come on—race you to Saltmere!
MOVE: Reid jogs ahead down the coast road.
(Set V150 RB_CH1_STEP = 5.)
```

---

## Map 527 — Lacecliff Walk (The Lost Thread Cove · Night · Scene 1.7)

### EV "Low-Tide Smuggler's Stair — Sidequest #6" (Action inside night low-tide cove)
```
(At low tide after dusk, stone steps cut into the cliff lead into a salt-slick hollow.)
(Two curious Nickit scatter out of an old waxed crate, leaving behind dark lenses and a damp sheet of charcoal paper.)
SE: Cries/NICKIT
(Player inspects the waxed crate:)
SE: item_get
(Give BLACKGLASSES.)
(Examining the charcoal rubbing beside the crate:)
SIGN: A faded rubbing of strange, eye-shaped runes arranged in a ring of seventeen points—one space left blank.
SIGN: Scrawled along the margin in fresh ink: "Compare against Duneholt Ossuary wall."
(Set pfm_flag(:sq06_lost_thread_rubbing).)
```

---

## Map 146 — Saltmere Harbour & Breakwater (Afternoon · BGM: Saltmere Harbour)

### EV "Orin Vey on the Breakwater" (Autorun on first entry when V150 == 5 · Scene 1.8 · Replaces Juno sunset scene)
```
(Late-afternoon light gleams across the harbour breakwater. Near the tide-steps, a composed silver-haired man in a dark field coat kneels beside a stranded wild Finneon.)
(He cradles the trembling Pokémon in damp linen, pours a drop of Fresh Water over its gills, and gently lowers it into the clear tide-pool.)
SE: Cries/FINNEON
(The Finneon circles his palm once, flashes pale blue, and darts back toward open water.)
MOVE: Orin rises, wipes salt from his cuffs, and notices you watching from the causeway.
[portrait: ORIN, happy] Good afternoon. You walk quietly—I barely heard your boots on the cobbles.
[name: Orin] Forgive the damp coat. Low swells have been tossing reef Pokémon up onto the stones all week.
[portrait: ORIN, neutral] Orin Vey. Ecological Directorate—and, this year, patron of Crownhaven's Festival.
[name: Orin] You've got a fresh circuit badge clip. Heading for Dorian's Playhouse?
> Yes, challenging Gym 1.
  [portrait: ORIN, happy] Good. Dorian puts on a show, yes, but he teaches rookies to read a room.
  [name: Orin] More trainers ought to learn that before they reach the high roads.
> What's wrong with the tide?
  [portrait: ORIN, neutral] Sharp question. Coastal currents have been pulling harder than our charts predicted.
  [name: Orin] Everything in Velmora leans on an old balance. When it shifts, the small Pokémon feel it first.
[portrait: ORIN, happy] I have a meeting with the harbour clerk before dusk, so I'll leave you to the sea breeze.
[name: Orin] Mind the wet stone, \PN. I hope I see your name on the Crownhaven bracket come autumn.
MOVE: Orin nods politely and walks north along the harbour quay toward Promenade.
(Set V150 RB_CH1_STEP = 6.)
```

### EV "The Dock Standoff & Low Tide" (Autorun near Sea-Cave Mouth [53..54, 60] when V150 == 6 · Scene 1.9)
```
(A knot of Saltmere dockworkers stands shoulder-to-shoulder across the breakwater, blocking two nervous League surveyors from the submerged sea-cave arch.)
[name: Foreman Hask] Tell your fancy foundation to read a harbour chart! That grotto's been our nursery forty years!
[name: Surveyor Orlo] We have a signed Directorate ecological survey permit—we're only logging baseline stone resonance!
[name: Foreman Hask] Last time clerks "logged" our rocks, half the reef went quiet for a season!
(A crisp clap cuts clean through the shouting. Dorian Pell strolls down the stone steps, cloak snapping theatrical gold.)
MOVE: Dorian steps smoothly between Hask and Orlo, raising both gloved hands.
[portrait: DORIAN, happy] Easy, gentlemen! Save the roaring for my matinee—my ticket holders actually pay for drama!
[portrait: DORIAN, neutral] Hask, lower the boat-hook. Orlo, put that clipboard away before the gulls eat it.
[name: Foreman Hask] Dorian, stay out of it—this ain't stage business!
[portrait: DORIAN, serious] Everything on Saltmere's quay is my business, Hask. Half my balcony seats belong to your crew.
[name: Dorian] And half my town lives off that tide. If the water's pulling wrong, shouting on wet rock fixes nothing.
(Dorian spots you standing beside the breakwater rail and grins.)
[portrait: DORIAN, happy] Ah—fresh blood! Just who I needed: an impartial circuit trainer with zero harbour grudges!
[name: Dorian] The tide's dropping out of the sea-cave mouth right now.
[name: Dorian] Go down, see what's stirring up the reef, and bring me back the truth.
[name: Dorian] If you settle my docks, I'll raise the Playhouse curtain for your Gym match myself!
[name: Foreman Hask] Hmph. Kid steps into our cave, kid meets the crew. Fair warning.
(The water drains back off the breakwater steps with a hollow rush, exposing the sandy sea-cave mouth!)
SE: Surf
(Call pf_tide_open! Set V150 RB_CH1_STEP = 7. Breakwater benches [45, 60] & [72, 60] now run pf_tide_wait.)
```

---

## Map 149 — Saltmere Tidal Sea-Cave 1F (Indoor · BGM: Cave - Coastal · Field: CAVE)

### EV "Crew Trainer — Sailor Hask" (Sight · Scene 1.10a)
```
[name: Sailor Hask] Told Dorian fair and square—outsiders don't poke around our nursery unchallenged!

BATTLE:
  Trainer: SAILOR, Hask (Standard: Krabby Lv 19, Buizel Lv 21 · Singles · Cap 25)
  Field: CAVE

[name: Sailor Hask] Alright, alright—you've got steady hands. Just don't let those surveyors strip the stone!
```

### EV "Crew Trainer — Fisherman Tolly" (Sight · Scene 1.10b)
```
[name: Fisherman Tolly] Whole grotto's been humming since the swell dropped. Let's see if you can handle reef water!

BATTLE:
  Trainer: FISHERMAN, Tolly (Standard: Finneon Lv 19, Remoraid Lv 20, Wiglett Lv 21 · Singles · Cap 25)
  Field: CAVE

[name: Fisherman Tolly] Whew! You fight cleaner than the harbour wardens. Go on back to the stone, then.
```

### EV "Surveyor — Surveyor Orlo" (Sight · Scene 1.10c)
```
[name: Surveyor Orlo] Hold it! Directorate survey clearance required past this shelf—step back or prove your rank!

BATTLE:
  Trainer: SCIENTIST, Orlo (Standard: Voltorb Lv 21, Woobat Lv 22 · Singles · Cap 25)
  Field: CAVE

[name: Surveyor Orlo] Noted. Survey suspended. Temporarily.
```

### EV "The Quieted Tide Stone — Third Way Seed & Choice #1" (Action at [18, 5] · Scene 1.11)
```
(At the back of the grotto stands a sea-worn pillar of pale blue stone, ringed by tide-pools teeming with healthy barnacles, kelp, and darting Water-types.)
(Foreman Hask and Surveyor Orlo hurry up behind you, staring at the meter Orlo holds against the pillar.)
[name: Surveyor Orlo] ...Flatline. Zero active output. Wait—the log stamps say this conduit went dormant forty years ago!
[name: Foreman Hask] Course it's quiet! My grandfather watched the glow fade when I was in short trousers.
[name: Surveyor Orlo] Impossible! Our Directorate models say coastal biomes collapse once a Plate relay dies—
[name: Foreman Hask] Open your eyes, clipboard! Look at the pools!
[name: Foreman Hask] Kelp's thick, Krabby are fat, reef's thriving without a lick of ancient magic!
(Orlo taps the side of the stone; a faint, faded acoustic dial still sits etched into its base.)
[name: Surveyor Orlo] Still... the dormant frequency etching is intact.
[name: Surveyor Orlo] It maps straight up the coast to Ebbmouth's Splash Plate.
[name: Surveyor Orlo] Hand this slate to the Harbour Office and I'll sign over their dockmaster key.
[name: Foreman Hask] Don't do it, kid. Hand that reading to Crownhaven's clerks and they'll dredge our cove by summer.
[name: Foreman Hask] Bury that survey reading and cut a quiet deal with us instead.
[name: Foreman Hask] You'll have every dockhand in Saltmere packing the Playhouse to cheer your Gym match!
(Dorian's voice echoes softly from the cave mouth—the choice is yours.)
> Turn the crew in and hand the survey data to the Harbour Office.
  pf_choose(:ch1_tide_stone, :turned_in)
  (Give SALTMERE_HARBOUR_KEY — opens Grey Saltings' padlocked wreckers' cache on Map 541 in Ch 2!)
  (Apply V313 crowd modifier: -3 for Gym 1.)
  [name: Surveyor Orlo] Sensible choice. The Directorate appreciates lawful reporting. Here—the Harbour Office spare key.
  [name: Foreman Hask] ...Should've known better than to trust a shiny badge clip.
  [name: Foreman Hask] Don't expect the docks to clap when you step on Dorian's stage, kid.
  (Note: Orin's foundation quietly receives Ebbmouth's Splash Plate frequency early, raising Act III coastal pressure.)
> Cut a quiet deal with the dockworkers and leave the stone undisturbed.
  pf_choose(:ch1_tide_stone, :deal)
  (Apply V313 crowd modifier: +3 for Gym 1.)
  [name: Surveyor Orlo] You're obstructing a Directorate ecological log! ...Fine. I'll file the site as empty rock.
  [name: Foreman Hask] Ha! Now THAT'S a trainer with eyes in their head!
  [name: Foreman Hask] Keep that quiet stone between us, kid—and save us front-row seats at the Playhouse!
(Set V150 RB_CH1_STEP = 8. Playhouse Gym 1 opens; optional Deep Pool stairs at [6, 13] open for #11.)
```

---

## Map 155 — Saltmere Sea-Cave - Deep Pool (Optional Boss · Scene 1.12)

### EV "The Old Claw — Sidequest #11" (Action at [14, 14] · Built: `118_Boss_SaltmereKingler.rb`)
```
(Already built in `story_reboot_links.py` & `Prismfall Bosses/118_Boss_SaltmereKingler.rb`:)
(2-bar wild boss Kingler at Cap 25 via `Prismfall::Bosses.wild_battle(:SALTMERE_KINGLER)`, catchable after break; awards Scope Lens [4, 21] & Rare Candy [23, 21] on the reef walkways.)
```

---

## Map 140 → 147 → 146 — Saltmere Streets & Harbour (Sidequest #10 · Scene 1.13)

### EV "Saltmere Street-Level Pickpocket — Sidequest #10" (Action/Touch chain · 140 [44, 49] → 147 [44, 17] → 146 [28, 62])
```
(Verified reachable via reach.py — all 4 open neighbors, unoccupied:)
(  RB Saltmere Baker: Map 140 [44, 49] · RB Nickit Stop 1 (Old Town): Map 147 [44, 17] · RB Nickit Final (Breakwater): Map 146 [28, 62])
(140 Market [44, 49]: A baker yells as a grinning Nickit drops off a wooden awning with a warm meat pie and bolts south into Old Town!)
[name: Saltmere Baker] Hey! Stop that fox! That's the third pie off my sill today!
(147 Old Town [44, 17]: Cornering Nickit in the alley makes it hop a rain-barrel and dash onto 146 Breakwater.)
(146 Breakwater [28, 58]: Nickit drops the pie wrapper by a coiled rope and turns to face you, tail bristling!)
SE: Cries/NICKIT
(Wild encounter: catchable NICKIT Lv 18. After catching or defeating it, return to the Saltmere Baker at 140 [44, 49]:)
[name: Saltmere Baker] Caught the little rascal red-pawed? Bless you—take this Amulet Coin! Half the market owes you lunch!
(Give AMULETCOIN; set pfm_flag(:sq10_nickit_chase_done).)
```

---

## Map 153 — Pell Playhouse - Dressing Rooms (Scene 1.14 · Replaces Understudy Eevee S110)

### EV "The Travelling Octave #1 — Leafeon Specialist" (Action backstage)
```
(Backstage among velvet curtains sits a serene Mimikyu listening to a young botanist tune a wooden pitch-pipe beside a Leaf Stone.)
[name: Octave Specialist — Wren] Shh—hear how calm she is? People think Mimikyu only rattle when nobody's looking.
[name: Wren] I'm Wren—first voice of the Travelling Octave. Eight specialists, eight kingdoms, one harmony.
[name: Wren] You've got a good ear for a rookie. I'll bank a Leaf Stone on your Octave tally right now.
[name: Wren] Meet my seven peers across Velmora—in Antumbra, our sixth voice will entrust you with an Eevee!
(Bank LEAFSTONE on Octave ledger; set pfm_flag(:octave_1_done). Mimikyu stays NPC's — never gifted.)
```

---

## Map 154 — Pell Playhouse - The Grand Stage (Gym 1 · Built · Scene 1.15)

### EV "Gym 1 — Dorian Pell" (Built · Cap 25 · Field: GRAND_STAGE)
```
(Uses Dorian's built Gym 1 event and live team: Smeargle 22, Chatot 23, H-Zorua 23, Ditto 23, Kecleon 24, Ace: Meloetta 25.)
(Crowd meter V313 starts with ±3 modifier from :ch1_tide_stone!)
(On victory: awards Badge 1, raises Cap to 30, sets V150 RB_CH1_STEP = 9.)
```

---

## Map 140 — Saltmere North Gate (Scene 1.16 · Replaces Pageant Gate S108 & Mourner)

### EV "Saltmere North Gate" (Action / Touch · Opens on Badge 1)
```
(Before Badge 1:)
[name: Gate Warden] Road north onto the Weavers' Road stays closed till you've earned Saltmere's Badge.
[name: Gate Warden] Dorian's curtain goes up once the harbour settles—check the breakwater first.
(With Badge 1:)
[name: Gate Warden] First badge shining bright! Gate's all yours—watch your footing across the Grey Saltings!
(Gate opens onto Map 541 The Grey Saltings.)
```

---

## Map 541 — The Grey Saltings (Just North of Saltmere Gate · Scene 1.17)

### EV "Tessa's Optional Road Check" (Touch / Action · Optional · `RIVAL_TESSA` 1)
```
(Just past the salt-marsh stile, Tessa leans against a weathered milepost, tossing a Poké Ball cleanly from hand to hand.)
[portrait: TESSA, neutral] Badge One already. Faster than I figured.
(If :ch1_tide_stone == :deal:)
  [portrait: TESSA, happy] Heard you told the Directorate surveyor to pack his clipboard.
  [name: Tessa] Good call. Half the dockhands bought me cider just talking about it.
(If :ch1_tide_stone == :turned_in:)
  [portrait: TESSA, deadpan] Heard you handed the cave survey straight to the Harbour Office.
  [name: Tessa] Neat and lawful. Hope that shiny key's worth the glare you got from the docks.
[portrait: TESSA, neutral] Weavers' Road hits harder than the Strand—Bug-types in the reeds and worse past the ford.
[name: Tessa] Want a real road check before you march into Briarwick, or are you saving your potions?
> Test me. Let's battle!
  [portrait: TESSA, happy] Alright. Don't blink.

  BATTLE:
    Trainer: RIVAL_TESSA, Tessa, 1 (Standard: Flaaffy Lv 26, Swadloon Lv 27, Herdier Lv 28 · Singles · Cap 30 · Optional)
    Field: BEACH

  [portrait: TESSA, neutral] ...Fine. You can stay on the road.
  [name: Tessa] You don't panic when your lead takes a hit. Keep that habit—you're gonna need it.
  (Set pfm_flag(:ch1_tessa_check_done).)
> Not right now.
  [portrait: TESSA, deadpan] Suit yourself. I'm heading for Gossamer Wood—something's spooked the moth nests up there.
MOVE: Tessa adjusts her crimson scarf and heads north along the salt-pan causeway.
(Set V102 STORY_CHAPTER = 2. Chapter 1 complete!)
```
