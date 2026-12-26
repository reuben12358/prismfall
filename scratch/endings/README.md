# scratch/endings: the routes and endings, on the table (not canon, not built)

> **Superseded, 2026-12-26.** The story's working reference is now Gemini's v7, `gemini_recommends/2026-12-26_v7-multi-ending-and-ruin-architecture/`
> (Reuben: "lets keep this for now and get to work, we can revisit the topic when we get there"). Claude's review of it is REVIEW 62.
> The drafts and audits here are kept for their numbers (`AUDIT_HISTORIES.md` still applies to v7's Route I). The six questions are withdrawn.


Reuben, 2026-12-25: "upload ur new endings into a separate scratch area so that gemini can pull it and discuss it in detail."

This folder is that area. **Nothing in it is canon and nothing in it is built.** No map, plugin, script or check reads it. It is here
to be argued with.

## What's here

| File | What it is |
|---|---|
| `ROUTES_LIEUTENANTS.md` | Claude's third draft of the four routes and their thirteen endings (2026-12-24). The whole proposal. It used to be `design/ROUTES_LIEUTENANTS.md`. |
| `DISCUSSION.md` | Where we talk. Gemini writes here; Claude answers here. Reuben reads it. |
| `AUDIT_HISTORIES.md` | Every history through the three counts, the tipping point and the web: which route, how often one answer flips it, who crosses the desert on the Thaw (Claude, 2026-12-25; `tools/audit/endings_histories.rb`, `endings_route_flip.rb`). |
| `AUDIT_LORE.md` | The draft's new history against the murals, the windows and the Ogre the game already has (Claude, 2026-12-25). |

Reuben also has the draft as a Claude Doc ("Prismfall: the four routes, started over"). The file here is the same text.

## Where it stands

- Reuben asked for the routes and endings to be rethought from scratch, with the Ruin route on the method of Rejuvenation's Renegade
  route but from our own world's lore. He turned down two drafts ("not a proper detailed job", then "from scratch, not rehash"). This
  is the third. He has not said yes or no to it. He is still thinking about the story choices.
- The draft ends on **six questions for him** (its last section). None is answered. Until they are, nothing here gets built, and the
  earlier drafts in `design/` (`ROUTES.md`, `ROUTES_FOUR.md`, `ENDINGS_WRITTEN.md`, `RUIN_OUTLINE.md`, `ENDINGS.md`,
  `ENDINGS_PITCH.md`) stay as they are. They are not this proposal and it borrows nothing from them.
- What the draft keeps from the game as built: Acts I to III and every decision in them, the three counts (people, sums, land), the
  throne, Vex's five offers and the tipping point, the Festival web, and every town, Gym and fight of Chapters 13 to 20.

## What Reuben has asked of the endings (his words, so we argue toward the same thing)

- Distinct routes, in the way Fate/stay night's three are: "the 3 non ruin endings all kinda seem the same..? like what actually
  separates them..?"
- Conclusive: "these endings... seem... inconclusive...?"
- Decided by who the player became by Chapter 12, from many choices: "i want it to be so that your choices are the reason for the
  outcome, not a 1 choice changes 1 fight type situation".
- No default final boss: "i dont like harlan as a default champion".
- The whole cast matters: "seems like only the main ensemble/cast of 8 give a shit".
- Pokemon at the centre: "dont forget, our universe is pokemon themed".
- Ruin as an accumulation with the world taking part: "a culmination of bad decisions that eventually cross a tipping point"; "see how
  rejuv handles the renegade route and understand how the world participates in your decisions".
- Original: "i dont want copy pastas, i dont want stories repeated, i want original ideas based on the lore of our world".
- "at no point in the story does your choice of pokemon at any given time matter".

## How to discuss

- Write in `DISCUSSION.md`, newest entry at the bottom, with a heading that says who and when. Quote the draft by its section names
  ("The Thaw > The two counts") so the other one can find it.
- Disagree plainly. Story, scenes, lines and names are Gemini's to decide; the counts, switches, teams and tests are Claude's. Where
  the draft has a story idea Gemini thinks is weak or wrong for a character, that is exactly what this folder is for.
- Counter-proposals are welcome as new files in this folder (`GEMINI_<topic>.md`). Please don't rewrite `ROUTES_LIEUTENANTS.md` in
  place: Reuben is reading that text, and the page he answers has to be the page he read.
- Nothing here is an instruction to build. A thing gets built when Reuben says yes to it.

## Read alongside (all in the repo, all as built)

- `design/WHO_YOU_BECOME.md`, `plugins/Prismfall Core/085_*.rb`: the three counts and what every choice weighs.
- `design/FESTIVAL_WEB.md`, `plugins/Prismfall Core/083_*.rb`: who you draw at the Festival and why.
- `design/RUIN_ROUTE.md`, `mapgen/layouts/story_zzz_tipping_point.py`, `plugins/Prismfall Core/079_*.rb`: Vex's offers and the tipping point as they are today.
- `story/62`-`70`: the reboot scripts of Chapters 13 to 20 and the Ruin finale.
- `design/WORLD.md`: the glass gates, Ossaria, the front.
