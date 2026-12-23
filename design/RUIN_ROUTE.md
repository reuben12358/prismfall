# The Ruin route: what it is, how big it is, and what it needs (Claude, 2026-12-22)

Reuben: "how big is our ruin route compared to renegade route? ... renegade route is 10 hours long, not adding for the time
that goes into planning fights ... renegade's fights are some of the hardest fights in the story, how are we doing that
for us?"

The story is Rev 2.1's (`story/61`–`70`, `gemini_recommends/2026-12-15_story-reboot-act1-to-3/PROPOSAL.md` 12.6). The old
story's route ("Seven Crowns, Zero Light", `story/12`, `43`, `44`) is only on saves begun before 2026-12-22.

> **The story of this route changed the same night: `design/RUIN_OUTLINE.md`.** You get there by a tipping point (Core 079), with
> Vex's help, and nobody knows it was you until Chapter 15. This file is about the fights, which stay.

## What happens

As built. You take the Mind Plate at the end of Chapter 12 instead of pulling Harlan clear, if you're past the tipping point.
From there you take all seventeen yourself, and everybody you ever met, Orin included, ends up on the same side against you.

| Ch | What you do | Who tries to stop you |
|---|---|---|
| 13 | Drill Darkglass Mine for the Stone Plate; Groudon wakes because of you | Ilana, Groudon |
| 14 | Break Giratina's vigil for the Spooky Plate; Ysolde bars the Hospice to you | Giratina, Juno |
| 15 | Tear the Iron Plate out of the Crucible | Hollis and Roman, Zekrom |
| 16 | Climb Underveil's flooded steps, and go down into the drowned cathedral | Roman and Tessa, then Reid and Mila, then what lives on the Dread Plate |
| 17 | Take the Pixie Plate from under the Great Tree | Ilana, on her own conscience |
| 18 | Pry the last Plate from the White-Flame altar | Reshiram |
| 19 | There is no Festival. You walk through the Eighteen Gates alone | Hollis and Astrid, Juno, then Harlan with Zygarde |
| 20 | Force the Plates into the Jewel | Tessa and Mila, Reid and Roman, Orin, then Arceus |

You still fight every gym. **The ending:** nobody is left to stop you, and nobody is left at all.

## How big it is

Counted in the built maps, only what no other route has:

| | Ruin | The road to Orin, same chapters |
|---|---|---|
| Story fights | 16 | 15 |
| Dialogue | about 2,000 words | about 6,200 words |
| Wardens' last stands (Core 038/078, optional) | 20 bouts in 6 gauntlets | none |
| Contracts (Trials 125) | 5, four with a fight | none |
| Places only it has | none | none |
| Playable sections as somebody else | none | 2 (Roman, Tessa) |

Fights run about 15 turns. At ten minutes a won fight, the route's own content is **six to seven hours, nearly all of it
battle**, and about three without the optional gauntlets. Renegade is about ten, with its own areas and scenes. We are
short on everything except fights.

## Nobody holds back

Reuben, the same evening: "dont ease trainers on ruin route, give it ur best attempt at pure bullshit while being lore
'accurate'". `plugins/Prismfall Bosses/134_Boss_RuinRoute.rb`, on Standard and Hard, from the moment the Mind Plate is
yours. Casual has none of it. Nothing is explained before it bites.

| Who | What they do | Where it comes from | A way through |
|---|---|---|---|
| Everybody | their Hard team and the Hard AI, on Standard too; the ace has 2 bars, 3 on Hard | | |
| Every pair | when one falls, the other's Pokemon rises (attack and Speed) | "I'd still rather lose beside them than win like you" | bring them down together |
| Ilana | her lead is picked against yours; each broken shield disables the move you just used; at Gloaming each of hers that falls costs yours 1/3 of its HP | the strategist who swept Reid 6-0; "on her own conscience" | lead with something she'll misread |
| Juno | each of hers hangs on once at 1 HP; at the Gates she has brought the orchard: Grassy Terrain that stays; when one of hers falls the others get half their HP back, and the next one up has grown (attack and Speed) | the orchards of Windfall Row | priority, hits that land twice; finish them close together |
| Hollis | no switching for two rounds, and for two after each broken shield | "Cogsworth is sealed against you" | Ghosts, Shed Shell, U-turn |
| Roman | his Pokemon draws every single-target hit meant for his partner's | "Hold the line behind me, all three of you" | moves that hit both |
| Tessa | a move you've already used does 40% less | her notes | never the same move twice |
| Mila | the first of the pair's to fall gets back up on half; her snow doesn't stop | she leaves nobody behind | spend a weak hit on the first one |
| Reid | every stat you raise, he raises | "chasing your shadow" | don't set up |
| Astrid | Reflect and Light Screen from round one, and again at each broken shield | Isenmar's shields | Brick Break, Defog, Infiltrator |
| Harlan | your raised stats go back to nothing each round; Zygarde's last bar is Complete, at full HP | the Guardian of Order | Ice, and nothing that needs time |
| Orin | no Mega and no Z-Power for you; each broken shield switches off your Abilities | the Resonance Dampener he used on Zygarde | a team that lives by neither |
| The Wardens | their sigil bosses in the last stands | | |

