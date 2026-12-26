# Script: Ruin Route Act V — "Seven Crowns, Zero Light" (Chapters 18–21 & Ruin Post-Game, `S193 RUIN_ROUTE_ACTIVE`)

> **SUPERSEDED (2026-12-26).** This is the story before the December reboot: do not build, cite or review from it. The built story is `story/50` to `70_REBOOT_SCRIPT_*.md`; the story that ships is v8 (`CANON.md` section 3). See `CANON.md` at the repository root.

> **Production script** for **Full Act V Ruin Route ("Seven Crowns, Zero Light")**, Phase 2 of the LIVE & PLAYABLE Ruin Route (`story/12_RUIN_ROUTE.md`, 2026-12-10 Story Buff-Up).
> **World State:** The Festival of Champions is **CANCELLED**. Martial law locks Crownhaven; standard Accord Poké Marts double their prices (`2x` hostile markup) while Black-Market Fences open (`pf_ruin_fence(:CROWNHAVEN)`). Dynamic Ruin screen tones darken every kingdom as its crown falls.
> **Four Climax Gauntlets:** `:RG4_GLOAMWOOD` (Ch18), `:RG5_GLASS_DUNES` (Ch19), `:RG6_EIGHTEEN_GATES` (Ch20), `:RG7_FINAL_CROWN` (Ch21) + Ruin Post-Game Superboss `:RUIN_CT_VEIL_REMNANT`.
> **100% Pokémon-Native:** Strictly Pokémon, Plates, Imprints, Synchro-Collars, Lattice relays, and Legendary awakenings — zero Earth firearms.

## Conventions
- **Zero Narration Boxes:** All action, staging, camera beats, and Pokémon cries live strictly in `[bracketed stage directions]`, never printed as prose narration boxes.

---

