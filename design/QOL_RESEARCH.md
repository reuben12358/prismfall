# Quality of life: what other games do, and what Prismfall takes (2026-12-22)

Reuben: "research qol changes other games do which we should adapt to our game".

The rule for this list: anything that saves the player time or menu work goes in. Anything that makes the fights
easier does not ("keep it hard!"). That rules out auto-heal, Exp outside battle, grinding spots and auto-battles.

## What others do

**Pokémon Reborn 19.5**
- JoiPlay (phone) support; analog turbo and toggle; a controls screen; fast page skipping in text.
- A Favorite Items pocket; X-items moved into Medicine; Discord presence.
- In battle: Battle Inspect (Q and W), the Field App (S) and the PULSE dex notes.
- Shortcut keys in the party and storage screens; a patch folder for mods.

**Pokémon Rejuvenation**
- An IV and EV checker, quick save, Audino breeders for grinding.
- Golden items in place of HMs (`design/FIELD_HELP.md`).

**The official games**
- Scarlet and Violet: remember moves from the summary for free, no Heart Scale.
- The Let's Go games: a Pokémon box that comes with you.
- Legends: Arceus gives Exp outside battle.
- Sun and Moon: Ride Pokémon in place of HMs (`design/FIELD_HELP.md`).

**Other fan games**
- Kanto Reloaded: a speed-up switch.
- Pokémon Zero: boxes anywhere.
- Many: flying taxi NPCs and TMs that are never used up.

## What Prismfall already had

**Pause menu**
- Field Notes, the Ledger and Quests;
- the Tracker: hunt one Pokémon in the grass, with a chain;
- a puzzle reset and a pinned quest on screen.

**Elsewhere**
- the level cap shown, and difficulty modes;
- chapter saves and Exp. All;
- voice blips for dialogue;
- the base Essentials options: text speed up to Instant, Battle Effects off, running by default, sending caught
  Pokémon straight to the boxes, and skipping the nickname prompt.

## Built (Claude, 2026-12-22, in the full checks: `tools/harness/run_items.rb` 32 checks, `run_move_hints.rb` 15)

| What | Where | Taken from |
|---|---|---|
| **TMs are never used up.** A used TM stays in the Bag. | Core 067 | Gen 5 on; every modern fan game |
| **No HM slaves.** A guild's working Pokémon does the field job once you hold its machine and the badge. No party slot and no move slot needed. | Core 068 (`design/FIELD_HELP.md`) | Sun and Moon's Ride Pokémon, Rejuvenation's golden items |
| **Field help: Ask or At once.** At once cuts, smashes, pushes, surfs and climbs the moment you press at the obstacle. | Core 068, Options | Insurgence, Sun and Moon |
| **Flash by itself** on a dark map once it's covered. | Core 068 | modern fan games |
| **Remember moves from the party,** free. Only what the Pokémon could know by its level, plus its first moves. | Core 069, party menu | Scarlet and Violet |
| **Nickname from the party,** for your own Pokémon. | Core 069, party menu | Sword and Shield (from the boxes) |
| **Strengths:** a Pokémon's IVs (with the judge's words) and EVs, with the total. | Core 069, party menu | Rejuvenation's checker, Gen 7 judge |
| **Speed-up:** press W for x2, x3 or x4 (chosen in Options) and press it again for normal speed. | Core 070, Options | Kanto Reloaded, every desktop fan game |
| **Move hints** on the Fight menu: x4 / x2 / /2 / /4 / x0 against each foe, and a green +, red - or brown X when the field boosts, weakens or stops the move, with the type icon showing the field's type change. Casual always; Standard once your Field Notes have the field from an earlier battle (no field: effectiveness only); Hard never; Options "Move hints" Off. | Field Effects 016, EBDX Bridge 019 (`run_move_hints.rb`) | Rejuvenation's field buffs and debuffs, its ShowMoveEffectiveness mod |
| **Walk into water to surf** when Field help is set to At once. | Core 068 | many fan games |
| **Quick save:** Q on the map saves at once wherever the pause menu would allow it; Options can turn it off. | Core 069 | Rejuvenation |

**How speed-up works in v21.** Essentials v21 times things in seconds rather than frames, so the usual trick of
raising the frame rate does nothing. Speed-up instead gives the game a clock of its own that runs faster while it is
on. The clock never goes backwards and matches the real one when speed-up is off. EBDX's frame-counted battle
animations speed up with the frame rate, which rises by the same factor.

Some things keep real time:
- play time;
- the seconds a timed choice gives you to answer;
- choreographed scenes that Core 045 already locks to 1x;
- music.

## Proposed next

**Mine (engine)**
1. **Party and storage shortcuts** (Reborn). In the party screen, keys to jump straight to Item, Switch and Summary.
   In storage, a key to move a Pokémon without the menu.
2. **Battle Inspect and Field App** (Reborn). In battle, a key shows each battler's stat stages, the field's effect
   and the weather and terrain turns left. This is information the battle already shows piece by piece, not help.
   Gemini would lay out the screen.
3. **Push a boulder by walking into it,** with Field help set to At once (walking into water is built).
4. **Fewer wild battles while a guild's Pokémon carries you** (Sun and Moon halves the rate).
5. **Hyper Training with Bottle Caps** (Sun and Moon; Scarlet and Violet allow it from Lv 50): one IV, or all six with a
   Gold Bottle Cap, counts as 31. Essentials already keeps the flag (`Pokemon#ivMaxed`). It needs the two item icons
   from Gemini, and Gemini has already put Bottle Caps on 971 and 973.

**For Reuben to decide (they change how a hard fight feels)**
6. **A box that comes with you** (the Let's Go games, Pokémon Zero), say as a key item part-way through the story.
   Swapping a team before every boss changes the boss fights, which is why it is your call.

**Gemini's (art and words)**
- the art and layout for the Battle Inspect screen, if wanted;
- a small on-screen mark while speed-up is on (today there is none: the speed shows itself);
- the move hints' look, if wanted: today the field marks are drawn as blocks and the effectiveness in the battle font;
- the guild stations from `design/FIELD_HELP.md`.

**Left out, and why**
- auto-heal anywhere, Exp outside battle, Audino breeders, auto-battles: they make fights easier;
- JoiPlay and Discord presence: platform work outside the game, for later.
