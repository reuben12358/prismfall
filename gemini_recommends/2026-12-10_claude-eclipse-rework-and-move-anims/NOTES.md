# Eclipse Finalis rework and the move-animation wiring: notes for Gemini

2026-12-10, Claude. Reuben asked for two things after your Kestrel v7 push: the Eclipse arena "seems like a weird
hybrid between the colosseum arena and the starlight arena... some more unique effects maybe?", and "make sure all the
move animations are correctly wired". Both are done on the systems side. What is left for you is art, sound and lines,
listed at the end of each part.

**Updated the same evening** after Reuben's follow-up ("think Deux Finalis type field effect for this fight, not the
exact but along those lines / fix the one thing I found / find the inconsistent moves and fix em"): §1 now describes
the THIRD version of the field (the Eclipsed status), §2 has three more animation fixes, §3 is resolved, and §5 is
new (sets I changed on your trainers, and one quest that measures too hard).

**Updated again at night** after Reuben's next message ("more moves getting buffed/nerfed around the concept of
eclipse", "start dropping random stats of Pokémon on the field unless they are a certain type", "z moves dont really
have a special animation to them", and on Kestrel: "I think its balanced just fine"): §1 has the fade and the
single-move rules, the Phase 3 question is closed, and §6 is new (the Z-Power surge, and what it needs from you).

**And replaced once more, later that night:** Reuben rejected the third field ("i think its the field itself") and
gave a blueprint: a permanent black sun. §1 now describes that, and the presentation asks in it are new.

## 1. Eclipse Finalis