## Chapter 18 (Ruin) — Elowen: The Dying Fairy Tale (`Map 440` & `Map 443`)
```
[Map 440 — Gloaming Duskwood outer verge. Cold grey ash sifts through eternal twilight where golden lantern-moths used to drift. After snuffing the perimeter dusk-lanterns (Contract :RUIN_CT_MOTH_ASH), the living briar-walls lie blackened and withered underfoot.]
[Beside the evacuated dusk-garden gate stands eighty-two-year-old Queen Maelis Thorne with one pale hand resting on a dying rose-thorn, refusing to board the last Saltmere carriage.]
[portrait: MAELIS, neutral] Do not waste a breath pretending to bow, child. I have ruled Elowen sixty years; I recognize a winter blight when it wears boots.
[name: Queen Maelis] My son Caedmon fled south to beg Meridian for shelter. Let him run. The wood is sovereign — and somebody stays to see the last wagon clear the bridge.
[portrait: MAELIS, angry] Captain Rowe! Keep every eye on those roots — give the townsfolk ten more minutes!
[name: Thornguard Captain] Hold the arch! Queen Maelis evacuated the children east to Saltmere — nobody passes this root-line alive!
[name: Thornguard Captain] We heard what you did to Cragholm and Gravenmoor! You aren't touching the Great Tree!

[Map 443 — Great Tree Roots. Standing shoulder-to-shoulder across the ash-dusted moss wait Elowen's last defenders: bruised Thornguard Captain Rowe, Tamsin Loom clutching her grandmother's torn moth-shawl beside Scizor, Juno Hale with Aunt Elin's Ever-Bloom wreath dry and crumbling at her temples beside Tsareena "Sweetpea" and a fiercely bristling Ogerpon, and barefoot Celestine Aubade.]

[portrait: TAMSIN, crying] Stop! Don't come one step nearer the roots!
[portrait: TAMSIN, angry] You sat in my loomhouse in Briarwick! You watched me cry over my grandmother's village, shook my hand, and kept my Meridian debt-ledger folded neatly in your pocket just so you could pull Elowen's whole thread apart right here!
[name: Tamsin Loom] Even Rook didn't believe it when Zenith's grid went dead — my looms are ice-cold, my weavers are fleeing into the mud, and you haven't even got ash on your cuffs!
[portrait: TAMSIN, sad] Granny told me moths fly straight into the flame because they think it's the moon. We trusted you like morning light, \PN.

[Juno steps out in front of Tamsin, fists shaking white beside Tsareena "Sweetpea". Between Juno and your boots plants OGERPON — slamming its mossy ivy cudgel hard into the dirt with a low, furious rattle, three centuries of memory blazing behind its teal mask!]
[portrait: JUNO, crying] \PN... please, just stop walking and look at me for one second!
[name: Juno Hale] We walked off Ferrow's foggy dock together! Sweetpea was five inches tall hiding in my hair! You ate salt-caramel with me on Saltmere's wall and promised we'd bring Aunt Elin home!
[portrait: JUNO, angry] Look at Ogerpon! It knows what a smiling thief looks like — it waited three hundred years in the dark because humans shook its hand right before they stole its masks!
[portrait: JUNO, crying] Look straight in my eyes and tell me NONE of our road was real!
\pf[PLAYER,neutral] It was real, Juno. That's why I won't leave you trapped under a Plate that turns your aunt into wood and calls it a miracle.
[portrait: JUNO, shocked] ...You're out of your mind! You buried Cragholm's miners! You tore open Gravenmoor's graves!
[name: Juno Hale] That isn't freeing anyone — that's just turning everything we loved into grey dust!

[Celestine Aubade lays one slender bare hand gently across Juno's shaking shoulder. Her voice keeps its quiet musical cadence, drained of every drop of playful warmth.]
[portrait: CELESTINE, sad] Hush, Juno. Do not ask a question whose answer will break your heart twice.
[name: Celestine Aubade] Remember what Gloaming made of my tongue, hollow walker: I cannot tell a single lie.
[portrait: CELESTINE, neutral] So hear the unadorned truth under this dying tree: my knees are trembling, my lantern-moths are choking on grey dust, and I know we will lose to you tonight.
[name: Celestine Aubade] Every fairy tale ends eventually — even the ones we sang for three hundred years.
[portrait: CELESTINE, angry] And we will STILL stand between you and these roots until our very last partner Pokémon cannot rise! Thornguard — hold the wood!

>>> GAUNTLET 4 — THE DYING FAIRY TALE (:RG4_GLOAMWOOD, 4 bouts, noBagItems)
    Bout 1/4: Thornguard Phalanx [THORNGUARD, Rowe, 96] (Double, :SILKWOOD)
      [name: Captain Rowe] For Queen Maelis! For Elowen! Do not give that ghost an inch!
    Bout 2/4: Warden Tamsin Loom [LEADER_TAMSIN, Tamsin, 96] (Mega Scizor, :SILKWOOD)
      [portrait: TAMSIN, angry] I'm not the scared girl from Briarwick anymore — Scizor, cut their path in two!
    --- 50% HP/PP Checkpoint ---
    Bout 3/4: Juno Hale & Ogerpon [RIVAL_JUNO, Juno, 96] (Ogerpon + Mega Venusaur / Tsareena, :FLOWER_GARDEN -> :WASTELAND)
      [portrait: JUNO, crying] I never wanted to fight you like this, \PN! Sweetpea, Ogerpon — please, stop them!
      [When Tsareena "Sweetpea" collapses across the ash-choked petals, Juno drops to her knees sobbing while Ogerpon steps fiercely forward to shield her!]
      [bubble: JUNO, crying] "Sweetpea — no! Remember Hale's Bramble?! Please remember who you WERE!"
    Bout 4/4: Warden Celestine Aubade [LEADER_CELESTINE, Celestine, 1] (Mimikyu Z-Move, :FAIRY_TALE + INVERSE)
      [portrait: CELESTINE, sad] Not chained, not bought, not given back — only broken. Dance with my little ghost one last time, hollow one.

[After clearing RG4_GLOAMWOOD:]
[Mimikyu's torn yellow rag flutters softly across dead moss as Celestine sinks quietly onto the scorched roots. Juno kneels beside exhausted Ogerpon, clutching the last grey petals of her wilted wreath.]
[portrait: TAMSIN, sad] ...We couldn't hold it. The looms... the whole forest...
[portrait: JUNO, crying] ...I really, truly thought we were going to save Velmora together, \PN.
[portrait: CELESTINE, sad] Go on, walker of empty roads. Walk out of my wood. Nothing left here can lie to you anyway.
[The last lantern-moths crumble into silent grey ash. Elowen's Evergreen Crown falls — 5 of 7 outer crowns broken.]
```

---

