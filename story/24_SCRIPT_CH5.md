# Script: Chapter 5 — "The Night the Light Broke" (Lock Road → Lumen City Gala & Zap Plate Shatter Climax)

> **Canonical Lock:** 2026-12-07 Story Reboot Master Bible (`00_MASTER_SPINE.md`, `01_ACT_I_THE_LAST_FERRY.md`, `story/04_ACT_I.md`, `story/03_CAST.md`, `story/10_CHOICES_ENDINGS.md`, `story/16_SIDEQUESTS_AND_BONDS.md`).
> **Scope:** Chapter 5 (*The Night the Light Broke* — Lock Road `580–595`, Lumen City `180/181`, Meridian Spire `185/186`, Shattered Lowlight `608`, **Interlude I: Lamplight** `105/106`).
> **Structural Twist:** **NO GYM 5 YET!** You arrive in dazzling Lumen City expecting Gym 5 — instead, the Zap Plate Shatters first, Rook closes his doors in shock, and **Gym 5 opens in Act II (Chapter 6)** at Cap `44`!
> **Traveling Crew:** **PC + Juno + Tamsin**.
> **World Soul Law:** 100% Pokémon-native threats, Moves, Fields, Plates, Plate Splitters, and canonical Pokédex biology/folklore.
> **Strict No-Jokes Zone:** ZERO jokes from the exact instant the Gala lights shudder grey until Interlude I closes.

## Conventions
Same as `20_SCRIPT_CH0-2.md`: `[portrait: NAME, expr]` on first line and expression changes, `[name: Name]` thereafter, rare `[bubble: NAME, expr, emote]` (`<= 3` per conversation; ZERO inside No-Jokes zones), `> option` prompts, `BATTLE:` blocks, concise `<= 105` char lines per RPG box.

---

# CHAPTER 5 — "The Night the Light Broke"

**Chapter Start:** `V101 = 1`, `V102 = 5`, `Player Cap = 40` (raised to `44` after Gym 4, carrying into Act II!) · `CHAPTER CARD: Chapter 5, "The Night the Light Broke"`

## Maps 580–595 — The Lock Road (`Reedholms → Brassfall → Coppice Ride → Arc-Lamp Mile`)

### EV "The Reedholms — Echoes of Ebbmouth" (Map 580 · `:BEACH` / Rain)
```
(Rain hisses across reed islets joined by wet willow boardwalks. If :ebb_teo != :stand_back, a narrow reed-cutter's punt glides quietly out of the rushes beside a patrolling Carvanha.)
[if :ebb_teo == :cover]
  [portrait: TEO, smug] Don't wave. You'll make me look like I've got friends.
  [name: Teo] You stepped in front of Marchetti's Houndoom for me. The Hollow pay their debts—eventually.
  [portrait: TEO, sad] Tell Mari I'm eating. And tell Wenlow not to lose that dented tin in Mirefen.
[if :ebb_teo == :talk_down]
  [portrait: TEO, neutral] Mari let me walk once the Directorate cleared the quay.
  [name: Teo] ...Maybe Uncle Rowan's right. Maybe pulling relays blind isn't the answer. Be careful in Lumen.
[if :ebb_teo == :stand_back]
  (WANTED POSTER on a smoke hut: "TEO REYES — SABOTAGE OF THE MERIDIAN TIDAL LATTICE." Someone drew him a fierce moustache and wrote beneath it: "HE PULLED PELLA OUT.")
```

### EV "Optional Landmarks — Voltaic Sluiceworks (584) & Ebb Hollow (588)"
```
(At Voltaic Sluiceworks 584: a brass builder's plate reads "VOLTAIC SLUICE No. 1 — DESIGN: I. LARCH, CHIEF ENGINEER." Scratched tiny beneath it: "SORRY." Beside the door in bright pink paint: "ROOK WAS HERE — EP. 112 'HAUNTED HYDRO' — STAY CHARGED!")
(At Ebb Hollow 588, :BLEED: an entire river hangs suspended overhead in house-sized floating spheres of water while wild fish swim calmly through mid-air.)
```

