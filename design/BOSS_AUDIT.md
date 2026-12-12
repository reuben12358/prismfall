# Boss audit (2026-12-11)

> **Act I rule (Reuben, 2026-12-11 evening):** "no fights before ending of act 1 needs shields unless its a singular
> boss pokemon, we need to ease people into the game". Before the end of Act I (Prologue-Ch5, Gyms 1-4) no trainer
> fight gets a multi-bar boss, on any difficulty: `Prismfall::Bosses.act_one?` (the main-quest chapter, or fewer than
> four badges) skips such rules (`006_Bosses_Start.rb`). Lone wild bosses (the Glass Matriarch, the Crown, the
> Silkthief, Cinderpaw, the Postmaster) keep their bars. So the Hard sigils below apply from Gym 5 on, and Dorian's
> Matinee is back to one bar on every difficulty. The Standard last stands are not shields and stay.

Reuben: "look for necessary boss fights and optional boss fights and find ways to creatively buff them". Every boss
fight in the game, what it already does, and what changed. Brann's Gym fight is locked; Kestrel's fights were judged
balanced (Gemini's v9 three-shield Aegislash is his); bosses are never nerfed except on Casual.

## What changed today

| Fight | Before | Now | Where |
|---|---|---|---|
| **Every Warden's ace on Hard** (17 Wardens; Brann locked) | six aces were 2-bar bosses with one generic "resolve" break | all seventeen are; each break adds that Warden's own sigil (table below) | `Prismfall Bosses/104_Boss_HardWardens.rb`, `run_warden_sigils.rb` |
| 8 optional event bosses | each bar break raised one stat | each break does something that belongs to it (table below) | `Prismfall Trials/017_Trials_BossMoments.rb` + their `:breaks`, `run_boss_moments.rb` |
| Juno (rival 20-22, Leader 30-32) | Shiinotic @ Coba Berry | Shiinotic @ **Glowcap** (Standard and Hard) | `pbs/trainers.txt` |
| Sable (Hollow, v0 / v100) | Skuntank @ Shuca Berry | Skuntank @ **Stench Gland** | `pbs/trainers.txt` |
| Brisk (Hollow Admin, v0 / v100), Thistle (v14 / v114) | Ariados @ Focus Sash, Sticky Web | Ariados @ **Spinner's Spool** (it webs on entry by itself), Sticky Web became **Toxic Thread** (poisoned and slowed: the relic's sure critical hits) | `pbs/trainers.txt` |

Casual versions (v+200) keep their old items; Casual's event bosses have one bar, so they never break.

### Warden sigils (Hard)

Every break still cures the ace's status, clears its lowered stats and gives +1 Defense and Sp. Def, then:

| Gym | Warden | Sigil |
|---|---|---|
| 1 | Kaito | the Colosseum chants: +1 Attack, the player's screens shatter |
| 2 | Dorian | his Matinee's second act (below) adds +1 Speed |
| 3 | Tamsin | a Sticky Web under the player |
| 4 | Marisol | rain |
| 5 | Rook | Electric Terrain |
| 6 | Sahar | a sandstorm |
| 7 | Corvin | two layers of Toxic Spikes under the player |
| 8 | Brann | (locked: the generic resolve, unchanged) |
| 9 | Juno | Grassy Terrain |
| 10 | Anja | hail |
| 11 | Odessa | a tailwind on her side |
| 12 | Ilsa | Psychic Terrain |
| 13 | Bastian | Stealth Rock under the player |
| 14 | Ysolde | the player's screens shatter |
| 15 | Magnus | +1 Speed |
| 16 | Nyx | the lamps go out: the player's accuracy -1 |
| 17 | Celestine | Misty Terrain |
| 18 | Sigrun | +1 Attack and Speed |

### Optional bosses

