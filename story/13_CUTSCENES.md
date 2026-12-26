# Story Bible 13: Cutscene Storyboards & Advanced Animations

> **SUPERSEDED (2026-12-26).** This is the story before the December reboot: do not build, cite or review from it. The built story is `story/50` to `70_REBOOT_SCRIPT_*.md`; the story that ships is v8 (`CANON.md` section 3). See `CANON.md` at the repository root.

> **Reboot Lock (2026-12-07 Story Reboot):** Shot-by-shot storyboards for `plugins/Prismfall Cutscenes/` (`014_Portraits.rb`, `017_AdvancedAnimations.rb`, `018_ExpressiveDialogue.rb`, `020_ChapterOpeningCards.rb`).
> **In-Engine Cutscene Law (LOCKED):** **100% in-engine pixel-art choreography — ZERO `.ogv` movies!** Stage every scene directly on its real canon map using pure crisp pixel VFX (zero MS-Paint circles/ovals), zero actor/PC sprite overlap, and zero awkward PC mannequin presence.
> **100% Pokémon-World Soul Law:** Every single battle shockwave, trap, sabotage, sacrifice, and war clash below runs exclusively through **Pokémon, Moves, Poké Balls, Plates, Synchro-Collars, and Lattice fields** — strictly no real-world mundane weaponry anywhere!

---

## Portrait & Expressive Dialogue Engine Rules (`014_Portraits.rb` & `018_ExpressiveDialogue.rb`)

- **Face Mode (Default for Main Cast `CAST`):** Framed Desolation-style 96×96 close-up portrait (`>= 79%` opaque fill) beside the message box (`[portrait: NAME, expression]` / `\pf[NAME,expr]`). **Portraits are `0px` static (zero typing bounce/bob)** — new speakers fade in (`0.10 s`), new expressions cross-fade, previous speaker stays dimmed on the opposite side.
- **1-Portrait Policy (Non-Main Cast):** Only `Prismfall::Portrait::CAST` receives multi-expression sets; every non-main named character uses **ONE** portrait (`ID.png`), and generic NPCs/trainers/guards stay plain `[name: X]`.
- **Speech Bubble Mode (Rare, Opt-In Comic/Dramatic Beats):** Round portrait with tail pointing to the map actor (`[bubble: NAME, expr, emote]` / `\pfb[...]`). Use sparingly (~a handful per chapter, **NEVER inside No-Jokes Zones**).
- **Emote Balloons (Natural Restraint):** `[emote: kind]` / `\pfe[kind]` (`exclaim, double_exclaim, question, dots, anger, sweat, heart, idea, music, jolt`). **Hard cap: `<= 3` per conversation** (`0` in somber/tragic scenes).
- **Chapter Opening & Act-End Cards (`020_ChapterOpeningCards.rb`):** Acts close on `pfm_card` (`END OF ACT`), then advancing `V102` automatically triggers the next chapter's opening card (`CHAPTER CARD: Chapter n, "Title"`). Never print `(bracketed stage directions)` as dialogue boxes — play them as movement/SE/VFX (ONLY `WARNING:` alerts allowed via `speech pf warning.png` + `pf_warn_icon.png`).

---

## 1. KAI-1 — Kaito's Gym 1 "Zero Seals — 5-Ball Veteran-Swap" (Ch1, Accord Proving Ring; ~24 s)

**Staging:** On the sunlit cedar floor of the **Accord Proving Ring** (Gym 1, `on_map: true`). All sprites are overworld-scale acting sheets with crisp pixel Poké Ball arcs and crimson recall beams. **Direct visual counterpart to `FH-5` (Ch20 QF Lv 95 Full Veteran Rematch, 180 hours later!).**

| # | Camera | Sprites / Action | Pixel VFX & Audio | Text |
|---|---|---|---|---|
| 1 | Wide dojo entrance pan (3 s) | Sunbeams cross timber planks. **Kaito Ren** stands center-ring, knuckles wrapped. Behind him in a crisp semicircle stand **all six of his veteran titans**: `Machamp`, `Conkeldurr`, `Hawlucha`, `Mienshao`, `Breloom`, and **`Sawk`** | Dust motes drifting in golden sunbeams; soft cedar creak; dojo wind BGS | — |
| 2 | Mid-close on Kaito & PC (3 s) | PC steps onto the challenger chalk line. Kaito looks down at the gleaming Meridian Badge Case on the PC's hip — **all 18 slots empty (`0` seals)** | Soft metallic glint on empty case; quiet pause | Kaito: *"Zero seals. You don't temper new iron under a master's hammer."* |
| 3 | Wide across Kaito's back row (3.5 s) | Kaito raises five Poké Balls between his fingers in one practiced snap. **Five crisp crimson recall beams** lance back simultaneously into `Machamp`, `Conkeldurr`, `Hawlucha`, `Mienshao`, and `Breloom` | 5 crisp pixel crimson beams + pixel flash bursts (`SE: Ball_Recall.ogg` staggered 4 frames apart); the 5 titans dissolve cleanly into red light | — |
| 4 | Close on Kaito's obi belt (2.5 s) | Kaito clips the 5 veteran balls behind his waist, turns his wrist, and fans **5 fresh rookie Poké Balls** forward in one smooth martial sweep | Crisp cloth snap + 5-ball metallic click; slight camera zoom-in | Kaito: *"Five rookies for five lessons. Earn your stance."* |
| 5 | Wide ring deploy (3.5 s) | Five pixel Poké Ball arcs bounce cleanly onto the cedar floor and burst open in white-gold sparks — deploying **`Tyrogue`**, **`Mankey`**, **`Riolu`**, **`Pawmo`**, and **`Combusken`** in eager ready poses! | Crisp pixel burst stars (`SE: Ball_Throw.ogg` ×5); rookie cries ripple across the floor | — |
| 6 | Close on **Veteran `Sawk`** (4 s) | Beside Kaito, veteran **`Sawk`** does **NOT** return to a ball. It steps straight forward past the five rookies onto the center chalk mark, grips both ends of its black belt, and **snaps the knot tight** | Sharp cloth-crack SE; pixel-crisp **Sturdy** amber-white aura ripples off Sawk's feet; 2 px screen thud | — |
| 7 | Two-shot: Kaito & Sawk (3.5 s) | Kaito rests a wrapped hand briefly on Sawk's shoulder with a faint, proud smile. The 5 rookies line behind Sawk as the battle transition locks in | Sunbeams flare bright; Gym 1 battle intro cue | Kaito: *"Sawk stays. He wants to see if you stand back up when he hits you."* |

