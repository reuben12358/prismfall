# Script: Chapter 13 — "The Mirror, The Trial & The Fault" (Glass Road, Antumbra, Lucent Athenaeum, Mindscape, Gym 12 Ilsa Marr, Ilsa vs. Sigrun, Rowan's Tribunal, Kaito's Marrowgate Revelation & The Fault)

> **SUPERSEDED (2026-12-26).** This is the story before the December reboot: do not build, cite or review from it. The built story is `story/50` to `70_REBOOT_SCRIPT_*.md`; the story that ships is v8 (`CANON.md` section 3). See `CANON.md` at the repository root.

> **Levels and caps** in this script are from when it was written (the 12-07 reboot); the game's are in `design/LEVEL_CURVE.md` and `pbs/trainers.txt`.

> **Final playable script** for Chapter 13 (**Act III Climax — Fault Lines**, 2026-12-07 Story Reboot + 2026-12-10 Story Buff-Up Blueprint).
> **Scope:** **The Glass Road** (`740` Conductors' Causeway, `741` Wired Wood, `750/751` Verdigris, `602/603/756` Crown Road & Kingsmead Scar, `752` Looking-Glass Wood, `753/754` Glassmere, `742` Mirror Mere), **Antumbra** (`743` Antumbra Threshold `:INVERSE`, `755` Widdershins Walk, **Lucent** `340–345` & Athenaeum), **The Mindscape** (`MIND-1`, AF 290 Memory Recovery, Authored PC Speech #1 & **Foreign Starter Beat 4**), **Lucent Gym** (`350–354, 356` — **Gym 12 Ilsa Marr**, `:MINDSCAPE`), **Ilsa vs. Sigrun Hallway Clash**, Cloister Garden (**Juno catches Ralts `"Veil"`**), **Glass Court Tribunal** (Rowan's Trial, **Sabine Kroll Exposed as Sable**, **Expanded Kaito Ren Marrowgate Detonation**, **The Fault** draining the Sump to expose **Drowned Aurelia**!), and optional **Shattered Sky** (`748`, first Zygarde Core).
> **Player Level Cap:** **`72`** (unlocks **`76`** upon earning **Badge 12 — Lucid Seal**). **Standard Story Mode ONLY.** Every major trainer fields **6 Pokémon**.
> **Past-Cap Law (Act III):** **Exposed Sabine Kroll (`MERIDIAN_KROLL`)** strikes in the Glass Court at **Past-Cap `Lv 74–76` vs. Cap `72`!**
> **100% Pokémon-World Soul:** Pure Pokémon-native stakes — Kroll fights with a Synchro-Collared strike team & escapes via `Smokescreen`; The Fault erupts from Meridian test-firing the **Arbiter Engine** beneath Cogsworth; every reflection carries **Giratina's** six-winged shadow!
> **Sources:** `03_ACT_III_FAULT_LINES.md`, `06_ACT_III.md`, `09_MYSTERIES_FORESHADOWING.md`, `10_CHOICES_ENDINGS.md` (`:ch13_remember`, `:ch13_rowan_testimony`, `:kaito_marrowgate` / `:ch13_kaito`, `:ch13_fault`, `GO_LOOKING_BACK`, silent `:ruin_seed_tribunal`), `13_CUTSCENES.md` (`MIND-1`), `14_WAR_AND_BLESSING.md`, `15_COMEDY.md` (Ch13 `"Thinking Loudly"`, Strict No-Jokes Zone through Mindscape, Ilsa vs. Sigrun & Tribunal/Fault), `16_SIDEQUESTS_AND_BONDS.md` (`AN_OCTAVE_STILL_WATER`, `AN_OTHER_HALF`, `AN_STUDENT`, `AN_ECHO_HALL`, `AN_SHADOWS_UP`, `AN_UMBRELLA`, `CB_ILSA_1`, `PD_HATTERENE_QUIET`).

