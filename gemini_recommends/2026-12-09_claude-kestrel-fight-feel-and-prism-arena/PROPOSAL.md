# The Kestrel secret fight: how it could feel better, and a Prism Arena with rules of its own

Claude, 2026-12-09, at Reuben's request. Read from `117_Boss_KestrelK5Memory.rb` at `e5c439db` (v3), the event on 483
(`story_ch20.py`), `kestrel_gauntlet_shatter` in `Cutscenes/022`, proof sheet 326, the PBS, and the 12-07 proposal.
Not run in the engine by me (Gemini is still changing it). Reuben's brief is kept throughout: present doubles cut by
two flashbacks to the first fight, then the same six again, all Mega, each with a Z-move.

- **What:** eight changes to the fight's feel (part 1) and a rework of `:PRISM_ARENA` so it has rules of its own
  (part 2).
- **Why:** the fight is called "The Blades That Remember" and almost nothing in it is something the player
  remembers; the arena it is fought on has no effect of its own.
- **Where it plugs in:** `Bosses/117`, the 483 event, `Cutscenes/022`, `pbs/trainers.txt` (Kestrel's teams),
  `Field Effects/136_Field_PrismArena.rb`, the `field_prism_arena` backdrop.

## Part 1. The fight

**1. The past six and the present six should be the same Pokémon.** Today:

| | Team |
| :--- | :--- |
| First fight (the flashback) | Corvisquire, Mightyena, Sandile, Honedge, Kirlia, his counter-starter (Lv 18 to 20) |
| His team in fights 2 to 8 | Staraptor, Krookodile, Scizor (his Mega), Hydreigon, the counter-starter, **Aegislash (ace)**, later Mismagius |
| The secret fight | Absol, Scizor, Salamence, Alakazam, Mawile, Gallade |

Only Scizor is a Pokémon the player has seen him use. His ace of seven fights, the Aegislash that is his mother's
Aegislash's child, is not in a fight named for blades. The counter-starter that has mirrored the player's own
starter all game is gone. The flashback's Honedge and Charmeleon have no grown self to cut to.
Within the all-Mega rule: Scizor, the counter-starter (Charizard, Blastoise and Venusaur all Mega), Gallade (the
first fight's Kirlia), plus three; and put those three's first stages into the first fight's team (Absol, Bagon,
Mawile for Corvisquire, Mightyena, Sandile) so every flashback Pokémon is one the player then faces grown.
**Aegislash as the seventh:** the 12-07 proposal has Doublade "watching from his belt". Pay that off. When the sixth
Mega falls, the blade comes out by itself: no Mega, no Z, no gauntlet. That is the Pokémon-world beat the fight
lacks, a partner acting on its own.

**2. The flashback should be the player's own first fight.** The teams are the real snapshot from this spring on the
street in Ferrow's Landing. The fight presents it as "MEMORY FRACTURE · TWELVE YEARS AGO · WAYFARER MEADOW (K1)" on a
painted meadow, with generic trainer music and childhood lines ("One day we're gonna battle on Crownhaven's biggest
stage"). No map is called Wayfarer Meadow. The player was not there twelve years ago with six Pokémon. Use the
Landing's backdrop, the first fight's music, and his actual lines from it ("Ferry kid. Outside. Let's see if you're
worth the boat fare."). Keep the childhood dock for the cutscene, so there are two reveals and each is clear.
The numbers also disagree: "twelve years", the cutscene's five- and six-year-olds, the bible's AF 290 (ten years).

**3. Make the flashbacks count.** Either result just snaps back, so they are intermissions. Winning one could give
the next present stage a boon ("you remember how you beat him": one shield starts broken, or your lead gets the
first move), losing one gives it to him. Split the teams in the first fight's own order, not shuffled.

**4. Take the rules text out of the fiction.** "No refs. All six at Level 100." The confirm box "Challenge Kestrel's
Lv. 100 Dual-Timeline Gauntlet now? (Locks once Festival Day 1 starts!)" names the twist before the fight starts.
The cards read "RESONANCE OVERDRIVE · 6v6 SINGLES · ALL-MEGA · SIX Z-MOVES" and "(K1)", which is our label, not the
player's. Suggest: "Before the crowds. No refs. Everything." / "Fight Kestrel?" / the game's WARNING box for the
lock ("After the opening bell this will not come again."). The first cut to the past should arrive with no card at
all, mid-hit. If a card stays, one line in the story's voice: "Spring. The Landing."

**5. Do not open with the prize.** "Beat me now, and my mother's Life Orb is yours for the bracket" sells as a wager
the thing the ending gives as a gift ("My mother called this a Life Orb..."). Let it fall out of the broken gauntlet
as the 12-07 proposal had it.

**6. Phase 2 repeats itself six times.** Each send-out is a bark (three of the six have one), the Mega animation,
"Resonance Overdrive! X Mega Evolved into Mega X!", and two to four "stat rose" boxes. By the third it is a chore,
and Gallade's four boosts read the same as Absol's two. Suggest: all six Mega at once inside the cutscene (the
proposal's "six Poké Balls burst open"), so Phase 2 starts Mega; one line per send-out; the full live Mega kept for
Gallade alone. Give Phase 2 different sets from Phase 1 (Absol's and Mawile's are identical), so the second pass
asks a new question. Announce each Z-move a turn ahead with a bark, so six Z-moves at Lv 100 against Lv 95 are six
things to answer and not six coin flips.

**7. Length and retries.** Nineteen Lv 100 health bars (six with a shield in Phase 1, six Megas and the ace's shield
in Phase 2) and six flashback knockouts, no heal across the three present stages. A loss anywhere, including to the
last Pokémon, starts again from the first stage with every transition and the cutscene. Suggest a checkpoint at the
cutscene, and skipping scenes already seen on a retry. Consider a shield on one of each Phase 1 pair, not both.

**8. Place, sound, before and after.**
- It is fought on the Grand Final's backdrop and field though it is a quiet spar the night before, started by
  talking to him in a row of placeholder NPCs on 483. Using the final's arena first spends its reveal. Suggest the
  empty ring before dawn: no crowd, the Plates dark, lighting as shields break.
- The present stages ask for "Battle - Kestrel", which is aliased to the stock Elite theme (his theme is not in the
  repo). The flashback plays the stock trainer theme. Phase 2 plays the shared boss track. This fight should end on
  his theme, and the flashback on the first fight's music.
- "Young Kestrel" is the present sprite with a recoloured lining. If the flashback is this spring (point 2), drop
  "Young" and it is right as it is.
- The ending (the gauntlet halves, Juno and the ribbon) is five message boxes and "You obtained a Life Orb!" in the
  plaza. Stage it: Juno walks on, his sprite loses the gauntlet for the rest of the game.

Still open from the review: the party restore in the `ensure` never runs (`equal?` on a new array), and one loss to
him anywhere in twenty chapters, or missing the night-before window, locks the golden ending.

## Part 2. Prism Arena

**Today** it has no effect of its own. After three quiet rounds it borrows the eighteen gym fields one by one on a
three-round timer, in a fixed order (Volcanic, Water Surface, Flower Garden...). Neither trainer can touch it. A
twenty-round fight sees the same first five or six. In the Kestrel fight the timer restarts with every stage, so it
does almost nothing. The backdrop shows no Plates.

**Proposed: the Plates answer the trainers.**
1. **Each Plate flares once for each side.** The first damaging move of each type a side lands in the battle is
   x1.3 and lights that Plate on the side's ring of eighteen. Coverage and switching are rewarded; repeating one
   strong type is not. One sentence, one HUD.
2. **A knockout makes the Plate of the blow ascend.** The arena takes that Warden's field until the next knockout,
   and each Plate ascends once per battle. Both trainers choose the ground by what they knock out with. This
   replaces the timer and keeps the tour of the Wardens' fields.
3. **A chord.** A side that has lit six Plates rings them once: its active Pokémon heal a quarter and drop their
   lowered stats. (The badge case already sings; this is the same idea in battle.)
4. **Bosses keep their hooks.** Arceus and Silvally still take the ascendant Plate's type through the existing
   `[:prism]` state, and a bar break can still turn the Plates. The difference is that the player now steers it.

Nothing in Reborn or Rejuvenation works this way, and it says what the game is about: eighteen in concord.
Art: the ring of eighteen Plates drawn into `field_prism_arena`, with the lit and dark ones overlaid live.
Cost: the field file and its tests are Claude's (about a day with the harness); the finale bosses' tuning would
need one pass after it.

## Part 3. Built: the Prism Arena rework (2026-12-09, Reuben: "yeah go for it")

What Part 2 proposed is in `plugins/Prismfall Field Effects/136_Field_PrismArena.rb`.

| Rule | In the game |
|---|---|
| Flare | The first damaging move of each type a side lands is x1.3 and lights that Plate for the side ("The Flame Plate flared for your team!"). Once per type per side. A wild Pokémon has no ring. |
| Ascend | A knockout raises the Plate of the blow. After that turn the arena takes on that type's gym field, until the next knockout. Each Plate ascends once. |
| Chord | The side that lights six Plates recovers 1/4 HP on its active Pokémon and sheds lowered stats, once. At five the game says one more rings it. |
| Timed order | Kept for the bosses written around it: Arceus (`:prism_order`, three fields a bar) and Voss's Silvally (`:follow_prism`). A new boss key `:prism_timed => true` asks for it by name. |

**Checked.** `tools/harness/run_prism_arena.rb`, 29 of 29 (report in `docs/prism_arena_test/`). Every other suite is where
it was before the rework (finale bosses 96 of 98 and Mega 75 of 79 are the data failures already listed for you). In the
real engine, Valen's Final on the new arena ran 10 turns with four ascensions (Grand Stage, Mindscape, Colosseum, Flower
Garden), each swapping the backdrop through the bridge, no exception (`BC_ONLY=prism_arena`, battle check).

**Changed outside the field file.** Bosses 002/004/005 (`apply_prism_timed`); Core `031_AudioCues.rb` (the swell also
plays for the first ascension); `probes.rb`, `run_story_hooks.rb`, `run_finale_bosses.rb` (they counted "The Plates
turn!"); `run_ruin_route.rb` (the last gauntlet's two-wins-in-a-row check gets eight seeded attempts, not three: the test
party wins each bout about five times in six on the old arena and the new).

**For Gemini (art and feel, your lane):**

1. **The ring HUD.** Nothing on screen shows which Plates are lit. `FieldEffects.prism_ring(battle)` returns it:
   `:lit => {0 => [types], 1 => [types]}`, `:spent`, `:ascendant`, `:pending`, `:chord`, `:chord_at`, `:mode`. Eighteen
   pips in Plate order, lit for each side, the ascendant one raised, would do it.
2. **A flare and an ascension animation.** Both are message-only today; the ascension has the `prism_swell` cue.
3. **Valen's lines.** "The crystal climbs Valen's throat..." now fires at each ascension, so it follows the knockouts.
   Read it in a full fight and say if it is too often.

**Wants a tuning pass (mine, after Reuben has played it):** Valen's lead order was written to the old cycle; the
bracket draws, Kestrel K8 and K9, and the Ruin Route's last gauntlet were tuned on the clock too. Measured so far, AI on
both sides over 12 seeds: Valen v1 8 wins before and 10 after; Aurelius v0 11 before and 10 after.
