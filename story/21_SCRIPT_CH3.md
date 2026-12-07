# Script: Chapter 3 — "Tangled Threads" (Weavers' Road → Briarwick & Glasswood · Gym 3 Tamsin Loom)

> **Canonical Lock:** 2026-12-07 Story Reboot Master Bible (`00_MASTER_SPINE.md`, `01_ACT_I_THE_LAST_FERRY.md`, `story/04_ACT_I.md`, `story/03_CAST.md`, `story/10_CHOICES_ENDINGS.md`, `story/16_SIDEQUESTS_AND_BONDS.md`).
> **Scope:** Chapter 3 (*Tangled Threads* — Weavers' Road `541, 544/545, 552, 524`, Briarwick `120–125`, Briarwick Loomhouse `130–131` **Gym 3: Tamsin Loom**, Bug, `:SILKWOOD` Double Battle, Cap `35` → `40`, Cocoonfall Hollow `525/548` Multi-Bar Boss).
> **Traveling Crew:** **PC + Juno** → becomes **PC + Juno + Tamsin** at chapter close!
> **World Soul Law:** 100% Pokémon-native threats, Moves, Fields, Plates, and canonical Pokédex biology/folklore.

## Conventions
Same as `20_SCRIPT_CH0-2.md`: `[portrait: NAME, expr]` on first line and expression changes, `[name: Name]` thereafter, rare `[bubble: NAME, expr, emote]` (`<= 3` emotes per conversation), `> option` prompts, `BATTLE:` blocks, concise `<= 105` char lines per RPG box.

---

# CHAPTER 3 — "Tangled Threads"

**Chapter Start:** `V101 = 1`, `V102 = 3`, `Player Cap = 35` · `CHAPTER CARD: Chapter 3, "Tangled Threads"`

## Maps 541 / 544–545 / 552 — The Weavers' Road (`Grey Saltings → Brinecut Mine → Dyers' Ford`)

### EV "Leaving Saltmere — Following the Mourner's Question" (Map 541, Grey Saltings · `:BEACH`)
```
(White salt-pans stretch under a pale sky. Far ahead along the chalk ridge, bright orange Meridian Lattice survey flags march straight toward Briarwick's forest wall.)
[portrait: JUNO, neutral] The Mourner shouted "Ask your Warden" right in front of everybody.
[name: Juno] I promised Uncle Rowan I'd deliver these silk-moth eggs to Briarwick anyway...
[portrait: JUNO, sad] Wait—why are there Meridian survey flags all the way up the Weavers' Road?
[name: Juno] Briarwick's always run on silk-moth silk and hand-looms. They've never used Lattice wire!
```

### EV "Brinecut Mine — TM Rock Smash" (Maps 544/545, Optional Salt Mine · `:CAVE`)
```
[name: Salt Miner Ebb] Mind your tongue on the walls. Everybody licks the salt rock once.
[name: Salt Miner Ebb] Two seals already—Kaito's AND Dorian's? Good enough for the Accord. Take this.
SE: item_get
(Received: TM98 ROCK SMASH!)
[name: Salt Miner Ebb] One more seal from Briarwick and the Accord lets you break boulders on the open road.
```

### EV "The Dyers' Ford & Meridian's Orange Wire" (Map 552 · `:MEADOW`)
```
(Below three wooden vat-sheds, the River Selvedge runs in three dyed ribbons—madder red, woad blue, weld yellow—with a fourth clear band nobody touches. Fresh brass Meridian stakes hum along the bank.)
[portrait: JUNO, happy] Look! The weavers wash their cloth here, so the river runs in four colors!
(A tiny wild Snom inches along a frost-dusted root beside a humming Meridian cable, shivering as the copper wire glows pale violet.)
[portrait: JUNO, shocked] [emote: exclaim] Wait—that wire's frosting the moss! Even the Snom won't eat near it!
[name: Meridian Linesman] Keep moving, kids! Briarwick signed a winter grid contract—strictly authorized!
```

---

## Maps 524 / 120–125 — Gossamer Wood & Briarwick Village (`:SILKWOOD`)

### EV "Briarwick Arrival — Living Symbiosis & Creeping Glass" (Map 120)
```
(Briarwick nestles beneath cathedral-tall mulberry and silk-oak trees. High in the boughs, wild Leavanny stitch leaf-shawls, Ribombee dust weavers' windows with golden pollen, and Galvantula spin luminous guide-threads between roofs.)
(Yet along the eastern edge of town, the trees stand eerily silent—their silver silk coated in stiff, chiming crystal from the creeping Glasswood fringe!)
[name: Elder Weaver] Our looms have sung beside the Leavanny and Frosmoth for three hundred years.
[name: Elder Weaver] Ever since Meridian strung that copper wire from the ridge, the Glasswood started creeping downhill.
[name: Elder Weaver] Wild Bug-types are waking up half-frosted in glass shells—scared out of their wits!
```

### EV "The Loyal Three Shrine & The Wandering Old Woman" (Briarwick Square)
```
(In the mossy center square stands a weathered stone shrine: three stone hounds—Okidogi, Munkidori, Fezandipiti—facing a crouched horned Ogre.)
(Fresh incense sits cold before the hounds. At the Ogre's mossy feet sits a single warm honey-silk bun.)
(A barefoot old woman in a faded twilight shawl—disguised Celestine Aubade—hums as she tidies fallen petals.)
[name: Old Woman] Three loyal hounds and an ogre so bold—
[name: Old Woman] But who was the thief, when the story was told?
[portrait: JUNO, neutral] Excuse me, ma'am—did you leave that bun for the Ogre?
[name: Old Woman] A hungry guardian remembers who fed her, child of the wreath.
[name: Old Woman] Tell your friend with the quiet chest: a borrowed coat always comes due.
(Before Juno can blink, the old woman steps behind a mulberry trunk and is simply gone.)
[portrait: JUNO, shocked] [emote: question] ...Did she just vanish?!
```

### EV "Dusk Clash — Pallbearer Thistle at the Lattice Relay" (Map 524 East Edge)
```
(Dusk settles purple over the silk trees. Sparks crackle ahead—a sleek Ariados spins insulating silk around a humming Meridian pylon while a sharp-eyed Scyther cleanly severs the copper relay cable with X-Scissor!)
SE: x_scissor_slice
(Beside them stands a gaunt forty-year-old woman in an ash-grey Hollow cloak and Ogre-bark mask tucked under one arm—Mara "Thistle" Thistlewood.)
[portrait: THISTLE, angry] Stand back, Accord kids. I'm taking this wire down before it drinks another grove.
[portrait: JUNO, shocked] Wait—you're the woman from the Saltmere catwalks! You dropped the curtain!
[portrait: THISTLE, neutral] So nobody got hurt. Same as tonight.
[name: Thistle] Lowmarsh had looms too, once. Ask your nineteen-year-old Warden what she signed to keep hers warm.
[portrait: THISTLE, angry] If you're carrying Accord seals, prove you know what they cost!

BATTLE: HOLLOW_THISTLE (Pallbearer — Full 6-Mon) | Field: :SILKWOOD | Singles | Lv 30–33
  1. Ariados (Lv 30, Insomnia) — Sticky Web, Shadow Sneak, Pin Missile, Toxic Thread
  2. Dustox (Lv 30, Shield Dust) — Psybeam, Venoshock, Moonlight, Silver Wind
  3. Venomoth (Lv 31, Tinted Lens) — Bug Buzz, Sleep Powder, Air Cutter, Supersonic
  4. Scolipede (Lv 32, Speed Boost) — Poison Tail, Bug Bite, Protect, Pursuit
  5. Vespiquen (Lv 32, Pressure) — Power Gem, Defend Order, Attack Order, Roost
  6. ACE: Scyther (Lv 33, Technician) — Wing Attack, X-Scissor, Quick Attack, Swords Dance

(After battle:)
(Thistle recalls Scyther calmly. She doesn't run—she bends and sets one handful of bare, un-Imprinted soil beside the cut wire.)
[portrait: THISTLE, sad] You fight clean. Pity you're fighting for the people holding the leash.
[name: Thistle] Go talk to Tamsin Loom. Look at the drawer under her workbench—then tell me who's killing Briarwick.
MOVE: Thistle slips cleanly into the twilight mist beside Ariados.
```

---

## Maps 130 / 131 — Briarwick Loomhouse (Gym 3 — Tamsin Loom · `:SILKWOOD` Double Battle · Cap `35`)

### EV "The Apology Spiral & The Secret Contract" (Loomhouse Lobby)
```
(Inside the towering cedar Loomhouse, silver silk skeins hang from rafters like waterfalls. A pale nineteen-year-old woman with ink-stained fingers, a cloth measuring tape draped around her neck, and a moth-wing shawl rushes down the stairs—tripping slightly over a spool.)
[portrait: TAMSIN, panic] Sorry—the gym's a bit tangled today—sorry—
> It's fine.
  [bubble: TAMSIN, panic, sweat] Sorry for saying sorry so much. That's annoying. Sorry.
> Stop apologizing.
  [bubble: TAMSIN, shocked, shock] Right! Yes! Sorr—
  [portrait: TAMSIN, panic] I nearly did it again. I'm so sorry.
(Both branches:)
[portrait: TAMSIN, sad] ...
[portrait: TAMSIN, deadpan] I'm going to go and stand in the web now.
[portrait: JUNO, neutral] Wait—Tamsin! We just ran into a Hollow weaver named Thistle cutting your Lattice wire.
(Tamsin freezes with one hand on the stair rail. Her shoulders drop.)
[portrait: TAMSIN, sad] ...She's from Lowmarsh. She was my grandmother's apprentice.
[name: Tamsin] Last winter was so cold the silk-moths stopped spinning. Half the village couldn't buy flour.
[portrait: TAMSIN, crying] Aurelian Voss came in person. Offered a winter Lattice hookup to keep the dye-vats warm.
[name: Tamsin] I signed it in secret so the weavers wouldn't lose their pride.
[portrait: TAMSIN, sad] I didn't know the wire would pull the Glasswood downhill into the hives...
[portrait: TAMSIN, neutral] (wiping her eyes, voice steadying) You came for the Loom Seal, \PN.
[name: Tamsin] Climb the canopy. If you're strong enough to walk into Cocoonfall Hollow, prove it to my partners first.
```

### EV "GYM 3 — Tamsin Loom: Woven Pairs" (Map 131, Web Canopy · `:SILKWOOD` Double Battle · Cap `35`)
```
(Gym Puzzle: Web-canopy trampolines stretched between elder mulberry limbs; two cheerful helper Joltik bounce across tension lines to tighten silk bridges up to the top loom.)
(At the summit platform, Tamsin stands beneath dappled green light, her grandmother's moth-wing shawl fluttering around her shoulders.)
[portrait: TAMSIN, neutral] One thread snaps under weight, \PN.
[name: Tamsin] A thread holds because it's twisted with others. That's how Briarwick fights—two at a time!
[portrait: TAMSIN, happy] Ribombee! Masquerain! Take the warp and weft!

BATTLE: LEADER_TAMSIN (Gym 3 — Bug) | Field: :SILKWOOD | Double Battle | Cap 35
  Pair 1: Ribombee (Lv 32, Shield Dust) — Pollen Puff, Dazzling Gleam, Sticky Web, Stun Spore
        + Masquerain (Lv 32, Intimidate) — Air Slash, Bug Buzz, Scald, Quiver Dance
  Pair 2: Araquanid (Lv 33, Water Bubble) — Liquidation, Leech Life, Mirror Coat, Wide Guard
        + Galvantula (Lv 33, Compound Eyes) — Electroweb, Bug Buzz, Thunder, Energy Ball
  Pair 3: Scyther (Lv 34, Technician) — Aerial Ace, Bug Bite, Quick Attack, Tailwind
        + ACE: Leavanny (Lv 35, Chlorophyll) — Leaf Blade, X-Scissor, Sticky Web, Helping Hand

(Mid-battle, as Leavanny enters beside Scyther:)
[portrait: TAMSIN, smug] Every knot pulls together! Don't drop your guard now!

(After Victory:)
[portrait: TAMSIN, happy] ...You held the whole weave together without breaking once.
[name: Tamsin] You've earned the Loom Seal—and my trust.
SE: badge_get
(Received: LOOM SEAL — Badge 3! Level Cap raised from 35 to 40!)
(As the third badge snaps into Voss's case, a shimmering THREE-NOTE CHORD rings out through the rafters!)
SE: badge_case_note_3
[portrait: JUNO, shocked] Whoa—it sang a full chord! Dorian wasn't kidding!
[portrait: TAMSIN, neutral] Take this note to our Master Cutter downstairs—she'll teach your team Cut for the Deepwood thicket.
(Received: HM / TM CUT from Briarwick Cutter!)
[portrait: TAMSIN, sad] Now please... the heart of the hive is trapped inside Cocoonfall Hollow.
[name: Tamsin] Come with me to the edge.
```

---

## Maps 525 / 548 — Gossamer Deepwood & Cocoonfall Hollow (Multi-Bar Boss · `:BLEED`)

### EV "At the Veil Edge — Grandmother's Shuttle" (Map 525 → 548)
```
(Past the Cut-cleared brambles rises a wall of refracting silver-violet Bleed light. Inside Cocoonfall Hollow, giant silk canopies have hardened into ringing cathedral glass. Above a terrified cluster of Combee hovers a colossal, crystal-winged Vespiquen, humming a pitch that rattles your teeth.)
[portrait: TAMSIN, panic] That's the Matriarch! Her wings are crusted in Bleed crystal!
[name: Tamsin] She thinks the whole forest is attacking her hive!
[portrait: JUNO, sad] Neither of us can cross that Veil without burning...
(Tamsin slips a smooth wooden weaving shuttle off her belt and presses it into your palm.)
[portrait: TAMSIN, neutral] My grandmother's shuttle. For luck.
[name: Tamsin] Whatever you do in there... remember she's only terrified for her colony.
(You step calmly across the shimmering Veil. The Bleed bends cleanly aside.)
```

### EV "MULTI-BAR BOSS — The Glass-Struck Vespiquen" (Map 548 · `:BLEED`)
```
SE: crystal_buzz_roar
(The Glass-Struck Vespiquen spreads six crystalline wings, showering prism sparks across the hollow as loyal Combee swarm to her side!)

BOSS BATTLE: GLASS-STRUCK VESPIQUEN (Multi-Bar Boss — 3 HP Bars!) | Field: :BLEED | Cap 35
  Lv 35 · Ability: Pressure (Bar 1) → Unnerve (Bar 2) → Crystal Carapace [Halves first hit per bar] (Bar 3)
  Moves: Attack Order, Defend Order, Power Gem, Signal Beam / Heal Order (once on Bar 2)
  Summons: Panicked Combee (Lv 30) on Bar 2 break.

(After breaking all 3 bars, the giant Vespiquen sinks trembling onto the mossy floor—her crystal armor cracked, pulsing raggedly with unstable Plate energy. Your chest scar hums quietly in response.)
(You can feel two distinct ways to end the Bleed pulse right now:)
> Soothe her—stay beside the hive and breathe the pulse down slowly until dawn.
  pf_choose(:ch3_matriarch, :soothe)
  pf_resonance_add(+2)
  pf_bond_add(:JUNO, +1)
  (You kneel on the moss and keep your bare palm steady against her brow hour after hour. By first light, the crystal flakes fall away like dry dew. Three outer trees remain glassed, humming softly—but Vespiquen nuzzles your shoulder and leads her Combee safely back into the canopy!)
> Silence it—press your palm hard and drain the Imprint clean in one sharp pull.
  pf_choose(:ch3_matriarch, :silence)
  pf_resonance_add(-2)
  (Colorless light snaps from your chest. In three seconds the glass vanishes—every single tree in the grove is spared. The Vespiquen drops limp, alive yet strangely dull-eyed, humming nothing at all as her Combee scatter into the leaves.)
(Either way, the Glasswood fringe pulls back from Briarwick—reopening the eastern forest shortcut to Windfall Row!)
```

---

## Map 120 — Briarwick Square (Major Choice `:tamsin_contract` & New Traveling Companion!)

### EV "The Meridian Contract — Public vs. Quiet" (Autorun back in Briarwick Square)
```
(Morning sunlight floods Briarwick Square. A dozen weavers gather anxiously beside the village well. Two Meridian Grid inspectors stand on the Loomhouse porch holding a brass-sealed ledger.)
[name: Meridian Inspector] Warden Loom! We heard someone cut your relay last night.
[name: Meridian Inspector] Sign the repair addendum and we'll have fresh juice flowing by noon.
(Tamsin clutches her measuring tape until her knuckles turn white. She looks at the watching weavers—then looks straight at you and Juno.)
[portrait: TAMSIN, sad] \PN... if I tear this contract up right here, Meridian cuts our power before sunset.
[name: Tamsin] If I renegotiate quietly, we keep the winter wages—but they keep a wire in our woods.
[portrait: TAMSIN, panic] Tell me straight. What do I do?

> "Tear it up in front of everyone. Briarwick doesn't belong to Meridian."
  pf_choose(:tamsin_contract, :public)
  pf_standing_add(:MERIDIAN, -2)
  pf_standing_add(:HOLLOW, +1)
  (Tamsin draws a shaky breath—then pulls the brass-sealed contract from her apron and RIPS it clean down the middle!)
  [portrait: TAMSIN, angry] Take your wire off our trees! Briarwick weaves on its own terms!
  (The watching weavers erupt into cheers! The Meridian inspector snaps his ledger shut coldly and marches out. By sunset, every Meridian streetlamp goes dead—so Juno and Tamsin laugh through the dark, rigging warm, golden Galvantula bio-lamps down every lane!)
  [portrait: JUNO, happy] Look at that glow! Way prettier than neon!
  [portrait: TAMSIN, happy] ...My grandmother would've loved this.

> "Renegotiate quietly—get the wire off the trees, keep winter wages for your weavers."
  pf_choose(:tamsin_contract, :quiet)
  pf_standing_add(:MERIDIAN, +1)
  (if :ch3_matriarch == :silence → silently flags :ruin_seed_briarwick)
  (Tamsin exhales slowly and steps up to the inspector, voice low and steady.)
  [portrait: TAMSIN, neutral] Move the relay back to the chalk ridge—away from the hives.
  [name: Tamsin] In return, Briarwick honors its winter ledger.
  [name: Meridian Inspector] Sensible woman. Chairman Voss appreciates pragmatism.
  (The village stays warm and fed—though at the back of the square, two young weavers look away in silence.)
  [portrait: TAMSIN, sad] ...We'll survive the winter. I just hope we didn't trade away the spring.
```

### EV "Tamsin Joins the Traveling Crew!" (Briarwick North Gate)
```
(At the north archway leading toward the Hoar Road, Tamsin hurries up wearing a sturdy travel cloak, a heavy leather satchel slung across her moth-wing shawl.)
[portrait: JUNO, shocked] [emote: exclaim] Tamsin?! You packed a travel bag?!
[portrait: TAMSIN, neutral] My senior weaver can mind the looms for a few weeks.
[name: Tamsin] I signed Aurelian Voss's paper without ever looking him in the eye.
[portrait: TAMSIN, angry] I'm not hiding behind a loom while Meridian plays games with our Plates.
[portrait: TAMSIN, happy] You two are headed north to Ebbmouth—and then Lumen City, right? Mind a third pair of hands?
[portrait: JUNO, happy] MIND?! Team Compost just got an actual responsible adult!
[portrait: TAMSIN, panic] Wait—Team *WHAT*?!
(TAMSIN LOOM joined your traveling crew! Active Party Crew: PC + JUNO + TAMSIN!)
```

### EV "Chapter 3 Cliffhanger — Crown Seed 3/3" (Briarwick Chapel Noticeboard)
```
(Passing the chapel square on the way out of town, a fresh Festival poster flutters in the breeze. Someone has drawn a dark charcoal circle straight around the missing chip in the Sovereign's painted Crown.)
(Beneath it, one smudged word in charcoal: WHERE?)
(Without meaning to, your hand lifts and presses flat over the star-shaped scar beneath your coat.)
[portrait: JUNO, neutral] ...Hey, \PN? You okay? You looked miles away for a second.
[portrait: TAMSIN, neutral] Come on. The Hoar Road climbs into Isenmar before nightfall. Stick together!
(Set V102 = 4. North Gate opens to Spinners' Rise!)
```

### Chapter 3 Sidequest Hooks (`story/16_SIDEQUESTS_AND_BONDS.md`)
- **`EL_THREE_KNOTS`:** Help three bickering Briarwick dyers agree on an heirloom festival cloth pattern.
- **`EL_HORN_AND_PINCER`:** Mediate a noisy rivalry between a Heracross and a Pinsir feasting on the same sap-tree in Gossamer Wood.
- **`EL_SILKTHIEF`:** Track down the sneaky wild Spidops pilfering golden ribbon spools from the Loomhouse loft.
- **`EL_OCTAVE_MOSS`:** Meet **Lyra** (the Elowen Eevee Octave singer with `Leafeon`) humming beneath Briarwick's moss-arch.
- **`EL_MATRIARCH_HUM`:** Return to Cocoonfall Hollow after calming the Vespiquen to gather royal honey-wax for the village apothecary.
- **`EL_SHELLY` (Optional Cameo Seed):** A lost, bookish Bug-specialist girl briefly glimpsed near a shimmering hairline mirror-puddle in Gossamer Deepwood (early Giratina Glass-leak hint!).
- **`CB_TAMSIN_1` (*The Moth's Weight*):** Help Tamsin sort her late grandmother's heirloom loom patterns inside **The Spindle (`133`)** — rewards `+2 Tamsin` + `SILKSCARF`.
- **`PD_SNOM_FROSTLOOM`:** Rescue a shivering wild `Snom` cluster feeding on crystalline frost-dew along the Glasswood edge (*Pokédex: eats snow to grow its spikes*) — rewards `Event Snom`!
