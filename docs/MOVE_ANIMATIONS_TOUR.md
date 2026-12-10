# Move animations: the engine tour

Every move's animation played in the real engine (mkxp-z + Elite Battle DX + the Prismfall plugins), 2026-12-10,
by `tools/harness/visual/animtour/010_AnimTour.rb` (plan `animtour` of `tools/harness/visual/intro/run_intro.sh`).
One wild battle (Aegislash against Snorlax); at the first command the plan plays each move through
`Battle::Scene#pbAnimation`, from the player's side, and from the foe's side too for every move that has no
animation of its own. Two-turn moves play both halves.

| | |
|---|---|
| Moves | 872 |
| Animations played | 1076 (872 as the player, 204 as the foe) |
| Moves with their own animation | 668 |
| Moves borrowing one (`016_Bridge_MoveAnimWiring.rb`) | 161 |
| Moves on their type's generic | 43 |
| Moves that fell back to Tackle | 0 |
| Animations that raised an error | 0 |
| Animations Elite Battle DX had to abandon for a fallback | 0 |
| Animations that played something other than the wiring says | 0 |
| Animations that left a sprite out of place | 0 |

The count of moves is higher than in `MOVE_ANIMATIONS.md` (854): the engine also holds the shadow moves and a few
internal ones, and the tour plays those as well.

It took three passes. The first two were cut short by the tour itself, not by an animation: Baton Pass hides the
user (it is leaving the field) and Transform gives it the target's sprite, and the tour did not put either back, so
every later animation was reported against a missing or wrong sprite. The tour now restores both and takes a new
baseline after any leftover, and the passes were resumed from those two moves (`ANIM_FROM=`). The figures above are
the three passes joined at those points.

What the tour does not judge is whether an animation *suits* its move. Sample frames of twelve borrowed animations
were looked at by eye: King's Shield and Obstruct show Protect's barrier; Teleport shows Baton Pass's ball carrying
the user off; Make It Rain throws Pay Day's coins; Thunder is Thunderbolt under a dark sky; Behemoth Blade is Sacred
Sword's slash; Tar Shot fires a stream of black globs; Life Dew is a blue healing glow on the user; Octolock wraps
the target; Pain Split and Spirit Break read as intended; Grassy Terrain grows Ingrain's roots at the user's feet
under a green wash, the weakest fit of the twelve. The other 149 are listed in `MOVE_ANIMATIONS.md` to read through.

Run it again: `ANIM_DIR=player,foe ANIM_FOE=wired RUN=<run copy> DISPLAY_NUM=<n> bash tools/harness/visual/intro/run_intro.sh --capture tools/harness/visual/animtour/010_AnimTour.rb --plan animtour`
(about an hour; `ANIM_ONLY=wired` plays only the 204 moves without their own animation).