## Chapter 19 (Ruin) — Ashkaar & Isenmar: Dry Tide Collision (`Map 460` & `Map 926`)
```
[Map 460 & Map 926 — Wyrmrest Citadel & The Glass Dunes. Zero armistice. Zero mercy. After planting forged Isenmar hydro-charts inside Dominar Hrothgar's tent and forged Ashkaar fire-seals inside Thane Eirik's glacier camp (Contract :RUIN_CT_FORGED_DISPATCH), both full Pokémon hosts collide head-on across Ossaria's dunes.]
[Crimson Bleed rips the sky open overhead as Reshiram's roaring Blue Flare slams head-on into Primal Kyogre's surging Origin Pulse, turning miles of flooded desert into jagged, razor-bright crimson glass!]
[Across the burning sand, Dominar Hrothgar's Hydreigon banks sharply past Thane Eirik's battered glacier-sledge while Anja Sorrel screams through the boiling fog!]
[portrait: HROTHGAR, angry] Eirik! You swore no northern horn would strike Siege Camp before dawn!
[name: Thane Eirik] I didn't! Your own Ashkaar seal burned my western supply-sleds at midnight!
[portrait: ANJA, shocked] Wait — stop both horns! Look at the wax on both letters — neither of you wrote them!

[High on the glass ridge above both bleeding vanguards, you stand completely still — your Void-Glass scar quietly drinking the stray Plate discharge from both titans until a furious shout cuts straight through the steam below!]

[name: Ashkaar Officer Bram] Hold the eastern fire-wing! Who's standing up on that cliff—?!
[name: Isenmar Officer Soren] That's not an Ashkaar scout! Their badge case is bleeding violet light!
[portrait: MARISOL, shocked] Hold the frost-horns! Gyarados, hold! Everybody look up at the eastern ridge!
[Through the boiling steam, Marisol Reyes and Sigrun Ashfall freeze mid-clash — Mega Salamence and Gyarados snarling ten feet apart as both Wardens stare straight up at your silhouette calmly standing over their dying lines!]
[portrait: SIGRUN, shocked] ...Wait. Look at the wax cipher on the scout's dispatch bag!
[portrait: SIGRUN, angry] The Unimprinted! That hydro-chart in my father's pavilion wasn't from Thane Eirik — YOU forged both dispatches and drove our armies straight into each other's teeth!
[portrait: SIGRUN, sad] Back in Wyrmscar Rift, you stood over Ashkaar's white fire and swore you'd end it all — and the brazier didn't burn you because you meant every cold word!
[portrait: MARISOL, angry] My Ebbmouth sailors are bleeding out on glass sand, Teo's dock-folk are starving, and you're standing up on a hill harvesting the smoke?!
[name: Marisol Reyes] You shook my hand on Mill Quay! You listened to our coastal shanties and planned how to drown us in the desert!
[portrait: SIGRUN, angry] Drop your frost-wall, Marisol — your Thane isn't the enemy today! The real arsonist is standing twenty feet above both our heads!
[portrait: MARISOL, angry] Three hundred years of blood feud between dragonhide and salt-ice — and it took one quiet fifteen-year-old to put Ashkaar and Isenmar on the exact same line!
[Mega Salamence and Gyarados wheel sharply together, roaring straight up the glass ridge as Isenmar and Ashkaar vanguards close ranks behind their two Wardens!]
[portrait: SIGRUN, neutral] All wings! All glacier-sledges! Forget the border — bring that hollow little monster down!

>>> GAUNTLET 5 — DRY TIDE COLLISION (:RG5_GLASS_DUNES, 4 bouts, noBagItems)
    Bout 1/4: Ashkaar Pyre Vanguard [ASHKAAR_OFFICER, Bram, 96] (:VOLCANIC)
      [name: Officer Bram] You tricked the Dominar into bleeding his own riders! Taste Ashkaar fire!
    Bout 2/4: Isenmar Frost Wall [ISENMAR_OFFICER, Soren, 96] (:FROZEN_LAKE)
      [name: Officer Soren] For Ebbmouth and Rimeholt — freeze the traitor to the glass!
    --- 50% HP/PP Checkpoint ---
    Bout 3/4: Sigrun & Marisol Emergency Alliance (DOUBLE WARDEN BOSS: [LEADER_SIGRUN, 1] + [LEADER_MARISOL, 96] on :GLASS_DUNES!)
      [portrait: SIGRUN, angry] Watch my left wing, Marisol — don't let them shift the field!
      [portrait: MARISOL, angry] Right beside you, dragon-lord! Gyarados, Mega Salamence — sweep that ridge clean!
      [bubble: SIGRUN, angry] "My father's riders are dying behind us — I won't fall here!"
    --- 50% HP/PP Checkpoint ---
    [Even as Sigrun and Marisol stagger back, the unchecked collision overhead tears wide open — Primal Kyogre and crimson Bleed thunder straight onto your boots!]
    [portrait: ANJA, crying] Pull the wounded back! That's not water anymore — it's pure Bleed!
    Bout 4/4: Dual-Legend Bleed Clash (:KYOGRE_GLASS_DUNES, 3 Bars, :BLEED)

[After clearing RG5_GLASS_DUNES:]
[Marisol catches a staggering Sigrun by her scorched dragonhide shoulder as jagged red mist sweeps across the broken dunes.]
[portrait: MARISOL, sad] Sigrun... even fighting side by side with two whole kingdoms behind us, we couldn't hold the tide...
[portrait: SIGRUN, angry] Don't apologize to me, sailor. We gave everything we had on that glass.
[name: Sigrun Ashfall] Look north toward Crownhaven — Kaito, Dorian, and Kestrel are still standing at the Eighteen Gates. Pray they hold!
[The Glass Dunes shimmer under permanent crimson Bleed. Both Ashkaar and Isenmar break — 7 of 7 outer crowns fallen.]
```

