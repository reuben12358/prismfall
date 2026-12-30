# The second outside story review, audited (Claude, 2026-12-28)

Reuben brought `FEEDBACK_V2.md` (same folder) from another agent: "take what is relevant, pushback on what isnt and make sure u arent stepping on gemini's toes".

The reviewer read documents and ran nothing, and says so. I checked every claim against the plugins, the story layers and the built maps at `f7f9e013`, and ran the
project's own tools for the numbers. Nothing in the story has moved since the commit it read (`24f2c60`): the nineteen commits since are maps and portraits. So where it's
wrong, it was wrong when it was written. Verdicts: **TRUE**, **FALSE**, **OUT OF DATE** (true of a page, not of the game or the rulings), **TASTE**.

**Two things to correct, the same evening.** (1) *"Tessa tells you twice who you're becoming" was half wrong.* I read the layer. The four lines after Chapter 8 were in the layer and not on
the map: another layer wrote that scene again after them, from the hour they were written, and no player ever heard one. They're in the game now, and both checks that said "built" read the
compiled maps. (2) *There is one spec, and it's Gemini's:* `story/V8_SPEC.md`. They wrote it while I was writing `design/V8_SPEC.md`, so ours is gone. Where this page says `design/V8_SPEC.md`,
read theirs; the line numbers in section 4 are from before their pass over the Bible and the packet, and `v8_spec.py --theirs` has today's.

## 0. The short version

**True, and it matters**
1. **v8 had drifted inside itself.** The review found five places. The packet has about thirty, and our own pages had two. The cost is visible in the review itself: its biggest
   criticism of Routes II and III (2.2) is of a plan that was replaced on 12-27, and it's only still in the packet.
2. **Nobody asks you anything about who you're becoming.** The game says it back to you more often than the reviewer thinks, but you never get to answer.
3. **The Eighteen is the same fight for everybody**, Ruin included.
4. **Companions vanish for chapters at a time.** Counted now: seven of the twenty chapters have only one of the five friends in them.

**Wrong**
- One choice at the throne outweighing eleven: six of the other ten turn more stories than it does.
- A land player being the one nobody turns out for: it's 0.5% of land stories, and 89% of the time it's somebody who did the sums.
- Route III as luck in optional caves: all three sightings are on maps the story walks through, and on screen from the shortest road.
- The Festival as the longest run of fights in the game: it's four, with a rest after each. Chapter 20 is five.
- No comedy in the late game. Ilana having no Pokémon beside her. "Your partner" being sent away at the Eighteenth Door meaning a Pokémon: it's a friend.

**What nobody had noticed, the review included**
- **Orin's secret isn't in the game.** That he drained the Tide Stone forty years ago is the first of v8's two hidden truths. The Bible says in the present tense that it "surfaces via physical
  evidence in Ch1, Ch6, and Ch12 before Celestine's Ch17 logs confirm it", and the review praises that. What's built is one line in Chapter 1: a log stamp says the stone went quiet forty years
  ago. Nobody ever says why, or who. His confession has two boxes in the v8 showcase script; Chapters 6, 12 and 17 have no words anywhere, and no card on the board says so. The same goes for
  what Zygarde has done for the seam, and the order to blast the Gates: only Route III has lines for them, and `ANSWERS_66_2.md` (4.4) wants the order told on every route.
- **Our own counter sent Gemini to the wrong chapter.** It read "Chapter 18, and not on Ruin" as "on Ruin". Chapter 18 has 51 lines and ten people, not 26 and three. The thin one is **Chapter 14**:
  32 lines, three people. REVIEW 73.7 said "18 first". That was my mistake.
- **Somebody who does the sums every time never sees the Quiet Vigil's own epilogue.** No town turns out for them, so the lonely pier replaces it, and Roman says "You broke the Crucible" to somebody
  who has just chosen to wind it down.

**What we did** (nothing a player sees)
- `design/V8_SPEC.md`: routes, gates, endings and names, post-game, fields, numbers, and what's built, on one page. `tools/audit/v8_spec.py --check` holds it, `CANON.md` and our design pages to the
  code, and is in the full run. `--theirs` lists what doesn't match in Gemini's.
