# Script: Chapter 7 — "Dose Makes the Cure" (The Leach Road, Mirefen & Quiet Ward, Gym 6 Corvin Mott, J2)

> **SUPERSEDED (2026-12-26).** This is the story before the December reboot: do not build, cite or review from it. The built story is `story/50` to `70_REBOOT_SCRIPT_*.md`; the story that ships is v8 (`CANON.md` section 3). See `CANON.md` at the repository root.

> **In the game:** this is **Chapter 7** (`mapgen/layouts/story_ch7.py`, counter `CH7_STEP`); Corvin is **Gym 6** (Cap 48). The file keeps its old name so the tools that read it still find it.
> **Levels and caps** in this script are from when it was written (the 12-07 reboot); the game's are in `design/LEVEL_CURVE.md` and `pbs/trainers.txt`.

> **Final playable script** for Chapter 8 (**Act II — Imprints**, 2026-12-07 Story Reboot).
> **Scope:** **The Leach Road** (`632` Kneeling Stones, `621` Leach Canyons, `630` Charwell, `634` Wormwood Lea, `633` The Gutterfall), **Mirefen** (`220–223` Infirmary, Quiet Ward, Sweet Market), **Weeping Fen** (`648`, `:BLEED` upward rain, Brother Wick), and **Mirefen Infirmary Arena** (`230–233`, **Gym 6 — Dr. Corvin Mott**, `:CORROSIVE_MIRE` Double Battle).
> **Player Level Cap:** **`52`** (unlocks **`56`** upon earning Badge 7, the **Vial Seal**).
> **Past-Cap Law (Act II+):** Optional Leach Ambush (`Lv 53–54`), Brother Wick (`Lv 53–54`, talkable down), and **Tearful Rival Clash `J2` Juno Hale (`Lv 51–53` vs. Cap `52`!)**.
> **Traveling Crew:** **PC + Juno + Rook**, joyfully reuniting with **Wenlow** (from Ch4 Ebbmouth!) — who **joins your traveling crew** at chapter close to deliver medicine crates to Cindervault and Ironreach!
> **Sources:** `00_OVERVIEW.md`, `03_CAST.md`, `05_ACT_II.md`, `09_MYSTERIES_FORESHADOWING.md`, `10_CHOICES_ENDINGS.md` (`:mirefen_ledger`, `GO_SWEET_TOOTH`), `15_COMEDY.md` (Ch8 `"Invoice"` & Strict No-Jokes Zone for Quiet Ward / Ward Night), `16_SIDEQUESTS_AND_BONDS.md` (`NA_OCTAVE_LAMPS_OUT`, `NA_CLEAN_WATER`, `NA_NOODLE_SCORE`, `OS_SINKFIELD`, `CB_CORVIN_WENLOW_1`, `PD_SABLEYE_WARD`, `SQ_ZARA_MIREFEN`).

## Conventions
- **Portrait Cast (Multi-Expression `CAST`):** Juno, Rook, Corvin, Wenlow, Wick, Sable (on screen), Mother Gutter (`GUTTER`, 1-portrait).
- **Plain `[name: X]`:** Sweet Vendors, Ama, Ward patients, Noodle-cart Cook, Ferryman, Noct (Eevee Octave), Six-Fingers Ottoline, Directorate Officers, route/town NPCs.
- **Gym Call:** `Prismfall.gym_battle(pfm_gym(:LEADER_CORVIN), double: true)`.
- **Counters:** `V128` (`SWEETROT_TAKEN`, `0–3`; `3` triggers `GO_SWEET_TOOTH`) · `V129` (`CH8_STEP`): `0` Leach Road · `1` Down the Gutterfall into Nadir · `2` Wenlow Reunion & Quiet Ward · `3` Weeping Fen & Brother Wick (`S119`) · `4` `"Invoice"` & Ledger Discovery → `J2` (`S118`, `:mirefen_ledger`) · `5` Gym 6 won (`Vial Seal`, Cap `56`, `Surf`) · `6` The Ward Night (Sable broadcast & dreaming Ama) · `7` Wenlow joins crew (`V102 = 9`).

---

# CHAPTER 7 — "Dose Makes the Cure"

**Chapter start:** `V102 = 8`, `V129 = 0`.
`CHAPTER CARD: Chapter 8, "Dose Makes the Cure".`
*(Note: Sidequest **`OS_SINKFIELD`** — Galarian Stunfisk boss on Map `628` — opens in Ossaria now that you hold 6 Seals!)*

