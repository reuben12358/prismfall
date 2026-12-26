# The three routes (Claude, 2026-12-23). A DRAFT, NOT AGREED. Nothing here gets built until Reuben says yes.

> **SUPERSEDED (2026-12-26)**, twice over: see `CANON.md` at the repository root.


**Superseded as a proposal on 2026-12-24 by `ROUTES_FOUR.md`** (routes and endings from scratch, Ruin on Renegade's method). Kept for its images.

**Later the same morning Reuben asked for the endings from scratch. They're in `ENDINGS_WRITTEN.md`, and where the two disagree, that one's
right.** This file is still the plan for how a route is decided (the gate) and what changes in Chapters 13 to 18.

What it's based on: `CHOICE_STUDY.md` and `READING_LEDGER.md`. It replaces the direction at the end of the last version of the study.

## Why ours feel the same

I read our three endings side by side as built (Ch20, map 491). **All three end on Ferrow's pier with the same four people and the
same two jokes** ("I STILL owe you a rematch, Champion!" / "Get in line, scarf-boy"). In all three Tessa's brother opens his
case. The choice comes after the last fight, so nothing before it could be different, and nothing after it is.

## What was already in our story

Three people tell you Velmora has healed. I checked what each of them actually says:

| Where | The proof | What lives there, in our own wild tables |
|---|---|---|
| Ch1, the Tide Stone, quiet for forty years | "Kelp's thick, Krabby are fat, reef's thriving" | none of Velmora's own Pokémon except Woobat |
| Ch6, Wormwood Lea | Juno's moss | none |
| Ch17, Gloaming, the Plate asleep for a century | "not one **branch** of Gloamwood withered" | in the Gloamwood itself, none. Velmoran Tropius was *born* there, says its Pokédex entry. Today it lives on Marram Down and Lantern Isle |

**They counted the kelp, the moss, the trees and the Krabby. Nobody counted Velmora's own.** Ordinary Pokémon are fine. The 28 forms
that three hundred years of borrowed power made aren't there any more wherever a Plate has gone quiet.

And one man did count. Orin, on the harbour in Chapter 1, being kind to a stranded Pokémon: *"Everything in Velmora leans on an old
balance. When it shifts, the small Pokémon feel it first."* He's an ecologist. He was telling you.

So the twist needs no old line taken back. The player walks past the evidence three times and hears it explained wrong by people
who mean well. In Chapter 12 Orin says it out loud: **go back to that cave and count what isn't there.** They can. The
cave's still open.

## The question

**The Jewel was borrowed. Give it back and the land is fine, and the Pokémon it made are the last of their kind. Nobody has asked them.
Who gets to decide?**

They don't drop dead. The ones alive live out their lives. No more are born.

| Route | Who walks with you | Their answer | **The last enemy** | What's gone for good |
|---|---|---|---|---|
| **The Open Sky** | Tessa | *We promised.* People borrowed it, people give it back | **Orin.** He's right about what it costs, and he can't let them go | Velmora's own Pokémon. This generation is the last |
| **The Quiet Vigil** | Reid | *Then nobody pays but me.* | **Arceus.** You're keeping what you owe | A person. Whoever stands the watch with Zygarde is forgotten by everybody who knew them. Pokémon still know them |
| **The Seven Hearths** | Mila | *Ask them.* | **Roman,** with Crownhaven behind him. "You call it asking. There are forty thousand people on that hill" | Towns. The old Legendaries stay awake and hold the land up, and some places can't be lived in beside them. Frostwick is one |
| **The Hollow Jewel** | Vex, then nobody | *I do.* | Everybody | Everything |

Four answers, four different last fights: the man, the god, the city, everyone. None of them is the safe one.

**Why these three people.** Each one is asked for the thing they find hardest.
- **Tessa** never says what she wants. She wants to keep her Seaking's kind alive, and she thinks the right thing is to let it end.
- **Reid** has to be the one people rely on. Here's a job where nobody will ever know.
- **Mila** leaves nobody behind. To keep that promise to the Pokémon she has to break it to her own town.

(Lines in quotation marks in this file are examples to show what I mean. The writing is Gemini's.)

**The seven.** Our post-game already names seven Legendaries: Kyogre (Isenmar), Groudon (Ossaria), Reshiram (Ashkaar), Zekrom (Zenith), Giratina
(Antumbra), Ogerpon (Elowen) and Zygarde, who is everywhere underneath. Seven Hearths was always seven. They did this job before there
was a Jewel. The founders put them to sleep because they were hard to live beside, and borrowed the Jewel instead.

**The same clue, read three ways.** What happened to the Gloamwood's Tropius? With Tessa you find the last nest, under the Great Tree, and the
eggs that never hatched. With Reid you find out somebody kept a few alive for a lifetime, and that nobody in Gloaming has ever
heard the name. With Mila you find out the strong ones simply left, and Lantern Isle is where they went. All three are true. No
route tells you the other two.

## When it's decided: who's waiting at the gate

There's no menu. You run from Lucent through Gate B at the start of Chapter 13, wanted, with nothing, and **one person has come for you.**
Who it is comes from everything up to then, and they tell you why in the first thing they say: the two things you did that
brought them. The other two are somewhere else, and you hear about that as well.

- Each choice from Chapters 1 to 12 gives some of them a reason to come and some a reason not to.
- Two new moments are needed, both about a Pokémon. **Ch10:** Kyogre is beaten and awake on the broken ice. Drive it out to sea, settle it
  back under, or leave it in the lake, where it wants to be, with a town on the shore. **Ch12:** Harlan is down and Zygarde is coming apart. Pull the man clear, or
  gather the cells. (For Ruin, past the tipping point, there's the Plate.)
- Whoever you helped last wins a tie.

I tested it on paper with every possible history (`tools/audit/route_gate.py`, 4,320 of them):

- Tessa comes in 36%, Reid in 34%, Mila in 30%.
- Nobody ever comes for fewer than two reasons. The most is eight.
- Every choice matters: changing just one changes who comes in 10% to 54% of histories. Reid's bridge is the biggest, then Frostwick, then the
  throne room.
- In almost half of all histories it was one deed away from being somebody else.

## What changes from Chapter 13

Same towns, same Gyms, same bosses, same maps. What's different is who's beside you, what each boss's defeat *means*, and who comes after
you. **The four Legendary fights are the spine,** because the answer to "what now?" is a different scene every time:

| | Open Sky, Tessa | Quiet Vigil, Reid | Seven Hearths, Mila |
|---|---|---|---|
| **13. Groudon**, Cragholm's mine | It goes back down and takes the warmth with it. Bastian's town will have to move by winter. Tessa starts a list of every Velmoran Pokémon among the refugees | Harlan comes, and Zygarde settles it. Bastian thanks the two of you and pours two cups. There are three of you | It lies down across the seam and won't leave. The refugees' Pokémon get up for the first time in weeks. Bastian has to close the mine that feeds his town |
| **14. Giratina**, the Hospice | Ysolde asks you to sit with a Claydol until morning. It's gone before then. Tessa was in the doorway the whole time | The beds are emptying. Harlan carries water between them. Ysolde asks what his name is. She's known him for years | The beds are empty. Everything that could stand walked out towards Groudon. Ysolde stays with the ones that couldn't, and she doesn't get up for you |
| **15. Zekrom**, Cogsworth | The Crucible stops for good. Magnus switches the lights off himself | Orin has worked out what Harlan is doing. He asks to be the one. Zygarde won't look at him | Zekrom takes the foundry roof for a nest. The lights come on by themselves |
| **18. Reshiram**, the dunes | Two armies stop because what they're fighting over is being given away | One man walks out between the armies and it ends. Afterwards both sides think the other one blinked | Reshiram and Kyogre are both on the field, and neither will be anybody's weapon |

The rest, in one line each:
- **Ch16, Underveil.** Vex wants the Dread Plate. Open Sky: to sell to the people who want their Pokémon to live. Quiet Vigil: he's the only one
  who still remembers Harlan owes him money. Seven Hearths: Nadir has no Legendary of its own, and Maren wants to know who's
  asking *them*.
- **Ch17, Gloaming.** The Tropius, three ways (above). Ilana's ambush and who stands in front of her stay as built.
- **Tessa's notebook, Quiet Vigil.** She writes everything down. There's a name in it, in her own handwriting, and she doesn't know who it is.

**People change jobs.** Orin is the last enemy, or offers his own life, or watches in horror as you do by asking what he tried to do by
force. Harlan is the Champion, or a man fading out of his own town, or the one who has spent twelve years keeping these seven asleep.
Roman stands across from you every time, and he's never dishonest about it.

## The Festival

The parked web stays: what you did, who talks to whom, 29 people, a real bracket they fight through too. It keeps its rule that no
one choice makes one fight. The route sets who *ought* to be at the far end, and the web can still put somebody else there:

| Route | The final it's heading for | Why it's a fight |
|---|---|---|
| Open Sky | **Tessa** | She agrees with you. She wants to lose to somebody, once, in front of everyone, having said what she wanted |
| Quiet Vigil | **Harlan** | He's fighting to keep the job so you never have it. If Reid owes you enough, it's **Reid** |
| Seven Hearths | **Mila** | She agrees with you too. Somebody has to stand up for Frostwick out loud |

If that person's gone, or has lost on the way, or has less reason than somebody you wronged, it's that somebody. An empty place is
shown empty, and the announcer says why.

## Endings that end

No shared pier. The post-game *is* the ending.

- **The Open Sky.** Velmora's own forms stop appearing in the wild, and eggs hatch ordinary ones. Yours stay yours. Orin's list hangs in the
  Ossuary, fourteen names long. Tessa's Seaking is on the pier. She's told it it can be as slow as it likes.
- **The Quiet Vigil.** If you took the watch: you still walk every road, and **nobody knows you.** Old friends say "Do I know you?" and give you
  the job anyway. Every Pokémon in the region turns its head when you pass. If Reid got there first, everyone knows you, Mina has no
  brother, and there's a Pyroar asleep on a pier that won't let anyone else sit there.
- **The Seven Hearths.** The weather and the wild Pokémon change region by region. Kyogre is in Lake Rime, and Frostwick, below it, is empty. There's no
  Crown, because the hill it stood on isn't ours. Nobody who lives here is sure it was worth it. They're still here.
- **The Hollow Jewel.** As built.

## What it costs to make

- Our Acts IV and V have very roughly 215,000 characters of story text today, Ruin included. Reborn has 392,000 characters that hang on its
  choices.
- Today's Acts IV and V are closest to the Open Sky, so they become its base. If the other two each rewrite about half, that's about
  100,000 characters each. It's Gemini's writing, and it's a lot. The maps, the Gyms and the big fights are shared.
- One cheap thing worth taking from Reborn: **who talks to you after each post-game quest** changes with the route. Orin with his list, Harlan with a
  name he's trying to hold on to, Mila writing from wherever her town is now. Same quests, another ending every time.
- New for me: the gate, two forks, three last fights instead of one, the changed Festival ends, the post-game states, and tests that walk all
  three.
- Three endings' worth of text on 491 goes.

## Rules this keeps

- Nothing hangs on the player's own Pokémon, and nobody takes them. It's Tessa's Seaking, Reid's Pyroar, a town's Claydol.
- No Legendary is caught or given in the story. In the Seven Hearths they stay where they are.
- No warnings before a bad end.
- Nobody tells the player which route they're on, or that they were right.
- Ruin is untouched. Its tipping point is counted separately.

## Where I think it's weak

- **Mila's ending could look like the good one.** Everyone lives. It only works if losing the towns really hurts, on screen, with people we know.
- **Being forgotten could annoy people** as much as it moves them. It has to be the first line of a conversation, never a locked door.
- **Reborn has been there.** Its hidden ending costs Anna the same thing: she saves everyone, and hardly anybody remembers her. If ours is only
  "somebody is forgotten", it's a copy. What makes it ours is that it's **you**, that it's a job and not an accident, and that
  the Pokémon still know. If that isn't enough of a difference for Reuben, the Vigil needs another price.
- **"No more are born" is sad in a quiet way.** If the last nest under the Great Tree isn't a great scene, the Open Sky has no heart.
- **Four last enemies are four boss fights to balance.** Arceus and Orin exist. Roman as a last boss doesn't.

## To plant earlier, if it's a yes (small)

- Take Woobat out of the four sea-cave tables, and Swanna out of the Gloamwood Verge. They're the only two of Velmora's own in the places where
  there shouldn't be any. (Mine.)
- One old fisher in Saltmere: "My gran used to say there were Ducklett in that cave." (Gemini's.)
- Orin's challenge in Chapter 12. (Gemini's.)
- Tessa's Seaking gets its Velmoran form in `trainers.txt`. The bible says so and the file doesn't. (Mine.)
- The parked `081_Paths.rb` goes, and the gate rule takes its place. The Festival web's three favourites change. (Mine.)

## Questions for Reuben

1. Is the twist right: **the land healed, Velmora's own Pokémon didn't, and nobody noticed but Orin?**
2. Are the four last enemies right: **Orin, Arceus, Roman, everyone?**
3. In the Quiet Vigil, can **you** be the one everybody forgets?