---

## Chapter 20 (Ruin) — Crownhaven: Siege of the Eighteen Gates (`Map 482` & `Map 483`)
```
[Outer Pilgrim Road Barricade — dusk. Before Basilica Close, Professor Imelda Larch steps straight out from behind an overturned timber wagon, clutching her dark, useless 11-lamp Engine board to her coat, eyes red and stunned.]
[portrait: LARCH, sad] Stop right there, \PN. Don't walk past me like I'm a stranger.
[name: Larch] Ten months ago, your mother's last letter begged me to keep you warm, hand you a foreign Starter, and give you one ordinary summer away from crowns and chains.
[portrait: LARCH, crying] Look at your coat! Seven kingdoms behind you in smoke — and you still carry Ines's silver tuning-fork in your pocket?!
[portrait: LARCH, angry] What did Velmora break inside you, child?! Talk to me!
\pf[PLAYER,neutral] You told me in Ferrow's Landing that nobody gets to fix an old cage by painting the bars, Professor. I'm taking the bars down.
[portrait: LARCH, sad] ...No. That isn't my student talking. That's a graveyard wearing my student's face.
[Rook Calder catches Larch gently by the elbow from behind the barricade while Dr. Corvin Mott guides shivering refugees through the side gate.]
[portrait: ROOK, sad] Back up, Professor — don't try to talk to them. I watched Lumen go black when they leaked the grid. They're done listening.
[portrait: CORVIN, angry] Keep moving, everyone — inside the nave! And you, Unimprinted: Wenlow died shielding a child from people who called collateral damage "necessary." You're no better than Voss!

[Map 482 — Basilica Close at Midnight. Crownhaven sits under bruised violet martial twilight. Zero Festival silk banners. Zero cheering pavilions. Refugees pack inside the Basilica nave while Dorian Pell insists on staging one defiant final Night of Masques under smoking torches.]
[portrait: DORIAN, neutral] Even if the sky falls before dawn, darling, somebody in Crownhaven tells the truth one last time!
[Halfway through Act II, every torch flares metallic gold! Behind the actor's shoulder, Dorian's tall dressing-room mirror opens straight onto AF 0's frozen Sun Court — and Gilded King Aurelius lounges forward against the inside of the glass!]
[portrait: DORIAN, shocked] ...That isn't a lighting cue! Drop the curtain — somebody cut the ropes!
[portrait: AURELIUS, smug] Passable velvet, playwright — though you play my laugh far too humbly.
[name: Gilded King Aurelius] When the sky shattered over Aurelia, I did not weep. I applauded.
[His golden gaze slides past the frozen Wardguard straight onto your silent silhouette in the front row.]
[portrait: AURELIUS, happy] Seven crowns already in the dust, hollow one! Clear the tired caretaker off my Ring tomorrow — and try not to bore me when the curtain rises for real!
[SFX: SNAP! Every torch explodes into darkness; the mirror freezes with one golden hairline crack shaped like a crown.]
[portrait: DORIAN, panic] ...Thirty years in the theatre, and I've never received a critique from the title character.

[Map 483 — Dawn at the Eighteen Gates. Blocking the massive limestone stairs stand the last surviving heroes of Velmora — Crownhaven's Wardguard vanguard, Dorian Pell without velvet cloak or silver cane beside Meloetta humming a fierce minor-key dirge, Kaito Ren ripping off his white knuckle-wraps beside an unrestrained Mega Lucario, Odessa Gale and Brann Holloway guarding the evacuation stairs behind them, and inside the inner sanctuary arch... KESTREL VANE!]

[portrait: ODESSA, angry] Last Corviknight lift's airborne, Kaito — get the remaining families through the Basilica vault!
[portrait: BRANN, sad] Valen's inside that Ring all alone, kids... hold these stairs as long as our legs stay under us!

[portrait: DORIAN, angry] No curtain drops on my city while I still have a voice, darling!
[name: Dorian Pell] Better to take my final bow standing on my own boards than kneel inside your empty silence! Meloetta — play them off the stage!

[Kaito Ren steps straight out onto the flagstones beside his full Act I heavyweight titans — Machamp, Conkeldurr, Hawlucha, Mienshao, veteran Sawk, and blazing-eyed Mega Lucario! Zero Veteran-Swap recalls!]
[portrait: KAITO, angry] Remember Elowen Coast, kid?! Zero seals! I put my veterans away so you could learn to stand upright!
[portrait: KAITO, sad] My little Riolu pressed its nose against your scar and heard pure silence — and I was fool enough to think silence meant peace!
[portrait: KAITO, angry] It wasn't peace! It was an empty room waiting to burn! After Marrowgate, I swore I'd never close another gate on the innocent — so I'm closing THIS one on YOU! Face my real team!

[Behind them, stepping calmly out of the inner stone arch of the Eighteen Gates, stands KESTREL VANE — wearing the crisp white-and-gold ACCORD CLOAK he spent ten months mocking! His left wrist is completely bare — zero Meridian Gauntlet, only pale scars. On his right finger gleams Morwen's Keystone Ring!]
[SFX: PURE BLINDING GOLD CHIME! Floating smoothly down beside Kestrel's bare hand glides AEGISLASH ("Morwen") — and without a single flinch, without a trace of doubt, its royal hilt settles squarely and willingly into Kestrel's bare palm AGAINST YOU! The blade that tested his soul across the whole continent has finally judged HIM its true knight!]
[if bond(:KESTREL) >= 6]
  [Kestrel's eyes shine wet behind his unyielding stance, voice breaking open with raw, unforgettable heartbreak.]
  [portrait: KESTREL, crying] Look at my bare hand, \PN! Look at Aegislash!
  [name: Kestrel Vane] Ten months I chased Mum's blade begging it to trust me — and the day it finally accepts my hand is the day I have to point it at YOU!
  [portrait: KESTREL, angry] You pulled me out of the dark — and walked straight into the bottom of it!
  [portrait: KESTREL, crying] My mother threw away her name, her seat, and her life on these exact stones so five-year-old you could grow up under an open sky!
  [name: Kestrel Vane] Juno is bleeding in Gloamwood! Bastian's mines are ash! Every friend who ever gave you a coat, a meal, or a shelter is lying in the rubble behind your boots!
  [portrait: KESTREL, neutral] Mum wrote me one rule in her final letter: "Be the kind of Vane that's nearest when it matters."
  [portrait: KESTREL, angry] If being nearest means standing between my broken home and the only real friend I ever had — then I'm nearest! Draw your Poké Balls, \PN!
[else]
  [Kestrel lowers Aegislash's gleaming edge squarely across the limestone threshold, eyes hard as winter slate.]
  [portrait: KESTREL, angry] Seven crowns shattered behind you, \PN. Seven cities choking on your "freedom."
  [name: Kestrel Vane] Even my mother's blade knows who the real monster in this hallway is!
  [portrait: KESTREL, neutral] You pulled me out of the dark — and walked straight into the bottom of it!
  [portrait: KESTREL, angry] If nobody else in Velmora is left standing to bar this gate — then I'm the last knight left. Come through me!

>>> GAUNTLET 6 — THE GATE OF HEROES (:RG6_EIGHTEEN_GATES, 4 bouts, noBagItems)
    Bout 1/4: Crownhaven Wardguard Line [WARDGUARD, Vanguard, 96] (Double, :COLOSSEUM)
      [name: Wardguard Vanguard] Hold the Eighteen Gates! The refugees are still inside the Basilica!
    Bout 2/4: Pageant Master Dorian [LEADER_DORIAN, Dorian, 96] (Meloetta + Mega Lopunny, :GRAND_STAGE Stage 3!)
      [portrait: DORIAN, angry] Lights up, darling! Witness the last honest show in Velmora!
    --- 50% HP/PP Checkpoint ---
    Bout 3/4: Veteran Kaito [LEADER_KAITO, Kaito, 96] (Unrestrained Mega Lucario, :COLOSSEUM)
      [portrait: KAITO, angry] Stand up, Lucario — break that cold silence in two!
    --- 50% HP/PP Checkpoint ---
    Bout 4/4: Kestrel Vane — Hero's Last Stand [RIVAL_KESTREL, Kestrel, 96] (Aegislash + Mega Salamence + Dragonium Z, :PRISM_ARENA)
      [bubble: KESTREL, angry] "I won't let you burn what Mum died to buy! Aegislash — hold the Gate!"
      [bubble: KESTREL, crying] "Even if I have to drag you back out of that Ledger myself — I won't move!"
    # Note: Upgrades into the ALL Lv 100 Secret Act 5 Dual-Timeline Memory Gauntlet (route: :ruin, FORCED SET MODE, :ECLIPSE_FINALIS —
    #   Original Battle - Kestrel Unbound BGM, Stage 1A/1C/1E Poké Ball throws, 4 textless live-frame Present/Past K1 [1,3,5]/[2,4,6]
    #   conversions, 2-Plate Sakuga Adv Anim 1 -> Shatter CG -> 2-Plate Sakuga Adv Anim 2 -> REAL Retriggered Unbound Blade VS Cut-In
    #   + the same Battle - Kestrel Unbound BGM, Phase 2 6v6 SINGLES All-Mega+Boost+6-Z Overdrive, AND Seamless "Morwen Returns" ->
    #   3-Shield Custom Eclipse Sovereign Aegislash "Morwen" Finale + Mood - Kestrel Dawn post-battle) when undefeated K1–K7 + K1 6v6 win,
    #   awarding sole :LIFEORB before RG7_FINAL_CROWN!

[After clearing RG6_EIGHTEEN_GATES:]
[Aegislash hovers gently over Kestrel's fallen knee, ringing one soft, grieving chord before folding into its Poké Ball. Kestrel presses his bleeding bare palm flat against the limestone threshold, refusing to let his forehead touch the floor.]
[portrait: KESTREL, sad] ...I swore on Mum's grave I wouldn't let you fall alone into that dark.
[name: Kestrel Vane] Forgive me, Velmora... I wasn't strong enough to save them from themselves...
[Slowly, with a hollow bronze groan, the Eighteen Gates swing wide into absolute silence. Straight ahead waits the shadowed Temple-Arena.]
```

