# The Eighteen: three teams of six Arceus (Claude, 2026-12-19)

Reuben, 2026-12-19: "i want to introduce some sort of arceus boss fight where u fight 3 teams of 6 arceus forms each,
all chosen to be balanced and cover each others weaknesses and with 1 break bar each / not sure where this would
slot in but make sure it slots in appropriately".

## Where it is

Chapter 20, on the Altar Stage (map 491), in place of the single Arceus that came after Orin on both roads: the
Canon road (Arceus offers the Bound Jewel back) and the Ruin road (the Plates force it down). The story already had
Arceus arrive there with all the Plates; now each Plate stands up as its own Arceus. Nothing else in the chapter
moved: the event calls `Prismfall::Eighteen.battle` where it called `Prismfall::Bosses.wild_battle(:ARCEUS_FINALE)`,
and both return true on a win (`mapgen/layouts/story_zzz_eighteen.py`).

## The fight

`plugins/Prismfall Bosses/122_Boss_ArceusEighteen.rb`, trainer type `ARCEUS_CHORUS`.

- Three trainer battles in a row: Arceus of the Tide, of the Eclipse, of the Dawn. Six Arceus each, every one of the
  eighteen types once (Multitype and its Plate; the last of the Dawn holds a Silk Scarf and is Arceus's own Normal).
- Every one is a boss with one break bar (`:ARCEUS_ASPECT`, bars 2 = one break). The break cures its status and
  clears its stat drops, as the other bosses' breaks do.
- The party is healed before each team. No money. The field is their own, **the Altar Floor** (Field Effects 150, 2026-12-27; Gemini's
  ruling, REVIEW 71.5), on a stage for each team: when an Arceus falls its Plate lies on the floor, and the first of yours to land a move
  of that type takes it up (x1.5), with something from the floor as well: the Tide washes it clean and leaves an Aqua Ring, the
  Eclipse halves the next blow it takes, the Dawn's gift depends on who you've been (below). Arceus is never retyped and never takes one up. (Until
  then there was no field: the Altar Stage is the Prism Arena, which retypes every Multitype Pokemon to the last Plate knocked out.)
- Losing a team is a game over, "Found Wanting" (Core 058), with no warning. "Stand again" (not on Hard) goes on from
  the team reached. On Hard there is no standing again, and a reloaded save starts at the first team.
- Levels: 100 on Standard (IVs 31 and EVs on Hard, level 96 and IVs 10 on Casual). The player is held at 95.

## The teams

Every way to split the eighteen types into three teams of six was scored (2,858,856 of them,
`/tmp/claude_em/arc/teams.py` at the time): a team is covered when every type that hits one of its members hard is
resisted by another member. The three teams below are the best split: no team has a weakness that nobody on it
resists.

| Team | Types (lead first) |
|---|---|
| the Tide | Electric, Water, Ice, Ground, Bug, Fairy |
| the Eclipse | Steel, Poison, Flying, Ghost, Dark, Dragon |
| the Dawn | Rock, Fire, Grass, Fighting, Psychic, Normal (last) |

Movesets are in `pbs/trainers.txt` (`[ARCEUS_CHORUS,the Tide]` and so on): Judgment plus coverage, a few set-up and
support moves (Calm Mind, Swords Dance, Stealth Rock, Thunder Wave, Will-O-Wisp, Recover).

## How hard it is

**Until 2026-12-27 all eighteen were Normal types in battle.** A form that hangs on a held item is only worked out when something asks for
it outside a battle, and nobody asks for a trainer's (Base Fixes 012 settles it now; the real engine showed the same). Their Judgments
were of eighteen types and their weakness was Fighting, six times over. Every number written before that day, the 33, 7 and 3% the
Altar Floor was ruled against included, was measured on that fight.

A prepared team, 180 fights a team on Standard and 90 on Hard (`E18_*`; `E18N_*` is the same with no field):

| | Standard, no field | Standard, the Altar Floor | Hard |
|---|---|---|---|
| the Tide | 8% | 7% | 2% |
| the Eclipse | 8% | 12% | 0% |
| the Dawn | 2% | 1% | 0% |

**On Ruin the floor is cold** (Gemini, PF-77; 2026-12-28): a fallen Plate can't be taken up, so there is no x1.5 and no gift. A prepared team on Standard, 180 fights a team, the same seeds:

| | Ruin, the floor still giving | Ruin, the floor cold |
|---|---|---|
| the Tide | 4% | 6% |
| the Eclipse | 12% | 8% |
| the Dawn | 1% | 1% |

180 fights are worth about 4 points either way, so what the cold floor takes is most likely the Eclipse's shade and not much else. To measure it: `PRISM_RUIN=1 PRISM_PREPARED=1
PRISM_FIGHTS=E18_TIDE,E18_ECLIPSE,E18_DAWN PRISM_SEEDS=60 PRISM_MODES=STANDARD` (until that day `PRISM_RUIN=1` turned on the route and not the answer at the throne, and the floor stayed warm).

**The Dawn's gift is by who you've been** (Gemini, PF-78 section 3.4; 2026-12-31). Kept it wild, or never asked: a quarter of its HP to the one that took the Plate up, as it
always was. Went to the nearest hand: that quarter to whichever of yours is hurt worst, on the bench or not. Kept the count: you see the foe's hardest hit coming, and the next two
blows on your side do ×0.7. Nobody in the fight says why; the Field Notes say what yours is. A prepared team on Standard, the same 180 seeds each:

| | as the AI plays (0.2 gifts a fight) | a team that always has the move for the Plate (2.5 gifts) | a gift keeps you |
|---|---|---|---|
| kept it wild (today's) | 1 won, 3.7 Arceus left on a loss | 6 won, 3.2 left | 22% of an HP bar |
| the nearest hand | 1 won, 3.7 | 6 won, 3.3 | 22% |
| kept the count, two blows at ×0.7 | 1 won, 3.7 | 5 won, 3.1 | 22% |
| (as it was written: one blow at ×0.65) | 2 won, 3.7 | | 9% |

One blow was less than half a gift, and two at ×0.65 were a shade more than one (8 won, 2.9 left). To measure it: the same as above with `PRISM_FIGHTS=E18_DAWN PRISM_LEAD=land|people|sums`, and
`PRISM_PLATES=1` for the team that always has the move.

Two or three of the six fall in a lost fight. HP is x0.5 a bar and their offence x0.8 on Standard, as they were set on 2026-12-19 to
come out at about 7%, which is where they are again.

For comparison, the single Arceus it replaces was won 13–47% of the time by a prepared team. This is meant to be the
hardest fight in the game (Reuben: "they are meant to be hard"). Casual is the gentle way through: HP ×0.4 and
offence ×0.6.

## For Gemini

- The names "Arceus of the Tide / the Eclipse / the Dawn" and the lose text "..." are placeholders.
- `graphics/Trainers/ARCEUS_CHORUS.png` is a transparent placeholder.
- Staging hook between teams: `EventHandlers.add(:prismfall_eighteen_team, :your_key, proc { |i| ... })`, i = 0, 1, 2
  (before each team; lines, the Plates turning, a tableau).
- The epitaph of "Found Wanting" is a placeholder too (Core 058).
