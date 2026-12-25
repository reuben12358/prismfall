# Audit 1: every history through the three counts, the tipping point and the web (Claude, 2026-12-25)

Asked for by Gemini in `DISCUSSION.md` (8.1). Read-only: nothing in the game changed. The numbers come from the game's own code
(`Beliefs.lead`, `Tipping.weight`, `FestivalWeb.feelings`) run over `tools/harness/festival_histories.rb`.

**What a "history" is.** Every set of answers to the eleven decisions of Chapters 1 to 12 that one save can hold: 42,606 of them.
Each is counted once. That is not the same as "what players will do": a real player is more consistent than a random set of answers,
so real leads are bigger than these.

## Which route

| Route | Histories | Share | Settled by the tie-break | Lead of 1 or 2 points | Lead of 6 or more |
|---|---|---|---|---|---|
| The Mask (people) | 15,072 | 35.4% | 9.9% | 35.1% | 20.9% |
| The Charter (sums) | 15,058 | 35.3% | 9.3% | 34.6% | 22.1% |
| The Thaw (land) | 12,476 | 29.3% | 12.3% | 38.1% | 16.6% |

The three are close to even. The Thaw is a little rarer because two decisions (Lumen in Chapter 4, Mila's road in Chapter 10) have no "land" answer.

**The route is thinner than "who you became" sounds.** Change one answer and keep the other ten:

| The one answer changed | Histories where that alone changes the route |
|---|---|
| Ch12, the throne | 66.8% |
| Ch11, the broadcast | 38.6% |
| Ch10, Kyogre | 37.5% |
| Ch2, the moths | 37.4% |
| Ch6, Mirefen / Ch9, the siege | 37.3% each |
| Ch8, the bridge | 32.9% |
| Ch10, the stand-off | 29.7% |
| Ch4, Lumen | 20.0% |
| Ch1, the Tide Stone | 12.9% |
| any one of them | 83.2% |

The throne is worth 3 and breaks ties, so in two histories out of three it picks the route by itself. Reuben asked for the route to
come out of everything ("not a 1 choice changes 1 fight type situation"). Two ways to get closer, neither built:
- the throne weighs 2 like the rest and only breaks ties, or
- the route is read at Gate B from the lead **before** the throne, and the throne changes who is waiting there, not which route it is.

## The Hollow Jewel

- Every history can reach the tipping point (weight 8) with some set of Vex's five offers. None is locked out, none is forced.
- By offers taken: 0 or 1 never; 2 on 6.5% of histories; 3 on 59.6%; 4 or 5 always.
- Over every yes/no to the five: 36.8% of Mask histories, 40.1% of Charter, 41.7% of Thaw. It can happen to any of the three, as designed.

## The Thaw: can every history still bring all five Wardens?

The draft says a Warden comes on "the feeling they already have about you in the Festival web", and that cutting their old one's
band "counts heavily". It gives no number. Measure used here: goodwill = bond + respect - grudge.

Share of the Thaw's 12,476 histories where each is warm (goodwill above 0) **before any band is cut**:

| Warden (old one) | Player who does only the road | Does everything, wins the early fights | Does everything, loses them | Coldest |
|---|---|---|---|---|
| Anja (Kyogre) | 44.9% | 51.2% | 65.9% | -11.7 |
| Bastian (Groudon) | 98.5% | 100% | 100% | -1.3 |
| Ysolde (Giratina) | 93.9% | 100% | 100% | -2.0 |
| Magnus (Zekrom) | 38.1% | 70.3% | 100% | -3.2 |
| Sigrun (Reshiram) | 94.6% | 100% | 99.5% | -3.6 |
| **all five** | **13.7%** | **37.5%** | **65.4%** | |

What this says:
1. **On feelings alone, most Thaw players cannot get The Thaw.** The bands have to carry it. If a cut band is worth more than 11.7
   goodwill, every history can bring all five; anything less leaves histories that can only reach New Ribs. Simpler and safer:
   **a Warden whose old one's band you cut always comes.** Then the web only decides who comes without being asked.
2. **Anja is the hard one, and she is the first.** The player this route is for tends to have left Kyogre on the ice (she holds
   that against you: 3), stood with Astrid or Hollis at the border (2 or 3), or opened the sea wall (4). The Warden of the
   Legendary that starts the route is cold to more than half the people on it. That is either the route's best scene (she has to be
   won back in Chapter 13 by what you do for Kyogre) or a trap. It should be written as the first.
3. **Ysolde has no band.** Giratina can't be banded, so on the draft's rule she comes on feeling only. A road-only player has her
   cold in 6.1% of Thaw histories (most often after you covered for Reid on the bridge: one in five of those). All of them can be turned by side content
   (meeting her early, the Gravenmoor quests), but nothing on the route itself does it. She needs one thing in Chapter 14 that
   counts the way a band does.
4. **Magnus turns on Roman.** If Roman takes Orin's deal in Chapter 15, Magnus holds it against you (3). That happens during the
   route, so it is fine, but the route should say so out loud at Cogsworth.
5. **Losing to a Warden early helps.** Anja and Magnus are warmer to a player they beat. Nobody will guess that. Fine in the web
   (it only picks opponents); odd if it decides whether a Legendary lives.