---

## Chapter 21 (Ruin) — Throne of Zero Light (`Map 491`, Temple-Arena Altar Stage)
```
[Map 491 — Temple-Arena Inner Arch. Standing pale in the dark hallway stands Provost Ilsa Marr — her thick earmuffs dangling shattered from her fingers as her Hatterene backs violently away from your shadow!]
[portrait: ILSA, shocked] ...Stay back. Don't come within ten feet of my father's floor.
[portrait: ILSA, crying] I spent fifteen years terrified of hearing angry thoughts — and tonight I pulled my earmuffs off to listen to you.
[name: Ilsa Marr] Do you know what's inside your head, \PN?! Not hatred. Not grief. Just broken clocks, drowned ferries, and dates carved on your own headstones!
[portrait: ILSA, sad] Go on, then. Break the last lock. Nobody alive can hear you anymore anyway.

[Center of the Temple-Arena. Forty thousand empty seats echo in dead silence beneath eighteen cracked, shrieking Plate pylons. Standing completely alone inside the Concordance Ring waits Sovereign Valen Corrigan — crystal already encasing his entire left shoulder and creeping across his jaw, cracked Crown sitting crooked on his silver hair.]
[portrait: VALEN, sad] Seven kingdoms in ash... my daughter weeping in the hallway... Kaito, Dorian, and Morwen's boy beaten into the dust outside my door...
[name: Sovereign Valen] Every tyrant I ever read about in Maren's archives wanted to sit on my throne and wear my Crown.
[portrait: VALEN, neutral] Look at your empty eyes, \PN. You don't even want the seat. You just want the whole floor swept clean.
[portrait: VALEN, angry] Zygarde — one final line! If this child wants my Crown, let them pry it out of my crystal fingers!

[STAGE 1 CLEARED: Sovereign Valen falls quietly to both knees as Zygarde dissolves into pale sparks. The Sovereign's Crown drops off his brow, rings twice across the stone, and stops beside your boot.]
[portrait: VALEN, sad] ...Thirty years holding the door... and I never saw who was walking through it...

[You lift the cold Crown yourself. Instantly, all eighteen Arbiter pylons roar awake — NOT in Meridian blue, but blinding AF 0 AUREATE GOLD!]
[Every crystal panel encircling the arena flashes into an AF 0 mirror! Glass shatters in reverse like ascending bronze bells — and out of the central mirror-pylon strides GILDED KING AURELIUS in black-and-gold armor, trailing eighteen links of humming golden chain!]

[Aurelian Voss stumbles forward out of the dark gallery in his sparking brass harness, arms flung wide in breathless reverence.]
[portrait: VOSS, happy] Your Majesty! Look at the eighteen pylons House Aurel built for your return! Pure current — the god will have nowhere left to—
[King Aurelius doesn't even break stride. He taps Voss's brass conduit with one gilded knuckle — a hollow, tinny clink — and laughs dry as salt.]
[portrait: AURELIUS, deadpan] Three hundred years, and this shopkeeper's harness is what my bloodline calls ambition?
[portrait: AURELIUS, smug] They named you "Aurelian" for me — a copper coin stamped with a sovereign's face. Know your place, mongrel.
[With one lazy flick of his gauntlet, Aurelius catches Voss's steel harness collar and flings Meridian's CEO twenty feet across the flagstones into the humming outer perimeter!]
[portrait: VOSS, panic] No — Your Majesty, I'm your heir—!
[portrait: AURELIUS, deadpan] A king has no heirs while he is standing in the room.
[Pinned sparking against the burning golden pylon, Aurelian Voss stares wildly across the floor at your unblinking eyes as realization finally hits him.]
[portrait: VOSS, shocked] ...You never worked for me... you never even worked for him!
[portrait: VOSS, crying] Twenty-five years of notebooks — and you just used my Engine to crack the whole world in half!

[Aurelius turns smoothly away from Voss, resting his golden eyes squarely on you with lounging, dangerous delight.]
[portrait: AURELIUS, happy] Bravo, hollow one! You broke all seven of their little painted cages without breaking a sweat — a finer errand than any servant I left under the sea!
[portrait: AURELIUS, smug] Every Plate, every throne, every worthy specimen in this continent was in my treasury before your grandparents learned to breathe.
[name: Gilded King Aurelius] Now decide your curtain call: step aside, accept my Mirror Pact, and share eternal golden stillness — or dare draw your Poké Balls against even the Original King!

CHOICE:
  > Zero Light: Refuse Even Aurelius & Shatter All 18 Plates.   (pf_choose(:ruin_walk, :me) -> END_UNMAKING)
  > The Gilded Throne: Accept Aurelius's Mirror Pact.           (pf_choose(:ruin_walk, :reflection) -> END_REFLECTION)

[If Zero Light (:me):]
[You toss Valen's Sovereign Crown casually aside onto the flagstones, where it rings once and lies still, and raise your hand straight toward King Aurelius.]
\pf[PLAYER,angry] You're just the oldest cage in the room, Aurelius. Every crown falls tonight — yours too.
[For one heartbeat, the Gilded King's eyebrows lift in pure startled delight — then he throws back his head in a roaring laugh that cracks the upper skylights! He drops the word "mongrel" for good.]
[portrait: AURELIUS, happy] HA! Not a shred of awe! Not a whisper of kneeling!
[name: Gilded King Aurelius] Three hundred years drowned in salt, and at last someone walks into my court worthy of the Chain! Come — let us see whether your emptiness can break both a King AND a God!

>>> GAUNTLET 7 — THRONE OF ZERO LIGHT (:RG7_FINAL_CROWN, 3-Stage Climax, noBagItems)
    Stage 1/3: Broken Sovereign Valen [CHAMPION_VALEN, Valen, 1] (Lv 96-100, :PRISM_ARENA)
    --- Full Heal Checkpoint ---
    Stage 2/3: Gilded King Aurelius [GILDED_AURELIUS, Aurelius, 0] (Lv 97-100, :PRISM_ARENA + INVERSE — skipped if :reflection)
      [On defeat — Aurelius laughs through golden cracks, bowing his proud head one fraction of an inch:]
      [portrait: AURELIUS, smug] ...Well struck. My treasury has never known a cleaner thief. Go break the sky, then.
    --- 50% HP/PP Checkpoint ---
    [Overhead, inverted violet sky splits wide open! JUDGMENT ARCEUS descends in burning white wrath beside Distorted Giratina Origin!]
    [name: Arceus] Little light... what have you done to the eighteen roads I watched you walk?
    [name: Arceus] You did not carry my heart home. You turned my silence into a blade. Then stand before Judgment!
    Stage 3/3: Judgment Arceus (:ARCEUS_JUDGMENT, 7-Bar Boss w/ Giratina Origin partner on :INVERSE)
      [Bar 4 Break — inverted light fractures across the caldera:]
      [name: Arceus] Look behind you, walker! Every hand you broke reached out to steady you first!
      [name: Arceus] Even Giratina's reverse trembles at how cleanly you cut every root!
      [Bar 7 Break — final Judgment ring cracking white:]
      [name: Arceus] ...So be it. If you will accept neither crown nor gift, then walk alone beneath an empty heaven!
```

