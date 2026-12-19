# Gyms 13–18 played blind (Claude, 2026-12-19)

Reuben, 2026-12-19: "walk thru the gym puzzles, preferbly with 0 knowledge of how to do them".

## How

`tools/harness/visual/rb_ch1/070_GymBlind.rb` (`RB_BLIND_GYMS=1`), in the real engine, from each gym's chapter
save, through the gym's own door. The player is given no route and no proof. It knows only what any newcomer
knows: there are doors, things to talk to and things to push. In each room it:

1. takes any way into a room of this gym it has not seen yet, whenever it can walk to one;
2. otherwise does something it has not done yet in the room's visible state (puzzle switches and counters, what has
   been used, where everything stands): talks to or uses each thing from each side it can stand on (that is how
   pews, boulders and mirrors move), walks onto each plate, and answers each menu with each of its choices in turn;
3. otherwise goes back through a door it has used, to work the room from the other side.

After a set number of tries (250–400, by run) it takes the Puzzle Skip, the way a stuck player who entered
`puzzleskip` at a new game could, and goes on. This is trial and error, not reasoning: it does not read the
signs. A room it opens is one a player can open by poking at everything; a room it cannot is one where poking is not
enough and the player has to understand the rule. The explorer was improved twice during the day (a door made
reachable by solving was not retried; menus with more than three choices), so the counts below come from several
runs and vary a lot from run to run.

## Results

| Gym | Room | Trial and error | Notes |
|---|---|---|---|
| 13 Bastian | 370 Lamp Room (teach) | yes, about 120–150 tries (one run of 500 failed) | no Puzzle Skip offered in this room |
| | 371 Prism Gallery | yes, about 200 more | |
| | 372 Quarry | no (300+ tries, every run) | the explorer never reached the Foreman, who offers the skip; not shown to be a fault |
| 14 Ysolde | 390 Narthex (teach) | yes, about 140–250 tries | the Sexton's menu shows "Skip Gate (PUZZLE_SKIP)" without the password |
| | 391/392 Twin Naves | **bypassed in one try** | Bell 1 at (10, 9) is on the altar side of the Living Nave and sets you down north of both crypts, beside the exit. `cathedral.py` already reports this; the engine walk confirms it |
| | 393 Requiem Crypt | no (400+ tries) | the skip is in the Acolyte's menu; the explorer reset the room with it instead |
| 15 Magnus | 411 Gear-Bridge Assembly | no in 300 tries | **the Puzzle Skip works** (all six bridges open) |
| | 412 Crane & Press Bay | no | **the Puzzle Skip does not finish the room**: it jams P2 and P4 and sets the clock to beat 2, which closes P1. Segment 1 still needs the clock punched to an odd beat |
| 16 Nyx | 431 Gallery of Shadows | yes, 25–95 tries | |
| | 432 the Vault | yes, about 90 more: **the whole gym in 187 tries** | |
| 17 Celestine | 451 the Red Path | no result in 80 minutes | each step onto a painted false stone (195 of them in the run) loops the player back to the door with a line of narration, so trial and error is very slow here; stopped by hand. The lectern quiz menus were found |
| 18 Sigrun | 471 Wyrm's Spine | yes, within 14 tries | |
| | 472 Statue Court | **bypassed in one try** | the exit warp (14, 6) is reachable with the "Statue Court North Gate" (14, 7) still sealed and no statue turned (the player stood on (14, 6) and went through). The gate's sealed page is a tile graphic with an action trigger; either that tile is passable or the row beside it is open |
| | 473 Hoard Scales | no (250 tries, then caught) | the magma tide put the player on the central pier (19, 15) with no way off. The tide turns every 10 steps walked (15 on Casual), so pacing on the pier frees you, but the explorer could not pace and nothing in the room says so |

## For Gemini (the rooms are yours)

1. **Gym 18, Statue Court (472):** the exit can be reached with the gate sealed. Make the sealed gate (and the
   tiles beside the exit) block until S390. Right now the puzzle can be walked past.
2. **Gym 14, Twin Naves (391/392):** Bell 1 at (10, 9) makes the room optional (reported before by the proof).
   Move it behind the pews, or set the bell's landing spot south of the crypts.
3. **Gym 15, Crane & Press Bay (412):** the skip should open all four presses, or say that the clock still has to be
   punched.
4. **Gym 14, the Narthex (390):** "Skip Gate (PUZZLE_SKIP)" is shown to every player and names a password in the
   world. Show it only with S301, and call it something in the world's voice.
5. **Gym 18, Hoard Scales (473):** one line when the tide strands you ("The magma ebbs as you pace...") would tell
   the player that walking turns the tide.
6. **Text:** Gym 14's plaque (390, two signs) reads "Certified Challengers: Kestrel Vane", Gym 17's (450) "Kestrel,
   Juno", and the Iron Pit's bracket board (263) names Kestrel. The reboot's player is not Kestrel.
7. Gym 13's Lamp Room has no Puzzle Skip. It is a teaching room and easy, so this is fine unless the password's
   promise is meant to cover every room.

## Running it

    RB_BLIND_GYMS=1 RB_BLIND_STOP=1 RB_ACTS45=1 RB_NOSAVE=1 RB_BLIND_ACTIONS=250 RB_SKIP_ACTIONS=250 \
      ACT1_FROM=rb24 ACT1_UNTIL=rb24 ACT1_FAST=300 bash tools/harness/visual/intro/run_intro.sh --capture \
      $PWD/tools/harness/visual/rb_ch1/010_RebootCh1Walk.rb --plan rbch1walk
    # gym 13 rb24, 14 rb25, 15 rb26, 16 rb27, 17 rb28, 18 rb29; RB_BLIND_ACTIONS=0 tests the skip alone
