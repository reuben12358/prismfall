# Field help: how Velmora gets its HM work done (2026-12-22)

Reuben asked for an HM system that is "a hybrid of the golden equipment, the 'support Pokémon' concept from gen 6-7
Pokémon games and tool/utility items from our games". He also asked to "think about how characters in our universes
would utilize Pokémon to make their lives easier, think about ways people would make these services accessible, think
about different optimizations".

## What others do

- **Rejuvenation's golden items.** One tool for each HM: a Golden Axe for Cut, a Golden Hammer for Rock Smash, a Golden
  Gauntlet for Strength, a Golden Surfboard for Surf, and so on. Using one still takes the HM and its badge, and they
  are bought with AP at the Chrysolia Hotel's casino. No party slot and no move slot, but the tool is a reward bolted on, not part of the
  world.
- **Insurgence.** Key items replace the HMs, and for some field moves a list of ordinary moves works too: Fighting
  moves break rocks, and Psychic moves can push boulders.
- **Alola's Poké Ride (Sun and Moon).** There are no HMs. A Ride Pager calls a trained Ride Pokémon, which never joins
  your party: Tauros charges through boulders, Machamp shoves blocks, Lapras and Sharpedo carry you over water,
  Charizard flies. Riding a Pokémon lowers the encounter rate. Four of them can sit on the D-pad. In the world,
  Ride Pokémon are trained and loaned out as a public service.

## What Velmora already has

The game already hands every field skill over through a trade or guild, and the maps' own lines say who.
- the Briarwick cutters give Cut (HM01) after Badge 2;
- the Brinecut miners give Rock Smash (TM98) after 2;
- Lumen's lamplighters give Flash (TM70) at 4;
- the Duneholt excavators give Strength (HM04) at 5;
- the Mirefen ferrymen give Surf (HM03) at 6;
- the Ironreach Conclave's couriers give Fly (HM02) at 8;
- the Rimeholt ice-climbers give Rock Climb (TM100) at 10;
- Skyreach's sky-river guides give Waterfall (HM05) at 11;
- the Cogsworth bathysphere works give Dive (HM06) at 15.

Each badge count is the Accord's licence to do that work on the roads (`Core 001 FIELD_MOVE_BADGES`).

So the system is the world's own. The machine a guild hands you is its licence, and its working Pokémon comes when a
licensed trainer calls. Before that, people hire the guild: a ferry ride, a courier's flight.

## The three tiers

1. **Hire (before the licence).** A guild sells the job at its own station: the ferryman's pier, the courier roost, the
   miners' office. It is a fixed trip for a price, for anyone, trainer or not. This is how Velmora's people get about,
   and it gives early chapters ferries and flights without handing out the skill.
2. **Licence (the guild's machine and the badge).** The guild's working Pokémon answers your call anywhere:
   - the Cutters' Scyther cuts the tree;
   - the Miners' Excadrill breaks the rock;
   - the Ferrymen's Lapras carries you;
   - the Couriers' Corviknight flies you from the Town Map.

   It never joins the party and needs no move slot, as with the golden tools and Alola's Ride Pokémon.
3. **Your own Pokémon.** A party Pokémon that knows the move does the job itself, before the guild is called, as
   in every game. The HM still teaches the move to anyone who wants it in battle.

## Making it quick

- **No HM slaves.** No party slot or move slot is needed for anything on a road.
- **One press, or none.** A new option, *Field help*, has two settings. *Ask* keeps the game's usual "This tree looks
  like it can be cut down! Would you like to cut it?". *At once* does the job as soon as you press the button at the
  obstacle.
- **Fly from the Town Map** as soon as the couriers' licence and the eighth badge are yours.
- **Flash lights a dark map by itself** on arrival, when the licence or a party Pokémon covers it.
- **The party menu** gains Remember moves, Nickname and Strengths (`design/QOL_RESEARCH.md`).

- **Walking into water starts surfing** with Field help set to At once.
- **Half as many wild Pokémon** attack while a guild's Pokémon carries you over water, as in Alola.

Next, if wanted:
- Rock Smash finds that scale with your party (Insurgence's tables);
- a Guild Pager key item that lists your licences and can be registered to the Ready menu.

## What is built (Claude)

- **`plugins/Prismfall Core/068_FieldHelp.rb`**
  - `Prismfall::FieldHelp::PARTNERS` sets, for each skill, the licence items, the guild, the working Pokémon and what
    it is called.
  - The hook is `$player.get_pokemon_with_move`. Every field routine asks it who can do the job: cut trees, rocks,
    boulders, water, waterfalls, dive spots, cliffs, headbutt trees, and Fly. With the licence and the badge, it now
    answers with the guild's Pokémon when nobody in the party knows the move.
  - Also in this file: the *Field help* option, Flash on arrival, and the two hire services:
    - `pf_field_hire_ride(move, price, map, x, y[, dir])`: a paid trip to a set place.
    - `pf_field_hire_flight(price)`: a paid flight to any Town Map fly point already visited.
- **`mapgen/layouts/story_zzz_reboot_licences.py`.** A story-reboot save could never get the Rock Climb licence:
  Halvor's TM100 waited on a step of the old story. He now gives it on reboot saves once Anja's badge is won, with
  his own lines.
- **`tools/harness/run_items.rb`** (in the full checks). It checks:
  - every skill has a real move, a licence that teaches it, a badge and a Pokémon;
  - the game hands every licence out on its maps;
  - no licence means no help, and neither does a licence without the badge;
  - the partner is never in the party;
  - a party Pokémon goes first;
  - Fly opens at the eighth badge;
  - the option works.

## For Gemini

1. **The guilds' Pokémon and their names** are placeholders: the Cutters' Scyther, the Miners' Excadrill, the
   Lamplighters' Lampent, the Excavators' Conkeldurr, the Ferrymen's Lapras, the Couriers' Corviknight, the
   Ice-Climbers' Mudsdale, the River Guides' Gyarados and the Bathysphere's Dhelmise. Cast and name them as Velmora
   would (`PARTNERS[:move][:species]` and `[:calls]`).
2. **The stations.** Where the ferries run and what they cost, where the courier roosts stand, which guild office sells
   which job. Your events call `pf_field_hire_ride` and `pf_field_hire_flight`. The early chapters are where they
   matter most: a ferry before Surf, a flight before Fly.
3. **The lines.** When a guild hands its machine over, a line saying its Pokémon will come when called. Plus the
   stations' own talk.
4. **Art, if wanted.** An overworld sprite for each guild's Pokémon arriving, and a Guild Pager icon if we add the
   pager.