## Conventions
- **Portrait Cast:** Ilsa, Sigrun, Juno, Rowan, Kaito, Valen, Kroll (unmasked Sable), Marchetti, Celestine, Voss (screen), Rook (video log via Calla), Morwen (Mindscape), Wick (1-portrait), Dask (1-portrait), and **PC (`\pf[PLAYER,…]` — Authored PC Speech #1 in the Mindscape!)**.
- **Plain `[name: X]`:** Child-PC (5 yrs), Child-Kestrel (6 yrs), Ines (Choir voice), Hierophant Ellery, Vesper (Eevee Octave Meeting 2/3), Clerk of the Court, Kings' Observers, War Courier, Jailer, Paddock Keeper, Gate Scholar, route/town NPCs.
- **Gym Call:** `Prismfall.gym_battle(pfm_gym(:LEADER_ILSA), double: false)` (Single Battle, `:MINDSCAPE`, Cap `72`).
- **Counter:** `V134` (`CH13_STEP`): `0` Glass Road · `1` Kingsmead Glassfall Scar · `2` Mirror Mere & Dask · `3` Antumbra Threshold (`S134`, `GO_LOOKING_BACK`) · `4` Lucent & `"Thinking Loudly"` · `5` Mindscape AF 290 & Starter Beat 4 (`S135`, `:ch13_remember`) · `6` Gym 12 Ilsa Marr won (`Lucid Seal`, Cap `76`) · `7` Ilsa vs. Sigrun Clash, Cloister `"Veil"` & Vesper · `8` Glass Court Tribunal: Rowan, Kroll Unmasked, Kaito's Marrowgate Detonation (`S136`) · `9` The Fault & Flooded Undercroft (`S137`, `:ch13_fault`) · `10` Dawn Secret Articles (**END OF ACT III**, `V101 = 4`, `V102 = 14`).

---

# CHAPTER 13 — "The Mirror, The Trial & The Fault"

**Chapter start:** `V101 = 3`, `V102 = 13`, `V134 = 0`.
`CHAPTER CARD: Chapter 13, "The Mirror, The Trial & The Fault".`

## Maps 740–756 — The Glass Road, Kingsmead Scar & Looking-Glass Wood (`V134 == 0 → 1`)
```
[Map 741 Wired Wood & Map 750/751 Verdigris — copper-bark trees grown tightly around humming old Lattice pylons. In the village tavern window flickers Voss's dawn rebuttal of Larch's Skyreach broadcast.]
[name: Retired Lineman] Larch on the screens calling herself a coward? Rubbish! I worked her AF 281 line—she brought every apprentice hot almond cake in sleet!
[name: Retired Lineman] And did you hear Chairman Voss cut straight into her broadcast? Sounded calm as a preacher right up till that mast blew!
[name: Verdigris Innkeeper] Funny how the signal died the exact second she said "Crownhaven, AF 290." Folks remember what they're told to forget.
[Wardens' Circular at 751 PC: Juno — "TRIBUNAL IN FIVE DAYS. WRITTEN MY SPEECH ELEVEN TIMES." / Kaito — "Stop at ten." / Dorian — "Cut the middle third, darling; always cut the middle third."]

[Map 756 — Kingsmead. High up Crownhaven's gleaming white outer wall glitters a jagged, frozen glass smudge catching the noon sun.]
[name: Paddock Keeper] The Glassfall Scar. AF 290. Forty citizens frozen solid up on the wall-walk during the Festival bell.
[Beneath your collar, your colorless star-shaped chest scar throbs suddenly like a freshly pressed bruise—and Ines's silver tuning-fork at your strap vibrates one faint, low hum!]
[name: Paddock Keeper] Easy there, kid—you look like you saw a ghost. Folks say the Glass Veil sits paper-thin beneath that scar.
[name: Paddock Keeper] Even my Mudsdale refuses to graze facing that wall when the wind blows south.
V134 = 1.
```
*(Maps `752–754` Looking-Glass Wood & Glassmere hook **`AN_OCTAVE_STILL_WATER`** [Eevee Octave — Lento & `Glaceon` on Mirror Mere's frozen cove]!)*

## Maps 742–743 — Mirror Mere & Antumbra Threshold (`:INVERSE`) → **`GO_LOOKING_BACK`** (`V134 == 1 → 3`)
```
[Map 742 — Mirror Mere. Perfectly still glass water reflecting an upside-down white city that does not exist on the real shore! Heterochromatic Archseer Imre Dask waits on the basalt jetty holding a pale silver lantern.]
[portrait: DASK, neutral] Welcome, behind. Behind, welcome. Provost Marr sent word across three mirrors for you.
[name: Dask] The Glass grows thin this season—thinner since Skyreach's storm, thinner since your two crowns started bleeding on Ossaria's sand.
[name: Dask] Something on your side pulls hard; something on our side has started pulling back.
[portrait: DASK, sad] One rule only for stepping onto Antumbra's causeway: NEVER look back through the Glass once you step out.
[name: Dask] Not for a crying voice. Not for a mother's name. Not for a friend's coat. Once you're behind, you're behind.
V134 = 2.
```
```
[Map 743 — Antumbra Threshold `:INVERSE`. Rivers climb calmly uphill; type matchups invert; and at the corner of EVERY puddle and brass signpost watches a silent six-winged black shadow — Giratina gazing quietly through mirrors from the Distortion World — gone the instant you look straight at it!]
[Two-thirds across the gleaming glass causeway, an exact, breathless, desperate voice rings out behind you from the shore you left:]
[name: Juno (echo)] \PN! Wait for me! I ran the whole way from Verdance—please, just turn around for one second!
[portrait: DASK, neutral] [walking ahead, never once turning his chin] Behind, welcome. Keep your boots facing Lucent.
Script: Prismfall.checkpoint
> Look back toward the voice.
  > Dask warned you twice. Look back through the Glass?
    > Look back.
      [The shore stands empty. In the mirror-water beneath your boots, your reflection walks calmly away wearing your face — and your own feet obey backwards.]
      Script: Prismfall.game_over(:GO_LOOKING_BACK)
      # Epitaph: "You looked back. Now you're the reflection, and something else wears your face."
    > No.
> Keep walking forward without turning.
[The voice cuts dead mid-syllable like a snapped wire. Solid white marble returns beneath Lucent's soaring colonnades.]
[portrait: DASK, neutral] Clean ears. Steady spine. Provost Marr awaits in the Great Reading Hall.
Switch S134 CH13_ANTUMBRA_ENTERED = ON. V134 = 3.
```

## Map 743 — Antumbra Threshold: **The Archseer** *(Voice-Polished — story weak-spot fix #3, design/STORY_WEAK_SPOTS.md)*
```
[Past the inverted mere, a tall pane of smoked mirror-glass stands square across the flagstones like an unhinged door. Behind it waits a veiled silhouette with one bare palm pressed flat against the cool glass: ARCHSEER IMRE DASK.]
[name: Imre] The Synod watched you cross half of Velmora carrying no Imprint at all. Our glass does not know how to hold your reflection.
[name: Imre] Antumbra will sit at Ashby's tribunal in Lucent. Six crowns look away when the record turns ugly; looking is the only work we have.
[name: Imre] Whatever lies under that glass floor, we will speak it aloud. Even if the name belongs to one of us.
[The bare palm lifts cleanly from the smoked glass. The pane clears to empty air, leaving the white road to Lucent open.]
```
- *(Payoff staged below at the Tribunal's close in `Dawn on the Athenaeum Steps`.)*

## Map 755 Widdershins Walk → Lucent (`340–345`, `:MINDSCAPE`) (`V134 == 3 → 4`)
```
[Lucent rises beneath its upside-down twin city, the Speculum, suspended cleanly in silver clouds. Tribunal crowds pack the alabaster squares; hawkers wave stacks of ink-wet pamphlets.]
[name: Pamphlet Hawker] "ROWAN ASHBY: MONSTER OR MARTYR?" Two coppers! Pick your cover—same exact text inside!
[name: Gate Scholar] Mind your thoughts on the marble steps, traveler. Provost Marr's Hatterene dislikes shouting, weeping, and loud arithmetic.
[name: Lucent Citizen] Did you see Ashkaar's Dragon Warden ride in alone past the mirror-gate? Dominar Hrothgar refused to send an envoy—so she came anyway!
```
*(Lucent sidequests hooked across `340–345`: `AN_OTHER_HALF`, `AN_STUDENT`, `AN_ECHO_HALL`, `AN_SHADOWS_UP`, `AN_UMBRELLA`, **`CB_ILSA_1`**, and **`PD_HATTERENE_QUIET`** [soothing a panicked wild Hatterene driven frantic by the Tribunal square's loud emotional storm]!)*

### Map 344 — Great Reading Hall: Comedy Scene Ch13 **"Thinking Loudly"** (`V134 == 3 → 4`)
```
[Towering alabaster bookstacks disappear into cloud-mist overhead. At the center desk sits thirty-one-year-old Provost ILSA MARR—silver-blonde hair pinned cleanly with a cedar pencil, wearing thick padded noise-cancelling earmuffs guarding her mind from involuntary telepathy, flanked by her razor-sharp HATTERENE—Pokédex: senses loud emotions thirty miles away and silences them violently!]
[portrait: ILSA, deadpan] You're thinking very loudly. Please stop.
> (Think about nothing)
  [portrait: ILSA, neutral] Worse. Now it's a low, empty resonant hum—like an unlatched cellar door.
> (Think about Larch's kelp tea)
  [portrait: ILSA, shocked] [emote: exclaim] Oh, that's genuinely vile! Who boils innocent seaweed until it tastes like wet anchor rope?!
> (Think about Kestrel buying four smoked eels)
  [portrait: ILSA, happy] ...Pfft.
  [portrait: ILSA, deadpan] I did not laugh. Provosts of the Athenaeum do not laugh. You imagined it, very loudly.
[Ilsa sets her cedar pencil neatly across an open folio and lowers one padded earmuff an inch—studying your face with crisp, guarded precision.]
[portrait: ILSA, neutral] Ilsa Marr, Mind Warden of Antumbra. Welcome to my library—try not to rattle the chandeliers.
[portrait: ILSA, sad] Before you step onto my arena floor tomorrow, sit still on that bench. Don't fidget.
[name: Ilsa] Someone sealed a memory behind your eyes ten years ago using a Ghost-type's veil. Neat work—tender, even.
[name: Ilsa] Ever since you crossed Mirror Mere, the seam has been tearing loose on its own.
[portrait: ILSA, neutral] If you walk into tomorrow's Tribunal carrying a half-torn memory, the Glass Court will split it open for you in front of seven kingdoms.
[name: Ilsa] Let Hush and me open it quietly right now—while nobody else is listening.
V134 = 4.
```

---

## THE MINDSCAPE (`MIND-1`, AF 290 Memory Recovery · Authored PC Speech #1 & Starter Beat 4!) *(STRICT NO-JOKES ZONE! `V134 == 4 → 5`)*
```
[STRICT NO-JOKES ZONE BEGINS — ZERO JOKES, ZERO COMIC BUBBLES, ZERO EMOTES THROUGH THE END OF CHAPTER 13!]
[Ilsa's Hatterene steps silently before your chair, eyes glowing soft lavender, and parts a shimmering lilac veil across the air. Script: Prismfall.checkpoint.]
[BGM shifts to bright, warm cathedral bells. Sunlight pours over white marble steps: CROWNHAVEN BASILICA, AF 290!]
[Sitting cross-legged on the warm sunlit steps is FIVE-YEAR-OLD YOU holding a white Choir ribbon—giggling beside SIX-YEAR-OLD KESTREL VANE, who has ink on his nose and is trying to fold a paper Wingull. You were toddler best friends!]
[name: Child-Kestrel] [frowning fiercely at his crooked paper Wingull] Stop laughing! Mine flies straighter than yours if the wind turns left!
[From high in the sunlit gallery floats a warm, slightly off-key alto hum—tuning straight to the exact silver pitch of Ines's fork!]
[name: Ines (echo)] [warm, laughing softly from above] Five minutes to processional, you two! Kestrel, stop letting them climb the marble rail!
[Five-year-old you looks straight up at your fifteen-year-old self—zero fear, zero surprise, holding out a tiny ink-smudged hand.]
[name: Child-PC] Mum's singing up in the loft before the bells ring.
[name: Child-PC] Do you want to come inside and see the light? I remember it now... it's going to hurt.
```
**CHOICE `:ch13_remember` *(Authored PC Speech #1 — First Spoken Memory Line!)***
```
> "Show me." (show)
  Script: pf_choose(:ch13_remember, :show)
  \pf[PLAYER, neutral] Show me.
  [name: Child-PC] Okay. Hold my hand—not too tight. Mum says we're supposed to be brave.
> "I'm scared too." (scared)
  Script: pf_choose(:ch13_remember, :scared)
  \pf[PLAYER, sad] I'm scared too.
  [name: Child-PC] [taking your hand gently] I know. That's why I waited here on the steps till you got big enough.
> "...Not yet." (not_yet)
  Script: pf_choose(:ch13_remember, :not_yet)
  \pf[PLAYER, sad] ...Not yet.
  [name: Child-PC] Okay. I'll keep sitting right here by Kestrel—just don't leave me waiting too long.
```
```
[if choice(:ch13_remember) != :not_yet]
  [Inside the soaring Basilica: your mother INES stands radiant in the Prism Choir loft, silver tuning-fork glinting at her waist. Below on the nave floor stands younger Sovereign VALEN CORRIGAN beneath the blazing 18-color Sovereign's Crown.]
  [Half-hidden behind the heavy velvet loft curtain hum brass Meridian sunburst collector-machines—and crouching beside the trembling gauges, wiping hair out of his eager eyes, is a thirty-seven-year-old AURELIAN VOSS!]
  [name: Young Voss (memory)] Hold the resonance coil steady—ten seconds more and we log the full eighteen-plate harmonic—
  SE: glass_bell_shatter_massive
  [A blinding white-gold snap splits the nave! The Sovereign's Crown CRACKS clean down its center stone—firing a single colorless star-splinter straight across the sanctuary into FIVE-YEAR-OLD YOUR CHEST!]
  [A roaring crystal wave freezes forty horrified citizens solid along the wall-walk! Screams echo beneath falling glass!]
  [Veiled Ghost Warden MORWEN VANE vaults straight over the front pew, throwing her tall golden AEGISLASH forward in a blazing King's Shield directly over five-year-old you!]
  [portrait: VALEN, panic] [memory — dropping to one knee clutching his cracking Crown] Find the child! Whatever lodged in that chest—find the child before it tears them apart!
  [portrait: MORWEN, angry] [memory — thrusting five-year-old you into weeping Ines's arms behind the vestry door] Take them to Edda's boat at midnight, Ines! Don't look back!
  [name: Morwen] If Valen puts that Crown over a five-year-old's ribs, it'll eat them alive! I'll carry the name—GO!
  [name: Ines (echo)] [sobbing, clutching you tight] Morwen—your boy—Kestrel—!
  [portrait: MORWEN, sad] [memory] Hesper will guard Kestrel! Run, love! Let one of our kids grow up in plain sunlight!
  [Captain Edda Morrow's strong arms lift you toward the dark midnight pier while Morwen's Mismagius draws a gentle violet curtain across your eyes—]

[FOREIGN NULL STARTER BEAT 4 — THE TETHER OUT OF AF 290:]
[The lilac memory refuses to release you! Warm golden Basilica light wraps heavy around your ankles as Ines's gentle Choir song drifts down from the loft—so warm, so safe, pulling your awareness deeper into AF 290!]
[portrait: ILSA, panic] [faintly, echoing as if from miles underwater] \PN! Your pulse is sinking—don't follow the song! Come back through the veil—!
[The lilac light swallows your knees. Your feet forget the weight of fifteen years—]
SE: cry_starter_piercing
[CUTTING STRAIGHT THROUGH TEN YEARS OF GOLDEN MEMORY RINGS ONE UNMISTAKABLE, DESPERATE CRY—YOUR FOREIGN STARTER CALLING OUT FROM LUCENT'S STONE FLOOR!]
[The memory shatters like thin spring ice! A sudden warm pressure anchors straight against your right palm—real fur, real scales, real breath—yanking your mind cleanly back into the present!]
Switch S135 CH13_MINDSCAPE_DONE = ON. V134 = 5.
[Snap back to Lucent's Great Reading Hall! You gasp awake on the cold marble floor—YOUR FOREIGN STARTER pressed nose-first against your knee, shaking with fierce relief while its Poké Ball lies popped wide open beside Ilsa's chair!]
[Ilsa sits pale on the marble floor clutching her earmuffs against her chest, breathing hard.]
[portrait: ILSA, shocked] ...Your partner broke my psychic link from the outside.
[name: Ilsa] Its Poké Ball snapped open the instant your heartbeat slowed—and it just screamed until the memory cracked.
[Ilsa pulls her knees up slowly, her usual crisp composure fractured completely.]
[portrait: ILSA, sad] ...The man in white on that altar was my father.
[name: Ilsa] He never told me a word. I read it straight out of his head by accident at my mother's funeral ten years ago—before I learned how to build these muffs.
[portrait: ILSA, angry] He pushed his own daughter out of Crownhaven to "keep me clean of the Crown"—and then spent five years mentoring Sigrun Ashfall right beside his throne!
[portrait: ILSA, neutral] [rising stiffly and pulling her padded earmuffs back down over her ears] Stand up, \PN. Thank your partner for keeping your head intact.
[name: Ilsa] Now step into my arena. If you're walking into my father's court tomorrow, prove your mind won't crack under the lights!
```

---

## Maps 350–354 (356) — Lucent Gym (**Gym 12 — Warden Ilsa Marr**, `:MINDSCAPE`, Cap `72`) (`V134 == 5 → 6`)
*(Streamlined 3-room mirror-honesty puzzle `350–352` → Arena `354`; Mastery `356` optional.)*
```
[Map 354 — Mirror-walled circular chamber reshaping itself softly into blurred glimpses of Crownhaven's Basilica.]
[portrait: ILSA, neutral] Truth is a surgical blade. I kept mine sheathed behind wool padding for ten years.
[name: Ilsa] Don't mistake quiet rooms for gentle Wardens. Show me how cleanly your mind holds under pressure!
```
```
BATTLE: LEADER_ILSA "Warden Ilsa" (Single Battle — Cap 72 — LOCKED 6-MON MIND-KEEP TEAM)
  Bronzong (69) · Espeon (70) · Reuniclus (70) · Gardevoir (71) · Slowking (71) · Ace: Hatterene (72)
Field: :MINDSCAPE (shifts toward Inverse resonance!).
Ace Line (sending out Hatterene "Hush"):
  [portrait: ILSA, neutral] Hush—cut straight through the static! Silence the room!
LoseText: "...Quiet, for once. I actually liked listening to your thoughts."
```
```
[WIN:]
[portrait: ILSA, neutral] Clear mind. Not a single wasted tremor. Take the Lucid Seal—Lucent honors honesty.
[Received: LUCID SEAL — Badge 12! Player Level Cap raised to 76!]
[Received: TM29 Psychic!]
SE: Your Badge Case rings TWELVE silver harmonic notes—making Ilsa's Hatterene tilt its head sharply toward your hip.
[portrait: ILSA, neutral] Curious resonance in that velvet... Ask Larch about it whenever she surfaces.
[name: Ilsa] Come back upstairs to the main corridor. My father's chambers are opening before tomorrow's session—and we have an uninvited guest from Ashkaar.
V134 = 6.
```

---

## Map 344 — Athenaeum Upper Corridor: **NEW — Ilsa vs. Sigrun First Hallway Clash!** (`V134 == 6 → 7`)
```
[Outside the tall white doors of Sovereign Valen's guest chamber stands SIGRUN ASHFALL in travel-stained crimson dragonhide, her burn-scarred cheek pale in the mirror-light. One gauntleted hand rests on a waxed Ashkaar oath-letter; beside her knee crouches her watchful Flygon.]
[Ilsa stops dead ten paces down the corridor. The air snaps instantly cold. Hatterene glides half a step forward, psychic static humming off its ribbons.]
[portrait: ILSA, deadpan] Ashkaar's royal seat is empty for tomorrow's Tribunal, Lady Ashfall. Did your father forget to tell you he's boycotting the Accord?
[portrait: SIGRUN, neutral] I didn't ride through three days of mountain sleet on my father's orders, Provost Marr.
[name: Sigrun] I wear the Drake Seal. I'm here to check on Valen before seventy observers tear him apart in your glass dome tomorrow.
[Ilsa's jaw locks. Slowly, deliberately, she pulls her padded earmuffs down around her neck—letting the corridor noise wash straight in.]
[portrait: ILSA, angry] "Check on Valen." Listen to you. Even the way you stand outside his door sounds like him.
[name: Ilsa] Five years he wouldn't answer my letters from Lucent without an Accord clerk reading them first—yet every winter you were riding his courtyard in Crownhaven!
[portrait: ILSA, angry] He taught you how to hold a Dragon, Sigrun. He taught me how to shut a door!
[Sigrun doesn't flinch—instead her shoulders go iron-straight, Ashkaar oath-cadence cutting straight back through Ilsa's bitterness.]
[portrait: SIGRUN, angry] Say true, Ilsa—do you honestly think I begged to be his understudy?!
[name: Sigrun] My own father calls me the Sovereign's collared hound in front of Wyrmrest's entire legion!
[name: Sigrun] And yours? Your father spent five years drilling me on Accord law and never ONCE let me ask why his left sleeve is buttoned down to his knuckle—until I figured out he was measuring me for his coffin!
[Dead silence rings across the alabaster hall. Even Hatterene lowers its tendrils an inch.]
[portrait: ILSA, shocked] ...Measuring you? You know about his arm?!
[portrait: SIGRUN, sad] I know he's dying behind that grey glove, Ilsa. And I know the day he realized this ferry child might carry the Crown instead of me...
[name: Sigrun] I felt relief so ugly it made me sick to my stomach.
[For one raw, stunned half-second, the two daughters of Velmora's crowns stare across the marble floor—realizing at the exact same moment that neither Valen nor Hrothgar ever knew how to love a daughter without bolting a throne to her back.]
[portrait: ILSA, sad] ...He still didn't call me inside when he arrived tonight.
[portrait: SIGRUN, neutral] He didn't call me inside either. Take the oath-letter—give it to him yourself, if you can stand opening his door.
[Sigrun presses the crimson-waxed scroll stiffly into Ilsa's hand, nods once with grim respect to you, and strides cleanly back down the staircase.]
[portrait: ILSA, neutral] [pulling her earmuffs slowly back up, staring at the closed white door] ...Don't say a word, \PN. Go find Juno in the Cloister Garden. She needs someone who actually knows how to listen.
```

## Map 345 — Athenaeum Cloister Garden: **Juno Catches Ralts `"Veil"` & Vesper** (`V134 == 6 → 7`)
*(In the east colonnade, Vesper Lindqvist holds Eevee Octave Meeting 2/3 & optional spar; if carrying `WICK'S LETTER` from Ch10, hand it to the undercroft jailer!)*
```
[By a moonlit reflecting pool sits JUNO HALE in her Warden's sash, Ever-Bloom veil trailing over clear glass water. Eleven crumpled sheets of green-ink speech drafts litter the bench beside her while Tsareena "Sweetpea" rests one leafy hand gently across her knee.]
[portrait: JUNO, sad] Hey, \PN... I heard you beat Ilsa. Congrats—really.
[name: Juno] Uncle Rowan's chained two floors straight beneath these flagstones, and I've written my court speech eleven times.
[name: Juno] Draft one sounded like a kid begging. Draft nine sounded like Queen Maelis. Draft eleven just says "please don't kill him" in three different paragraphs.
[Soft rustling stirs the hem of Juno's trailing Ever-Bloom veil! Sweetpea crouches curiously, tilting its leafy crown—and out peeks a tiny, trembling wild RALTS, its pale red horn pulsing warm lavender against Juno's trembling fingers!]
SE: cry_ralts_soft
[portrait: JUNO, shocked] Oh! Wait—Sweetpea, look! Did you follow me all the way from the Antumbra Threshold?!
[name: Juno] Ralts run away from anger and grief—that's in every field book Uncle Rowan ever gave me. You felt how terrified I was... and you came CLOSER?
[The little Ralts reaches up with both tiny hands and tugs gently on the hem of Juno's flower veil, chirping a bright, fearless chime.]
[portrait: JUNO, happy] [wiping her eyes with a shaky laugh] ...Okay. Then your name is Veil.
[Juno taps an empty Heal Ball gently against the little Pokémon's forehead—it clicks shut with one soft, willing chime!]
[portrait: JUNO, neutral] Look at that—Sweetpea's already straightening its hood. Maybe you can teach Rowan's ring—and me—how to walk into that courtroom tomorrow without shaking apart.
[name: Juno] Walk in beside me in the morning, okay, \PN?
[Across the cloister archway, VESPER LINDQVIST turns from an alabaster basin beside her quiet Sylveon and Glaceon—Eevee Octave Meeting 2/3.]
[name: Vesper Lindqvist] Twelve badges shining on your belt, little traveler—and Ines's silver pitch still humming in your pack.
[name: Vesper Lindqvist] Did you hear Hierophant Ellery rehearsing downstairs? She sings three stanzas of the Festival Hymn and pretends the fourth was lost to floodwater.
[name: Vesper Lindqvist] It wasn't lost. The fourth stanza is a receipt—and Velmora has been hiding the bill for three hundred years.
[name: Vesper Lindqvist] Find the rest of my Octave before autumn equinox. Every voice matters when the glass breaks.
[At the iron undercroft stair, a gaunt Antumbra Jailer lifts his ring of keys as you pass.]
[if carrying WICK'S LETTER]
  [name: Jailer] A letter for the prisoner? ...From old Brother Wick?
  [name: Jailer] Accord rules say burn Hollow mail. Lucky for him, I'm terribly slow with matches. I'll slip it under his tray tonight.
[else]
  [name: Jailer] Prisoner Ashby hasn't asked for a lawyer or a meal all week. Just asked whether Verdance's roses survived the frost.
V134 = 7.
```

---

## ACT III CLIMAX — **ROWAN'S TRIBUNAL, KROLL UNMASKED, KAITO'S MARROWGATE DETONATION & THE FAULT!**
*(STRICT NO-JOKES ZONE from first gavel to dawn! `V134 == 7 → 9`)*

### The Glass Court — Rowan's Testimony (`V134 == 7 → 8`)
```
[Clear glass dome soaring beneath the upside-down Speculum. SOVEREIGN VALEN CORRIGAN presides from the high alabaster bench in immaculate white robes and his single grey left glove—pausing half a beat to meet your eyes with quiet, fatherly gravity remembering your dusk walk in Verdance. Beside him sits ILSA MARR, earmuffs off for court.]
[Wardens' row: JUNO HALE gripping her sash with tiny Ralts "Veil" perched in her lap; KAITO REN in crisp dojo wraps with his newly evolved, tall LUCARIO sitting stone-still at his heel; bare-footed CELESTINE AUBADE; SIGRUN ASHFALL seated coldly alone on the far bench.]
[Before the gavel strikes, Kaito leans half an inch toward trembling Juno on the wooden bench.]
[portrait: KAITO, neutral] Plant both heels flat on the marble, Warden Hale. Don't let their voices rattle your ribs.
[portrait: JUNO, sad] ...Thank you, Kaito. How do you stay so calm in a room full of people waiting for a hanging?
[portrait: KAITO, sad] You don't stay calm. You just refuse to lie about where you stood.
[Kings' gallery: Isenmar's and Ashkaar's carved thrones sit glaringly EMPTY. Prince-Elector Kassan's envoy fans himself calmly from Ossaria's box. Suddenly a breathless, soot-streaked War Courier bursts through the side doors!]
[name: War Courier] Dispatch from Ossaria's Bone Sands, Sovereign! Ashkaar's Salamence wing burned two Isenmar glacier-sledges past the western wells at dawn!
[name: War Courier] Thane Eirik has mobilized Skaldfast's sea-levy—both crowns refuse to recognize this Tribunal while the dunes burn!
[name: Ossaria Envoy] [smiling blandly] Prince-Elector Kassan extends Ossaria's deepest neutrality—and reminds both crowns their dune-leases are non-refundable!
[portrait: VALEN, sad] ...Record the empty thrones in the roll, Clerk. Proceed with the hearing.
[Chained in the iron dock stands gaunt ROWAN ASHBY, his burned left palm resting calmly on the timber rail. Hierophant Maud Ellery leads white-robed Choir witnesses.]
Variable V113 ROWAN_STATUS = 2.
[name: Clerk of the Court] All rise for the Extraordinary Tribunal of the Accord! Case One: Rowan Ashby, former Warden of Verdance—charged with sedition, masquerade, and Plate disruption!
[portrait: VALEN, neutral] Let every witness speak plain truth under the Glass. Warden Aubade—will you take the oath?
[portrait: CELESTINE, happy] [declining the brass witness book with a light nod] I can't lie anyway, Sovereign; seems terribly rude to pretend.
[name: Celestine] Though if the Choir wishes to swear on an incomplete hymnbook, do carry on—I brought my own cushion.
[name: Hierophant Ellery] For three hundred years the Prism Choir has sung the Concordance! This man raised roots inside Saltmere's theatre and wore a pagan Ogre's face to sow panic!
[name: Hierophant Ellery] He broke the stillness of Verdance's sacred Meadow Plate and mocked the Accord in front of ten thousand citizens!
[portrait: ROWAN, neutral] [lifting his weathered eyes cleanly toward Valen—zero theatricality, pure quiet gardener's sorrow]
[name: Rowan] Twelve years ago my wife Elin walked into our rose beds to pull morning bindweed—and turned into clear glass before the kettle boiled.
[name: Rowan] Every summer since, Verdance's tourists praised the "miracle" while nothing in my soil was allowed to rot, rest, or grow anew.
[portrait: ROWAN, sad] Look at your empty royal boxes, Sovereign. Look at the ash on that courier's boots. The Plates are cracking, and the people holding the wires are calling the fire a sunrise.
[name: Rowan] I wanted to pull the nails before this whole continent hardened into a museum.
[name: Rowan] I was wrong about how. Putting on a mask let wolves hide in my cloak. I was never wrong about why.
[if WICK'S LETTER delivered]
  [portrait: ROWAN, sad] [glancing softly toward you in the witness row] Tell Brother Wick I read his note twice in the dark. Tell him the roots still hold.
[name: Clerk of the Court] The Court calls the Unimprinted Witness—present at Saltmere, Lumen Spire Vault, and Ironreach Pit!
```
**CHOICE `:ch13_rowan_testimony`**
```
> Plead for mercy — tell how he shielded Nell and Juno from the Bleed, and fought to pry Sable's Splitter loose. (mercy)
  Script: pf_choose(:ch13_rowan_testimony, :mercy)
  [portrait: JUNO, crying] [clutching Veil tight as your testimony rings across the dome] Thank you, \PN...
  [portrait: VALEN, neutral] [glancing briefly down at your earnest face—remembering your Verdance dusk counsel]
  [name: Valen] The Court hears mitigating witness. Pending full inquiry: house arrest in Verdance, under Warden Hale's keeping. Sealed tonight.
  [+3 Rowan, +3 Juno! Opens Rowan's Ch20 Festival return!]
> Condemn Rowan for Saltmere and Ironreach. (condemn)
  Script: pf_choose(:ch13_rowan_testimony, :condemn)
  [portrait: VALEN, sad] The Court hears your witness. The Pale Gaol, for life.
  [Juno rises without a single word, white-faced, and walks straight out of the Wardens' row.]
> Refuse to testify. (refuse)
  Script: pf_choose(:ch13_rowan_testimony, :refuse)
  [portrait: VALEN, neutral] Silence noted in the record. Sentence sealed at evening session.
```

### **Sable Unmasked as Sabine Kroll!** (`Past-Cap Boss Lv 74–76`!)
```
[Before Valen's gavel can fall, you step squarely to the evidence rail and lay down the smoking Stormwatch SPLITTER CASING alongside Larch's Skyreach telemetry—and if taken at Ironreach, Sable's brass Meridian COMM-DEVICE!]
[name: Clerk of the Court] Wait—what is unauthorized hardware doing on the witness rail?!
[The tall glass gallery doors burst wide! A breathless Gale Post courier sprints down the aisle and slaps a glowing cyan Rotom data-chip straight into Ilsa Marr's palm!]
[name: Gale Post Courier] Priority from Warden Rook Calder—routed out of Meridian Spire by an inside hand! Play it on the dome!
[Ilsa snaps the chip into the court projector! Crisp security footage floods the entire glass ceiling—ROOK'S LEAKED SPIRE VAULT LOGS, smuggled out by Calla Wren: Special Accounts Chief SABINE KROLL signing out three identical obsidian Plate Splitters right before Lumen, Ironreach, and Skyreach—then tucking an ash-bark Hollow mask cleanly beneath her slate coat!]
[A horrified gasp ripples across every gallery bench! Ilsa steps forward, voice ringing like shattered crystal across the dome.]
[portrait: ILSA, angry] Look up at the dome! "Sable" is Sabine Kroll—Chief of Meridian Special Accounts!
[name: Ilsa] Lumen's Shatter, Ironreach's Pit blast, and Skyreach's mast were Aurelian Voss's own false flags!
[In row three of the observers' gallery, a neat woman in a slate-grey Meridian hat slowly rises to her feet—clapping three crisp, cheerful beats!]
[portrait: KROLL, smug] Light for everyone, right? Honestly, Provost Marr—ten out of ten for drama, zero out of ten for self-preservation!
[name: Kroll] Did you really think Aurelian left me sitting in your glass birdcage without a backup exit?
[She vaults cleanly over the marble balustrade onto the court floor, snapping six crimson Synchro-Collared Poké Balls wide open!]
[portrait: VALEN, angry] Court Guard—seal the exits!
[portrait: KROLL, happy] Out of the way, Unimprinted—let's see if twelve badges survive Meridian's real budget!
```
```
WARNING: PAST-CAP BOSS! Unmasked Sabine Kroll strikes at Lv 74–76 (Player Cap: 72)!
BATTLE: MERIDIAN_KROLL "Sabine Kroll" (Full 6-Mon Synchro-Collared Team — Past-Cap Lv 74–76!)
  Drapion (74) · Weavile (74) · Magnezone (74) · Krookodile (75) · Overqwil (75) · Ace: Mega Sharpedo (76)
Field: :MINDSCAPE (Lattice-glass wrist-band forces Mega Sharpedo's harsh shriek!).
Ace Line:
  [portrait: KROLL, angry] Tear this pretty white theater down to the floorboards, Sharpedo!
LoseText: "Hah! Think you won? Wait till you hear what your spotless saints buried!"
```

### **THE 80-HOUR DELAYED DETONATION — KAITO REN & MARROWGATE (`AF 285`)!**
```
[Defeated and ringed by Accord halberds and Bastiodon shields, Sabine Kroll laughs—sharp, venomous, eyes locking straight up at Sovereign Valen's chair.]
[portrait: KROLL, smug] Oh, bravo! Catch the villain, clap for the Sovereign in the clean white coat!
[name: Kroll] Want to know why Aurelian Voss stopped trusting the Accord fifteen years ago?!
[Kroll whips a cracked brass ACCORD AUDIO-CRYSTAL from her sleeve and slams it hard onto the marble well!]
SE: audio_crystal_crackle_start
[Out across the dead-silent Glass Court pours a terrible, tinny fifteen-year-old recording: howling wind, the shriek of spreading Bleed glass—and DOZENS OF DESPERATE HUMAN FISTS POUNDING ON A HEAVY IRON GATE FROM THE INSIDE!]
SE: iron_gate_knocking_echo
[name: Audio-Crystal (AF 285)] [muffled, weeping behind iron bars] PLEASE! CAPTAIN! MY DAUGHTER'S STILL BREATHING—OPEN THE GATE—!
[name: Audio-Crystal (AF 285)] [young Wardguard voice cracking mid-order] ...Sovereign's seal holds! Weld the latch! Weld it shut!
[portrait: KROLL, smug] MARROWGATE, AF 285! A Bleed pocket hit a border town—and your saintly Sovereign VALEN CORRIGAN ordered the iron gates WELDED SHUT with living families still inside!
[name: Kroll] Why don't you ask who the loyal Wardguard Captain was who obeyed that seal?!
[Every head in the Glass Court snaps toward the Wardens' bench! Every quiet clue from eighty hours ago—Kaito's Riolu terrified of iron latches at the Proving Ring, veteran Sawk sitting night-watch outside his bedroom door, Kaito's bitter hallway clash with Valen at Ironreach—locks together like cold steel!]
[Beside the bench, KAITO'S EVOLVED LUCARIO—once the shy, flinching Gym 1 Riolu—begins trembling violently from ear-tip to heel! Its Aura frills blaze blinding blue as the knocking echoes across the glass, and it steps squarely IN FRONT OF KAITO'S KNEES, shielding its trembling trainer from the gasping gallery!]
SE: cry_lucario_grief
[portrait: JUNO, shocked] ...Kaito? No—Warden Kaito?!
[Pale, jaw tight, your Day-1 Gym 1 mentor KAITO REN stands slowly. He lays one steady, wrapped palm gently between Lucario's trembling ears—quieting it—and walks alone down to the witness rail.]
[portrait: KAITO, sad] Turn the crystal off, Kroll. You don't need a recording. I remember every single knock.
[Kaito lifts his gaze straight up to the high alabaster bench—where Valen Corrigan sits utterly motionless, unable to meet Kaito's eyes.]
[portrait: KAITO, sad] Marrowgate. Autumn, AF 285. Seventy-four citizens inside the stone perimeter when the Bleed veil closed.
[name: Kaito] The courier brought Sovereign Valen's white wax seal at dusk: "Seal the iron gate before the fracture reaches Elowen's highway. Let nothing cross out."
[name: Kaito] My orders. My unit. My hands on the iron crossbar.
[Kaito pauses—and slowly, deliberately, unwraps the high linen collar guarding the jagged burn-scar along his jaw and neck!]
[portrait: KAITO, sad] Every rookie in my dojo thinks I took this scar fighting a wild Magmortar on the cliffs.
[name: Kaito] Ten seconds after my men finished welding the iron latch red-hot... my old partner Lucario howled—because he could still feel living Auras pounding on the far side of the bars.
[portrait: KAITO, crying] I couldn't stand it. I dropped my cloak, grabbed the red-hot iron bare-handed, and threw my jaw and shoulder against that welded gate trying to pry it back open!
[name: Kaito] Ten seconds too late. The iron held. And the knocking stopped before midnight.
[name: Kaito] That's why my new Riolu couldn't bear the sound of an iron latch. He felt it in my hands from the day he hatched.
[Horrified, suffocating silence drops over the Glass Court. Valen does not deny a single word—staring down in ash-grey shame at his grey-gloved left hand, shattering the warm fatherly image you walked beside through Verdance's roses!]
[portrait: ILSA, shocked] ...Father? You signed that order? You watched him carry it alone for fifteen years?!
[portrait: SIGRUN, sad] ...Say true, Valen. Tell this hall it wasn't your seal!
[Valen says nothing at all.]
[In the chaos, Kroll's Overqwil detonates a blinding black Smokescreen across the floor! High in the dome, a glass pane shatters as Kroll grapples straight out into Lucent's clouds and vanishes!]
[Accord clerks scramble forward with white binding writs as Kaito stands completely bare-necked and unmoving at the witness rail beside his fiercely guarding Lucario!]
```
**MAJOR CHOICE `:kaito_marrowgate`** *(compatibility alias `:ch13_kaito`)*
```
> Step beside Kaito at the rail and urge him to testify in full! (testify)
  Script: pf_choose(:kaito_marrowgate, :testify); pf_choose(:ch13_kaito, :encourage)
  [You step straight past the Accord clerks and plant yourself shoulder-to-shoulder with your Day-1 Gym 1 mentor in front of seven kingdoms—your foreign Starter stepping calmly beside Lucario!]
  [portrait: KAITO, neutral] ...Right. Look at you, kid. Still standing back up when the room shakes.
  [name: Kaito] A fist is a promise. Don't ever make one you won't keep.
  [portrait: KAITO, angry] [lifting his voice clear to every gallery bench] Clerk—open a fresh page!
  [name: Kaito] Sovereign Valen's seal. My hands. Put EVERY name into the Accord record—starting with mine!
  [KAITO_TESTIFIED = ON! Valen's moral legitimacy shatters publicly; Kaito becomes the Wardens' fiercely redeemed conscience and opens his hand freely in Act V!]
> Grip Kaito's wrapped wrist and pull him out silently before they bind him! (protect)
  Script: pf_choose(:kaito_marrowgate, :protect); pf_choose(:ch13_kaito, :spare)
  [if choice(:ch13_rowan_testimony) == :condemn]
    Script: pfm_set(:ruin_seed_tribunal)   # Silent Act III Ruin-route seed (parked!)
  [portrait: KAITO, sad] ...Not today, kid? You're letting an old soldier walk out the side door?
  [He rewraps his jaw-scar slowly and follows you clear of the clerks—lifting the unopened guilt back onto his shoulders; spares arrest, leaves the Accord split in bitter rumor!]
Switch S136 CH13_TRIBUNAL_DONE = ON. V134 = 8.
```
*[An hour later, Aurelian Voss appears smoothly on every Lucent plaza screen: "Any rogue contractor in Special Accounts acted without board knowledge—I have already ordered a full external audit!" — Ticker: `MERIDIAN APPROVAL +4`.]*

---

### Map 343 — Lucent, Tribunal Ward: **Verdict vs. Fang (`:CH13_ILSA_VS_SIGRUN_SAKUGA`)** *(Switch-Gated, Outside Glass Court Rotunda)*
```
[Between sessions, the Accord Council spills fractured onto Map 343's Golden Tribunal Medallion Plaza outside the Glass Court Rotunda. Envoys shout over each other while clerks clutch unsealed writs. Halfway down the marble stairs, SIGRUN ASHFALL turns sharply on ILSA MARR — both hands already on their belt clasps.]
[portrait: SIGRUN, angry] Fifteen years of Marrowgate buried under white wax, and you're still asking everyone to keep their voices down?!
[portrait: ILSA, neutral] Lower your chin, Sigrun. Screaming in the courtyard hands Voss the entire continent by sundown.
[portrait: SIGRUN, angry] Then let's see what your court rules are worth without your father's seal! Garchomp — Iron Head!
[Ilsa's jaw locks clean. Her Keystone flashes cold lilac as Mega Gardevoir glides out onto the medallion.]
[portrait: ILSA, angry] Gardevoir — Moonblast!
CUTSCENE: pfm_cutscene(:CH13_ILSA_VS_SIGRUN_SAKUGA)
  # Live-map Sakuga v4 choreography on Map 343 Golden Tribunal Medallion Plaza (snappy pace, zero forced cut-ins):
  # Ilsa's Mega Gardevoir (Moonblast — Fairy, 2x SE vs Dragon) and Sigrun's Garchomp (Iron Head — Steel, 2x SE vs Fairy)
  # lock in a blinding mutual super-effective clash right over the marble medallion before both Wardens pull back!
[Glass dust drifts down over the cracked medallion. Neither Warden moves forward. Behind their anger sits the heavy quiet of two women raised under the same Sovereign's shadow.]
[portrait: SIGRUN, angry] Keep your gilded verdicts, Ilsa. Truth isn't voted on.
[portrait: ILSA, neutral] And impulse isn't justice, Sigrun.
[Sigrun recalls Garchomp without looking back and strides toward the east gate — leaving Ilsa standing alone over the cracked marble, fingers white around her unpinned earmuffs. Bridges directly to Ilsa's Ch15 letter and Ch19 Oath!]
```

---

### **THE FAULT** (`V134 == 8 → 9`, `S137`) — Meridian Test-Fires the Arbiter Engine!
```
[Evening session. Valen lifts his white seal with a trembling bare right hand to close the court record—when water in every glass carafe begins shivering in tight concentric rings!]
[portrait: ILSA, shocked] Wait—every mind in Lucent just went white—WHAT IS THAT SOUND?!
[portrait: VALEN, panic] Get down from the upper gallery! That harmonic—that's all eighteen Plates screaming out of phase!
[Deep beneath the continent erupts a colossal, discordant EIGHTEEN-NOTE roar as Meridian test-fires the secret ARBITER ENGINE beneath Cogsworth! Your chest scar blazes white-hot, bringing you to one knee!]
SE: arbiter_engine_fault_roar
SCREEN SHAKE (long)!
[The Glass Court's soaring dome fractures into glittering crystalline rain! The central marble well buckles straight downward into the flooded stone undercroft as icy black water surges chest-high!]
[portrait: SIGRUN, angry] Clear the south staircase! Flygon—catch that falling arch before it crushes the Choir bench!
[portrait: KAITO, angry] Get the galleries to the upper cloister! Lucario—form a barrier along the stair rail! Move!
[portrait: JUNO, panic] UNCLE ROWAN! HE'S STILL CHAINED TO THE DOCK RAIL!
Script: Prismfall.checkpoint
[Across the churning black pool unfold two desperate scenes ten paces apart:]
[LEFT — chained Rowan Ashby fights to keep his chin above the rising waterline as the heavy iron dock sinks, while gentle one-eyed Brother Wick shouts desperately from the cracked lower stair!]
[portrait: WICK, panic] Hold the rail, Rowan! Somebody—his chain's caught on the sunken iron ring!
[portrait: ROWAN, sad] [coughing icy floodwater, waving Juno back with his free right hand] Stay on the stairs, Juno! Don't jump in here—save yourself!
[RIGHT — the court's fallen three-ton brass orrery pins grey-faced Commander Helene Marchetti beneath the dark water while her frantic Manectric barks wildly, trying to dig under the bronze arc!]
[portrait: MARCHETTI, panic] [gasping between waves] Manectric—back! You'll shock the water—GET BACK!
[name: Marchetti] Damn it—my boot's trapped under the brass gear—!
[portrait: ILSA, panic] The lower arch is giving way! \PN—you're the only one close enough to reach the well!
[The undercroft arches groan. You only have seconds to reach ONE!]
```
**MAJOR CHOICE `:ch13_fault`**
```
> Break Rowan's chain so Wick's crew can haul him clear! (rowan)
  Script: pf_choose(:ch13_fault, :rowan); Variable V113 ROWAN_STATUS = 3 (ROWAN_ALIVE)
  [You plunge straight through the black surge! Your Pokémon shatter the iron link in one clean strike; Wick's faithful drag coughing Rowan onto the dry tunnel stair while Directorate troopers barely haul maimed, stone-faced Marchetti out from under the bronze ring.]
  [portrait: ROWAN, neutral] [gripping your wet sleeve for one breathless second before slipping into the dark to reform the peaceful Lantern Hollow]
  [name: Rowan] Ask the Drowned Crown, \PN. Whatever Voss just woke under Cogsworth—it's listening now, and so are you.
  [portrait: JUNO, crying] [reaching down from the upper stair] Uncle Rowan! You're alive!
> Heave the fallen brass orrery ring off Commander Marchetti! (marchetti)
  Script: pf_choose(:ch13_fault, :marchetti); Variable V113 ROWAN_STATUS = 6 (drowned)
  [You and your Pokémon brace waist-deep against the freezing surge and wrench the massive bronze ring high enough for bleeding Marchetti to drag herself and Manectric clear!]
  [Behind you, the iron dock groans once and plunges completely beneath the black flood. Wick's crew dives too late. High on the broken marble stair, Juno freezes utterly motionless.]
  [portrait: JUNO, crying] ...Uncle Rowan.
  [portrait: MARCHETTI, neutral] [coughing water, gripping your wet coat collar and whispering for your ears alone]
  [name: Marchetti] ...You chose a Directorate officer over the girl's uncle. I owe you a life, kid. I don't forget debts.
  [MARCHETTI_TURNED! She will stand the Directorate down during Ch21's hijack — while Teo/Thistle/Wick lead the Lantern Hollow!]
Switch S137 CH13_FAULT = ON. V134 = 9.
```
*[Overnight ripples of `S137`: Bleed leaps forward across Velmora (early maps shift to Bleed-spread encounter tables!); AND **the southern sea pulls back miles from Zenith's cliffs, draining the Sump beneath Nadir to expose the towering drowned golden spires of ancient AURELIA!** Optional Map `748` **Shattered Sky** opens overhead holding the first **Zygarde Core**!]*

---

## Dawn on the Athenaeum Steps — **"Father's Secret Articles"** (**END OF ACT III**, `V134 == 9 → 10`)
```
[Cold dawn glitters across shattered mirror-panes on Lucent's marble steps. Overhead, the upside-down Speculum carries a vast jagged fissure from spire to spire. Far across the southern horizon, an eerie grey haze rises where the sea drained out of Zenith's Sump.]
[Near the shattered gallery doors, ARCHSEER IMRE DASK stands unveiled for a single breath — pale eyes clear as rainwater — before drawing the grey veil back across their brow.]
[name: Imre] The Synod saw the Fault coming before the first glass broke. We will be watching what you do with it.
[Waiting near the lower colonnade stands KAITO REN beside his tall, quiet LUCARIO—who steps smoothly over and rests one blue paw gently against your foreign Starter's shoulder, remembering the sunlit dojo floor a hundred miles back.]
[if choice(:kaito_marrowgate) == :testify]
  [portrait: KAITO, neutral] First morning in fifteen years I woke up without checking the latch on my door, \PN.
  [name: Kaito] Half the Wardens want my seal stripped. The other half told me to sit back down in the chair.
  [portrait: KAITO, happy] Either way, I'm coming to Crownhaven in autumn. When we step onto that Festival mat, no veteran swaps—just everything we have left.
[else]
  [portrait: KAITO, sad] You pulled me clear before the clerks could seal the writ, kid. I don't know if that was mercy or a heavier chain.
  [name: Kaito] Watch your back heading into Ossaria. Whatever shook the sea floor last night wasn't natural.
[On the next step sits JUNO HALE wrapping a wool travel shawl over tiny Ralts "Veil", her Ever-Bloom wreath catching grey morning light.]
[if choice(:ch13_fault) == :rowan]
  [portrait: JUNO, sad] Brother Wick got a message up from the south sewer grate before dawn—Uncle Rowan's breathing and moving west toward Cragholm's mountains.
  [name: Juno] I don't know what I'm supposed to say to him when I see him again... I just know I'm glad I still get to decide.
  [portrait: JUNO, happy] Go find Bastian Ore, \PN! I have to fly back to Verdance and check on the Elowen refugee camps—don't forget to eat actual meals on the road!
[else]
  [portrait: JUNO, crying] ...The water was so black, \PN. He didn't even get to see Elin's tree bloom one last time.
  [name: Juno] I know you saved Commander Marchetti. I'm trying not to hate you for having to pick.
  [portrait: JUNO, sad] Veil won't leave my shoulder. I'm taking the morning skiff back to Verdance. Walk safe through the Glass.
[Down the cracked white staircase descends ILSA MARR with her padded earmuffs hanging loose around her neck, carrying a heavy white-waxed Accord folio.]
[portrait: ILSA, neutral] My father's Secret Articles—the private clauses the Accord never prints in schoolbooks.
[name: Ilsa] Don't break the wax yet. Take them north-east through Vigil's Grave Glass to Bastian Ore in Cragholm first.
[name: Ilsa] Bastian carried the Stone Plate up Crownhaven's aisle in AF 290. He saw what Voss's engineers hid behind the curtain with his own two eyes.
[Received: SECRET ARTICLES (sealed).]
[portrait: ILSA, neutral] One more thing before you leave Lucent. Rook's courier left a ciphered note from Zenith: Meridian's third shift in Cogsworth doubled overnight.
[name: Ilsa] Whatever engine cracked our dome last night was built inside Magnus Strade's foundries.
[portrait: ILSA, sad] Sigrun already flew east toward Ashkaar's border before sunrise—swore she wouldn't let her father burn Ossaria unchallenged.
[name: Ilsa] As for me... I'm going back inside to sit in my father's chamber for an hour. Neither of us will speak a word.
[name: Ilsa] Somehow, after Marrowgate, that feels like the only honest conversation left between us.
[portrait: ILSA, neutral] Keep your mind quiet past Vigil's mirror, \PN. Whatever is watching from the cracks is wide awake now.
[She turns back through the cracked white doors. Alone on the glittering steps, in every broken pane of glass around your boots, six vast black wings silently fold... unfold... and fold.]
```
> [!NOTE]
> **PARKED FUTURE RUIN ROUTE SEAM (Rule #10):** This exact dawn beat — End of Act III right before the Act V War escalates — is the clean reserved divergence seam for the future Ruin Route (strictly inactive during Main Story!).

```
TITLE CARD: END OF ACT III — FAULT LINES.
V134 = 10. Variable V101 STORY_ACT = 4. V102 STORY_CHAPTER = 14.
CHAPTER CARD: Chapter 14, "Under the Mountain" (ACT IV · THE DROWNED CROWN — Player Cap 76 unlocked!).
QUEST LOG: "Eighteen Roads" — Cross Antumbra's border into Ossaria's Bone Sands and seek Bastian Ore in Cragholm (Gym 13, Cap 76)!
```