**Post-Battle Mini-Beat (`KAI-1B`, 6 s):** After winning Badge 1 (Promise Seal), Kaito's young **`Riolu`** trots up to the PC, stares straight at the PC's chest scar, emits a soft blue pixel Aura-ripple (`Aura_Pulse`), and lets out a startled whine — foreshadowing **Marrowgate (Ch13)** and the **Legend Plate shard (Ch17)**!

---

## 2. DOR-1 — Dorian's Gym 2 Meloetta Grand Stage Entrance (Ch2, Saltmere Playhouse; ~18 s)

**Staging:** **Pell Playhouse** (`Map 154`, `:GRAND_STAGE`, `on_map: true`). Velvet curtains closed; **Juno** cheering from row two with salt-caramel; Smeargle, Chatot, Hisuian Zorua, Ditto, and Kecleon waiting in the wings.

| # | Camera | Sprites / Action | Pixel VFX & Audio | Text |
|---|---|---|---|---|
| 1 | Wide auditorium pan (3 s) | House oil-lamps dim gently to warm amber. The brass bell rings three times | Warm dimmer tint; 3 theater bell chimes | — |
| 2 | Center stage (3.5 s) | **Dorian Pell** taps his silver-topped cane once. The crimson velvet curtain sweeps upward in crisp layered frames — revealing painted painted-sea backdrops and glowing footlights | Footlight pixel spark cascade; audience cheer BGS; Juno jumps in her seat | Dorian: *"Enter, stage left, our brave challenger! Your first audience!"* |
| 3 | Tilt up to royal balcony (4 s) | A soft emerald-gold ribbon of musical notes drifts down from the rafters. **`Meloetta` (Aria Forme)** glides down onto center stage, twirling once as Dorian's five supporting artists step out of the wings in spotlight beams | Crisp pixel eighth-note & stave sprites; `Meloetta` melodic cry (`Relic Song` motif!) | — |
| 4 | Close two-shot: Dorian & Meloetta (3.5 s) | Dorian sweeps a theatrical bow; Meloetta pirouettes gracefully onto the footlight apron, ready to shift into Pirouette Forme mid-duel | Gold spotlight bloom; `:GRAND_STAGE` cue | Dorian: *"Remember, darling — in Saltmere, we make our own miracles!"* |

---

## 3. SHAT-1 — The Lumen Zap-Plate Shatter & Lowlight Aftermath (Ch5, Spire Vault → Lowlight Alley; ~55 s)

**Staging:** Act I Climax (`NO-JOKES ZONE`). Part A on **Meridian Spire Plate Vault** (`:NEON_GRID → :BLEED`); Part B on **Shattered Lowlight Alley (Map 608)**. **100% Pokémon-native Plate-Splitter catastrophe.**

| # | Camera | Sprites / Action | Pixel VFX & Audio | Text |
|---|---|---|---|---|
| 1 | Vault wide (3.5 s) | Inside Meridian Spire's glowing Lattice cradle floats the golden **Zap Plate**, webbed in humming blue power-cables. **The Mourner** reaches toward the shackles with **Trevenant** shielding the doorway | Electrical hum BGS; blue Lattice pixel arcs | — |
| 2 | Quick cut right (3 s) | Masked mole **Sable** darts out from behind a conduit pillar and clamps a jagged obsidian **Plate Splitter** directly onto the Zap Plate's rim! | Metallic clamp SE; violent violet spark surge | Mourner: *"No — STOP!"* |
| 3 | Extreme close on Zap Plate (3.5 s) | A hairline fracture spiderwebs across the Zap Plate. **The Mourner** lunges and catches the cracking Plate barehanded — thick white smoke pours off his leather glove! | Blinding white-violet pixel flash; 8 px screen shake; glass-shatter roar | Mourner: *"No — no — what did you DO?!"* |
| 4 | Wide vault chaos (4 s) | A violet-gold Bleed shockwave blasts outward along the conduits. **Rook's `Rotom`** takes a direct static arc mid-broadcast and drops twitching into Rook's panicked hands; a massive vault **`Electivire`** swells with jagged crystal static (`:NEON_GRID → :BLEED`) | Screen tint flips neon-gold → violet Bleed; Rotom glitch-static SE; Electivire roar | Rook: *"Rotom?! Hang on—!"* |
| 5 | *(Plays post-Electivire Boss)* Slow fade into **Lowlight Alley (608)** (6 s) | Smoke curls through a dead neon alley. Twelve ordinary townspeople stand frozen mid-motion in translucent amber crystal — **Dex** mid-sentence with his Fizzbolt crate on his hip | All BGM cuts to absolute silence except faint wind and crystal chime | — |
| 6 | Slow push-in on Dex's shoes (6 s) | **Curled tightly against Dex's frozen glass shoes lies his tiny `Yamper`**, ears flat, pawing once gently at the glass ankle and whining softly — refusing to leave | Soft pixel dust motes; `Yamper` quiet low whimper SE | — |
| 7 | Track PC & Rook (6 s) | PC walks calmly through the blinding Bleed Veil without flinching, kneeling beside Yamper. At the alley edge, **Rook** stops dead, staring at Dex and Yamper. His hands drop to his sides | Camera lens-flare from Rotom's cracked screen dies out to black | Rook: *"...Turn it off. Rotom. Turn it off."* |
| 8 | Wide alley edge (6 s) | **Sovereign Valen Corrigan** enters in white robes, pulling off his grey glove an inch to test the Veil — revealing glittering crystal on his wrist — then freezing as he sees the **PC standing untouched inside the glass** | Slow, heavy low-string chord | Valen: *"You were inside when it broke. And you're... standing."* |