### EV "Coppice Ride — First Sight of the Crownwall" (Map 595)
```
(The pine ridge breaks open. Rising sheer across the southern horizon gleams a mountain-tall wall of pale, luminous white stone—the Crownwall ringing Crownhaven.)
(A cold, sharp pulse darts straight through the star-shaped scar beneath your sternum. You catch your breath.)
[portrait: TAMSIN, panic] Hey—\PN! You went white as chalk!
[portrait: JUNO, neutral] That's the Crownwall... Crownhaven's behind it. Where the Festival happens.
[name: Juno] Remember your mum's letter? "Don't go to Crownhaven." ...Good thing we're heading for Lumen!
```

---

## Maps 180 / 181 — Lumen City (`Concourse` & `Lowlight` · Pre-Gala Warmth & Chemistry!)

### EV "Big-City Wonder & The Grated Lifts" (Map 180, Lumen Concourse)
```
(Lumen City blazes like a dropped star. Brass-and-glass skybridges soar between neon towers; airships drift overhead; zippy Rotom delivery drones hum past gleaming banners reading: "TEN YEARS OF LIGHT — MERIDIAN CONCORD.")
[portrait: JUNO, happy] WHOA! Look at the lights! Even the cobblestones are glowing!
(Yet ten paces off the gleaming Concourse sits a heavy iron freight-lift grate leading straight down into smoky darkness—Nadir.)
[name: Zenith Guard] Move along, Sump-crawler! Freight lifts close before the Gala! Back downstairs!
[portrait: TAMSIN, sad] ...Ten years of light up here, and they lock the grate on everyone underneath.
```

### EV "Meeting Dex & His Yamper" (Map 181, Lowlight Steps)
```
(Down a flight of warm, brick-paved alleys beneath the neon skybridges—Lowlight—a loud, beaming twelve-year-old boy juggles clinking bottles of Fizzbolt Soda while a round, endlessly bouncy YAMPER zooms in lightning-sparking figure-eights around his sneakers!)
(Pokédex Note: Yamper chases anything that moves in hopes of treats, generating cheerful sparks from the base of its tail.)
SE: cry_yamper_happy
[portrait: DEX, happy] Step right up! Ice-cold Fizzbolt! Best fizz under the skybridges—half what topside charges!
[name: Dex] Whoa—are you four-badge trainers?! Wait, wait—spar with me and Bolt for five minutes!
[portrait: JUNO, happy] Aww, look at his Yamper! Come on, \PN, give him a match!
[portrait: DEX, smug] Don't blink! Bolt's the fastest pup in Lowlight!

BATTLE: TRAINER_DEX (Friendly Lowlight Spar) | Field: :NEON_GRID | Singles | Lv 34–36
  Team: Voltorb (34) · Joltik (35) · Yamper "Bolt" (36, Ball Fetch — Spark, Play Rough, Nuzzle, Crunch)

(After battle, Yamper flops happily across Dex's sneakers, licking soda foam off his knuckles! Dex pops four frosty bottles and hands them around.)
[portrait: DEX, happy] Haha, you flattened us! Here—Fizzbolts on the house!
[name: Dex] My little sister's gonna flip when I tell her I battled a real Accord challenger!
[name: Dex] Wait till I tell you what she did with a Magnemite last week—oh, shoot, deliveries!
[portrait: DEX, happy] Gotta run before the Gala traffic hits! Tell you the rest tomorrow, \PN!
(Dex scoops up his crate and dashes down the alley, Yamper yapping joyfully right at his heels.)
[portrait: TAMSIN, happy] ...Okay. Maybe Lumen isn't all brass and neon. That kid's got more light in him than the Spire.
```