---

## The Two Ruin Ending Epilogues

### Ending R-B (`END_UNMAKING`) — *"Zero Light / The Unimprinted World"* (Refuse Even Aurelius)
```
[Judgment Arceus's seventh bar shatters with a sound like a cathedral roof collapsing into open air! All eighteen Plates burst simultaneously — NOT rising skyward, NOT returning home, simply dissolving into silent, colorless, falling snow!]
[Across every corner of Velmora — Ferrow's Landing, Cragholm's scorched quarries, Gloaming's grey ashes, Rimeholt's broken harbor, Crownhaven's fractured caldera — every single Imprint tint drains cleanly out of every human chest and every stone foundation.]
[No more gold-tinted Zenith lords. No more slate-tinted Sump miners. No more chained god hovering above the Concordance Ring. Just plain, scorched, terrifyingly equal earth.]
[Beside the shattered arena rim, bruised Kestrel Vane helps a tear-streaked Juno Hale carefully to her feet. Neither reaches for another Poké Ball. Both stare up at the blank, colorless sky.]
[portrait: JUNO, sad] ...Look at my hands, Kestrel. No green tint. No Ever-Bloom. Nobody in Velmora is born colored by a Plate anymore.
[name: Juno Hale] ...We're actually free.
[portrait: KESTREL, neutral] Look down at the smoke rising from seven kingdoms, Juno. Look at every friend we buried on the way up those stairs.
[portrait: KESTREL, sad] Look at what that freedom cost.
[Far below at the broken stadium stair, Professor Larch lowers her dark 11-lamp board into the ash, speaking softly to nobody.]
[portrait: LARCH, sad] ...Your mother wanted one of us to have an ordinary life, child. I don't think she meant it like this.
[Down at Ferrow's darkened pier, Captain Edda unties the Dovetail's mooring rope under plain grey drizzle without looking back up the hill.]
[portrait: EDDA, sad] ...Goodbye, sprog. Sail wherever you're going — just don't bring that cold air back aboard my boat.
[Together Juno and Kestrel stare across the ash-covered flagstones straight at your silent back — unable to deny the raw freedom you tore out of heaven, and utterly unable to forgive the hands that burned seven kingdoms to buy it.]
[You turn away from the empty broken throne and walk calmly down the Eighteen Gates completely alone. No crown. No friends. No Imprint. Zero Light.]
```