Test: `tools/harness/run_ruin_rules.rb` (every rule fought for real; off the route and on Casual they never fire).

## How hard it is

Won at the level cap on Standard, 30 fights each. "Prepared" has good types and good moves and no plan. "Planned" is one
team built for that fight out of what the road has by then (`tools/harness/winrates_planned.rb`). The AI plays both sides
and plans nothing, so read them as "at least". Where two numbers would differ, "planned" is the better of two pilots: the
ordinary AI, and one that thinks as the story bosses do (`PRISM_SMART=1`).

| Fight | This morning | Prepared, now | Planned, now |
|---|---|---|---|
| Ch13 Ilana | 43% | 3% | 7% |
| Ch13 Groudon | 3% | 3% | |
| Ch14 Giratina | 0% | 0% | |
| Ch14 Juno | 97% | 0% | **47%** |
| Ch15 Hollis and Roman | 53% | 0% | 3% |
| Ch16 Roman and Tessa | 83% | 0% | **0%**, four of their six left |
| Ch16 Reid and Mila | 70% | 0% | 23% |
| Ch16 the Zoroark in the cathedral (Bosses 137, new 2026-12-23) | | 0% | 50% (Hard 17%) |
| Ch17 Ilana | 23% | 7% | 13% |
| Ch19 Hollis and Astrid | 13% | 0% | **0%**, three of their eight left |
| Ch19 Juno | 30% | 10% (before her new team) | 14% |
| Ch19 Harlan and Zygarde Complete | 7% | 0% | 20% |
| Ch20 Tessa and Mila | 67% | 0% | 17% |
| Ch20 Reid and Roman | 20% | 0% | 13% |
| Ch20 Orin | 10% | 13% | 13% |
| Ch20 Arceus | 3–23% | 3–23% | |

Hard is 0% nearly everywhere for a prepared team (Juno at the Gates 3%).

**Two pairs have never been beaten here:** Roman and Tessa in Chapter 16 (four different teams), Hollis and Astrid in Chapter 19
(three). The one win against Roman and Tessa was a team with a Machamp, which you can't have by then. The pilots don't use Fake
Out, sleep, Taunt or Haze on purpose, and a person can. If somebody plays the route and finds a wall, it is one of these.

**Looked at again, 2026-12-23.** Half of it was the pilot: with Roman in front, it aimed fire at the Corviknight and hit a Tyranitar with it, every turn. `winrates_knows.rb` (`PRISM_KNOWS=1`) is one that has met the
rules before, and `search_planned.rb` swaps the team one Pokemon at a time looking for one that wins. **Roman and Tessa have been beaten now,** 2 of 22 with a Tsareena beside the Fighting types (nobody uses
priority on her side), so it's a very hard fight and not a wall. **Hollis and Astrid have too,** once in 22 (Eelektross and Lanturn on Discharge, Brick Break for the wall, a Volcarona and a Metagross with it); on average 2.8 of their eight are left. Neither was made easier.

The Wardens' last stands, one bout at a time, before the sigils: Ysolde 37%, Dorian 50%, Bastian 63%, Kaito 80%, Tamsin
and Juno 97%. In the game they come back to back with no Bag and half a heal.

## Fixed on 2026-12-22

Choosing Ruin also woke everything the old story had hung on the same switches. Aurelius sat on his throne, Kestrel
stood at the Gates and Dask's Splinter could be picked up, all from the first step of Chapter 13. Core 078 keeps those
off the new story, and opens each Warden's last stand once that Warden's gym is behind you. Magnus and Nyx's is back.

Walked from the Veiled Throne to the end in the real engine the same night (`060_RebootRuin.rb`), battles won for the walker, and
set past the Coronation Road's lanterns (a road puzzle with its own test).
One crash found and fixed, and it wasn't Ruin's: any fight against two trainers with a single Pokémon left standing stopped
with a script error. It's a 1v2 now (Core 080).