## Maps 632, 621, 630, 634 — The Leach Road
```
(Map 632 — The Kneeling Stones. Nine bent standing stones circle the crossroads south.)
[name: Caravan Guide] Folks say they looked up during the Prismfall and knelt. Stones aren't stupid.

(Map 621 — The Leach Canyons & Map 630 — Charwell. Red cliffs; streaks of blue-silver Lattice runoff thread the brown river. Ossarian char-burners pack bone-char filter carts.)
[name: Sump-folk Woman] Up top they say Nadir's dirty. Up top's where the dirt comes FROM, love.
```
*(Map `630` Charwell hooks **`NA_CLEAN_WATER`** on the filter chalk wall.)*
**[if `:ch7_drillsite == :hollow`] EV "Canyon Escort"** (621 narrows, touch, once)
```
(Two white-and-gold Directorate Officers step out from behind a bone-char cart.)
[name: Directorate Officer] Mandate warrant. Obstruction at Duneholt's deep-works.
[name: Directorate Officer] Come quietly — it's an arrest with polite paperwork.
WARNING: PAST-CAP ENCOUNTER! Directorate Officers field Lv 53–54 Pokémon (Player Cap: 52)!
BATTLE: MERIDIAN_DIRECTORATE "Officers" (Double — Magnezone 53, Bisharp 53, Electivire 54, Kilowattrel 54).
(WIN: They fall back muttering into their radios and wave you south.)
```
```
(Map 634 — Wormwood Lea. Grey-green water-meadows humming beside steaming copper herb stills.)
[name: Still-Keeper] Mirefen's doctor buys half our wormwood. The other half makes folks forget Mirefen.
[name: Still-Keeper] Same plant. That's medicine.
```

## Map 633 — The Gutterfall: **"Down"** (`V129 == 0 → 1`)
```
(The edge of the Crownland drops sheer into mist. A colossal rust-iron freight lift hangs beside the blue waterfall. Rook peers over the rail and whistles low.)
[portrait: ROOK, neutral] ...I lived twenty years on top of this lid and never took the lift down once.
[name: Lift-Keeper] Down's a copper. Up's a silver. Don't ask why. Everybody asks why.
(The iron cage rattles down past dripping girders. Sunlight vanishes — replaced by Zenith's glowing underside overhead, a vast ceiling of conduits dripping pale Lattice slag into the dark.)
[portrait: JUNO, sad] It's like living under a ceiling that never stops leaking...
(Down below, Mirefen's marsh blooms soft, eerie poison-blue in the dark.)
V129 = 1.
```