### Ending R-A (`END_REFLECTION`) — *"The Gilded Throne"* (Accept Aurelius's Mirror Pact)
```
[Judgment Arceus falls beneath the split inverted sky. Instantly, every cracked golden pylon snaps cleanly back together in flawless AF 0 symmetry!]
[A vast, silent dome of shimmering sea-glass seals Crownhaven's entire horizon. No armies bleed across Ossaria's dunes. No miners shout in Cragholm's shafts. No winter storm breaks over Rimeholt's lake. Nothing moves. Nothing changes. Nothing hurts ever again.]
[portrait: AURELIUS, smug] Listen closely. Perfect, gilded silence. Not a single mongrel raising an angry hand against his neighbor across all seven realms.
[Stepping calmly out of your own cast shadow onto the gleaming throne steps YOUR REFLECTION — smiling the exact polite twelve-badge smile you wore through Act IV.]
[portrait: REFLECTION, neutral] Peace — at last.
[The golden mirror seals shut with a soft chime. And trapped peacefully inside the gleaming glass, looking back out across a frozen golden continent from behind your own smiling face, stands you.]
```

---

## Ruin Post-Game Exclusive (`Map 483`, `S265 RUIN_WORLD`) — `:RUIN_CT_VEIL_REMNANT`
```
[Because PG_ARCEUS is permanently sealed on Ruin saves — you broke the Ring, so you live inside the silent world you built — your own Shadow Reflection waits motionless beside Crownhaven's cracked Basilica mirror alongside Distorted Giratina Origin.]
[portrait: REFLECTION, smug] One loose glass edge left in the whole continent, empty one.
[name: Reflection] Nobody else in Velmora is strong enough to stand across from you anymore — except the mirror. Ready for one last check of the Ledger?
[portrait: REFLECTION, neutral] Show me whether the person behind the glass still remembers how to bleed.
[Level 100 Inverted Post-Game Superboss Showdown — rewards a Master Ball and 2 Ability Patches!]
```
