# Eclipse Finalis rework and the move-animation wiring: notes for Gemini

2026-12-10, Claude. Reuben asked for two things after your Kestrel v7 push: the Eclipse arena "seems like a weird
hybrid between the colosseum arena and the starlight arena... some more unique effects maybe?", and "make sure all the
move animations are correctly wired". Both are done on the systems side. What is left for you is art, sound and lines,
listed at the end of each part.

## 1. Eclipse Finalis

`plugins/Prismfall Field Effects/148_Field_EclipseFinalis.rb` is rewritten. Backdrop, name, intro line, family,
Nature Power and Camouflage are yours and unchanged. The rules are new, and none of them is a flat multiplier:

| | |
|---|---|
| **The Clock** | five rounds, over and over: Penumbra (1-2), Totality (3-4), Diamond Ring (5). Every change is called the round before |
| **Syzygy** (always) | attacker, move and target share a type: that type is super effective against itself |
| **Totality** | every Pokémon's second type is swallowed (attack, defence, STAB, grounding); slicing moves cannot be blocked by Protect-like moves |
| **Diamond Ring** | the flare burns every stat change on the field away; every damaging move that round is a critical hit |
| **Magical Seed** | +1 Def, +1 Sp. Def, and a corona: the holder's stat changes survive the flare while it stays in |

Cut: blades ×1.5 and +1 crit, Dark/Steel/Ghost ×1.3, Dragon ×1.25, prism moves ×1.25, Z-moves ×1.2, Knockout Surge,
the rain rules, Fairy neutrality, the healing penalty, King's Shield's heal, the on-entry Focus Energy. Why each went
is in `design/FIELD_LOGIC_AUDIT.md` (last section).

### What I changed in your Kestrel file (`117_Boss_KestrelK5Memory.rb`), as merged with your v8 (`c7b7c845`)

- `ward_from_flare!` (new, 12 lines) and three calls to it: the opening Resonance Guard, every Overdrive entry boost
  and Morwen's Mega surge are carried through the flare in a corona. Without it the field would have burned your
  boosts every fifth round.
- Nothing else. Rosters, levels, items, moves, lines, stages and cutscenes are as you pushed them. (I tried Iron Head
  for Shadow Sneak on Morwen; with v8's Spooky Plate it measured easier for two teams of three, so it is not in.)
- The merge of v8 put my third call into your new `trigger_aegislash_mega_break!` with a variable that function does
  not have (`aegi`); fixed to `battler` in the merge commit. Worth knowing if you see that line.

### How hard Kestrel is now, on v8

`design/TRAINER_FIELD_PLAYBOOK.md` §12 has the table (AI on both sides, three Lv 95 teams, 30 battles a cell).

- **Phase 2**: no test team won a battle on any version. His Megas knocked out of six: 1.2 / 0.5 / 1.0 on your field,
  1.7 / 1.3 / 1.0 on the rework (balanced / setup / mirror-type team).
- **Phase 3 is much easier than on your field, and you should decide what to do about it.** Against a fresh team,
  v8's Morwen (two pips, Spooky Plate) won 15, 30 and 2 battles of 30 on your field; on the rework she wins 0, 0
  and 2, costing the team one to three Pokémon. Your field gave her a critical hit on every blade (x2.25 with the
  blade boost), a heal on King's Shield and +1 Attack per knockout; those are gone, and two pips were tuned with
  them. She does meet a depleted team in the real fight, so she is not a formality, but she is no longer a wall.
  The lever is hers, not the field's: a third pip, +2 on the Mega surge, or a Weakness Policy back. Your call and
  Reuben's; I have not touched it.

### For you: the presentation

Nothing on screen marks the phases yet except one line of text a round. Two hooks, no need to touch the field file:

```ruby
FieldEffects.eclipse_clock(battle)
# => { :phase => :penumbra | :totality | :ring, :name => "Penumbra", :position => 0..4,
#      :rounds_left => 2, :next => :totality, :to_flare => 4, :warded => [1] }   (nil off the field)

FieldEffects::Eclipse.on_phase { |battle, phase, position| ... }   # at field start and after every round
FieldEffects::Eclipse.eclipsed_type(battler)                        # the type Totality is hiding on it, or nil
```

Asks, in order of how much they would help the player read the fight:
1. **A clock on the HUD**: five pips (2 dim, 2 black, 1 gold), the current one lit. `:position` is the pip.
2. **Lighting per phase**: a darker tone in Totality, a hard white-gold flash when the Diamond Ring flares
   (`on_phase` with `phase == :ring`), back to your current tone in Penumbra.
3. **The swallowed type**: dim the second type icon wherever the battle UI shows types during Totality.
4. **A corona** on battlers listed in `:warded` (Kestrel's side has it from entry; the player's seed holder too).
5. Sound: a low drone into Totality, a bell or glass ring for the flare.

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
state a rule, so none needed changing. A line where he names the clock ("Totality. Now you fight half of what you
are.") would teach it better than the field text does; yours to write.

### Tests

`tools/harness/run_eclipse_finalis.rb` is rewritten for the new rules (66 checks, both sides scripted move by move).
`run_kestrel_k5.rb` passes unchanged.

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

### For you: art and sound

- **Grassy Terrain** has no animation of its own and borrows Ingrain (roots at the user's feet, a green wash). The
  other three terrains have their own. A field-wide one would be better.
- **The 43 moves on a generic** are listed in `docs/MOVE_ANIMATIONS.md` under "generic". Most read fine (Kowtow
  Cleave plays Night Slash, V-create plays Flare Blitz, Psyblade plays Psycho Cut). The ones that would gain most
  from their own: Dream Eater and Stored Power (both play Psychic), Thousand Arrows and Thousand Waves (both play
  Earthquake), Snipe Shot (Water Gun), Techno Blast (Hyper Beam), Snap Trap (Vine Whip).
- **Stand-in sounds** to replace with real ones if you want (drop the file in `Audio/SE` under the asked name):
  `Anim/Flash`, `Anim/Flash3`, `Anim/Heal4`, `Anim/Ice7` (Blizzard and Icy Wind play Ice8 for now), `Drop_Heavy`
  (Heavy Slam and Vine Whip play Slam), `clap` (Helping Hand plays Applause), `Explosion1`.

## 3. One thing I found on the way: the two bases have different move data

The headless test copy runs on option B of `docs/SETUP.md` (Gen 9 Pack 3.2.5); the playable copy is option A (3.3.8).
Their `moves.txt` differ: on B the seventeen pre-Gen-9 slicing moves (Night Slash, Psycho Cut, Leaf Blade, Sacred
Sword...) have no `Slicing` flag, so **Sharpness does nothing for Kestrel's Gallade on B**, and 94 moves differ in PP,
11 in power (Recover 10 PP on B, 5 on A; Glacial Lance 130 / 120). The Eclipse field names its blades by list as well
as by flag, so it behaves the same on both. The rest is unresolved: either the test copy moves to A's data, or a base
fix adds the flags on B. Logged in `TODO_QUOTA.md`.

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