## Maps 220–221 — Mirefen & The Sweet Market (`:CORROSIVE_MIRE`)
```
(Stilt-houses over glowing marsh water, linked by timber walkways and warm paper lanterns. Everywhere on the pilings, folk-paintings show an Ogre in a sad mask beside a broken Hollow ring.)
GRAFFITI: "HE TALKED. HE DIDN'T STEAL."
[name: Noodle-Cart Cook] Slag-fried noodles! Sit! I score every diner out of ten.
[name: Noodle-Cart Cook] Sharp boy in a black coat passed through yesterday. Three out of ten.
[name: Noodle-Cart Cook] Ate like he was furious at the bowl. Kept asking about masks.
[name: Mirefen Woman] Folks up top call us dirty. We're the cleanest people in Velmora — have to be.
```
*(Hooks **`NA_NOODLE_SCORE`** [cook's scoring challenge; Corvin holds a 2/10], **`NA_OCTAVE_LAMPS_OUT`** [Eevee Octave 5 of 8 — Noct & `Umbreon` at the night-ferry steps], and optional **`SQ_ZARA_MIREFEN`** on the lower marsh docks!)*

### Sweet Market (`220` / `221`) — **Pecharunt's Sweetrot Mochi** (`GO_SWEET_TOOTH`)
```
(On the lowest walkway, stalls display glowing violet pastel mochi smelling faintly of sweet peaches. Every vendor wears the exact same glassy, blissful smile.)
[name: Sweet Vendor] Sweetrot! First bite's always free, sweetling. Try one!
[name: Child on Walkway] ♪ One for the sweet and two for the tongue, the peach that keeps you young... ♪
> Take a violet mochi. (Offer 1 / Offer 2 / Offer 3)
  Script: $game_variables[128] += 1
  (Soft, cool, violet peach — for two dizzy seconds every worry melts, and you'd obey anyone who asked.)
  [if V128 == 3]
    Script: Prismfall.checkpoint   # triggered BEFORE Offer 3 on 221 PC steps!
    (The sweetness stays. Your shoulders drop. You smile the exact same empty smile as the vendor.)
    Script: Prismfall.game_over(:GO_SWEET_TOOTH)
    # Epitaph: "You were so happy. You never wondered why again."
> No, thank you.
  [name: Sweet Vendor] There's always a next time down here, sweetling.
```

## Map 223 — Mirefen Infirmary & **The Quiet Ward** (`V129 == 1 → 2`)
```
(Whitewashed timber on high stilts, smelling of carbolic soap, wormwood, and warm broth. A gangly seventeen-year-old in an apron two sizes too big rounds the screen carrying a clattering tray of MooMoo Milk — spots you — and nearly launches three bottles straight to the rafters!)
[portrait: WENLOW, shocked] [emote: exclaim] \PN?! JUNO?! No way!
(He catches two bottles against his ribs, drops a tin of bandages onto his own boot, and beams ear-to-ear!)
[portrait: WENLOW, happy] You came! Remember Ebbmouth?! I got in! Dr. Mott took me on!
[portrait: JUNO, happy] [emote: heart] Wenlow! You made it! Look at your apron!
[portrait: WENLOW, happy] Little big around the knees, right? Watch out for the — oops!
(A tall, gaunt man in an oilcloth coat and plague-doctor half-mask catches the third milk bottle mid-air without looking up from his clipboard.)
[portrait: CORVIN, deadpan] Three days without breaking glass, Wenlow. A new clinic record.
[name: Corvin] Ah. Verdance's seed courier, the ferry anomaly, and Zenith's runaway lamp-post.
[portrait: ROOK, deadpan] Wow. Nobody in Nadir respects a disguise.
[portrait: CORVIN, neutral] I'm Dr. Corvin Mott, Poison Warden. Welcome to Mirefen Infirmary.
[name: Corvin] If any of you ate that violet mochi in the Sweet Market, spit it into the bucket now.
[portrait: CORVIN, angry] Sweetrot isn't a treat. It's a leash. Hollows out the will and chains them smiling.
[portrait: WENLOW, happy] Doctor, you haven't eaten lunch yet! Sit down, I made leek broth—
[portrait: CORVIN, deadpan] Wenlow, I am lecturing visitors. Do not parent me in front of patients.
[portrait: WENLOW, happy] Too bad! Five minutes, Doctor, or I hide your plague mask again!
(Corvin lets out the faintest tired huff — half a smile hiding behind the mask.)
[portrait: CORVIN, neutral] ...Show them upstairs first, boy. Quietly.
```
*(Hooks **`CB_CORVIN_WENLOW_1`** — helping Wenlow sneak hot soup onto Corvin's desk between rounds; unlocks `+2 Corvin, +2 Wenlow`!)*

### Upstairs — **The Quiet Ward** *(STRICT NO-JOKES ZONE! Zero emotes, zero bubbles!)*
```
BGM: Quiet Ward (hushed cello & faint glass chime).
(Forty narrow cots under soft amber lamps. Here lie Nadir citizens in slow crystalline Fixing — and beside nearly every bed, their partner Pokémon refuse to leave.)
(By the first bed sleeps a crystallized grandmother; a small Growlithe curls tightly against her clear glass ankles, warming them with steady ember-breath.)
[portrait: WENLOW, sad] That's Gran Halley. Her Growlithe wakes at dawn every day to warm her feet.
(Across the aisle lies a young ore-miner whose forearm is dusted in jagged amethyst crystal. Perched quietly on his bedside stool sits a gemstone-eating Sableye — staring straight at the glittering crystals on its trainer's wrist without taking a single nibble.)
[portrait: WENLOW, sad] Sableye eat gems for food, you know?
[name: Wenlow] This little guy hasn't touched one speck on his trainer's hand in six months.
[name: Wenlow] Just brings him shiny pebbles from the marsh instead, waiting for him to wake up.
*(Hooks sidequest **`PD_SABLEYE_WARD`** — bringing marsh pebbles to befriend the faithful Sableye!)*
(At the window bed rests nine-year-old Ama. Her hair has turned completely to clear, glistening salt.)
[portrait: WENLOW, sad] That's Ama. She's nine. She likes stories about the sky up top.
[portrait: ROOK, sad] ...I streamed neon parties right over their heads for five years.
[portrait: CORVIN, sad] Don't apologize to me, boy. Apologize to the people selling the power.
[name: Corvin] Before I test you in the gym, someone's waiting out east in the Weeping Fen.
[name: Corvin] An old Hollow priest who brings clean herbs for my ward. Go hear him out.
V129 = 2.
```

## Map 648 — Weeping Fen (`:BLEED`, Upward Rain): **Brother Wick** (`V129 == 2 → 3`)
```
(A drowned timber chapel where silver raindrops fall UPWARD off the peat into low hanging clouds. Gentle, one-eyed elder Brother Wick kneels by a shrine beside his blind Noctowl and Xatu.)
[portrait: WICK, neutral] Peace, little walker. Come out of the rain — though it mostly misses you anyway.
(Wick's single eye pauses gently on your sternum scar; his blind Xatu tilts its head in quiet awe.)
[name: Brother Wick] Ah. You carry a quiet bell inside you. No wonder the Veil lets you walk.
[name: Brother Wick] Tell me — the Accord calls the Plates a blessing. What do you see in Mirefen?
[portrait: JUNO, sad] People turning to glass.
[portrait: WICK, sad] Child, nobody bleeds for three hundred years from a gift.
[name: Brother Wick] We built the Hollow to stop the bleeding. Some of us — Sable's Hammer — want fire.
[name: Brother Wick] The Mourner doesn't want to break the Plates anymore. He wants to carry them home.
[if standing(:HOLLOW) >= 4 || choice(:ch5_lowlight_testimony) == :someone_else]
  [portrait: WICK, happy] You spoke true about Lumen, didn't you? Then we need not fight tonight.
  [name: Brother Wick] Tell Doctor Mott the Hammer has broken from us. Watch your roofs tonight.
[else]
  [portrait: WICK, neutral] Yet before I trust you with our split, let my old eyes test your heart.
  WARNING: PAST-CAP ENCOUNTER! Brother Wick fields Lv 53–54 Pokémon (Player Cap: 52)!
  BATTLE: HOLLOW_WICK "Brother Wick" (Noctowl 53, Xatu 53, Chimecho 53, Spiritomb 54, Claydol 54, Dusknoir 54) on :HOLLOW_CATHEDRAL.
  (WIN:)
  [portrait: WICK, sad] Steady hands. Good. Tell Doctor Mott the Hammer has split from the Mourner.
  [name: Brother Wick] And watch the Infirmary's roofs after sundown.
Switch S119 CH8_WICK_DONE = ON. V129 = 3.
```

## Map 223 & Map 220 — **"Invoice"**, **The Four-Friend Noodle Supper & Rotom's Polaroid** → The Ledger → **`J2`** (`Lv 51–53` vs. Cap `52`!) (`V129 == 3 → 4`)
*(Comedy Scene Ch8 `"Invoice"` + warm found-family boardwalk supper give deep human warmth right before Juno's heartbreak!)*
```
[portrait: CORVIN, deadpan] Sit. Tongue out. Follow the finger. Lovely. Your bill.
[Received: INVOICE. Item 1: one heart attack, mine. Item 2: gauze. Item 3: Wenlow's face. TOTAL: ₽0.]
> I'm fine.
  [portrait: CORVIN, angry] [emote: anger] You waded into a marsh that rains UPWARD! "Fine" is not on the menu!
[portrait: WENLOW, happy] Doctor, they spoke to Brother Wick—and I brought hot MooMoo Milk AND Chansey helped keep the kettle warm!
[Beside Wenlow's knee beams a round, pink CHANSEY—evolved straight from his Ch4 Ebbmouth baby Happiny, cradling a fresh egg carefully in its pouch!]
[portrait: CORVIN, deadpan] Wenlow, I am having an emotion. Do not assist—and tell your Chansey to stop offering me eggs like I'm malnourished.
[portrait: WENLOW, panic] [emote: sweat] Sorry, Doctor! [trips; tin tray clatters loudly—Chansey catches two cups smoothly without blinking!]
[portrait: CORVIN, sad] ...Item four. One tray. Now take your friends outside for twenty minutes before all four of you ruin my floor.
```

### EV "NEW — The Four-Friend Mirefen Noodle Supper & Rotom's One Polaroid" (Map 220, Lantern-Lit Boardwalk)
```
[Blue marsh-lanterns sway gently above four mismatched wooden crates outside Mirefen's steaming noodle cart. You, Juno, Rook, and Wenlow—with Chansey happily perched beside his apron and your foreign Starter curled warm beneath the bench—slurp bowls of Corvin's notoriously chewy 4/10 marsh noodles.]
[name: Noodle-Cart Cook] [squinting over his ladle] Hoodie boy: three-point-five out of ten. You blow on broth like a Zenith tourist.
[portrait: ROOK, panic] Hey! It's boiling! Wait—no, I'm not rating your broth back, I'm in recovery!
[name: Noodle-Cart Cook] Apprentice kid: five out of ten. Dropped a chopstick in the marsh, grabbed a spare, didn't stop grinning. Better than Doctor Mott's two.
[portrait: WENLOW, happy] Five out of ten! Hear that, Chansey?! We're practically local celebrities!
[portrait: JUNO, happy] Look at your Happiny all grown up into a Chansey, Wenlow! She's already half a head taller than Sweetpea!
[portrait: WENLOW, blush] Evolved right after our first week in the Quiet Ward! Whenever a kid's scared of the glass lamps, she hums and hands 'em a warm egg—never drops a single one, unlike me!
[The laughter softens into quiet, contented clinking of spoons. Overhead, Zenith's iron underside hums far away while glowing blue marsh-spores drift past the pilings.]
[portrait: JUNO, sad] ...Hey. Can I ask something weird? Suppose one day... all eighteen Plates just stopped pulling so hard.
[name: Juno] No Bleed. No Fixing. No Wardens having to carry whole cities on their backs. What would you guys actually do?
[portrait: JUNO, happy] Me? I'd plant an orchard where leaves actually turn orange in October and fall off the branches. And I'd make Aunt Elin show me how to bake plum cake properly.
[portrait: ROOK, neutral] ...Huh. Nobody's ever asked me what happens after the stream ends.
[portrait: ROOK, blush] Probably reopen my folks' old appliance shop on fourth tier. Fix kettles and radios by hand. Maybe... hang some decent curtains—if I know a weaver who stops yelling at me about my socks.
[portrait: JUNO, smug] Oh, Tamsin would charge you double AND fix your posture! What about you, Wenlow?
[Wenlow grins ear-to-ear, noodles dangling from his chopsticks as Chansey pats his elbow fondly.]
[portrait: WENLOW, happy] Easy! A sunny clinic right by a real beach—like Ebbmouth without the stuttering river!
[name: Wenlow] Wide open windows, zero leaks in the ceiling, sand tracked all across the doormat—and locking Dr. Mott's clinic door so we force him to actually take Sundays off!
[name: Wenlow] You'd come visit too, right, \PN? We'll keep four chairs on the porch!
[Without anyone asking, Rook's ROTOM drifts quietly two feet above the noodle cart. Its camera-lens doesn't blink red for broadcast—no livestream, no chat, no audience. Just one warm, sudden amber shutter-flash!]
SE: polaroid_snap_whirr
[A single small square of thermal photo paper slides straight out of Rotom's side slot and flutters onto the crate between the four bowls: YOU, JUNO, ROOK, AND WENLOW MID-LAUGH OVER MARSH NOODLES—Chansey waving a wooden spoon and your foreign Starter peeking joyfully over the rim.]
[portrait: ROOK, shocked] [emote: sweat] Whoa—hey, Rotom! Strictly off-air, buddy, I told you—
[Rook picks the warm square up—and his voice drops completely soft.]
[portrait: ROOK, happy] ...Actually? Hang on. That came out kinda great.
[portrait: JUNO, happy] Look at Wenlow's noodles halfway up his nose! Can I—no, wait, Wenlow, YOU keep it!
[Wenlow takes the candid Polaroid gently with both hands, wiping broth off his thumb onto his oversized apron. He pops open the sticky lid of his dented bandage tin—pf_wenlow_tin—and tucks the photograph safely beneath the clean white gauze rolls.]
[portrait: WENLOW, happy] Right under the bandages so the marsh damp can't touch it!
[name: Wenlow] For when the clinic gets too dark. Thanks, guys—best supper I've had all year!
[pf_set(:ch8_polaroid_taken, true) · pf_bond_add(:WENLOW, +2) · pf_bond_add(:ROOK, +1) · pf_bond_add(:JUNO, +1)]
```

[Evening back in the dispensary. Juno alphabetizes Corvin's medicine records while Wenlow tidies the tea shelf. Suddenly Juno goes dead still over an off-the-books page.]
```
[portrait: JUNO, shocked] ...Wait.
[Her fingers tremble along a neat line of Corvin's ink dated the exact night of Lumen's Shatter.]
LEDGER ENTRY: "R.A. — severe Zap-Plate burn, left palm. Ash-bark mask. Smelled of Verdance lilies. Treated off-books."
[portrait: JUNO, panic] R.A. ... Left palm. Verdance lilies.
[portrait: JUNO, crying] No. No, he wrote to me! He sent a letter to Duneholt! He swore he scalded it on the tea kettle!
[name: Juno] \PN—tell me it's a coincidence! Tell me somebody else in Velmora has those exact initials!
[Corvin steps into the doorway, face stone-still behind his half-mask.]
[portrait: CORVIN, sad] ...Juno. Close the book.
[portrait: JUNO, angry] You TREATED him?! You knew the whole time we were eating soup and didn't say a word?!
[name: Juno] \PN—outside! Right now! I can't breathe in here!
[Juno bolts out onto the wet stilt-walk in the blue marsh light, tears spilling fast as she fumbles her Poké Balls. Her hands shake so hard she nearly drops one—]
[Out pops her loyal STEENEE "SWEETPEA", rushing straight up to Juno's knees as Juno gasps for breath!]
[portrait: JUNO, crying] Stop looking at me like you believe it too, \PN!
[name: Juno] He's my UNCLE! He taught me every plant name I know! He raised me—he WOULDN'T shatter a Plate! He wouldn't hurt a twelve-year-old boy!
[Seeing Juno breaking apart on the dark planks, STEENEE plants itself fiercely beside her, throws back its head, and ERUPTS in towering emerald-and-crimson evolution light!]
SE: evolution_fanfare_midscene
[The stilt-walk glows vivid blossom-gold as Steenee grows tall, poised, and fiercely protective—EVOLVING INTO TSAREENA "SWEETPEA", draping one leafy ribbon gently across Juno's shaking wrist before turning blazing eyes straight onto you!]
[portrait: JUNO, crying] ...Sweetpea? You're not letting me fall apart out here either, are you?
[name: Juno] Battle me, \PN! Right now! Don't say his name—just BATTLE me!
```
```
WARNING: PAST-CAP RIVAL CLASH! Panicked Juno Hale fields Lv 51–53 Pokémon (Player Cap: 52)!
BATTLE: RIVAL_JUNO "Juno" (J2 — Full 6-Mon Team — Past-Cap Lv 51–53!)
  Whimsicott (51) · Floette "Everbloom" (51) · Lilligant (52) · Shiinotic (52) · Roserade (52) · Ace: Tsareena "Sweetpea" (53)
Field: :CORROSIVE_MIRE.
Ace Line (sending out newly evolved Tsareena "Sweetpea"):
  [portrait: JUNO, crying] Please, Sweetpea... tell me I'm wrong! Tell me he didn't do it!
LoseText: "...Why did it smell like lilies, \PN?"
```
```
[WIN: Juno drops straight onto the wet timber planks, sobbing into her sleeves while Tsareena kneels quietly beside her shoulder. Without saying a word or making a single joke, Rook walks softly out of the doorway, sits beside her on the boards, and sets a steaming mug of warm broth right next to her knee.]
[portrait: ROOK, sad] ...Drink it while it's hot, Juno. I'm not saying anything. No advice, no spin. Just drink it.
[Juno wraps both shaking hands around the mug, leaning her forehead gently against Rook's plain hoodie sleeve.]
[Behind you, Corvin rests one gaunt gloved hand on the closed off-the-books ledger.]
[portrait: CORVIN, sad] Every night I stitch hands without asking whose banners they carry.
[name: Corvin] If Meridian's hounds see this page, they burn my Quiet Ward down looking for the Mourner.
[name: Corvin] Tell me what you want done with it, \PN.
```
**CHOICE `:mirefen_ledger`** *(Major Act II Choice; compatibility alias `:ch7_ledger`)*
```
> Promise Corvin to keep his Hollow patient ledger buried. (bury)
  Script: pf_choose(:mirefen_ledger, :bury)
  [portrait: CORVIN, neutral] ...Thank you. A doctor keeps secrets or loses patients.
  [+3 Corvin; Meridian arrests him later only on suspicion; Juno shielded until Ironreach hits full force!]
> Share the Zap-burn clue with Professor Larch — she needs to know Sable set a trap. (report_larch)
  Script: pf_choose(:mirefen_ledger, :report_larch)
  [portrait: JUNO, sad] ...You think somebody burned him on purpose? Still... you're writing his name down on paper.
  [portrait: CORVIN, sad] Careful who reads your mail, child. Meridian reads half the Gale Post before it dries.
  [Accelerates Larch's discovery of Sable's false flag, softens Juno's shock slightly at Ironreach though -1 Juno now, leaks a trace to Meridian!]
> Leak the ledger broadly to expose Verdance and Zenith both. (weaponize — silent Ruin seed!)
  Script: pf_choose(:mirefen_ledger, :report_larch); pfm_set(:ruin_seed_mirefen)
  [portrait: CORVIN, angry] ...Cold hands, child. You've gone very cold indeed.
Switch S118 CH8_J2_DONE = ON. V129 = 4.
```

## Maps 230–233 — Mirefen Infirmary Arena (**Gym 6 — Warden Dr. Corvin Mott**, Cap `52`, `:CORROSIVE_MIRE` Doubles!)
```
(A glass-roofed apothecary greenhouse suspended above the glowing blue marsh. Alchemical stills bubble along catwalks; neutralizing vents open paths across corrosive runoff pools.)
[name: Gym Guide] Double Battle rules, challenger! Corvin treats poison like medicine — dose makes the cure!
```
### Map 233 — Conservatory Floor: **Warden Dr. Corvin Mott** (`V129 == 4 → 5`)
```
[portrait: CORVIN, neutral] Ready for your examination? Two Pokémon at a time.
[name: Corvin] Every toxin in this marsh can kill you — or save your life, measured to the grain.
[name: Corvin] Let's see how much venom you can carry without dropping the tray!
```
```
BATTLE: LEADER_CORVIN "Warden Corvin" (Double Battle — Cap 52 — LOCKED 6-MON TEAM)
  Amoonguss (49) + Crobat (49) · Glimmora (50) + Drapion (50) · Galarian Slowking (51) + Ace: Toxapex (52)
Field: :CORROSIVE_MIRE (Double Battle).
Ace Line (sending out Galarian Slowking & Toxapex):
  [portrait: CORVIN, smug] Time for the strong prescription! Toxapex, lock the ward down!
LoseText: "Hah. Clean vitals. You didn't even flinch."
```
```
(WIN:)
[portrait: CORVIN, happy] Well measured. Not a wasted drop.
[name: Corvin] Take the Vial Seal — and tell my ferrymen I cleared you for HM Surf.
(Received: VIAL SEAL — Badge 7! Player Level Cap raised to 56!)
(Received: HM SURF + TM84 Poison Jab!)
SE: Your Badge Case chimes SEVEN clear ascending notes — vibrating warmly against your belt.
V129 = 5.
```

## Map 223 — **The Ward Night** *(STRICT NO-JOKES ZONE! 100% Pokémon-Native!)* (`V129 == 5 → 6`)
```
BGM: cuts dead.
(Dusk on the Infirmary roof. Suddenly EVERY public display screen across Nadir's pilings flickers static — and flares bright crimson with a hooded silhouette: SABLE.)
[portrait: SABLE, smug] Good evening, Nadir! Can you hear me down under the lid?
[name: Sable] The Mourner's gone soft. Sending herbs, playing nice while Meridian locks the lifts.
[name: Sable] The Hammer hasn't gone soft. We're cutting Zenith's waste-coils tonight — and Cindervault's next!
SE: Violent electrical arcs roar up the Gutterfall cliffs — Hammer operatives overclocking Discharge and Magnet Rise relays against the marsh damper coils!
(Every lamp in the Infirmary dies! Down in the Quiet Ward, the Imprint dampers fail — a blinding grey-violet BLEED VEIL swells straight across the doorway!)
[portrait: WENLOW, panic] Doctor! The dampers blew! The Veil's climbing into the beds!
[portrait: CORVIN, angry] The seed-medicine stills! Juno — Rook! They run on peat, not current!
[name: Corvin] Rig the peat stills straight onto the damper coils! Move!
[portrait: JUNO, neutral] On it! Rook, grab the copper hoses!
(Juno, Rook, and Wenlow sprint down the stairs. Corvin stops at the shimmering Veil — unable to cross — and looks straight at you.)
[portrait: CORVIN, sad] Ama. The nine-year-old by the window. She's furthest along.
[name: Corvin] I'm a doctor. I can't ask a fifteen-year-old to walk into a Bleed Veil.
[name: Corvin] ...So I'm not asking.
```
```
(You walk straight through the shimmering Veil untouched.)
(Inside, crystal chimes ring like frozen bells. Ama's salt hair has crept across her cheek in clear glass. You gather her carefully into your arms — light as bird-bones, cold where the salt holds.)
(At the Veil's threshold, you glance down at her face.)
(Beneath the clear crystal film over her closed eyelids, Ama's eyes are darting rapidly side to side — the unmistakable motion of deep sleep.)
WAIT 60.
(You step clean out of the Veil and lay her gently into Corvin's shaking arms.)
SE: Below, copper valves hiss open — Juno's peat-fired stills flood the coils! The Bleed Veil thins, wavers, and recedes cleanly back from the beds!
(In the quiet dark, Growlithe curls back around Gran Halley's ankles; Sableye rests a tiny hand on its miner's sleeve.)
```
```
(Later, on the Infirmary roof. Ama sleeps warmly under three blankets while Wenlow reads her stories about clouds.)
[portrait: CORVIN, sad] You saw her eyes moving beneath the salt. Tell me you saw it too.
[name: Corvin] Twelve years I've watched them and kept my mouth shut so the college wouldn't laugh.
[name: Corvin] They aren't dying, \PN. They're DREAMING.
[name: Corvin] You saw it too. Now there's two of us. Two's a study.
[portrait: JUNO, sad] *(soot on her cheek)* Sable did that on purpose. To a hospital ward.
[name: Juno] Whatever the Mourner is... she isn't like him. She enjoyed it.
(Received: INVOICE — Updated. "Item: one ward, carried. One dreaming child. TOTAL: ₽0.")
V129 = 6.
```

## Chapter 8 Close — Mirefen Lift-Foot (`220`) (`V129 == 6 → 7`)
```
(Morning. Over every Hammer mark sprayed in the night, someone has chalked cleanly: "NOT OURS. — the Hollow.")
(At the east ferry dock, Wenlow stands beaming beneath an enormous backpack strapped with two clinking crates of Infirmary medicine — tripping only slightly on his own shoelace.)
[portrait: WENLOW, happy] Surprise! Doctor Mott says Cindervault and Ironreach need fever-salve crates!
[portrait: CORVIN, deadpan] Somebody needs to get the boy out of the marsh air for a week.
[name: Corvin] Also, Teo's been spotted near Ironreach, Wenlow. Keep your head down if you see him.
[portrait: WENLOW, happy] Teo?! Oh, I'll drag him home by his collar!
[portrait: CORVIN, sad] *(quietly, to PC)* Watch out for him on that mountain, \PN. He's worth ten of me.
[portrait: ROOK, happy] Four-person road trip! Next stop: Cindervault — across Lake Sallow!
PARTY JOIN: WENLOW accompanies PC + JUNO + ROOK east across Lake Sallow to Cindervault & Ironreach!
QUEST LOG: "Eighteen Roads" — Surf east across Lake Sallow into Ashkaar to reach Cindervault (Gym 7 — Brann Holloway, Cap 56).
V129 = 7. V102 STORY_CHAPTER = 9.
```

---

## Sidequests & Map Events Checklist (Chapter 8 — `7` Quests)
1. **`NA_OCTAVE_LAMPS_OUT`** (`Map 220` Night-Ferry Steps): Eevee Octave 5 of 8 — Noct & `Umbreon`.
2. **`NA_CLEAN_WATER`** (`Map 630` Charwell): Clear blocked bone-char filter carts along the Leach.
3. **`NA_NOODLE_SCORE`** (`Map 220` Noodle Cart): Earn a 5/10 rating from Mirefen's famously harsh cook.
4. **`OS_SINKFIELD`** (`Map 628` Sinkfield, unlocked at 6 Seals): Calming the Galarian Stunfisk boss in Ossaria's sinkholes.
5. **`CB_CORVIN_WENLOW_1`** (`Map 223` Infirmary): Help Wenlow sneak hot broth onto Corvin's desk (`+2 Corvin, +2 Wenlow`).
6. **`PD_SABLEYE_WARD`** (`Map 223` Quiet Ward): Gather shiny marsh pebbles for the faithful `Sableye` guarding its sleeping miner; rewards `CLEANSE_TAG` / `DUSK_STONE`.
7. **`SQ_ZARA_MIREFEN`** (`Map 220` Lower Marsh): Optional encounter/hint hook on the lower docks.

## Trainers & Data Required (Chapter 8)
- **Past-Cap Canyon Ambush (`Lv 53–54` vs. Cap `52`):** `MERIDIAN_DIRECTORATE` "Officers" (if `:ch7_drillsite == :hollow`).
- **Past-Cap Brother Wick (`Lv 53–54` vs. Cap `52`):** `HOLLOW_WICK` (`Noctowl 53, Xatu 53, Chimecho 53, Spiritomb 54, Claydol 54, Dusknoir 54`, talkable down!).
- **Past-Cap Rival `J2` `RIVAL_JUNO` (`Lv 51–53` vs. Cap `52`):** `Whimsicott (51), Floette "Everbloom" (51), Lilligant (52), Shiinotic (52), Roserade (52), Tsareena "Sweetpea" (53)` *(evolved from Steenee right before J2!)*.
- **Gym 6 `LEADER_CORVIN` (`Cap 52`, `:CORROSIVE_MIRE` Doubles):** `Amoonguss (49) + Crobat (49), Glimmora (50) + Drapion (50), Galarian Slowking (51) + Toxapex (52)`.
- **Rewards:** **Vial Seal** (Badge 7, unlocks Cap `56`), `HM SURF`, `TM84 Poison Jab`.
