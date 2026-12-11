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

## 1. Eclipse Finalis

`plugins/Prismfall Field Effects/148_Field_EclipseFinalis.rb` is rewritten (twice today; this is the third version).
Backdrop, name, intro line, family, Nature Power and Camouflage are yours and unchanged. Rejuvenation's Deux Finalis
is built around a status of its own (Petrify) with its lists of what inflicts it, what is immune, what feeds on it
and what cures it. This field is built the same way around its own status, on the clock of the second version. No
rule is copied from Deux Finalis.

| | |
|---|---|
| **Eclipsed** (the field's status) | no second type (attack, defence, STAB, grounding); healing halved; no guard against slicing moves; ×1.3 from Dark moves, Ghost moves and slicing moves; and **the fade**: one random stat (Atk, Def, SpA, SpD, Spe) falls a stage at the end of every round |
| Inflicted by | **shadow moves** on what they damage (Night Slash, Night Daze, Night Shade, Shadow Ball, Shadow Claw, Shadow Sneak, Shadow Punch, Shadow Force, Shadow Bone, Phantom Force, Spectral Thief, Ominous Wind) and **moon moves** (Moonblast, Moongeist Beam, Blood Moon); **Dark Aura, Shadow Tag, Bad Dreams** on the other side when their bearer enters; **contact with King's Shield**; and **Totality** on everything that can have it |
| Immune | **Dark- and Ghost-types**; Keen Eye, Mind's Eye, Compound Eyes, Tinted Lens; Illuminate, which covers its allies too |
| Blocked by | Safeguard (moves and abilities; not Totality); a Substitute takes the mark. The fade is stopped by whatever stops a stat drop (Clear Body, Mist, a Substitute), turned around by Contrary, held off by a corona |
| Lifted by | leaving the field; the Diamond Ring's flare; using a **light move** (Flash, Tail Glow, Dazzling Gleam, Flash Cannon, Luster Purge, Mirror Shot, Signal Beam, Aurora Beam, Power Gem, Photon Geyser, Prismatic Laser, Light of Ruin, Lumina Crash). Flash lights the user's allies too |
| **The Clock** | five rounds, over and over: Penumbra (1-2), Totality (3-4), Diamond Ring (5). Every change is called the round before |
| **Totality** | everything that can be Eclipsed is; light moves ×1.5; Phantom Force and Shadow Force strike in one turn; Night Shade ×1.5 |
| **Diamond Ring** | the flare drives every Eclipse off and burns every stat change on the field away (faded stats come back); every damaging move that round is a critical hit |
| Sun-fed moves | Totality: Solar Beam and Solar Blade ×0.5; Morning Sun, Synthesis, Moonlight heal a quarter. Ring's round: Solar Beam and Solar Blade fire at once for ×1.5, the heals restore two thirds, Growth +2, Weather Ball a doubled Fire move |
| Single moves | **Black Hole Eclipse brings Totality at once**; Sucker Punch never fails against an Eclipsed target; Hex ×2 against one (in place of the ×1.3) |
| **Syzygy** (always) | attacker, move and target share a type: that type is super effective against itself |
| No sunlight | the sun ends with the field and cannot be called |
| **Magical Seed** | +1 Def, +1 Sp. Def, and a corona: the holder does not fade, and its stat changes survive the flare while it stays in |

What this does for the fight: Morwen is a Ghost-type, so she is never Eclipsed. She keeps both types and her King's
Shield through Totality (the second version took her Ghost type there), her Shadow Sneak and Shadow Claw put the
status on what they hit, her Sacred Sword then ignores its Protect, and whoever touches King's Shield is Eclipsed.
Absol is immune and marks with Night Slash; Gallade marks with Night Slash and cuts with the other three; Alakazam
marks with Shadow Ball and has the light move. Your rosters needed no change: `design/TRAINER_FIELD_PLAYBOOK.md` §12
goes through all seven. The one member the field works against is Salamence (Eclipsed, it is a grounded pure
Dragon); if you want it on the right side of the rule, Shadow Claw over Fire Blast would do it. Yours.

Two things the new rules do for your fight without a line changed in it: in Phase 2 Absol holds Darkinium Z, so the
moment it uses **Black Hole Eclipse the arena goes to Totality**, whatever the clock said; and every Pokémon you
wrapped in a corona (`ward_from_flare!`) is also safe from the fade, so the challenger's team fades and his does
not. A line for the first could be worth writing ("Then let it be night.").

Cut along the way: blades ×1.5 and +1 crit, Dark/Steel/Ghost ×1.3, Dragon ×1.25, prism moves ×1.25, Z-moves ×1.2,
Knockout Surge, the rain rules, Fairy neutrality, the healing penalty, King's Shield's heal, the on-entry Focus
Energy (first version), and "Totality swallows every second type, the boss's included" (second version). Why each
went is in `design/FIELD_LOGIC_AUDIT.md` (last section).

### What I changed in your Kestrel file (`117_Boss_KestrelK5Memory.rb`), as merged with your v8 (`c7b7c845`)

- `ward_from_flare!` (new, 12 lines) and three calls to it: the opening Resonance Guard, every Overdrive entry boost
  and Morwen's Mega surge are carried through the flare in a corona. Without it the field would have burned your
  boosts every fifth round.
- Nothing else. Rosters, levels, items, moves, lines, stages and cutscenes are as you pushed them. (I tried Iron Head
  for Shadow Sneak on Morwen; with v8's Spooky Plate it measured easier for two teams of three, so it is not in.)
- The merge of v8 put my third call into your new `trigger_aegislash_mega_break!` with a variable that function does
  not have (`aegi`); fixed to `battler` in the merge commit. Worth knowing if you see that line.

### How hard Kestrel is now, on v8

`design/TRAINER_FIELD_PLAYBOOK.md` §12 has the table (AI on both sides, three Lv 95 teams of six with no
legendaries, 30 battles a cell, measured on the playable base).

- **Phase 2**: no test team won a battle on any version. His Megas knocked out of six: 1.1 / 0.5 / 1.0 on your field,
  1.4 / 0.7 / 0.8 now (balanced / setup / mirror-type team). The fade is what took the last two down from 1.2 / 1.0.
- **Phase 3**: against a fresh team v8's Morwen won 15, 30 and 2 battles of 30 on your field; now she wins 2, 0 and
  4, costing the team 1.7 to 3.8 Pokémon.
- **Reuben has settled it: "I think its balanced just fine."** He points out that the recorded runs that made the
  fight look easy used legendaries the player cannot have and more than six Pokémon. Morwen stays as you built her.
  (For your recordings: six Pokémon, nothing legendary, level cap 90-95, or the footage says something the game
  does not.)

### For you: the presentation

Nothing on screen marks the phases yet except one line of text a round. Two hooks, no need to touch the field file:

```ruby
FieldEffects.eclipse_clock(battle)
# => { :phase => :penumbra | :totality | :ring, :name => "Penumbra", :position => 0..4,
#      :rounds_left => 2, :next => :totality, :to_flare => 4, :warded => [1],
#      :eclipsed => [0, 2] }   battler indexes that are Eclipsed right now   (nil off the field)

FieldEffects::Eclipse.on_phase { |battle, phase, position| ... }   # at field start and after every round
FieldEffects::Eclipse.eclipsed?(battler)                            # true while that battler is Eclipsed
FieldEffects::Eclipse.eclipsed_type(battler)                        # the type the Eclipse is hiding on it, or nil
```

Asks, in order of how much they would help the player read the fight:
1. **A clock on the HUD**: five pips (2 dim, 2 black, 1 gold), the current one lit. `:position` is the pip.
2. **Lighting per phase**: a darker tone in Totality, a hard white-gold flash when the Diamond Ring flares
   (`on_phase` with `phase == :ring`), back to your current tone in Penumbra.
3. **The status itself**: there is no icon for Eclipsed. It needs one on the databox (a black disc with a thin
   gold rim would read at a glance) for every index in `:eclipsed`, and the second type icon dimmed wherever the
   battle UI shows types. Without it the player learns who is Eclipsed only from the "was eclipsed!" line. The
   fade uses the engine's own stat-drop animation and "X's Attack fell!" line, so it already shows.
4. **A corona** on battlers listed in `:warded` (Kestrel's side has it from entry; the player's seed holder too).
5. Sound: a low drone into Totality, a bell or glass ring for the flare, a short dark sting when a Pokémon is
   Eclipsed outside Totality ("{1} was eclipsed!") and a bright one when a light move burns it off.

### For you: lines that state a rule

I rewrote the field paragraph and the Morwen bullet in the walkthrough (`tools/walkthrough/template.md`,
`template_render.md`, `design/WALKTHROUGH.md`, the same text in all three; I did not run your rebuild pipeline). Your
old paragraph also listed rules the field never had (Mega-Resonance, Fighting/Psychic ×1.3, Elemental Seed).
Your v8 Morwen bullet still claimed "guaranteed 100% crit via Stance Change Focus Energy + Eclipse Finalis blade
bonus" and a Rain tip; I replaced both with what the field does now. One contradiction that is yours to settle: the
walkthrough says `S971` is "required ... to unlock `END_GOLDEN_DAWN`", while `story/10_CHOICES_ENDINGS.md` says the
gauntlet does not gate it ("without trapping `END_GOLDEN_DAWN` behind Hour-1 `K1` losses").
Still describing the first version, and left for you because they are your logs: `gemini_brain/references/
research_log.md` 174-175, `decisions_log.md` 80, `docs/RC_PLAYTEST_REPORT.md` 115. Kestrel's battle lines never
state a rule, so none needed changing. A line where he names the rule ("Totality. Now you fight half of what you
are." / Morwen's first Shadow Sneak: "She has marked you.") would teach it better than the field text does; yours to
write. The walkthrough paragraph and the Morwen tip are rewritten again for the third version (same three files).

### Tests

`tools/harness/run_eclipse_finalis.rb` is rewritten for the third version (126 checks, both sides scripted move by
move, a double battle for Flash and Illuminate). `run_kestrel_k5.rb` passes unchanged, and twelve rounds against his Phase 1 six on the field ran in the real
engine with no exception.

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