### EV "Rook Calder's Debut & The Tamsin Spark!" (Map 180, Concourse Plaza — Comedy Scene Ch5)
```
(A piercing synth jingle blasts overhead! A sleek, prankster ROTOM stuffed inside a hovering chrome camera-lens swoops straight down at eye level—Pokédex: plasma body infiltrating motors and lenses!)
(Sliding dramatically down a neon escalator rail lands twenty-year-old Electric Warden ROOK CALDER—bleached undercut, glowing holo-jacket, blinding stage smile!)
[portrait: ROOK, happy] YO, LUMEN! Welcome back to the stream! Chat, say hi to the four-badge ferry prodigy!
[name: Rook] Chat says hi! Chat says you look tired! Chat says drink water!
[portrait: ROOK, smug] And who's the mysterious entourage? Let's get a crisp close-up for a million viewers—
(Rook's prankster Rotom swoops an inch from Tamsin's nose! Startled, Tamsin flails her hands—and her cloth measuring tape whips straight around Rotom's chrome lens-fins, tangling them both!)
[bubble: TAMSIN, panic, sweat] Ah—get that glowing bug-lamp out of my face! Sorry—no, wait, why am I apologizing?!
[portrait: ROOK, shocked] Whoa—careful with the gimbal, sweetheart, that lens costs more than—
[portrait: TAMSIN, angry] Turn it off for five seconds! Look at the circles under your eyes!
[name: Tamsin] You're grinning so hard your jaw's shaking, and your Rotom's running hot enough to scorch silk!
[portrait: TAMSIN, deadpan] Do you ever actually breathe when that camera isn't blinking?
(DEAD SILENCE across the plaza. Even Rotom stops buzzing, lens blinking slowly.)
(For the first time in five years on live broadcast, Rook Calder's dazzling influencer grin drops completely. He stares at Tamsin, utterly floored.)
[portrait: ROOK, shocked] ...Chat? Nobody clip that.
[portrait: ROOK, blush] ...Wait. Nobody's talked to me like that since I was fourteen.
[portrait: JUNO, smug] (whispering to PC) Ohhh. Watch this space.
(Rook shakes himself loose, grinning sheepishly as he untangles Tamsin's tape.)
[portrait: ROOK, happy] Rook Calder. Circuit Gym's closed tonight for Voss's Gala prep—sorry, \PN!
[name: Rook] Tomorrow morning, though? We melt the circuit! Meet me at the Spire—Voss hates it when I'm late!
(Ignites the Rook ↔ Tamsin slow-burn romance flag!)
```

---

## Maps 185 / 186 — Meridian Spire (The Luminescence Gala & Voss/Larch's Past)

### EV "Zekrom's Dark Stone & Aurelian Voss's Speech" (Map 185, Grand Atrium)
```
(Crystal chandeliers float three stories high around a towering central glass shaft. Suspended inside the shaft hums a colossal, jagged OBSIDIAN CORE—dark lightning rolling lazily beneath its skin.)
[name: Gala Guest] Don't stare at the black stone too long, dear. Swear on my life, I heard it breathe.
(At the brass lectern stands Aurelian Voss in tailored charcoal, gold sunburst gleaming. The room hushes naturally—he never once has to raise his voice.)
[portrait: VOSS, neutral] Ten years ago, half of Zenith burned coal by candlelight, and Isenmar's children froze in March.
[name: Voss] The Accord will tell you light is a gift—something fragile you beg the sky to leave alone.
[portrait: VOSS, happy] Light is not a gift. Light is work.
[portrait: VOSS, neutral] You do not ask permission from the dark to strike a match.
(Warm, thunderous applause sweeps the ballroom. Even skeptical guests lean forward—because every word sounds dangerously reasonable.)
```

### EV "The Balcony Silence — Voss & Professor Larch" (Map 186, Upper Balcony)
```
(Out on the cool night balcony overlooking Lumen's neon sea, Professor Imelda Larch stands with her arms crossed. Aurelian Voss steps quietly out beside her, holding two mugs—one crystal, one chipped tin.)
[portrait: VOSS, neutral] You came, Imelda. I wasn't sure you would.
[portrait: LARCH, deadpan] Somebody had to make sure you hadn't forgotten what a real safety margin looks like.
[portrait: VOSS, sad] ...Twenty years ago, on a freezing roof in Cogsworth, you handed me that exact mug.
[name: Voss] You looked me in the eye and swore we'd end winter.
[portrait: LARCH, sad] We meant to warm houses, Aurelian. Not bleed the earth dry to build a monument.
(Silence stretches between them—ten full seconds heavy with twenty years of shared notebooks, quiet affection, and an uncrossable chasm. Voss sets the chipped mug softly on the railing and walks back inside without another word.)
(Larch exhales shakily, turning to you and Rook—who just stepped onto the balcony behind you.)
[portrait: LARCH, neutral] Rook. Tell \PN the truth before the music starts again.
[name: Larch] The Zap Plate isn't inside your Circuit Gym, is it? It's down there. Locked inside Meridian's vault.
(Rook's carefree smile freezes dead on his face.)
[portrait: ROOK, sad] ...Meridian paid my family's debt when I was seventeen. I'm just the face on the billboard.
```

