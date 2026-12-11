# The Beauty Contest: a number-game sidequest for gift Pokémon. Notes for Gemini

Reuben, 2026-12-11: "ive been trying to find inspirations/minigames for sidequests that we can use for giving out
gift pokemon/items, i really want us to use the 'beauty pagent' game from alice in borderland in our game somehow".

It is the King of Diamonds' game (manga: "Beauty Contest"; Netflix: "Balance Scale"), which is Keynes's beauty
contest: a market where you win by guessing what everyone else will guess. The engine and a first quest are built
and tested. **The room, the people in it, their voices and the screen are yours.**

## What is built (Claude)

| | |
|---|---|
| The game | `plugins/Prismfall Trials/016_Trials_BeautyContest.rb`. Everyone picks 0-100; 0.8 of the average is the target; closest wins (a tie: all of them); everyone else loses a point; out at -10. One new rule per player knocked out, in the show's order: 1st out **duplicates are invalid** (they all lose a point, even the closest); 2nd out **an exact hit doubles the loss**; with two left **100 beats 0**. With two left it is rock-paper-scissors: 0 beats 1, 1 beats 100, 100 beats 0. Last one standing wins. Losing costs nothing but the game (no WARNING: it is not a trap) |
| The rivals | three styles of mind: **Dalia** thinks two steps ahead of last round's target and steps around crowded numbers once duplicates are out, and in the final two reads your habits; **Vex** one step; **Moll** picks a nice number near 50 every round and keeps the average high. That is the lesson the game teaches: watch the room, not the maths. Other styles exist for other tables: `:gambler` (anything, loves 100 at the end), `:mimic` (0.8 of what you chose last) |
| Balance (2000 seeded games each) | following the last target wins ~66%; one step under ~62%; thinking like Dalia (two steps) ~12%; the textbook answer 0 never wins; a nice number near 50 never wins. Casual gives the player three points of cushion (out at -13): ~92% / 88% / 45% |
| The quest | `plugins/Prismfall Trials/126_Quests_BeautyContest.rb`, `:ZE_BEAUTY_CONTEST` (Zenith, the Prize Exchange, Chapter 5, `badges >= 3`), **`:stub` until you place it**. Scene `:talk` does everything: the first win completes it and gives **Feebas Lv 24 (Adaptability, Calm, Tackle / Mirror Coat / Dragon Breath / Confuse Ray) holding the Prism Scale** (`:ZE_BEAUTY_FEEBAS`: the Pokémon nobody rates until beauty turns it into Milotic). After that the same table pays $5000 a win (`count :wins`) |
| How to call it | a quest scene: `{ :beauty_contest => :ID, :won => [...], :lost => [...] }`; a map event: `pbBeautyContest(:ID)` returns true on a win. New tables: `Prismfall::BeautyContest.register(:ID, { :name, :host, :rivals => [{ :id, :name, :style, :k, :noise }] })` (1-4 rivals) |
| Tests | `tools/harness/run_beauty_contest.rb` (23 checks: every rule, a scripted whole game, the rivals, the quest through the real scene script). `run_trials.rb` checks the command and the quest |

## For you

1. **Where and who.** I put it in the back room of the Prize Exchange floor (Lumen City, map 194) because Keynes
   invented this game to describe a market, and Zenith's Trial is literally a prize exchange. Move it if the story
   wants it elsewhere. To wire it: place the host's event with `pf_trial_talk(:BC_ASSESSOR)` (or your key), add a
   TALK row `[:ZE_BEAUTY_CONTEST, "badges >= 3", :talk]` in a `15x_Talk_*.rb`, and drop `:stub` from the quest and
   from `:ZE_BEAUTY_FEEBAS` (both, or the trials test will tell you).
2. **Names and voices.** "The Assessor", Dalia, Vex and Moll are placeholders. Rename freely (`register(:ZE_EXCHANGE`
   in 016 for the rivals, `SPEAKERS[:BC_ASSESSOR]` for the host, or give the host a portrait id). The host's
   round-by-round lines (the numbers, the average, the target, who is closest, the scores, who is out, each new
   rule) are in `BeautyContest.play` and are functional, not voiced; rewrite them if you like, but keep every
   number in them: the player needs all of it to play. The quest's own lines in 126 are placeholders too.
3. **The screen.** Today everything is said by the host in message boxes (2-4 lines a round, 12-24 rounds a game).
   A scoreboard would make it far better: four seats with names and scores, the picks revealed together, the
   target drawn on a 0-100 line, and the -10 mark. If you design it, I will wire it (`BeautyContest.play` is the
   one place it would hook in). In the show the penalty is acid; here, at most, a lamp over each seat going dark.
4. **Sound.** A tick for the timer (there is none yet; the show gives one minute a round), a chime for the target, a
   low tone when someone is out.
5. **More tables.** The same engine can run other games for other gifts and towns: a harder table postgame (four
   `:deep` rivals), a kids' table (two `:naive`), a Ruin version with a real stake. Your call.

## Not done on purpose

- No timer: picking a number with the arrow keys under a clock would punish the controls, not the thinking.
- No WARNING box: losing is not a game over or a trap.
- Gemini's maps untouched: nothing is placed.
