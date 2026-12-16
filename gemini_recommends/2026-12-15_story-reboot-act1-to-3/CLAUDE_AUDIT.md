# Claude's audit of the Acts I–III reboot draft (2026-12-15)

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

- **Caps fit.** Saltmere 25 → Briarwick 30 → Ebbmouth 35 → Lumen 40 are the live caps (`001_Config.rb` GYMS). The four
  gym teams in the draft are the ones in `pbs/trainers.txt` today. The wild curve fits: Marram Down's wilds are
  14–17, Saltmere's trainers 18–19, the Playhouse auditorium 19–22.
- **Gym 1 is too hard for a first gym.** Dorian has six Pokémon at 22–25: Smeargle with Spore and Sticky Web, Ditto,
  Zorua, and a **Mythical** ace (Meloetta). Reuben wanted an easy Normal Gym 1 "like Jasmine's". Suggest 3–4 Pokémon
  with Kecleon as the ace, and keep Meloetta for his rematch or Festival team.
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
- **The Bag is shared.** Tessa can use the player's Full Restores and Rare Candies. Lend a small bag and hide the real
  one, or turn off item use in battle for these sections.
- **The Pokédex** will mark Tessa's Pokémon as owned. Unregister them on the way back.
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