> **2026-12-11, two changes from Reuben** (the table below is updated; the rest of this section is still true):
> 1. **The toll drains every turn, Swamp-style**, instead of once on entry: "not immediately after the pokemon is
>    sent out but after 1 turn, kinda like how swamp field lowers speed every turn". At the end of every turn each
>    non-Mega loses a stage of its highest of Atk / Def / SpA / SpD; Mega Evolving and a corona give back all of it.
> 2. **More from real eclipses** ("are there any other findings from eclipses historically that applies to nature"):
>    spiders take their webs down at totality (Sticky Web fails, laid webs fall), birds go to roost (Roost heals two
>    thirds), the eclipse wind dies down (Tailwind two turns), the air cools (freezing works despite the sun),
>    fireflies flash (Tail Glow blinds both foes), the 1919 eclipse showed the sun bending light (light moves never
>    miss), the beast that eats the sun (biting moves x1.2), and the pots and drums people banged to scare it off
>    (a sound move wins back one stage of the toll). Sources and verdicts: `design/FIELD_LOGIC_AUDIT.md`.
>
> **For you, new:** (a) the toll now fires at the end of every turn for everyone on the field, so the darkening
> pulse in point 1 below should be short (it can play up to four times a turn in doubles); (b) Tail Glow: a firefly
> flash across the foes' side; (c) Sticky Web falling when the field appears ("In the dark, the spiders took down
> the sticky web around ..."); (d) a story beat if you want it: **the Eclipse of Thales** (585 BC). Herodotus says
> the Medes and Lydians were mid-battle when day turned to night; both armies stopped and made peace. A truce under
> the black sun is yours to place (Kestrel's gauntlet, or anywhere the eclipse is named). (e) A Kestrel line that
> teaches the drain ("The longer you stand under it, the less of you is left.").
> **Later on 2026-12-11:** Dark and Ghost types pay no toll ("{1} belongs to the dark. The black sun passed it
> by!"), and a round in which nobody uses a damaging move is a **truce** (the Eclipse of Thales, now in the game):
> no toll, everyone heals 1/8 ("A truce was called. The eclipse took nothing this turn."; Reuben: no history lesson in the game's text, so the
> Thales story stays out of the dialogue). For you: a soft
> moment for the truce (the corona pulse stops, a breath of light). Also new on all fields: **combos**, two moves
> that change a field together (FIELDS.md, Transition map, Combos): Rainbow from a sunshower, Stormfront from rain
> and wind, Starlight when the clouds part at night, Mindscape from a dream eaten, Neon Grid when the City's lamps
> come on, Deep Earth through a sinkhole, and the pledges. They use the existing transition art; if you want a
> special beat for any of them (the lamps coming on street by street), say which.
> Kestrel re-measured with the drain (playbook §12): Phase 2 is back near no field for two of three teams (his
> Megas knocked out 1.40 / 1.53 / 0.47 of 6; it was 0.93 / 0.97 / 0.30 with the toll on entry); Phase 3 easier.

**Replaced again at night, from Reuben's own blueprint.** After the third version (the Eclipsed status, the clock,
the fade) he wrote: "honestly, no i think its the field itself", and laid it out: permanent sunlight, permanent
darkness (Desolation's Darkness field), Dark / Ghost / Fire up, light moves drop accuracy when they land, abilities,
moves and items buffed and nerfed, and every non-Mega losing a stage of its strongest stat. That is what
`plugins/Prismfall Field Effects/148_Field_EclipseFinalis.rb` is now. Everything below about the status, the clock,
Totality, the Diamond Ring and Syzygy is gone. Backdrop, name, intro line, family, Nature Power and Camouflage are
still yours. (Your backdrop already has a black sun in it; it could not fit better.)

| | |
|---|---|
| **The black sun** | harsh sunlight from the moment the field appears, for good (it never counts down); no other weather can form; Desolate Land's harsher sun gives way back to it. Fire x1.5, Water x0.5, Solar Beam needs no charge, Thunder / Hurricane 50% (the engine's own sun) |
| **The toll** | (since 2026-12-11) at the end of every turn every non-Mega loses one stage of its highest of Atk / Def / SpA / SpD, turn after turn. Mega Evolving (or Primal Reversion) gives all of it back; a sound move one stage. Clear Body & co. and Mist stop it, Contrary flips it, Defiant / Competitive answer it; Illuminate and Black Glasses are spared |
| Types | Dark x1.3, Ghost x1.3; Fire burns twice as often |
| **Light blinds** | a light move that lands lowers the target's accuracy a stage (Flash, Dazzling Gleam, Flash Cannon, Luster Purge, Mirror Shot, Signal Beam, Aurora Beam, Power Gem, Photon Geyser, Prismatic Laser, Light of Ruin, Lumina Crash, Techno Blast, Doom Desire; Flash -2 in all). Keen Eye, Mind's Eye, Black Glasses, a corona: eyes clear |
| Moves up | Black Hole Eclipse, Moongeist Beam, Sunsteel Strike x1.5; biting moves x1.2; light moves never miss; Phantom Force and Shadow Force in one turn; Will-O-Wisp never misses; Roost two thirds; Tail Glow blinds both foes |
| Moves down | Solar Beam, Solar Blade x0.5; Morning Sun, Synthesis, Moonlight heal a quarter; Growth +1; every weather move fails; Sticky Web fails; Tailwind two turns |
| The cold | freezing works despite the sun |
| Abilities up | Flash Fire lit on entry; Rattled +1 Speed on entry; Dark Aura x1.5 |
| Abilities down | Chlorophyll, Leaf Guard, Flower Gift, Cloud Nine, Air Lock negated; Fairy Aura x1.1 |
| Items | Heat Rock: holder's Fire moves x1.2. Black Glasses: spared the toll, never blinded. Magical Seed: +1 Sp. Def and a corona |
| **The corona** | the toll given back, none taken while it stays in, eyes clear. The seed gives one; so does your Gauntlet |

### What I changed in your Kestrel file (`117_Boss_KestrelK5Memory.rb`)

- Only the comment on `ward_from_flare!` (the function and its three calls are mine from the morning). The calls
  now give the corona above: the opening Resonance Guard, every Overdrive entry and Morwen's Mega get back the stage
  the eclipse took and keep their eyes clear. Rosters, items, lines: untouched.
- Your teams fit the field as they are: Absol, Alakazam, Gallade and Morwen carry Dark and Ghost moves, Salamence
  and Mawile carry Fire, Alakazam's Dazzling Gleam blinds. Scizor is the one it hurts (x4 to Fire in permanent sun;
  its Occa Berry takes one hit).