---

## Maps 186 → 187 — THE LOWLIGHT SHATTER (`SHAT-1` · STRICT NO-JOKES ZONE!)

```
(STRICT NO-JOKES ZONE BEGINS — ZERO JOKES UNTIL INTERLUDE I CLOSES.)
```

### EV "The Breach — PC + Juno Tag Battle" (Spire Service Lift Corridor)
```
SE: power_drop_thud
(Every chandelier in Meridian Spire shudders—and drops flat, cold grey! Emergency amber strobes spin.)
[name: Spire Intercom] SECURITY BREACH — LOWER FREIGHT LIFTS! HOLLOW INTRUSION IN SECTOR FOUR!
[portrait: JUNO, panic] The lights just died! Come on—Larch said the Zap Plate's in the sub-vault!
[portrait: TAMSIN, neutral] I'll get the guests toward the fire stairs—Rook, take \PN and Juno down the service lift!
(Outside the vault blast-doors, two Bereaved Hollow defenders block the corridor beside a snarling Dusknoir and Breloom!)
[portrait: JUNO, angry] \PN—with me! Back to back!

TAG BATTLE: PC + JUNO vs. HOLLOW VAULT DEFENDERS | Field: :NEON_GRID | Tag Double | Cap 40
  Juno Partner Team: Starter Final/Mid-Evo (39), Steenee (39), Gardevoir "Veil" (40)
  Opponents: Bereaved Pair — Dusknoir (38), Breloom (38), Ariados (38), Gourgeist (39), Cacturne (39), Shiftry (40)
```

### EV "The Spire Vault — Sable's Plate Splitter!" (Map 187, Meridian Plate Vault)
```
(The vault doors groan wide. Inside a towering lattice of humming copper clamps floats the blazing golden ZAP PLATE—veins of stressed cracks already spidering across its face.)
(Before the cradle stands THE MOURNER, ash-bark mask glowing gold, Trevenant bracing its roots to pry the Meridian clamps open—NOT break the Plate.)
[portrait: MOURNER, neutral] Stop! Don't touch the conduits! I'm releasing the clamps so Lumen sees what Voss hid!
(From the shadow behind the relay rack steps a second figure in a Hollow ash-bark mask—smooth, cheerful, carrying a sleek obsidian-and-brass MERIDIAN PLATE SPLITTER!)
[portrait: SABLE, smug] Oh, we're way past speeches, boss. Let's make sure the whole continent hears it!
(SABLE LUNGES PAST THE MOURNER AND SLAMS THE PLATE SPLITTER DIRECTLY ONTO THE ZAP PLATE JUST AS THE MOURNER GRABS IT!)
SE: plate_shatter_scream
(A BLINDING WHITE-VIOLET SHOCKWAVE RIPS THROUGH THE VAULT! The Zap Plate CRACKS straight across its heart—bleeding howling arcs of raw lightning into every city conduit!)
(The Mourner catches the fracturing Plate barehanded to keep it from hitting the floor—his left glove bursts into black smoke!)
[portrait: MOURNER, shocked] NO—! WHAT DID YOU DO?!
(Sable laughs softly and slips cleanly into the upper maintenance shaft before anyone can reach them!)
[portrait: MOURNER, angry] (clutching his burned left palm, staring in horror at the bleeding conduits) That wasn't—we never—!
(Trevenant wraps him in shadow and vanishes—leaving only scorched ash and the howling, fractured Zap Plate!)
(Sparks arc wildly off the cracked Plate at your feet. You can feel it calling to your chest scar...)
[portrait: ROOK, panic] \PN, DON'T TOUCH IT! THAT'S RAW PLATE VOLTAGE!
> Step back from the cracked Plate!
  (You leap clear just as a massive conduit explodes overhead!)
> Reach out and grab the cracked Zap Plate barehanded!
  Prismfall.game_over(:GO_LIVE_WIRE)
  (Epitaph: "Even you weren't made to hold lightning bare.")
```