---

## 4. IRON-1 — The Ironreach Conclave Unmasking (Ch9B, Ironreach Pit Arena; ~45 s)

**Staging:** **Ironreach Pit Arena** (`:COLOSSEUM → :BLEED`, hosted by **Kaito Ren**). Ten thousand spectators in stone tiers; **Juno** in the front row shielding chalk-girl Nell; **Kestrel** beside the PC. (`NO-JOKES ZONE`.)

| # | Camera | Sprites / Action | Pixel VFX & Audio | Text |
|---|---|---|---|---|
| 1 | Wide Pit overhead (3 s) | Lamps die across the arena. On the central reliquary pedestal, Sable's hidden **Plate Splitter** pulses critical violet around the **Fist Plate** | Red-violet alarm strobe; crowd gasp | — |
| 2 | Center ring (3.5 s) | The Splitter detonates half the Fist Plate's Imprint! A jagged wave of razor crystal races directly toward the lower stands where **Juno** throws her arms around Nell | `:COLOSSEUM → :BLEED` pixel ripple; roaring shatter SE; 7 px shake | PC's allies / Rook: *"JUNO! GET BACK!"* |
| 3 | Cut: front row (4 s) | **The Mourner** vaults off the reliquary step between Juno and the crystal wave! His towering **`Trevenant`** plunges its roots straight through the stone floor, raising an interlocking timber shield wall that absorbs the blast | Pixel root-eruption sprites; violent crystal impact spray | — |
| 4 | Extreme close on the Mourner's mask (4 s) | A stray crystal lance clips the Mourner's **ash-bark mask**. In slow motion, a white crack splits the mask down the bridge of the nose — both halves tumble onto the chalk floor beside a crushed Verdance lily | Slow-mo (`0.4x`); crisp wood-snap SE; total silence drops across ten thousand people | — |
| 5 | Reaction two-shot: Kestrel → Juno (5 s) | Revealed beneath the mask, bleeding and half-glassed at the shoulder, stands **Uncle Rowan Ashby**. **Kestrel** drops straight to his knees (*not Morwen*). Three paces away, **Juno** trembles violently | Close zooms; zero music; ringing silence | Juno: *"...Uncle Rowan?"* / Kestrel: *"...It's not her."* |
| 6 | Wide Pit floor (5 s) | **PC** walks straight through the glowing Bleed dust untouched to pull Rowan free as Meridian's iron **`Bastiodon`** and **`Magnezone`** units surround the crater in lockstep. **Valen** descends the stairs watching only the PC | Bleed dust slides harmlessly off PC's shoulders | Valen: *"Come to Verdance. There's a seat to fill — and I think you should see what it costs."* |

---

## 5. THAW-1 — The Thaw & Kyogre Awakens (Ch11, Lake Rime; ~38 s)

**Staging:** **Rimeholt & Lake Rime** (`:FROZEN_LAKE → :WATER_SURFACE`, `on_map: true`). Night snow; Meridian geothermal heat-towers glowing overloaded orange along the ice shelf.

| # | Camera | Sprites / Action | Pixel VFX & Audio | Text |
|---|---|---|---|---|
| 1 | Wide Lake Rime (3 s) | Meridian heat-towers surge bright crimson; **Anja's `Mamoswine` & `Lapras`** herds rear and howl toward the black ice | Steam vents hiss; deep sub-bass groan from beneath the lake | Anja: *"Get off the lower shelf! NOW!"* |
| 2 | Overhead crack sweep (3.5 s) | A cathedral-loud thunderclap splits the glacier down the middle! Half of Rimeholt's fishing piers tip into churning dark water | Crisp pixel ice-fracture lines racing across tiles; 8 px shake; `:FROZEN_LAKE → :WATER_SURFACE` | — |
| 3 | Cut: black water trench (4.5 s) | Beneath the churning foam, **two vast glowing cyan markings** ignite — and an overworld-scale **Primal `Kyogre`** breaches the surface, drowning the sky in torrential Primal rain! | Full-screen rain sheet; lightning strobes; deep oceanic roar (`Kyogre` cry!) | — |
| 4 | High wide east (4 s) | Vast storm-fronts tear east over the Mast Glacier toward Ossaria's dunes — flashing briefly onto **Dominar Hrothgar's** flooded Ashkaar dragon-camps! | Wind-sheared rain parallax; distant thunder | Field Notes: *"The Sleeping Whale has woken — and the sand is drowning."* |