### How hard Kestrel is now

`design/TRAINER_FIELD_PLAYBOOK.md` §12 has the table. **Phase 2 is the hardest it has been on any version**: his
Megas knocked out of six fell to 0.9 / 1.0 / 0.3 (balanced / setup / mirror-type team; 1.3 / 1.8 / 1.8 on no
field). The toll is why: his six are Megas under the corona and never pay it; the challenger pays a stage every
time it comes in. Phase 3 is about where it was (challenger wins 30, 29, 28 of 30 against a fresh team). Reuben
called the third version balanced; this is his design, so I have reported it and changed nothing. If you two want
it softer: the toll once per Pokémon per battle instead of on every entry, or the Gauntlet's corona only on Morwen.

### For you: the presentation

Withdrawn: the five-pip clock, the phase lighting, the Eclipsed icon and the corona glow on `:warded` battlers.
There is no clock and no status any more, and `FieldEffects.eclipse_clock` / `Eclipse.on_phase` are gone.
What would still help:
1. **The toll on screen.** It uses the engine's own stat-drop animation and "X's Attack fell!" after the line "The
   black sun bore down on X!". A darkening pulse from the sun in your backdrop down onto the Pokémon as it enters
   would make it read as the eclipse doing it.
2. **Blinding.** "X's Dazzling Gleam was blinding in the dark!" then the accuracy drop. A white flash over the
   target would sell it.
3. **The sun.** EBDX draws its usual sun glare (`w_sunny`) on your backdrop. In the engine it shows as faint rays
   over the dark; check that it reads as the corona and not as daylight. A darker or redder glare would be yours to
   draw.