### EV "MULTI-BAR BOSS — Overcharged Electivire (`:NEON_GRID` → `:BLEED`!)"
```
(A vault-guardian ELECTIVIRE bursts through the ruptured copper cage—swollen with blinding violet-gold Bleed feedback, roaring in agonizing frenzy!)
SE: cry_electivire_overcharge
(Rook's Rotom camera-drone darts forward trying to shield Rook—a stray jagged arc of violet Bleed SLAMS STRAIGHT INTO ROTOM, frying its circuits mid-livestream!)
SE: rotom_fry_spark
[portrait: ROOK, shocked] ROTOM!!
(The Electivire slams both fists onto the deck—VIOLET BLEED LIGHT SURGES ACROSS THE FLOOR!)

BOSS BATTLE: OVERCHARGED ELECTIVIRE (Multi-Bar Boss — 3 HP Bars!) | Cap 40–44
  Lv 42 · Field starts :NEON_GRID → FLIPS MID-FIGHT ON BAR 2 BREAK TO :BLEED!
  Ability: Motor Drive (Bar 1) → Static Overload (Bar 2) → Crystal Surge (Bar 3)
  Moves: Wild Charge, Thunder Punch, Cross Chop, Discharge / Bleed Arc (Bar 2+)

(After breaking all 3 bars, Electivire collapses panting as its violet static drains away. Above you, every screen and streetlight across Lumen City dies at once—leaving only sirens and an eerie, ringing amber glow rising from the Lowlight alleys below.)
```

---

## Map 608 — Shattered Lowlight Alley (THE GUT-PUNCH · `:BLEED` · ZERO JOKES!)

### EV "Twelve in Amber Glass — Dex & Yamper" (Autorun entering Map 608)
```
(BGM cuts to dead silence—only the low, hollow wind and soft crystal chiming.)
(Lowlight is unrecognizable. A towering dome of smoking violet-amber Bleed static swallows the alley. Inside it stand TWELVE ordinary citizens—Frozen solid in clear amber glass mid-motion.)
(A mother reaching toward a clothesline. An old baker mid-laugh. And five paces down the bricks—DEX.)
(Soda crate tucked under one arm. Mouth open mid-sentence, smiling toward the corner where he promised to finish his story tomorrow. Completely, utterly frozen in shining amber glass.)
(CURLED TIGHTLY AGAINST DEX'S FROZEN GLASS SHOES LIES HIS LITTLE YAMPER.)
SE: cry_yamper_whine
(It presses its nose against his ankle, whining softly, trembling in the soot—refusing to move an inch.)
(No one else can cross the blinding Veil at the alley mouth. You step straight through the static untouched, kneel beside Yamper, and lay your bare palm against Dex's glass sleeve.)
(Beneath the crystal... a faint, impossible warmth pulses back.)
(At the edge of the alley, Rook stumbles to a halt clutching his scorched, flickering Rotom. He stares past the smoke at Dex—and at the little Yamper crying against his frozen shoes.)
(Rotom's cracked red recording light blinks weakly one last time.)
(Rook's voice collapses—bare, hollow, stripped of every camera in the world.)
[portrait: ROOK, crying] ...Turn it off.
[name: Rook] Rotom. Turn it off.
(The red light clicks dark.)
```

### EV "Sovereign Valen Corrigan & The Mandate" (Autorun, Alley Mouth)
```
(The crowd parts in hushed awe. Walking calmly through the ash in plain white Sovereign's robes comes VALEN CORRIGAN—broad-shouldered, close-cropped white hair, a SINGLE GREY GLOVE pulled tight over his left hand.)
(Valen stops at the Veil's edge and extends his gloved left hand toward the static. Where the cuff shifts a fraction of an inch—a cold glint of solid crystal gleams beneath the linen.)
(Then Valen's eyes lift—and lock straight onto YOU, standing completely untouched in the center of the blinding Bleed dome beside Dex's Yamper.)
WAIT 60
(He stares one beat too long. Something ancient and exhausted passes behind his eyes.)
[portrait: VALEN, neutral] ...Every ten years Velmora endures.
(He turns away from you toward Aurelian Voss, who waits respectfully behind Commander Marchetti's Bastiodon line.)
[portrait: VALEN, neutral] Chairman Voss. Meridian Concord is granted the Emergency Security Mandate.
[name: Valen] Keep the lights on across Zenith and the northern roads. Keep the peace.
[portrait: VOSS, neutral] You have my word, Sovereign.
(A Directorate officer steps forward with a brass clipboard as you walk back out of the Veil.)
[name: Directorate Officer] Challenger—you were inside Spire Vault when the Zap Plate broke.
[name: Directorate Officer] For the official Accord record: who shattered it?

> "The Mourner broke the Plate."
  pf_choose(:ch5_lowlight_testimony, :mourner)
  pf_standing_add(:MERIDIAN, +2)
  pf_standing_add(:HOLLOW, -2)
  (Silently flags :ruin_seed_lumen for future Ruin Route tracking.)
  (Larch lowers her eyes in silence. Marchetti makes a brisk check on her slate.)
> "Someone else in a mask slammed a Meridian-built Splitter onto it—the Mourner tried to stop them."
  pf_choose(:ch5_lowlight_testimony, :splitter)
  pf_standing_add(:HOLLOW, +2)
  pf_standing_add(:MERIDIAN, -2)
  (Larch exhales one quiet breath: "Good." Commander Marchetti's eyes narrow sharply—noting the word "Splitter" in her private pocket book.)
> "I don't know. It happened too fast."
  pf_choose(:ch5_lowlight_testimony, :unknown)
  (The officer closes his slate without comment.)
```