---

## 6. MIND-1 — Antumbra Mindscape: AF 290 Memory Recovery (Ch13, Lucent Athenaeum; ~40 s)

**Staging:** **Lucent Athenaeum `:MINDSCAPE`** dissolving seamlessly into dream-lit **Lower Crownhaven Basilica, AF 290**. Desaturated golden-white palette with soft dream-vignette.

| # | Camera | Sprites / Action | Pixel VFX & Audio | Text |
|---|---|---|---|---|
| 1 | Slow fade from `:MINDSCAPE` (4 s) | **Ilsa's `Hatterene`** parts a shimmering lilac veil. Crownhaven Basilica materializes in warm bell-lit gold: **five-year-old PC** playing happily on the steps beside **six-year-old Kestrel** while **Ines** sings in the Prism Choir loft | Soft chime melody; golden dust bloom | Child-PC: *"Mum's singing. Do you want to see the light? It's going to hurt."* *(Triggers **Authored PC Speech #1**!)* |
| 2 | Pan behind Choir loft (3.5 s) | Behind the velvet choir curtain crouch brass Meridian collector-dials and a young, eager **Aurelian Voss** in a white coat watching the needles climb | Sunburst brass glint; rising harmonic hum | — |
| 3 | Center Basilica (4 s) | On **Valen's** brow, the Sovereign's Crown blazes white — then cracks with the sound of a shattering bell! A single colorless star-splinter rockets straight into five-year-old PC's chest! | Sharp white flash; crystal-bell shatter SE; 6 px shake | — |
| 4 | Low angle on child-PC (4.5 s) | A Glassfall wave sweeps forty spectators into crystal. Veiled Ghost Warden **Morwen Vane** dives straight over five-year-old PC behind her raised **`Aegislash`**, shielding you as **Valen** cries *"Find the child!"* | Swirling glass petals; golden King's Shield flash | Morwen *(to weeping Ines)*: *"Take them to Edda's boat at midnight. I'll carry the name. Go!"* |
| 5 | Soft fade to dark (4 s) | Morwen's **`Mismagius`** gently waves violet mist across child-PC's eyes like a drawn velvet curtain — snapping back to Lucent's stone floor, where **Ilsa** stands white-faced | Soft lullaby chord fading to silence | Ilsa: *"The man in white was my father."* |

---

## 7. RD-1 — "The Ring Sings" (Ch14, Bastian's Lamp-Room; ~8 s)

