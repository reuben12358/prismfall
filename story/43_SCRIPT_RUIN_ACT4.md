# Script: Ruin Route Act IV — "The Hollow Mask" (Chapters 13–17, `S194 RUIN_ACT4_ACTIVE`)

> **SUPERSEDED (2026-12-26).** This is the story before the December reboot: do not build, cite or review from it. The built story is `story/50` to `70_REBOOT_SCRIPT_*.md`; the story that ships is v8 (`CANON.md` section 3). See `CANON.md` at the repository root.

> **Production script** for **Altered Act IV ("The Hollow Mask")**, Phase 1 of the LIVE & PLAYABLE Ruin Route (`story/12_RUIN_ROUTE.md`, 2026-12-10 Story Buff-Up).
> **Unlock Gate (End of Ch13, Map 743):** Cross-save Ledger `>= 8` canonical Game Overs including `:GO_LOOKING_BACK` **AND** `>= 5/8` silent Act I–III Ruin Seeds (`Prismfall.ruin_seed_count >= 5`) — or full `23/23` Ledger unlock.
> **Core Tone:** Psychological horror rooted in the cross-save **Game Over Ledger**. In public you wear the exact polite, hyper-competent 12-badge prodigy smile every Warden trusts — yet subtle timeline-deja-vu slips (anticipating a cave collapse before the stone cracks, quoting Morwen's blue echo before the candle is lit, memorizing which street-lanterns die first) slowly make companions and Wardens realize something chilling is hiding behind your calm eyes, until the mask shatters at Drowned Aurelia (`Map 826`).
> **100% Pokémon-Native:** Strictly Pokémon, Plates, Imprints, Synchro-Collars, Lattice relays, and Legendary awakenings — zero Earth firearms.

## Conventions
- **Zero Narration Boxes:** All action, staging, sound cues, and Pokémon cries live strictly in `[bracketed stage directions]`, never printed as prose narration boxes.
- **Canonical Surnames Locked:** **Ysolde Ashgrave** (`LEADER_YSOLDE`) · **Nyx Calloway** (`LEADER_NYX`).

---

## Chapter 13 Finale — The Fault's Splinter (`Map 743`, Antumbra Threshold / Glass Fault)
```
[The Lucent Tribunal has ended in quiet wreckage. Rowan sits condemned in iron; Kaito's Marrowgate secret sits neatly folded inside your pocket as unspent leverage; beneath the city, the Mind Plate stabilizer hums with jagged hairline cracks. Beside the colorless Fault fissure stands Archseer Imre Dask, heterochromatic eyes fixed unblinking on the star-shaped scar beneath your collar.]
[portrait: DASK, shocked] Wait... stop walking. Hold your boots right there on the tile.
[name: Archseer Dask] Every mirror in Antumbra just tilted two degrees toward your chest.
[portrait: DASK, neutral] I can hear the dead timelines rattling inside your scar like glass beads in a pocket.
[name: Archseer Dask] You remember them all, don't you? Every single time Velmora killed you and tossed you back onto the chalk line.
[name: Archseer Dask] The ferry home. The orchard veil. The velvet curtain in Thistledown. The wire in Lumen Spire. The black water beneath Lake Rime. Looking back through my own Glass.
[portrait: DASK, sad] Every polite smiling door these seven kingdoms opened for you — and every quiet grave waiting three steps behind it.
[Beneath your collar, the colorless Glassfall scar pulses once — zero warmth, zero tremor, clear as winter ice.]
[portrait: DASK, neutral] Look down at the fissure's lip. The Fault just shed its nineteenth splinter — Colorless Void Glass.
[name: Archseer Dask] No Plate owns it. No Warden can hear it chime. Seal it back into the stone, and you keep walking the Accord's clean road to Crownhaven.
[name: Archseer Dask] Keep it... and nobody in Ossaria, Antumbra, Zenith, or Nadir will realize their kingdom is already hollow until the roof comes down on their heads.

CHOICE: "Keep the Fault's Splinter and enter Altered Act IV (The Hollow Mask)?"
  > Keep the Splinter — walk behind the mask.   (pf_choose(:ruin_act4_choice, :widen); Prismfall.start_ruin_act4 -> S194=true)
  > Seal the Fault — stay on the Main Route.    (pf_choose(:ruin_act4_choice, :seal))

[If Seal the Fault:]
  [portrait: DASK, neutral] Wise hands. Let the glass sleep where it belongs.
[If Keep the Splinter:]
[You kneel calmly and close your bare palm around the colorless splinter. It does not draw a single drop of blood. It sinks straight through your wool coat into the star on your chest.]
\pf[PLAYER,neutral] ...Every door they built ends in a cage. Let's open all of them at once.
[You stand cleanly, brush limestone dust off your knees, clip your badge case straight, and practice one quiet, polite smile — the exact warm expression every Warden trusts on sight.]
[portrait: DASK, sad] ...Even your reflection in the puddle smiled half a beat before your mouth moved.
[name: Archseer Dask] May the Glass pity whoever opens their gate to you next, traveler.
```

---

## Chapter 14 (Altered) — Ossaria: Cragholm Deep-Seam Collapse (`Map 360` & `Map 783`)
```
[Map 360 — Cragholm communal supper hall, evening. Warm miner-lamps swing above steaming stew bowls. Bastian Ore laughs his big gravelly laugh beside granddaughter Pip while your polite twelve-badge smile keeps the whole table at ease.]
[portrait: BASTIAN, happy] Eat up, child! You crossed Antumbra's fog on empty boots — nothing fixes Glass-chill like salt-mutton and Pip's crooked biscuits!
[portrait: PIP, happy] Hey, they aren't crooked, Grandad — they're "geologically textured"! Wait, watch my lamp, the oil's—
[Half a second BEFORE Pip's brass lamp sputters, your hand reaches out smoothly and catches her elbow; at the exact same instant, you take two calm steps left out of the side-tunnel arch.]
[CRACK — THUD! Three full seconds AFTER you stepped aside, a loose shelf of dark crystal shale shears clean off the ceiling overhead and smashes directly onto the exact flagstones where your boots just stood!]
[Silence drops hard across the supper bench. Pip stares wide-eyed at the crushed stones; old Bastian's clay pipe stops halfway to his mouth.]
[portrait: PIP, shocked] Whoa! How did you—?! The ceiling didn't even creak until AFTER you moved!
[portrait: BASTIAN, neutral] ...Hold on a minute, child.
[name: Bastian Ore] My ears miss plenty of council chatter, sure, but I've listened to deep rock for sixty-two years.
[portrait: BASTIAN, sad] You stepped out of that rockfall three full seconds before the stone knew it was falling. And you didn't even blink.
\pf[PLAYER,neutral] Lucky footing, Bastian. The dust looked loose.
[portrait: BASTIAN, neutral] ...Mm. Lucky footing doesn't catch a lamp-flicker before the wick drops. Get some rest, traveler. Deep rock makes funny echoes.

[After midnight — Map 783 Deep-Seam Gantry. Behind closed doors, you meet Prince-Elector Kassan's broker on the shadowed iron catwalk (Contract :RUIN_CT_SEAM_CHARGES).]
[name: Kassan's Broker] Four Resonant Wedges — slot them onto Winches Two through Five and Ossaria's old Rock Warden loses his monopoly before breakfast.
[name: Kassan's Broker] Prince-Elector Kassan sends his compliments. He did wonder — why does a twelve-badge prodigy want Cragholm's seams collapsed when you didn't ask for a single coin?
\pf[PLAYER,neutral] Keep your coins. Just make sure Commander Marchetti gets these bypass ciphers at twelve sharp.
[name: Kassan's Broker] ...Cold little smile you've got there, kid. Pleasure doing business.

[SFX: SNAP — BOOM! Cragholm's massive iron lift-chains shear in a fountain of orange sparks! Emergency amber flares flood the cavern walls!]
[portrait: BASTIAN, shocked] Who dropped the lower winches?! Pip — sound the shift horn! Half the night crew is still trapped down in Seam Four!
[Footsteps march crisply out of the western bypass tunnel! Commander Helene Marchetti smiles coldly beside her collared Houndoom.]
[portrait: MARCHETTI, smug] Save your breath, Ore. Your polite little twelve-badge guest handed Meridian the bypass ciphers an hour ago — right after supper.
[Old Bastian turns slowly toward you beneath the bleeding amber lamps. Your coat isn't even dusty. Your bare hand is already resting smoothly on your lead Poké Ball.]
[portrait: BASTIAN, sad] ...You broke bread at my table. You smiled at Pip. You shook every miner's hand on the way down.
[portrait: BASTIAN, angry] And the whole time you were counting which support beam cracks quickest?!
[name: Bastian Ore] You cut a deal with Kassan to bury my people in the dark — and you look like you're checking the weather!
[portrait: PIP, crying] Grandad — they knew where the rock would fall at dinner! They WANTED the cavern shaking!
[portrait: BASTIAN, angry] Foremen! Garganacl, Mega Aggron — form a steel wall on the catwalk! Over my dead stone!

>>> GAUNTLET 1 — CRAGHOLM DEEP-SEAM COLLAPSE (:RG1_CRAGHOLM, 4 bouts, noBagItems)
    Bout 1/4: Miners' Vanguard [FOREMAN, Garrett, 96] (:CRYSTAL_CAVERN)
      [name: Foreman Garrett] My brother's down in Seam Four! You aren't walking off this gantry!
    Bout 2/4: Deep-Seam Foremen [FOREMAN, Maren, 96] (:CRYSTAL_CAVERN)
      [name: Foreman Maren] Hold the hoist rail — don't let that smiling snake near the Plate shaft!
    Bout 3/4: Warden Bastian Ore [LEADER_BASTIAN, Bastian, 96] (Mega Aggron, :DARK_CRYSTAL)
      [portrait: BASTIAN, angry] Seventy-four years keeping Ossaria standing! Let's see your cold eyes break my Mega Aggron!
    --- 50% HP/PP Checkpoint ---
    [Far beneath Duneholt's bedrock, the destabilized Undersands Plate-lock shears clean through! Blinding magma surges up the fractured crystal vents to a deafening primal roar!]
    [portrait: BASTIAN, shocked] No — NOT GROUDON! You broke the Undersands seal on purpose?!
    Bout 4/4: Unleashed Primordial Groudon (:GROUDON_UNDERSANDS, 3 Bars, :DESERT -> :VOLCANIC)

[After clearing RG1_CRAGHOLM:]
[Bastian drops hard onto one knee amid shattered quartz, clutching Pip close against the rising ash-heat.]
[portrait: BASTIAN, sad] My miners... my whole seam...
[name: Bastian Ore] What ARE you wearing behind that quiet little face, child?! You broke an entire mountain over our heads without raising your voice once!
[Ossaria shifts permanently to scorching ash-amber haze. Behind you, Kassan's caravan roads glow molten red.]
[Unlocks Cragholm Black-Market Fence: pf_ruin_fence(:CRAGHOLM) — zero LIFEORB.]
```

---

## Chapter 15 (Altered) — Antumbra: Gravenmoor Requiem Choir (`Map 380`)
```
[Map 380 — Gravenmoor outer chapels at dusk. Wearing the exact same soft, courteous smile, you muffle the three perimeter watch-bells (Contract :RUIN_CT_DEAD_BELLS) while a nervous young Cantor pauses on the wet crypt steps.]
[name: Cantor Sera] Oh — careful on the third flagstone, traveler, it's cracked loose since— wait. You already hopped over it without looking down!
[name: Cantor Sera] Strange... nobody from outside the Hospice knows about that stone. Warden Ashgrave is waiting inside the Grand Nave.

[Inside Gravenmoor Hollow Cathedral in cold blue mist, you walk calmly down the nave beside Warden Ysolde Ashgrave.]
[portrait: YSOLDE, neutral] Step softly past the font, child. Kestrel was here yesterday — angry, bruised, refusing to look at his mother's pews.
[portrait: YSOLDE, sad] Come to the side altar. When I light Chandelure's blue taper, the cathedral keeps one echo of AF 290 — Morwen's last words to your mother before she took the blame. You ought to hear—
\pf[PLAYER,neutral] "I'll carry the name."
[Ysolde stops dead. The unlit brass taper freezes an inch from Chandelure's waiting wick.]
\pf[PLAYER,neutral] Ines cried at the back door with her silver tuning-fork. Mismagius covered the child's eyes. Morwen said, "I'll carry the name." You don't need to waste wax lighting it, Ysolde.
[Dead silence fills the gothic nave. Even Chandelure's pale flames shrink flat against its iron arms.]
[portrait: YSOLDE, shocked] ...What did you just say?!
[name: Ysolde Ashgrave] Nobody alive outside my closed vault has ever heard those exact sentences! Not Kestrel! Not Larch! Not even Valen!
[portrait: YSOLDE, sad] Wait... look at your eyes in the candle-glass...
[name: Ysolde Ashgrave] You aren't remembering being five years old. You're remembering standing RIGHT HERE, listening to me light this candle before — aren't you?!
[name: Ysolde Ashgrave] How many times have you stood in this aisle, child?! And why are your hands so cold?!
[You don't answer. Stepping smoothly past her trembling sleeve onto the Grand Nave altar, you lift your bare palm against the bronze flank of Gravenmoor's great Requiem Bell — and drive a cold, colorless Void-Glass pulse straight into its hairline seam!]
[SFX: CRACK! The massive bronze note bends backward — chiming downward into the black crypts instead of upward to the vault!]
[Violet Distortion ribbons peel straight off the stained-glass windows! The Dead Phase pours cold across the flagstones!]
[portrait: YSOLDE, shocked] The Sanctum Bell! No — you didn't strike it clumsy! You aimed straight for the AF 0 seam!
[portrait: YSOLDE, angry] I swore on Morwen's grave to keep the dead quiet! You just woke every restless echo in Antumbra on purpose!
[name: Ysolde Ashgrave] Cantors! Embalmers! Bar the nave doors! Do not let that thing reach the crypt mirror!

>>> GAUNTLET 2 — GRAVENMOOR REQUIEM CHOIR (:RG2_GRAVENMOOR, 3 bouts, no heal, noBagItems)
    Bout 1/3: Synod Bell-Ringers [CANTOR, Sera, 96] (:HOLLOW_CATHEDRAL)
      [name: Cantor Sera] You knew the broken step — you knew the bell's seam! What are you?!
    Bout 2/3: Mourner's Choir [EMBALMER, Vane, 96] (:HOLLOW_CATHEDRAL)
      [name: Embalmer Vane] The ghosts are screaming through the marble — hold the choir stair!
    Bout 3/3: Warden Ysolde Ashgrave [LEADER_YSOLDE, Ysolde, 96] (Mega Gengar, :HOLLOW_CATHEDRAL + INVERSE)
      [portrait: YSOLDE, angry] If Morwen could see what walked back across that strait in her sacrifice's coat, she'd shatter the stone herself!

[After clearing RG2_GRAVENMOOR:]
[Ysolde sinks against the fractured marble altar rail, veil torn, staring past you in cold horror toward the cracked mirror behind the choir loft.]
[portrait: YSOLDE, crying] The Veil is ripped wide open... hush, listen!
[name: Ysolde Ashgrave] Morwen threw her life away to save a scared five-year-old — what walked back off that ferry in your coat?!
[name: Ysolde Ashgrave] Listen behind the glass! Something three hundred years drowned just sat up and started clapping!
[Antumbra shifts permanently to violet Dead-Phase haze. From inside the split altar mirror rings one bright, lounging, golden laugh — then vanishes.]
```

---

## Chapters 16–17 (Altered) — Zenith & Nadir: The Crossfire (`Map 400` & `Map 432`)
```
[Map 400 — Cogsworth Foundry, morning. Wearing your quietest polite nod, you sit across from Magnus Strade's drafting table while secretly copying his substation ciphers for the Sump Barons (Contract :RUIN_CT_GRID_LEAK).]
[portrait: MAGNUS, neutral] Curious, \PN — you remarked that my pocket watch skips a gear-tooth on the third click before I ever opened the brass casing.
[name: Magnus] I didn't realize you had an engineer's ear. Still... something about your patience sets my Metagross on edge.

[Map 432 — Underveil Moon Market, two hours before midnight. You hand Nyx Calloway an oilskin envelope of Cogsworth's substation schematics with that exact calm, deferential nod.]
[portrait: NYX, smug] Well now — look who brought me Zenith's entire power grid tied in a neat little ribbon. And not even asking a cut?
[portrait: NYX, neutral] Tell me something, sweetheart: why did you tell my runner to avoid Lift Shaft Three before the warning bell even rang?
\pf[PLAYER,neutral] The counterweight cable frays on the third shift. Better your people use the west stair.
[portrait: NYX, sad] ...Strange. My own mechanics didn't catch that fray until ten minutes ago.
[name: Nyx Calloway] Funny how lucky you keep getting, ferry-kid. Almost like you're reading tomorrow's newspaper over my shoulder.
[You smile politely, turn down the smoke-lit alley, and drop Underveil's exact Hollow tunnel chart straight into Commander Marchetti's waiting courier box.]

[At midnight — Map 400 / 432 Midstair Crossing. Both cities ignite in the exact same minute! Thick black oil-smoke boils straight up Zenith's freight shafts while screeching Meridian Lattice drones rain blue sparks across Cogsworth's iron walkways!]
[Magnus Strade storms onto the steel catwalk with his pocket watch shattered in his palm; from the lower stairs leaps Nyx Calloway, velvet sleeves scorched and Umbreon snarling bright gold!]
[portrait: MAGNUS, angry] Stop right there! Your badge signature tripped substation four at eleven-forty-two — to the exact millisecond of a load-failover I didn't even enter into my logbook until this morning!
[name: Magnus] How did you know my turbine tolerances before I computed them?! You fed my entire city's grid straight to the Sump Barons!
[portrait: NYX, angry] Oh, don't flatter yourself, Strade — our polite little ferry-prodigy handed Voss's Directorate every secret safe-house tunnel beneath Underveil at the exact same hour!
[Nyx stops mid-snarl, squinting sharply through the smoke as you glance calmly up toward the third lantern tier — right half a second before lantern #3, then #4, then #5 burst cleanly in sequence!]
[portrait: NYX, shocked] ...Wait a second.
[name: Nyx Calloway] You didn't flinch when the fifth cable blew. You were counting them down in order before they popped.
[portrait: NYX, sad] You've walked down this burning street before, haven't you, sweetheart? Not in a dream — in your own boots, over and over until you learned every loose stone.
[portrait: MAGNUS, angry] Two cities burning, forty thousand workers choking in dark smoke, and you haven't even broken a sweat!
[name: Magnus] Directorate! Sump Barons! Forget each other for five bloody minutes — stop THAT trainer before nothing's left standing!

>>> GAUNTLET 3 — ZENITH-NADIR CROSSFIRE (:RG3_CROSSFIRE, 4 bouts, noBagItems)
    Bout 1/4: Meridian Directorate Strike Squad [MERIDIAN_DIRECTORATE, Drax, 96] (:FACTORY)
      [name: Officer Drax] Who gave Nadir our relay frequencies?! Pin that badge-holder down!
    Bout 2/4: Sump Baron Enforcers [SUMP_BARON, Mirella, 96] (Double, :CORROSIVE_MIRE)
      [name: Enforcer Mirella] Topsider set both halves on fire — bury 'em in the smoke!
    --- 50% HP/PP Checkpoint ---
    Bout 3/4: Warden Magnus Strade [LEADER_MAGNUS, Magnus, 1] (:FACTORY)
      [portrait: MAGNUS, angry] Statistical impossibility! You engineered a twin-city cascade while smiling over my tea!
    Bout 4/4: Warden Nyx Calloway [LEADER_NYX, Nyx, 1] (:NEW_MOON + INVERSE)
      [portrait: NYX, angry] Everything in the Moon Market has a price, sweetheart — and I'm collecting yours in blood right here!

[After clearing RG3_CROSSFIRE:]
[Magnus clutches his sparking steel wrist against the iron rail; Nyx wipes soot from her cheek, glaring up at you with cold, bitter clarity.]
[portrait: MAGNUS, sad] ...Zero remorse. Not even anger. Just arithmetic.
[portrait: NYX, sad] Four kingdoms cracked in four weeks... and you're still buttoning your collar like a polite Accord poster-child.
[Cogsworth and Underveil sink into dark industrial smog. Unlocks Underveil Black-Market Fence: pf_ruin_fence(:UNDERVEIL).]
```

---

## Chapter 17 Climax — HARD POINT OF NO RETURN (`Map 826`, Drowned Aurelia Sun Court)
*(Requirement for Tier 2 Lock: All 3 Act IV Gauntlets cleared + `>= 13` Ledger Game Overs including `>= 2` Act IV GOs, or full `23/23` Ledger unlock.)*
```
[Map 826 — Sun Court of Drowned Aurelia. Green sea-glass light pools across sunken marble. The Gilded King's throne stands behind the golden Keystone Cradle — its golden armrests clenched shut into fists because your Ledger remembers sitting in them once already.]
[Behind the throne, the vast mirror-wall does NOT reflect the drowned dome. It opens straight into AF 0 midsummer gold — banners frozen taut, Gilders hung mid-chant — where King Aurelius Aurel strolls down his own dais with bored, lounging grace to lean one gauntleted elbow against the inside of the glass.]
[On the wet marble outside the glass, Aurelian Voss drops to both knees in shock, his leather case clattering across the tile.]
[portrait: VOSS, crying] Three hundred years behind the glass... Your Majesty! House Aurel kept your notebooks — I built the Spire on your foundations!
[portrait: AURELIUS, deadpan] Stand up, shopkeeper. You're smearing salt-mud across my mirror.
[name: Gilded King Aurelius] You pitched a clerk's tower on my drowned roof and expect applause like a steward who pocketed the silverware during a fire.
[portrait: AURELIUS, smug] Look past your pathetic mourning-coat, Voss. Look at who actually walked into my court without bending a knee.
[His golden gaze locks directly onto your colorless chest scar — amusement sharpening into fierce, delighted recognition!]
[portrait: AURELIUS, happy] Ha! All those graves in the dark, and you wear your own corpses for a shadow!
[name: Gilded King Aurelius] Four kingdoms already burning behind that polite little Accord smile!
[portrait: AURELIUS, smug] Stand aside, Voss. You thought you hired a courier to carry your badge case through eighteen doors — you opened my treasury for a real arsonist!

[SFX: Hydraulic hiss! The far airlock shears wide open! Juno Hale and Kestrel Vane burst onto the marble soaking wet and breathless — Juno clutching a thick fistful of smoking Meridian Lattice logs and Cragholm winch transcripts!]
[portrait: JUNO, crying] \PN!! Stop — please tell me Rook's readout is glitched!!
[name: Juno Hale] Cragholm's lift winches... Gravenmoor's Sanctum Bell... Cogsworth's substation leak... the Underveil safe-house map...
[Juno's hands shake so hard the wet pages scatter across the tile. Suddenly her eyes widen in horrified realization as old memories snap into place!]
[portrait: JUNO, shocked] Wait... back in Mirefen, when you grabbed my sleeve before that rotten boardwalk plank even creaked...
[portrait: JUNO, crying] And on Lake Rime, when you knew which frost-crack broke before Anja's sensors chimed...
[name: Juno Hale] Those weren't lucky guesses! And those logs ALL carry your exact badge-case cipher! You were NEVER trying to save Velmora with us!
[Kestrel steps directly in front of Juno, bare hand white-knuckled on Aegislash's Poké Ball — his voice trembling with cold, sick recognition.]
[portrait: KESTREL, angry] I knew there was something wrong behind that quiet smile back in Ebbmouth!
[name: Kestrel Vane] I lived in the dark for ten years, \PN — hating every crown, every Warden, every lie in Velmora.
[portrait: KESTREL, sad] And you smiled politely, shook my hand, walked right past me — and kept walking straight down into the bottom of it!
[portrait: KESTREL, angry] Drop whatever game you're playing with that ghost in the glass and walk back through that airlock with us RIGHT NOW! Last chance!

CHOICE (HARD POINT OF NO RETURN):
  > Drop the Mask — Break All Seven Crowns.     (pf_choose(:ruin_act5_choice, :drop_mask); Prismfall.start_ruin_route -> S193=true)
  > Kneel to Gilded King Aurelius.              (Prismfall.game_over(:GO_R_KNEEL))
  > Turn back to the Main Route.                (pf_choose(:ruin_act5_choice, :turn_back))

[If Kneel to Gilded King Aurelius:]
  [portrait: AURELIUS, happy] Good. You see how effortless peace is when things return to their rightful owner?
  [Golden banners burst through the mirror; the Gilded Chain closes calmly around your ribs.]
  Script: Prismfall.game_over(:GO_R_KNEEL)
[If Turn back to the Main Route:]
  [portrait: KESTREL, sad] ...Took you long enough. Come on — let's get out of here before the water rises.
[If Drop the Mask:]
[For the first time since Lucent's Fault, the polite smile vanishes cleanly off your face. You reach up, unclip the Accord's silver lapel pin from your coat, and drop it onto the flooded marble. It chimes once — thin and cold — and sinks beneath the dark water.]
\pf[PLAYER,angry] Patch one crown and two others bleed to pay for it. I've already seen where your polite roads end. All seven fall together.
[Title screen locks permanently to title_ruin.png. Quest Log cracks open: "SEVEN CROWNS, ZERO LIGHT".]
[portrait: JUNO, crying] ...No. No, I won't let you turn Elowen into Cragholm!
[portrait: JUNO, angry] Then I'll meet you beneath Gloamwood's roots, \PN — and I won't hold back a single petal!
[portrait: KESTREL, angry] Run ahead to Crownhaven, then, hollow thing! Every Warden still drawing breath will be waiting for you at the Eighteen Gates!
[Behind the mirror, Gilded King Aurelius throws his head back in a bright, terrible laugh that rattles every golden lamp in the Sun Court.]
[portrait: AURELIUS, happy] Magnificent! Now THAT is a face worth crowning! Bring all seven broken crowns to the Ring, mongrel — let's watch the curtain fall!
```