### EV "Gym 5 Closed & 3 A.M. in the Ruined Vault" (Autorun)
```
(Outside Lumen's darkened Circuit Gym, Rook pulls the heavy steel shutters down himself and turns the deadbolt. His shoulders shake once—Tamsin steps quietly up beside him in the dark and rests her hand on his sleeve without a word.)
[portrait: ROOK, sad] Sorry, \PN... I can't battle. Not tonight. Not while that kid's still standing in the alley.
[name: Rook] Come back when the lights stop shaking. I'll owe you a real match.
(Gym 5 — Rook Calder — remains locked until Act II, Chapter 6!)
(Cut to 3:00 a.m. in the smoking ruins of Meridian's Plate Vault. Alone by flashlight, Professor Imelda Larch kneels over a shard of cracked lattice glass, her scanner whispering thin static.)
[portrait: LARCH, sad] ...No. Look at the stress lines.
[name: Larch] The Zap Plate was already fracturing before tonight.
[portrait: LARCH, shocked] Something I built has been drinking from it for ten years...
```

---

## INTERLUDE I — "Lamplight" (Playable as Kestrel · Ferrow's Landing Lighthouse `105/106`)

### EV "The Sea-Chest & The Blazing Light" (Autorun — Control shifts to KESTREL!)
```
(Same night. Sea-rain lashes the windows of Ferrow's Landing Lighthouse. Upstairs, Hesper Vane sleeps in her chair. Down in the lamp-room, Kestrel opens an old iron-bound sea-chest he was forbidden to touch.)
(Folded neatly beneath brass charts lies a sheer black Ghost Warden's veil smelling faintly of dried lavender.)
(FLASHBACK — SILENT WHITE LIGHT:)
(Six-year-old Kestrel stands on wide marble steps. Blazing prismatic light tears down from a shattered dome! His veiled mother—Morwen Vane—sprints straight into the blinding glare toward a tiny, five-year-old child clutching a ribbon—)
SE: glass_shatter_echo
(Kestrel gasps awake on the timber floor, hand pressed hard over his sternum.)
[portrait: KESTREL, shocked] ...Again. That same kid in the light. Who WERE you—?
(A sudden, chill crystalline screech echoes up the lighthouse stairwell! A Bleed-touched wild HAUNTER phases straight through the stone wall, eyes flashing violet!)
(Kestrel snaps his antique Poké Ball open—Honedge floats into the lamplight. This time, Kestrel doesn't shout.)
[portrait: KESTREL, neutral] ...Hey. Just you and me, all right? Watch my left.
(Honedge's blue sash stays completely still—and settles gently beside his wrist.)

MINI-BATTLE (Playable as Kestrel): KESTREL'S HONEDGE (Lv 39) vs. BLEED-TOUCHED HAUNTER (Lv 37) | Field: :BLEED

(After battle, Kestrel folds Morwen's veil gently into his travel pack and pulls her too-big black coat over his shoulders.)
[portrait: KESTREL, neutral] Lumen's lights just went out on the horizon.
[name: Kestrel] If you're alive out there, Mum... I'll find you.
```

### END OF ACT I
```
(Fade to black. Soft piano chords.)
pfm_card: END OF ACT I — "THE LAST FERRY"
(Act II opens in Chapter 6 — "Static in the Dark" — with Player Level Cap 44 unlocked!)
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