| Boss | Ch | Break |
|---|---|---|
| Crown (Sandygast), Marram Down | 2 | the dunes lift: a sandstorm |
| Silkthief (Spidops), Gossamer Deepwood | 3 | strings the stolen silk: a Sticky Web under the player |
| Cinderpaw (Litleo), the Legion barge | 4 | the crowd throws it Charcoal; it learns Flame Charge |
| Postmaster (Bombirdier), Gullcry Cliffs | 4 | drops its payload: Stealth Rock under the player |
| Old Pincer (Pinsir), the sap tree | 14 | shakes the tree: sticky sap, the player's Pokémon -1 Speed |
| Old Cinder (Charizard), Pyre Keep | 17 | calls the sun (Solar Power); on Hard's second break, +1 Speed and a cured status |
| The Matriarch (Kangaskhan), Frostflat Causeway | 18 | on her last bar her young climbs into her pouch: Parental Bond |
| Legate Kosk's Haxorus, Wyrmrest | 19 | the legion beats its shields: Focus Energy |

## Every boss fight

**Story (necessary).** 18 Wardens (Gym fights; Hard: sigil aces), Kestrel K1-K8 (rival; K5/K6 flicker and the
Eclipse arena; balanced), Juno (rival), the Hollow (Thistle, Sable, Brisk, the Mourner: `MOURNER_TREVENANT` roots
Glasswood at its break), Meridian (Quent and Voss: `QUENT_` / `VOSS_SILVALLY_NULL`, the NULL conduit), Dorian's
Matinee (`DORIAN_MELOETTA_MATINEE`, 1 bar), the Glass Matriarch (Ch3: the Bleed borrows the Silkwood), Overcharged
Electivire (Neon Grid), the Loyal Three (Bleed, 2 breaks each), Kyogre at Rimeholt (Frozen Lake, 2 breaks), Zekrom
(Factory, AI script), Groudon (Desert, 2 breaks), Giratina (Inverse, 2 breaks; the Origin trial), Pecharunt (Dark
Crystal, 2 breaks), Reshiram (Dragon's Den / the Glass Dunes, 2 breaks), Kyogre at the Glass Dunes (1 break), Valen
and Zygarde (Order: Complete at the last bar), Arceus (Prism Arena, AI script, revives).

**Optional.** The eight event bosses above.

## Second pass (2026-12-11, Reuben: "get to it then!")

| Fight | Now | Where |
|---|---|---|
| ~~**Dorian's Matinee**~~ (Gym 2 Meloetta) | *Taken out again the same evening (Act I rule): one bar on every difficulty, as before.* Was: Standard and Hard: two bars. At the break the curtain falls on the Aria ("Intermission's over, darling! Act Two!") and Meloetta dances the rest as **Pirouette Forme** (Low Sweep, Quick Attack, Headbutt, Aerial Ace); a Relic Song can't turn it back. Hard adds his sigil, +1 Speed. Casual: the one-bar Matinee. Stats still scaled for Badge 2 | `111_Boss_DorianMatinee.rb` |
| **Every Warden on Standard** (Brann locked, Dorian has his Act Two) | a **last stand**: when the gym team is down to its last Pokémon the Warden says one line and their sigil's field effect lands once (Marisol's rain, Bastian's Stealth Rock, Odessa's tailwind...), with no second bar. Hard keeps the sigil at the break instead | `104_Boss_HardWardens.rb` (`LAST_STANDS`) |
| **The Hollow's admins** | **Thistle** at the Briarwick pylon cuts the feed line when her third Pokémon comes out, and **Sable** at the Conclave grinds a sliver of Plate: the Bleed comes through for a round (Kestrel's K6 flicker) | `013_FieldEffects_StoryHooks.rb` (`FLICKERS`) |
| Kyogre (weather) | unchanged on purpose: it is the Ch11 game-over fight (one round, then `GO_WEATHER`), not a boss to beat | — |

Tested in `run_warden_sigils.rb` (15 checks: sigils on Hard, last stands on Standard, Brann untouched, Dorian's
second act on both, Thistle's flicker).
