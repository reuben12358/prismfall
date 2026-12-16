# Chapter 2 of the reboot draft, analysed (Claude, 2026-12-15 night)

Reuben asked for an analysis of Chapter 2 once the other points were dealt with. It covers the draft's Chapter 2:
Saltmere, the Weavers' Road, Briarwick and Tessa's section. Every number below comes from the repo: `pbs/encounters.txt`,
`pbs/trainers.txt`, `mapgen/specs/*`, `design/maps.json`, `design/ROUTES.yaml` and the plugins.

**The short version.**
- Reuben agreed to the restructure (audit, section 4, point 3), so the draft's Ch2 splits in two:
  - Saltmere goes to the end of **Chapter 1**.
  - The Weavers' Road, Briarwick and Tessa become **Chapter 2**.
- Most of what the chapter needs is already built: the road, its wilds, Gym 1's crowd mechanic, Gym 2's double battle,
  the shortcut and the playable-character swap.
- What's missing:
  - three maps (the sea cave, Tessa's shrine, a roof route, or none if the chase stays at street level);
  - the tide switch;
  - Orin's and Tessa's art;
  - the new rivals' teams.
- One live balance bug on this road is now fixed: the Weavers' Road's trainers sat **below their own wild Pokémon**.

---

## 1. The road as built

The draft's "River Selvedge → Dyers' Ford → Gossamer Wood" is the river, not the maps. The built legs are below. The
River Selvedge runs beside them.

| Stop | Map | Opens | Wild levels | Route trainers (Standard aces) | What the draft puts here |
|---|---|---|---|---|---|
| Marram Down | 528 | Badge 0 | 14–17 | 3, aces 13–15 | (skipped in the draft: keep it) |
| Saltmere (promenade, harbour, old town) | 140 / 146 / 147 | Badge 0 | fishing 15–19 | none | Orin on the docks, the sea cave, #10, #11 |
| Pell Playhouse | 150–154 | Badge 0 | — | 3 in the auditorium, 19–22 | Gym 1, the Octave's Mimikyu (#2) |
| **Dorian** | 154 | — | — | 22–25, six, Meloetta ace (intended) | Gym 1, cap 25 |
| The Grey Saltings | 541 | Badge 1 | 23–26 | 3, aces **19 → now 23** | #9 (the salt pans and boiling-house are on this map) |
| Brinecut Mine 1F/B1F | 544 / 545 | Badge 1 (side) | 23–28 | none | — |
| The Dyers' Ford | 552 | Badge 1 | 23–26 | 2, aces **22 → now 24** | #13 |
| Thistledown Lea | 540 | Badge 1 | 24–28 | 5, aces **22–25 → now 24–25** | — |
| Gossamer Wood | 524 | Badge 1 | 25–28 | 5, aces 25–28 | #12, Tessa's section, the shrine |
| Briarwick | 120 | Badge 1 | — | — | Tamsin's scene |
| Loomhouse Gym floors | 130–131 | Badge 1 | — | 3, aces **22–25 → now 26–27** | — |
| **Tamsin** | 131 | — | — | 28–30, a **double battle** (already built) | Gym 2, cap 30 |
| Gossamer Deepwood | 525 | Badge 2 | 29–32 | — | after Ch2 |

### Fixed today: the Weavers' Road trainers
After Gym 1 the cap is 30 and the wilds on the road are 23–28. But the Grey Saltings' three trainers had aces of 19,
and the Dyers' Ford's two had 22. Both were under the road's own wild Pokémon, and 6–11 levels under the band
`design/LEVEL_CURVE.md` sets for route trainers (3–5 under the cap). Gym 2's floor trainers sat at 22–25 in front of
a 28–30 leader. Each family moved by the same amount in Standard, Hard and Casual. The road now climbs steadily from
the Saltmere gate to Tamsin:

| Trainers | Change | Aces now |
|---|---|---|
| Grey Saltings: Sailor Morrow, Tuber Pip, Camper Ned | +4 | 23 |
| Dyers' Ford: Painters Morwenna and Ash | +2 | 24 |
| Thistledown Lea: Picnicker Bryony, Fisherman Hale | +3 | 25 |
| Thistledown Lea: Twins Bel & Bea | +2 | 24 |
| Loomhouse: Gentleman Bram | +2 | 27 |
| Loomhouse: Bug Catcher Nell, Lass Orla | +4 | 26 |

Gossamer Wood (25–28) and Thistledown's Edie and Corin (25) already fit. The Canopy Lofts' two (132, 31–32) are
past Tamsin's ledge, after the badge, and stay. This is live in today's game too, and carries over, since the reboot keeps the maps.

---

## 2. Where Chapter 1 ends and Chapter 2 begins

| | New Chapter 1 (the end of it) | New Chapter 2 |
|---|---|---|
| Maps | Marram Down → Saltmere (140/146/147) → the sea cave (new) → Pell Playhouse | The Grey Saltings → Dyers' Ford → Thistledown Lea → Gossamer Wood (+ the shrine) → Briarwick → the Loomhouse |
| Key events | Orin on the docks; **the Tide Stone choice**; **Gym 1** | **Tamsin's nest crisis** (#12 becomes her scene); **Tessa's section during Gym 2** |
| Ends on | Badge 1 (cap 30). The North Gate opens | Badge 2 (cap 35). The Hoar Road opens |
| Sidequests | #2 (starts), #10, #11 | #9, #12, #13 |

Two things move with this:
- **The North Gate** opens on S108 today (the old pageant scene). In the reboot it opens on Badge 1.
- **Act I is now Chapters 1–4.** Cap Lock and the boss rules both say Act I ends at Chapter 5:
  - `042_CapLock.rb` `ACT_ONE_LAST_CHAPTER = 5`;
  - `Prismfall::Bosses::ACT_ONE_LAST_CHAPTER`.
  
  I'll re-key both to badges with the rest of Cap Lock when the reboot's Ch1 is built.

---

## 3. Saltmere: Orin, the sea cave and the Tide Stone choice

**Orin on the docks (146).** This fits the Harbour & Breakwater as is. What gets replaced: the old Juno sunset scene on
the breakwater, and J1 on the promenade (S109). The scene needs:
- Orin's overworld sprite and portrait, and a stranded wild Pokémon sprite (yours);
- one event (mine).

Keep it before the cave, as drafted. He should be seen being kind before the choice hands him the coordinates.

**The sea cave** is the map I asked you for in section 5 of the audit. Its level job matters: today the player reaches
Saltmere off Marram Down (wilds 14–17) and meets Dorian at 22–25 with nothing in between but the Playhouse's three
trainers and fishing. Give the cave:
- **Wilds at 18–21:** cave and shore Pokémon from Act I lines, such as Krabby, Wiglett, Finneon, Remoraid, Woobat, Shuppet. Not Shellos,
  Binacle, Tentacool or Zubat: their lines open later.
- **Two or three trainers at 19–22:** the crew and the League surveyors.

A player who does the cave then meets Dorian at about 21–23. That's still hard, as Reuben intends, and the crowd is how
they win it (below).

**The tide.** The game's two existing low-tide secrets (Lacecliff's Lost Thread and the Grey Saltings' Drowned Lane)
both open at night on the real clock. The cave is on the critical path, so it can't wait for night. It opens on a story
switch after the dock scene, and also at night like the others. A "wait for the tide" bench on the breakwater flips it
any time after that. Code is mine; the map needs two entrance states (water / sand).

**Make the choice bite inside Act I.** Both branches pay off in Acts II–III today, so in Act I they look the same. Two
hooks are already built:
- **Gym 1's crowd.** `007_Puzzles_SaltmereCrowd.rb` counts the townsfolk you've met (V313). 7 makes a good house, 14 a
  full one, and the house decides the Grand Stage's starting stage and who it cheers. Make the choice move the house:
  - **a quiet deal** → the crew and the dockworkers come to cheer you (+3);
  - **turning them in** → the dockworkers boycott the show (−3).
  
  There are 18 people and one quest's 3 seats, so a full house stays reachable either way.
- **The Grey Saltings' wreckers' cache** (541, the Drowned Lane) has been padlocked since it was built: "The lock is
  stamped SALTMERE HARBOUR OFFICE", and no key exists. **Turning the crew in** earns the Harbour Office's thanks and
  that key, which opens the cache in Chapter 2.

So each branch gives a felt difference within the hour: one helps your Gym 1 fight, the other opens a chest on the next
road. The two-acts-later consequences stay as drafted. Choice keys: `:ch1_tide_stone` = `:turned_in` / `:deal`.

**Every new Saltmere NPC with a name** must call `pfm_audience(:key)` and be added to `AUDIENCE_PEOPLE`, or the full
house becomes unreachable. If you add or rename townsfolk, list them in your next proposal and I'll wire them.

---

## 4. Gym 1 and Gym 2

- **Dorian:** unchanged (intended). His Meloetta Matinee (one bar, every difficulty) and the crowd mechanic are built
  and tested. His fight is
  the one place in Act I where exploring a town changes a battle, so the reboot's Saltmere should keep a lot of people
  to meet.
- **The Octave (#2)** starts backstage (153, the Dressing Rooms): the calm Mimikyu, the first specialist's quest and
  their stone. **No Eevee** (the ruling in the audit, section 5). This replaces the live Understudy Eevee (S110).
- **Tamsin:** her live team and her double battle stand (audit, section 5). **Her scene is #12.** She's out in Gossamer
  Wood moving the silk-moth nests when you arrive. The Loomhouse is shut until you help. Helping opens it (the
  shortcut back to Windfall Row is already built from the Gossamer side). That gives her a role before her fight, and
  gives Ch2 its Pokémon problem: the nests are fleeing the same resonance Ilana and Vex are testing at the shrine.
- **Reid** should have one fight in Ch2. The draft has none until he's swept in Ch4, and the Act II slide needs us to
  see him winning first. Put it at Briarwick's gate: four Pokémon, aces 25–27 (the audit's rule, next cap −5 to −3).
  He's cocky because he wins. If the player loses it, nothing else changes.
- **Tessa's road check** after Gym 1 (draft: optional): three Pokémon at 26–28, then a fourth from Ch3. She's a step
  ahead of Reid.

---

## 5. Tessa's section (POV #1)

**When.** It starts as the Loomhouse doors close behind you and Reid (map 130, first entry). Black screen, chapter
title card, and you're Tessa on Gossamer Wood. When it ends, you're back in the lobby. Same pattern as the old
interludes. Loadout 6 in `028_Interludes.rb` (1–5 are the old Kestrel/Rowan/Wenlow/Valen scenes).

**The loadout:**
- Her team: three or four Pokémon at **27** (cap 30 −3). Use Act I lines: she's a carer, so a defensive or support
  team (e.g. Mareep, Sewaddle, Velmoran Goldeen, Lillipup). Name them; they're yours to pick.
- Her Bag: `{ SUPERPOTION: 2, POTION: 2, REVIVE: 1 }`. The player's Bag is put away (fixed today).
- Wild encounters: **on** (the agitated Pokémon), from Gossamer Wood's own table (25–28). Catching: **off**.

**The two branches:**
- **Ambush** is a fight against **Vex alone**: three Pokémon at 27–29. Ilana walks away from it and doesn't battle
  before Chapter 4, where she's 41–43. If she fought a Ch2 Tessa, her Ch4 sweep would make no sense. The fight can be
  lost: the lure still breaks, Tessa gets away hurt, and the choice is recorded as an ambush either way. A Game Over
  inside someone else's scene would throw the player out of a story they didn't choose.
- **Stay hidden** is a sneak past two patrolling League "ecologists". It uses the trainer sight lines the game already
  has: a patrol that sees Tessa forces the ambush branch. Then she takes the ledger from a crate. No new stealth system.

Name the choices `:tessa_ch2_ambush` / `:tessa_ch2_ledger`. The realisation follows the branch (audit, section 4,
point 5).

**The shrine** is the map I asked you for: a clearing on 524 or a small interior. It needs the cages, the crate with
the ledger, two patrol paths and one hiding spot per path.

---

## 6. The chapter's sidequests (#2, #9–#13)

| # | Where it fits | Verdict |
|---|---|---|
| 2 The Octave | Pell Playhouse backstage (153) | Starts in Ch1; Eevee comes in Act IV (ruling) |
| 9 Clogged Salt-Pans | **The Grey Saltings (541)**, not Saltmere: the pans, rakers and boiling-house are built there, so it's a **Ch2** quest | Velmoran Drifloon/Grimer as uncatchable wild bosses at 25–27; TM Water Pulse; the Packet opens but sails after Badge 3 (ruling) |
| 10 Rooftop Pickpocket | Saltmere has no walkable roofs | **Street-level chase**: promenade → old town → harbour. The **Nickit** (ruling) shows on a roof edge on each map and drops down ahead of you; corner it on the breakwater. No new map. Amulet Coin + the Nickit |
| 11 The grotto boss | The sea cave's deep pool (new map) | **Kingler only**, a 2-bar wild boss (Reuben allows bars in Act I only on a single boss Pokémon, which this is) built with the existing `Prismfall::Bosses.wild_battle`, **at the cap (25), not over it**. On Standard and Hard a Pokémon over the cap may disobey, so a Kingler caught at 28 wouldn't obey until Badge 1. Catchable after; Scope Lens + Rare Candy |
| 12 Fleeing Silk-Moth Nests | Gossamer Wood (524) → Deepwood edge | **Tamsin's scene** (section 4). Velmoran Ledyba and Sewaddle are both Act I lines. Silver Powder and a Sun/Moon Stone are fine. The shortcut is already built |
| 13 Dyers' Ford Snagged Wagon | Dyers' Ford (552) | Ariados (Act I line) as a wild boss at 26–27. **TM U-turn and Shed Shell**: drop Struggle Bug, which Tamsin already gives (TM101) |

---

## 7. What it costs

| Already built (reuse as is) | Yours to build | Mine to build |
|---|---|---|
| Every map on the road (528, 140/146/147, 150–154, 541, 544/545, 552, 540, 524, 120, 130–132) and their wild tables | The sea cave (1–2 floors) | The tide switch and the wait-for-the-tide bench |
| Gym 1's crowd mechanic, Dorian's Matinee boss | Tessa's shrine | Orin's dock scene and the cave choice (events, flags, the crowd ±3, the Harbour Office key and the cache) |
| Gym 2's double battle and puzzle | Orin's and Tessa's overworld sprites and portraits; Reid's, Mila's, Roman's when they appear | Tessa's interlude (loadout 6, the Vex fight, the patrol sneak) |
| The Gossamer → Windfall shortcut | Teams for Reid, Tessa and Vex (species; I'll set levels and moves) | Reid's Briarwick fight, Tessa's road check |
| The interlude swap (now with its own Bag) | — | #9–#13 as quests, the street chase, the Kingler boss |
| Wild bosses (`Prismfall::Bosses.wild_battle`) | — | Cap Lock and the boss rules re-keyed to badges |

**Order:** your next draft (with the section 4 fixes) → the two maps → I build Ch1's Saltmere half and Ch2 → walk them
from New Game with `tools/harness/visual/run_chain.sh`.