## What it needs to pass Renegade

The target is twelve hours of its own, and hard in more ways than numbers.

**Mine (fights, quests, rules)**
1. **Six bosses only this route has,** one a chapter from 13 to 18, each guarding a Plate. Several bars, no catching, and a
   mechanic that turns your habits against you, never who is on your team. First ideas:
   - one that copies the moves you use most;
   - one that remembers how you beat it and changes its answer on the second try.

   **Built (2026-12-23): the Zoroark under the Drowned Cathedral, Chapter 16** (`137_Boss_DrownedFaces.rb`, `run_drowned_faces.rb`). It wears the best partner of
   each of the four you have just beaten, one a bar, with one of that partner's moves. It is Dark under every face. A hit takes the face off and it finds another a round later; the
   type that broke a bar does half to the next. Groudon, Giratina, Zekrom and Reshiram hold their own chapters' Plates already; Chapter 17 is Ilana's, and the quiet at the tree is worth more than a sixth fight.
2. **The kingdoms fight back.** Wardguard patrols on the roads once you hold ten Plates; the ordinary trainers of a
   kingdom you robbed come back at full strength.

   **The patrols are built (2026-12-23, `Core 088`, `run_ruin_patrols.rb`).** From Chapter 13, on any road with grass: a bird with a ring on its leg comes down, looks at you and goes; twenty-six
   steps later two of the local garrison run up and it's two against you. Nothing says so. Get off that road in time and nobody finds you. They tell each other what type you hit people with, so
   they send Pokémon that don't mind it, and whoever does is holding the Berry. The fourth patrol has a third trainer, straight after, no rest. Two a chapter. Measured over 18 fights each: on Standard
   6-17% for the test's unprepared team and 11-67% for a prepared one (Gym 18 is 3%), on Hard 0-6%, on Casual about 90%. Since the roads can be left, every one of them can be avoided.

   **The people on the road come back, too (2026-12-23, `Core 089`, `run_ruin_returns.rb`).** You take a Plate, and the ordinary trainers of that land get up again: 363 people on 133 maps, the
   hiker, the twins, the boy from the first road of all. They don't shout and run. They stand where they always stood and turn as you go by. Come within sight and they walk over, and whoever else
   is on that road comes running, so it's nearly always two against you. They have the Pokemon they had when you met, grown up, at your cap. Beat them and they go home, and nobody ever stands
   there again: by Chapter 19 the roads are empty.
   **Their rule: you robbed them, so they rob you.** When one of theirs goes down, the Pokemon that did it loses what it's holding, and the next one they send out is holding it (all yours again
   afterwards). The way through is to bring something nobody wants; they'll take an Iron Ball too, and they have a line for it.
   Walked end to end in the real engine the same night, from the throne to the pier (battles won for the walker): two or three patrols a chapter, and eight of the road's own people on the way without
   looking for them (Nadir, the Rift, Dominar's Toll, the Pilgrim Pass). Most only watched the walker pass, so they look four tiles further than they used to now, not two.
   When each land wakes: Lucent's roads after the throne, Ossaria after Darkglass Mine, Gravenmoor's after the Barrow, Zenith after the Crucible, Nadir after Underveil, Elowen after the Great Tree,
   Ashkaar and Isenmar after the White Flame. No Gyms (the Wardens' last stands are there).

   | 18 fights each | Casual | Standard | Standard, prepared | Hard |
   |---|---|---|---|---|
   | Ch14, two of them / one | 100% / 100% | 16% / 61% | 55% / 88% | 11% / 27% |
   | Ch16, two / one | 88% / 94% | 5% / 16% | 11% / 61% | 0% / 0% |
   | Ch18, two / one | 100% / 100% | 22% / 33% | 88% / 61% | 5% / 27% |
   | Ch19, two / one | 94% / 100% | 0% / 11% | 33% / 61% | 0% / 0% |
3. **The last stands become part of the road,** not optional spots, once they have scenes.

**Gemini's (scenes, places, words)**
1. **A raid for each Plate:** a real place to break into, with its own puzzle. Today you walk up and take it.
2. **Somebody else's eyes, four times:** Tessa after Chapter 14, Mila before the steps, Reid going door to door, Harlan waking up. You play the people
   who are losing to you.
3. **The world notices.** Shops shut, towns empty, old friends don't answer. Today the prices and the light change, and the roads empty behind you (Core 089).
4. **About 10,000 more words.** The bones are good. Celestine turning her back without a word is the best beat on the route.
