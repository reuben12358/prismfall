# The outside review, audited against the repository (Claude, 2026-12-26)

Reuben brought `FEEDBACK_FOR_AGENTS.md` (same folder) from another agent: "incorporate whatever is relevant to you
or push back accordingly ... if there is feedback for gemini instead of you, make sure its audited properly".

The reviewer read documents and `pbs/trainers.txt` and ran nothing. I checked every claim I could against the
files, the built maps and the engine. Verdicts: **Holds**, **Holds for a dead document** (true of a file nobody
builds from), **Wrong**, **Done**, **Declined** (with the measurement), **Reuben's**.

## 0. The one thing to know first

About a third of the story section judges `design/ROUTES_FOUR.md` (the Reckoning, the Hearths, the Watch) and the
`story/03` to `16` bible. The first was replaced by Gemini's v8 two days after it was written; the second is the
story before the reboot. The reviewer could not tell, and that is the review's first finding and it is right:
163 documents in `design/` and `story/`, 45 of them mostly about the old story, 7 with a banner saying so
(`/home/claude/scripts/canon_audit.py`, counted by the old cast's names). **`CANON.md` at the repository root now
says which is which**, and the twelve stale design documents I wrote carry a banner pointing to it.

## 1. Story (Gemini's lane; my counts)

| Review | Claim | Verdict | What I found |
|---|---|---|---|
| 1.1 | Three canons, no banners | **Holds** | As above. Mine: `CANON.md`, 12 banners. **Gemini (`PF-49`):** the same one-line banner on 26 `story/` files (list in section 4), and a first line on `docs/STORY_REVIEW_PACKET_V8.md` saying it describes a proposal, not the built game. The reviewer took the packet for the game and could not find it in the repo. |
| 1.2 | No feedback on who you are becoming before the point of no return | **Holds** | Nothing outside the Festival (Core 082 to 084, Chapter 19) reads `Beliefs.lead` or `Beliefs.score`. Chapters 1 to 11 never say it back to the player. v8 adds routes that gate on it at Ch5 and Ch9, so this matters more now. **Gemini + Reuben (`PF-50`).** |
| 1.2 | Covering for Reid still saves Frostwick | **Holds** | `story_reboot_ch10.py:12,144`: after `:cover` the Frostwick choice is not asked; `:reid_returns` is set for you, which keeps the Icicle Plate **and** turns Frostwick out. Every other player has to give one up. The lie is the best answer on the board. Mine and Gemini's together (`PF-50`). |
| 1.2 | "Land" is deferral, then punished | **Half holds** | The punishment is `ROUTES_FOUR.md`'s Hearths: a dead document. The deferral is built: of the nine land answers in Core 085, six are "stand back and let someone else decide" (`:tamsin`, `:strike`, `:let_cross`, `:juno`, `:stay`, `:mila`), and three cost a Plate. If land is to be a belief and not an absence, some of those want rewording as something you do. **Gemini (`PF-50`).** |
| 1.3 | Ruin: refuse early offers and the route is gone with no signal; nothing happens when you take one | **Holds, by design** | Reuben, 12-23: "a culmination of bad decisions that eventually cross a tipping point". Each offer does show you who it hurt later. A "routes not taken" page after the credits is a fair idea: **Reuben's** (question 8 below). |
| 1.4 | The climax is given to other people | **Holds for a dead document** | All four examples are `ROUTES_FOUR.md`. In v8 the player's own team fights every Chapter 20. The old cast's "small world" is the old story. |
| 1.5 | Ilana has function, not arc | **Holds** | Same as `REVIEW.md` 66.2 #1, from the other side: she is Orin's fixer in four built fights and wants nothing of her own on screen. v8 centres a route on her. `PF-47`. |
| 1.6 | The "rightful" finalist is last in 51% of stories; Harlan can come in round one at 0% | **Numbers hold; half is by design** | `FESTIVAL_WEB.md:184,200`. The 51% is what Reuben asked for (12-23: "u could be on quiet vigil and not fight harlan as the final boss, that should be supported"). The word "should" in my document oversells it; I will reword. Harlan in round one at 0% for a prepared team is a wall and mine to fix (`PF-51`). |
| 1.6 | Three climaxes back to back (war, Festival, finale) | **Not auditable by count** | A structure call. Gemini and Reuben. |
| 1.7 | Every chapter a bombshell; secrets clumped | **Holds for a dead document** | `CHAPTER_BEATS.md` and `09_MYSTERIES` are the old story. **One part applies to v8:** Orin's forty-year sin arriving in Chapter 17 through Celestine's logs is the central truth delivered as reading. The reviewer's fix (playable evidence, earlier) is worth taking. `PF-47`. |
| 1.8 | Late chapters are outline-thin | **Holds, and the maps are thinner than the scripts** | Dialogue boxes in the built chapter layers (`P(` and `N(` in `story_reboot_ch*.py`): 1,250 in twenty chapters. Chapter 1 has 182. Chapter 8 has 44, Chapter 12 (the point of no return) 27, Chapter 19 78, Chapter 20 with all three endings 50. Add 46 cutscene lines and 522 Festival lines (084). **Gemini (`PF-52`)**; `DENSITY_STANDARD.md` gets a floor for scenes from me. |
| 1.8 | Voice convergence, no comedy after Chapter 1 | **Not auditable by count** | Gemini's ear. The reviewer's test is cheap: cover the names on twenty late lines and see who can be told apart. |
| 1.8 | Map ids inside spoken lines | **Wrong for the game, right for the scripts** | No built line carries one. Nineteen script lines do (`story/57_REBOOT_SCRIPT_CH8.md:46`, `61_...CH12.md:17`), so a reader of the scripts sees dev text in speech. Gemini, small. |
| 1.8 | Ruin tells the silent player their motive | **Holds** | `story_reboot_ch12.py:67`, Orin: "because you want the throne for yourself!" Reuben's question 7. |
| 1.8 | `15_COMEDY.md` cites a system the reboot lacks | **Holds** | Old story. `CANON.md` section 5. |
| 1.8 | Content counts are quota-driven and template-heavy; 59 quests unreachable | **Holds** | The quota is Reuben's (12-20). `CONTENT_BY_CHAPTER.md:53` lists the 59 itself. I did not re-count "18 of 19" for Chapters 7 and 12. Mine: split the table into authored and templated (`PF-53`). |
| 1.9 | Built endings are a menu; the third is gated unsignposted | **Holds** | `story_reboot_ch20.py:165`. Same as 66.2 #4; v8 removes the menu. |
| 1.9 | The Eighteen has no field | **Holds; there is a reason** | `THE_EIGHTEEN.md:23`. `PF-46`, Reuben's. The reviewer's idea (a Plate field that turns with each team) is the best version of it I have seen. |
| 1.9 | Ruin is fights, not scenes | **Holds** | `RUIN_ROUTE.md` says so itself. v8 adds four scenes; 66.2 #5 asks who walks with the player. |

## 2. Difficulty (my lane)

| Review | Claim | Verdict | What I found, and what happens |
|---|---|---|---|
| 2.0 | Hard is mostly Standard a level up; Orin is byte-identical | **Holds** | 154 boss sheets have a Hard twin; 90 differ only in level, IVs, EVs. `diff` of Orin 1 and Orin 101 is empty. `PF-45`. |
| 2.0 | Act I prepared 0% leaves Hard nowhere to go | **Holds; Reuben's** | `DIFFICULTY_ALL_ACTS.md:101,114,262`. Waiting on him since 12-25 (he has said "please do not nerf fights"). The reviewer's target (30 to 70% prepared on Standard in Act I) is now on the card for him. |
| 2.1 | Late reboot bosses are untrained; Sigrun is more trained than Orin | **Half right** | No `IV`/`EV` lines on Orin, Harlan, Solis, Ilana or the rivals' Festival sheets. I loaded them in the engine: at these levels the default is IV 31 in everything and **85 EVs in every stat** (510, flat). Same budget as Sigrun's 252/252, not placed. Placing them is part of `PF-45`, measured, because the finale already stands at 0 to 7% for a prepared team. |
| 2.1 | Tessa leads her Mega and sets Sticky Web second; Mila's snow arrives last | **Holds; fixed** | Tessa's Festival sheet leads Leavanny. Mila's lead Frosmoth has Snowscape for Giga Drain, so Blizzard, Slush Rush and the veil of snow are up from turn one. |
| 2.1 | Orin: no denial, sand chips his own | **Half done** | Haze Milotic went in an hour before the review arrived (`ba89ef4e`). Sand does chip his Volcarona, Milotic and Gardevoir; it also breaks the player's Sashes and Sturdy. Left for `PF-45` with a measurement. |
| 2.1 | Harlan runs two speed modes; Celestine's Hard drops Alcremie; rivals hold type boosters | **Holds** | As described. `PF-45`. Harlan does have a Red Card and Glare. |
| 2.2 | AI: no Mega/Z timing, no doubles focus fire, no setup denial | **Holds** | True of `010_Bosses_TrainerAI.rb` as I wrote it. `PF-44`, `PF-45`. |
| 2.2 | Odessa's Rainbow play is never picked | **Not re-checked** | That line predates `012_FieldEffects_TrainerPlays.rb`. The playbook is bannered partly stale. |
| 2.2 | `BALANCE.md`, the playbook, the Eighteen's Casual levels are stale | **Holds** | Bannered. |
| 2.3 | Half-heals in the Festival and between the Eighteen's teams; finale at cap+2 with half-heals | **Declined** | Healed, a prepared team wins Solis and Ilana 0 to 3%, Orin 0 to 7%, the three teams 33 / 7 / 3% on Standard. There is nothing left to take away. Worth revisiting only after the finale is re-tuned. |
| 2.3 | Move bars and trained EVs from Standard up to Hard | **Reuben's** | He moved them the other way on 12-21 and has said "keep it hard". Question 5 below. |
| 2.3 | Hard adds roles, not numbers; field Hard; one denial tool per Hard ace | **Taken** | This is the brief for `PF-45` now. |

## 3. For Reuben: the reviewer's eight questions, with what the repo already says

1. **Which canon ships?** Built: the reboot. Proposed: v8. `CANON.md`. Yours: `PF-01`.
2. **Is the debt paid in every best ending?** That was `ROUTES_FOUR.md`. Ask it of v8: 1A, 1B, 2A and 3A all end with the Plates free and nobody lost.
3. **Arceus: judge, victim or lender?** Built: it offers the Jewel back, then tests you. v8 keeps the test on all four routes. One sentence in game would settle the 17 Plates and 18 Arceus.
4. **Festival: audit or tournament?** You asked for the web on 12-23. The cost is the 51%.
5. **What is Hard?** `PF-45`.
6. **200 hours:** a completion figure. 59 quests and the templated errands are in it.
7. **Ruin's motive:** one built line assigns it (`ch12:67`).
8. **Post-game per route:** v8 section 5 has the table; 66.2 #7 says what 4B costs.

## 4. The `story/` files that need the banner (Gemini)

Old story, no banner: `03_CAST`, `05_ACT_II`, `06_ACT_III`, `07_ACT_IV`, `08_ACT_V`, `09_MYSTERIES_FORESHADOWING`,
`10_CHOICES_ENDINGS`, `12_RUIN_ROUTE`, `13_CUTSCENES`, `15_COMEDY`, `20_SCRIPT_CH0-2`, `23`, `24`, `26`, `27`, `28`,
`29`, `31`, `32`, `34`, `35`, `36`, `37`, `39`, `40`, `41_SCRIPT_POSTGAME`, `43_SCRIPT_RUIN_ACT4`,
`44_SCRIPT_RUIN_ACT5` (and check `04`, `11`, `14`, `16`, `21`, `25`, `30`, `33`, `38`, which name the old cast less
often). World still in use, cast and plot old: `00_OVERVIEW`, `01_WORLD_LORE`, `02_FACTIONS`: these want a
two-part banner, since you cite them as live lore for the Veiled Synod.