**Staging:** On `Map 363` (Cragholm Lift Galleries, Bastian's lamp-room, `on_map: true`), mid-dialogue during `OS_RING_DAY`. Deliberately intimate and quiet — designed to echo when Drowned Aurelia's cradle sings in Ch17!

| # | Camera | Sprites / Action | Pixel VFX & Audio | Text |
|---|---|---|---|---|
| 1 | Close on PC's open hand (1.5 s) | Brann's odd-one-out gold Warden's Ring drops into the PC's palm | Warm lamplight flicker on gold band | — |
| 2 | Extreme close on colorless chip (2 s) | The colorless Crown-stone chip refracts lamplight into **18 crisp pixel hues** fanning out and folding back to clear | 18-hue pixel prism fan (20f out, 20f back); SE: sustained wet-glass harmonic note | — |
| 3 | Mid on PC (2 s) | PC's free hand rises to their sternum scar; a single colorless star-pulse answers under the coat | 1f bright pulse, 30f fade; room desaturates 30% and returns; all 40 miners' lamps flare together | — |
| 4 | Three-shot: Pip, Bastian, Larch (2.5 s) | Pip hops off her crate; half-deaf Bastian lays his palm flat on the vibrating table; Larch lowers her book silently | Glass note fades beneath kettle hiss | *(Resumes dialogue: Pip — "Grandad, it's SINGING!")* |

---

## 8. ECHO-1 — Gravenmoor Chandelure Spirit-Echo (Ch15, Hollow Cathedral; ~35 s)

**Staging:** **Hollow Cathedral** (`:HOLLOW_CATHEDRAL`, `on_map: true`). Blue spirit-candles flickering; **Kestrel**, **Ysolde**, and **PC** center nave. (`NO-JOKES ZONE`.)

| # | Camera | Sprites / Action | Pixel VFX & Audio | Text |
|---|---|---|---|---|
| 1 | Wide nave (3.5 s) | **Kestrel** slams his glowing Meridian Resonance Gauntlet against the Spooky Plate plinth despite Ysolde's plea. **Ysolde's `Chandelure`** flares vivid cobalt-blue while **Morwen's `Mismagius`** begins a haunting resonant chant | Cobalt spirit-fire columns rise from every candelabra; eerie choral chord | Ysolde: *"Not like this, Kestrel—!"* |
| 2 | Full-nave spectral replay (12 s) | Translucent blue spirit-silhouettes act out AF 290 through **Morwen's eyes**: Voss's array spiking, the Crown cracking, Morwen throwing her **Aegislash** over five-year-old PC, smuggling you with Ines onto Edda's boat, and kneeling alone in the empty vestry | Layered blue translucent pixel actors; flickering flame vignette | Morwen-Echo: *"Kestrel. I'm sorry."* |
| 3 | Extreme close on Morwen-Echo (5 s) | Before fading, Morwen's blue silhouette pauses — and **impossibly turns her head to look straight at the PC across ten years** | Soft blue embers drifting upward; total silence | Morwen-Echo: *"Little one. You came back. I told her not to let you."* |
| 4 | Cut to Kestrel (4 s) | The blue flames die. **Kestrel** stares at the PC, trembling violently as his **Doublade** shudders in protest against his glowing Gauntlet | Gauntlet sparks jagged violet (`K6` triggers!) | Kestrel: *"My whole life... and she was saving YOU."* |

---

## 9. ZEK-1 — Zekrom Breakout at Strade Works (Ch16, Cogsworth Foundry; ~25 s)

**Staging:** **Strade Works Engine Core Chamber** (`:FACTORY → :SCRAPYARD`, `on_map: true`), playing immediately after the final bar of Zekrom's liberation boss fight!

| # | Camera | Sprites / Action | Pixel VFX & Audio | Text |
|---|---|---|---|---|
| 1 | Wide chamber (3.5 s) | The final golden Lattice containment pylon fractures under **PC & Rook's** attack! Electric-blue lightning leaps off the cracked **Dark Stone** shell | 4 crisp pixel chains snapping sequentially (`SE: Chain_Break.ogg`); 6 px shake | Rook: *"Back up! Back up—!"* |
| 2 | Low angle center (4.5 s) | Overworld-scale **`Zekrom`** unfurls its massive black wings, tail-generator spinning blinding cyan-blue, and lets out an earth-shaking roar! | Blue-white lightning arcs across iron rafters; `:FACTORY → :SCRAPYARD` debris fall | — |
| 3 | Vertical tilt upward (5 s) | Zekrom pauses for one heartbeat, locking blazing crimson eyes onto the PC's chest shard — then **rockets straight through Strade Works' glass skylight** into Zenith's Stormfront thunderheads! | Shattering pixel glass rain; thunderclap roar; distant cyan silhouette vanishing in clouds | Rook: *"Well... there goes Voss's battery."* |

---

## 10. SUMP-1 — The Sump Raid: Wenlow's Protect Stand (Ch16 Interlude IV, Mirefen Quiet Ward; ~32 s)

**Staging:** **Mirefen Infirmary & Quiet Ward Doorway** (`on_map: true`, playable as **Corvin Mott & Wenlow**). **100% Pokémon-native Synchro-Collar tragedy.** (`NO-JOKES ZONE`.)

| # | Camera | Sprites / Action | Pixel VFX & Audio | Text |
|---|---|---|---|---|
| 1 | Stilt-walk wide (4 s) | Rain pelts Mirefen's glowing marsh. Down the freight lift march Meridian's **Synchro-Collared `Bastiodon` shield-wall**, flanked by snarling **`Houndoom`** packs and humming **`Magnezone`** strike units | Harsh red Synchro-Collar pulse-lights blinking in unison; heavy iron march SE | Directorate Officer: *"Operation Clear Air! Sweep every ward!"* |
| 2 | Infirmary doorway (5 s) | Inside, **Wenlow** (whom players befriended on Ebbmouth's docks in Ch4!) wheels a stretcher carrying a crystallized child toward the rear skiff while **Corvin** guards the far hall. A runaway **collar-overclocked `Magnezone`** breaks lockstep, its Synchro-Collar sparking wild red as it charges an overloaded **`Zap Cannon / Hyper Beam`** straight at the stretcher! | Blinding crimson-gold charge vortex tightening at Magnezone's eye; high-pitched collar-overload shriek | Wenlow: *"Wait — stop! That's a child! This is a HOSPITAL—!"* |
| 3 | Close on Wenlow & partner (5 s) | **Wenlow** hurls himself and his bruised little **`Chansey` / `Audino`** directly in front of the rolling stretcher! His partner plants its feet and throws up a shimmering green pixel **`Protect`** dome! | Translucent emerald hex-barrier pixel sprite flaring between the stretcher and the beam | Wenlow: *"Hold it! Just hold it one second—!"* |
| 4 | Center impact → **SILENT WHITE-OUT** (6 s) | The collar-overclocked **`Hyper Beam / Zap Cannon`** slams into the Protect dome. Hairline cracks spiderweb across the emerald barrier — **instant silent full-screen white-out!** | ALL audio cuts dead to total silence at peak white (2.5 s hold) | — |
| 5 | Fade in on timber floor (6 s) | Smoke drifts lazily across wet boards. Only three sounds break the silence: the **fading electrical crackle of a burnt-out Synchro-Collar snapping loose**, the rolling clatter of **Wenlow's dropped bandage tin**, and **Corvin's shaking gloved hands** reaching through the dust | Zero music; single quiet tin-clatter SE | — |

---

## 11. WAR-1 — "The Beam Clash on the Glass Dunes" (Ch19, Map 926; ~95 s)

**Staging:** On `Map 926`, **The Glass Dunes** (`on_map: true`). **100% Pokémon-Native War!** Overworld-scale **Primal Kyogre** (left/west) and **Reshiram** (right/east); Isenmar's **Mamoswine/Walrein/Lapras/Cryogonal** ranks (bearing **Never-Melt Ice / Frost-Plate Shards**) on the Rimed Sands; Ashkaar's **Salamence/Flygon/Haxorus/Dragapult/Hydreigon** wings over the Siege Camp; Duneholt's **bone-carters** under their white banner on the center ridge.
**Variants:** `A` = `WAR_STOPPED` · `A'` = `WAR_BOTH_BROKEN` · `B` = `WAR_ASHKAAR_WON` · `C` = `WAR_ISENMAR_WON` · `legends: false` (`:war_legend = :neither` swaps Shots 2–5 to **Sigrun's Mega Salamence** vs. **Anja's Mamoswine / Marisol's Gyarados**!).

| # | Camera | Sprites / Action | Pixel VFX & Audio | Text |
|---|---|---|---|---|
| 1 | Wide slow pan left→right (4 s) | Isenmar: Mamoswine glacier-sledges, Walrein & Cryogonal storm-weavers glowing with Frost-Plate shards, Thane Eirik in front. Center: bone-carters' white banner. Ashkaar: Salamence/Dragapult/Hydreigon sky-column, Dominar Hrothgar on the earthwork | Snow overlay left, ember overlay right; blowing sand at center seam | — |
| 2 | Low angle on dunes (3 s) | The Northern Sea stands up on the horizon! **Kyogre's flood-sea** rolls across the dunes as overworld-scale **Primal `Kyogre`** rises out of the surge | Torrential rain; blue tint; deep tidal roar | Eirik: *"Isenmar! The sea has come to the sand!"* |
| 3 | Siege Camp earthwork (2 s) | Hrothgar raises the **Light Stone** — it splits white as **`Reshiram`** unfolds colossal white wings overhead | White flash; orange heat-haze right; rain hissing to steam | Hrothgar: *"Then let it remember fire!"* |
| 4 | Vertical split-screen (2 s) | Left: Kyogre gathers a radiant **`Origin Pulse`** orb; Right: Reshiram's tail-turbine roars white-blue for **`Blue Flare`** | Inward charge particles both sides; rising harmonic whine | — |
| 5 | Wide dunes (1.5 s) | Both fire! **`Origin Pulse`** (left) and **`Blue Flare`** (right) tear across the flooded dunes, fusing wet sand into glowing glass beneath them | Twin pixel beam sheets (12f extend); luminous glass-trail tiles | — |
| 6 | Hard zoom center (3 s) | **BEAM CLASH!** The beams lock over the waterline, shoving left then right as a glowing circle of rainbow steam-glass expands outward | Pulsing clash-orb sprite; 6 px shake; white strobe every 8f | — |
| 7 | Dune surface cut (2 s) | Breaking flood-waves freeze mid-curl into jagged crystal glass; trainers and Pokémon on both vanguards drop flat | Steam clouds; glass-crackle SE; `:BLEED` shimmer | Scout: *"The Steamline! It's coming this way!"* |
| 8 | High wide pull-back (3 s) | A swelling Bleed dome rises over both front ranks, crystallizing the bone-carters' white banner where it stands | Expanding prismatic pixel dome | — |
| 9A | Ground track right (4 s) | **PC walks straight into the Bleed dome alone** with their starter beside them, chest glowing colorless white, dimming the crystal storm around every footstep | Colorless halo dims Bleed tiles in circle around PC | *(No text; footsteps crunching on glass)* |
| 9B/9C | Mount/boat track (4 s) | PC swoops in atop Sigrun's **Salamence** (B) or rides the prow of Marisol's **Lapras/Gyarados** flood-sled (C) | Same colorless glow | Sigrun (B): *"Hold on!"* / Marisol (C): *"Tides take it, kid, NOW!"* |
| 10 | Close on PC under beams (3 s) | PC raises one hand; colorless Legend-shard light rises straight into the clash-orb | Colorless shock-ring; both beams desaturate to pure white | — |
| 11 | Center (3 s) | The clash-orb collapses into one falling light-mote; both beams gutter out in absolute quiet | All FX cut to silence; single crystal chime; rain turns to gentle snow | — |
| 12 | Two-shot (4 s) | **Kyogre** and **Reshiram** look down at the PC together. Kyogre sinks back into its receding flood-sea; Reshiram banks skyward toward Crownhaven | Receding water tiles; heavy wingbeat gust | Field Notes: *"It looked at me as if I were very small and very familiar. Again."* |
| 13A | Wide glass plain (5 s) | **Sigrun** lands on one side of PC, **Anja** (or Marisol) walks out on the other; both face their rulers | Falling snow; zero music | Sigrun: *"Father. Enough."* / Anja: *"Eirik. Enough. The Boon will settle it."* |
| 13B/C | Wide (5 s) | Defeated host falls back behind Skaldfast (B) or Siege Camp earthworks (C); victor's banner rises | Drifting smoke | Victor: *"It's done."* / Loser's Warden: *"I'll remember which side you stood on."* |
| 14 | Cut: sandstone mesa (4 s) | **Dr. Quent** and Meridian technicians fold brass telemetry tripods, beaming | Sunburst glint | Quent: *"Lovely reading. Simply lovely."* |
| 15 | Slow sunrise fade (3 s) | Cooling rainbow glass plain; bone-carters plant a fresh white banner at the edge | Distant wind | Larch *(radio)*: *"That wasn't a battle to them. That was a calibration."* |

---

## 12. Festival Highlight Cutscenes (`FH-1` through `FH-6`, Ch20 Prism Arena)

### `FH-1` — Juno vs. Kestrel (R16/QF)
- **Variants:** `A` (Redeemed-track Kestrel closes fist and refuses to trigger the Gauntlet: *"...Not on you."*) · `B` (Fallen Kestrel triggers Gauntlet, snapping field to `:HOLLOW_CATHEDRAL`) · `C` (Juno wins honestly if both Bonds ≥ 5: *"Huh. Verdance grew teeth."*).
- 5 shots (~25 s): Banner entrance → Tsareena Trop Kick vs. Aegislash Shield → Gauntlet decision (`3A`/`3B`) → Sacred Sword vs. High Jump Kick clash → Post-match hand offered (`5A`) / Ogerpon stepping between (`5B`) / Kestrel laughing surprised (`5C`).

### `FH-2` — Sigrun vs. Valen (Default SF)
- 6 shots (~28 s): Sigrun in dragonhide vs. gloveless Valen (*"Yield the Light to me, old man. Spare the child."*) → Valen shakes head (*"I won't spend you."*) → Salamence Draco Meteor vs. Zygarde 50% → Crystal creeps to Valen's collarbone as green Cells converge → **Zygarde Complete** writes `Core Enforcer` Z across the floor → Valen catches himself on one knee; furious Sigrun offers him her arm (*"You beat me with an arm made of glass."*).

### `FH-3` — Anja vs. Sigrun ("The Truce Match", Isenmar vs. Ashkaar)
- 5 shots (~24 s): Split stands furs vs. scarlet → Mamoswine vs. Salamence → Clean **Ice Beam vs. Flamethrower** beam clash → `4A` (`WAR_STOPPED`: both drop beams simultaneously and clasp forearms: *"Flip for it?" / "Toes."*) · `4B` (Ashkaar win) · `4C` (Isenmar win) → Stands react.

### `FH-4` — Nyx vs. Rook ("Above and Below", Nadir vs. Zenith)
- 5 shots (~25 s): `:NEW_MOON` darkness meets `:NEON_GRID` glow as Sumpborn cheer in the cheap seats → Rook's Toxtricity riffs while Nyx's "Honchkrow" fires **Night Daze** → Illusion shatters revealing **`Zoroark`** as Rook laughs aloud → Nyx looks up at Voss's box (*"That one was for the Sump."*) → Cheap seats erupt; **Kaito** stands up quietly and Directorate officers sit back down. *(Variant: if `:ch17_nyx = refuse`, injured Nyx stumbles and Rook lowers Toxtricity's guitar: "Not filming this bit.")*

### `FH-5` — KAITO REN'S FULL VETERAN REMATCH (`Lv 95`, Ch20 Quarterfinal — Mirror of `KAI-1`!; ~22 s)
**Staging:** **Prism Arena** (`:COLOSSEUM` tile shift, `on_map: true`). Deliberately mirrors **`KAI-1`** shot-for-shot — then breaks the pattern for goosebumps!

| # | Camera | Sprites / Action | Pixel VFX & Audio | Text |
|---|---|---|---|---|
| 1 | Wide Prism Arena entrance (3.5 s) | **Kaito Ren** steps onto the arena chalk line. Behind him stand **all six veteran titans**: `Machamp`, `Conkeldurr`, `Hawlucha`, `Mienshao`, **`Sawk`**, and — towering at Kaito's right hand — his Ch1 `Riolu`, now fully evolved into **`Lucario`**! | Crowd roar swells; golden stadium spotlights | — |
| 2 | Close on PC's badge case (3 s) | Kaito looks at your hip: **all 18 seals glowing in full harmonic light**. Kaito touches the five Poké Balls on his belt... **and lets his hand fall empty.** ZERO recall beams! | Subtle 18-color shimmer on badge case; audience hushes in recognition | Kaito: *"Zero seals to eighteen. No trainees today."* |
| 3 | Two-shot: Veteran `Sawk` & `Lucario` (4 s) | Veteran **`Sawk`** snaps its black belt tight just like Chapter 1 (*Sturdy* flash!). Beside it, **`Lucario`** meets the PC's eyes calmly — zero flinching at gates, pure steady cyan Aura! | Dual pixel aura flare (amber Sturdy + cyan Aura!) | — |
| 4 | Close on Kaito's Warden's Ring (4 s) | Kaito raises his wrapped fist; his keystone flares, wrapping **`Lucario`** in radiant prismatic light — **`Mega Lucario`** emerges roaring across the ring! | Crisp pixel Mega Evolution ribbon burst; stadium erupts | Kaito: *"No holding back. Stand up one more time, kid!"* |

### `FH-6` — KESTREL TEARING OFF THE GAUNTLET (`K8` Mid-Battle, Ch20 Semifinal; ~24 s)
**Staging:** **Prism Arena** (`on_map: true`, mid-Semifinal at the first field-cycle on Redeemed track!).

| # | Camera | Sprites / Action | Pixel VFX & Audio | Text |
|---|---|---|---|---|
| 1 | Center arena mid-duel (3.5 s) | Kestrel's **Meridian Resonance Gauntlet** flares harsh artificial gold, warping the field tiles unnaturally. Beside him, his evolved **`Aegislash` ("Morwen")** hovers back two steps, steel rings trembling in sharp protest! | Jagged artificial gold spark surge; Aegislash metallic shudder SE | — |
| 2 | Close on Kestrel's left hand (4 s) | Kestrel stares down at the humming Meridian metal — then at **Aegislash** refusing his grip. His jaw locks. With his bare right hand, **Kestrel rips the latches open, tears the glowing Gauntlet clean off his wrist, and hurls it spinning off the arena floor!** | Sparking metal clatter SE as Gauntlet hits the outer moat and dies out; stadium gasps then roars! | Kestrel: *"Ten months ago I told you I don't do fair fights. Turns out I lied. If I beat you, I beat YOU!"* |
| 3 | Close on **`Aegislash`** (4.5 s) | The instant his bare palm opens, **`Aegislash`** chimes in pure radiant gold, glides straight forward, and **settles its hilt cleanly into Kestrel's ungloved hand for the very first time!** | Warm golden pixel halo; resonant bell chime SE | — |
| 4 | *(If wearing Morwen's Ring)* Wide clash (4 s) | Kestrel raises his mother's Warden's Ring — answering his **`Scizor`** into **`Mega Scizor`** as the arena board flips his affiliation line to **`TEAM COMPOST`**! | Prismatic Mega burst; Juno cheers in tears from the stands | Kestrel: *"Mum. Just this once. Answer me."* |

---

## 13. ARC-1 — The Hijack, Valen Holding the Ring & 18-Plate Arceus Finale (Ch21, Prism Arena; ~75 s)

**Staging:** **Prism Arena / Temple-Arena of the Blessing** (`:PRISM_ARENA → :BLEED`, `on_map: true`). (`NO-JOKES ZONE`.)

| # | Camera | Sprites / Action | Pixel VFX & Audio | Text |
|---|---|---|---|---|
| 1 | Coronation center (4 s) | As Valen lowers the Sovereign's Crown toward PC, golden Lattice rings erupt beneath the arena stone! Eighteen chains lock onto the Plate pylons as the giant golden **Keystone Cradle** rises under the floor | Blinding gold grid ignition; 18-note discordant scream; 7 px shake | Voss: *"You carried my key through eighteen doors. Let me show you what it opens."* |
| 2 | Rapid 11-Lamp Allies Montage (14 s) | Quick 1.5 s cuts (only unlocked allies fire!): **Rook** killing Lumen's grid; **Tamsin's Galvantula** catching crystal in silk nets; **Nyx's Umbreon & Weavile** slicing Meridian relays; **Magnus** pulling the safety governor; **Marchetti** halting the Directorate; **Sigrun & Reshiram** (+ Isenmar/Ashkaar hosts!) clearing the sky; **Marisol & Edda** evacuating Lower Crownhaven; **Kaito** holding the gate! | Snappy wipe transitions; Larch's 11-lamp console flickering red one by one | Rook: *"Kinda pretty."* / Magnus: *"No machine I built will kill a child."* / Marchetti: *"Not for this."* |
| 3 | Sky rift open *(post-Voss boss)* (6 s) | White sky tears open overhead. Enormous, agonized **`Arceus`** is dragged down into eighteen golden locks as `:PRISM_ARENA` erupts into blinding `:BLEED`! | Blinding sky-white flare; 18 lock-clangs; Judgment beam drops onto Voss's harness (`:ch21_spare_voss`!) | — |
| 4 | Concordance Ring edge (7 s) | Dying **Valen** sets the cracked Crown back on his brow and grips two blazing pylons beside **`Zygarde Complete`**, holding the Bleed shockwave off forty thousand citizens! **Ilsa** (earmuffs gone!) & **Sigrun** plant their hands on his shoulders if reconciled | Crystal ignites pure white along Valen's arms; protective barrier rings | Valen: *"Go. Free it. I'll hold the door — I've had thirty years of practice."* / Ilsa: *"Little owl's got you."* |
| 5 | *(Post-6-Bar Arceus Boss)* Final Lock & Passing (8 s) | Lock 18 snaps cleanly to Celestine's sung **Hymn of Return**. Valen's crystal turns not to glass, but to soft rising white light — leaving the empty Crown resting quietly on the stone | All 18 chains shatter into soft white feathers of light; mournful piano chord | Valen: *"...Little owl."* |
| 6 | Center Arena — Legend Plate Restored (8 s) | PC's chest shard drifts painlessly out, fusing with the Crown's stone into the radiant **Legend Plate**. **Ilsa** projects Arceus's voice across the whole stadium (**Authored PC Speech #4**, `:ch21_final`!) | 18-color aurora overhead; hushed crowd kneeling | Arceus: *"Little light. You have carried me far. I will not take what is not given."* |
| 7 | Homecoming Dawn Montage (12 s) | *(Good Ending)* Arceus ascends in gentle golden rain → **Dex** blinks awake as **Yamper** tackles him into the fizz cans while Rook cries laughing → **Aunt Elin** opens her eyes as Verdance's first autumn leaves fall and Juno's wreath wilts → **Kaito & Mega Lucario** swing Marrowgate's iron gate wide open → A stray scanner beside the PC prints a faint, warm, ordinary color at last | Warm sunrise palette; soft acoustic reprise of Velmora's theme | — |

---

## World-Lead Naming Adoptions (Preserved)
All `WORLD.md` §8–9 map/location names remain locked and adopted: **Pyre Keep** (Cindervault), **Palace of Glass** (Lucent), **Rimed Sands**, **Skaldfast** (Outer Walls, Rime Keep, Great Hall), **Ashkaar Siege Camp**, **Cinder Cape Warfort**, **The Steamline**, **The Glass Dunes** (`Map 926`), **The Dry Tide** (`Map 810`), **Temple-Arena of the Blessing / Meridian Prism Arena**, **Court of Eight Pavilions**, **Ice Vault**, **The Holdfast** (Rimeholt), **Briar Keep** (Verdance), **Sandglass Palace** & **Valley of Tombs** (Duneholt), **Council Spire** (Lumen), **Moon Court** (Underveil), **Accord Proving Ring** (Ferrow's Coast, Gym 1), **the Elector's Lease**, and **the bone-carters**.