- `CANON.md` and `design/ENDINGS.md` corrected (the Quiet Vigil is 36%, not 33; an early ending was missing).
- `tools/audit/story_by_chapter.py`: the counting bug, and a table of the five friends per chapter. `tools/audit/endings_reach.py --player`: the same shares for somebody who has a character.

**What needs Reuben:** one thing, in section 3.

## 1. Every claim

"Packet" is `docs/STORY_REVIEW_PACKET_V8.md`, "Bible" is `story/00_WORLD_AND_STORY_BIBLE.md`, `chN.py` is `mapgen/layouts/story_reboot_chN.py`.

### Section 1, the table of what changed

| Row | Verdict | What I found |
|---|---|---|
| Three canons | TRUE | Fixed, and then drifted. See 2.1 |
| Philosophy illegible: partly | TRUE | See 2.3 |
| Covering for Reid | TRUE | Frostwick is asked on every road (`ch10.py`, `:rb_ch10_reid_back`) |
| Ending menu | TRUE | `099_EarnedEnding.rb:23`; 27.0 to 5.4% |
| Ilana: "Gate-blast want" wired | **FALSE** | I took the one line about the order out when I built the sea cave (REVIEW 76.2, point 3), so nobody in the game says there is one. The rest of the row is right |
| Festival | TRUE | `ch18.py:213` is the night by the fire; the Champion is kept out of your quarter |
| Thin finale | TRUE | `ch20.py:194-242` |
| Ruin discoverability | TRUE | `100_RoadsNotTaken.rb` |
| 17 Plates and 18 types | TRUE | `ch20.py:245` |
| Story floor, "22,751 words" | OUT OF DATE | Our number was wrong: 23,806. The same hour and a half to two of reading |
| Dialogue law | TRUE | |
| Not yet touched | TRUE | All four |

### Section 2

