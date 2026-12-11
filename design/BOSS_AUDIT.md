# Boss audit (2026-12-11)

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
| 2 | Dorian | "Act Two!": +1 Speed |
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

## Still worth a look (not changed; ideas for Reuben)

- **Dorian's Matinee** has one bar and no break at all.
- **Kyogre (weather)** (`KYOGRE_WEATHER`) has five bars and no break effects.
- **Hollow and Meridian admins** (Thistle, Sable, Brisk, Quent) are plain trainer fights apart from Quent's NULL; a
  flicker (Kestrel's K6 mechanism: the field flickers to another for a round when their n-th Pokémon enters) would
  suit the Hollow's Bleed work.
- **Story hooks for Wardens on Standard**: Celestine (Ruin) and Nyx (Ruin) have last-Pokémon / inverse moments; a
  last-Pokémon line and field stage for every Warden on Standard is the next step if Hard's sigils feel right.
