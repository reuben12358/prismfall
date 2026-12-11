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

**Fit review, later on 2026-12-10.** All 161 borrowed animations were compared with the move that borrows them: who
the move is aimed at (user, own side, a foe, the field), contact or not, damaging or status, type. 48 pairs differ in
one of the first three and each was read: 41 are right as they are (a self-targeted move's animation acts on "the
target", which is the user; Z-moves filed as non-contact that are plainly tackles; Tar Shot on Octazooka's ink;
Black Hole Eclipse on Dark Void). What changed:

- **Grassy Terrain** turned out to have an animation of its own in the base. `Move Animations/GRASSYTERRAIN.rb`
  registers it as `:MISTYTERRAIN` (both base projects), so nothing ever played it. Fixed as the file loads
  (`plugins/~Prismfall Base Fixes/008_EBDX_AnimationNames.rb`); Ingrain is no longer borrowed.
- **Frenzy Plant** has a full animation of its own that `VINEWHIP.rb`, loading after it, replaced with a recoloured
  Vine Whip under the same name. Same fix. Bloom Doom borrows Frenzy Plant, so it gained too.
- **Flower Trick** borrows Petal Blizzard (petals at range) now; Petal Dance has the user charge in.

The same pass checked every animation file's name against what it registers and listed every animation defined in
two files. The rest are harmless (a later file redefines an alias with the move's real animation).

All three, and their neighbours (Misty Terrain, Vine Whip, Power Whip, Wish, Rock Polish), were played from both
sides in the engine afterwards with frames kept: 18 animations, 0 flags. Grassy Terrain is a green glow over the
field, Misty Terrain still pink, Frenzy Plant runs on its own green backdrop, Flower Trick streams petals from the
user to the target. Now: 651 own, 160 borrowed, 43 generic.

**Z-moves, 2026-12-10 night.** A Z-move used to replay the animation of the move it was made from (the Z-Power
plugin swapped the ID), so the rows wired to the Z-moves' own names were never reached in a battle. Now the plugin
plays the Z-move's own animation when the scene has one, after a Z-Power surge in the colour of the move's type
(`017_Bridge_ZPowerSurge.rb`, the common animation `ZPower`). Three Z-moves moved off a weak generic: Savage
Spin-Out to Megahorn, Never-Ending Nightmare to Shadow Force, All-Out Pummeling to Close Combat by name.
`ANIM_Z=1` makes the tour play each Z-move with its surge: all 21 from both sides, 42 animations, 0 flags (no
exception, no sprite left tinted, moved or hidden after the surge). Three battles with a Z-move then ran in the
engine without an exception (`battlecheck`, `BC_ONLY=z_user,z_gym,p_z`). `docs/zmove_surge.gif` shows two of them.
Now: 651 own, 163 borrowed, 40 generic.

Run it again: `ANIM_DIR=player,foe ANIM_FOE=wired RUN=<run copy> DISPLAY_NUM=<n> bash tools/harness/visual/intro/run_intro.sh --capture tools/harness/visual/animtour/010_AnimTour.rb --plan animtour`
(about an hour; `ANIM_ONLY=wired` plays only the 204 moves without their own animation).