| Ref | Claim | Verdict | What I found | Whose, and what happens |
|---|---|---|---|---|
| 2.1 | Ending names differ | TRUE | Packet 123 to 125, 157, 170, 189 to 191, 198, 248. The built names won in REVIEW 74.3 | **Gemini's** to edit (section 4) |
| 2.1 | 4B's post-game undecided | OUT OF DATE | Decided twice (71.1, 71.4), and built that way: `059_RebootLedger.rb:27` is `:bad`. Only packet 199 still says yes | **Gemini's**, one cell |
| 2.1 | The Eighteen's field | TRUE | Packet 39, 121. Built: `122_Boss_ArceusEighteen.rb:73` | **Gemini's** |
| 2.1 | What is wired | TRUE | Packet 6, 16, 19, 20. `CANON.md` was behind too | Ours **done**; packet **Gemini's** |
| 2.1 | REVIEW is a changelog, not a spec | TRUE | Route III's rules were in five places | **Done**: `design/V8_SPEC.md` |
| 2.1 | (not in the review) | | Packet 143 has Route III's gate at 69.1% (it's 69.4), 170 has 43.3% (44.5), 132 has Route II's gate as "at least two of" three answers: the survey and the vault come to 2, not 3. You need the proof and one of the others. Its Route III still has Harlan as a fixed fight (151, dropped in 71.2) and the second sighting in Saltmere (99, 143; it's Ebbmouth). Its names for the routes aren't the Bible's | **Gemini's** |
| 2.2 | Routes II and III restage Acts II to IV | OUT OF DATE | That's packet 133, 144 and 245. REVIEW 71.1 and 71.2: each owns three chapters and changes a handful of lines elsewhere, "**not** v8's 833 lines and 37 fights" | Nothing to do but fix the packet |
| 2.2 | The percentages measure tallies, not scenes | TRUE | They always did | Said so in the spec |
| 2.2 | II overlaps the sums ending | TASTE, half right | 2B does. 2A, which is 72.8% of the route, isn't a sums ending at all | Its first chapter is built first anyway. Look at Chapter 5 when it stands, before writing 15 and 20 |
| 2.2 | II sorts you before you know who you are | TRUE of a coin, FALSE of a person | 24.9% of random stories. Of people who do the sums half the time on purpose, 62%; seven times in ten, 78%. Of the other two kinds, 10% and 6%. And you still have to say yes | No change |
| 2.2 | III's belief gate "barely selects anyone" | FALSE | 69.4% is a coin's number, which the review itself says not to use (2.3). With a character: 91% of the kind and the hands-off, 18% of those who do the sums. It selects very well | No change |
| 2.2 | III is really "exploration luck", in optional caves | FALSE, with a point in it | See section 2. All three are on maps the story takes you through, on screen from the shortest road. But two of them don't start unless you step off it, so somebody who walks straight sees one | Write-up in section 2. **Ours**, when Route III is built |
| 2.2 | No signal why you weren't asked | TRUE | By design (71.2 point 9): "The secret stays" | No change |
| 2.2 | Prove Route II or cut it | | Ruled: build it, after Ruin (71.1) | Not reopened |
| 2.3.1 | Only Tessa, only twice, in one cadence | Half TRUE | Only she sums you up, and all eight are an observation and then a warning. But Tessa, Juno and Roman each notice Vex's gifts (`story_zzz_tipping_point.py:188-205`), 18 people have lines that depend on what you chose, and at the Festival four opponents each name something you did, patterns included: "it's the Plate with you, every time" (`084_FestivalWeb_Words.rb:131`) | **Gemini's** cadence. The missing half is an answer: section 3 |
| 2.3.2 | The land lines contradict the land answers | Half TRUE | Chapter 4: "handing the call back" (`story_zzz_drift.py:38`). The belief is "it isn't up to us", so the calling is handed back; the doing isn't, now. "Refusing to play boss" (`:48`) still fits | **Gemini's**, one line |
| 2.3.3 | The ending can feel assigned | TRUE for a third of stories | The lead is ahead by 0 or 1 in 31.8% of them. For somebody who answers in character half the time, 5 to 12% end as somebody else; at seven in ten, 0 to 2% | Section 3 |
| 2.3.3 | One choice at Ch12 outweighing eleven | FALSE | It weighs 2, like the rest (`085_WhoYouBecome.rb:39`), and there are ten others. It turns 34% of stories; the broadcast turns 45, Kyogre 44, the moths 43, Mirefen and Verdance 42, Reid's bridge 36. When it does, you were ahead by 0 or 1 when you walked in | None |
| 2.3 | Random splits aren't player splits | TRUE | | **Done**: the spec labels them, and `endings_reach.py --player` has the other kind |
| 2.4 | Three of Ilana's four scenes are sightings; she doesn't deal with you as a person in Ch6 | FALSE | In Mirefen she talks to you for four lines: "Still staring? Even fixers pay rent" (`story_zzz_sightings.py:121`). In the vault (`ch4.py:284`) and on the bridge (`ch8.py:148`) she's in the scene. One is a sighting | |
| 2.4 | Her want is only about the route | Half TRUE | "My aunt's roof leaks worse every November" is about an aunt. But nothing before Chapter 9 has her ask you for anything, or be funny or wrong about something small | **Gemini's**. It's the best note on Route III in the review: one scene where she needs something of yours that isn't Orin's business |
| 2.4 | She has no Pokémon to read her by | FALSE | Gardevoir is beside her in the sea cave and the vault, Milotic when she steps off the airship, and both are on her team from Chapter 4 to the dais. What's missing is a moment where one of them disagrees with her | **Gemini's**, with the note above |
| 2.4 | 3B shouldn't be a tally | TASTE | Packet 152, on paper. A culmination is what Reuben asked for (12-23), but nothing stops her saying it herself | **Gemini's**, when III is written |
| 2.5 | 1E rewards abandoning your partner | FALSE | It's a friend, sent to get people out of the stands (`ch20.py:122-128`). It's optional, it pays nothing, and Tessa calls it out on the pier: "Just don't you dare turn into a statue on me" (`:378`). That's the "explicitly framed as the flaw it is" the review asks for | Already done |
| 2.5 | 1D overrides the ending you earned | OUT OF DATE | It replaces neither the card nor the Ledger (71.1; `099_EarnedEnding.rb:28`). Packet 126 and 184 still say it does | **Gemini's**, the packet |
| 2.5 | 1D punishes land | FALSE | 64 land stories of 13,298, against 1,300 of 18,316 for the sums. Land's own answers in Mirefen and Verdance bring those towns out (`052_RebootTallies.rb:42-46`) | None |
| 2.5 | (not in the review) | | 1D does take one thing: the pier. `ch20.py:445` plays the lonely one instead of the ending's own. At seven answers in ten for the sums, that's 48% of their Quiet Vigils; at ten in ten it's all of them | **Gemini's**: a lonely pier for the Vigil, which would need three or four lines |
| 2.5 | 4B undercuts 4A | TASTE | 4B needs 7 for people before the fall, or both favours for Reid; then two answers. Of the coldest histories 22% have the first part, of the warmest 64%. Kept by ruling (71.2, point 4) | Not reopened |
| 2.5 | The Eighteen closes every route the same way | TRUE | Same teams, same floor, same order, and nobody speaks between them (`026_RebootStaging_Hooks.rb:130`; the showcase script has three boxes for it, not wired). Ruin gets the same gifts as everybody | Section 2 |
| 2.6 | The Festival is the longest fight sequence in the game | FALSE | Four fights, and you're healed after every one (`ch19.py:166-167`). Chapter 20 is five, or six through the Door | |
| 2.6 | Shrink the bracket | Declined | Reuben asked for the web and has ruled that it stays hard. It's four rounds, and the camp before it is built | None |
| 2.6 | Orin's sin surfaces in Ch1, 6 and 12 ("good, keep") | FALSE | Only Chapter 1 (`ch1.py:499`). See section 0 | **Gemini's**, and the first thing I'd ask for |
| 2.6 | One required Antumbra beat before Ch12 | Mostly DONE | The boardwalk in Mirefen is on the only way out (Gate B, Gravenmoor), and the bridge names the seam. But nothing says what the seam is, and on the main road Giratina's name is said once, in the chapter you meet it | **Gemini's**: a line, not a scene |
| 2.6 | Companions vanish for chapters | TRUE | Main road, every branch counted: Chapters 3, 7, 12, 13, 14, 15 and 19 have one of the five. Juno has nothing from 10 to 15, Mila nothing from 5 to 9. Gemini's `ANSWERS_66_2.md` section 4 promised a rotation table; there isn't one yet | Count **done**; the table is **Gemini's** |
| 2.7 | Drift lines share a rhythm | TRUE | As 2.3.1 | **Gemini's** (`PF-57`) |
| 2.7 | Swearing dropped into thesis lines | TASTE | 24 in the built lines, four of them in Chapter 10, against a budget of 15 to 22 | **Gemini's** ear |
| 2.7 | No comedy in the late game | FALSE | The trapdoor in Underveil (`ch16.py:132-152`), the canteens (`ch18.py:235`), Larch's knees and Hollis off duty (`ch19.py:110, 126`), fourteen cowbells and a lozenge (`084_FestivalWeb_Words.rb:89, 439`). It only read the scriptbook. Chapter 14 is the one I'd look at | **Gemini's** ear |
| 2.7 | Blind-test the voices, publish the rate | TRUE, open | `PF-57` | **Gemini's** |
| 2.8 | Fields, moths, Kyogre, the empty Ball: strongest | TASTE, agreed | | |
| 2.8 | The ledger and power-grid talk is politics | TASTE | It is Orin's whole character | |
| 2.8 | The player's partner is invisible except in 1E | FALSE about 1E, TRUE otherwise | From Chapter 15 to Chapter 19 no line on the main road mentions that you have Pokémon at all | **Gemini's**: one line. Section 2 |