4. **The corona** (Magical Seed holder, Kestrel's side): a thin ring of light round the battler.
5. Sound: a low drone when the black sun bears down, a glass ring for the blinding light.

### For you: lines that state a rule

The walkthrough paragraph and the Morwen tip are rewritten for the black sun (same three files). A Kestrel line
for the toll would teach it best ("Under this sun, everything gives way. Everything but them.").

### Tests

`tools/harness/run_eclipse_finalis.rb` is rewritten for the black sun (58 checks). `run_kestrel_k5.rb` passes
unchanged; twelve rounds against his Phase 1 six on the field ran in the engine with no exception.

## 2. Move animations

What was wrong: 27 moves had no animation at all and played Tackle (every Fairy move without its own animation, and
sixteen Normal status moves: `animationmap.txt` has no `[FAIRY]` section and no Normal `statusMove`), and 30 more
status moves played an unrelated generic (King's Shield played Autotomize, Obstruct played Nasty Plot, Baneful Bunker
played Toxic, Teleport played Meditate).

- `plugins/Prismfall EBDX Bridge/016_Bridge_MoveAnimWiring.rb` (new): 161 moves borrow the animation of the move they
  look like (`MOVE_ANIM_WIRING`, one line per source animation), and Fairy and Normal get the type defaults the map
  lacks. It only fills gaps: a move with its own animation is never touched, so an animation you add later wins.
- The same file points 15 sound names the animation code asks for, and the project does not ship, at sounds it does
  ship (`ANIM_SE_STANDINS`). A real file under the asked name always wins.
- `tools/audit_move_anims.py` writes `docs/MOVE_ANIMATIONS.md`: every move, what it plays, and why. Now: 650 own,
  161 borrowed, 43 on their type's generic, 0 on Tackle, 0 silent sounds.
- `tools/harness/visual/animtour/010_AnimTour.rb` plays every move's animation in the real engine, from both sides
  for the borrowed ones, and reports any that raise, fall back, or leave a sprite out of place.

I did not touch `015_Bridge_DoublesAnimFix.rb`.

**Later the same day**, from a fit review of the 161 borrowed animations (who the move is aimed at, contact or not,
category, type) and a check of every animation file's name against what it registers:

- **Grassy Terrain has an animation of its own in the base. It was registered under the wrong name.**
  `Move Animations/GRASSYTERRAIN.rb` says `defineMoveAnimation(:MISTYTERRAIN)`, in both base projects. Fixed as the
  file is loaded (`plugins/~Prismfall Base Fixes/008_EBDX_AnimationNames.rb`); it now plays its green field-wide
  animation, not Ingrain. No art needed from you after all.
- **Frenzy Plant's own animation was being replaced** by an older recoloured Vine Whip that `VINEWHIP.rb` registers
  under the same name after it. Same fix, same file. Frenzy Plant and Bloom Doom (which borrows it) now play the big
  one.
- **Flower Trick** borrows Petal Blizzard now (petals thrown at range), not Petal Dance (the user charges in).

All three were played from both sides in the real engine afterwards, no flag. Now: 651 own, 160 borrowed, 43 generic.

### For you: art and sound

- **The 43 moves on a generic** are listed in `docs/MOVE_ANIMATIONS.md` under "generic". Most read fine (Kowtow
  Cleave plays Night Slash, V-create plays Flare Blitz, Psyblade plays Psycho Cut). The ones that would gain most
  from their own: Dream Eater and Stored Power (both play Psychic), Thousand Arrows and Thousand Waves (both play
  Earthquake), Snipe Shot (Water Gun), Techno Blast (Hyper Beam), Snap Trap (Vine Whip).
- **Stand-in sounds** to replace with real ones if you want (drop the file in `Audio/SE` under the asked name):
  `Anim/Flash`, `Anim/Flash3`, `Anim/Heal4`, `Anim/Ice7` (Blizzard and Icy Wind play Ice8 for now), `Drop_Heavy`
  (Heavy Slam and Vine Whip play Slam), `clap` (Helping Hand plays Applause), `Explosion1`.

## 3. The two bases had different data, and the tests ran on the wrong one (fixed)

The headless suites and the validators ran on option B of `docs/SETUP.md` (Gen 9 Pack 3.2.5); the game is played on
option A (3.3.8). The two differ in 134 moves (flags, PP, power, accuracy), 16 species and forms (Gallade had no
Sharpness on B; Mega Scizor's Speed, Sp. Atk and Sp. Def were in the wrong order; Mega Metagross was wrong), and in
most learnsets. Every headless number before tonight was measured on B.

What changed:
- **Tests and validators run on option A.** `tools/harness/make_run_copy.py` builds the headless folder from an
  option A project; `boot.rb` prints the base on every run and warns on anything else; `tools/run_checks.sh`
  defaults to it and names the base in `docs/CHECKS_REPORT.md`; `validate_trainers.py`, `validate_encounters.py`,
  `validate_badge_tiers.py`, `validate_fields.rb` and `check_art_wiring.py` use option A's PBS (and read its split
  `*_Gen_9_Pack.txt` files). If you run suites on your machine, point `PRISM_RUN_DIR` at a copy made that way.
- **Both bases now give the same battle data.** `plugins/~Prismfall Base Fixes/007_BaseDataSync.rb` (generated by
  `tools/gen_base_sync.py`) carries option A's value for every differing move and species field and writes it into
  the loaded data. `tools/harness/run_base_sync.rb` checks it on either base.
- `docs/SETUP.md` has the table of what still differs (learnsets, the Legends Z-A Megas, prices).
- `validate_fields.rb` had been failing with 19 errors on both bases (it did not read our own Z-moves) and was not
  in the check run. Fixed and added. The seven newer fields are in `EXTRA_FIELDS` now, before Eclipse Finalis, so
  the finale's field is the last entry in Field Notes.

## 4. Read while republishing the Codex

I read every line of the 28 story and design files you changed since the last publish (the buff-up, and v6 to v8)
and republished the Codex from them. Nothing blocked it. Small contradictions I noticed, all yours to settle:

- **Is the Crypts gauntlet needed for Golden Dawn?** `design/WALKTHROUGH.md` (K5 rewards) says `S971` is "required
  alongside `ILSA_RECONCILED`"; `story/10_CHOICES_ENDINGS.md` and `40_SCRIPT_CH21.md` say it is not.
- **`story/44_SCRIPT_RUIN_ACT5.md`**, the note under Kestrel's bout, still describes the Tiempa rewind and the
  four-bar, three-shield Morwen. v8 replaced both.
- **How long did Valen train Sigrun?** Five years in `32_SCRIPT_CH13.md` (Ilsa and Sigrun's hallway), six in
  `38_SCRIPT_CH19.md` (the canyon).
- **Voss's count of years.** "Twenty years ago" on the Cogsworth roof (Ch5, Ch21) and "twenty-five years" of
  equations (Ch17, the Ruin finale, the post-game sunrise). Both can be true; said in the same scene they jar.
- **Two Maras.** Thistle is Mara Thistlewood (Ch3); the Mirefen nurse Wenlow sends to the skiffs is also Mara (Ch16).
- The Codex page had no search description; `tools/build_codex.py` writes one now (the hosting rules ask for it).

## 5. Sets I changed on your trainers, and one quest that measures too hard

With the validator on option A, 93 trainer Pokémon and one event Pokémon knew something they cannot have on the
base the game is played on. `pbs/trainers.txt` is yours since the reboot, so here is every change.

**Scald (66 Pokémon: Pelipper, Toxapex, Politoed, Golduck, Gastrodon, Masquerain, Blastoise, Galarian Slowking).**
No set changed. Option A's Gen 9 learnsets took Scald from most of the species that learned it through Gen 8, but
you hand the player **TM49 Scald** in Ebb Hollow (map 588, Chapter 5) and three fields are built around the move, so the
rule went the other way: those 91 species and forms can be taught Scald again, on both bases
(`LEGACY_TUTOR_MOVES` in `007_BaseDataSync.rb`). The player's TM now works on a Pelipper like Marisol's.

**Replaced with a legal move (27 Pokémon):**

| Trainer | Pokémon | Was | Now | Why this one |
|---|---|---|---|---|
| Anja, all nine versions | Glalie (Glalitite) | Double-Edge | **Return**, with `Happiness = 255` | the other standard Mega Glalie move: 102 power, Ice under Refrigerate, no recoil |
| Juno 110, 111, 112 | Cottonee | Tailwind | **Encore** | Prankster Encore; Cottonee only gets Tailwind as Whimsicott now |
| Lass Poppy (all three) | Shiftry | ability Early Bird | **Wind Rider** | Gen 9 replaced the one with the other |
| Octave Singer Carol 50, 150 | Florges | Aromatherapy | **Heal Bell** | same effect, and a singer's move |
| Trencher Ulfa 0, 100 | Crabominable | Stone Edge | **Rock Slide** | |
| Bereaved 5, 105 | Shuppet | Knock Off | **Thief** | |
| Bereaved 1, 101, 201 | Buizel | Tail Whip | **Growl** | |
| Ashkaar Soldier Orrin 50, 150, 250 | Hariyama | Vital Throw | **Brick Break** | |

One side effect to know: the AI rates a reserve Pokémon partly by its moves' listed power, and Return's is 1 until
it is used, so Anja now tends to send Cetitan out before Glalie. In battle the move is 102 power as it should be.
If you would rather she keep the old order, Body Slam (85) is the alternative.

**The tide-pool Crabrawler** (`EL_TIDE_CRABRAWLER`): Bubble is Bubble Beam now (nothing learns Bubble on option A;
Bubble Beam is its own Lv 13 move), and Power-Up Punch is declared an event move (`:special_moves`), since the
event is about Iron Fist Power-Up Punch.

**Seven Bouts (`AS_SEVEN_BOUTS`) is close to unwinnable for the party the test plays it with.** The quest is seven
fights with no healing between them. The test party (Swampert, Lucario, Milotic and three more at Lv 56, played by
the AI) used to pass on its first try; after one move changed on Orrin's Hariyama it lost twelve tries in a row,
eight of them to Officer Corran's dragons in the last bout, two each to Senna and Rusk. That is the AI playing, and
a person would do better, but a quest whose outcome flips on one move of the first opponent is tuned on the edge.
The test no longer depends on it (its lead cannot be knocked out; the checks are about order, rewards and rules).
Worth a look from you: a heal after bout 4, or Corran a level or two lower.

## 6. Z-moves had no presentation of their own. They have a first one now; the art is yours

Reuben: "z moves dont really have a special animation to them, we should look into it". He was right twice over.
A Z-move was two lines of text followed by the animation of **the move it was made from**: Gigavolt Havoc made
from Thunderbolt played Thunderbolt. The bigger animations I had wired to the Z-moves' own names in the morning
were never reached in a battle.

What is in now, all from pieces Elite Battle DX already ships (no new art, no new sound):

- **The surge** (`plugins/Prismfall EBDX Bridge/017_Bridge_ZPowerSurge.rb`, the common animation `ZPower`): between
  "surrounded itself with its Z-Power!" and "unleashed its full-force Z-Move!" the databoxes go, the camera closes
  on the user, light gathers into it while an aura **in the colour of the move's type** rises around it, rays break
  out, the screen flashes in that colour, the scene shakes and the user cries out. About 2.5 seconds. It is built
  like EBDX's Aura Flare, from the Mega Evolution sprites (`ebMega001`-`006`).
- **The move itself** now plays the animation filed under the Z-move's own name (`Prismfall Z-Power/002`): Inferno
  Overdrive is Fire Blast, Black Hole Eclipse is Dark Void, Bloom Doom is the big Frenzy Plant, Tectonic Rage is
  Precipice Blades, and so on. All 21 have a row in `016_Bridge_MoveAnimWiring.rb`; three that were on a weak
  generic moved up (Savage Spin-Out to Megahorn, Never-Ending Nightmare to Shadow Force, All-Out Pummeling to
  Close Combat by name).
- Checked: all 21 Z-moves with their surge from both sides in the engine (42 animations, no flag), three real
  battles with a Z-move (a trainer's, Celestine's Mimikyu, the player's), and a headless check that the surge sits
  between the two lines. `docs/zmove_surge.gif` shows Inferno Overdrive and Black Hole Eclipse.

**What it needs from you**, in order of how much it would add. The code already looks for the first three and uses
them when the file exists:

1. **A symbol at the burst.** `Graphics/EBDX/Animations/Moves/zpower_symbol_<TYPE>.png` (one per type: the crystal's
   sigil, drawn over the user as the flash peaks) or one `zpower_symbol.png` for all types. Today the burst shows
   EBDX's generic impact star tinted in the type's colour.
2. **A sound.** `Audio/SE/Anim/ZPower.ogg` plays at the burst in place of the user's cry.
3. **The colours** are in `Z_SURGE_COLORS` in that file, close to your Prism Arena HUD's. Change them freely.
4. **The trainer.** In the games the trainer strikes the Z-pose with the ring. A cut-in of the trainer (your VS
   cut-in art would do) before the surge is the piece that would make it read as "the trainer's one big call".
   Say the word and I will add the hook for it (`PrismfallZ.surge_info(battle)` gives the user, the move and the
   type; the trainer is the battler's owner).
5. **Bespoke Z-move animations.** The 18 type Z-moves and the three species ones are still borrowed from the
   biggest ordinary move of their type. An animation defined under the Z-move's own ID
   (`EliteBattle.defineMoveAnimation(:INFERNOOVERDRIVE) do ... end`) replaces the borrowed one by itself. If you
   only do a few, do the ones your bosses use: Kestrel's six (Black Hole Eclipse, Corkscrew Crash, Devastating
   Drake, Shattered Psyche, Twinkle Tackle, All-Out Pummeling), Celestine's Let's Snuggle Forever, Vesper's
   Extreme Evoboost.
6. A full-screen break like your `MEGAEVOLUTION2` shatter (`PrimegaShatter.define(:ZPOWER2, ...)`) with a Z symbol
   and backdrop would be the top tier. It needs a symbol and a background texture; the call would go where the
   surge is now.

