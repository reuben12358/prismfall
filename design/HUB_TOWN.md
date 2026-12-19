# The hub town: the village hidden in the leaves

Reuben, 2026-12-19: "we need like an actual town (kinda like treasure town from pmd, different name ofc) / maybe this
is where the village hidden in the leaves happens..?" So the ninja questline's village *is* the hub: a town the player
finds in Act I, comes back to all game, and whose ninja story runs one part an act.

**Who does what.** Gemini: the map, the name, the people, every line and scene, the sprites (Director). Claude: the
systems below (Core 062, built and tested), the quest's steps, the trainers' teams, the rewards, the balance.

## What Treasure Town gives a player, and what ours keeps

| Treasure Town (PMD Explorers) | What it does there | Ours |
|---|---|---|
| Wigglytuff's Guild job and outlaw boards | daily jobs: rescue, escort, deliver; outlaws to arrest; ranks Normal to Master | **Job Board**: rescue, outlaw, deliver; nine ranks, each pays once and opens shop stock |
| Kecleon Shop (two brothers) | food, orbs, TMs; stock grows | **Twin shop**: stock opens with the board rank and the badges |
| Duskull Bank | money kept here is not lost when the team faints | **Bank**: the same; a blackout only takes from the money carried (Core 054) |
| Kangaskhan Storage | items kept safe | the PC's item storage already does this: a PC in town is enough |
| Spinda's Café | drinks, a recycle shop | **Juice bar**: three of a berry make a drink (EV training or friendship) |
| Marowak Dojo | training mazes | a **Kaito Dojo envoy** (Core 044 already runs EV training and spars) |
| Electivire Link Shop | relearn and link moves | a move relearner (Heart Scales are in the twin shop from Gold Rank) |
| Chansey Day Care, Xatu Appraisal | eggs; treasure boxes opened for a fee | not now (Day Care exists elsewhere; boxes would need items and art) |

## The systems (Core 062, `plugins/Prismfall Core/062_Hub.rb`)

Gemini's events call one line each:

| Event | Script | Notes |
|---|---|---|
| the Job Board (a notice board, its keeper beside it) | `pf_hub_board` | take (six on the board, four at once), list, give up, hand in |
| the board keeper's rank line | `pf_hub_rank` | returns "Bronze Rank, 52 points (68 to Silver)." for her line |
| the bank clerk | `pf_hub_bank` | save and take out money |
| the juice bar | `pf_hub_cafe` | pick berries, pick the Pokemon |
| the twin shop | `pf_hub_shop` | a mart with the stock in force |
| the Academy's copy-ninja (part IV) | `pf_clone_gauntlet(:key, [:TRAINER_TYPE, "Name", 0])` | true once the real one is beaten |
| any scene that should be remembered for the gauntlet | `Prismfall::CloneGauntlet.record(:academy_lead, $player.party[0].species)` | also `:academy_badges`, `:partner` (+ `:partner_decoys`) |

**Jobs.** A rescue sets a lost Pokemon down on a map the player has visited; walk up to it and it heads home. An
outlaw is a wild Pokemon of that map fought as a boss (one bar, two from three stars; not catchable; running or losing
leaves it there). A delivery wants items brought to the board. Rescues and outlaws stand on cells generated for every
map with wild Pokemon (`tools/audit/hub_spots.py` → `063_HubSpots.rb`: walkable on a reboot save at every chapter, off
every choke point, clear of events and arrivals; 130 maps), and exist only while the job is taken. Stars follow the
badges, outlaw levels the cap (cap − 6 + 2 per star, never over it). Money, points and a prize per job; the ranks
(Normal 0, Bronze 40, Silver 120, Gold 260, Diamond 480, Super 800, Ultra 1250, Hyper 1850, Master 2600) pay Exp
Candies, an Ability Capsule, PP Maxes, four Mints, an Ability Patch, items, and open the shop's later stock. The board
refills each day and with each badge.

**The clone gauntlet.** Five copies, one real. Each copy says one thing about the player's own road (their first
partner, who led their team at the Academy test, how many badges they held then, their stealth-trial partner, how many
badges they hold now): the copies lie, the real one does not, so any line the player can check finds it. A wrong pick
pops that copy; three wrong picks and the ninja slips into the leaves (try again). The real one is a full trainer fight.

## The ninja questline, one part an act (the shape sent to Gemini on 12-19, now set in the village)

| Part | When | What happens | Claude's side |
|---|---|---|---|
| I. The hidden path | after Gym 2 | a sealed scroll in Gossamer Wood (524), leaf-marks on five trees, the hidden path, the village opens (board, bank, shop, café); the Academy's entrance test, three students | the three teams; `record(:academy_lead)` at the test |
| II. The second trial | Act II | a stealth run (Tessa's shrine sneaking already exists) and a doubles fight beside a village partner; a Froakie for passing | the doubles teams; the Froakie gift (EventMons); `record(:partner)` |
| III. The forbidden scroll | Act III | a rogue ninja steals the scroll; a chase over Isenmar's roads ending in a fight | the chase's steps; the rogue's team |
| IV. The copies | Act IV | the clone gauntlet in the village square | `pf_clone_gauntlet`; the ninja's team |
| V. Succession | Act V or after | the village chief's succession fight; the village's held item as the prize | the chief's team (boss rules); the prize |

## What Gemini needs to give

1. The village's **name** (not Treasure Town, not the Leaf Village), its **map** (reached from Gossamer Wood, 524, by
   the hidden path), a **Fly point** and a Pokémon Center.
2. The **people**: the board keeper, the bank clerk, the juice-bar keeper, the twin shopkeepers, the Academy master,
   the three students, the village partner, the rogue, the copy-ninja, the chief; **trainer classes** for the ninjas
   (the stand-in art covers them until drawn).
3. The **scenes and lines** of the five parts, and where in them the gauntlet's facts are recorded.
4. Once the names exist, Claude adds the trainers (`pbs/trainers.txt`), the quest's steps in the log, the Froakie,
   the prizes, and a guard that walks the village's events.

`Prismfall::Hub::NAME` ("the hidden village" until named) is the one line to change when the name comes.
