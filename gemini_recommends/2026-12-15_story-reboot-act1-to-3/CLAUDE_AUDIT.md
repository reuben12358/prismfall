# Claude's audit of the Acts I–III reboot draft (2026-12-15)

> **Update, 2026-12-15 night: Reuben has answered.** His rulings, the map requests for you, the POV fixes and my
> balance decisions are in **section 5** at the end. In short:
> - Dorian's six Pokémon with Meloetta are **intended** (struck below).
> - The gym-leader scenes are **agreed**.
> - The four missing maps are **yours to build** (section 5).
> - The shared Bag and Pokédex are **fixed in code**.
> - Balance is now my call, so section 5 gives rulings, not suggestions.

Reuben asked for suggested changes to the new Act I and Act II. This answers the proposal's four questions. Every
claim was checked against the repo (`design/ROUTES.yaml`, `design/WORLD_MAP.md`, `design/maps.json`,
`design/line_floors.json`, `pbs/trainers.txt`, the plugins). Nothing in `story/`, `design/`, `pbs/` or `mapgen/` was
changed.

**The short version:** the direction is good. It is League-shaped, the villain has a reason, there are no Chosen
One clichés, and the rivals all want something. The route mostly fits the built maps. Six things need fixing before
Act I is locked:
1. The hero's goal. Right now Orin is right.
2. The player watches the Act I climax instead of acting in it.
3. Chapter 1 is thin and Chapter 2 is two chapters.
4. Seven Act I rewards break Reuben's availability rule.
5. The coastal ferry lets you skip Gym 2.
6. The four-hero tag battle can't be built as written.

---

## 1. Map and route practicality

The road is real. Ferrow's Landing → Ferrymen's Mile → Lacecliff Walk → Saltmere → the Weavers' Road (River Selvedge,
Dyers' Ford, Gossamer Wood) → Briarwick → the Hoar Road → Frostwick (6, 12) → Rimewood → Gullcry → Ebbmouth → the Lock
Road (Reedholms → Icefall Locks → Coppice Ride → Wallshadow Row → Arc-Lamp Mile) → Lumen. The town coordinates match
`WORLD_MAP.md`. Snags:

| Where | Snag | Suggestion |
|---|---|---|
| Ch1 → Ch2 | The draft skips Marram Down (528) between Lacecliff Walk and Saltmere | Keep it; it is the built road and has the Ch2 trainers and wilds |
| Hoar Road | "Spinners' Fells" are the hills; the road is **Spinners' Rise** (566) | Use the road's name in text |
| Saltmere sea cave | **No map exists**, and there is no tide system outside Gym 3's water levels | One new cave map off the Harbour & Breakwater (146), plus a low-tide switch (time of day or a story flag) |
| Frostwick waystation | Frostwick has only the town (570) and a Pokémon Center (571) | One new interior |
| Tessa's woodland shrine | No shrine map in Gossamer Wood (524) | A clearing on 524, or one small interior |
| Gossamer Wood → Ferrow shortcut (#12) | **Already built**: the corded forest road to Windfall Row opens from the Gossamer side | Fits as is |
| Lumen arcade Rotom (#18) | The Lumen Arcade Dept. Store (183/184) exists | Fits |
| Gullcry scout (#17) | Gullcry Caves 1F/B1F (564/565) exist | Fits |
| Lumen "substation" | The Plate Vault (952) and the Lowlight maps already sit under Lumen | Reuse the vault for the Zap Plate pull |
| **Coastal Packet (#9)** | Unlocked in Ch2, it **skips Briarwick (Gym 2) and the whole Hoar Road** to Ebbmouth (Gym 3) | Run it only after Gym 3, or only from Ebbmouth back to Saltmere |
| **Act II "Ironway Ore-Bridge over the Leach Gorge"** | **No such place.** The Ironway (661) crosses the Leach at a **ford in Wormwood Lea (634)** | Stage "Reid's Bridge" at the ford ("Reid's Ford at Night" works), or ask for a bridge map |

## 2. Level curve and trainer pacing

- **Caps fit.** Saltmere 25 → Briarwick 30 → Ebbmouth 35 → Lumen 40 are the live caps (`001_Config.rb` GYMS). Dorian's team in
  the draft is the one in `pbs/trainers.txt` today. *(Corrected 12-15 night: the other three differ a little. See
  section 5, "Gym teams".)* The wild curve fits: Marram Down's wilds are
  14–17, Saltmere's trainers 18–19, the Playhouse auditorium 19–22.
- ~~**Gym 1 is too hard for a first gym.** Suggest 3–4 Pokémon with Kecleon as the ace.~~ **Reuben: "no, thats
  intended."** Dorian keeps six Pokémon at 22–25 with the Meloetta ace.
- **Cap Lock needs re-keying.** `042_CapLock.rb` maps the story chapter to a gym (`c <= 2 ? 1 : c - 1`). In this draft
  Chapter 2 holds two gyms and Act II starts at Chapter 5, so the formula breaks. Key it to badges held instead; it is
  a two-line change. The dojo catch-up mentor already works off badges (act-end gyms 4/8/12/16/18), so it needs no
  change.
- **Ilana's 6–0 sweep of Reid** should be a scripted cutscene battle, not a real fight. Her own team in the tag battle
  should sit a few levels over 40, so it reads as "she was holding back on Reid".
- **Seven Act I rewards break the availability rule** (a whole evolution line arrives in the act its strongest
  member's band opens in; `design/line_floors.json`):

  | Reward | Draft chapter | Line opens at |
  |---|---|---|
  | Heracross (#8, Windfall orchard) | Ch1 | Act IV (12 seals) |
  | Gift Eevee (#2) | Ch2 | Act IV (today's game already gifts it after Gym 1 as an exception: keep it as a named exception or move it) |
  | Velmoran Murkrow (#10) | Ch2 | Act II |
  | Cetoddle (#14) | Ch3 | Act II |
  | Wingull, optional (#15) | Ch3 | Act IV (Pelipper with Drizzle) |
  | Trapinch (#4, adopt) | Ch3 | Act II |
  | Rotom (#18, adopt) | Ch4 | Act III |

  Fix: keep the quests and swap the rewards for Pokémon whose whole line is Act I. Or keep the quest's opening in Act I
  and the Pokémon at its end, in the act it's allowed. The Storm-Log Lapras chain already does this.
- **Alphas (Ch2 dock Alpha, #11 Alpha Kingler/Clawitzer)** are a Legends: Arceus mechanic Essentials doesn't have. They
  can be built (bigger sprite, aura, a level and IV bump, one signature move), but budget for it or call them
  "old/huge" wild bosses.

## 3. The playable-other-character sections (Tessa, Reid, Mila)

This is already built. `plugins/Prismfall Core/028_Interludes.rb` (the old interludes: Kestrel, Rowan, Wenlow,
Valen) stores the party and swaps the walking sprite and the `\PN` name. Its stash survives a save, it takes back
everything it lent, and it turns off wild encounters and catching unless the scene allows them. Each new section
only needs a loadout entry. Gotchas the swap does **not** cover yet:
- ~~**The Bag is shared.**~~ **Fixed (2026-12-15).** The character carries their own Bag. See section 5.
- ~~**The Pokédex** will mark Tessa's Pokémon as owned.~~ **Fixed (2026-12-15).** See section 5.
- **Money and badges** aren't swapped (badge-gated field moves, obedience). Fine for 10–15 minutes; say so in the
  loadout.
- **Choices made as Tessa** go into the same choice ledger. Fine, but name them `:tessa_*` so it's clear who chose.
- Start each section on a black screen at a map change, like the old interludes. Tessa's runs "while you and Reid
  challenge Gym 2", so start it the moment the gym doors close behind you.

## 4. Narrative and continuity

1. **The hero needs a goal, or Orin is right.** The premise says returning the Plates turns Velmora back to barren
   rock, and Orin's plan keeps the 17 ecosystems. Everything Act I shows supports him: the Tide Stone keeps Saltmere's
   Water-types alive, and the Pokémon migrate when it stirs. Decide the third way now and plant it in Act I. For
   example, a Velmoran form thriving somewhere a Plate went quiet long ago would show the land has healed and Orin's
   fear is 300 years out of date. Without that, a sharp player sides with the villain at the end of Act I.
2. **The player watches the Act I climax.** Reid loses, Ilana escapes, Tessa works out who is behind it, Roman sneers,
   and Orin lands. None of that is the player's doing. Give the player the deciding act. For example: in the blackout
   you choose to hold Mina's square or chase Ilana, and Reid is swept *because he took the place you left*. Or your
   Ch2 cave choice decides whether Ilana gets the Tide Stone's resonance as well.
3. **Chapter 1 is thin and Chapter 2 is two chapters.**
   - Ch1 has no gym, no threat and no choice.
   - Ch2 has two gyms, the sea cave, the first big choice, Orin's introduction and Tessa's section.

   Reuben's rule is "no thin chapters, 1–2 key events each". Move Saltmere (Gym 1, the cave, Orin on the dock) into
   Chapter 1 and let Chapter 2 be the Weavers' Road, Briarwick and Tessa.
4. **The gym leaders have no roles yet.** The pillars promise "fresh, grounded roles", but Dorian, Tamsin and Marisol
   exist only as teams, and Rook only appears in the climax. Give each one beat inside their chapter's Pokémon problem:
   - Dorian mediating the dockworkers' cave standoff (it's his town and his audience).
   - Tamsin with the fleeing silk-moth nests (sidequest #12 becomes her scene).
   - Marisol in Astrid's toll row on the pier.
5. **Tessa's section branches, but the ending doesn't.** "Ambush them alone" leaves her with no proof, yet both
   branches end with her realising Orin is behind the attack. Make the realisation follow the branch. With the ledger,
   she has the name. After the ambush, she recognises Ilana's Pokémon on Orin's relief airship.
6. **The four-hero tag battle can't be built as written.** Essentials does two-on-two with one partner, or triples.
   Make it you + Rook against Ilana + Vex, and give Mila and Tessa their own short fights holding the frenzied wild
   Electric-types (or one of the playable sections).
7. **Name the Plate the Tide Stone is.** If it's the Splash (Water) Plate, it sits in Saltmere, the Normal gym, while
   Ebbmouth, the Water gym, has none. Players will assume a gym's type tells you its Plate. Put a table of the 17
   Plates in the bible (where, who guards it, which act it's pulled in) before Acts IV–V are locked.
8. **Act II's spine is Reid, not the proof.** Tessa knows who the villain is by the end of Act I, and the Ossuary only
   confirms it. That's fine as long as Act II is about Reid's slide to the bridge (or ford), which the summary already
   does well. Keep the Orin proof secondary, and give Sahar, Corvin, Brann and Kaito one beat each, as in point 4.
9. **The Act I cast is big:** Reid, Mina, Tessa, her brother, Mila, her grandmother, Orin, Ilana, Vex, Astrid, Harlan,
   Roman, Maren's scout and four gym leaders. Astrid can wait for Act II. Harlan's silent Zygarde cameo is worth
   keeping.
10. **Sidequest #18 must not gate healing.** "Keeps Lumen's Pokémon Center online during the blackout" means a player
    who skipped it has no Center before the climax. Give the blackout an always-on heal (a field medic) and let the
    quest add something nice instead.

## What it costs, practically

Kept as is: the maps and roads, the 18 gyms and their puzzles and fields, Velmoran forms, the battle engine and
animations, the dojos and the catch-up mentor, Imprint Relics, the level curve, Cap Lock (re-keyed), the interlude
swap, the quest log, chapter cards, and the chain walk.

Rebuilt from scratch: every story event in Chapters 0–17 (the `story_*.py` layers), the rivals' trainer families
(K1–K8 and J0–J4 out, Reid/Tessa/Mila/Roman in), the choice table (49 choices), the game overs, the 150 side quests
and the codex.

Suggested order: lock Act I (with the six fixes above), build it fully, walk it from New Game with
`tools/harness/visual/run_chain.sh`, then move on to Act II.

---

## 5. Reuben's rulings and the balance decisions (2026-12-15, night)

### Reuben's rulings
- **Dorian:** six Pokémon with the Meloetta ace is intended. Don't change his team. His fight is already covered by the
  12-14 gym sims (the team is the same as in `pbs/trainers.txt` today). Opponents may use anything: the availability
  rule is about what the **player** can own.
- **Gym leaders get a scene each:** agreed. Section 4, point 4 is the brief.
- **Your other story points (section 4):** Reuben agrees with all of them. Fold them into the next draft:
  - the hero's goal;
  - the player acting in the climax;
  - Saltmere moves into Ch1;
  - Tessa's branch-aware realisation;
  - the you + Rook tag battle;
  - the Plate table;
  - Reid as Act II's spine;
  - a smaller cast;
  - #18 not gating healing.

### Maps for you to build (Reuben: "suggest gemini to work on these maps")
Please build these four. Put them on free map ids and tell me the ids in your next proposal, and I'll script them.

| Map | Where it attaches | What the story needs on it |
|---|---|---|
| **Saltmere Tidal Sea-Cave** (1–2 floors) | Off the Harbour & Breakwater (146) | A low-tide entrance; the dockworkers' standoff spot; a back grotto for the Tide Stone (the choice). A deep pool for the optional Kingler (#11) |
| **Frostwick waystation** (interior) | A door in Frostwick (570) | Mila's grandmother; a bench or hearth for the sled-pack quest (#14) |
| **Tessa's woodland shrine** | A clearing on Gossamer Wood (524), or a small interior off it | Ilana & Vex's resonance cages; a ledger on a crate; a hiding spot for Tessa's sneak branch |
| **The Ironway Ore-Bridge over the Leach Gorge** | Where the Ironway (661) meets the Leach. Today that's the ford in Wormwood Lea (634): a bridge map can sit beside it with a warp each end, so no existing warp moves | Reid's Bridge at Night: a long span, a mid-bridge spot for the 3-way choice, a signal box for the quarry-rail codes |

**The tide** is code, and I'll build it. Low tide will be a story switch (low after the dock scene), plus a bench on
the breakwater where you can "wait for the tide" and flip it. No real-time clock, so nobody waits hours. On the cave
map you only need two entrance states: a water tile event at high tide and sand at low tide. I'll do the paging.

### The POV sections: fixed
`plugins/Prismfall Core/028_Interludes.rb` now gives Tessa, Reid and Mila their own Bag and leaves the player's
Pokédex alone:
- **Bag:** the character starts with only the loadout's kit (`:bag => { :POTION => 3, :REVIVE => 1 }`; none if
  missing). The player's Bag is put away untouched. Anything picked up or bought during the section (beyond the kit)
  goes over to the player at the end, so no item ball is lost.
- **Pokédex:** the section runs on a copy. At the end the player's own Pokédex comes back, plus anything caught in a
  catching section.
- The old shared behaviour is still there if a scene wants it (`:own_bag => false`, `:keep_dex => true`).
- Checks: `tools/harness/run_break_guards.rb`, 31/31.

The other gotchas stand: money and badges aren't swapped, `:tessa_*` choice names, and a black-screen start.

### Balance decisions (Reuben: "everything related to the games balance is upto u")
These are rulings. Write the next draft to them.

**Act I rewards** (each whole line arrives in its act; the quest stories stay):

| # | Draft reward | Ruling |
|---|---|---|
| 8 | Windfall Heracross (Ch1) | **Drive-off only:** it flees when beaten. Mart discount and Headbutt tutor as drafted. The Heracross comes back to the orchard trees at 12 seals (Act IV), catchable there |
| 2 | Gift Eevee (Ch2, the Octave) | **No Eevee in Act I.** Ch2 starts the Octave: meet the first specialist, do their quest, bank their stone or tutor. The **Eevee is gifted at the first Act IV specialist**, when the line opens, so every stone you banked works at once. The Crownhaven gauntlet still ends with an Eevee plus the Eevium Z (SPINE, Revision 19). The calm backstage Mimikyu is an NPC's, not a gift |
| 10 | Velmoran Murkrow (Ch2 roof chase) | **The thief is a Nickit** (Dark, an Act I line; a food-stealing fox fits the chase). Amulet Coin, plus the Nickit if you catch it at the end. Velmoran Murkrow first appears in Act II |
| 14 | Cetoddle/Snom (Ch3) | **Snom only.** Cetoddle comes in Act II |
| 15 | Optional Wingull/Wattrel (Ch3) | **Wattrel only** (already wild on Gullcry Cliffs after Badge 3). Wingull and Pelipper come in Act IV (Drizzle) |
| 4 | Velmoran Trapinch/Goldeen (Ch3) | **Velmoran Goldeen only.** Trapinch comes in Act II (Duneholt is its home anyway) |
| 18 | Adoptable Rotom (Ch4) | **The quest stays in Ch4** (Light Clay, the relay). The arcade keeps the Rotom you coaxed out, and it joins you with the Rotom Catalog when Act III opens (a call from the arcade owner) |
| 11 | Alpha Kingler/Clawitzer (Ch2, optional) | **Kingler only** (an Act I line). A 2-bar wild boss **at the cap**, not over it: a catch over the cap may disobey on Standard and Hard. Catchable after the fight. Scope Lens + Rare Candy as drafted. Clawitzer comes in Act II |
| 9 | Velmoran Drifloon/Grimer (Ch2 salt-pans) | **Can't be caught:** they're driven off. Velmoran Drifloon is an Act II line |

**"Alpha"** is a word, not a mechanic. Make it a wild boss with one signature move and bars. The game already has these
(`Prismfall::Bosses.wild_battle`). In Act I a boss may only have bars if it is a single Pokémon (Reuben: "no fights
before ending of act 1 needs shields unless its a singular boss pokemon").

**The Coastal Packet (#9)** opens when you clear the salt-pans, but **it only sails once you hold Badge 3.** Story
reason: the Ebbmouth harbourmaster won't take ferry traffic until the Gym 3 crisis is settled. The TM stays as the Ch2
reward. That keeps Briarwick and the Hoar Road on the critical path.

**Levels for the new fights.** Every fight has a Normal, Hard (+1, same team) and Casual (−2, fewer Pokémon) version,
like today's `pbs/trainers.txt`. Bosses are only eased on Casual.

| Fight | Normal levels | Team size |
|---|---|---|
| Reid's rival fights | the next gym's cap −5 to −3 (the friendly rival who's slipping) | 3 in Ch1, growing to 6 by Act II's end |
| Tessa and Mila (when you fight them) | the next cap −4 to −2 | 3 at first, 4–6 later |
| **Roman**, the Act II wall outside Duneholt (cap 44) | **45–47**: he is the wall ("yes they are meant to be hard") | 6 |
| Ilana's sweep of Reid | **a scripted cutscene**, not a battle the engine plays out | — |
| The tag battle: you + Rook vs Ilana + Vex (cap 40) | Ilana 41–43, Vex 39–41 ("she was holding back on Reid") | 4 each; Rook 4 from his gym team at 38–40 |
| Tessa's POV (Ch2) | her team at the chapter's cap −3 (27); the woods' wilds as the map's table; the ambush is Vex alone at 27–29 | 3–4; kit `{ SUPERPOTION: 2, POTION: 2, REVIVE: 1 }` |
| Later POV sections | the same rule at that chapter's cap | 4–6; Super Potions in Act II, Hyper Potions in Act III |

**Gym teams: the live ones stand.** They went through the 12-14 caps redo and the gym sims, and the draft differs
from them in Gyms 2–4:
- Tamsin: the draft has Galvantula and Scyther, the live team Crustle and Lokix.
- Marisol: the draft has Velmoran Seaking/Poliwrath, the live team Crawdaunt, and the live levels are 33–35 vs 32–35.
- Rook: the draft's levels are 37–40, the live ones 38–40.

Keep the live teams, Normal/Hard/Casual as they are. If a story beat needs a specific Pokémon on a leader's team, name
it and I'll swap it in and re-run the sims.

**Cap Lock** gets keyed to badges held instead of the chapter number when the reboot's Ch1 is built. The draft puts
two gyms in a chapter, so the chapter formula breaks. That's my job. You don't need to plan for it.

**The Act I climax heal:** a League field medic in Lumen's square heals for free during the blackout, whatever #18's
state. #18 adds the Pokémon Center's PC and mart on top.

**Chapter 2 in detail:** `CLAUDE_CH2_ANALYSIS.md` in this folder (the road as built, the chapter split, the cave's
levels, the Tide Stone choice's Act I hooks, Tessa's section, #2 and #9–#13, and the build split).