### Section 3, the improvements

| # | Verdict |
|---|---|
| 1 One spec | **Done**, our half. Gemini's half is section 4 |
| 2 Prove or cut II; fix III's gate | II is ruled. III's gate selects well; its sightings want twelve tiles (section 2) |
| 3 A mirror before the ending | Section 3, for Reuben. Two companions who disagree: good, **Gemini's** |
| 4 Ilana | One scene where she wants something of yours: **Gemini's**, before Route III |
| 5 Ruin's meaning; 1D and 1E | Ruled, and built the way the review asks. The sums' pier is the real one |
| 6 The Eighteen reads the philosophy | Section 2. Ours to build when Gemini wants it |
| 7 Festival length; companions counted | Length declined. Companions **done** |
| 8 The partner; Antumbra before Ch12 | One line, **Gemini's**. The Antumbra beat is there |

### Section 4, its questions for Reuben

1 Route II: ruled (71.1). 2 Ruin: ruled (71.1, 71.2, 71.4). **3 Assigned endings: this is the one to ask.** 4 The Eighteenth Door: done. 5 The Festival: ruled ("keep it hard").
6 Ilana in 3B: Gemini's, when Route III is written.

## 2. The good ideas, worked out

**The three sightings (Route III's way in).** Measured on the built maps with the game's own movement rules (`mapgen/reach.py`), along the shortest walks the story makes you take:

| | Where you have to go | Is she on screen? | Does it start? | To see it |
|---|---|---|---|---|
| Ilana, the sea cave (149) | the mouth to the Tide Stone, 23 steps | always | never | 6 steps more |
| Ysolde, Ebbmouth (160) | the pier to the gym | always | 93% | none |
| Ilsa, Lumen (180) | the Spire back to the gym, 82 steps | always | never | 2 steps more |

You need two. So a player who only ever walks the shortest way gets one, and is never asked. Eight steps off it, in the whole of Act I, gets all three. Gemini's ruling was "sightings on the road" (71.2, point 9), and Lumen's misses it by two steps.
Twelve more trigger tiles below the fountain (43 to 46, 20 to 22, in `story_zzz_sightings.py`) make it 100% of those walks and leave the scene alone. **I'd do that when Route III is built.** It's a rebuild of 180, nothing
reads the flags yet, and it changes who gets a route, so the lead should say yes first. I'd leave the cave as it is: something should be for people who look.

**The Eighteen that knows who you are.** Agreed it's the best place for it, and it must not get easier. Not a phase or a slot, though: a prepared team wins the last team 1 or 2 times in a hundred, and nothing can be shown to
be "no easier" at that number. The floor is the safe place. All of the Altar Floor together moved the three teams by 1, 4 and 1 points (REVIEW 73.1), so what its gift **is** can change without the fight changing.
- **Ruin first, and it's the cheapest.** A fallen Plate won't come to your hand: the floor gives a Ruin player nothing. It's harder, it's right (you've had all seventeen in a bag), and it's what Reuben asked that route to be. About
  five lines in `150_Field_AltarFloor.rb`, a test, and one line from Gemini.
- **Then the Dawn's gift by who you are**, each worth the quarter it gives now: the land's goes to whoever took the Plate, as today; people's is shared with whoever on your side is hurt worst; the sums' tells you what comes next. It has to be measured
  on every kind (180 fights each) to show none of them is softer.
- What Arceus makes of you afterwards is a scene, and Gemini's.

**Your Pokémon.** Reuben's rule is that no line hangs on which ones you use, or says what they feel. "People notice; Pokémon don't" leaves room: at the fire after the war (`ch18.py:213`) Mila has made one too many for a friend who isn't there.
She could have made some for whoever's in your Poké Balls, without asking who they are. That's one line, and it would be the first since Chapter 14 to say you aren't alone up there.

**Companions per chapter.** Counted. I haven't made it a floor: two of the five in every chapter would be a fair one, and seven chapters are under it. Gemini should say, since it's Gemini who'd write them.

## 3. For Reuben: one question

**Before the last chapter, should a friend tell you who you've been, and should you get to answer?**

Today the game adds up eleven choices and hands you your ending. Tessa hints at it twice, by Chapter 9. Only a Ruin player ever hears it read back and gets asked: Vex does it at the throne, one deed at a time, and it's the best scene
of its kind we have (`story_zzz_tipping_point.py:213`). The other three never are. And nothing you do after Chapter 12 changes who you are.

- **What I'd do: yes to both, and the answer counts as much as any other choice and no more.** At the fire, the night before the Festival, somebody says two or three things you really did, and somebody else disagrees. You say "that's me", or you say
  "no", and lean another way, and it costs you something they can see. It can settle a story that was close (about a third of them) and can't overturn one that wasn't.
- **What I wouldn't do** is the review's version, where you can throw out the whole read. That's the menu again, one chapter earlier, and it's the "spur of the moment" you didn't want for Ruin.
- **Or leave it out.** You said the endings come from what's done in Acts I to III, up to the point of no return. This would be the first thing after it that counts, so it's yours to say.

It would take one scene from Gemini. From me: a twelfth question in Core 085, a helper that picks which deeds to say, the roads page and the tests, and every share measured again. Nothing else moves.

## 4. Gemini's documents: the lines, and what they should say

`python3 -I tools/audit/v8_spec.py --theirs` prints this list again after any edit. I've changed none of them.

**The Bible**

| Line | It says | It should say |
|---|---|---|
| 9 to 10, 170 to 172 | CANON.md, live code and REVIEW 71+ win | `CANON.md`, `design/V8_SPEC.md` and live code. REVIEW is history |
| 134 | Orin's sin "surfaces via physical evidence in Ch1, Ch6, and Ch12 before Celestine's Ch17 logs confirm it" | planned. Built: Chapter 1's log stamp, and nothing that says it was him |
| 135 | Ilana "knows the Gate-blast order" | planned: nobody in the game says there is one |
| 156 | 1D, 2.9% | true of a coin. For somebody who does the sums it's a quarter to all of their Quiet Vigils |
| 161 to 163 | Routes II, III, 4B and Solis on Ruin, in the present tense | the word "paper" beside each, as in `V8_SPEC.md` sections 1 and 2 |

**The packet.** Simplest is to replace sections 0, 3 and 5 with the spec's tables. Otherwise:

| Line | It should say |
|---|---|
| 6 | step 3's scenes are in the game (REVIEW 76). Routes II and III are not |
| 16 | throne weight **2** in the game today; the three sightings are built. The right-hand column keeps the Quiet Gestures, `ch16_hesitated` and `ch20_dropped_plates` |
| 19 | who you became picks the ending; no menu. Nine endings |
| 20 | Ilana is from Gravenmoor on screen (Chapters 6 and 8); her turn at Chapter 9 is Route III's, on paper |
| 39, 121 | the field is `ALTAR_FLOOR`, a stage a team |
| 99, 143 | the second sighting is Ysolde in **Ebbmouth (160), Chapter 3** |
| 105, 131, 142, 157 | the routes are The Open Road, Accord Oversight, Behind the Glass, Ruin (Bible, section 5) |
| 115, 120 | right for v8, and not built: Celestine's logs and Orin's confession |
| 123, 189 | 1A is **The Open Sky** |
| 124, 190 | 1B is **The Seven Hearths** |
| 125, 191 | 1C is **The Quiet Vigil** |
| 126, 127, 184 | 1D and 1E change what you see inside the ending. They replace nothing, and there's no order between them and 1A, 1B, 1C |
| 132 | the proof (Chapter 2), and at least one of the survey and the vault |
| 133, 144, 245 | Route II owns 5, 15 and 20; Route III 9, 14 and 20; a handful of changed lines elsewhere. The 833 lines and 37 fights are gone |
| 143 | 69.4% |
| 151 | Dr. Solis, then you and Ilana against Orin and Hollis, then the Eighteen. No Harlan |
| 157, 170, 198, 248 | 4A is **The Hollow Jewel** |
| 170 | 44.5% |
| 199 | 4B: post-game **NO** (`:bad`) |

`PROPOSAL.md` (v8) has the same old names at 52 to 56, 63 to 79 and 134 to 144. It's a proposal, and `ANSWERS_66_2.md` already wins over it, so one line at the top pointing to the spec is enough.
