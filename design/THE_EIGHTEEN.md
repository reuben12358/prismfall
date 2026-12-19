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
- The party is healed before each team. No money, and no field: the Altar Stage is the Prism Arena, which retypes
  every Multitype Pokemon to the Plate of the last one knocked out, so by the second knock-out all six would be one
  type and the cover would be gone.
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

## How hard it is (Standard)

The win-rate simulator, 30 fights a team (`E18_TIDE`, `E18_ECLIPSE`, `E18_DAWN` in `winrates_reboot.rb`):

| | Prepared team | Typical team |
|---|---|---|
| Full strength, full HP per bar | 0 of 90, about 1 of 6 Arceus falling | not run |
| As built (HP ×0.5 per bar, offence ×0.8) | 5 of 90 (Tide 3, Eclipse 1, Dawn 1), 3.3–3.6 of 6 falling | 0 of 45, about 1 of 6 |

In the engine (the fought walk of Chapters 19–20, its own Lv 95 team, no preparation): 12 fights, 12 losses, one or
two Arceus down each time. With "Stand again" it fought each team four times and was then passed on, and reached the
Open Sky ending.

For comparison, the single Arceus it replaces was won 13–47% of the time by a prepared team. This is meant to be the
hardest fight in the game (Reuben: "they are meant to be hard"). Casual is the gentle way through: HP ×0.4 and
offence ×0.6.

## For Gemini

- The names "Arceus of the Tide / the Eclipse / the Dawn" and the lose text "..." are placeholders.
- `graphics/Trainers/ARCEUS_CHORUS.png` is a transparent placeholder.
- Staging hook between teams: `EventHandlers.add(:prismfall_eighteen_team, :your_key, proc { |i| ... })`, i = 0, 1, 2
  (before each team; lines, the Plates turning, a tableau).
- The epitaph of "Found Wanting" is a placeholder too (Core 058).
