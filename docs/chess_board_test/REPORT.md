# Chess Board - headless test

34/34 checks passed (tools/harness/run_chess_board.rb).


## 1. The pieces
- PASS the player's six: lead Pawn, Skarmory Rook, Rampardos Bishop, Ninjask Knight, Alakazam (least HP) King, last Queen
- PASS the foe's four: lead Pawn, Rampardos (least HP of the two left) King, Chansey Rook, last Queen
- PASS the player is told their pieces when the board is set
- PASS and each Pokemon says its piece as it takes its square
- PASS a King's Rock makes its holder the King (Rampardos), and Alakazam plays as a Bishop
- PASS a Supreme Overlord is the King over lower HP (Kingambit King, Alakazam a Bishop)
- PASS a wild Pokemon alone is its side's Queen

## 2. What each piece gets
- PASS the Pawn, hit from full HP by a blow that would take it, holds on 1 HP
- PASS and says so, once (the second blow takes it)
- PASS the Rook comes in with +1 Defense and +1 Sp. Def
- PASS the King's attacks have +1 priority and its status moves do not
- PASS so the King's Tackle comes before a far faster foe's move, in the same turn
- PASS the Queen comes in with +1 Defense and +1 Sp. Def (the foe's last, and the player's lone Mew)
- PASS the Knight deals x3 into a Queen
- PASS the Bishop comes in with +1 Attack and +1 Sp. Atk, and gets no multiplier of its own
- PASS the Queen's own attacks are x1.5, and a Queen's into a Queen is x1.5 as well

## 3. Chess moves and gambits, against the same hits with no field
- PASS chess moves x1.5 (Strength, Psychic, Ancient Power)
- PASS gambits x1.5 (Smart Strike, Shadow Sneak), and Tackle is untouched
- PASS the board speaks for the Pokemon
- PASS a chess move is also Rock type: Psychic is super effective on a Flying type (x1.5 x 2 = x3)
- PASS x2 again into Oblivious (x3 in all)
- PASS halved into Synchronize (x0.75 in all)

## 4. Thinking ahead, King's Shield, castling, the seed
- PASS Calm Mind raises Sp. Atk and Sp. Def two stages
- PASS Nasty Plot raises Sp. Atk three stages (2 + 3 = 5)
- PASS Trick Room lasts 3 turns longer (7 left after its own round)
- PASS King's Shield stops a status move on the board (Growl does nothing)
- PASS (with no field the Growl goes through, as in the base game)
- PASS a contact move into King's Shield loses a stage of Attack and of Sp. Atk
- PASS alone on a side in a double battle, both leads are Pawns
- PASS castling: Ally Switch gives the user +1 Defense and +1 Sp. Def and its partner +1 Attack and +1 Sp. Atk
- PASS once a side: the second Ally Switch adds nothing
- PASS Synthetic Seed: +1 Sp. Atk, used up, and a Magic Coat goes up

## 5. The board upended; the palace
- PASS one Stomping Tantrum rattles the board, the second upends it -> Grand Stage
- PASS the Court of Wardens and the Throne Room are the Chess Board; the Gallery and the Entrance Hall stay the Grand Stage
